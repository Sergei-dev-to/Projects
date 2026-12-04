import unittest
import numpy as np
from numpy.testing import assert_allclose
from fuzzy_sphere_shared_operator import parts, derivative, cap_silent_source
from fuzzy_sphere_receiver_covariance import batch_hessian
from fuzzy_sphere_physical_modes import physical_modes
from fuzzy_sphere_diagonal_chain import stiffness


class SharedOperatorTests(unittest.TestCase):
    def test_cap_silent_source_has_fixed_bandwidth_and_silent_caps(self):
        for n in (6, 10, 20):
            x = np.zeros((3, n, n), complex)
            x[2] = np.diag(np.arange(n)-(n-1)/2)
            u = cap_silent_source(x)
            diagonal = np.diag(u[2]).real
            assert_allclose(diagonal[[0, 1, n-2, n-1]], 0., atol=1e-13)
            assert_allclose(np.trace(u[2]), 0., atol=1e-13)
            self.assertAlmostEqual(np.linalg.norm(u), 1/np.sqrt(2.))
            values, modes = np.linalg.eigh(stiffness(n))
            assert_allclose(modes[:, values > 30.0001].T @ diagonal, 0., atol=1e-13)
            if n == 6:
                assert_allclose(diagonal, (0., 0., -.5, .5, 0., 0.))

    def test_exact_identity_at_generic_matrices(self):
        rng = np.random.default_rng(527)
        for n in (2, 4):
            x = rng.normal(size=(3, n, n))+1j*rng.normal(size=(3, n, n))
            x += x.conj().transpose(0, 2, 1)
            a = rng.normal(size=(5, 3, n, n))+1j*rng.normal(size=(5, 3, n, n))
            a += a.conj().transpose(0, 1, 3, 2)
            assert_allclose(sum(parts(x, a, .7).values()), batch_hessian(x, a, .7), atol=2e-12)

    def test_sphere_curvature_vanishes_and_physical_laplace_agrees(self):
        m = physical_modes(3)
        a = np.einsum('da,dijk->aijk', m['transverse'], m['vectors'])
        p = parts(m['background'], a)
        assert_allclose(p['curvature'], 0., atol=1e-13)
        assert_allclose(p['gauge'], 0., atol=1e-13)
        assert_allclose(p['laplace'], batch_hessian(m['background'], a, 1.), atol=1e-12)

    def test_source_derivative_and_projected_gauge_cancellation(self):
        for profile in ('localized', 'quadrupole'):
            d = derivative(4, profile)
            assert_allclose(d['native'], sum(d['components'].values()), atol=1e-12)
            assert_allclose(d['components']['gauge'], 0., atol=1e-12)
            self.assertGreater(np.linalg.norm(d['components']['curvature']), .1)
            step = 1e-4
            finite = (batch_hessian(d['background']+step*d['source'], d['basis'], 1.)-
                      batch_hessian(d['background']-step*d['source'], d['basis'], 1.))/(2*step)
            projected = np.einsum('aijk,bikj->ab', d['basis'], finite).real
            assert_allclose(projected, d['native'], atol=1e-9)


if __name__ == '__main__':
    unittest.main()
