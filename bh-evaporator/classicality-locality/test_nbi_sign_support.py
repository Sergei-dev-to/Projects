import unittest

import numpy as np
from numpy.testing import assert_allclose
from scipy.integrate import quad

from nbi_sign_support import (
    branch_rows, fugacity_coefficients, marked_scalar_weight, sign_kernel,
)


class NBISignSupportTests(unittest.TestCase):
    def test_negative_scalar_against_rotated_auxiliary_integral(self):
        for a in (.5, 1., 2.):
            # Positive Y contour rotated to +i t; common normalization removed.
            radial = quad(lambda t: t**(-1.5)*np.exp(-a*a/(4*t)-t),
                          0, np.inf, epsabs=1e-12, epsrel=1e-12)[0]
            _, upper = branch_rows([-a*a])
            assert_allclose(-1j*radial/(2*np.sqrt(np.pi)), upper[0, 0], atol=1e-12)

    def test_scalar_branches_and_regulator_limit(self):
        lower, upper = branch_rows([-4.])
        assert_allclose(lower[0, 0], .5j*np.exp(-2))
        assert_allclose(upper, -lower)
        errors = [abs(sign_kernel([-4.], epsilon=eps)) for eps in (.01, .001, .0001)]
        self.assertLess(errors[1], errors[0]/9)
        self.assertLess(errors[2], errors[1]/9)
        plus, minus = branch_rows([4.])
        assert_allclose(plus+minus, [[np.cos(2.)]])

    def test_multilinear_expansion_matches_direct_determinant(self):
        for values in ([-1., 4.], [-4., -1., 9.], [-4., -1., 4., 9.]):
            coefficients = fugacity_coefficients(values)
            for z in (.2, 1., 1j, np.exp(.17j)):
                assert_allclose(np.polynomial.polynomial.polyval(z, coefficients),
                                sign_kernel(values, z), atol=1e-14, rtol=1e-12)

    def test_zero_order_equals_negative_inertia_in_examples(self):
        for values in ([-1., 4.], [-4., -1., 9.], [-4., -1., 4., 9.]):
            count = sum(value < 0 for value in values)
            coefficients = fugacity_coefficients(values)
            for order in range(count):
                derivative = np.polynomial.polynomial.polyder(coefficients, order)
                self.assertLess(abs(np.polynomial.polynomial.polyval(1., derivative)), 1e-13)
            first = np.polynomial.polynomial.polyder(coefficients, count)
            self.assertGreater(abs(np.polynomial.polynomial.polyval(1., first)), 1e-8)
            permuted = list(reversed(values))
            assert_allclose(sign_kernel(values, .3j), sign_kernel(permuted, .3j), atol=1e-14)

    def test_marked_kernel_against_explicit_ancilla_vectors(self):
        for angle in (0., .3, np.pi/2):
            left = np.array([1., 0.])
            right = np.array([np.cos(angle), np.sin(angle)])
            amplitude = 1j*np.exp(-1.3)/1.3*(left-right)
            assert_allclose(np.vdot(amplitude, amplitude).real,
                            marked_scalar_weight(-1.3**2, np.vdot(left, right)), atol=1e-14)
        with self.assertRaises(ValueError):
            branch_rows([0.])
        with self.assertRaises(ValueError):
            branch_rows([1., 1.])

    def test_realizable_matrix_area_not_only_arbitrary_spectrum(self):
        rng = np.random.default_rng(8)
        a = rng.normal(size=(3, 3, 3))+1j*rng.normal(size=(3, 3, 3))
        x = (a+a.conj().transpose(0, 2, 1))/2
        x[0] *= .5
        area = np.zeros((3, 3), dtype=complex)
        eta = (-1, 1, 1)
        for mu in range(3):
            for nu in range(3):
                commutator = x[mu] @ x[nu]-x[nu] @ x[mu]
                area += eta[mu]*eta[nu]*commutator @ commutator
        assert_allclose(area, area.conj().T, atol=1e-13)
        values = np.linalg.eigvalsh(area)
        self.assertEqual(sum(values < 0), 2)
        coefficients = fugacity_coefficients(values)
        for order in (0, 1):
            derivative = np.polynomial.polynomial.polyder(coefficients, order)
            self.assertLess(abs(np.polynomial.polynomial.polyval(1., derivative)), 1e-13)
        self.assertGreater(abs(sign_kernel(values, np.exp(.2j))), 1e-8)


if __name__ == '__main__':
    unittest.main()
