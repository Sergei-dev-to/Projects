from fractions import Fraction
import unittest

from numpy.testing import assert_allclose
import sympy as sp

from bmn_nonlinear_source_vertex import determinant_coefficient
from bmn_orbital_ellipse_vertex import orbital_ellipse_coefficient, resummed_ghost_ellipse


class OrbitalEllipticityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sixth = {n: orbital_ellipse_coefficient(n) for n in (1, 2, 3)}

    def test_exact_rank_polynomial_and_published_leading_potential(self):
        x = sp.Symbol('C2')
        points = []
        for n, result in self.sixth.items():
            real, imag = result['exact_total']
            self.assertEqual(imag, 0)
            points.append((sp.Rational(n*n-1, 4), sp.Rational(real)/n))
        self.assertEqual(sp.interpolate(points, x), -sp.Rational(2695, 4608))

    def test_lower_orders_cancel(self):
        for p in (1, 3, 5, 7):
            for n in range(1, max(2, (p+1-6)//2+2)):
                self.assertEqual(orbital_ellipse_coefficient(n, inverse_power=p)['exact_total'],
                                 (Fraction(), Fraction()))

    def test_ghost_against_independent_mass_resummation(self):
        for n, result in self.sixth.items():
            self.assertEqual(result['ghost']['exact_weighted'],
                             (resummed_ghost_ellipse(n), Fraction()))

    def test_cyclic_derivative_against_published_quartic_and_old_enumerator(self):
        result = orbital_ellipse_coefficient(2, 4, 7)
        old = determinant_coefficient(2, 4, 7, radial=False)
        self.assertEqual(result['exact_total'], (Fraction(-35, 192), Fraction()))
        for sector in ('boson', 'fermion', 'ghost'):
            assert_allclose(result[sector]['weighted'], old[sector]['weighted'], atol=3e-13)
        next_order = orbital_ellipse_coefficient(1, 4, 9)
        self.assertEqual(next_order['exact_total'], (Fraction(385, 18432), Fraction()))


if __name__ == '__main__':
    unittest.main()
