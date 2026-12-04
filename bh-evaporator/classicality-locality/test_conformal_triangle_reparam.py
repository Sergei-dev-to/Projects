import unittest

import numpy as np
from numpy.polynomial.legendre import leggauss

from conformal_triangle_reparam import (circle_map, cutoff_integral, identity_integral,
                                        schwarzian_shift)


class ConformalReparamTests(unittest.TestCase):
    def test_undeformed_closed_form(self):
        for cutoff in (0.04, 0.01, 0.0025):
            self.assertAlmostEqual(cutoff_integral(cutoff), identity_integral(cutoff),
                                   delta=3e-8)

    def test_independent_three_time_quadrature(self):
        cutoff = 0.04
        z, w = leggauss(64)
        anchors, aw = leggauss(32)
        u = cutoff+(z+1)*(1-3*cutoff)/2
        wu = w*(1-3*cutoff)/2
        v = cutoff+(z[None, :]+1)*(1-u[:, None]-2*cutoff)/2
        wv = w[None, :]*(1-u[:, None]-2*cutoff)/2
        f, derivative = circle_map(0.3, 2)
        total = 0.0
        for anchor, weight in zip((anchors+1)/2, aw/2):
            b, c = anchor+u[:, None], anchor+u[:, None]+v
            integrand = derivative(anchor)*derivative(b)*derivative(c)/(
                np.sin(np.pi*(f(b)-f(anchor)))*np.sin(np.pi*(f(c)-f(b)))
                *np.sin(np.pi*(f(c)-f(anchor))))
            total += weight*np.sum(integrand*wu[:, None]*wv)
        self.assertAlmostEqual(2*np.pi**3*total, cutoff_integral(cutoff, 0.3, 2), delta=1e-8)

    def test_cutoff_difference_and_local_invariant(self):
        predicted = (3-2*np.log(2))*schwarzian_shift(0.3, 2)
        slopes = [(cutoff_integral(e, 0.3, 2)-identity_integral(e))/e
                  for e in (0.01, 0.005, 0.0025)]
        self.assertLess(abs(slopes[-1]-predicted), 0.002)
        self.assertLess(abs(slopes[-1]-predicted), abs(slopes[0]-predicted)/8)


if __name__ == "__main__":
    unittest.main()
