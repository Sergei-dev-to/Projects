from fractions import Fraction
from math import factorial
import unittest

import numpy as np
from numpy.testing import assert_allclose
from scipy.stats import poisson

from bmn_leading_orbit_shape import (
    leading_shape, leading_shape_series_coefficient, leading_shape_tail_bound,
    published_potential_average,
)
from bmn_orbital_calibration_gate import orbital_calibration_audit
from bmn_relational_pair_gate import (
    ellipse6_coefficient_data, ellipse6_remainder_rate, poisson_sixth_bounds,
)


class OrbitalCalibrationTests(unittest.TestCase):
    def test_closed_shape_against_published_angular_potential(self):
        for q in (.01, .1, .3, .6):
            assert_allclose(published_potential_average(q), 35/384*q**4*leading_shape(q*q), rtol=3e-10)
        self.assertEqual(Fraction(35, 384)*leading_shape_series_coefficient(1), Fraction(2695, 4608))
        self.assertEqual(Fraction(35, 384)*leading_shape_series_coefficient(2), Fraction(35035, 16384))

    def test_positive_series_tail_bounds_including_derivatives(self):
        for x in (.01, .2, .6):
            for n in (2, 5, 10):
                for d in (0, 1, 2):
                    partial = sum(float(leading_shape_series_coefficient(j))*factorial(j)/factorial(j-d)
                                  *x**(j-d) for j in range(d, n+1))
                    full = leading_shape(x, d)
                    tolerance = 1e-11*max(1., full)
                    self.assertGreaterEqual(full-partial, -tolerance)
                    self.assertLessEqual(full-partial, leading_shape_tail_bound(x, n, d)+tolerance)

    def test_finite_mass_cubic_normalization_and_derivatives(self):
        r, epsilon, d9 = 12., 1.2, 2695*8/4608
        for eta in (.5, .9):
            a, b = eta*r*r/6, eta*epsilon*epsilon/6
            h, first, second_abs = ellipse6_coefficient_data(a, d9*eta**1.5)
            assert_allclose(h*b**3, -d9*epsilon**6/r**9, rtol=1e-14)
            assert_allclose(first, -4.5*h/a)
            assert_allclose(second_abs, 4.5*5.5*abs(h)/a**2)

    def test_sixth_moments_and_cubic_remainder_against_poisson_sum(self):
        k = np.arange(80)
        a, b, da, db, d9 = 3.3, .7, .4, .2, .04
        for initial, shift in ((a, da), (b, db)):
            centered, raw = poisson_sixth_bounds(initial, shift)
            for actual in (initial-shift, initial+shift):
                probabilities = poisson.pmf(k, actual)
                self.assertLessEqual(np.sum(probabilities*(k-initial)**6), centered+1e-9)
                self.assertLessEqual(np.sum(probabilities*k**6), raw+1e-9)
        bound = ellipse6_remainder_rate(a, b, da, db, d9)
        h, first, _ = ellipse6_coefficient_data(a, d9)
        exact_h = ellipse6_coefficient_data(np.maximum(k, .95*a), d9)[0][:, None]*k[None, :]**3
        linear = h*(3*b*b*k[None, :]-2*b**3)+first*b**3*(k[:, None]-a)
        for actual_a in (a-da, a+da):
            for actual_b in (b-db, b+db):
                probabilities = np.outer(poisson.pmf(k, actual_a), poisson.pmf(k, actual_b))
                self.assertLessEqual(np.sqrt(np.sum(probabilities*(exact_h-linear)**2)), bound)

    def test_old_threshold_fails_but_recalibrated_restricted_model_survives(self):
        result = orbital_calibration_audit()
        self.assertEqual(result['before']['time'], result['after']['time'])
        self.assertGreater(result['old_rule_error_lower_bound'], .497)
        self.assertLess(result['after']['conditional_error'], .01)
        self.assertLess(max(result['after']['included_source_escape']), .009)
        assert_allclose(result['after']['conditional_error'], .008176776519, rtol=2e-9)
        assert_allclose(result['mean_shifts'], 72.36814588, atol=2e-7)

    def test_calibration_shift_does_not_vanish_at_larger_rank(self):
        small = orbital_calibration_audit(100000000)
        large = orbital_calibration_audit(10000000000)
        assert_allclose(large['mean_shifts'], small['mean_shifts'], rtol=3e-8)
        self.assertGreater(large['old_rule_error_lower_bound'], .499)


if __name__ == '__main__':
    unittest.main()
