import unittest
import numpy as np
from fuzzy_sphere_two_probe_access import model, evaluate, fock_rotation, lift_pair
from fuzzy_sphere_occupied_vertex import virtual_block, bare_pair_matrix, second_quantize


class TwoProbeAccessTests(unittest.TestCase):
    def test_passive_fock_rotation_is_unitary(self):
        rng = np.random.default_rng(432)
        matrix = rng.normal(size=(4, 4))+1j*rng.normal(size=(4, 4))
        unitary, _ = np.linalg.qr(matrix)
        fock = fock_rotation(unitary)
        np.testing.assert_allclose(fock.conj().T @ fock, np.eye(len(fock)), atol=1e-13)

    def test_three_quantum_reconstruction_against_direct_virtual_sum(self):
        m = model()
        blocks, data = m['result']['blocks'], m['result']['blocks']['data']
        sector = m['sectors'][1, 2]
        selected = (0, 1, 56)
        states = [sector['states'][i] for i in selected]
        lh_pairs = [(i, j) for i in range(6) for j in m['result']['high']]
        bare = second_quantize(blocks['tensors']['one_body'], states)
        for pairs in (lh_pairs, m['high_pairs']):
            bare += lift_pair(bare_pair_matrix(pairs, data, blocks['tensors']), pairs, states)
        direct = data['inertia']*(bare+virtual_block(states, data)-blocks['vacuum']*np.eye(len(states)))
        np.testing.assert_allclose(direct, sector['hamiltonian'][np.ix_(selected, selected)], atol=5e-11)

    def test_identical_initial_receivers_and_unitary_phase_privacy(self):
        initial = evaluate(time=0.)
        np.testing.assert_allclose(initial['individual_label_errors'], .5, atol=1e-13)
        result = evaluate()
        self.assertLess(result['maximum_norm_error'], 1e-12)
        np.testing.assert_allclose(result['individual_phase_advantages'], 0., atol=1e-13)
        self.assertLessEqual(result['joint_label_error'], min(result['individual_label_errors'])+1e-13)

    def test_omitting_mutual_interaction_changes_redundancy_not_just_norms(self):
        native, control = evaluate(), evaluate(omit_probe_interaction=True)
        self.assertGreater(min(native['individual_label_errors']), .1)
        self.assertLess(max(control['individual_label_errors']), .001)
        self.assertLess(native['joint_label_error'], .01)


if __name__ == '__main__':
    unittest.main()
