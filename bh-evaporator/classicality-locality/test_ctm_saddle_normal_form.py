import unittest

import numpy as np
from scipy.integrate import quad
from scipy.special import gamma

from ctm_saddle_locality import circle_saddle, symmetric_basis
from ctm_saddle_selection import (circle_null_tensor, lifted_null_modes,
                                  phase_direction_terms, phase_hessian)


class CTMNormalFormTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.model = circle_saddle(2)
        cls.slopes, cls.modes, cls.kernel = lifted_null_modes(cls.model)

    def test_twelve_same_sign_lifted_modes(self):
        self.assertEqual(len(self.slopes), 12)
        self.assertTrue(np.all(self.slopes < -.2))
        self.assertEqual(self.kernel.shape[1], 28)
        for tolerance in (1e-8, 1e-12):
            slopes, _, _ = lifted_null_modes(self.model, tolerance)
            np.testing.assert_allclose(slopes, self.slopes, atol=1e-12)

    def test_leading_coupled_cubic(self):
        m = self.model
        basis = symmetric_basis(5)
        t_direction = np.zeros(len(self.modes))
        t_direction[:len(basis)] = np.einsum("aijk,ijk->a", basis, circle_null_tensor(m))
        rng = np.random.default_rng(881934)
        for _ in range(8):
            z = rng.normal(size=12)
            z /= np.linalg.norm(z)
            direction = self.modes @ z
            cubic, quartic = phase_direction_terms(m, m["P"], direction)
            self.assertAlmostEqual(cubic, 0, delta=1e-11)
            self.assertAlmostEqual(quartic, 0, delta=1e-11)
            cubic, _ = phase_direction_terms(m, m["P"], direction+t_direction)
            self.assertAlmostEqual(cubic, np.sum(self.slopes*z*z)/2, delta=1e-11)

    def test_small_t_eigenvalues_follow_lifting_slopes(self):
        m = self.model
        for t in (1e-4, -1e-4):
            eigenvalues = np.linalg.eigvalsh(phase_hessian(m, m["P"]+t*circle_null_tensor(m)))
            lifted = eigenvalues[(np.abs(eigenvalues) > 1e-8) & (np.abs(eigenvalues) < 1e-3)]
            self.assertEqual(len(lifted), 12)
            np.testing.assert_allclose(np.sort(lifted/t), self.slopes, rtol=2e-4)

    def test_regulated_restricted_soft_integral_scaling(self):
        # This is the restricted homogeneous soft normal form, not the
        # full CTM integral. After integrating the flat t variable, its
        # radial part is sqrt(lambda)*integral r^(d-1) exp(-lambda*r^4) dr.
        dimension = 12
        expected_power = .5-dimension/4
        for regulator in (1., 4., 16.):
            numeric = np.sqrt(regulator)*quad(
                lambda r: r**(dimension-1)*np.exp(-regulator*r**4), 0, np.inf,
                epsabs=1e-12)[0]
            exact = gamma(dimension/4)*regulator**expected_power/4
            self.assertAlmostEqual(numeric, exact, delta=1e-11)


if __name__ == "__main__":
    unittest.main()
