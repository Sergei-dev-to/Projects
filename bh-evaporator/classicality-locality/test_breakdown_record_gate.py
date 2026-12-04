import unittest

import numpy as np
from numpy.testing import assert_allclose
from scipy.linalg import expm

from breakdown_record_gate import (
    hamiltonian, evolve, trail_state, position_probabilities, spin_density,
    discrimination_error, mixed_ready_spin_states, readiness_error_floor,
    gauss_diagonals,
)


class BreakdownRecordTests(unittest.TestCase):
    def test_hamiltonian_and_independent_dense_evolution(self):
        matrix = hamiltonian(4, .7, .3).toarray()
        assert_allclose(matrix, matrix.conj().T)
        assert_allclose(evolve(4, 1.4, .7, .3), expm(-1.4j*matrix)[:, 0], atol=1e-13)
        self.assertAlmostEqual(np.linalg.norm(evolve(5, 3.2)), 1)
        charges = gauss_diagonals(4)
        constrained = hamiltonian(4).toarray()
        assert_allclose(charges.sum(axis=0), 1)
        for charge in charges:
            assert_allclose((charge[:, None]-charge[None, :])*constrained, 0)
        self.assertGreater(np.linalg.norm((charges[0, :, None]-charges[0, None, :])*matrix), .1)

    def test_exact_trail_subspace_and_native_records(self):
        for length, time in ((3, .8), (5, 2.1), (8, 3.8)):
            state = evolve(length, time)
            assert_allclose(state, trail_state(length, time), atol=1e-13)
            charges = gauss_diagonals(length)
            assert_allclose(charges[0]*state, state, atol=1e-13)
            assert_allclose(charges[1:]*state[None, :], 0, atol=1e-13)
            position = position_probabilities(state, length)
            for site in range(1, length):
                probability = sum(position[site:])
                density = spin_density(state, length, [site])
                assert_allclose(density, np.diag([1-probability, probability]), atol=1e-13)
                self.assertAlmostEqual(discrimination_error(density), (1-probability)/2)

    def test_joint_record_failures_are_correlated(self):
        length, last = 7, 3
        state = evolve(length, 2.7)
        density = spin_density(state, length, range(1, last+1))
        probability = sum(position_probabilities(state, length)[last:])
        self.assertAlmostEqual(density[-1, -1].real, probability)
        marginals = [spin_density(state, length, [s])[1, 1].real for s in range(1, last+1)]
        self.assertGreater(abs(probability-np.prod(marginals)), .001)

    def test_free_propagation_has_no_spin_records(self):
        state = evolve(7, 2.4, kappa=0, hopping=1)
        self.assertGreater(sum(position_probabilities(state, 7)[3:]), .5)
        for site in range(1, 7):
            self.assertAlmostEqual(discrimination_error(spin_density(state, 7, [site])), .5)

    def test_a_ready_up_spin_blocks_forward_crossing(self):
        for blocker in (1, 2, 4):
            state = evolve(6, 4., ready_mask=1 << (blocker-1))
            self.assertLess(sum(position_probabilities(state, 6)[blocker:]), 1e-24)

    def test_mixed_readiness_bound_with_full_mixture(self):
        probability = .17
        passive = np.diag([1-probability, probability])
        for time in (.7, 2.3, 4.):
            densities = mixed_ready_spin_states(5, time, probability)
            for site, density in enumerate(densities, 1):
                assert_allclose(density, np.diag(np.diag(density)), atol=1e-13)
                self.assertGreaterEqual(discrimination_error(density, passive)+1e-12,
                                        readiness_error_floor(site, probability))

    def test_uniform_perturbation_bound_and_validation(self):
        for length in (3, 5, 7):
            hopping, time = .03, 1.8
            difference = hamiltonian(length, hopping=hopping)-hamiltonian(length)
            self.assertLessEqual(np.linalg.norm(difference.toarray(), 2), 2*hopping+1e-12)
            self.assertLessEqual(np.linalg.norm(evolve(length, time, hopping=hopping)
                                               -trail_state(length, time)), 2*hopping*time)
        with self.assertRaises(ValueError):
            hamiltonian(1)
        with self.assertRaises(ValueError):
            spin_density(evolve(3, .1), 3, [0])


if __name__ == '__main__':
    unittest.main()
