import unittest

import numpy as np

from gravitational_scattering_records import (
    angular_configuration, charge_packets, charge_preserving_record_states,
)
from scattering_shape_records import (
    shell_tangent, quarter_turn_probabilities, direct_quarter_turn_overlaps, self_phase_scales,
)


class ShapeRecordTests(unittest.TestCase):
    def test_tangent_preserves_charges_and_matches_finite_difference(self):
        for angle, ratio, mass, boost in ((.31, 5, 1, 0), (1.7, 3.01, 202, 1.2)):
            tangent = shell_tangent(angle, ratio, mass, boost)
            mom = angular_configuration(angle, ratio, mass, boost).momenta()
            self.assertAlmostEqual(tangent.sum(), 0, places=10)
            self.assertAlmostEqual(np.dot(mom[:, 1] / mom[:, 0], tangent), 0, places=10)
            step = 1e-5
            plus = angular_configuration(angle + step, ratio, mass, boost).momenta()[:, 1]
            minus = angular_configuration(angle - step, ratio, mass, boost).momenta()[:, 1]
            np.testing.assert_allclose(tangent, (plus - minus) / (2 * step), rtol=1e-6, atol=1e-7)

    def test_shape_action_invariant_under_translation_time_and_boost(self):
        angle, ratio, mass = .41, 4.2, 2.3
        x = np.array([2.1, -.6, 1.4])
        mom = angular_configuration(angle, ratio, mass).momenta()
        velocities = mom[:, 1] / mom[:, 0]
        tangent = shell_tangent(angle, ratio, mass)
        action = -np.dot(x, tangent)
        self.assertAlmostEqual(-np.dot(x + 17 + 23 * velocities, tangent), action)
        for boost in (-1.3, .5, 2.1):
            intercept = x / (np.cosh(boost) + velocities * np.sinh(boost))
            self.assertAlmostEqual(-np.dot(intercept, shell_tangent(angle, ratio, mass, boost)), action)

    def test_quarter_turn_matches_full_four_orbit_spectral_projectors(self):
        rng = np.random.default_rng(772)
        n = 5
        raw = rng.normal(size=(2 * n, 3)) + 1j * rng.normal(size=(2 * n, 3))
        state = raw @ raw.conj().T
        state /= np.trace(state)
        embedded = np.zeros((4 * n, 4 * n), dtype=complex)
        embedded[:2 * n, :2 * n] = state
        shift = np.kron(np.roll(np.eye(4), -1, axis=0), np.eye(n))
        direct = []
        for residue in range(4):
            projector = sum(np.exp(-1j * np.pi * residue * k / 2) *
                            np.linalg.matrix_power(shift, k) for k in range(4)) / 4
            direct.append(np.trace(projector @ embedded).real)
        np.testing.assert_allclose(quarter_turn_probabilities(state), direct, atol=1e-14)

    def test_ideal_phase_pair_and_incoherent_control(self):
        probabilities = []
        for sign in (1, -1):
            state = np.array([[1, sign], [sign, 1]]) / 2
            probabilities.append(quarter_turn_probabilities(state))
        self.assertAlmostEqual(abs(probabilities[0] - probabilities[1]).sum() / 2, .5)
        np.testing.assert_allclose(quarter_turn_probabilities(np.eye(2) / 2), np.ones(4) / 4)

    def test_direct_full_phase_integral_matches_density_matrix(self):
        source = charge_packets(.001, 3, 5, 1, 0, .0001, .0001, 3)
        observer = charge_packets(.001, 5, 3.01, 202.8, .3, .0001, .0001, 5,
                                  angular_split=True)
        states = charge_preserving_record_states(source, observer, include_self=True)
        n = states[0].shape[0] // 2
        overlap = np.array([np.trace(state[n:, :n]) for state in states])
        np.testing.assert_allclose(direct_quarter_turn_overlaps(source, observer), overlap, atol=1e-11)

    def test_self_phase_does_not_reduce_fixed_charge_trace_distance(self):
        from gravitational_scattering_records import trace_distance
        source = charge_packets(.001, 3, 5, 1, 0, 0, 0, 1)
        observer = charge_packets(.001, 7, 3.01, 202.8, .3, 0, 0, 1, angular_split=True)
        compensated = charge_preserving_record_states(source, observer)
        uncompensated = charge_preserving_record_states(source, observer, include_self=True)
        self.assertAlmostEqual(trace_distance(*compensated), trace_distance(*uncompensated), places=12)

    def test_exact_self_phase_gap_slope_and_cusp(self):
        from gravitational_scattering_records import phase
        ratio, mass = 3.01, 202.8
        scales = self_phase_scales(ratio, mass, .001, .0001)
        def gap(r, offset=0):
            return (phase(angular_configuration(np.pi + offset, r, mass))
                    - phase(angular_configuration(np.pi / 2 + offset, r, mass)))
        self.assertAlmostEqual(scales["center_gap"], gap(ratio), places=8)
        step = 1e-7
        np.testing.assert_allclose(scales["ratio_slope"],
                                   (gap(ratio + step) - gap(ratio - step)) / (2 * step), rtol=1e-6)
        np.testing.assert_allclose(scales["angle_cusp"],
                                   (gap(ratio, step) - gap(ratio)) / step, rtol=1e-5)

    def test_self_phase_precision_cost_is_quadratic_in_mass(self):
        light = self_phase_scales(3.01, 10, .001, .0001)
        heavy = self_phase_scales(3.01, 20, .001, .0001)
        for key in ("center_gap", "ratio_slope", "angle_cusp",
                    "energy_phase_half_width", "angular_phase_half_width"):
            self.assertAlmostEqual(heavy[key], 4 * light[key])


if __name__ == "__main__":
    unittest.main()
