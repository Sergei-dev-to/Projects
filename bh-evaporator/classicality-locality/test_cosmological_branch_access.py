"""Check kernels from mode functions and fixed-observable covariance."""

import unittest

import numpy as np
from scipy.integrate import quad

from cosmological_branch_access import (kernels, conjugate_overlap, covariance,
                                        phase_space_density, original_band_integral,
                                        massive_branch_kernel, branch_interval,
                                        spacelike_wightman)


class CosmologicalBranchAccessTests(unittest.TestCase):
    def test_mode_function_derivation_and_shear(self):
        for k in (.7, 2.):
            for z in (.05, .3, 1., 4.):
                eta = -z/k
                u = (1+1j*k*eta)*np.exp(-1j*k*eta)
                du = k*k*eta*np.exp(-1j*k*eta)
                h = -1/eta
                omega0 = -1j*np.conj(du/u)
                omega1 = -1j*np.conj(du/u+h)
                a, b = kernels(z, k)
                np.testing.assert_allclose([a, b], [omega0, omega1], atol=1e-13)
                self.assertAlmostEqual(abs(b-(a-1j*h)), 0.)

    def test_overlap_by_independent_gaussian_quadrature(self):
        for z in (.7, 1., 2.):
            for omega in kernels(z):
                r, i = omega.real, omega.imag
                real = quad(lambda q: np.sqrt(r/np.pi)*np.exp(-r*q*q)*np.cos(i*q*q),
                            -np.inf, np.inf, epsabs=1e-11)[0]
                imag = quad(lambda q: np.sqrt(r/np.pi)*np.exp(-r*q*q)*np.sin(i*q*q),
                            -np.inf, np.inf, epsabs=1e-11)[0]
                self.assertAlmostEqual(abs(real+1j*imag), conjugate_overlap(omega), places=9)
        for z in (.01, .2, 1., 10.):
            a, b = kernels(z)
            self.assertAlmostEqual(conjugate_overlap(a), (1+z**-2)**-.25)
            self.assertAlmostEqual(conjugate_overlap(b), (1+z**-6)**-.25)

    def test_same_observable_probabilities_are_invariant(self):
        rng = np.random.default_rng(983)
        for z in (.2, .5, 1., 3.):
            for branch in (1, -1):
                a, b = kernels(z)
                if branch == -1:
                    a, b = a.conjugate(), b.conjugate()
                h = branch/z
                # In representation 1, the same physical p0 is p1-h*q.
                transform = np.array([[1., 0.], [-h, 1.]])
                c0, c1 = covariance(a), covariance(b)
                np.testing.assert_allclose(transform @ c1 @ transform.T, c0, atol=1e-12)
                self.assertAlmostEqual(np.linalg.det(c0), .25)
                for _ in range(5):
                    v = rng.normal(size=2)
                    old = np.exp(-v @ c0 @ v/2)
                    new_v = transform.T @ v
                    new = np.exp(-new_v @ c1 @ new_v/2)
                    self.assertAlmostEqual(old, new)
            self.assertAlmostEqual(covariance(a)[0, 0], covariance(a.conjugate())[0, 0])

    def test_phase_space_integrals_and_ultraviolet_tail(self):
        for cutoff in (.1, 1., 10., 100.):
            numeric = quad(lambda z: phase_space_density(z, 1), 0., cutoff,
                           epsabs=1e-10)[0]
            self.assertAlmostEqual(numeric, original_band_integral(cutoff), places=9)
        finite = quad(lambda z: phase_space_density(z, 3), 0., np.inf, epsabs=1e-10)[0]
        self.assertAlmostEqual(finite, np.pi/12, places=9)
        z = 1000.
        self.assertAlmostEqual(original_band_integral(z)-z/4, -np.pi/12, delta=.000126)
        self.assertAlmostEqual(z**4*phase_space_density(z, 3), .25, places=10)

    def test_validation(self):
        for z in (0., -1., np.nan):
            with self.assertRaises(ValueError):
                kernels(z)
        with self.assertRaises(ValueError):
            conjugate_overlap(1j)
        with self.assertRaises(ValueError):
            phase_space_density(1., 2)

    def test_one_geodesic_interval_is_blind_despite_small_mode_overlap(self):
        rng = np.random.default_rng(239)
        for _ in range(30):
            t, tp = rng.uniform(-2., 2., size=2)
            h = rng.uniform(.3, 1.5)
            expected = -4*np.sinh(h*(t-tp)/2)**2
            for branch in (-1, 1):
                self.assertAlmostEqual(branch_interval(t, tp, branch=branch, hubble=h),
                                       expected, places=11)
        # Positive mass avoids the massless minimally coupled IR-state caveat.
        nu = 1.4
        self.assertLess(conjugate_overlap(massive_branch_kernel(.001, nu)), .001)

    def test_two_worldline_control_and_wightman_normalization(self):
        for y in (.1, 1., 5.):
            self.assertAlmostEqual(spacelike_wightman(y, .5), 1/(4*np.pi**2*y))
        plus = branch_interval(.4, .6, separation=.5, branch=1)
        minus = branch_interval(.4, .6, separation=.5, branch=-1)
        self.assertGreater(plus, 0.)
        self.assertGreater(minus, 0.)
        self.assertNotAlmostEqual(spacelike_wightman(plus, 1.4),
                                  spacelike_wightman(minus, 1.4), places=5)


if __name__ == '__main__':
    unittest.main()
