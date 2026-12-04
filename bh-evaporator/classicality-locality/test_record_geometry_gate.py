import itertools
import unittest

import numpy as np

from record_geometry_gate import (
    boundary_channel, boundary_metrics, code_isometry, encoder_unitary,
    environment_information, joint_isometry, pair_decoder, partial_trace,
    pure_reduced, record_vectors, recover_pair, scan, strong_environment,
    weak_record_unitary,
)
from record_graph_null import entropy


class RecordGeometryGateTests(unittest.TestCase):
    def test_code_and_unitary_encoder(self):
        code, unitary = code_isometry(), encoder_unitary()
        np.testing.assert_allclose(code.conj().T @ code, np.eye(3), atol=1e-14)
        np.testing.assert_allclose(unitary.conj().T @ unitary, np.eye(27), atol=1e-14)
        np.testing.assert_allclose(unitary[:, [0, 9, 18]], code, atol=1e-14)

    def test_partial_trace_against_pure_reduction(self):
        rng = np.random.default_rng(20260906)
        state = rng.normal(size=24) + 1j * rng.normal(size=24)
        state /= np.linalg.norm(state)
        rho = np.outer(state, state.conj())
        for keep in ((), (0,), (2, 0), (0, 1, 2)):
            np.testing.assert_allclose(partial_trace(rho, (2, 3, 4), keep),
                                       pure_reduced(state, (2, 3, 4), keep), atol=1e-14)

    def test_pair_recovery_on_all_matrix_units(self):
        code = code_isometry()
        for pair in itertools.combinations(range(3), 2):
            decoder = pair_decoder(pair)
            np.testing.assert_allclose(decoder.T @ decoder, np.eye(9), atol=1e-14)
            for i, j in itertools.product(range(3), repeat=2):
                matrix = np.zeros((3, 3))
                matrix[i, j] = 1
                np.testing.assert_allclose(recover_pair(code @ matrix @ code.conj().T, pair), matrix, atol=1e-14)

    def test_single_region_channel_is_constant(self):
        code = code_isometry()
        for i, j in itertools.product(range(3), repeat=2):
            matrix = np.zeros((3, 3))
            matrix[i, j] = 1
            for region in range(3):
                np.testing.assert_allclose(partial_trace(code @ matrix @ code.conj().T, (3, 3, 3), (region,)),
                                           np.eye(3) * (i == j) / 3, atol=1e-14)

    def test_weak_records_are_unitary_and_have_claimed_gram_matrix(self):
        for angle in (0, 0.3, np.pi / 2):
            for label in range(3):
                rotation = weak_record_unitary(label, angle)
                np.testing.assert_allclose(rotation.T @ rotation, np.eye(4), atol=1e-14)
            for fragments in (1, 2, 3):
                records = record_vectors(angle, fragments)
                factor = np.cos(angle)**(2 * fragments)
                np.testing.assert_allclose(records.conj().T @ records,
                                           factor * np.ones((3, 3)) + (1 - factor) * np.eye(3), atol=1e-14)
                dilation = joint_isometry(records)
                np.testing.assert_allclose(dilation.conj().T @ dilation, np.eye(3), atol=1e-14)

    def test_explicit_global_state_matches_reduced_channel(self):
        logical = np.array([1, 2j, -0.7])
        logical /= np.linalg.norm(logical)
        for environment in (record_vectors(0.4, 2), strong_environment('public'), strong_environment('private')):
            state = joint_isometry(environment) @ logical
            actual = pure_reduced(state, (27, len(environment)), (0,))
            np.testing.assert_allclose(actual, boundary_channel(np.outer(logical, logical.conj()), environment), atol=1e-14)

    def test_same_channel_including_entangled_reference(self):
        choi_states = []
        for kind in ('public', 'private'):
            dilation = joint_isometry(strong_environment(kind))
            choi = sum(np.kron(np.eye(3)[:, i], dilation[:, i]) for i in range(3)) / np.sqrt(3)
            choi_states.append(pure_reduced(choi, (3, 27, 27), (0, 1)))
        np.testing.assert_allclose(*choi_states, atol=1e-14)

    def test_environment_information_is_public_or_private(self):
        public = environment_information(strong_environment('public'))
        private = environment_information(strong_environment('private'))
        np.testing.assert_allclose(public['size_1_holevo_bits'], np.log2(3), atol=1e-13)
        np.testing.assert_allclose(private['size_1_holevo_bits'], 0, atol=1e-13)
        for metrics in (public, private):
            np.testing.assert_allclose(metrics['size_2_holevo_bits'], np.log2(3), atol=1e-13)
        private_vectors = strong_environment('private')
        for pair in itertools.combinations(range(3), 2):
            for label in range(3):
                state = private_vectors[:, label]
                expected = np.zeros((3, 3))
                expected[label, label] = 1
                np.testing.assert_allclose(recover_pair(np.outer(state, state.conj()), pair), expected, atol=1e-14)

    def test_entropy_formula_for_general_mixed_inputs(self):
        rng = np.random.default_rng(42)
        for _ in range(5):
            matrix = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
            rho = matrix @ matrix.conj().T
            rho /= np.trace(rho)
            metrics = boundary_metrics(rho)
            np.testing.assert_allclose(metrics['single_entropies_bits'], np.log2(3), atol=1e-13)
            np.testing.assert_allclose(metrics['pair_entropies_bits'], np.log2(3) + entropy(rho), atol=1e-13)
            self.assertAlmostEqual(metrics['boundary_I3_bits'], -2 * entropy(rho), places=12)

    def test_negative_I3_does_not_certify_quantum_correlations(self):
        rho = np.zeros((8, 8))
        rho[[0, 3, 5, 6], [0, 3, 5, 6]] = 0.25
        value = sum(entropy(partial_trace(rho, (2, 2, 2), (i,))) for i in range(3))
        value -= sum(entropy(partial_trace(rho, (2, 2, 2), pair)) for pair in itertools.combinations(range(3), 2))
        self.assertAlmostEqual(value + entropy(rho), -1)

    def test_full_scan(self):
        data = scan()
        self.assertEqual(len(data['cases']), 20)
        self.assertLess(data['max_channel_matrix_unit_difference'], 1e-13)
        for row in data['cases']:
            np.testing.assert_allclose(row['inferred_pair_area_terms_bits'], np.log2(3), atol=1e-13)
            self.assertLess(row['max_pair_recovery_error'], 1e-13)
            self.assertAlmostEqual(row['boundary_I3_bits'], -2 * row['logical_entropy_bits'], places=12)


if __name__ == '__main__':
    unittest.main()
