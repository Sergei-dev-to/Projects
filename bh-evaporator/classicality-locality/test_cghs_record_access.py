import unittest

import mpmath as mp

from cghs_record_access import (
    collapse_relative_entropy, complete_radiation_relative_entropy,
    error_lower_bound, interval_relative_entropy,
    late_tail_coefficient, outgoing_coordinate_check, ray_coordinate,
    ray_derivative, ray_schwarzian,
)


class TestConformalRecordAccess(unittest.TestCase):
    def test_identity_and_moebius_vacuum(self):
        with mp.workdps(60):
            for scale, bend in ((1, 0), (3, mp.mpf("0.2"))):
                f = lambda x: scale * x / (1 + bend * x) + 7
                fp = lambda x: scale / (1 + bend * x)**2
                result = interval_relative_entropy(f, fp, lambda x: 0, -1, 2)
                self.assertLess(abs(result["relative_entropy"]), mp.mpf("1e-55"))

    def test_thermal_state_known_closed_formula(self):
        with mp.workdps(60):
            k, length, c = mp.mpf("1.3"), mp.mpf("0.7"), 2
            f = lambda x: mp.exp(k * x)
            fp = lambda x: k * mp.exp(k * x)
            result = interval_relative_entropy(f, fp, lambda x: -k*k/2, 0, length, c)
            expected = c*k*k*length*length/144 - c/6*mp.log(
                mp.sinh(k*length/2)/(k*length/2))
            self.assertLess(abs(result["relative_entropy"] - expected), mp.mpf("1e-17"))

    def test_schwarzian_and_relative_ray_map_by_differentiation(self):
        with mp.workdps(50):
            a, b = mp.mpf("0.7"), mp.mpf("2.3")
            for t in (-2, 0, 3):
                f = lambda z: ray_coordinate(z, a)
                numerical = mp.diff(f, t, 3)/mp.diff(f, t) - mp.mpf("1.5")*(mp.diff(f, t, 2)/mp.diff(f, t))**2
                self.assertLess(abs(numerical-ray_schwarzian(t, a)), mp.mpf("1e-45"))
                self.assertLess(abs(mp.diff(f, t)-ray_derivative(t, a)), mp.mpf("1e-45"))
                x = ray_coordinate(t, b)
                mapped = -mp.log1p(b/a * mp.expm1(-x))
                self.assertLess(abs(mapped-ray_coordinate(t, a)), mp.mpf("1e-45"))

    def test_identical_branches(self):
        for start in (-3, 0, 8):
            result = collapse_relative_entropy(2, 2, start)
            self.assertLess(abs(result["relative_entropy"]), mp.mpf("1e-50"))

    def test_independent_outgoing_coordinate_integral(self):
        for a, b, start, end in ((1, 2, -2, 3), (2, 1, 0, 4), (.3, 4, 2, 5)):
            transformed = collapse_relative_entropy(a, b, start, end)["relative_entropy"]
            physical = outgoing_coordinate_check(a, b, start, end)
            self.assertLess(abs(transformed - physical), mp.mpf("1e-48"))

    def test_positivity_and_interval_monotonicity(self):
        for a, b in ((1, 2), (2, 1), (.1, 5)):
            values = [collapse_relative_entropy(a, b, -1, end)["relative_entropy"]
                      for end in (0, 2, 5, None)]
            self.assertTrue(all(v > 0 for v in values))
            self.assertTrue(all(x < y for x, y in zip(values, values[1:])))
            tails = [collapse_relative_entropy(a, b, start)["relative_entropy"]
                     for start in (-1, 0, 2, 4)]
            self.assertTrue(all(x > y for x, y in zip(tails, tails[1:])))

    def test_late_tail_exponent_and_coefficient(self):
        with mp.workdps(60):
            for a, b in ((1, 2), (2, 1), (1, 5)):
                expected = late_tail_coefficient(a, b)
                errors = []
                for start in (4, 6, 8):
                    d = collapse_relative_entropy(a, b, start)["relative_entropy"]
                    errors.append(abs(d*mp.exp(4*start)/expected-1))
                self.assertLess(errors[-1], mp.mpf("0.001"))
                self.assertTrue(all(x > 6*y for x, y in zip(errors, errors[1:])))

    def test_precision_convergence_and_central_charge(self):
        low = collapse_relative_entropy(1, 2, 8, precision=40)["relative_entropy"]
        high = collapse_relative_entropy(1, 2, 8, precision=80)["relative_entropy"]
        self.assertLess(abs(low/high - 1), mp.mpf("1e-18"))
        triple = collapse_relative_entropy(1, 2, 8, central_charge=3)["relative_entropy"]
        self.assertAlmostEqual(float(triple/high), 3, places=13)

    def test_common_clock_origin_relabeling(self):
        with mp.workdps(60):
            shift = mp.mpf("1.7")
            initial = collapse_relative_entropy(1, 2, 3)["relative_entropy"]
            relabeled = collapse_relative_entropy(mp.exp(shift), 2*mp.exp(shift), 3-shift)["relative_entropy"]
            self.assertLess(abs(initial-relabeled), mp.mpf("1e-50"))

    def test_small_interval_coefficient_for_another_map(self):
        with mp.workdps(70):
            a, length = mp.mpf("0.4"), mp.mpf("0.0001")
            f = lambda x: x+a*x**3
            fp = lambda x: 1+3*a*x*x
            sch = lambda x: 6*a/fp(x)-mp.mpf("1.5")*(6*a*x/fp(x))**2
            d = interval_relative_entropy(f, fp, sch, -length, 0)["relative_entropy"]
            expected = a*a*length**4/120
            self.assertLess(abs(d/expected-1), mp.mpf("1e-6"))

    def test_error_bound_and_invalid_inputs(self):
        self.assertEqual(error_lower_bound(0), mp.mpf("0.5"))
        self.assertEqual(error_lower_bound(3), 0)
        for arguments in ((0, 1, 0), (1, -1, 0), (1, 2, mp.inf)):
            with self.assertRaises(ValueError):
                collapse_relative_entropy(*arguments)
        with self.assertRaises(ValueError):
            collapse_relative_entropy(1, 2, 3, end=2)
        with self.assertRaises(ValueError):
            error_lower_bound(-1)

    def test_complete_radiation_closed_form_against_positive_integral(self):
        with mp.workdps(60):
            for ratio in (mp.mpf("0.2"), mp.mpf("0.5"), 1, 2, 8):
                h = 1-1/mp.mpf(ratio)
                integral = mp.quad(lambda v: -mp.log(v)*h*h*v/(1-h*v)**2,
                                   [0, mp.mpf("0.5"), 1])/24
                exact = complete_radiation_relative_entropy(1, ratio)
                self.assertLess(abs(integral-exact), mp.mpf("1e-50"))
                finite = collapse_relative_entropy(1, ratio, -10)["relative_entropy"]
                self.assertLessEqual(finite, exact+mp.mpf("1e-50"))

    def test_complete_radiation_ratio_invariance_and_nearby_branches(self):
        with mp.workdps(60):
            self.assertLess(abs(complete_radiation_relative_entropy(1, 2)
                                - complete_radiation_relative_entropy(3, 6)), mp.mpf("1e-50"))
            epsilon = mp.mpf("1e-6")
            d = complete_radiation_relative_entropy(1, mp.exp(epsilon))
            self.assertLess(abs(d/(epsilon**2/96)-1), mp.mpf("1e-6"))


if __name__ == "__main__":
    unittest.main()
