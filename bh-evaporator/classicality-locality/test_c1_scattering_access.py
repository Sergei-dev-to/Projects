import unittest

import numpy as np
from numpy.testing import assert_allclose
from scipy.integrate import quad
from scipy.special import gamma

from c1_scattering_access import (amplitudes, circle_leakage,
                                   line_leakage_bound, scattering_matrix)


class ScatteringAccessTests(unittest.TestCase):
    def test_two_channel_unitarity_and_barrier(self):
        for energy in (-100., -20., -2., 0., 2., 20., 100.):
            matrix = scattering_matrix(energy)
            assert_allclose(matrix.conj().T @ matrix, np.eye(2), atol=2e-14)
            r, t = amplitudes(energy)
            self.assertAlmostEqual(abs(r)**2+abs(t)**2, 1., delta=2e-14)
        r, t = amplitudes(0.)
        self.assertAlmostEqual(abs(r)**2, .5, delta=1e-14)
        self.assertAlmostEqual(abs(t/r-1j), 0., delta=1e-14)

    def test_independent_damped_mellin_integral(self):
        for energy in (-.7, 0., .7):
            alpha = .5-1j*energy
            for sign in (-1, 1):
                decay = .8
                def integrand(x):
                    return x**(alpha-1)*np.exp(-(decay-1j*sign)*x)
                numerical = (quad(lambda x: integrand(x).real, 0, np.inf, epsabs=2e-9)[0]
                             + 1j*quad(lambda x: integrand(x).imag, 0, np.inf, epsabs=2e-9)[0])
                exact = gamma(alpha)/(decay-1j*sign)**alpha
                self.assertAlmostEqual(abs(numerical-exact), 0., delta=2e-8)
                undamped = gamma(alpha)/(-1j*sign)**alpha/np.sqrt(2*np.pi)
                r, t = amplitudes(energy)
                self.assertAlmostEqual(abs(undamped-(r if sign < 0 else t)),
                                       0., delta=2e-14)

    def test_equal_seas_invariant_and_unequal_seas_not(self):
        for energy in (-1., 0., 1.):
            matrix = scattering_matrix(energy)
            assert_allclose(matrix @ np.eye(2) @ matrix.conj().T, np.eye(2), atol=1e-14)
            incoming = np.diag([1., 0.])
            outgoing = matrix @ incoming @ matrix.conj().T
            assert_allclose(outgoing @ outgoing, outgoing, atol=1e-14)
            self.assertGreater(outgoing[1, 1].real, 0.)
        self.assertAlmostEqual(outgoing.trace().real, 1., delta=1e-14)

    def test_derivative_bound_constants(self):
        for nu in (.5, 2., 10.):
            def integrand(z):
                first = nu*(1-z*z)*np.exp(-z*z/2)
                second = nu*z*(z*z-3)*np.exp(-z*z/2)
                return second**2+first**4
            numerical = quad(integrand, -12, 12, epsabs=1e-10)[0]
            exact = 15*np.sqrt(np.pi)*nu**2/8+153*np.sqrt(np.pi/2)*nu**4/256
            self.assertAlmostEqual(numerical, exact, delta=1e-9)
        x = np.linspace(1, 8, 10000)
        self.assertLessEqual(np.max((x-1)/x**4), 27/256)

    def test_numerical_leakage_below_analytic_bound(self):
        for depth in (.5, 1., 2., 4.):
            result = circle_leakage(1., depth, 1.)
            bound = line_leakage_bound(1., depth, 1.)
            self.assertLess(result["transmitted_excitations"], bound["leakage_bound"])
            self.assertLess(result["total_excitations"], bound["total_bound"])
        a = circle_leakage(1., 2., 1., length=160.)["transmitted_excitations"]
        b = circle_leakage(1., 2., 1., length=320.)["transmitted_excitations"]
        self.assertAlmostEqual(a, b, delta=2e-6)

    def test_fold_and_no_fold_have_same_leakage_gate(self):
        nu, eps = 20., .01
        results = []
        for kappa in (.5, 2.):
            sigma = np.sqrt(kappa*eps)
            depth = nu/(eps*sigma)
            results.append(line_leakage_bound(nu, depth, sigma))
        self.assertAlmostEqual(results[0]["leakage_bound"], results[1]["leakage_bound"], delta=1e-18)
        self.assertLess(results[0]["left_error_upper"], 1.1e-6)
        self.assertGreater(results[0]["right_error_lower"], .499)
        self.assertEqual(line_leakage_bound(0., 2., 1.)["leakage_bound"], 0.)

    def test_access_inequalities_independent_partial_trace(self):
        rng = np.random.default_rng(735)
        for q in (.01, .2, .8):
            excitation = rng.normal(size=3)+1j*rng.normal(size=3)
            excitation *= np.sqrt((1-q)/np.vdot(excitation, excitation).real)
            state = np.concatenate([[np.sqrt(q)], excitation]).reshape(2, 2)
            right = state.T @ state.conj()
            left = state @ state.conj().T
            leakage = right[1, 1].real
            right_distance = np.sum(abs(np.linalg.eigvalsh(right-np.diag([1., 0.]))))/2
            self.assertLessEqual(right_distance, np.sqrt(leakage)+1e-14)
            self.assertLessEqual(left[0, 0].real, q+leakage+1e-14)


if __name__ == "__main__":
    unittest.main()
