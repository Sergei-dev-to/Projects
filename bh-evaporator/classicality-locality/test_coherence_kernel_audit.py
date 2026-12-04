import unittest
import sympy as sp
import numpy as np
from coherence_kernel_audit import explicit_metric_counterexample, coherence_sum, continuum_ratio
from coherence_kernel_audit import normalized_metric_change, hermitian_kernel_metrics
from coherence_kernel_audit import local_factorization_bound


class CoherenceKernelTests(unittest.TestCase):
    def test_exact_factor_cancellation(self):
        x, y = sp.symbols('x y', real=True)
        s = sp.symbols('s', nonzero=True)
        kernel = sp.Function('K')(x, y)
        difference = -sp.diff(s*kernel, x, y)/(s*kernel.subs(y, x))+sp.diff(kernel, x, y)/kernel.subs(y, x)
        self.assertEqual(sp.simplify(difference), 0)

    def test_explicit_theorem_two_counterexample(self):
        result = explicit_metric_counterexample()
        self.assertLess(result['operator_product_error'], 1e-14)
        self.assertGreater(result['off_diagonal_mixed_derivative'], .5)
        self.assertEqual(result['coherent_metric'], result['diagonal_metric'])

    def test_claimed_inverse_square_scaling_fails(self):
        low, high = coherence_sum(128, 1.), coherence_sum(256, 1.)
        self.assertGreater(high['scaled_deviation'], 3.9*low['scaled_deviation'])
        self.assertLess(abs(high['ratio_after_leading_rescaling']-continuum_ratio()), .001)
        self.assertLess(continuum_ratio(), .95)
        self.assertGreater(coherence_sum(256)['unrescaled_sum'], 200.)

    def test_positive_gaussian_kernel_also_fails_scaling(self):
        result = coherence_sum(256, 0., 1.)
        limit = continuum_ratio(0., 1.)
        self.assertLess(abs(result['ratio_after_leading_rescaling']-limit), .001)
        self.assertLess(limit, .9)

    def test_general_shape_criterion(self):
        d, o = 2., .7
        a = np.array([[1., .4], [.4, 3.]])
        b = np.array([[.8, -.2], [-.2, .3]])
        np.testing.assert_allclose(normalized_metric_change(d, o, a, b), -(a+b)/(d+o)+a/d)
        np.testing.assert_allclose(normalized_metric_change(d, o, a, o*a/d), 0., atol=1e-15)
        with self.assertRaises(ValueError):
            normalized_metric_change(d, -d, a, b)

    def test_regular_hermitian_signature_and_feature_positivity(self):
        rng = np.random.default_rng(527)
        for size in (2, 3, 7):
            z = rng.normal(size=(size, size))+1j*rng.normal(size=(size, size))
            rho = z @ z.conj().T
            rho /= np.trace(rho)
            z = rng.normal(size=(5, size, size))+1j*rng.normal(size=(5, size, size))
            matrices = z+z.conj().transpose(0, 2, 1)
            result = hermitian_kernel_metrics(rho, matrices[0], matrices[1:])
            self.assertLessEqual(np.linalg.eigvalsh(result['raw_metric']).max(), 1e-12)
            self.assertGreaterEqual(np.linalg.eigvalsh(result['normalized_feature_metric']).min(), -1e-12)

    def test_local_field_rescaling_changes_raw_not_normalized_features(self):
        rho = np.eye(2)/2
        phi = np.eye(2)
        derivatives = np.array([[[0., 1.], [1., 0.]], [[1., 0.], [0., -1.]]])
        baseline = hermitian_kernel_metrics(rho, phi, derivatives)
        # Phi'(x)=a(x)Phi(x), a=2 and da=(.3,-.7) at the tested point.
        changed = hermitian_kernel_metrics(rho, 2*phi, 2*derivatives+np.array([.3, -.7])[:, None, None]*phi)
        self.assertGreater(np.linalg.norm(changed['raw_metric']-baseline['raw_metric']), .1)
        np.testing.assert_allclose(changed['normalized_feature_metric'], baseline['normalized_feature_metric'])

    def test_nonlinear_singular_kernel_is_outside_gram_prescription(self):
        t, x, s, y = sp.symbols('t x s y', real=True)
        interval = -(t-s)**2+(x-y)**2
        # Algebraic D=4 flat-space inverse-propagator check, away from the cone.
        # This is not a distributional Feynman i-epsilon limit calculation.
        propagator = 1/(4*sp.pi**2*interval)
        reconstructed = sp.Matrix(2, 2, lambda i, j:
            sp.simplify(-sp.diff(1/propagator, (t, x)[i], (s, y)[j])/(8*sp.pi**2)))
        self.assertEqual(reconstructed, sp.diag(-1, 1))

    def test_closed_factorization_forces_one_field_direction(self):
        # On support(H), Phi(x)Phi(0)=K(x,0)H fixes Phi(x) uniquely.
        h = np.array([[1., .3], [.3, 1.]])
        values, vectors = np.linalg.eigh(h)
        anchor = (vectors*np.sqrt(values)) @ vectors.T
        coefficients = np.array([1., .4, -1.2])
        fields = np.array([np.linalg.solve(anchor.T, (c*h).T).T for c in coefficients])
        for i, first in enumerate(fields):
            np.testing.assert_allclose(first, coefficients[i]*anchor, atol=1e-15)
            for j, second in enumerate(fields):
                np.testing.assert_allclose(first @ second, coefficients[i]*coefficients[j]*h, atol=1e-15)
        # Adding a common null space does not provide another Hermitian direction.
        anchor = np.pad(anchor, ((0, 1), (0, 1)))
        rho = np.eye(3)/3
        result = hermitian_kernel_metrics(rho, anchor, [2*anchor, -3*anchor])
        self.assertEqual(np.linalg.matrix_rank(result['raw_metric'], tol=1e-12), 1)
        np.testing.assert_allclose(result['normalized_feature_metric'], 0., atol=1e-14)

    def test_compressed_factorization_has_a_hermitian_dilation_escape(self):
        # Retained P has dimension 2; intermediate states lie outside P.
        # V(x)=v(x) tensor sqrt(H), v(x)=(1,x0,x1).
        h = np.array([[1., .3], [.3, 1.]])
        values, vectors = np.linalg.eigh(h)
        root = (vectors*np.sqrt(values)) @ vectors.T

        def field(v):
            coupling = np.kron(np.asarray(v)[:, None], root)
            return np.block([[np.zeros((2, 2)), coupling.T],
                             [coupling, np.zeros((6, 6))]])

        anchor, dx, dy = [field(v) for v in np.eye(3)]
        x, y = np.array([1., .2, -.4]), np.array([1., -.3, .7])
        np.testing.assert_allclose((field(x) @ field(y))[:2, :2], (x @ y)*h, atol=1e-15)
        rho = np.diag([.5, .5, 0., 0., 0., 0., 0., 0.])
        result = hermitian_kernel_metrics(rho, anchor, [dx, dy])
        np.testing.assert_allclose(result['raw_metric'], -np.eye(2))
        np.testing.assert_allclose(result['normalized_feature_metric'], np.eye(2))
        # The operator identity fails outside the retained block, as it must.
        self.assertGreater(np.linalg.norm(anchor @ dx), 1.)

    def test_well_conditioned_first_jet_errors_give_quadratic_feature_bound(self):
        rho, anchor = np.eye(2)/2, np.eye(2)
        x = np.array([[0., 1.], [1., 0.]])
        z = np.diag([1., -1.])
        for epsilon in (1., .1, .01):
            result = local_factorization_bound(rho, anchor,
                [2*anchor+epsilon*x, -3*anchor+epsilon*z], [2., -3.])
            self.assertAlmostEqual(result['largest_feature_eigenvalue'], epsilon**2)
            self.assertAlmostEqual(result['upper_bound'], 2*epsilon**2)

    def test_soft_anchor_evades_unconditioned_derivative_error_bound(self):
        rho = np.eye(3)/3
        x = np.array([[0., 0., 0.], [0., 0., 1.], [0., 1., 0.]])
        z = np.diag([0., 1., -1.])
        for delta in (.1, .01, .001):
            anchor = np.diag([1., delta, delta])
            result = local_factorization_bound(rho, anchor, [x, z], [0., 0.])
            self.assertAlmostEqual(result['squared_product_derivative_error'], 2*delta**2)
            self.assertAlmostEqual(result['largest_feature_eigenvalue'], 2/(1+2*delta**2))
            self.assertLessEqual(result['largest_feature_eigenvalue'], result['upper_bound'])


if __name__ == '__main__':
    unittest.main()
