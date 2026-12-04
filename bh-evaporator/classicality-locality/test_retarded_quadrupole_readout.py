"""Independent pulse, kernel-normalization, and near-zone error checks."""

import unittest

import numpy as np
from scipy.integrate import quad

from point_curvature_readout import triangular_derivative_norm
from retarded_quadrupole_readout import diagnostics, pulse_integrals, quadrupole_gram


class RetardedQuadrupoleTests(unittest.TestCase):
    def test_pulse_antiderivatives_against_convolution(self):
        width = 1.7
        for u in (-3., -.8, .6, 3.):
            values = pulse_integrals(u, width)
            for index, power in ((2, 0), (3, 1), (4, 2)):
                def integrand(s):
                    return ((1-abs(s)/width)/width
                            * ((u-s)**power if s < u else 0.))
                reference = quad(integrand, -width, width,
                                 points=sorted(set([-width, 0., width]
                                                  + ([u] if abs(u) < width else []))))[0]
                self.assertAlmostEqual(values[index], reference, places=11)

    def test_radiation_block_and_scaling(self):
        gram = quadrupole_gram(4., 64., 1000.)
        self.assertAlmostEqual(gram[0, 0], triangular_derivative_norm(4., 64.), places=7)
        scaled = quadrupole_gram(12., 192., 3000., width=3.)
        np.testing.assert_allclose(scaled, 9*gram, rtol=2e-9, atol=1e-12)

    def test_psd_and_quadrature(self):
        for after in (16., 256., 2048.):
            gram = quadrupole_gram(4., after, 10000., order=64)
            fine = quadrupole_gram(4., after, 10000., order=128)
            np.testing.assert_allclose(gram, fine, rtol=2e-6, atol=1e-9)
            self.assertGreaterEqual(np.linalg.eigvalsh(gram)[0], -1e-10)

    def test_step_asymptotic_from_torsion_integral(self):
        # On a long interval the smoothed step fills almost all of its length.
        after = 10000.
        radius = 1e8
        gram = quadrupole_gram(4., after, radius, order=120)
        predicted = 9*np.pi*(after+4)**6/(24576*radius**4)
        self.assertAlmostEqual(gram[2, 2]/predicted, 1., places=6)

    def test_error_in_old_filter_differs_from_full_dual_norm(self):
        d = diagnostics(quadrupole_gram(4., 2048., 10000.))
        self.assertGreater(d['correction_norm_ratio'], 1.)
        self.assertLess(abs(d['radiation_filter_fractional_shift']), .11)
        self.assertAlmostEqual(d['full_squared_norm_ratio'],
                               1+2*d['radiation_filter_fractional_shift']
                               + d['correction_norm_ratio']**2, places=12)

    def test_validation(self):
        for args in ((0., 4., 10.), (4., np.inf, 10.), (4., 4., -1.)):
            with self.assertRaises(ValueError):
                quadrupole_gram(*args)
        with self.assertRaises(ValueError):
            pulse_integrals(0., 0.)


if __name__ == '__main__':
    unittest.main()
