import unittest

import numpy as np
from numpy.testing import assert_allclose
from scipy.linalg import expm

from koopman_lift_gate import (
    J, commuting_inertia, doubled_symbol, frozen_linear_generator,
    norm_squared, ordinary_symbol, positive_metric,
)


class KoopmanLiftGateTests(unittest.TestCase):
    def test_exact_symbol_square_and_adjoint(self):
        for p, q, omega, mass in ((0, 2, 1, 1), (3, 1, .7, 2), (1, -2, 2, .3)):
            h = doubled_symbol(p, q, omega, mass)
            assert_allclose(h @ h, (mass**2+omega**2*(p*p-q*q))*np.eye(2),
                            atol=2e-14)
            assert_allclose(h-h.conj().T, 2*omega*q*J)

    def test_complex_spectrum_at_nonzero_linked_mass_and_frequency(self):
        eigenvalues = np.linalg.eigvals(doubled_symbol(0, 2))
        assert_allclose(np.sort(eigenvalues.imag), [-np.sqrt(3), np.sqrt(3)])
        assert_allclose(eigenvalues.real, 0, atol=1e-15)
        self.assertGreater(norm_squared(1), 10)
        for time in (0, .1, .5, 1):
            expected = np.cosh(np.sqrt(3)*time)**2+np.sinh(np.sqrt(3)*time)**2/3
            assert_allclose(norm_squared(time), expected, rtol=2e-14)

    def test_ordinary_lift_control_is_unitary(self):
        for p, q in ((0, 2), (1, -1), (2, 3)):
            phase = np.exp(-1j*ordinary_symbol(p, q)*1.7)
            assert_allclose(abs(phase), 1, atol=1e-15)
        h = doubled_symbol(2, 0)
        u = expm(-1j*h)
        assert_allclose(u.conj().T @ u, np.eye(2), atol=1e-15)

    def test_zero_jordan_mode_is_not_a_stable_oscillator(self):
        y = np.array([1., 2., 3.])
        inertia = commuting_inertia(y)
        assert_allclose(np.linalg.eigvalsh(inertia), [0, 14, 14], atol=1e-14)
        s = frozen_linear_generator(y)
        null = np.concatenate([y, np.zeros(3)])
        generalized = np.concatenate([np.zeros(3), y])
        assert_allclose(s @ null, 0, atol=1e-14)
        assert_allclose(s @ generalized, null)
        assert_allclose(expm(.3*s) @ generalized, generalized+.3*null, atol=1e-14)
        # The secular momentum is excluded by the linearized Gauss constraint.
        self.assertNotEqual(np.dot(y, generalized[3:]), 0)

    def test_positive_restricted_metric_and_hermitian_similarity(self):
        for p, q, omega, mass in ((1, 1, 1, 1), (3, -2, .7, 2), (0, 0, 1, 1)):
            h = doubled_symbol(p, q, omega, mass)
            eta = positive_metric(p, q, omega, mass)
            values, vectors = np.linalg.eigh(eta)
            self.assertGreater(values.min(), 0)
            assert_allclose(h.conj().T @ eta, eta @ h, atol=3e-15)
            root = (vectors*np.sqrt(values)) @ vectors.conj().T
            hermitian = root @ h @ np.linalg.inv(root)
            assert_allclose(hermitian, hermitian.conj().T, atol=5e-15)
            u = expm(-1j*1.3*h)
            assert_allclose(u.conj().T @ eta @ u, eta, atol=5e-15)

    def test_metric_condition_number_near_sector_boundary(self):
        for p in (1, 10, 100):
            eta = positive_metric(p, p)
            expected = (np.sqrt(p*p+1)+p)**2
            assert_allclose(np.linalg.cond(eta), expected, rtol=1e-10)
        with self.assertRaises(ValueError):
            positive_metric(0, 2)
        with self.assertRaises(ValueError):
            positive_metric(0, 1)

    def test_stable_fourier_modes_not_closed_under_angle_operation(self):
        p, q = 1, 1
        self.assertGreater(1+p*p-q*q, 0)
        self.assertLess(1+p*p-(q+1)**2, 0)
        # Projection changes a unitary angle shift into a truncated shift.
        allowed = [k for k in range(-3, 4) if 1+p*p-k*k > 0]
        assert_allclose(allowed, [-1, 0, 1])
        shift = np.zeros((len(allowed), len(allowed)))
        for column, k in enumerate(allowed):
            if k+1 in allowed:
                shift[allowed.index(k+1), column] = 1
        self.assertEqual(np.linalg.norm(shift @ shift.T-shift.T @ shift, 2), 1)
        self.assertEqual(np.linalg.norm(shift[:, -1]), 0)


if __name__ == "__main__":
    unittest.main()
