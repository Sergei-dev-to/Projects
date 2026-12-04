import unittest

import numpy as np
from scipy.integrate import quad

from supersymmetric_valley import fast_check, supercharge_check


class SupersymmetricValleyTests(unittest.TestCase):
    def test_complete_supercharge_square(self):
        for mass, coupling in ((1, 1), (3, 0.7)):
            self.assertLess(supercharge_check(mass=mass, coupling=coupling), 1e-12)

    def test_geometric_and_virtual_cancellation(self):
        for radius in (4, 8, 16):
            result = fast_check(radius)
            self.assertAlmostEqual(result["fast_vacuum_energy"], 0, places=12)
            self.assertAlmostEqual(result["leading_scalar_sum"], 0, places=13)
            self.assertGreater(result["born_huang_term"], 0)
            self.assertGreater(result["conditional_qfi_leading"], 0)
            self.assertLess(abs(result["residual_after_leading_geometric_term"]),
                            result["born_huang_term"] / radius**3)

    def test_momentum_readout_information_survives(self):
        radius = 8
        density = lambda p: np.exp(-p*p/radius) / np.sqrt(np.pi*radius)
        score = lambda p: -1/(2*radius) + p*p/radius**2
        information = quad(lambda p: density(p)*score(p)**2, -np.inf, np.inf)[0]
        self.assertAlmostEqual(information, fast_check(radius)["conditional_qfi_leading"], places=11)

    def test_fast_cutoff(self):
        self.assertAlmostEqual(fast_check(4, cutoff=12)["clamped_fast_lowest_energy"],
                               fast_check(4, cutoff=20)["clamped_fast_lowest_energy"], places=12)


if __name__ == "__main__":
    unittest.main()
