import unittest

import numpy as np
from scipy.integrate import quad

from dipole_receiver_geometry import electric_dipole_transfer
from spherical_receiver import (angular_grid, compact_window_transform, outgoing_gain,
                                  regular_gain, shell_projection, vacuum_covariance,
                                  vacuum_spectrum)


class SphericalReceiverTests(unittest.TestCase):
    def test_plane_wave_projection(self):
        normals, weights = angular_grid()
        propagation = np.array([1., 2., 3.])/np.sqrt(14)
        polarization = np.array([2., -1., 0.])/np.sqrt(5)
        radius = 1.3
        for omega in (0, .1, 1.2):
            fields = np.exp(1j*omega*radius*(normals@propagation))[:, None]*polarization
            projected = shell_projection(radius, fields, normals, weights)
            np.testing.assert_allclose(projected, regular_gain(radius, omega)*polarization, atol=2e-14)

    def test_interior_and_exterior_dipoles(self):
        normals, weights = angular_grid()
        radius, moment = 1., np.array([.4, -.2, .7])
        external = np.array([.3, -.4, 3.])
        for omega in (0, .2, 1.2):
            interior_fields = np.array([electric_dipole_transfer(radius*n, omega)@moment for n in normals])
            exterior_fields = np.array([electric_dipole_transfer(radius*n-external, omega)@moment for n in normals])
            np.testing.assert_allclose(shell_projection(radius, interior_fields, normals, weights),
                                       outgoing_gain(radius, omega)*moment, atol=2e-14)
            np.testing.assert_allclose(shell_projection(radius, exterior_fields, normals, weights),
                                       regular_gain(radius, omega)*(electric_dipole_transfer(-external, omega)@moment),
                                       atol=2e-14)

    def test_compact_window_and_vacuum_power(self):
        tau = 2.
        for omega in (0, np.pi/tau, 2*np.pi/tau, 1.3):
            integral = quad(lambda t: np.cos(np.pi*t/(2*tau))**4*np.cos(omega*t), -tau, tau)[0]
            self.assertAlmostEqual(compact_window_transform(omega, tau), integral, places=13)
        omega, radius = 1e-4, 1.3
        expected = 2*np.pi/675*radius**10*omega**7
        self.assertAlmostEqual(vacuum_spectrum([radius], omega)[0, 0]/expected, 1, delta=3e-9)

    def test_shell_correlations_and_spectral_projection(self):
        radii, omega = [1., 1.7], .2
        noise = vacuum_spectrum(radii, omega)
        self.assertAlmostEqual(np.linalg.det(noise), 0, delta=1e-20)
        weights = np.array([regular_gain(radii[1], omega), -regular_gain(radii[0], omega)])
        self.assertAlmostEqual(weights@noise@weights, 0, delta=1e-20)
        signal = outgoing_gain(np.array(radii), omega)
        self.assertGreater(abs(weights@signal), .01)
        first = vacuum_covariance(radii, 4, 20)
        second = vacuum_covariance(radii, 4, 40)
        np.testing.assert_allclose(first, second, atol=2e-8)
        self.assertGreater(np.linalg.eigvalsh(second).min(), 0)
        self.assertGreater(second[0, 1]/np.sqrt(second[0, 0]*second[1, 1]), .9)


if __name__ == "__main__":
    unittest.main()
