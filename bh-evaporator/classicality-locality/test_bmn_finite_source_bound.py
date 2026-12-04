import unittest

import numpy as np
from numpy.testing import assert_allclose
from scipy.stats import poisson

from bmn_finite_source_bound import (
    finite_source_hessian_bound, finite_source_remainder_rate, poisson_rectangle_log_bound,
)
from bmn_finite_source_symbol import finite_source_action_derivatives


class FiniteSourceBoundTests(unittest.TestCase):
    def test_uniform_hessian_bound_including_equal_and_reversed_actions(self):
        for lower, upper, rank in (([2., .1], [2.5, .2], 12),
                                   ([1., 1.], [1.2, 1.3], 18),
                                   ([.2, 2.], [.3, 3.], 12)):
            bound = finite_source_hessian_bound(lower, upper, rank, .8, 2)['hessian']
            for k in np.linspace(lower[0], upper[0], 9):
                for l in np.linspace(lower[1], upper[1], 9):
                    actual = finite_source_action_derivatives(k, l, rank, .8, 2)[2]
                    self.assertTrue(np.all(np.abs(actual) <= bound))
        with self.assertRaises(ValueError):
            finite_source_hessian_bound([.01, .01], [100., 100.], 12)

    def test_rectangle_chernoff_against_exact_probabilities(self):
        lo, hi = np.array([3., 2.]), np.array([30., 20.])
        log_bound, _ = poisson_rectangle_log_bound([8., 5.], [12., 9.], lo, hi)
        for a in (8., 10., 12.):
            for b in (5., 7., 9.):
                inside = np.prod(poisson.cdf(hi, [a, b])-poisson.cdf(lo-1, [a, b]))
                self.assertLessEqual(1-inside, np.exp(log_bound))
        zero, tails = poisson_rectangle_log_bound([0., 0.], [0., 0.], [0., 0.], [1., 1.])
        self.assertEqual(zero, -np.inf)
        self.assertTrue(np.all(tails == -np.inf))

    def test_remainder_and_weighted_complement_against_direct_poisson_sums(self):
        a, b, da, db, rank, margin = 8., 2., .3, .2, 30, .25
        result = finite_source_remainder_rate(a, b, da, db, rank, box_margin=margin)
        value, gradient, _ = finite_source_action_derivatives(a, b, rank)
        for mean_a, mean_b in ((a-da, b-db), (a, b), (a+da, b+db)):
            norm2 = bad2 = 0.
            for k in range(55):
                for l in range(35):
                    probability = poisson.pmf(k, mean_a)*poisson.pmf(l, mean_b)
                    residual = finite_source_action_derivatives(k, l, rank)[0]-value-gradient @ [k-a, l-b]
                    weight = probability*residual**2
                    norm2 += weight
                    if not ((1-margin)*a <= k <= (1+margin)*a and (1-margin)*b <= l <= (1+margin)*b):
                        bad2 += weight
            self.assertLessEqual(np.sqrt(norm2), result['rate'])
            self.assertLessEqual(np.sqrt(bad2), result['bad_rate'])

    def test_large_source_tail_and_margin_validation(self):
        result = finite_source_remainder_rate(4e15, 4e13, 1e3, 1e2, 100000000)
        self.assertLess(result['log_bad'], -1e8)
        self.assertGreater(result['bad_rate'], 0.)
        self.assertTrue(np.isfinite(result['rate']))
        for margin in (0., 1., -1.):
            with self.assertRaises(ValueError):
                finite_source_remainder_rate(8., 2., 0., 0., 30, box_margin=margin)
        assert_allclose(result['hessian_bounds'], result['hessian_bounds'].T)

    def test_same_time_comparison_matches_separate_affine_audit(self):
        from bmn_orbital_calibration_gate import finite_source_affine_audit
        from bmn_relational_pair_gate import relational_pair_bounds

        affine = finite_source_affine_audit()
        full = relational_pair_bounds(100000000, target_half_gap=16., resummed_cap=.02,
                                      finite_source=True, readout_time=affine['before']['time'])
        assert_allclose(full['means'], affine['affine_means'], rtol=2e-13)
        assert_allclose(full['variances'], affine['affine_variances'], rtol=2e-13)
        self.assertLess(full['conditional_error'], .01)
        self.assertTrue(np.all(full['included_source_escape'] < .01))
        assert_allclose(full['resummed_edge_bounds'][:, :2], 0.)
        assert_allclose(full['finite_source_edge_bounds'][:, 2], 0.)

    def test_recalibrated_window_and_proof_rectangle_variation(self):
        from bmn_relational_pair_gate import relational_pair_bounds

        results = [relational_pair_bounds(100000000, target_half_gap=16., resummed_cap=.02,
                                         finite_source=True, source_box_margin=margin)
                   for margin in (.005, .01, .02)]
        for result in results:
            assert_allclose(result['means'], [706.36399177, 738.36399171], rtol=2e-9)
            self.assertLess(result['conditional_error'], .01)
            self.assertTrue(np.all(result['included_source_escape'] < .01))
            self.assertTrue(np.all(result['finite_source_log_bad_bounds'] < -1e8))
        assert_allclose(results[1]['conditional_error'], .00794594234, rtol=2e-8)
        self.assertGreater(results[2]['conditional_error'], results[0]['conditional_error'])

    def test_mutual_point_edge_unchanged_and_configuration_validation(self):
        from bmn_relational_pair_gate import pair_setup, tangent_generators

        old = pair_setup(1000, resummed_cap=.02)
        new = pair_setup(1000, resummed_cap=.02, finite_source=True)
        for branch in (0, 1):
            for before, after in zip(tangent_generators(old, branch, (0., 0., 1.)),
                                      tangent_generators(new, branch, (0., 0., 1.))):
                assert_allclose(before, after, rtol=0., atol=0.)
        with self.assertRaises(ValueError):
            pair_setup(1000, finite_source=True)


if __name__ == '__main__':
    unittest.main()
