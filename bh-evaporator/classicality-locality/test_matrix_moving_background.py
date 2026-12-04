import unittest

import numpy as np
from scipy.integrate import quad

from matrix_fast_transfer import sector
from matrix_moving_background import (
    bo_trajectory, contraction_scales, evolve, gaussian_control, receiver_error,
)


class MovingBackgroundTests(unittest.TestCase):
    def test_moving_basis_operators(self):
        data = sector(8)
        for name in ("squeeze", "radius_squared"):
            np.testing.assert_allclose(data[name], data[name].conj().T, atol=1e-13)
        number = data["number"]
        forbidden = abs(number[:, None] - number[None, :]) != 2
        np.testing.assert_allclose(data["squeeze"][forbidden], 0, atol=1e-13)
        self.assertGreater(np.linalg.eigvalsh(data["radius_squared"]).min(), 0)

    def test_resonant_angle_and_trajectory(self):
        r, mass, g, fraction = 9, 2, 0.7, 0.6
        scales = contraction_scales(r, fraction, mass, g)
        time = scales["bo_time"]
        end, momentum, _ = bo_trajectory(time, r, mass, g)
        self.assertAlmostEqual(end, fraction * r)
        self.assertAlmostEqual(momentum**2 / (2 * mass) + 4 * g * end, 4 * g * r)
        angle = quad(lambda t: 1 / (4 * bo_trajectory(t, r, mass, g)[0]**2), 0, time)[0]
        self.assertAlmostEqual(angle, scales["resonant_angle"], places=12)

    def test_quantized_radius_geometric_correction(self):
        data = sector(8)
        pair = np.column_stack((data["initial"][:, 1], data["pair_receiver"]))
        squeeze, number = data["squeeze"], data["number"]
        expected = np.array([[1.5, 0.5], [0.5, 1.5]])
        np.testing.assert_allclose(pair.conj().T @ squeeze @ squeeze @ pair,
                                   expected, atol=1e-13)
        shell = np.diag(number == 2)
        np.testing.assert_allclose(shell @ squeeze @ squeeze @ pair,
                                   pair @ expected, atol=1e-13)
        denominators = np.zeros(len(number))
        denominators[number != 2] = 1 / (2 - number[number != 2])
        virtual = pair.conj().T @ squeeze @ np.diag(denominators) @ squeeze @ pair
        np.testing.assert_allclose(virtual, -0.5 * np.eye(2), atol=1e-13)

    def test_independent_gaussian_solution(self):
        exact = gaussian_control(16)
        truncated = evolve(16, interaction=False)
        self.assertAlmostEqual(exact["receiver_occupied_probability"],
                               truncated["receiver_occupied_probability"], delta=2e-9)
        self.assertAlmostEqual(exact["pair_transfer_probability"],
                               truncated["pair_transfer_probability"], delta=2e-11)

    def test_no_source_information_without_quartic(self):
        pair = evolve(16, interaction=False)
        vacuum = evolve(16, interaction=False, input_state="vacuum")
        self.assertAlmostEqual(receiver_error(pair, vacuum), 0.5, delta=2e-9)
        self.assertGreater(pair["receiver_occupied_probability"], 1e-4)

    def test_feedback_energy_and_norm(self):
        result = evolve(16, feedback="ehrenfest")
        self.assertLess(result["norm_error"], 1e-10)
        self.assertLess(abs(result["relative_total_energy_change"]), 1e-9)
        self.assertAlmostEqual(result["final_radius"], 8, places=10)

    def test_cutoff_and_tolerance(self):
        baseline = evolve(16)
        fine = evolve(16, cutoff=10, rtol=1e-11, atol=1e-13)
        self.assertAlmostEqual(baseline["pair_transfer_probability"],
                               fine["pair_transfer_probability"], delta=1e-10)
        self.assertAlmostEqual(baseline["receiver_occupied_probability"],
                               fine["receiver_occupied_probability"], delta=2e-9)
        self.assertLess(fine["norm_error"], 1e-11)

    def test_controlled_transfer_scaling(self):
        results = [evolve(r) for r in (16, 32)]
        for result in results:
            ratio = result["pair_transfer_probability"] / result["resonant_transfer_probability"]
            self.assertLess(abs(ratio - 1), 0.09)
        ratio = results[0]["pair_transfer_probability"] / results[1]["pair_transfer_probability"]
        self.assertLess(abs(ratio - 8), 0.6)

    def test_scale_validation(self):
        with self.assertRaises(ValueError):
            contraction_scales(0)
        with self.assertRaises(ValueError):
            contraction_scales(4, fraction=1)
        with self.assertRaises(ValueError):
            evolve(4, input_state="unknown")


if __name__ == "__main__":
    unittest.main()
