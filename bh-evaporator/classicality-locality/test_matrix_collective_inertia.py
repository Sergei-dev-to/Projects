import unittest

import numpy as np

from matrix_collective_inertia import (
    adiabatic_parameter_squared, coefficients, log_vacuum_fidelity,
)
from matrix_record_response import link_coefficients


class CollectiveInertiaTests(unittest.TestCase):
    def test_two_real_modes_match_existing_link(self):
        for radius in (2, 8, 32):
            result = coefficients(radius, 2)
            link = link_coefficients(radius, mass=0)
            self.assertAlmostEqual(result["induced_mass"], link["inertia"])
            self.assertAlmostEqual(result["quantum_fisher_information"], 4 * link["metric"])

    def test_induced_only_cancellation(self):
        for modes in (2, 20, 200000):
            for radius in (2, 16):
                self.assertAlmostEqual(adiabatic_parameter_squared(radius, 0.5, modes), 8)
                self.assertAlmostEqual(adiabatic_parameter_squared(radius, 0.9, modes), 8 / 9)

    def test_energy_conservation_derivation(self):
        radius0, fraction, modes, mass, coupling = 16, 0.6, 12, 3, 0.7
        radius = radius0 * fraction
        initial = coefficients(radius0, modes, coupling)
        final = coefficients(radius, modes, coupling)
        velocity_squared = 2 * (initial["vacuum_energy"] - final["vacuum_energy"]) / (mass + final["induced_mass"])
        self.assertAlmostEqual(velocity_squared / (coupling**2 * radius**4),
                               adiabatic_parameter_squared(radius0, fraction, modes, mass, coupling))

    def test_more_witnesses_do_not_create_adiabaticity(self):
        values = [adiabatic_parameter_squared(16, 0.5, n, bare_mass=1) for n in (2, 20, 200)]
        self.assertTrue(np.all(np.diff(values) > 0))
        fidelities = [log_vacuum_fidelity(16, 17, n) for n in (2, 20, 200)]
        self.assertTrue(np.all(np.diff(fidelities) < 0))


if __name__ == "__main__":
    unittest.main()
