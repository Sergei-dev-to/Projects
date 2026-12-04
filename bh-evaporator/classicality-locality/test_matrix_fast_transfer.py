import unittest

import numpy as np

from matrix_fast_transfer import evolve_observables, occupation_basis, sector


class MatrixFastTransferTests(unittest.TestCase):
    def test_basis_and_physical_sector(self):
        self.assertEqual(len(occupation_basis(8)), 495)
        data = sector(8)
        embedding = data["embedding"]
        self.assertEqual(embedding.shape[1], 55)
        np.testing.assert_allclose(embedding.conj().T @ embedding, np.eye(55), atol=1e-14)
        np.testing.assert_allclose(data["charge"] @ embedding, 0, atol=1e-13)
        np.testing.assert_allclose(data["initial"].conj().T @ data["initial"], np.eye(2), atol=1e-14)

    def test_quartic_and_receiver_are_gauge_invariant(self):
        data = sector(8)
        charge, potential = data["charge"], data["quartic_full"]
        np.testing.assert_allclose(charge @ potential - potential @ charge, 0, atol=1e-13)
        receiver = np.diag(data["receiver_number"])
        np.testing.assert_allclose(charge @ receiver - receiver @ charge, 0, atol=1e-13)
        np.testing.assert_allclose(potential, potential.T.conj(), atol=1e-14)
        self.assertGreater(np.linalg.eigvalsh(potential).min(), -1e-12)

    def test_exact_resonant_two_state_matrix(self):
        data = sector(8)
        pair_states = np.zeros((len(data["basis"]), 2))
        for column, occupations in enumerate((((2, 0, 0, 0), (0, 2, 0, 0)),
                                              ((0, 0, 2, 0), (0, 0, 0, 2)))):
            for state in occupations:
                pair_states[data["basis"].index(state), column] = 1 / np.sqrt(2)
        pair_states = data["embedding"].conj().T @ pair_states
        expected = np.array([[1.5, 0.5], [0.5, 1.5]])
        np.testing.assert_allclose(pair_states.conj().T @ data["resonance"] @ pair_states, expected, atol=1e-14)
        np.testing.assert_allclose(data["resonance"] @ pair_states, pair_states @ expected, atol=1e-14)

    def test_resonant_transfer_against_analytic_solution(self):
        scaled = np.array([0, 0.4, 1, 2, np.pi, 2 * np.pi])
        for r in (2, 8):
            rows = evolve_observables(r, 2 * r**2 * scaled, resonant=True)
            np.testing.assert_allclose([row["receiver_error"] for row in rows],
                                       0.5 * np.cos(scaled / 2)**2, atol=1e-12)
            np.testing.assert_allclose([row["receiver_mean_pair"] for row in rows],
                                       2 * np.sin(scaled / 2)**2, atol=1e-12)
            self.assertLess(max(row["norm_error"] for row in rows), 1e-13)

    def test_no_transfer_without_interaction(self):
        rows = evolve_observables(4, [0, 1, 10, 100], interaction=False)
        np.testing.assert_allclose([row["receiver_error"] for row in rows], 0.5, atol=1e-13)
        np.testing.assert_allclose([row["receiver_mean_pair"] for row in rows], 0, atol=1e-13)

    def test_full_dynamics_cutoff_and_resonant_convergence(self):
        scaled = np.array([0.5, 1, 2, np.pi])
        errors = []
        for r in (4, 8):
            rows = evolve_observables(r, 2 * r**2 * scaled)
            fine = evolve_observables(r, 2 * r**2 * scaled, cutoff=10)
            self.assertLess(max(abs(a["receiver_error"] - b["receiver_error"]) for a, b in zip(rows, fine)), 1e-6)
            errors.append(max(abs(row["receiver_error"] - 0.5 * np.cos(u/2)**2) for row, u in zip(rows, scaled)))
        self.assertLess(errors[1], errors[0] / 6)

    def test_transfer_per_fast_period_vanishes(self):
        advantage = [0.5 - evolve_observables(r, [1/r])[0]["receiver_error"] for r in (4, 8, 16)]
        self.assertLess(advantage[1], advantage[0] / 50)
        self.assertLess(advantage[2], advantage[1] / 50)

    def test_asymptotic_transfer_time_independent_of_coupling(self):
        r, time = 8, 128
        a = evolve_observables(r, [time], coupling=0.5, resonant=True)[0]
        b = evolve_observables(r, [time], coupling=2, resonant=True)[0]
        self.assertAlmostEqual(a["receiver_error"], b["receiver_error"], places=11)


if __name__ == "__main__":
    unittest.main()
