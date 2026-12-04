import unittest

import numpy as np

from gravitational_scattering_records import (
    balanced_triple, concatenate, phase, trace_distance,
)
from scattering_readout_audit import (
    contact_readout_bound, contact_support_mode, controlled_memory_output,
    ideal_pair_formula, ideal_pair_readout, population_distance,
    rank_one_unitary, scattered_probabilities,
    active_mode_readout_bound, angular_concentration_matrix,
)


class ScatteringReadoutTests(unittest.TestCase):
    def test_diagonal_scattering_cannot_read_phase_record(self):
        rng = np.random.default_rng(710)
        amplitudes = rng.normal(size=5) + 1j * rng.normal(size=5)
        amplitudes /= np.linalg.norm(amplitudes)
        alternate = amplitudes * np.exp(1j * rng.normal(size=5))
        carriers = [np.outer(a, a.conj()) for a in (amplitudes, alternate)]
        memory_vector = np.ones(3) / np.sqrt(3)
        memory = np.outer(memory_vector, memory_vector)
        phases = rng.normal(size=(5, 3)) * 7
        outputs = [controlled_memory_output(rho, memory, phases) for rho in carriers]
        self.assertGreater(trace_distance(*carriers), .1)
        np.testing.assert_allclose(outputs[0], outputs[1], atol=1e-14)
        unitary = np.diag(np.exp(1j * phases.ravel()))
        full = unitary @ np.kron(carriers[0], memory) @ unitary.conj().T
        direct = np.trace(full.reshape(5, 3, 5, 3), axis1=0, axis2=2)
        np.testing.assert_allclose(outputs[0], direct, atol=1e-14)

    def test_noncommuting_rotation_can_enable_readout(self):
        plus, minus = np.array([1, 1]) / np.sqrt(2), np.array([1, -1]) / np.sqrt(2)
        hadamard = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
        carriers = [np.outer(hadamard @ a, (hadamard @ a).conj()) for a in (plus, minus)]
        memory = np.ones((2, 2)) / 2
        outputs = [controlled_memory_output(rho, memory, np.array([[0, 0], [0, np.pi]])) for rho in carriers]
        self.assertAlmostEqual(trace_distance(*outputs), 1)

    def test_contact_unitarity_and_dense_probability_check(self):
        rng = np.random.default_rng(19)
        mode = contact_support_mode(.01, 5)
        unitary = rank_one_unitary(mode, .7)
        np.testing.assert_allclose(unitary.conj().T @ unitary, np.eye(len(mode)), atol=1e-14)
        vector = rng.normal(size=len(mode)) + 1j * rng.normal(size=len(mode))
        vector /= np.linalg.norm(vector)
        state = np.outer(vector, vector.conj())
        direct = np.diag(unitary @ state @ unitary.conj().T).real
        np.testing.assert_allclose(scattered_probabilities(state, mode, .7), direct, atol=1e-14)

    def test_ideal_exact_three_region_formula(self):
        for width in (.001, .1, .6):
            for scattering_phase in (.1, .7, np.pi):
                for preparation_phase in (0, .4, 1.3):
                    self.assertAlmostEqual(ideal_pair_readout(width, scattering_phase, preparation_phase),
                                           ideal_pair_formula(width, scattering_phase, preparation_phase))

    def test_narrow_support_bound_for_arbitrary_phase_states(self):
        rng = np.random.default_rng(194)
        mode = contact_support_mode(.001, 5)
        for _ in range(20):
            amplitudes = rng.uniform(.1, 1, len(mode) - 1)
            amplitudes /= np.linalg.norm(amplitudes)
            states = []
            for _branch in range(2):
                vector = np.append(amplitudes * np.exp(1j * rng.uniform(-np.pi, np.pi, len(amplitudes))), 0)
                states.append(np.outer(vector, vector.conj()))
            eigenphase = rng.uniform(0, 2 * np.pi)
            self.assertLessEqual(population_distance(states, mode, eigenphase),
                                 contact_readout_bound(2 * .001 / np.pi, eigenphase) + 1e-14)

    def test_support_bound_changes_the_physical_readout_claim(self):
        distance_bound = contact_readout_bound(2 * .001 / np.pi)
        self.assertLess(distance_bound, .0051)
        self.assertGreater((1 - distance_bound) / 2, .4974)

    def test_invalid_support(self):
        with self.assertRaises(ValueError):
            contact_support_mode(0, 3)
        with self.assertRaises(ValueError):
            contact_readout_bound(2)

    def test_angular_concentration_matches_independent_quadrature(self):
        width, cutoff = .01, 4
        matrix = angular_concentration_matrix(width, cutoff)
        x, w = np.polynomial.legendre.leggauss(25)
        modes = np.arange(-cutoff, cutoff + 1)
        direct = np.zeros_like(matrix)
        for center in (np.pi / 2, np.pi):
            values = np.exp(1j * modes[:, None] * (center + width * x)[None, :])
            direct += width / (2 * np.pi) * (values * w[None, :]) @ values.conj().T
        np.testing.assert_allclose(matrix, direct, atol=1e-14)

    def test_mode_concentration_trace_and_monotonicity(self):
        last = 0
        for cutoff in (0, 3, 10, 25):
            matrix = angular_concentration_matrix(.01, cutoff)
            eigenvalues = np.linalg.eigvalsh(matrix)
            self.assertGreaterEqual(eigenvalues.min(), -1e-13)
            self.assertLessEqual(eigenvalues.max(), 1 + 1e-13)
            self.assertGreaterEqual(eigenvalues.max(), last - 1e-13)
            self.assertAlmostEqual(np.trace(matrix).real, (2 * cutoff + 1) * .02 / np.pi)
            last = eigenvalues.max()

    def test_general_active_mode_bound(self):
        rng = np.random.default_rng(871)
        dimension, support_size, rank = 40, 3, 2
        columns, _ = np.linalg.qr(rng.normal(size=(dimension, rank)) + 1j * rng.normal(size=(dimension, rank)))
        q = columns @ columns.conj().T
        concentration = float(np.linalg.eigvalsh(q[:support_size, :support_size])[-1])
        phases = np.exp(1j * np.array([.6, 2.7]))
        unitary = np.eye(dimension) + (columns * (phases - 1)[None, :]) @ columns.conj().T
        probability_vectors = []
        for branch in range(2):
            state = np.zeros(dimension, dtype=complex)
            state[:support_size] = np.exp(1j * rng.uniform(-np.pi, np.pi, support_size)) / np.sqrt(support_size)
            probability_vectors.append(abs(unitary @ state) ** 2)
        distance = abs(probability_vectors[0] - probability_vectors[1]).sum() / 2
        self.assertLessEqual(distance, active_mode_readout_bound(concentration) + 1e-14)

    def test_full_dressing_commutes_with_identical_fragment_exchange(self):
        source = balanced_triple(5, 1)
        carrier = balanced_triple(3.01, 2, .3)
        phases = np.array([
            phase(concatenate((source[s], carrier[c], carrier[r]))) / 2
            for s in range(2) for c in range(2) for r in range(2)
        ])
        dressing = np.diag(np.exp(1j * phases))
        swap = np.eye(8)[:, [0, 2, 1, 3, 4, 6, 5, 7]]
        seed = np.cos(.71) * np.eye(8) - 1j * np.sin(.71) * swap
        np.testing.assert_allclose(seed @ dressing, dressing @ seed, atol=1e-14)
        rng = np.random.default_rng(917)
        incoming = rng.normal(size=8) + 1j * rng.normal(size=8)
        incoming /= np.linalg.norm(incoming)
        np.testing.assert_allclose(abs(dressing @ seed @ dressing @ incoming) ** 2,
                                   abs(seed @ incoming) ** 2, atol=1e-14)

    def test_reference_gravity_cannot_be_omitted(self):
        # Logical control only: this is not a derived three-body exchange gate.
        swap = np.eye(4)[:, [0, 2, 1, 3]]
        seed = (np.eye(4) - 1j * swap) / np.sqrt(2)
        incoming = np.kron([1, 1], [1, 1j]) / 2
        full_probabilities, omitted_probabilities = [], []
        for source in (0, 1):
            full_phase = np.diag([
                np.exp(1j * np.pi * source * (carrier + reference) / 2)
                for carrier in (0, 1) for reference in (0, 1)
            ])
            omitted_phase = np.diag([
                np.exp(1j * np.pi * source * carrier)
                for carrier in (0, 1) for _reference in (0, 1)
            ])
            full_probabilities.append(abs(full_phase @ seed @ full_phase @ incoming) ** 2)
            omitted_probabilities.append(abs(seed @ omitted_phase @ incoming) ** 2)
        np.testing.assert_allclose(*full_probabilities, atol=1e-14)
        self.assertAlmostEqual(abs(omitted_probabilities[0] - omitted_probabilities[1]).sum() / 2, .5)

    def test_noncommuting_seed_removes_dressing_cancellation(self):
        seed = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
        dressing = np.diag([1, 1j])
        incoming = np.ones(2) / np.sqrt(2)
        dressed = abs(dressing @ seed @ dressing @ incoming) ** 2
        bare = abs(seed @ incoming) ** 2
        self.assertAlmostEqual(abs(dressed - bare).sum() / 2, .5)

    def test_incremental_population_change_bounded_by_commutator(self):
        rng = np.random.default_rng(192)
        for _case in range(12):
            seed, _ = np.linalg.qr(rng.normal(size=(7, 7)) + 1j * rng.normal(size=(7, 7)))
            dressing = np.diag(np.exp(1j * .02 * rng.normal(size=7)))
            incoming = rng.normal(size=7) + 1j * rng.normal(size=7)
            incoming /= np.linalg.norm(incoming)
            dressed = abs(dressing @ seed @ dressing @ incoming) ** 2
            bare = abs(seed @ incoming) ** 2
            distance = abs(dressed - bare).sum() / 2
            bound = np.linalg.norm(seed @ dressing - dressing @ seed, ord=2)
            self.assertLessEqual(distance, bound + 1e-14)


if __name__ == "__main__":
    unittest.main()
