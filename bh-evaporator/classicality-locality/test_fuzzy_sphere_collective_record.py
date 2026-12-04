import unittest
import numpy as np
from fuzzy_sphere_collective_record import sparse_lift, sector, evaluate, vertices
from fuzzy_sphere_two_probe_access import model, evaluate as previous_evaluate
from fuzzy_sphere_low_band_quantum import occupations
from fuzzy_sphere_occupied_vertex import second_quantize, virtual_block, bare_pair_matrix


class CollectiveRecordTest(unittest.TestCase):
    def test_sparse_one_body(self):
        states = occupations(3, 3)
        matrix = np.array([[1, 2j, 3], [-2j, 4, 5], [3, 5, 6]])
        actual = sparse_lift(matrix, [(i,) for i in range(3)], states).toarray()
        np.testing.assert_allclose(actual, second_quantize(matrix, states), atol=1e-13)

    def test_one_source_hamiltonians(self):
        old = model()
        for low in (0, 1):
            for high in range(3):
                block = sector(low, high)
                prior = old['sectors'][low, high]
                self.assertEqual(block['states'], prior['states'])
                np.testing.assert_allclose(block['hamiltonian'].toarray(), prior['hamiltonian'], atol=1e-12)

    def test_one_source_access(self):
        old, new = previous_evaluate(), evaluate(quanta=1)
        for field in ('individual_label_errors', 'individual_phase_advantages', 'joint_label_error', 'source_trace_distance'):
            np.testing.assert_allclose(new[field], old[field], atol=1e-11)

    def test_two_source_initial_and_evolution(self):
        initial, evolved = evaluate(quanta=2, time=0.), evaluate(quanta=2)
        np.testing.assert_allclose(initial['individual_label_errors'], [.5, .5], atol=1e-13)
        self.assertLess(initial['source_distance_from_free'], 1e-13)
        self.assertLess(evolved['maximum_norm_error'], 1e-11)
        self.assertLess(max(evolved['individual_phase_advantages']), 1e-13)
        self.assertLessEqual(evolved['joint_label_error'], min(evolved['individual_label_errors'])+1e-12)
        h = sector(2, 2)['hamiltonian']
        self.assertLess(np.max(abs((h-h.conj().T).data)), 1e-11)

    def test_four_quantum_reconstruction(self):
        v, block = vertices(), sector(2, 2)
        blocks = v['result']['blocks']
        data = blocks['data']
        selected = [0, 55, 330]
        states = [block['states'][i] for i in selected]
        bare = second_quantize(blocks['tensors']['one_body'], states)
        for pairs in (v['low_pairs'], v['mixed_pairs'], v['high_pairs']):
            matrix = bare_pair_matrix(pairs, data, blocks['tensors'])
            bare += sparse_lift(matrix, pairs, states).toarray()
        direct = data['inertia']*(bare+virtual_block(states, data)-blocks['vacuum']*np.eye(len(states)))
        np.testing.assert_allclose(direct, block['hamiltonian'][np.ix_(selected, selected)].toarray(), atol=5e-11)


if __name__ == '__main__':
    unittest.main()
