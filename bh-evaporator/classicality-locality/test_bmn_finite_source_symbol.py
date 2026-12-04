import unittest

import mpmath as mp
import numpy as np
from numpy.testing import assert_allclose
from scipy.integrate import quad

from bmn_finite_source_symbol import (
    finite_source_instantaneous_symbol, finite_source_orbit_symbol, instantaneous_spectral_sum,
    finite_source_action_derivatives, finite_source_action_growth_bound,
)
from bmn_radial_orbit_vertex import mass_vertices


class FiniteSourceSymbolTests(unittest.TestCase):
    def test_spectrum_against_general_matrix_mass_operators(self):
        for n, r, v in ((1, 3., .4), (2, 4., .8), (3, 4., 1.)):
            total = 0j
            for sector, weight in (('boson', 1), ('fermion', -.5), ('ghost', -2)):
                constant, _, _, velocity, _ = mass_vertices(n, sector)
                matrix = constant+r*r*np.eye(len(constant))+1j*v*velocity
                total += weight*np.sum(np.sqrt(np.linalg.eigvals(matrix)))
            assert_allclose(complex(instantaneous_spectral_sum(n, r, v)), total, atol=2e-12)

    def test_large_rank_limit_at_fixed_source_extent_ratio(self):
        errors = []
        for n in (1000, 2000):
            exact = float(instantaneous_spectral_sum(n, 1.2*n, .25*n).real)
            leading = finite_source_instantaneous_symbol(n, 1.2*n, .25*n)
            errors.append(abs(exact/leading-1))
        self.assertLess(errors[0], 1e-4)
        assert_allclose(errors[1]/errors[0], .25, rtol=2e-4)

    def test_closed_orbital_average_against_angular_integration(self):
        for n, r, e in ((12, 3., .6), (12, 3., 3.), (18, 1., 2.)):
            def integrand(theta):
                r2 = max(0., r*r+e*e+2*r*e*np.cos(theta))
                v2 = max(0., r*r+e*e-2*r*e*np.cos(theta))/36
                return finite_source_instantaneous_symbol(n, np.sqrt(r2), np.sqrt(v2))
            average = quad(integrand, 0., 2*np.pi, epsabs=1e-13, epsrel=1e-12)[0]/(2*np.pi)
            assert_allclose(finite_source_orbit_symbol(n, r, e), average, rtol=2e-11, atol=1e-14)

    def test_finite_source_regularizes_equal_actions_and_matches_quartic(self):
        self.assertTrue(np.isfinite(finite_source_orbit_symbol(12, 3., 3.)))
        assert_allclose(finite_source_orbit_symbol(12, 3., 2.), finite_source_orbit_symbol(12, 2., 3.))
        self.assertEqual(finite_source_orbit_symbol(12, 3., 0.), 0.)
        n, r, e = 12, 3., 3e-5
        point = -35*n/384*e**4/r**7
        expected_ratio = (1+(n/6/r)**2)**-5.5
        assert_allclose(finite_source_orbit_symbol(n, r, e)/point, expected_ratio, rtol=2e-9)

    def test_action_derivatives_against_high_precision_closed_average(self):
        with mp.workdps(45):
            for n, k, l, eta, count in ((12, 3., .2, .8, 1), (18, 2., 2., .9, 2),
                                       (8, .3, 2., .6, 1)):
                def value(x, y):
                    a = mp.mpf(n)/6
                    u, w = 6*x/(mp.mpf(eta)*a*a), 6*y/(mp.mpf(eta)*a*a)
                    s = (u+w+1+mp.sqrt((u-w)**2+2*(u+w)+1))/2
                    return -35*n*count/(384*a**3)*u*u*w*w/s**mp.mpf('5.5')*mp.hyp2f1(
                        mp.mpf('3.5'), mp.mpf('5.5'), 3, u*w/s**2)
                actual, gradient, hessian = finite_source_action_derivatives(k, l, n, eta, count)
                assert_allclose(actual, float(value(mp.mpf(k), mp.mpf(l))), rtol=2e-12)
                expected_gradient = [float(mp.diff(value, (k, l), orders)) for orders in ((1, 0), (0, 1))]
                expected_hessian = [[float(mp.diff(value, (k, l), orders)) for orders in row]
                                    for row in (((2, 0), (1, 1)), ((1, 1), (0, 2)))]
                assert_allclose(gradient, expected_gradient, rtol=2e-11, atol=1e-17)
                assert_allclose(hessian, expected_hessian, rtol=2e-10, atol=1e-17)

    def test_action_boundaries_and_reduced_mass_normalization(self):
        for k, l in ((0., 0.), (2., 0.), (0., 2.), (3., .5)):
            value, gradient, hessian = finite_source_action_derivatives(k, l, 12, .8, 2)
            expected = 2*finite_source_orbit_symbol(12, np.sqrt(6*k/.8), np.sqrt(6*l/.8))
            assert_allclose(value, expected, rtol=2e-12)
            self.assertTrue(np.all(np.isfinite(hessian)))
            if k == 0 or l == 0:
                assert_allclose(gradient, 0.)
                shifted = finite_source_action_derivatives(k+1e-8, l+1e-8, 12, .8, 2)[2]
                assert_allclose(hessian, shifted, rtol=2e-6, atol=2e-9)
        with self.assertRaises(ValueError):
            finite_source_action_derivatives(-1., 2., 12)

    def test_global_polynomial_growth_bound(self):
        for n in (2, 12, 100):
            for u in (0., .01, 1., 100.):
                for w in (0., .01, 1., 100.):
                    k, l = u*(n/6)**2/6, w*(n/6)**2/6
                    actual = abs(finite_source_orbit_symbol(n, np.sqrt(6*k), np.sqrt(6*l)))
                    bound = finite_source_action_growth_bound(k, l, n)
                    self.assertLessEqual(actual, bound+1e-30)
        bounds = finite_source_action_growth_bound(np.array([0., 1.]), np.array([2., 3.]), 12)
        self.assertEqual(bounds.shape, (2,))
        with self.assertRaises(ValueError):
            finite_source_action_growth_bound(1., -1., 12)

    def test_source_tangent_preserves_free_total_center_and_finite_rank_remainder(self):
        from bmn_orbital_calibration_gate import finite_source_tangent_generators
        from bmn_relational_pair_gate import pair_setup

        setup = pair_setup(1000, resummed_cap=.02)
        center = np.array([np.sqrt(1000), 1., 1.])
        for branch in (0, 1):
            for matrix in finite_source_tangent_generators(setup, branch):
                assert_allclose(matrix, matrix.T, atol=1e-35)
                self.assertLess(np.linalg.norm(matrix @ center), 1e-15*np.linalg.norm(matrix)*np.linalg.norm(center))
            n = 1000//(branch+1)
            classical = -385*1000*n*n/27648*setup['eta']**2.5
            residual = -385*1000/55296*setup['eta']**2.5
            assert_allclose(setup['c9'][branch, 0]-classical, residual, rtol=1e-9)

    def test_finite_source_affine_signal_correction_persists_at_large_rank(self):
        from bmn_orbital_calibration_gate import finite_source_affine_audit

        first, second = [finite_source_affine_audit(rank) for rank in (100000000, 10000000000)]
        assert_allclose(first['affine_means'], [782.08905118, 817.51957974], rtol=2e-9)
        assert_allclose(first['affine_variances'], 1., atol=2e-12)
        self.assertGreater(first['affine_gap_ratio'], 1.10)
        assert_allclose(first['affine_mean_shifts'], second['affine_mean_shifts'], rtol=2e-6)


if __name__ == '__main__':
    unittest.main()
