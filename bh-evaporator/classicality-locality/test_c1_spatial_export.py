import itertools
import unittest

import numpy as np
from numpy.testing import assert_allclose
from scipy.linalg import expm

from c1_spatial_export import (bump, bump_derivatives, classical_edges, evolve,
                               experiment, fold_time, initial_orbitals,
                               number_distribution)


class SpatialExportTests(unittest.TestCase):
    def test_initial_exterior_full_reduced_state_is_equal(self):
        x, minus = initial_orbitals(128, .2, sign=-1)
        _, plus = initial_orbitals(128, .2, sign=1)
        outside = np.abs(x) > .7
        assert_allclose(minus[outside], plus[outside], atol=0)
        assert_allclose(minus.conj().T@minus, np.eye(minus.shape[1]), atol=1e-14)
        assert_allclose(number_distribution(minus, outside), number_distribution(plus, outside), atol=1e-13)

    def test_fft_against_dense_nearest_neighbor_evolution(self):
        sites, hbar, time = 24, .4, .17
        _, initial = initial_orbitals(sites, hbar)
        dx = 2*np.pi/sites
        shift = np.roll(np.eye(sites), 1, axis=0)
        h = hbar*hbar/dx**2*(np.eye(sites)-(shift+shift.T)/2)
        direct = expm(-1j*h*time/hbar)@initial
        assert_allclose(evolve(initial, hbar, time), direct, atol=1e-13)
        assert_allclose(evolve(evolve(initial, hbar, time), hbar, -time), initial, atol=1e-13)

    def test_count_distribution_against_fock_determinants(self):
        rng = np.random.default_rng(85)
        v, _ = np.linalg.qr(rng.normal(size=(8, 3))+1j*rng.normal(size=(8, 3)))
        mask = np.array([True, True, False, False, True, False, False, False])
        direct = np.zeros(4)
        for occupied in itertools.combinations(range(8), 3):
            direct[sum(mask[list(occupied)])] += abs(np.linalg.det(v[list(occupied)]))**2
        assert_allclose(number_distribution(v, mask), direct, atol=2e-14)

    def test_derivatives_and_classical_folding(self):
        x = np.linspace(-.65, .65, 31)
        step = 1e-5
        first, second = bump_derivatives(x, .7)
        assert_allclose(first, (bump(x+step,.7)-bump(x-step,.7))/(2*step), atol=1e-7)
        assert_allclose(second, (bump(x+step,.7)-2*bump(x,.7)+bump(x-step,.7))/step**2, atol=1e-5)
        for sign in (-1, 1):
            self.assertLess(fold_time(sign), .5)
            self.assertEqual(len(classical_edges(1.2, 0, sign)), 2)
        self.assertGreater(len(classical_edges(1.2, .5, -1)), 2)

    def test_new_two_region_records(self):
        early = experiment(sites=1024, hbar=.025, time=0, center=1.2)
        late = experiment(sites=1024, hbar=.025, time=.5, center=1.2)
        for record in early["readouts"]:
            self.assertAlmostEqual(record["equal_prior_error"], .5)
        for record in late["readouts"]:
            self.assertLess(record["equal_prior_error"], .05)
        assert_allclose(late["readouts"][0]["conditional_errors"],
                        late["readouts"][1]["conditional_errors"], atol=1e-12)

    def test_fixed_count_threshold(self):
        errors = []
        for sign in (-1, 1):
            x, v = initial_orbitals(4096, .0125, sign=sign)
            p = number_distribution(evolve(v, .0125, .5), np.abs(x-1.2) < .3)
            errors.append(p[:17].sum() if sign == -1 else p[17:].sum())
        assert_allclose(errors, [.0001432753204572, .0051858455289432], atol=1e-11)
        self.assertLess(sum(errors)/2, .0027)


if __name__ == "__main__":
    unittest.main()
