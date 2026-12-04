import unittest

import numpy as np

from syk_thermal_kernels import (conformal_triangle, fermion_forward, fermion_inverse,
                                 solve, triangle_kernel)


class ThermalKernelTests(unittest.TestCase):
    def test_fermionic_transform(self):
        beta, count = 3.0, 128
        times = beta*(np.arange(count)+0.5)/count
        signal = np.exp(-1j*7*np.pi*times/beta)
        modes = fermion_forward(signal, beta)
        target = np.zeros(count, complex)
        target[3] = beta
        np.testing.assert_allclose(modes, target, atol=1e-13)
        np.testing.assert_allclose(fermion_inverse(modes, beta), signal, atol=1e-13)

    def test_triangle_fourier_normalization(self):
        beta, count = 2.0, 128
        times = beta*(np.arange(count)+0.5)/count
        f = 1+0.4*np.cos(2*np.pi*times/beta)
        self.assertAlmostEqual(triangle_kernel(f, beta), beta**2*(1+2*0.2**3), places=12)

    def test_high_temperature_and_grid_control(self):
        hot = solve(0.01, 256)
        self.assertAlmostEqual(hot["k2"]/0.01, 1, delta=1e-5)
        self.assertAlmostEqual(hot["k3"]/0.01**2, 1, delta=2e-5)
        coarse, fine = solve(16, 2048), solve(16, 4096)
        self.assertLess(abs(coarse["energy_density"]-fine["energy_density"]), 2e-6)
        self.assertLess(abs(coarse["k3"]-fine["k3"]), 0.002)
        self.assertLess(fine["residual"], 1e-12)
        self.assertTrue(np.all(fine["g"] > 0))

    def test_conformal_triangle_integral_and_linear_temperature(self):
        from scipy.integrate import quad

        beta, cutoff = 12.0, 0.8
        angle = np.pi*cutoff/beta
        integral = 4*quad(lambda v: np.log(np.sin(angle+v)/np.sin(angle))/np.sin(v)**2,
                          angle, np.pi-2*angle, epsabs=1e-11)[0]
        expected = (2/np.sqrt(np.pi))**3*np.pi/beta*integral
        self.assertAlmostEqual(conformal_triangle(beta, cutoff), expected, places=11)
        first = conformal_triangle(10000, cutoff)
        second = conformal_triangle(20000, cutoff)
        slope = (second-first)/(1/10000-1/20000)
        self.assertAlmostEqual(slope, 32*np.sqrt(np.pi), delta=0.02)


if __name__ == "__main__":
    unittest.main()
