import unittest

import numpy as np

from dipole_receiver_geometry import electric_dipole_transfer, null_axis, response_paths


class DipoleReceiverTests(unittest.TestCase):
    def test_static_tensor_reality_and_retarded_derivatives(self):
        direction = np.array([0., 0., 1.])
        transfer = electric_dipole_transfer(np.array([2., 0, 0]), 0)
        np.testing.assert_allclose(transfer@direction, -direction/(32*np.pi), atol=1e-15)
        frequencies = np.array([.02, .3, 1.])
        np.testing.assert_allclose(electric_dipole_transfer([2, 0, 0], -frequencies),
                                   electric_dipole_transfer([2, 0, 0], frequencies).conj())
        # Exponential time profile: p'=s p, p''=s^2 p, retarded by distance.
        s, radius = .3, 2.
        calculated = electric_dipole_transfer([radius, 0, 0], 1j*s)@direction
        expected = -direction*np.exp(-s*radius)*(radius**-3+s/radius**2+s*s/radius)/(4*np.pi)
        np.testing.assert_allclose(calculated, expected, atol=1e-15)

    def test_static_and_induction_null_with_body_sensitivity(self):
        source, direction = np.array([0., 0., 3.]), np.array([0., 0., 1.])
        for x in (-2., 2.):
            receiver = np.array([x, 0, 0])
            axis = null_axis(source, receiver, direction)
            normal = (receiver-source)/np.linalg.norm(receiver-source)
            static = (3*np.outer(normal, normal)-np.eye(3))@direction
            radiation = (np.outer(normal, normal)-np.eye(3))@direction
            self.assertAlmostEqual(axis@static, 0, places=14)
            self.assertAlmostEqual((axis@radiation)/axis[2], -2/3, places=14)
            direct, scattered = response_paths(source, receiver, direction, axis, 0, 1)
            self.assertAlmostEqual(abs(direct), 0, places=15)
            self.assertGreater(abs(scattered), 1e-5)

    def test_low_frequency_orders(self):
        source, receiver, direction = np.array([0., 0., 3.]), np.array([2., 0., 0.]), np.array([0., 0., 1.])
        axis = null_axis(source, receiver, direction)
        omega = np.array([1e-5, 2e-5])
        susceptibility = 1/(1-1j*omega)-1
        direct, scattered = response_paths(source, receiver, direction, axis, omega, susceptibility)
        self.assertAlmostEqual(abs(direct[1]/direct[0]), 4, delta=1e-5)
        self.assertAlmostEqual(abs(scattered[1]/scattered[0]), 2, delta=1e-7)
        expected_ratio = 4*np.pi*3**3*2**3/(3*np.sqrt(13))
        self.assertAlmostEqual(abs(direct[0]/scattered[0])/omega[0], expected_ratio, delta=.001)

    def test_alignment_error_restores_static_leakage(self):
        source, receiver, direction = np.array([0., 0., 3.]), np.array([2., 0., 0.]), np.array([0., 0., 1.])
        axis = null_axis(source, receiver, direction)
        direct_vector = (electric_dipole_transfer(receiver-source, 0)@direction).real
        orthogonal = direct_vector/np.linalg.norm(direct_vector)
        values = []
        for angle in (.001, .002):
            tilted = axis*np.cos(angle)+orthogonal*np.sin(angle)
            direct, _ = response_paths(source, receiver, direction, tilted, 0, 0)
            values.append(abs(direct))
        self.assertAlmostEqual(values[1]/values[0], 2*np.cos(.001), places=12)


if __name__ == "__main__":
    unittest.main()
