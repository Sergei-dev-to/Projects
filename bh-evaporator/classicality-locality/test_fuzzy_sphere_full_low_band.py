import unittest
import numpy as np
import sympy as sp
from fuzzy_sphere_full_low_band import numerical_coefficients, calculate, symmetric_basis
from fuzzy_sphere_diagonal_normal_form import calculate as diagonal_calculate
from fuzzy_sphere_quantum_chart import chart, matrices, sphere_point
from fuzzy_sphere_weak_strain_expansion import coefficients
from fuzzy_sphere_physical_modes import potential


class FullLowBandTests(unittest.TestCase):
    def test_potential_and_kinetic_match_native_chart(self):
        rng = np.random.default_rng(7521)
        q, p = rng.normal(size=(2, 3, 3))
        q, p = (q+q.T)/2, (p+p.T)/2
        expected = numerical_coefficients(q, p)
        self.assertGreater(expected['kinetic_quartic'], .01)
        for n in (2, 3):
            c = chart(n)
            background = matrices(c, sphere_point(c, 1.))
            inertia = np.trace(background[0] @ background[0]).real
            direction = np.einsum('ia,ajk->ijk', q, background)
            momentum = np.einsum('ia,ajk->ijk', p, background)
            xi = np.einsum('aijk,ikj->a', c['matrices'], direction).real
            pi = np.einsum('aijk,ikj->a', c['matrices'], momentum).real
            native = coefficients(n, xi)
            self.assertAlmostEqual(native['potential3']/inertia, expected['cubic'], places=11)
            self.assertAlmostEqual(native['potential4']/inertia, expected['potential_quartic'], places=11)
            self.assertAlmostEqual(.5*pi @ native['metric2'] @ pi/inertia, expected['kinetic_quartic'], places=11)

    def test_basis_is_orthonormal_and_restriction_matches_previous_result(self):
        basis = [np.asarray(a, float) for a in symmetric_basis()]
        np.testing.assert_allclose(np.einsum('aij,bij->ab', basis, basis), np.eye(6), atol=1e-14)
        full, diagonal = calculate(), diagonal_calculate()
        restricted = full['quartic'].subs({a: 0 for a in (*full['z'][3:], *full['bars'][3:])})
        mapping = dict(zip((*full['z'][:3], *full['bars'][:3]), (*diagonal['z'], *diagonal['bars'])))
        self.assertEqual(sp.expand(restricted.subs(mapping)-diagonal['quartic']), 0)

    def test_all_five_shape_channels_have_same_radial_conversion(self):
        result = calculate()
        z, b = result['z'], result['bars']
        polynomial = sp.Poly(result['quartic'], *z, *b)
        for i in range(1, 6):
            self.assertEqual(polynomial.coeff_monomial(z[0]**2*b[i]**2), -sp.Rational(1, 72))
            self.assertEqual(polynomial.coeff_monomial(z[0]*b[0]*z[i]*b[i]), -sp.Rational(7, 18))


if __name__ == '__main__':
    unittest.main()
