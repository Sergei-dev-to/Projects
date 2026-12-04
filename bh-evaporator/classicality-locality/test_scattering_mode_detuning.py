import unittest

import numpy as np

from gravitational_scattering_records import direct_record_distances
from scattering_parity_records import parity_fragment
from scattering_resonant_records import resonance
from scattering_mode_detuning import trial_mass_scale, ideal_distances, ideal_scan, packet_target


class ModeDetuningTests(unittest.TestCase):
    def test_finite_array_equalization_identity(self):
        for n in range(2, 31):
            d = .001
            x = d * np.arange(n)
            residual = (abs(x[:, None] - x[None, :]) - n * d / 2) ** 2
            np.fill_diagonal(residual, 0.)
            np.testing.assert_allclose(residual.sum(axis=1), d * d * n * (n - 1) * (n - 2) / 12,
                                       atol=1e-16)

    def test_all_ideal_receivers_against_complete_logical_state(self):
        p = resonance()
        for n in (2, 3, 4):
            d = .001
            for scale in (1., trial_mass_scale(n, d)):
                fragments = [parity_fragment(mass=p["source_mass"])]
                fragments += [parity_fragment(mass=p["receiver_mass"] * scale,
                                               boost=d * (j - (n - 1) / 2)) for j in range(n)]
                np.testing.assert_allclose(ideal_distances(n, d, scale),
                                           direct_record_distances(fragments), atol=2e-12)

    def test_unequal_mass_packet_refinement_and_source_fixed(self):
        scale = trial_mass_scale(11, .0003)
        first = packet_target(.0001, 11, 0, scale, charge_nodes=3)
        second = packet_target(.0001, 11, 0, scale, charge_nodes=5)
        self.assertAlmostEqual(first["matched_distance"], second["matched_distance"], delta=1e-8)
        self.assertEqual(first["source_mass_unchanged"], resonance()["source_mass"])
        self.assertLessEqual(second["constant_calibration_distance"], second["matched_distance"] + 1e-13)
        self.assertGreater(second["constant_calibration_distance"], .97)

    def test_trial_is_improvement_but_not_exact_finite_mass_optimum(self):
        rows = ideal_scan()["readouts"]
        self.assertGreater(rows[1]["minimum"], rows[0]["minimum"] + .07)
        self.assertGreater(rows[2]["minimum"], rows[1]["minimum"] + 1e-7)

    def test_invalid_ordering_or_mass(self):
        with self.assertRaises(ValueError):
            trial_mass_scale(1000, .01)
        with self.assertRaises(ValueError):
            ideal_distances(10, .01)
        with self.assertRaises(ValueError):
            ideal_distances(10, .001, 0.)


if __name__ == "__main__":
    unittest.main()
