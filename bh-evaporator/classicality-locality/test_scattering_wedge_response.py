import unittest

import numpy as np

from scattering_wedge_response import (
    apply_field, direct_commutator, predicted_commutator, response_at_charge,
    shifted_separation, vector_distance, example,
)


class WedgeResponseTests(unittest.TestCase):
    def setUp(self):
        self.p = np.array([[np.sqrt(2), 1.], [np.sqrt(5), -1.], [2., 0.]])
        self.f = np.array([1. + .3j, .8j, -.7 + .1j])
        self.g = np.array([.2j, .3 + .1j, 1.])

    def test_operator_identity_with_no_particle_truncation(self):
        for occupation in ((0, 0, 0), (1, 0, 0), (0, 5, 0), (1, 2, 3)):
            for kappa in (0., .01, .5, 3.):
                state = {occupation: 1. + .2j}
                direct = direct_commutator(state, self.p, self.f, self.g, kappa)
                predicted = predicted_commutator(state, self.p, self.f, self.g, kappa)
                self.assertLess(vector_distance(direct, predicted), 2e-12)

    def test_free_control_is_charge_independent(self):
        for q in ([0., 0.], [2., .5], [100., -10.]):
            expected = np.sum(self.f.conjugate() * self.g - self.f * self.g.conjugate())
            self.assertAlmostEqual(response_at_charge(q, self.p, self.f, self.g, 0.), expected)

    def test_point_phase_shift_sign(self):
        x, y = np.array([.3, .8]), np.array([-.2, -.4])
        q = np.array([5., .7])
        phase = lambda z: np.exp(1j * (self.p[:, 0] * z[0] - self.p[:, 1] * z[1]))
        direct = response_at_charge(q, self.p, phase(x), phase(y), .5)
        w = shifted_separation(x - y, q, .5)
        expected = np.sum(phase(w).conjugate() - phase(w))
        self.assertAlmostEqual(direct, expected)

    def test_right_wedge_remains_spacelike(self):
        for energy, momentum in ((0., 0.), (1., 0.), (3., -2.9), (3., 2.9)):
            t, x = shifted_separation([.9, 1.], [energy, momentum], .5)
            self.assertGreater(x, abs(t))

    def test_phase_only_changes_do_not_change_response(self):
        base = {(2, 0, 0): np.sqrt(.3), (0, 2, 0): np.sqrt(.7)}
        changed = {key: amp * np.exp(1j * phase) for (key, amp), phase in zip(base.items(), (.4, 2.1))}
        expectation = lambda state: sum(np.conj(amp) * value for key, value in
            direct_commutator(state, self.p, self.f, self.g, .5).items()
            if (amp := state.get(key, 0j)) != 0)
        self.assertAlmostEqual(expectation(base), expectation(changed))

    def test_changed_charge_is_not_a_false_null(self):
        a = response_at_charge([2., 0.], self.p, self.f, self.g, .5)
        b = response_at_charge([4., 1.], self.p, self.f, self.g, .5)
        self.assertGreater(abs(a - b), .1)

    def test_sparse_superposition_and_equal_charge_example(self):
        result = example()
        self.assertLess(result["twisted_oscillator_identity_error"], 1e-12)
        self.assertLess(result["equal_charge_response_spread"], 1e-12)
        self.assertLess(result["full_four_fragment_check"]["response_difference"], 1e-11)

    def test_invalid_orientation(self):
        with self.assertRaises(ValueError):
            apply_field({(0, 0, 0): 1.}, self.p, self.f, .5, 0)


if __name__ == "__main__":
    unittest.main()
