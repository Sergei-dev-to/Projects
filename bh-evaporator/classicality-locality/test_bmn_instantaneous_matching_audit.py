import unittest

import mpmath as mp
import sympy as sp
from numpy.testing import assert_allclose

from bmn_finite_source_symbol import instantaneous_spectral_sum
from bmn_instantaneous_matching_audit import (
    instantaneous_rank_coefficient, subleading_instantaneous_coefficient,
    circular_artifact_coefficient, quadratic_orbit_artifact_coefficient,
)


class InstantaneousMatchingAuditTests(unittest.TestCase):
    def test_exact_rank_trace_coefficients(self):
        rho, q = sp.symbols('rho q', real=True)
        result = instantaneous_rank_coefficient(4)
        for r, v in ((.5, .1), (1.2, .25), (5/3, .2)):
            assert_allclose(float(result.subs({rho: r, q: v})),
                            subleading_instantaneous_coefficient(r, v), rtol=1e-12)
        self.assertEqual(instantaneous_rank_coefficient(2, True), 0)
        self.assertEqual(instantaneous_rank_coefficient(4, True), 0)
        expected = -21*rho**2*(45*rho**2+2)/(32*(36*rho**2+1)**sp.Rational(11, 2))
        self.assertEqual(sp.simplify(instantaneous_rank_coefficient(6, True)-expected), 0)

    def test_circular_artifact_against_high_precision_mass_sum(self):
        with mp.workdps(85):
            rho = mp.mpf(5)/3
            predicted = circular_artifact_coefficient(rho)
            errors = []
            for n in (20, 40):
                actual = instantaneous_spectral_sum(n, n*rho, n*rho/6, 85).real*n**6
                errors.append(abs(float(actual/predicted-1)))
            self.assertLess(errors[0], .001)
            assert_allclose(errors[1]/errors[0], .25, rtol=.005)

    def test_quadratic_ellipse_coefficient_and_far_field_false_term(self):
        rho, q = sp.symbols('rho q', real=True)
        e, c = sp.symbols('e c', real=True)
        u = rho*rho+e*e+2*rho*e*c
        v = (rho*rho+e*e-2*rho*e*c)/36
        formula = sp.factor(instantaneous_rank_coefficient(4)).expand().subs(
            {q**4: v*v, q**2: v, rho**6: u**3, rho**4: u*u, rho**2: u}, simultaneous=True)
        coefficient = sp.expand(sp.diff(formula, e, 2).subs(e, 0)/2)
        average = sp.factor(coefficient.subs(c*c, sp.Rational(1, 2)).subs(c, 0))
        expected = 1890*rho*rho*(117*rho*rho+1)/(36*rho*rho+1)**sp.Rational(11, 2)
        self.assertEqual(sp.simplify(average-expected), 0)
        self.assertEqual(sp.limit(expected*rho**7, rho, sp.oo), sp.Rational(455, 746496))

    def test_exact_mass_sum_quadratic_ellipse_large_rank_limit(self):
        with mp.workdps(80):
            rho = mp.mpf(5)/3
            predicted = quadratic_orbit_artifact_coefficient(rho)
            errors = []
            for n in (30, 60):
                r = n*rho
                def mass(u, v):
                    return instantaneous_spectral_sum(n, mp.sqrt(u), mp.sqrt(v), 80).real
                point = (r*r, r*r/36)
                def derivative(orders):
                    # The mass sum uses fixed precision; default infinitesimal
                    # differentiation steps would be rounded away inside it.
                    return mp.diff(mass, point, orders, h=mp.mpf('1e-12'))
                coefficient = (derivative((1, 0))+derivative((0, 1))/36
                               +r*r*(derivative((2, 0))-derivative((1, 1))/18
                                      +derivative((0, 2))/1296))
                errors.append(abs(float(coefficient*n**6/predicted-1)))
            self.assertLess(errors[0], .01)
            assert_allclose(errors[1]/errors[0], .25, rtol=.01)


if __name__ == '__main__':
    unittest.main()
