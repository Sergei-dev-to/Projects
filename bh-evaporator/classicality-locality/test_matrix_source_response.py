"""Independent moment identities and finite-time checks for matched sources."""

import unittest

import numpy as np

from matrix_joint_singlet import annihilator, build, occupations, preparation
from matrix_source_response import coefficient_differences, finite_time_differences


class SourceResponseTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.model = build(12, 0.3)
        cls.coefficients = coefficient_differences(cls.model)
        cls.delta_fourth = 6 + np.sqrt(15 / 2)

    def test_radius_lag_is_fourth_order(self):
        g = 0.3
        for name, factor in (("source_r2", 2 / 3), ("receiver_r2", 4 / 3)):
            np.testing.assert_allclose(self.coefficients[name][:4], 0, atol=1e-10)
            self.assertAlmostEqual(self.coefficients[name][4],
                                   factor * g**4 * self.delta_fourth, places=9)

    def test_noncommutativity_changes_with_receiver_signal(self):
        delta_c2 = self.coefficients["cross2"][2]
        delta_p2 = self.coefficients["receiver_p2"][2]
        self.assertAlmostEqual(delta_c2, -2 * 0.3**2 * self.delta_fourth, places=10)
        self.assertAlmostEqual(delta_p2, -2 * 0.3**2 * delta_c2, places=10)

    def test_short_time_limits_from_full_evolution(self):
        time = 0.025
        data = finite_time_differences(self.model, time)["differences"]
        for name, power in (("source_r2", 4), ("receiver_r2", 4),
                            ("receiver_p2", 2), ("cross2", 2)):
            ratio = data[name] / time**power / self.coefficients[name][power]
            self.assertLess(abs(ratio - 1), 0.01)

    def test_polynomial_excursions_stable_at_larger_cutoff(self):
        larger = coefficient_differences(build(14, 0.3))
        for name, order in (("source_r2", 4), ("receiver_r2", 4),
                            ("cross2", 2), ("receiver_p2", 2)):
            self.assertAlmostEqual(larger[name][order], self.coefficients[name][order],
                                   places=8)

    def test_actual_coupling_operator_covariances_differ(self):
        states = occupations(3, 8)
        index = {state: i for i, state in enumerate(states)}
        a = [annihilator(states, i) for i in range(3)]
        q = [(op + op.T) / np.sqrt(2) for op in a]
        a00, a11, a01 = q[1] @ q[1] + q[2] @ q[2], q[0] @ q[0] + q[2] @ q[2], -q[0] @ q[1]
        initial = preparation(self.model, "matched")
        source = np.zeros((len(states), 2), dtype=complex)
        for row, state in enumerate(self.model["states"]):
            if state[3:] == (0, 0, 0) and state[:3] in index:
                source[index[state[:3]]] = initial[row]

        def covariance_difference(left, right):
            l, r = left @ source, right @ source
            mean_l = np.sum(source.conj() * l, axis=0)
            mean_r = np.sum(source.conj() * r, axis=0)
            cov = np.sum(l.conj() * r, axis=0) - mean_l * mean_r
            return (cov[1] - cov[0]).real

        for left, right, factor in ((a00, a00, 8 / 15), (a00, a11, 2 / 5),
                                     (a01, a01, 1 / 15)):
            self.assertAlmostEqual(covariance_difference(left, right),
                                   factor * self.delta_fourth, places=12)


if __name__ == "__main__":
    unittest.main()
