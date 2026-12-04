import unittest

import numpy as np

from history_process_gate import swap
from noncausal_record_control import BITS, composed_unitary, fixed_point_counts, game_with_records, process_function, temporal_swap_circuit


class NoncausalRecordTests(unittest.TestCase):
    def test_all_deterministic_interventions_consistent(self):
        self.assertEqual(fixed_point_counts(), [1]*64)

    def test_orthogonality_condition_exhaustively(self):
        for a in BITS:
            for b in BITS:
                if np.array_equal(a, b):
                    continue
                self.assertTrue(any((a != b) & (process_function(a) == process_function(b))))

    def test_unitary_composition_with_ancillas(self):
        rng = np.random.default_rng(934)
        for dimension in (2, 4):
            local = [np.linalg.qr(rng.normal(size=(dimension, dimension))
                                 +1j*rng.normal(size=(dimension, dimension)))[0] for j in range(3)]
            global_u = composed_unitary(local)
            np.testing.assert_allclose(global_u@global_u.conj().T, np.eye(len(global_u)), atol=2e-14)

    def test_swap_labs_and_copied_record_values(self):
        u = composed_unitary([swap(2)]*3)
        for index, setting in enumerate(BITS):
            out = process_function(setting)
            record_index = 4*out[0]+2*out[1]+out[2]
            predicted = np.zeros(64)
            predicted[index*8+record_index] = 1
            np.testing.assert_allclose(u[:, index], predicted)
        for row in game_with_records(5):
            for outcome, copies in zip(row['outcome'], row['records']):
                self.assertEqual(copies, [outcome]*5)

    def test_first_party_guess_bound_and_saturating_adaptive_order(self):
        for party in range(3):
            for own_setting in (0, 1):
                targets = [process_function(x)[party] for x in BITS if x[party] == own_setting]
                self.assertEqual(targets.count(0), 3)
        # A first guesses 0; if x_A=0, B second knows r_B=0;
        # otherwise C second knows r_C=0. Last party knows both earlier inputs.
        self.assertEqual(sum(process_function(x)[0] == 0 for x in BITS)/8, .75)

    def test_actual_temporal_circuit_for_all_basis_inputs(self):
        for past in BITS:
            for setting in BITS:
                result = temporal_swap_circuit(setting, past)
                self.assertEqual(result['future'], setting.tolist())
                self.assertEqual(result['final_outcomes'], (past ^ process_function(setting)).tolist())

    def test_persistent_records_do_not_remove_final_violation(self):
        early_success, final_success, repairs = 0, 0, 0
        for setting in BITS:
            result = temporal_swap_circuit(setting, copies=5)
            correct = process_function(setting).tolist()
            early_success += result['early_outcomes'] == correct
            final_success += result['final_outcomes'] == correct
            repairs += result['repair']
            self.assertEqual(result['persistent_records'][0]['copies'], [0]*5)
            self.assertEqual(result['persistent_records'][-1]['copies'], [result['final_outcomes'][2]]*5)
        self.assertEqual((early_success, final_success, repairs), (6, 8, 2))


if __name__ == '__main__':
    unittest.main()
