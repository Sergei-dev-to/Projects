import unittest

import numpy as np

from tensor_pointer_record import pointer_distance


class PointerRecordTests(unittest.TestCase):
    def test_blind_when_cross_covariance_zero(self):
        self.assertEqual(pointer_distance(10., 0.), 0.)
        self.assertEqual(pointer_distance(10., 1., second=(0., .15)), 0.)

    def test_asymptotic_optimal_pointer_distance(self):
        self.assertAlmostEqual(100.**4*pointer_distance(100., 1.), 3., delta=1e-6)
        self.assertAlmostEqual(100.**4*pointer_distance(100., -2.), 6., delta=3e-6)

    def test_quadrature_and_classical_lower_bound(self):
        a, d = 10., 1.
        fine = pointer_distance(a, d, nodes=10)
        self.assertAlmostEqual(pointer_distance(a, d, nodes=6), fine, delta=1e-10)
        cov = d*.03*a**(-4)
        v1 = .01+a**(-6)*(.25+.04*a*a)
        v2 = .01+a**(-6)*(.25+.0225*d*d*a*a)
        position_tv = 2/np.pi*np.arcsin(abs(cov)/np.sqrt(v1*v2))
        self.assertGreater(fine, position_tv)
        self.assertLess(fine, 1.)


if __name__ == '__main__':
    unittest.main()
