import unittest
from itertools import combinations_with_replacement
import numpy as np
from fuzzy_sphere_occupied_vertex import building_blocks, effective_pair, occupied, bare_pair_matrix, second_quantize, pair_state
from fuzzy_sphere_low_band_quantum import evaluate, weyl_matrix
from fuzzy_sphere_full_low_band import calculate
from fuzzy_sphere_radial_floquet import coefficient


class OccupiedVertexTests(unittest.TestCase):
    def test_bare_quartic_matches_independent_symbolic_weyl_operator(self):
        blocks = building_blocks(2)
        pairs = list(combinations_with_replacement(range(6), 2))
        states = [pair_state(pair, 6) for pair in pairs]
        numerical = bare_pair_matrix(pairs, blocks['data'], blocks['tensors'])
        numerical += second_quantize(blocks['tensors']['one_body'], states)
        symbolic = calculate()
        expected = weyl_matrix(symbolic['bare_quartic']/blocks['data']['inertia'], symbolic['z'], symbolic['bars'], states)
        difference = numerical-expected
        difference -= np.trace(difference)/len(states)*np.eye(len(states))
        np.testing.assert_allclose(difference, 0., atol=2e-12)

    def test_recovers_previous_all_virtual_low_band_block(self):
        for n in (2, 3):
            result = effective_pair(list(combinations_with_replacement(range(6), 2)), building_blocks(n))
            difference = result['effective']-evaluate(n)['effective']
            difference -= np.trace(difference)/len(difference)*np.eye(len(difference))
            np.testing.assert_allclose(difference, 0., atol=2e-11)

    def test_occupied_radial_phase_agrees_with_native_floquet(self):
        result = occupied(3, 2)
        count = len(result['high'])
        expected = sorted([np.sqrt(2)*coefficient(2, 'plus')/3]*7+[np.sqrt(2)*coefficient(2, 'minus')/3]*3)
        np.testing.assert_allclose(np.linalg.eigvalsh(result['vertex'][:count, :count]), expected, atol=2e-10)
        np.testing.assert_allclose(result['vertex'], result['vertex'].conj().T, atol=1e-11)


if __name__ == '__main__':
    unittest.main()
