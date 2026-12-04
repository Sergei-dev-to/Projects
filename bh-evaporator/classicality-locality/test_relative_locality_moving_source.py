import unittest
import numpy as np
from relative_locality_parity import initial_state
from relative_locality_fluctuation import (
    predicted_odd_probability, native_rectangle, cartesian_embedding,
)
from relative_locality_moving_source import (
    moving_solution, quadratic_coefficients, moving_defect,
    symmetric_chirp_state, finite_source_report,
    symmetric_radial_source, projected_channel_bound,
)


class MovingSourceTests(unittest.TestCase):
    def test_zero_source_reproduces_static_frame_probability(self):
        times = np.array([0., .05, .1, .2, .4])
        result = moving_solution(0., times)
        np.testing.assert_allclose(result["probability"], predicted_odd_probability(times), atol=2e-12)
        np.testing.assert_allclose(result["normalization"], 1., atol=2e-11)

    def test_hartree_energy_and_pure_covariance_are_preserved(self):
        result = moving_solution(.3, np.linspace(0, .4, 11))
        initial_energy = []
        for index, state in enumerate(result["states"].T):
            for site, frame in enumerate(state[:8].reshape(2, 2, 2)):
                self.assertLess(np.max(np.abs(frame.imag)), 1e-14)
                self.assertAlmostEqual(np.linalg.det(frame).real, 1., places=10)
                covariance = .5 * (frame @ frame.T).real
                q, p = covariance[0, 0], covariance[1, 1]
                energy = p + q*q - q*p
                if index == 0:
                    initial_energy.append(energy)
                self.assertAlmostEqual(energy, initial_energy[site], places=10)
        self.assertAlmostEqual(initial_energy[0]-initial_energy[1], .3**2/4)
        np.testing.assert_allclose(result["normalization"], 1., atol=2e-10)

    def test_initial_pair_coefficient_matches_exact_channel_tangent(self):
        for theta in [-.3, 0., .3]:
            result = moving_solution(theta, [0., 1e-5])
            frame = result["states"][:8, 0].reshape(2, 2, 2)
            diagonal, pair = quadratic_coefficients(frame)
            self.assertAlmostEqual(diagonal[1], 1.)
            self.assertAlmostEqual(abs(pair[1]-(1-1j*theta)), 0., places=13)
            self.assertAlmostEqual(result["probability"][1]/1e-10, (1+theta**2)/2, places=5)

    def test_rotating_frame_phases_are_present(self):
        time = .15
        result = moving_solution(0., [time])
        diagonal, pair = quadratic_coefficients(result["states"][:8, 0].reshape(2, 2, 2))
        np.testing.assert_allclose(diagonal, [2, 1, 2], atol=1e-12)
        np.testing.assert_allclose(pair, np.array([2, 1, 2])*np.exp(4j*time), atol=1e-12)

    def test_moving_full_native_defect_decreases_with_N(self):
        result = moving_solution(.3, [0., .1])
        for state in result["states"].T:
            frame = state[:8].reshape(2, 2, 2)
            errors = [moving_defect(n, 4, frame) for n in [32, 128, 512]]
            self.assertLess(errors[1], .6*errors[0])
            self.assertLess(errors[2], .6*errors[1])

    def test_symmetric_source_matches_projected_cartesian_state(self):
        basis, columns, _, _ = native_rectangle(2, 4)
        embedding = cartesian_embedding(basis, columns, 6)
        direct = embedding.getH() @ initial_state(2, 6, .3)
        direct /= np.linalg.norm(direct)
        symmetric, missing = symmetric_chirp_state(basis, columns, .3)
        np.testing.assert_allclose(symmetric, direct, atol=1e-13)
        self.assertGreater(missing, 0.)

    def test_native_finite_time_source_channel(self):
        result = finite_source_report(8, 8, .3, .05)
        self.assertGreater(result["signal"], 0.)
        self.assertLess(result["initial_missing_norm2"][1], 1e-6)
        self.assertLess(abs(result["signal"]-result["prediction"]), 3e-5)

    def test_opposite_phases_match_energy_moments_but_not_output(self):
        basis, columns, rectangle, _ = native_rectangle(8, 8)
        h = rectangle[columns, :]
        self.assertLess(np.max(np.abs(h.data.imag)), 1e-13)
        minus, _ = symmetric_chirp_state(basis, columns, -.3)
        plus, _ = symmetric_chirp_state(basis, columns, .3)
        np.testing.assert_allclose(minus, plus.conj(), atol=1e-14)
        left, right = minus.copy(), plus.copy()
        for power in range(5):
            self.assertAlmostEqual(np.vdot(minus, left).real, np.vdot(plus, right).real, places=9)
            left, right = h @ left, h @ right
        result = finite_source_report(8, 8, .3, .1, reference_theta=-.3)
        self.assertGreater(abs(result["signal"]), 1e-5)

    def test_nonzero_linear_phase_response_at_fixed_time(self):
        derivatives = []
        for step in [1e-3, 1e-4]:
            plus = moving_solution(step, [.2])["probability"][0]
            minus = moving_solution(-step, [.2])["probability"][0]
            derivatives.append((plus-minus)/(2*step))
        self.assertLess(abs(derivatives[0]-derivatives[1]), 1e-8)
        self.assertLess(derivatives[1], -2e-4)

    def test_radial_source_is_orthogonal_and_has_bounded_energy_cost(self):
        for flavors in [2, 8, 32]:
            basis, columns, rectangle, _ = native_rectangle(flavors, 4)
            plus = symmetric_radial_source(basis, columns, 1.)
            minus = symmetric_radial_source(basis, columns, -1.)
            self.assertAlmostEqual(abs(np.vdot(plus, minus)), 0., places=13)
            self.assertAlmostEqual(np.vdot(plus, rectangle[columns, :] @ plus).real,
                                   (4+6/flavors)/2, places=11)

    def test_radial_channel_bound_resolves_nonzero_signal(self):
        result = projected_channel_bound(2, 12, 1., .001, 20, preparation="radial")
        self.assertGreater(result["absolute_signal_lower_bound"], 0.)
        self.assertEqual(result["gaussian_projection_missing_norm2"], [0., 0.])

    def test_radial_bound_contains_larger_regulator_outputs(self):
        from scipy.sparse.linalg import expm_multiply
        from relative_locality_fluctuation import native_odd_mask
        result = projected_channel_bound(2, 12, 1., .001, 20, preparation="radial")
        basis, columns, rectangle, _ = native_rectangle(2, 16)
        h = rectangle[columns, :]
        for index, phase in enumerate([-1., 1.]):
            state = symmetric_radial_source(basis, columns, phase)
            state = expm_multiply(-.001j*h, state)
            probability = np.sum(np.abs(state[native_odd_mask(basis)[columns]])**2)
            error = result["integral_bounds"][index]
            bound = 2*np.sqrt(result["probabilities"][index])*error + error**2
            self.assertLessEqual(abs(probability-result["probabilities"][index]), bound+1e-16)

    def test_radial_phase_privacy_in_fixed_flavor_fragments(self):
        for flavors in [2, 3, 4]:
            basis, columns, _, _ = native_rectangle(flavors, 2)
            embedding = cartesian_embedding(basis, columns, 3)
            source_states = [(embedding @ symmetric_radial_source(basis, columns, phase)).reshape(3**flavors, 3**flavors)[:, 0]
                             for phase in [-1., 1.]]
            for accessed in [1, flavors]:
                densities = []
                for source in source_states:
                    joint = source.reshape(3**accessed, 3**(flavors-accessed))
                    densities.append(joint @ joint.conj().T)
                distance = .5*np.sum(np.abs(np.linalg.eigvalsh(densities[1]-densities[0])))
                self.assertAlmostEqual(distance, np.sqrt(accessed/flavors), places=12)


if __name__ == "__main__":
    unittest.main()
