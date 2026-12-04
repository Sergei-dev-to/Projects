import unittest

import mpmath as mp
import numpy as np
import sympy as sp
from numpy.testing import assert_allclose
from scipy.integrate import quad

from bmn_radial_orbit_vertex import mass_vertices
from bmn_time_derivative_audit import (
    bubble_integral, matrix_derivative_term, numpy_matrix_derivative_term,
    reduced_mass_blocks, two_derivative_correction,
    derivative_kernel_coefficient, two_derivative_rank_coefficient,
    quadratic_rank_correction_exact, low_trace_rank_identities, quadratic_orbit_correction,
)


class TimeDerivativeAuditTests(unittest.TestCase):
    def test_bubble_kernel_against_independent_integral_and_scalar_limit(self):
        for a, b, k in ((2., 3., .7), (1., 1., .3), (.8, 4., 1.2)):
            numerical = quad(lambda p: 1/((p*p+a*a)*((p+k)**2+b*b))/(2*np.pi), -np.inf, np.inf)[0]
            assert_allclose(bubble_integral(a, b, k), numerical, rtol=2e-10)
        with mp.workdps(45):
            value = matrix_derivative_term(mp.matrix([[9]]), mp.matrix([[2]]))
            assert_allclose(float(value), 4/(32*3**5), rtol=1e-14)
            k = mp.mpf('1e-10')
            numerical = -(bubble_integral(mp.mpf(2), mp.mpf(3), k)
                          -bubble_integral(mp.mpf(2), mp.mpf(3), 0))/(2*k*k)
            assert_allclose(float(numerical), 1/(4*2*3*5**3), rtol=1e-12)

    def test_reduced_blocks_against_full_mass_and_derivative_operators(self):
        x, v, acc = np.array([3., 1.]), np.array([.4, -.3]), np.array([-.1, .08])
        for n in (1, 2, 3):
            full_mass = full_derivative = 0j
            for sector, weight in (('boson', 1), ('fermion', -.5), ('ghost', -2)):
                constant, _, _, v4, v5 = mass_vertices(n, sector)
                identity = np.eye(len(constant))
                matrix = constant+(x @ x)*identity+1j*(v[0]*v4+v[1]*v5)
                derivative = 2*(x @ v)*identity+1j*(acc[0]*v4+acc[1]*v5)
                full_mass += weight*np.sum(np.sqrt(np.linalg.eigvals(matrix)))
                full_derivative -= weight*numpy_matrix_derivative_term(matrix, derivative)
            with mp.workdps(45):
                small_mass = sum(weight*sum(mp.sqrt(z) for z in mp.eig(matrix, left=False, right=True)[0])
                                 for weight, matrix, _ in reduced_mass_blocks(n, x, v, acc))
                small_derivative = two_derivative_correction(n, x, v, acc, 45)
            assert_allclose(complex(small_mass), full_mass, atol=3e-12)
            assert_allclose(complex(small_derivative), full_derivative, atol=2e-15, rtol=2e-9)

    def test_planar_rotation_invariance_includes_eigenvector_motion(self):
        x, v, acc = np.array([3., 1.]), np.array([.4, -.3]), np.array([-.1, .08])
        angle = .71
        rotation = np.array([[np.cos(angle), -np.sin(angle)], [np.sin(angle), np.cos(angle)]])
        original = two_derivative_correction(5, x, v, acc, 45)
        rotated = two_derivative_correction(5, rotation @ x, rotation @ v, rotation @ acc, 45)
        assert_allclose(complex(original), complex(rotated), rtol=1e-12, atol=1e-18)
        self.assertLess(abs(complex(original).imag), 1e-35)

    def test_moving_eigenvectors_contribute_at_fixed_eigenvalues(self):
        with mp.workdps(45):
            matrix = mp.matrix([[4, 0], [0, 9]])
            derivative = mp.matrix([[0, 5], [5, 0]])
            actual = matrix_derivative_term(matrix, derivative)
            assert_allclose(float(actual), 1/60, rtol=1e-14)
            self.assertEqual(derivative[0, 0], 0)
            self.assertEqual(derivative[1, 1], 0)

    def test_bivariate_kernel_coefficients_and_multitime_rank_cancellations(self):
        for order in range(5):
            summed = sum(derivative_kernel_coefficient(p, order-p) for p in range(order+1))
            self.assertEqual(summed, sp.binomial(-sp.Rational(5, 2), order)/32)
        n = sp.Symbol('n', real=True)
        identities = low_trace_rank_identities()
        self.assertEqual(identities, dict(constant=0, linear=0, bilocal_quadratic=n/96, cubic_rank4=0))

    def test_exact_quadratic_cancellation_at_finite_source_extent(self):
        carrier = sp.Symbol('carrier', real=True)
        artifact = 1890*carrier**2*(117*carrier**2+1)/(36*carrier**2+1)**sp.Rational(11, 2)
        self.assertEqual(sp.simplify(quadratic_rank_correction_exact()+artifact), 0)

    def test_rank_coefficient_against_high_precision_eigensums(self):
        rho, q, a, b, h = sp.symbols('rho q a b h', real=True)
        predicted = float(two_derivative_rank_coefficient().subs({rho: 1.2, q: .25, a: -.02, b: .03, h: .6}))
        errors = []
        for n in (30, 60):
            actual = float(two_derivative_correction(n, [1.2*n, 0], [.25*n, 0], [-.02*n, .03*n]).real*n**4)
            errors.append(abs(actual/predicted-1))
        self.assertLess(errors[0], .001)
        assert_allclose(errors[1]/errors[0], .25, rtol=.005)

    def test_quadratic_cancellation_numerically_and_step_convergence(self):
        from bmn_instantaneous_matching_audit import quadratic_orbit_artifact_coefficient

        with mp.workdps(65):
            rho = mp.mpf(5)/3
            artifact = quadratic_orbit_artifact_coefficient(rho)
            first = quadratic_orbit_correction(20, rho).real*20**4
            second = quadratic_orbit_correction(40, rho).real*40**4
            finer = quadratic_orbit_correction(40, rho, step='5e-8').real*40**4
            self.assertLess(abs(float(finer/second-1)), 1e-10)
            error1, error2 = abs(float(1+first/artifact)), abs(float(1+second/artifact))
            self.assertLess(error1, .001)
            assert_allclose(error2/error1, .25, rtol=.005)


if __name__ == '__main__':
    unittest.main()
