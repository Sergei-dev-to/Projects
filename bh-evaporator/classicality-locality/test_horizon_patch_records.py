"""Independent spatial, spectral, and state-discrimination checks."""
import math
import unittest

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import quad
from scipy.special import factorial

from horizon_patch_records import (
    Pulse, gaussian_error, helstrom_error, memory_profile, patch_readout,
    radial_field, radial_fraction, ramp_rate, ramp_transform, sector_fraction,
    temporal_readout,
)


class HorizonPatchTests(unittest.TestCase):
    def test_exact_profile_solves_maxwell_constraint(self):
        d0, delta, q = 1.7, 0.13, 0.8
        for r in (0.1, 0.6, 2.0, 7.0):
            step = 1e-5
            derivative = ((r + step) * memory_profile(r + step, d0, delta, q)
                          - (r - step) * memory_profile(r - step, d0, delta, q)) / (2 * step)
            expected = -(radial_field(r, d0 + delta, q) - radial_field(r, d0, q))
            self.assertAlmostEqual(derivative / r, expected, delta=2e-10)

    def test_small_displacement_limit_and_normalization(self):
        d0, delta, q = 2.0, 1e-6, 0.7
        for r in (0.2, 1.0, 4.0):
            linear = 2 * q * d0 * delta * r / (np.pi * (d0**2 + r**2)**2)
            self.assertAlmostEqual(memory_profile(r, d0, delta, q) / linear, 1, delta=2e-6)
        # Independent radial integral of the squared linearized profile.
        integral = quad(lambda r: 2 * np.pi * r *
                        (2 * q * d0 * r / (np.pi * (d0**2 + r**2)**2))**2,
                        0, np.inf)[0]
        self.assertAlmostEqual(integral, 2 * q**2 / (3 * np.pi * d0**2), places=11)

    def test_aperture_fractions_against_quadrature(self):
        total = quad(lambda u: u**3 / (1 + u**2)**4, 0, np.inf)[0]
        for radius in (0.1, 0.5, 1, 2, 10):
            fraction = quad(lambda u: u**3 / (1 + u**2)**4, 0, radius)[0] / total
            self.assertAlmostEqual(float(radial_fraction(radius)), fraction, places=11)
        self.assertAlmostEqual(sector_fraction(0.5, 2, 2 * np.pi), 0.792)
        self.assertAlmostEqual(8 * sector_fraction(0.5, 2, np.pi / 4), 0.792)

    def test_fourier_transform_against_direct_integral(self):
        start, width = 1.2, 0.7
        for omega in (0, 0.1, np.pi / width, 8, 30):
            real = quad(lambda v: ramp_rate(v, start, width) * np.cos(omega * v),
                        start, start + width)[0]
            imag = quad(lambda v: ramp_rate(v, start, width) * np.sin(omega * v),
                        start, start + width)[0]
            self.assertAlmostEqual(abs(ramp_transform(omega, start, width) - real - 1j * imag),
                                   0, places=12)

    def test_temporal_mean_and_spacelike_patch_independence(self):
        pulse = Pulse()
        result = temporal_readout(pulse)
        for index, (start, width, sign) in enumerate(((1, 1, -1), (6, 1, 1))):
            mean = sign * 2 * quad(lambda v: ramp_rate(v, start, width)**2,
                                   start, start + width)[0]
            self.assertAlmostEqual(mean, result["mean_difference_per_spatial_norm"][index])
        # Horizon covariance has a transverse delta: disjoint spatial
        # supports multiply the whole temporal covariance by zero.
        masks = np.eye(4)
        cov = np.kron(masks @ masks.T, result["covariance_per_spatial_norm"])
        np.testing.assert_array_equal(cov[:2, 2:4], np.zeros((2, 2)))

    def test_covariance_cross_term_against_position_space(self):
        pulse = Pulse()
        result = temporal_readout(pulse, cutoff=512, oversampling=64)
        nodes, weights = leggauss(100)
        v, w = 1 + (nodes + 1) / 2, 6 + (nodes + 1) / 2
        kernel = (-ramp_rate(v, 1, 1)[:, None] * ramp_rate(w, 6, 1)[None, :]
                  / (np.pi * (v[:, None] - w[None, :])**2))
        direct = float(weights @ kernel @ weights / 4)
        self.assertAlmostEqual(result["covariance_per_spatial_norm"][0][1], direct, delta=2e-8)

    def test_refinement_positivity_and_quadrature_bound(self):
        pulse = Pulse(off_start=18, off_width=4)
        coarse = temporal_readout(pulse)
        fine = temporal_readout(pulse, cutoff=512, oversampling=64)
        for key in ("norm_per_spatial_norm", "mahalanobis_squared_per_spatial_norm"):
            self.assertLess(abs(coarse[key] / fine[key] - 1), 1e-4)
        self.assertGreater(np.linalg.eigvalsh(fine["covariance_per_spatial_norm"]).min(), 0)
        self.assertGreater(fine["homodyne_efficiency"], 0)
        self.assertLess(fine["homodyne_efficiency"], 1)

    def test_affine_translation_and_scaling(self):
        original = temporal_readout(Pulse())
        shifted = temporal_readout(Pulse(on_start=4, off_start=9))
        scaled = temporal_readout(Pulse(on_start=3, on_width=3, off_start=18, off_width=3))
        for result in (shifted, scaled):
            for key in ("norm_per_spatial_norm", "mahalanobis_squared_per_spatial_norm"):
                self.assertAlmostEqual(result[key], original[key], places=10)

    def test_helstrom_against_fock_density_matrices(self):
        n = 1.7
        indices = np.arange(40)
        coherent = np.exp(-n / 2) * n**(indices / 2) / np.sqrt(factorial(indices))
        rho = np.outer(coherent, coherent)
        rho[0, 0] -= 1
        trace_distance = np.abs(np.linalg.eigvalsh(rho)).sum() / 2
        self.assertAlmostEqual(float(helstrom_error(n)), (1 - trace_distance) / 2, places=12)
        self.assertEqual(float(helstrom_error(0)), 0.5)

    def test_gaussian_error_against_probability_integral(self):
        for d2 in (0, 1, 4, 16):
            error = quad(lambda z: np.exp(-z * z / 2) / np.sqrt(2 * np.pi),
                         math.sqrt(d2) / 2, np.inf)[0]
            self.assertAlmostEqual(float(gaussian_error(d2)), error, places=12)

    def test_pooling_is_not_redundancy(self):
        result = patch_readout(32, [0.1] * 8, 0.47)
        self.assertEqual(result["finite_filter_readable_patch_count"], 0)
        self.assertLess(result["pooled_filter_error"], 0.001)
        self.assertTrue(all(np.array(result["finite_filter_errors"]) >=
                            np.array(result["ideal_patch_errors"])))

    def test_same_visibility_different_records(self):
        distributed = patch_readout(64, [0.792 / 8] * 8, 0.47)
        concentrated = patch_readout(64, [0.792] + [0] * 7, 0.47)
        self.assertEqual(distributed["visibility_without_field_recovery"],
                         concentrated["visibility_without_field_recovery"])
        self.assertAlmostEqual(distributed["pooled_filter_error"], concentrated["pooled_filter_error"])
        self.assertEqual(distributed["finite_filter_readable_patch_count"], 8)
        self.assertEqual(concentrated["finite_filter_readable_patch_count"], 1)

    def test_invalid_inputs(self):
        for action in (lambda: Pulse(on_width=0), lambda: Pulse(off_start=1.5),
                       lambda: sector_fraction(2, 1, 1),
                       lambda: patch_readout(1, [0.6, 0.6], 0.5),
                       lambda: memory_profile(1, 1, -2)):
            with self.assertRaises(ValueError):
                action()


if __name__ == "__main__":
    unittest.main()
