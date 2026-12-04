import unittest
import numpy as np
from numpy.testing import assert_allclose
from fuzzy_sphere_record_blind_control import compare, control
from fuzzy_sphere_direct_records import model


class RecordBlindControlTests(unittest.TestCase):
    def test_records_identical_but_transverse_response_changes(self):
        for time in (.2, .6, 1.):
            result = compare(time)
            self.assertEqual(result['active_modes'], 5)
            self.assertEqual(result['spectator_modes'], 65)
            self.assertLess(result['active_annihilation_error'], 1e-12)
            self.assertLess(result['active_invariance_error'], 1e-12)
            self.assertLess(result['evolved_coherent_difference'], 1e-12)
            self.assertGreater(result['minimum_frequency'], 1.)
            self.assertGreater(abs(result['baseline_transverse_response']-result['changed_transverse_response']), 1e-3)

    def test_no_change_without_control_and_positive_perturbation(self):
        result = compare(.6, strength=0.)
        self.assertAlmostEqual(result['baseline_transverse_response'], result['changed_transverse_response'], places=12)
        c = control(model())
        self.assertGreaterEqual(np.linalg.eigvalsh(c['delta'])[0], -1e-12)
        assert_allclose(c['active'] @ c['active'], c['active'], atol=1e-12)


if __name__ == '__main__':
    unittest.main()
