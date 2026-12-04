"""Unitary dilation, fresh-history records, and effective transport checks."""
import unittest

import numpy as np
from scipy.linalg import expm

from dynamic_records import (
    append_record_round, basis_bits, channel_step, configuration_generator,
    hopping_hamiltonian, public_response, record_overlap, record_vectors,
    dense_phase_couplings, scan, system_unitary,
)
from record_graph_null import energies, graph_couplings


class DynamicRecordTests(unittest.TestCase):
    def test_hopping_against_pauli_matrices(self):
        n = 3
        x = np.array([[0, 1], [1, 0]])
        y = np.array([[0, -1j], [1j, 0]])

        def embed(operator, site):
            result = np.ones((1, 1))
            for i in range(n):
                result = np.kron(result, operator if i == site else np.eye(2))
            return result

        xs, ys = [embed(x, i) for i in range(n)], [embed(y, i) for i in range(n)]
        coupling = graph_couplings(n, "complete")
        expected = sum(coupling[i, j] * (xs[i] @ xs[j] + ys[i] @ ys[j]) / 2
                       for i in range(n) for j in range(i + 1, n))
        np.testing.assert_allclose(hopping_hamiltonian(coupling), expected)

    def test_writer_as_explicit_controlled_rotation_unitary(self):
        n, copies, theta = 2, 2, 0.41
        environment_dim = 2**(n * copies)
        rotation = np.array([[np.cos(theta), -np.sin(theta)],
                             [np.sin(theta), np.cos(theta)]])
        writer = np.eye(2**n * environment_dim)
        bits = basis_bits(n)
        for copy in range(copies):
            for site in range(n):
                projector = np.diag(bits[:, site])
                environment_rotation = np.ones((1, 1))
                for ancilla in range(n * copies):
                    environment_rotation = np.kron(
                        environment_rotation,
                        rotation if ancilla == copy * n + site else np.eye(2),
                    )
                gate = (np.kron(np.eye(2**n) - projector, np.eye(environment_dim))
                        + np.kron(projector, environment_rotation))
                writer = gate @ writer
        np.testing.assert_allclose(writer.T @ writer, np.eye(len(writer)), atol=1e-14)
        records = record_vectors(n, copies, theta)
        for label in range(2**n):
            initial = np.zeros(len(writer))
            initial[label * environment_dim] = 1
            expected = np.zeros((2**n, environment_dim))
            expected[label] = records[label]
            np.testing.assert_allclose(writer @ initial, expected.ravel(), atol=1e-14)

    def test_two_round_global_purification_matches_reduced_channel(self):
        n, copies = 3, 2
        unitary = system_unitary(graph_couplings(n, "path"), 0.4, 0.9)
        rng = np.random.default_rng(712)
        initial = rng.normal(size=2**n) + 1j * rng.normal(size=2**n)
        initial /= np.linalg.norm(initial)
        for theta in (0.0, 0.31, np.pi / 2):
            records = record_vectors(n, copies, theta)
            overlap = record_overlap(n, copies, theta)
            np.testing.assert_allclose(records @ records.T, overlap, atol=1e-14)
            amplitudes = initial[:, None]
            rho = np.outer(initial, initial.conj())
            old_record_state = None
            for step in range(2):
                amplitudes = append_record_round(amplitudes, unitary, records)
                rho = channel_step(rho, unitary, overlap)
                np.testing.assert_allclose(amplitudes @ amplitudes.conj().T, rho, atol=1e-13)
                self.assertAlmostEqual(float(np.linalg.norm(amplitudes)**2), 1)
                if step == 0:
                    old_record_state = amplitudes.T @ amplitudes.conj()
                else:
                    tensor = amplitudes.reshape(2**n, records.shape[1], records.shape[1])
                    marginal = np.einsum("sab,scb->ac", tensor, tensor.conj())
                    np.testing.assert_allclose(marginal, old_record_state, atol=1e-13)

    def test_perfect_records_store_changing_markov_histories(self):
        n, copies = 2, 2
        unitary = system_unitary(graph_couplings(n, "path"), 0.4, 0.9)
        records = record_vectors(n, copies, np.pi / 2)
        initial = 2  # |10>
        amplitudes = np.eye(2**n, dtype=complex)[:, initial:initial + 1]
        for _ in range(2):
            amplitudes = append_record_round(amplitudes, unitary, records)
        transition = np.abs(unitary)**2
        changed = 0.0
        record_dim = records.shape[1]
        for first in range(2**n):
            for second in range(2**n):
                first_record = int(f"{first:0{n}b}" * copies, 2)
                second_record = int(f"{second:0{n}b}" * copies, 2)
                probability = float((np.abs(amplitudes[:, first_record * record_dim + second_record])**2).sum())
                expected = transition[second, first] * transition[first, initial]
                self.assertAlmostEqual(probability, expected, places=13)
                if first != second:
                    changed += probability
        self.assertGreater(changed, 0.01)

    def test_perfect_writer_exposes_classical_bits_not_phase_basis(self):
        records = record_vectors(1, 2, np.pi / 2)
        # The first fragment distinguishes |0> from |1>; inputs |+> and |->
        # give identical environmental states after tracing out the source.
        zero, one = records
        self.assertAlmostEqual(float(abs(np.vdot(zero, one))), 0)
        environment_states = []
        for sign in (1, -1):
            amplitude = np.array([zero, sign * one]) / np.sqrt(2)
            environment_states.append(amplitude.T @ amplitude.conj())
        np.testing.assert_allclose(*environment_states, atol=1e-14)

    def test_markov_phase_blindness_for_every_classical_input(self):
        n = 4
        coupling = graph_couplings(n, "path")
        unitary = system_unitary(coupling, 0.4)
        dressed = system_unitary(coupling, 0.4, 0.9)
        overlap = record_overlap(n, 2, np.pi / 2)
        transition = np.abs(unitary)**2
        np.testing.assert_allclose(transition.sum(axis=0), 1, atol=1e-14)
        np.testing.assert_allclose(transition, np.abs(dressed)**2, atol=1e-14)
        for initial in range(2**n):
            rho = np.zeros((2**n, 2**n), dtype=complex)
            rho[initial, initial] = 1
            target = np.diag(transition[:, initial])
            np.testing.assert_allclose(channel_step(rho, dressed, overlap), target, atol=1e-14)

    def test_one_particle_mixture_formula_and_finite_time_bound(self):
        n, copies, theta = 4, 2, 1.3
        unitary = system_unitary(graph_couplings(n, "complete"), 0.4, 0.9)
        eta = np.cos(theta)**(2 * copies)
        vector = np.zeros(2**n, dtype=complex)
        vector[1 << np.arange(n)] = np.array([1, 1j, -0.5, 0.8j])
        vector /= np.linalg.norm(vector)
        rho = np.outer(vector, vector.conj())
        evolved = unitary @ rho @ unitary.conj().T
        overlap = record_overlap(n, copies, theta)
        np.testing.assert_allclose(channel_step(rho, unitary, overlap),
                                   eta * evolved + (1 - eta) * np.diag(np.diag(evolved)), atol=1e-14)
        perfect = rho.copy()
        for count in range(1, 7):
            rho = channel_step(rho, unitary, overlap)
            perfect = channel_step(perfect, unitary, record_overlap(n, copies, np.pi / 2))
            distance = float(np.abs(np.linalg.eigvalsh(rho - perfect)).sum() / 2)
            self.assertLessEqual(distance, min(1, count * eta) + 1e-13)

    def test_classical_local_generator_convergence(self):
        n = 4
        for graph in ("path", "complete"):
            coupling = graph_couplings(n, graph)
            hamiltonian = hopping_hamiltonian(coupling)
            generator = configuration_generator(hamiltonian)
            np.testing.assert_allclose(generator.sum(axis=0), 0, atol=1e-14)
            errors = []
            for dt in (0.1, 0.05):
                transition = np.abs(expm(-1j * dt * hamiltonian))**2
                errors.append(np.max(np.abs((transition - np.eye(2**n)) / dt**2 - generator)))
            self.assertLess(errors[1], 0.26 * errors[0])
            response_generator = public_response(generator, n)
            expected = coupling**2
            np.fill_diagonal(expected, -expected.sum(axis=1))
            np.testing.assert_allclose(response_generator, expected, atol=1e-14)

    def test_phase_blindness_depends_on_separated_pulses(self):
        n, dt = 4, 0.4
        coupling = graph_couplings(n, "path")
        bare = system_unitary(coupling, dt)
        simultaneous = expm(-1j * dt * (
            hopping_hamiltonian(coupling) + 0.9 * np.diag(energies(dense_phase_couplings(n)))
        ))
        self.assertGreater(float(np.max(np.abs(np.abs(bare)**2 - np.abs(simultaneous)**2))), 1e-5)

    def test_dense_population_transfer_survives_perfect_records(self):
        n, epsilon = 5, 0.2
        path, complete = graph_couplings(n, "path"), graph_couplings(n, "complete")
        coupling = (1 - epsilon) * path + epsilon * complete
        response = public_response(configuration_generator(hopping_hamiltonian(coupling)), n)
        nonedge = (path == 0) & ~np.eye(n, dtype=bool)
        np.testing.assert_allclose(response[nonedge], (epsilon / (n - 1))**2, atol=1e-14)

    def test_scan_contains_both_classical_and_coherent_controls(self):
        result = scan()
        self.assertEqual(len(result["locality_cases"]), 24)
        self.assertEqual(len(result["dynamic_cases"]), 45)
        perfect = [r for r in result["dynamic_cases"] if r["theta_over_pi"] == 0.5]
        self.assertLess(max(r["max_tv_from_markov"] for r in perfect), 1e-10)
        unrecorded = [r for r in result["dynamic_cases"] if r["theta_over_pi"] == 0.0]
        self.assertGreater(max(r["max_tv_from_markov"] for r in unrecorded), 0.01)
        self.assertGreater(max(r["path_phase_sensitivity_max_tv"] for r in unrecorded), 0.01)


if __name__ == "__main__":
    unittest.main()
