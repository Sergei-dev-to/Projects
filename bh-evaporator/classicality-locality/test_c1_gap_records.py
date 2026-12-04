import itertools
import unittest

import numpy as np
from numpy.testing import assert_allclose
from scipy.stats import poisson

from c1_gap_records import difference_moments, gap_energies, pulse_records


class GapRecordTests(unittest.TestCase):
    def test_gap_spectrum_and_correct_expansion(self):
        for n in range(1, 6):
            for r in itertools.product(range(3), repeat=n):
                result = gap_energies(r)
                self.assertEqual(result["exact"], result["leading"]+result["correction"])
                self.assertTrue(np.all(np.diff(result["levels"]) > 0))
                self.assertEqual(result["exact"], sum((int(j)**2-(i+1)**2)/2
                                                      for i, j in enumerate(result["levels"])))
        self.assertEqual(gap_energies([0, 0, 1])["exact"], 7.5)

    def test_uniform_sector_bound_is_attained(self):
        n = 5
        for r in itertools.product(range(4), repeat=n):
            weight = np.dot(np.arange(1, n+1), r)
            self.assertLessEqual(abs(gap_energies(r)["correction"]), weight**2/2)
        for count in (1, 2, 10):
            self.assertEqual(gap_energies([count, 0, 0])["correction"], count**2/2)

    def test_poisson_quadratic_variance_by_full_enumeration(self):
        means = np.array([.3, .7, .5])
        linear = np.array([.2, -.6, .1])
        expectation, variance = difference_moments(means, linear)
        states = np.array(list(itertools.product(range(17), repeat=3)))
        probabilities = np.prod(poisson.pmf(states, means), axis=1)
        w = np.minimum.outer(np.arange(1, 4), np.arange(1, 4))/3
        values = states @ linear+np.einsum("bi,ij,bj->b", states, w, states)/2
        self.assertAlmostEqual(np.sum(probabilities), 1., delta=1e-14)
        self.assertAlmostEqual(probabilities @ values, expectation, delta=1e-12)
        self.assertAlmostEqual(probabilities @ (values-expectation)**2, variance, delta=1e-11)
        for t in (.01, .2, 1.):
            overlap = np.sum(probabilities*np.exp(-1j*t*(values-expectation)))
            self.assertLessEqual(np.sqrt(max(0., 1-abs(overlap)**2)), t*np.sqrt(variance)+1e-12)

    def test_pulse_support_symmetry_and_continuum_mean(self):
        result = pulse_records(n=512, time_samples=801)
        self.assertFalse(result["support_overlap"])
        self.assertGreater(result["receiver_mean_lower"], 2.9)
        self.assertLess(result["receiver_mean_lower"], 3.01)
        self.assertGreater(result["receiver_variance"], 0)
        self.assertLess(result["receiver_reflection_error"], 1e-12)
        self.assertLess(result["receiver_mean_asymmetry_bound"], 1e-12)

    def test_invalid_occupations_and_pulse_parameters(self):
        for r in ([], [-1, 0], [.5, 0], [np.nan, 1]):
            with self.assertRaises(ValueError):
                gap_energies(r)
        for kwargs in ({"amplitude": -1}, {"mode_cutoff": 0}, {"n": 16}):
            with self.assertRaises(ValueError):
                pulse_records(**kwargs)

    def test_zero_signal_and_useful_full_unitary_certificate(self):
        empty = pulse_records(n=512, amplitude=0)
        self.assertEqual(empty["state_distance_upper"], 0)
        self.assertEqual(empty["single_error_upper"], .5)
        full = pulse_records(n=262144)
        self.assertLess(full["joint_error_upper"], .000969)

    def test_growing_n_control_and_temporal_sampling(self):
        a = pulse_records(n=4096)
        b = pulse_records(n=8192)
        self.assertLess(b["state_distance_upper"], .51*a["state_distance_upper"])
        c = pulse_records(n=4096, time_samples=801, mode_cutoff=1024)
        self.assertLess(abs(c["receiver_variance"]-a["receiver_variance"]), 1e-13)
        self.assertGreater(c["receiver_mean_lower"], a["receiver_mean_lower"])
        self.assertLess(c["mean_tail_bound"], 1e-12)


if __name__ == "__main__":
    unittest.main()
