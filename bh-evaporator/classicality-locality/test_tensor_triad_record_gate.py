import itertools
import unittest

import numpy as np

from tensor_triad_record_gate import (commuting_readout, cubic_kernel, exchange_vertices,
                                     geometry, kernel_contour_check, polarizations,
                                     reduce_matrix, scalar_delta, scalar_distance)


class TensorTriadRecordTests(unittest.TestCase):
    def test_tt_and_normalization(self):
        momentum = np.array([1., 2., 3.])
        eps = polarizations(momentum)
        np.testing.assert_allclose(eps @ momentum, 0, atol=1e-14)
        np.testing.assert_allclose(np.trace(eps, axis1=1, axis2=2), 0, atol=1e-14)
        np.testing.assert_allclose(np.einsum("sij,tij->st", eps, eps), 2 * np.eye(2), atol=1e-14)

    def test_conserved_noncollinear_angular_factor(self):
        for angle in np.linspace(0, np.pi, 13):
            momenta = geometry(transverse=(3 * np.cos(angle), 3 * np.sin(angle)))
            first, second = exchange_vertices(momenta)
            self.assertAlmostEqual(first @ second, .1**2 * 9 * np.cos(2 * angle), delta=1e-14)
        first, second = exchange_vertices(geometry(transverse=(0., 0.)))
        np.testing.assert_allclose(second, 0, atol=1e-14)

    def test_polarization_sum_is_rotation_invariant(self):
        rotation, _ = np.linalg.qr(np.random.default_rng(12).normal(size=(3, 3)))
        momenta = geometry(transverse=(3., 1.))
        a, b = exchange_vertices(momenta)
        c, d = exchange_vertices(momenta @ rotation.T)
        self.assertAlmostEqual(a @ b, c @ d, delta=1e-13)

    def test_cubic_kernel_against_damped_contour(self):
        for eta in (-.3, -.02):
            for tilt in (.3, .6):
                expected = cubic_kernel((.3, 1.2, 1.), eta)
                self.assertAlmostEqual(kernel_contour_check((.3, 1.2, 1.), eta, tilt), expected, delta=1e-8)

    def test_late_phase_pole_and_finite_amplitude_kernel(self):
        k = np.array([.3, 1.2, 1.])
        total = k.sum()
        limit = -total + (k[0]*k[1] + k[0]*k[2] + k[1]*k[2]) / total + k.prod() / total**2
        eta = -1e-6
        value = cubic_kernel(k, eta)
        self.assertAlmostEqual(-eta * value.real, 1, delta=1e-10)
        self.assertAlmostEqual(value.imag, limit, delta=1e-10)

    def test_all_proper_scalar_fragments_are_blind(self):
        delta = scalar_delta([.2, 0.], [.15, .04], 6)
        self.assertGreater(np.linalg.norm(delta), .01)
        for size in (1, 2):
            for keep in itertools.combinations(range(3), size):
                np.testing.assert_allclose(reduce_matrix(delta, 6, keep), 0, atol=1e-14)

    def test_orthogonal_polarizations_cancel_scalar_record(self):
        np.testing.assert_allclose(scalar_delta([.4, 0.], [0., .2]), 0, atol=1e-14)
        self.assertEqual(commuting_readout([.4, 0.], [0., .2])["total_variation"], 0.)

    def test_weak_distance_coefficient_and_positive_reader(self):
        first, second = [.003, 0.], [.003, 0.]
        self.assertAlmostEqual(scalar_distance(first, second, 6) / .003**2, 4, delta=.002)
        first, second = [.2, 0.], [.15, 0.]
        lower, higher = scalar_distance(first, second, 8), scalar_distance(first, second, 10)
        self.assertAlmostEqual(lower, higher, delta=1e-5)
        reader = commuting_readout(first, second)["total_variation"]
        self.assertGreater(reader, .01)
        self.assertLess(reader, higher)


if __name__ == "__main__":
    unittest.main()
