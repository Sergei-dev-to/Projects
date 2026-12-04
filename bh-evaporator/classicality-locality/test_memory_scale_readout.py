"""Independent checks of the compact memory readout benchmark."""

import unittest

import numpy as np
from scipy.integrate import quad

from memory_scale_readout import (
    averaged_distance_squared, covariance, covariance_row_sum, gaussian_error,
    optimized_distance_squared, pulse_means, scale_covariance, tent_fourier,
    interval_green, triangular_interval_optimum,
    triangular_asymmetric_optimum, coherent_completion_error_bound,
    triangular_curvature_optimum,
)


class MemoryScaleReadoutTests(unittest.TestCase):
    def test_compact_filter_transform(self):
        for scale in (.5, 1., 3.):
            for omega in (0., .3, 2., 7.):
                numerical = 2*quad(
                    lambda u: (1-u/scale)*np.cos(omega*u), 0, scale)[0]
                self.assertAlmostEqual(numerical, tent_fourier(omega, scale), places=12)

    def test_covariance_from_spectral_integral(self):
        cutoff = 2000.
        for s, t in ((1., 1.), (.4, 1.), (1., 3.)):
            numerical = quad(
                lambda w: w*tent_fourier(w, s)*tent_fourier(w, t)/np.pi,
                0, cutoff, epsabs=1e-9, limit=8000)[0]
            tail_bound = 8/(np.pi*s*t*cutoff**2)
            self.assertLess(abs(numerical-scale_covariance(np.log(s/t))),
                            tail_bound+2e-8)

    def test_pulse_response_and_scale_invariance(self):
        means = pulse_means(6, amplitude=1.7, width=.5, first_scale=.75)
        for k, mean in enumerate(means):
            s = .75*2**k
            numerical = 2*quad(
                lambda u: 1.7*(1-u/.5)/.5*(1-u/s), 0, .5)[0]
            self.assertAlmostEqual(mean, numerical, places=12)
        np.testing.assert_allclose(
            means, pulse_means(6, amplitude=1.7, width=5, first_scale=7.5))

    def test_positive_covariance_and_linear_optimization(self):
        cov = covariance(32)
        self.assertGreater(np.linalg.eigvalsh(cov)[0], 0)
        means = pulse_means(32)
        average = averaged_distance_squared(means, cov)
        optimal = optimized_distance_squared(means, cov)
        self.assertGreaterEqual(optimal, average)
        self.assertGreater(average, means[-1]**2/cov[-1,-1])
        self.assertEqual(gaussian_error(0), .5)
        self.assertLess(gaussian_error(optimal), gaussian_error(average))

    def test_log_scale_sum_rule(self):
        integral = 2*quad(scale_covariance, 0, 50, epsabs=1e-10)[0]
        self.assertAlmostEqual(integral, np.pi, places=9)
        coarse = abs(np.log(1.1)*covariance_row_sum(1.1, 1024)-np.pi)
        fine = abs(np.log(1.02)*covariance_row_sum(1.02, 4096)-np.pi)
        self.assertLess(fine, coarse/50)
        self.assertLess(fine, 2e-7)

    def test_logarithmic_growth_not_independent_fragments(self):
        row_sum = covariance_row_sum()
        count = 512
        cov = covariance(count)
        means = pulse_means(count)
        distance = averaged_distance_squared(means, cov)
        self.assertLess(abs(distance/count - 1/row_sum), .004)
        # Overlapping time filters have substantial vacuum correlations.
        self.assertGreater(cov[0, 1]/cov[0, 0], .7)
        self.assertAlmostEqual(means[-1]**2/cov[-1, -1], np.pi/(4*np.log(2)))

    def test_interval_green_normalization(self):
        for duration in (1., 3.):
            for fraction in (0., .3, .8):
                x = fraction*duration
                value = quad(lambda y: interval_green(x, y, duration),
                             -duration, duration, points=[x], epsabs=1e-9)[0]
                self.assertAlmostEqual(value, np.sqrt(duration**2-x*x), places=8)

    def test_interval_optimum_independent_singular_integral(self):
        duration = 2.

        def inner(x):
            return quad(lambda y: (1-abs(y))*interval_green(x, y, duration),
                        -1, 1, points=sorted(set([0., x])), epsabs=1e-8)[0]

        direct = 2*quad(lambda x: (1-x)*inner(x), 0, 1, epsabs=1e-8)[0]
        self.assertAlmostEqual(direct, triangular_interval_optimum(duration), places=8)
        self.assertAlmostEqual(triangular_interval_optimum(1., order=80),
                               triangular_interval_optimum(1., order=160), places=7)

    def test_interval_upper_bound_and_asymptotic_coefficient(self):
        for count in (1, 4, 8, 16):
            value = optimized_distance_squared(pulse_means(count), covariance(count))
            self.assertLess(value, triangular_interval_optimum(2.**(count-1)))
        duration = 1000.
        asymptotic = (np.log(duration)+25/12-np.log(2)/3)/np.pi
        self.assertLess(abs(triangular_interval_optimum(duration)-asymptotic), 1e-7)

    def test_asymmetric_interval_translation_and_saturation(self):
        for duration in (1., 2., 10.):
            self.assertAlmostEqual(triangular_interval_optimum(duration),
                                   triangular_asymmetric_optimum(duration, duration), places=12)
        before, after = 2., 5.
        center, radius = (after-before)/2, (after+before)/2

        def inner(x):
            return quad(lambda y: (1-abs(y))*interval_green(x-center, y-center, radius),
                        -1, 1, points=sorted(set([0., x])), epsabs=1e-8)[0]

        direct = quad(lambda x: (1-abs(x))*inner(x), -1, 1, points=[0], epsabs=1e-8)[0]
        self.assertAlmostEqual(direct, triangular_asymmetric_optimum(before, after), places=8)
        values = [triangular_asymmetric_optimum(4., t) for t in (4., 16., 64., 1024., np.inf)]
        self.assertTrue(np.all(np.diff(values) > 0))
        self.assertLess(values[-1]-values[0], np.log(2)/np.pi+.01)
        self.assertAlmostEqual(triangular_asymmetric_optimum(4., 1e8), values[-1], places=7)

    def test_quantum_error_bracket_and_explicit_completion(self):
        # A compensating pulse centered at -6 lies outside access u > -4.
        distance = 6.
        cutoff = 2000.
        number = quad(lambda w: tent_fourier(w, 1.)**2
                      * 4*np.sin(w*distance/2)**2 / (4*np.pi*w),
                      0, cutoff, epsabs=1e-9, limit=8000)[0]
        optimum = triangular_asymmetric_optimum(4., np.inf)
        self.assertLess(optimum/4, number)
        lower = coherent_completion_error_bound(optimum)
        self.assertGreater(lower, 0)
        self.assertLess(lower, gaussian_error(optimum))
        self.assertEqual(coherent_completion_error_bound(0), .5)

    def test_curvature_constraint_loss_from_independent_integral(self):
        for before, after in ((1., 1.), (2., 5.), (4., 30.)):
            moment = quad(lambda u: (1-abs(u))*np.sqrt((u+before)*(after-u)),
                          -1, 1, points=[0], epsabs=1e-10)[0]
            representer_norm = np.pi*(before+after)**2/8
            expected = triangular_asymmetric_optimum(before, after)-moment**2/representer_norm
            actual = triangular_curvature_optimum(before, after)
            self.assertAlmostEqual(actual, expected, places=8)
            self.assertGreater(actual, 0)
            self.assertLess(actual, triangular_asymmetric_optimum(before, after))

    def test_curvature_constraint_against_finite_filter_optimization(self):
        count = 8
        means, cov = pulse_means(count), covariance(count)
        areas = 2.**np.arange(count)
        inverse_means = np.linalg.solve(cov, means)
        inverse_areas = np.linalg.solve(cov, areas)
        coefficients = inverse_means-inverse_areas*(areas @ inverse_means)/(areas @ inverse_areas)
        self.assertAlmostEqual(areas @ coefficients, 0, places=12)
        finite_value = (means @ coefficients)**2/(coefficients @ cov @ coefficients)
        self.assertGreater(finite_value, 0)
        self.assertLess(finite_value, triangular_curvature_optimum(128., 128.))

    def test_curvature_fixed_start_limit_and_symmetric_loss(self):
        limit = triangular_asymmetric_optimum(4., np.inf)
        self.assertEqual(triangular_curvature_optimum(4., np.inf), limit)
        self.assertLess(abs(triangular_curvature_optimum(4., 1e9)-limit), 2e-8)
        large = 1e5
        loss = triangular_interval_optimum(large)-triangular_curvature_optimum(large, large)
        self.assertAlmostEqual(loss, 2/np.pi, places=10)


if __name__ == "__main__":
    unittest.main()
