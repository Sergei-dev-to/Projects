"""Checks of the higher-order Green-kernel application."""

import unittest

import numpy as np
from scipy.integrate import quad
from scipy.special import gamma, jv

from point_curvature_readout import (
    curvature_green, impulse_derivative_norm, triangular_derivative_norm,
)


class PointCurvatureReadoutTests(unittest.TestCase):
    def test_green_against_boggio_integral(self):
        for u, v in ((0., .3), (-.7, .9), (.8, .99), (.99, -.99)):
            zeta = (1-u*u)*(1-v*v)/(u-v)**2
            integral = quad(lambda t: t**1.5/np.sqrt(1+t), 0, zeta, epsabs=1e-12)[0]
            reference = abs(u-v)**4/(18*np.pi)*integral
            self.assertAlmostEqual(curvature_green(u, v, 1., 1.), reference, places=12)

    def test_torsion_normalization_and_scale(self):
        for u in (0., .3, .8):
            integral = quad(lambda v: curvature_green(u, v, 1., 1.), -1, 1,
                            points=[u], epsabs=1e-11)[0]
            self.assertAlmostEqual(integral, (1-u*u)**2.5/120, places=10)
        self.assertAlmostEqual(curvature_green(.6, -.9, 3., 6.),
                               3**4*curvature_green(.2, -.3, 1., 2.), places=12)

    def test_impulse_norm_from_kernel_mixed_derivative(self):
        step = 1e-4
        for before, after in ((1., 1.), (1., 4.), (2., 9.), (1., np.inf)):
            direct = (curvature_green(step, step, before, after)
                      + curvature_green(-step, -step, before, after)
                      - 2*curvature_green(step, -step, before, after))/(4*step**2)
            self.assertAlmostEqual(direct, impulse_derivative_norm(before, after), places=6)

    def test_pulse_limit_and_quadrature_convergence(self):
        for before, after in ((1., 1.), (1., 4.), (1., np.inf)):
            narrow = triangular_derivative_norm(before, after, width=.002)
            self.assertLess(abs(narrow-impulse_derivative_norm(before, after)), 1e-5)
        coarse = triangular_derivative_norm(2., 5., order=40)
        fine = triangular_derivative_norm(2., 5., order=80)
        self.assertAlmostEqual(coarse, fine, places=8)

    def test_compact_spectral_witness_below_optimum(self):
        # g(u)=u(1-u^2)^3 on (-1,1), g'(0)=1; Fourier from a Bessel identity.
        coefficient = np.sqrt(np.pi)*gamma(4)*2**3.5
        norm = quad(lambda w: coefficient**2/np.pi*jv(4.5, w)**2/w**2,
                    0, 2000, epsabs=1e-6, limit=3000)[0]
        self.assertLess(1/norm, impulse_derivative_norm(1., 1.))
        self.assertGreater(1/norm, .75*impulse_derivative_norm(1., 1.))

    def test_fixed_start_saturation(self):
        values = [triangular_derivative_norm(4., t) for t in (4., 16., 64., 1024., np.inf)]
        self.assertTrue(np.all(np.diff(values) > 0))
        self.assertAlmostEqual(impulse_derivative_norm(4., np.inf), 32/np.pi)
        self.assertAlmostEqual(impulse_derivative_norm(1., 1.), 1/(18*np.pi))
        self.assertAlmostEqual(triangular_derivative_norm(4., 1e10), values[-1], places=7)


if __name__ == "__main__":
    unittest.main()
