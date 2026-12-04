import unittest
import numpy as np
from fuzzy_sphere_second_order_phase import coefficients, phase_coefficient, finite_h_check, operators, initial, dyson_vectors, receiver_matrix, averaged_phase, classical_moment_control
from fuzzy_sphere_record_dressing import fast_phase


class SecondOrderPhaseTests(unittest.TestCase):
    def test_native_tensor_conditions(self):
        p = coefficients()
        self.assertLess(max(p['tensor_checks'].values()), 1e-12)
        self.assertAlmostEqual(p['c'], 1., places=12)

    def test_trace_and_first_order_cancellation(self):
        result, density = phase_coefficient()
        self.assertLess(result['first_order_residual'], 1e-12)
        self.assertLess(result['second_order_trace_residual'], 1e-11)
        np.testing.assert_allclose(density, density.conj().T, atol=1e-12)
        self.assertGreater(result['phase_distance_coefficient'], .001)

    def test_explicit_quantum_spectator(self):
        _, reduced = phase_coefficient()
        _, explicit = phase_coefficient(explicit_spectator=True)
        np.testing.assert_allclose(reduced, explicit, atol=2e-10)

    def test_cutoff_and_source_only_quartic(self):
        _, baseline = phase_coefficient()
        _, larger = phase_coefficient(source_size=11, probe_size=8)
        _, source = phase_coefficient(source_quartic=.7)
        np.testing.assert_allclose(baseline, larger[:6, :6], atol=2e-11)
        self.assertLess(np.linalg.norm(larger[6:]), 1e-11)
        np.testing.assert_allclose(baseline, source, atol=2e-11)

    def test_finite_polynomial_derivative(self):
        expected = phase_coefficient()[0]['phase_distance_coefficient']
        errors = [abs(finite_h_check(h=h)['distance_over_h']-expected) for h in (1e-3, 1e-4, 1e-5)]
        self.assertLess(errors[1], errors[0])
        self.assertLess(errors[2], errors[1])
        self.assertLess(errors[2], .002)

    def test_first_order_against_full_native_cubic_action(self):
        hamiltonians, dimensions = operators()
        variations = []
        for sign in (1, -1):
            waves = dyson_vectors(hamiltonians, initial(dimensions, sign, quanta=1), 1.)
            u, v = [receiver_matrix(wave, dimensions) for wave in waves[:2]]
            variations.append(v @ u.conj().T+u @ v.conj().T)
        speed = np.sum(abs(np.linalg.eigvalsh(variations[0]-variations[1])))/2
        expected = fast_phase()['individual_phase_distance_coefficients'][0]
        self.assertAlmostEqual(speed, expected, places=11)

    def test_higher_coherences_cancel_at_this_order(self):
        for k in (3, 4):
            result, _ = phase_coefficient(quanta=k, source_size=11)
            self.assertLess(result['first_order_residual'], 1e-10)
            self.assertLess(result['phase_distance_coefficient'], 1e-10)

    def test_time_average_convergence_and_number_signal(self):
        _, coarse = averaged_phase(stop=4., points=32)
        result, fine = averaged_phase(stop=4., points=48)
        np.testing.assert_allclose(coarse, fine, atol=1e-10)
        self.assertGreater(result['averaged_number_readout_coefficient'], .001)
        self.assertLessEqual(result['averaged_number_readout_coefficient'], result['averaged_phase_distance_coefficient']+1e-11)

    def test_positive_coherent_mixture_matches_cat_channel(self):
        result, _ = classical_moment_control()
        self.assertLess(result['density_difference_from_cat'], 1e-10)
        self.assertEqual(result['mixture_weights'], [.25]*4)
        for sign, moments in zip((1, -1), result['source_moments']):
            self.assertAlmostEqual(moments['trace'], 1., places=12)
            self.assertAlmostEqual(moments['mean_number'], 1., places=12)
            self.assertAlmostEqual(moments['anomalous_second_moment'], sign/np.sqrt(2), places=12)
            self.assertLess(moments['annihilation_mean_abs'], 1e-12)


if __name__ == '__main__':
    unittest.main()
