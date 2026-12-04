import unittest

import numpy as np
from scipy.optimize import minimize_scalar

from matrix_thermal_audit import fitted_force_locations, spectrum_and_slopes, thermal_observables


class MatrixThermalAuditTests(unittest.TestCase):
    def test_thermodynamic_identity_and_numerical_derivatives(self):
        r, temperature, step = 4, 2, 1e-4
        value = thermal_observables(r, temperature)
        left, right = [thermal_observables(q, temperature) for q in (r-step, r+step)]
        self.assertAlmostEqual(value["mechanical_force"], value["temperature_times_entropy_gradient"]
                               - value["internal_energy_gradient"], places=12)
        self.assertAlmostEqual(value["mechanical_force"], -(right["free_energy"]-left["free_energy"])/(2*step), places=8)
        self.assertAlmostEqual(value["temperature_times_entropy_gradient"], temperature*(right["entropy"]-left["entropy"])/(2*step), places=8)
        self.assertAlmostEqual(value["internal_energy_gradient"], (right["internal_energy"]-left["internal_energy"])/(2*step), places=8)

    def test_parameter_dependent_energy_shift(self):
        original = thermal_observables(4, 2)
        shifted = thermal_observables(4, 2, energy_shift_slope=0.7)
        self.assertAlmostEqual(original["entropy"], shifted["entropy"], places=12)
        self.assertAlmostEqual(original["temperature_times_entropy_gradient"], shifted["temperature_times_entropy_gradient"], places=12)
        self.assertAlmostEqual(original["mechanical_force"] - 0.7, shifted["mechanical_force"], places=12)

    def test_zero_temperature_limit_has_vacuum_force(self):
        value = thermal_observables(4, 0.01)
        _, slopes = spectrum_and_slopes(4)
        self.assertAlmostEqual(value["mechanical_force"], -slopes[0], places=12)
        self.assertLess(abs(value["temperature_times_entropy_gradient"]), 1e-12)
        self.assertGreater(abs(value["mechanical_force"]), 1)

    def test_fit_minimum_is_not_force_zero(self):
        for a, b, temperature in ((10.56, 14.2, 1), (3, 5, 2)):
            locations = fitted_force_locations(a, b, temperature)
            force = lambda r: -a * temperature**2/r**2 + b * temperature**3/r**3
            self.assertAlmostEqual(force(locations["zero_after_constant_subtraction"]), 0, places=12)
            result = minimize_scalar(force, bounds=(locations["minimum"]*0.7, locations["minimum"]*1.3), method="bounded")
            self.assertAlmostEqual(result.x, locations["minimum"], places=5)
            self.assertAlmostEqual(locations["minimum_to_zero_ratio"], 1.5, places=12)

    def test_cutoff_convergence(self):
        a, b = [thermal_observables(4, 1, cutoff=n) for n in (8, 10)]
        for key in a:
            self.assertLess(abs(a[key] - b[key]), 1e-7)


if __name__ == "__main__":
    unittest.main()
