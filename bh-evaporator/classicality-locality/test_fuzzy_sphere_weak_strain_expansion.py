import unittest
import numpy as np
from numpy.testing import assert_allclose
from fuzzy_sphere_quantum_chart import chart, geometry, sphere_point
from fuzzy_sphere_weak_strain_expansion import coefficients, check
from fuzzy_sphere_receiver_covariance import plateau_jacobian
from fuzzy_sphere_receiver_admission import block_smearing
from fuzzy_sphere_physical_modes import hermitian_basis


class WeakStrainExpansionTests(unittest.TestCase):
    def test_coefficient_orders_and_exact_potential(self):
        for n in (2, 3):
            samples = check(n)['samples']
            for key in ('metric_coefficient_error', 'divergence_coefficient_error', 'scalar_coefficient_error'):
                ratio = samples[1][key]/samples[2][key]
                self.assertTrue(1.7 < ratio < 2.3, (n, key, ratio))
            self.assertLess(max(s['potential_polynomial_error'] for s in samples), 1e-13)

    def test_no_linear_metric_and_divergence_of_quadratic_coefficient(self):
        c = chart(3)
        rng = np.random.default_rng(925)
        xi = rng.normal(size=len(c['matrices']))
        xi /= np.linalg.norm(xi)
        coeff = coefficients(3, xi)
        step = 1e-5
        divergence = np.zeros(len(xi))
        for j, direction in enumerate(np.eye(len(xi))):
            plus = coefficients(3, xi+step*direction)['metric2']
            minus = coefficients(3, xi-step*direction)['metric2']
            divergence += ((plus-minus)/(2*step))[j]
        assert_allclose(divergence, coeff['divergence2'], atol=1e-10)
        q0 = sphere_point(c, 1.)
        derivative = (geometry(c, q0+step*xi)['inverse_metric']-
                      geometry(c, q0-step*xi)['inverse_metric'])/(2*step)
        assert_allclose(derivative, 0., atol=1e-9)

    def test_source_map_nonlinearity_starts_at_second_fluctuation_order(self):
        x = np.diag([-1.5, -.5, .5, 1.5]).astype(complex)
        basis = hermitian_basis(4)
        coordinates = np.random.default_rng(108).normal(size=len(basis))
        coordinates /= np.linalg.norm(coordinates)
        direction = np.einsum('p,pij->ij', coordinates, basis)
        errors = []
        for lam in (.04, .02, .01):
            epsilon = .7*lam
            def source(y):
                return y+np.expm1(epsilon)*block_smearing(y, (1, 2))
            derivative = np.einsum('p,pij->ij',
                plateau_jacobian(x, (1, 2), epsilon) @ coordinates, basis)
            normalized_remainder = (source(x+lam*direction)-source(x)-lam*derivative)/lam
            errors.append(np.linalg.norm(normalized_remainder))
        self.assertTrue(3.8 < errors[-2]/errors[-1] < 4.2, errors)


if __name__ == '__main__':
    unittest.main()
