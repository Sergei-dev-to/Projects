"""Independent angular, normalization and information-budget checks."""

import unittest

import numpy as np
from scipy.linalg import expm, svdvals

from gravitational_memory_records import (
    angular_norm, mass_thresholds, nonrelativistic_amplitude_squared,
    pair_memory_tensor, record_thresholds, tt_projection,
)
from memory_scale_readout import (
    coherent_completion_error_bound, gaussian_error, triangular_asymmetric_optimum,
)


class GravitationalMemoryRecordTests(unittest.TestCase):
    def test_tt_constraints_and_idempotence(self):
        tensor = np.array([[1., .2, .4], [.2, 2., .1], [.4, .1, -1.]])
        n = np.array([1., 2., 3.])/np.sqrt(14)
        result = tt_projection(tensor, n)
        np.testing.assert_allclose(result @ n, 0, atol=1e-15)
        self.assertAlmostEqual(np.trace(result), 0)
        np.testing.assert_allclose(tt_projection(result, n), result, atol=1e-15)

    def test_angular_integral_against_invariant_formula(self):
        for angle in (.2, .7, np.pi/2):
            value = angular_norm(angle, relativistic=False, order=8)
            self.assertAlmostEqual(value, 16*np.pi/5*np.sin(angle)**2, places=12)

    def test_exact_pair_soft_factor_and_nonrelativistic_limit(self):
        beta = .4
        n = np.array([1., 2., 3.])/np.sqrt(14)
        angle = .7
        axes = (np.array([0., 0., 1.]), np.array([np.sin(angle), 0., np.cos(angle)]))
        energy = 1/np.sqrt(1-beta**2)
        tensor = np.zeros((3, 3))
        for sign, axis in zip((1., -1.), axes):
            for polarity in (1., -1.):
                momentum = polarity*energy*beta*axis
                tensor += sign*np.outer(momentum, momentum)/(energy-n @ momentum)
        np.testing.assert_allclose(tt_projection(tensor, n)/(2*beta**2),
                                   pair_memory_tensor(n, angle, beta), atol=1e-14)
        nr = angular_norm(angle, relativistic=False, order=12)
        exact = angular_norm(angle, beta=.001, order=12)
        self.assertLess(abs(exact/nr-1), 3e-6)

    def test_normalization_from_memory_tensor(self):
        mass, beta, angle = 2.3, .02, .8
        # Set G=hbar=c=1: A^2 = integral |C|^2/(8 pi).
        direct = (8*mass*beta**2)**2*angular_norm(angle, relativistic=False, order=8)/(8*np.pi)
        self.assertAlmostEqual(direct, nonrelativistic_amplitude_squared(mass, beta, angle), places=14)

    def test_threshold_inversion_and_fragment_scaling(self):
        for error in (.01, .05, .2):
            necessary, sufficient = record_thresholds(error)
            self.assertAlmostEqual(coherent_completion_error_bound(necessary), error)
            self.assertAlmostEqual(gaussian_error(sufficient), error)
            self.assertLess(necessary, sufficient)
        limits = mass_thresholds(1, .01, np.pi/2, 4., np.inf)
        many = mass_thresholds(9, .01, np.pi/2, 4., np.inf)
        np.testing.assert_allclose(many, np.asarray(limits)*3)
        for mass, q in zip(limits, record_thresholds(.05)):
            total = nonrelativistic_amplitude_squared(mass, .01, np.pi/2)*triangular_asymmetric_optimum(4., np.inf)
            self.assertAlmostEqual(total, q)
        self.assertEqual(mass_thresholds(1, 0., .5, 4., np.inf), (np.inf, np.inf))

    def test_uhlmann_fidelity_not_square_root_affinity(self):
        size, alpha = 60, .7
        annihilator = np.diag(np.sqrt(np.arange(1, size)), 1)
        displacement = expm(alpha*(annihilator.T-annihilator))
        for thermal_mean in (0., .4, 1.):
            ratio = thermal_mean/(1+thermal_mean)
            probabilities = (1-ratio)*ratio**np.arange(size)
            probabilities /= np.sum(probabilities)
            root = np.diag(np.sqrt(probabilities))
            middle = root @ displacement @ root
            fidelity = np.sum(svdvals(middle))**2
            q = 4*alpha**2/(2*thermal_mean+1)
            self.assertAlmostEqual(fidelity, np.exp(-q/4), places=10)
            affinity = np.trace(middle @ displacement.T)
            if thermal_mean == 0:
                self.assertAlmostEqual(affinity, fidelity, places=12)
                self.assertGreater(abs(affinity-np.sqrt(fidelity)), .1)

    def test_invalid_parameters(self):
        for error in (0, .5, np.nan):
            with self.assertRaises(ValueError):
                record_thresholds(error)
        with self.assertRaises(ValueError):
            pair_memory_tensor([0, 0, 1], .5, 1.)
        with self.assertRaises(ValueError):
            mass_thresholds(0, .1, .5, 4, 8)


if __name__ == "__main__":
    unittest.main()
