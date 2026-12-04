import unittest
import numpy as np
from fuzzy_sphere_record_dressing import probe_input, cubic_generator_action, evaluate, fast_phase, mode_product
from fuzzy_sphere_occupied_vertex import occupied
from fuzzy_sphere_low_band_quantum import cubic_action


class RecordDressingTests(unittest.TestCase):
    def test_initial_product_norm(self):
        result = occupied()
        for k in (0, 2):
            state = probe_input(k, result)
            self.assertAlmostEqual(sum(abs(a)**2 for a in state.values()), 1., places=13)

    def test_generator_homological_equation_and_antisymmetry(self):
        data = occupied()['blocks']['data']
        source = (0,)*len(data['omega'])
        moved, _ = cubic_generator_action({source: 1.}, data)
        cubic = cubic_action(source, data)
        for target, amplitude in moved.items():
            self.assertAlmostEqual(abs(np.dot(target, data['omega'])*amplitude+cubic[target]), 0., places=11)
        target = max(moved, key=lambda state: abs(moved[state]))
        reverse, _ = cubic_generator_action({target: 1.}, data)
        self.assertAlmostEqual(abs(reverse[source]+moved[target].conjugate()), 0., places=11)

    def test_finite_resource_diagnostic_not_bound(self):
        result = evaluate(quanta=2)
        self.assertGreater(result['cubic_generator_norm'], 0.)
        self.assertLessEqual(result['projective_speed_coefficient'], result['cubic_generator_norm'])
        self.assertAlmostEqual(result['leading_only_h_for_point01_state_change']*result['cubic_generator_norm']**2, .0001)
        self.assertAlmostEqual(result['minimum_nonzero_cubic_detuning'], 2*np.sqrt(2)-np.sqrt(6), places=10)

    def test_fast_dyson_initial_derivative(self):
        data = occupied()['blocks']['data']
        source = (0,)*len(data['omega'])
        time = 1e-7
        moved, _ = cubic_generator_action({source: 1.}, data, time)
        cubic = cubic_action(source, data)
        for target, value in moved.items():
            self.assertLess(abs(value/time+1j*cubic[target]), 2e-6)

    def test_fast_phase_selection(self):
        zero, one, two = fast_phase(time=0.), fast_phase(quanta=1), fast_phase(quanta=2)
        self.assertEqual(zero['whole_high_phase_distance_coefficient'], 0.)
        self.assertGreater(one['whole_high_phase_distance_coefficient'], .01)
        self.assertLess(two['whole_high_phase_distance_coefficient'], 1e-11)
        self.assertLess(one['first_variation_trace_error'], 1e-11)
        self.assertGreater(min(one['individual_phase_distance_coefficients']), .01)
        self.assertLessEqual(max(one['individual_phase_distance_coefficients']), one['whole_high_phase_distance_coefficient']+1e-12)

    def test_mode_product_normalization(self):
        rng = np.random.default_rng(913)
        vectors, _ = np.linalg.qr(rng.normal(size=(4, 2))+1j*rng.normal(size=(4, 2)))
        state = mode_product(vectors.T, [3, 1])
        self.assertAlmostEqual(sum(abs(value)**2 for value in state.values()), 1., places=12)


if __name__ == '__main__':
    unittest.main()
