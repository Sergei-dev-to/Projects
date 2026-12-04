import unittest

import numpy as np
from numpy.testing import assert_allclose
from scipy.integrate import quad
from scipy.special import jv

from c1_incoming_state import (excess_kernel, particle_probabilities, phase,
                                phase_derivative, spectrum)


class IncomingStateTests(unittest.TestCase):
    def test_phase_matches_previous_classical_pulse(self):
        from c1_map_regime import profile
        eps, kappa, mu, hbar = .01, .5, 100., .001
        sigma = np.sqrt(kappa*eps)
        nu = mu*eps*sigma/hbar
        z = np.linspace(-4, 4, 21)
        assert_allclose(-hbar/mu/sigma*phase_derivative(z, nu),
                        profile(sigma*z, eps, kappa)[0], atol=1e-14)
        self.assertAlmostEqual(quad(lambda x: phase_derivative(x, nu), -12, 12)[0],
                               0., delta=1e-12)

    def test_subtracted_kernel_and_coincidence(self):
        for z in (-2., -.3, .8, 2.):
            exact = excess_kernel(z, z, 3.)
            split = excess_kernel(z+1e-5/2, z-1e-5/2, 3., edge=2.)
            self.assertAlmostEqual(split.real, exact, delta=2e-9)
        c = excess_kernel(.3, -.7, 2., edge=1.2)
        self.assertAlmostEqual(abs(c-excess_kernel(-.7, .3, 2., edge=1.2).conjugate()),
                               0., delta=1e-14)

    def test_unitary_spectrum_charge_and_grid(self):
        coarse = spectrum(20., length=80., points=16384)
        fine = spectrum(20., length=80., points=32768)
        coefficients = fine["coefficients"].copy()
        coefficients[0] += 1
        self.assertAlmostEqual(np.sum(abs(coefficients)**2), 1., delta=1e-14)
        self.assertAlmostEqual(fine["particles"], fine["holes"], delta=1e-12)
        self.assertAlmostEqual(fine["particles"], coarse["particles"], delta=1e-12)
        self.assertAlmostEqual(spectrum(-20.)["particles"], fine["holes"], delta=1e-12)

    def test_weak_and_many_cell_limits(self):
        weak = spectrum(.001, length=160., points=65536)
        self.assertAlmostEqual(weak["particles"]/.001**2, 1/(4*np.pi), delta=1e-7)
        strong = spectrum(100., length=160., points=65536)
        self.assertLess(abs(strong["particles"]/strong["semiclassical"]-1), .01)
        self.assertLess(abs(weak["vacuum_exponent"]/.001**2-1/(4*np.pi)), 1e-7)

    def test_crossing_block_trace_and_vacuum(self):
        for nu in (1., 5., 10.):
            result = spectrum(nu, length=40.)
            probabilities = particle_probabilities(result, cutoff=160)
            self.assertAlmostEqual(probabilities.sum(), result["particles"], delta=1e-10)
            self.assertAlmostEqual(np.log1p(-probabilities).sum(),
                                   -result["vacuum_exponent"], delta=2e-7)

    def test_independent_sinusoidal_bessel_control(self):
        points, nu = 4096, 3.
        z = 2*np.pi*np.arange(points)/points
        coefficients = np.fft.fft(np.exp(1j*nu*np.sin(z)))/points
        modes = np.arange(1, 80)
        assert_allclose(coefficients[modes], jv(modes, nu), atol=2e-15)
        result = dict(coefficients=coefficients)
        probabilities = particle_probabilities(result, cutoff=80)
        self.assertAlmostEqual(probabilities.sum(), np.sum(modes*jv(modes, nu)**2),
                               delta=1e-12)
        self.assertAlmostEqual(np.log1p(-probabilities).sum(), -nu**2/4, delta=1e-11)

    def test_energy_and_full_one_edge_wick_variance(self):
        nu, length = 3., 40.
        result = spectrum(nu, length=length)
        self.assertAlmostEqual(result["energy"], 3*nu**2/(16*np.sqrt(np.pi)),
                               delta=1e-12)
        self.assertAlmostEqual(result["energy_variance"], nu**2/(2*np.pi),
                               delta=1e-7)
        coefficients = result["coefficients"].copy()
        coefficients[0] += 1
        modes = np.arange(-240, 241)
        unitary = coefficients[(modes[:, None]-modes[None, :]) % len(coefficients)]
        transformed = unitary.conj().T @ (-modes[:, None]*unitary)
        central = np.arange(-60, 60)
        center = transformed[np.ix_(central+240, central+240)]
        difference = central[:, None]-central[None, :]
        expected = (np.diag(-central)-1j*difference
                    * result["phase_coefficients"][difference % len(coefficients)])
        assert_allclose(center, expected, atol=2e-12)
        crossing = center[:60, 60:]
        variance = (2*np.pi/length)**2*np.sum(abs(crossing)**2)
        self.assertAlmostEqual(variance, result["energy_variance"], delta=1e-12)


if __name__ == "__main__":
    unittest.main()
