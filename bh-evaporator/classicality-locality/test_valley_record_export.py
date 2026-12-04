import unittest

import numpy as np

from valley_record_export import adiabatic_recoil, calibrate, error, evolve, phase_area


class ValleyRecordExportTests(unittest.TestCase):
    def test_phase_calibration(self):
        for duration in (4, 16, 64):
            amplitude = calibrate(duration, 4)
            self.assertAlmostEqual(4 * phase_area(amplitude, duration), np.pi, places=10)

    def test_compensation_is_exact_scalar_phase(self):
        duration, omega = 4, 4
        amplitude = calibrate(duration, 4)
        ordinary = evolve(omega, duration, amplitude)
        compensated = evolve(omega, duration, amplitude, compensated=True)
        expected = complex(*compensated["coherence"]) * np.exp(-1j * omega * phase_area(amplitude, duration))
        self.assertAlmostEqual(abs(complex(*ordinary["coherence"]) - expected), 0, delta=1e-9)
        self.assertAlmostEqual(ordinary["excitation_number_branch_one"],
                               compensated["excitation_number_branch_one"], delta=1e-10)

    def test_record_export_with_vanishing_fast_excitation(self):
        amplitude = calibrate(16, 4)
        ordinary = [evolve(w, 16, amplitude) for w in (4, 8)]
        compensated = [evolve(w, 16, amplitude, compensated=True) for w in (4, 8)]
        self.assertLess(error(*ordinary), 1e-7)
        self.assertGreater(error(*compensated), 0.4999)
        self.assertLess(max(row["excitation_number_branch_one"] for row in ordinary), 1e-7)
        self.assertLess(max(row["norm_error"] for row in ordinary), 1e-9)

    def test_cutoff(self):
        amplitude = calibrate(4, 4)
        a, b = [evolve(4, 4, amplitude, cutoff=n) for n in (24, 32)]
        self.assertLess(abs(complex(*a["coherence"]) - complex(*b["coherence"])), 1e-8)

    def test_recoil_from_meter_generator(self):
        area, coupling, records = 0.7, 1.3, 3
        slope = coupling * area
        result = adiabatic_recoil(area, coupling, records)
        generator = slope * np.array([int(i).bit_count() for i in range(2**records)])
        variance = np.mean(generator**2) - np.mean(generator)**2
        self.assertAlmostEqual(result["impulse_variance"], variance)
        self.assertAlmostEqual(result["meter_qfi"], 4 * variance)
        self.assertAlmostEqual(result["mean_impulse"], -np.mean(generator))


if __name__ == "__main__":
    unittest.main()
