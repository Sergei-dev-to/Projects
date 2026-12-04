import unittest
import numpy as np
from fuzzy_sphere_smooth_source_records import compare


class SmoothSourceRecordsTests(unittest.TestCase):
    def test_n6_reproduces_original_source(self):
        result = compare(6, (0., 1.))
        for original, smooth in zip(result['rows'][:2], result['rows'][2:]):
            np.testing.assert_allclose(original['q_errors'], smooth['q_errors'], atol=1e-13)
            np.testing.assert_allclose(original['phase_advantage_bounds'], smooth['phase_advantage_bounds'], atol=1e-13)
        self.assertAlmostEqual(result['preparations'][0]['excitation_energy'],
                               result['preparations'][1]['excitation_energy'])

    def test_silent_caps_and_conserved_global_distinguishability(self):
        result = compare(10, (0., 1.))
        for row in result['rows']:
            self.assertAlmostEqual(row['source_fidelity']/np.exp(-32.), 1., places=11)
            if row['time'] == 0.:
                np.testing.assert_allclose(row['q_errors'], .5, atol=1e-13)
        smooth = result['rows'][-1]
        self.assertLess(max(smooth['q_errors']), .01)
        self.assertLess(max(smooth['phase_advantage_bounds']), 1e-4)


if __name__ == '__main__':
    unittest.main()
