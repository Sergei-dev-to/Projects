"""Selection checks for the existing unitary-record/Zeno mechanism.

These are small algebraic controls, not a new emergent-geometry simulation.
"""
import unittest

import numpy as np
from scipy.linalg import expm

from record_zeno_geometry import (
    collision_overlap, collision_records, dephasing_rates,
    effective_generator, liouvillian,
)


def edge_readouts(edges):
    return np.array([[(state >> edge) & 1 for edge in range(edges)]
                     for state in range(2**edges)], dtype=float)


def flip_hamiltonian(edges, amplitude):
    hamiltonian = np.zeros((2**edges, 2**edges))
    for state in range(2**edges):
        for edge in range(edges):
            hamiltonian[state ^ (1 << edge), state] = amplitude
    return hamiltonian


def regular_graph_controls():
    cube = np.zeros((8, 8))
    cliques = np.zeros((8, 8))
    for first in range(8):
        for second in range(8):
            cube[first, second] = (first ^ second).bit_count() == 1
            cliques[first, second] = first != second and first // 4 == second // 4
    return cube, cliques


class RecordStabilizationGateTests(unittest.TestCase):
    def test_record_overlap_counts_changed_edges_not_graph_distance(self):
        readouts = edge_readouts(3)
        gamma, dt = 2.3, .01
        records = collision_records(readouts, gamma, dt)
        overlap = collision_overlap(readouts, gamma, dt)
        np.testing.assert_allclose(records @ records.T, overlap, atol=1e-14)
        for first in range(8):
            for second in range(8):
                changed = (first ^ second).bit_count()
                expected = np.cos(np.sqrt(2 * gamma * dt))**changed
                self.assertAlmostEqual(overlap[first, second], expected)

    def test_all_single_edge_flips_have_identical_rates_and_exit_times(self):
        edges, amplitude, gamma = 6, .3, 10.
        rates = dephasing_rates(edge_readouts(edges), gamma)
        generator = effective_generator(flip_hamiltonian(edges, amplitude), rates)
        expected = 2 * amplitude**2 / gamma
        for state in range(2**edges):
            for edge in range(edges):
                self.assertAlmostEqual(generator[state ^ (1 << edge), state], expected)
        np.testing.assert_allclose(np.diag(generator), -edges * expected)
        np.testing.assert_allclose(generator, generator.T)
        np.testing.assert_allclose(generator @ np.ones(2**edges), 0., atol=1e-15)

    def test_full_reduced_generator_is_unital_even_with_energy_splittings(self):
        hamiltonian = flip_hamiltonian(2, .3) + np.diag([0., .2, -.7, 1.])
        rates = dephasing_rates(edge_readouts(2), 5.)
        identity = np.eye(4).ravel(order="F")
        np.testing.assert_allclose(liouvillian(hamiltonian, rates) @ identity, 0., atol=1e-15)
        generator = effective_generator(hamiltonian, rates)
        np.testing.assert_allclose(generator, generator.T)
        np.testing.assert_allclose(generator @ np.ones(4), 0., atol=1e-15)

    def test_finite_recording_period_does_not_select_starting_graph(self):
        edges, amplitude, dt = 3, .7, .15
        unitary = expm(-1j * dt * flip_hamiltonian(edges, amplitude))
        # A perfect edge record removes off-diagonals after this unitary.
        transition = np.abs(unitary)**2
        expected_return = np.cos(amplitude * dt)**(2 * edges)
        np.testing.assert_allclose(np.diag(transition), expected_return, atol=1e-14)
        np.testing.assert_allclose(transition.sum(axis=0), 1., atol=1e-14)
        np.testing.assert_allclose(transition.sum(axis=1), 1., atol=1e-14)

    def test_dephasing_can_assist_detuned_transitions(self):
        amplitude, detuning = .01, 1.
        hamiltonian = np.array([[detuning / 2, amplitude],
                                [amplitude, -detuning / 2]])
        jump_rates = [effective_generator(
            hamiltonian, dephasing_rates(edge_readouts(1), gamma))[1, 0]
            for gamma in (.1, 1., 10.)]
        self.assertGreater(jump_rates[1], jump_rates[0])
        self.assertGreater(jump_rates[1], jump_rates[2])
        self.assertAlmostEqual(jump_rates[0], jump_rates[2])

    def test_record_scrambling_preserves_source_state_but_hides_single_fragments(self):
        hadamard = np.array([[1., 1.], [1., -1.]]) / np.sqrt(2)
        cnot = np.array([[1., 0., 0., 0.], [0., 1., 0., 0.],
                         [0., 0., 0., 1.], [0., 0., 1., 0.]])
        unitary = cnot @ np.kron(hadamard, np.eye(2)) @ cnot
        records = np.eye(4)[:, [0, 3]]
        encoded = unitary @ records
        np.testing.assert_allclose(encoded.T @ encoded, records.T @ records, atol=1e-14)
        # Source coherence is multiplied by this unchanged Gram matrix.
        for column in range(2):
            amplitude = encoded[:, column].reshape(2, 2)
            np.testing.assert_allclose(amplitude @ amplitude.T, np.eye(2) / 2, atol=1e-14)
            np.testing.assert_allclose(amplitude.T @ amplitude, np.eye(2) / 2, atol=1e-14)
        self.assertEqual(records[0, 0], 1.)
        self.assertEqual(records[3, 1], 1.)

    def test_oscillator_backreaction_can_prefer_disconnected_clusters(self):
        cube, cliques = regular_graph_controls()
        for adjacency in (cube, cliques):
            np.testing.assert_array_equal(adjacency.sum(axis=0), np.full(8, 3))
            self.assertEqual(adjacency.sum() / 2, 12)
        cube_spectrum = np.linalg.eigvalsh(3 * np.eye(8) - cube)
        cluster_spectrum = np.linalg.eigvalsh(3 * np.eye(8) - cliques)
        np.testing.assert_allclose(cube_spectrum, [0, 2, 2, 2, 4, 4, 4, 6], atol=1e-14)
        np.testing.assert_allclose(cluster_spectrum, [0, 0, 4, 4, 4, 4, 4, 4], atol=1e-14)
        cube_energy = .5 * np.sqrt(1 + cube_spectrum).sum()
        cluster_energy = .5 * np.sqrt(1 + cluster_spectrum).sum()
        self.assertLess(cluster_energy, cube_energy)
        self.assertAlmostEqual(cluster_energy, 1 + 3 * np.sqrt(5))
        self.assertAlmostEqual(cube_energy, (1 + 3*np.sqrt(3) + 3*np.sqrt(5) + np.sqrt(7))/2)


if __name__ == "__main__":
    unittest.main()
