import unittest

import numpy as np
from scipy.integrate import quad

from matrix_invariant_readout import (
    information_lower_bound, invariant_binary_error, invariant_fisher,
    log_omega_score, momentum_cdf, momentum_pdf,
)


class MatrixInvariantReadoutTests(unittest.TestCase):
    def test_normalization_and_moments(self):
        for omega in (1, 1.001, 2, 10):
            moments = [quad(lambda s: s**power * momentum_pdf(s, 1, omega), 0, np.inf)[0]
                       for power in range(3)]
            self.assertAlmostEqual(moments[0], 1, places=9)
            self.assertAlmostEqual(moments[1], 0.5 + omega, places=9)
            self.assertAlmostEqual(moments[2] - moments[1]**2, 0.5 + omega**2, places=8)

    def test_pdf_from_independent_convolution(self):
        for omega in (1, 1.7, 5):
            for s in (0.1, 1, 4):
                # Substitute z=u^2 in the Gamma(1/2,1) convolution.
                actual = quad(lambda u: 2 / np.sqrt(np.pi) * np.exp(-u*u)
                              * np.exp(-(s - u*u) / omega) / omega, 0, np.sqrt(s))[0]
                self.assertAlmostEqual(actual, momentum_pdf(s, 1, omega), places=12)

    def test_score_by_finite_difference(self):
        step = 1e-5
        for omega in (1.01, 1.4, 10):
            for s in (0.01, 0.3, 3, 15):
                actual = (np.log(momentum_pdf(s, 1, omega * np.exp(step)))
                          - np.log(momentum_pdf(s, 1, omega * np.exp(-step)))) / (2 * step)
                self.assertAlmostEqual(actual, log_omega_score(s, 1, omega), places=8)

    def test_score_mean_and_information_bounds(self):
        for ratio in (1, 1.01, 1.1, 2, 10, 100):
            mean = quad(lambda t: ratio * momentum_pdf(t * ratio, 1, ratio)
                        * log_omega_score(t * ratio, 1, ratio), 0, np.inf)[0]
            self.assertAlmostEqual(mean, 0, places=9)
            information = invariant_fisher(1, ratio)
            self.assertGreaterEqual(information, information_lower_bound(1, ratio) - 1e-9)
            self.assertLessEqual(information, 1 + 1e-9)
        self.assertAlmostEqual(invariant_fisher(1, 1), 2 / 3, places=10)

    def test_cdf_and_scale_covariance(self):
        for omega in (1, 2, 10):
            for s in (0.3, 3, 10):
                integral = quad(lambda z: momentum_pdf(z, 1, omega), 0, s)[0]
                self.assertAlmostEqual(integral, momentum_cdf(s, 1, omega), places=10)
                self.assertAlmostEqual(momentum_pdf(s, 1, omega), 3 * momentum_pdf(3*s, 3, 3*omega), places=12)

    def test_rotational_invariance_and_sample_distribution(self):
        rng = np.random.default_rng(20260906)
        p = rng.normal(size=(100000, 3)) * np.sqrt([0.5, 2, 2])
        rotation, _ = np.linalg.qr(rng.normal(size=(3, 3)))
        if np.linalg.det(rotation) < 0:
            rotation[:, 0] *= -1
        s = np.sum(p*p, axis=1)
        np.testing.assert_allclose(np.sum((p @ rotation)**2, axis=1), s, rtol=1e-13)
        for threshold in (0.5, 2, 5, 10):
            self.assertLess(abs(np.mean(s < threshold) - momentum_cdf(threshold, 1, 4)), 0.006)

    def test_binary_readout(self):
        self.assertAlmostEqual(invariant_binary_error(1, 2, 2), 0.5, places=9)
        self.assertAlmostEqual(invariant_binary_error(1, 100, 200), 0.375, places=4)
        self.assertAlmostEqual(invariant_binary_error(1, 2, 4), invariant_binary_error(1, 4, 2), places=12)


if __name__ == "__main__":
    unittest.main()
