import unittest

import sympy as sp

from hall_nematic_parameter import (coulomb_energy, gaussian_norm,
                                   split_zero_sectors, three_particle_onset)


class HallNematicParameterTests(unittest.TestCase):
    def test_gaussian_monomial_norm(self):
        z = sp.Symbol("z")
        self.assertEqual(gaussian_norm(3 * z**2, (z,)), 72)

    def test_two_particle_norms_and_relative_channels(self):
        self.assertEqual(split_zero_sectors(2), ((32, ((2, 32),)), (1, ((0, 1),))))

    def test_relative_coordinate_transform_preserves_norm(self):
        for n in (2, 3, 4):
            for norm, weights in split_zero_sectors(n):
                self.assertEqual(sp.simplify(sum(w for _, w in weights) - norm), 0)
                self.assertTrue(all(m % 2 == 0 and w > 0 for m, w in weights))

    def test_two_particle_energy(self):
        x, delta = sp.symbols("x delta")
        expected = (32 * 3 * sp.sqrt(sp.pi) / 16
                    + x * (sp.sqrt(sp.pi) / 2 + delta)) / (32 + x)
        self.assertEqual(sp.simplify(coulomb_energy(2, x, delta) - expected), 0)

    def test_no_alpha2_or_alpha6_in_finite_energy(self):
        alpha, x, delta = sp.symbols("alpha x delta", real=True)
        for n in (2, 3):
            energy = coulomb_energy(n, x, delta).subs(x, alpha**4)
            series = sp.series(energy, alpha, 0, 9).removeO().expand()
            self.assertEqual(series.coeff(alpha, 2), 0)
            self.assertEqual(series.coeff(alpha, 6), 0)

    def test_two_particle_slope_zero_is_flat_not_ordered(self):
        x = sp.Symbol("x")
        delta = -5 * sp.sqrt(sp.pi) / 16
        self.assertEqual(sp.simplify(coulomb_energy(2, x, delta)), 3 * sp.sqrt(sp.pi) / 16)

    def test_reject_unsupported_size(self):
        for n in (1, 5, True, 2.5):
            with self.assertRaises(ValueError):
                split_zero_sectors(n)

    def test_three_particle_critical_energy_global_minimum(self):
        x = sp.Symbol("x", nonnegative=True)
        critical = -329 * sp.sqrt(sp.pi) / 1024
        energy = coulomb_energy(3, x, critical)
        difference = 9 * sp.sqrt(sp.pi) * x**2 * (37*x + 7056) / (
            8192 * (x**3 + 144*x**2 + 5184*x + 101376))
        self.assertEqual(sp.simplify(energy - energy.subs(x, 0) - difference), 0)

    def test_variational_alpha_and_tensor_parameter_have_different_exponents(self):
        onset = three_particle_onset()
        self.assertAlmostEqual(onset["alpha_exponent"], 0.25, delta=1e-4)
        self.assertAlmostEqual(onset["lambda_exponent"], 0.5, delta=2e-4)


if __name__ == "__main__":
    unittest.main()
