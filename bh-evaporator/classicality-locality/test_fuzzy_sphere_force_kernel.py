import unittest
import numpy as np
from numpy.testing import assert_allclose

from fuzzy_sphere_force_kernel import (
    mode_data, oscillator_kernel, sphere_kernel, thermal_free_energy,
)
from fuzzy_sphere_physical_modes import physical_modes, thermal_force, thermal_spinodal


class FuzzySphereForceKernelTests(unittest.TestCase):
    def test_modes_exclude_radius_and_match_direct_hessian(self):
        for n in (2, 3, 4):
            m = physical_modes(n, .73)
            q = m['nonradial']
            rows = mode_data(n, .73, 1.)
            eigenvalues = np.repeat(rows[:, 3], rows[:, 2].astype(int))
            assert_allclose(np.sort(eigenvalues),
                            np.linalg.eigvalsh(q.T @ m['hessian'] @ q), atol=2e-14)
            self.assertEqual(sphere_kernel(n, .73, 1., 1.)['mode_count'], 2*(n*n-1)-1)

    def test_force_correlations_against_fock_trace(self):
        size, omega, first, second, temperature = 100, 1.3, 2.7, .9, 1.1
        a = np.diag(np.sqrt(np.arange(1, size)), 1)
        q = (a+a.T)/np.sqrt(2*omega)
        force = first*q@q/2
        energy = omega*(np.arange(size)+.5)
        probs = np.exp(-energy/temperature)
        probs /= sum(probs)
        mean = probs @ np.diag(force)
        centered = force-mean*np.eye(size)
        for time in (0., .13, .77):
            evolution = np.exp(1j*(energy[:, None]-energy[None, :])*time)
            ft = centered*evolution
            forward = probs @ np.diag(ft @ centered)
            backward = probs @ np.diag(centered @ ft)
            k = oscillator_kernel(omega**2, first, second, temperature, time)
            self.assertAlmostEqual(mean, k['mean_force'], places=13)
            assert_allclose((forward+backward)/2, k['symmetric_correlation'], atol=2e-14)
            assert_allclose(forward-backward, k['force_commutator'], atol=2e-14)

    def test_static_free_energy_derivatives(self):
        n, kappa, alpha, eps = 4, .82, 1., 1e-4
        for temperature in (0., .5, 2.):
            f0 = thermal_free_energy(n, kappa, alpha, temperature)
            fp = thermal_free_energy(n, kappa+eps, alpha, temperature)
            fm = thermal_free_energy(n, kappa-eps, alpha, temperature)
            k = sphere_kernel(n, kappa, alpha, temperature)
            self.assertAlmostEqual((fp-fm)/(2*eps), k['mean_force'], delta=2e-6)
            self.assertAlmostEqual((fp+fm-2*f0)/eps**2, k['isothermal_curvature'],
                                   delta=2e-5)
            correction = k['constant_weight']/temperature if temperature else 0.
            self.assertAlmostEqual(k['collisionless_curvature']-k['isothermal_curvature'],
                                   correction, places=13)

    def test_pair_threshold_at_spinodal_in_coupling_units(self):
        for temperature in (0., .1, 1., 10.):
            s = thermal_spinodal(temperature)
            k = sphere_kernel(4, s['kappa'], s['alpha'], temperature)
            self.assertAlmostEqual(k['minimum_pair_threshold'],
                                   2*np.sqrt(2*s['kappa']*s['alpha']), places=12)
            self.assertGreaterEqual(k['minimum_pair_threshold']/s['alpha'],
                                    4/np.sqrt(3)-1e-12)

    def test_linear_frequency_has_zero_collisionless_curvature(self):
        for kappa, temperature in ((.7, .1), (.7, 2.), (1.3, 5.)):
            ell = 3.
            k = oscillator_kernel(kappa*kappa*ell*ell, 2*kappa*ell*ell,
                                  2*ell*ell, temperature)
            self.assertAlmostEqual(k['collisionless_curvature'], 0., places=13)
            self.assertLess(k['isothermal_curvature'], 0.)

    def test_uniform_scaling_preserves_thermal_occupations_and_force(self):
        for temperature in (.1, 1., 10.):
            s = thermal_spinodal(temperature)
            kappa = s['kappa']
            reference = thermal_force(kappa, temperature)[0]
            for scale in (.9, 1.1):
                self.assertAlmostEqual(thermal_force(scale*kappa, scale*temperature)[0],
                                       reference, places=13)
            bare = 1.5*kappa*kappa-s['alpha']*kappa
            self.assertGreater(bare, 0.)
            self.assertAlmostEqual(bare, -thermal_force(kappa, temperature)[1], places=12)


if __name__ == '__main__':
    unittest.main()
