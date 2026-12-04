import unittest
import numpy as np
from fuzzy_sphere_radial_floquet import stiffness, radial_acceleration, evaluate, coefficient
from fuzzy_sphere_physical_modes import physical_modes, gradient


class RadialFloquetTests(unittest.TestCase):
    def test_radial_equation_and_native_multiplet_spectrum(self):
        for radius in (.96, 1.04):
            m = physical_modes(4, kappa=radius, alpha=1.)
            expected = []
            for ell in range(1, 4):
                expected.extend([stiffness(radius, ell, 'plus')]*(2*ell+3))
                expected.extend([stiffness(radius, ell, 'minus')]*(2*ell-1))
            np.testing.assert_allclose(m['eigenvalues'], sorted(expected), atol=1e-11)
            np.testing.assert_allclose(-gradient(m['background'], 1.),
                radial_acceleration(radius)*m['background']/radius, atol=1e-12)

    def test_nondegenerate_shift_and_convergence(self):
        for ell in (2, 4):
            for p in ('plus', 'minus'):
                result = evaluate(.004, ell, p)
                self.assertIsNotNone(result['frequency'])
                self.assertLess(result['determinant_error'], 2e-10)
                self.assertLess(result['orbit_return_error'], 1e-10)
                self.assertAlmostEqual(result['shift_per_energy'], coefficient(ell, p), delta=.001)

    def test_both_polarizations_have_same_large_ell_fractional_shift(self):
        for p in ('plus', 'minus'):
            ell = 10000
            self.assertAlmostEqual(coefficient(ell, p)/np.sqrt(ell*(ell+1)), -1., delta=.0002)

    def test_degenerate_band_does_not_claim_unique_unwrapped_frequency(self):
        radial = evaluate(.02, 1, 'minus')
        self.assertIsNone(radial['frequency'])
        self.assertIsNone(radial['floquet_growth'])
        self.assertAlmostEqual(radial['trace_half'], 1., delta=1e-10)
        shear = evaluate(.02, 1, 'plus')
        self.assertIsNone(shear['frequency'])
        self.assertEqual(shear['numerical_classification'], 'elliptic')


if __name__ == '__main__':
    unittest.main()
