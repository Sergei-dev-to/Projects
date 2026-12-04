import unittest

import numpy as np
from numpy.testing import assert_allclose
import sympy as sp

from bmn_orbit_source_gate import (delta_l, ellipse_average, ellipse_series,
                                   matrix_potential, partition_response, radial_potential,
                                   su2_generators)


class BmnOrbitSourceTests(unittest.TestCase):
    def test_matrix_action_reduces_to_radial_double_well(self):
        for n in (2, 3, 7):
            generators = su2_generators(n)
            assert_allclose(generators[0] @ generators[1] -
                            generators[1] @ generators[0],
                            1j * generators[2], atol=1e-14)
            for mu, radius in ((1., 1.), (2.3, .7)):
                for fraction in (-.2, 0., .3, .5, 1., 1.2):
                    q = fraction * mu / (3 * radius)
                    assert_allclose(matrix_potential([q*j for j in generators], mu, radius),
                                    radial_potential(q, n, mu, radius), atol=1e-12)

    def test_half_radius_is_saddle_not_metastable_minimum(self):
        q, mu, radius, c = sp.symbols('q mu radius c', positive=True)
        a = mu / (3 * radius)
        potential = c * radius * q**2 * (q - a)**2 / 2
        mass = c / radius
        omega2 = sp.diff(potential, q, 2) / mass
        self.assertEqual(sp.simplify(omega2.subs(q, a / 2)), -mu**2 / 18)
        for minimum in (0, a):
            self.assertEqual(sp.simplify(omega2.subs(q, minimum)), mu**2 / 9)

    def test_complete_orbital_polynomial_and_circular_cancellation(self):
        r, v2, mu = sp.symbols('r v2 mu', positive=True)
        polynomial = (sp.Rational(15, 16)*v2**2/r**7
                      - sp.Rational(7, 96)*mu**2*v2/r**5
                      + sp.Rational(1, 768)*mu**4/r**3)
        factored = (20*v2 - mu**2*r**2)*(36*v2 - mu**2*r**2)/(768*r**7)
        self.assertEqual(sp.simplify(polynomial - factored), 0)
        for radius in (.3, 1., 8.):
            assert_allclose(delta_l(radius, radius**2 / 36), 0., atol=1e-16)
        # Dropping v^4 still fails even after choosing the correct velocity sign.
        self.assertEqual(-sp.Rational(1, 768) + sp.Rational(7, 3456),
                         sp.Rational(5, 6912))
        self.assertEqual(-sp.Rational(1, 768) - sp.Rational(7, 3456),
                         -sp.Rational(23, 6912))
        self.assertNotEqual(sp.simplify(sp.diff(polynomial, r, 2).subs(v2, mu**2*r**2/36)), 0)

    def test_ellipse_average_matches_known_quartic_first_term(self):
        self.assertEqual(ellipse_series(), (0, 0, 0, 0, sp.Rational(35, 384)))
        for amplitude in (.1, .03, .01):
            scaled = ellipse_average(amplitude) / amplitude**4
            self.assertLess(abs(scaled / (35 / 384) - 1), 12 * amplitude**2)
            assert_allclose(ellipse_average(-amplitude), ellipse_average(amplitude),
                            rtol=1e-8, atol=1e-17)

    def test_fixed_rank_sources_differ_only_in_subleading_cycle_coefficient(self):
        for probe in (1, 3, 8):
            one = partition_response((12,), probe)
            two = partition_response((6, 6), probe)
            self.assertEqual(one['total'], two['total'])
            self.assertEqual(one['leading'], two['leading'])
            relative = (one['finite_size'] - two['finite_size']) / one['leading']
            self.assertEqual(relative, -sp.Rational(33, 2))
            self.assertEqual(relative, -sp.Rational(11, 2) * (
                one['source_radius_squared'] - two['source_radius_squared']))
        for partition in ((12,), (6, 6), (3, 4, 5)):
            trace_radius = sum(sum(np.trace(j @ j).real for j in su2_generators(n))
                               for n in partition) / (9 * sum(partition))
            self.assertAlmostEqual(trace_radius,
                                   float(partition_response(partition)['source_radius_squared']))


if __name__ == '__main__':
    unittest.main()
