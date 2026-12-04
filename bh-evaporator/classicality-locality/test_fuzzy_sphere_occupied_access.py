import unittest
from fuzzy_sphere_occupied_access import evaluate


class OccupiedAccessTests(unittest.TestCase):
    def test_initial_receiver_states_identical(self):
        result = evaluate(time=0.)
        self.assertAlmostEqual(result['label_error'], .5)
        self.assertAlmostEqual(result['phase_guessing_advantage'], 0.)
        self.assertAlmostEqual(result['source_trace_distance'], 0.)

    def test_full_native_effective_evolution_preserves_norms_and_phase_privacy(self):
        for p in ('plus', 'minus'):
            result = evaluate(polarization=p)
            self.assertLess(result['maximum_norm_error'], 1e-12)
            self.assertLess(result['branch_overlap'], 1e-13)
            self.assertLess(result['phase_guessing_advantage'], 1e-13)
            self.assertGreater(result['radial_population_loss'], 0.)
            self.assertGreaterEqual(result['source_trace_distance']+1e-13, result['radial_population_loss'])
            self.assertGreaterEqual(result['selected_mode_label_error']+1e-13, result['label_error'])

    def test_phase_only_control_is_perfect_but_is_not_native(self):
        for p in ('plus', 'minus'):
            result = evaluate(polarization=p, phase_only=True)
            self.assertAlmostEqual(result['label_error'], 0., places=11)
            self.assertLess(result['source_trace_distance'], 1e-12)


if __name__ == '__main__':
    unittest.main()
