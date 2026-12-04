import unittest

import mpmath as mp
import numpy as np
from numpy.testing import assert_allclose
from scipy.stats import poisson

from bmn_leading_orbit_shape import leading_shape
from bmn_relational_pair_gate import pair_setup, relational_pair_bounds
from bmn_resummed_orbit_bound import (
    bad_sector_log_bound, continued_resummed_action, poisson_raw_moment,
    resummed_action_derivatives, resummed_remainder_rate,
)


class ResummedOrbitalBoundTests(unittest.TestCase):
    def test_gradient_hessian_against_high_precision_differentiation(self):
        with mp.workdps(45):
            for k, l in ((3., .1), (10., 2.), (2., 1.4)):
                def h(carrier, counter):
                    return -36*mp.mpf('.13')/(6*carrier)**mp.mpf('3.5')*counter**2*mp.hyp2f1(
                        mp.mpf('3.5'), mp.mpf('5.5'), 3, counter/carrier)
                value, gradient, hessian = resummed_action_derivatives(k, l, .13)
                assert_allclose(value, float(h(k, l)), rtol=2e-13)
                assert_allclose(gradient, [float(mp.diff(h, (k, l), order))
                                           for order in ((1, 0), (0, 1))], rtol=2e-13)
                assert_allclose(hessian, [[float(mp.diff(h, (k, l), (2, 0))),
                                           float(mp.diff(h, (k, l), (1, 1)))],
                                          [float(mp.diff(h, (k, l), (1, 1))),
                                           float(mp.diff(h, (k, l), (0, 2)))]], rtol=2e-13)

    def test_hessian_bounds_on_convex_good_sector(self):
        bound = resummed_remainder_rate(30., .3, .5, .01, .13, cap=.03)
        for k in np.linspace(.95*30, 300, 13):
            for ratio in np.linspace(0., .03, 9):
                hessian = resummed_action_derivatives(k, k*ratio, .13)[2]
                self.assertTrue(np.all(abs(hessian) <= bound['hessian_bounds']*(1+2e-14)))

    def test_raw_moments_through_eight(self):
        k = np.arange(120)
        for mean in (0., .3, 3., 12.):
            for order in range(9):
                assert_allclose(poisson_raw_moment(mean, order),
                                np.sum(poisson.pmf(k, mean)*k.astype(float)**order), rtol=2e-13, atol=1e-14)

    def test_union_tail_against_direct_joint_probabilities(self):
        k, l = np.arange(250), np.arange(100)
        for a, b, floor, cap in ((30., 1., 20., .15), (100., 2., 80., .07), (5., 0., 2., .5)):
            probabilities = np.outer(poisson.pmf(k, a), poisson.pmf(l, b))
            bad = (k[:, None] < floor) | (l[None, :] > cap*k[:, None])
            actual = np.sum(probabilities*bad)
            log_union = bad_sector_log_bound(a, b, floor, cap)[0]
            self.assertLessEqual(actual, np.exp(log_union)+1e-15)

    def test_full_remainder_and_weighted_bad_sector(self):
        k, l = np.arange(160), np.arange(80)
        a, b, da, db, c7, floor, cap = 25., .3, 1., .1, .13, .95*25, .04
        bound = resummed_remainder_rate(a, b, da, db, c7, cap=cap)
        h = continued_resummed_action(k[:, None], l[None, :], c7, floor, cap)
        self.assertTrue(np.all(np.isfinite(h)))
        value, gradient, _ = resummed_action_derivatives(a, b, c7)
        tangent = value+gradient[0]*(k[:, None]-a)+gradient[1]*(l[None, :]-b)
        bad = (k[:, None] < floor) | (l[None, :] > cap*k[:, None])
        for actual_a in (a-da, a+da):
            for actual_b in (b-db, b+db):
                probabilities = np.outer(poisson.pmf(k, actual_a), poisson.pmf(l, actual_b))
                squared = probabilities*(h-tangent)**2
                self.assertLessEqual(np.sqrt(np.sum(squared)), bound['rate'])
                self.assertLessEqual(np.sqrt(np.sum(squared*bad)), bound['bad_rate'])
                self.assertGreater(np.sum(squared*bad), 0.)

    def test_finite_mass_symbol_and_singular_sector_continuation(self):
        r, epsilon, c7 = 12., 1.2, 35*8/384
        for eta in (.5, .9):
            a, b = eta*r*r/6, eta*epsilon*epsilon/6
            h = resummed_action_derivatives(a, b, c7*eta**1.5)[0]
            assert_allclose(h, -c7*epsilon**4/r**7*leading_shape(epsilon**2/r**2), rtol=2e-14)
        with self.assertRaises(ValueError):
            resummed_action_derivatives(1., 1., 1.)
        self.assertTrue(np.isfinite(continued_resummed_action(0., 100., 1., 1., .02)))
        with self.assertRaises(ValueError):
            pair_setup(100, include_ellipse6=True, resummed_cap=.02)

    def test_conditional_receiver_and_cap_variation(self):
        results = [relational_pair_bounds(100000000, target_half_gap=16., resummed_cap=cap)
                   for cap in (.015, .02, .03)]
        for result in results:
            self.assertLess(result['conditional_error'], .01)
            self.assertLess(max(result['included_source_escape']), .01)
            self.assertTrue(np.all(result['resummed_log_bad_bounds'] < -1e10))
            assert_allclose(result['means'], results[1]['means'], rtol=1e-14)
        assert_allclose(results[1]['conditional_error'], .00827940889655, rtol=2e-10)

    def test_underflow_is_not_reported_as_zero_tail_norm(self):
        result = resummed_remainder_rate(1e15, 1e13, 1., 1., 1., cap=.02)
        self.assertLess(result['log_bad'], -1e10)
        self.assertGreater(result['bad_rate'], 0.)
        self.assertLess(result['bad_rate'], 1e-290)


if __name__ == '__main__':
    unittest.main()
