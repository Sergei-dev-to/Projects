import unittest
import numpy as np
from numpy.testing import assert_allclose
from scipy.integrate import quad
from scipy.stats import chi2
from fuzzy_sphere_packet_cutoff import cutoff, isotropic_tail_moment, packet_budget


class PacketCutoffTests(unittest.TestCase):
    def test_cutoff_plateaus_and_derivatives(self):
        for q, expected in ((np.zeros(3), 1.), (np.asarray([.5, 0., 0.]), 0.)):
            value, gradient, hessian = cutoff(q, .1, .3)
            self.assertEqual(value, expected)
            assert_allclose(gradient, 0.)
            assert_allclose(hessian, 0.)
        q = np.asarray([.18, .05, -.02])
        value, gradient, hessian = cutoff(q, .1, .3)
        step = 1e-6
        for j, direction in enumerate(np.eye(3)):
            plus = cutoff(q+step*direction, .1, .3)
            minus = cutoff(q-step*direction, .1, .3)
            self.assertAlmostEqual((plus[0]-minus[0])/(2*step), gradient[j], places=6)
            assert_allclose((plus[1]-minus[1])/(2*step), hessian[:, j], atol=2e-6)
        self.assertTrue(0 < value < 1)

    def test_tail_moments_against_independent_integral(self):
        dimension, variance, radius = 6, .3, 1.7
        for power in (0, 1, 3, 7):
            numerical = quad(lambda x: (variance*x)**power*chi2.pdf(x, dimension),
                             radius**2/variance, np.inf, epsabs=1e-9)[0]
            self.assertAlmostEqual(isotropic_tail_moment(dimension, variance, radius, power)/numerical, 1., places=10)

    def test_normalized_cutoff_bound(self):
        variance, inner, outer = .01, .15, .3
        density = lambda x: np.exp(-x*x/(2*variance))/np.sqrt(2*np.pi*variance)
        overlap = quad(lambda x: cutoff(np.asarray([x]), inner, outer)[0]*density(x), -outer, outer, points=[-inner, inner])[0]
        norm2 = quad(lambda x: cutoff(np.asarray([x]), inner, outer)[0]**2*density(x), -outer, outer, points=[-inner, inner])[0]
        error2 = 2-2*overlap/np.sqrt(norm2)
        tail = isotropic_tail_moment(1, variance, inner)
        self.assertLessEqual(error2, 2-2*np.sqrt(1-tail)+1e-12)

    def test_semiclassical_budget_and_center_clearance(self):
        a, b = [packet_budget(n=3, kappa=k, inner_radius=.1) for k in (4., 8.)]
        self.assertLess(b['outside_probability_bound'], a['outside_probability_bound'])
        moved = packet_budget(n=3, kappa=8., inner_radius=.1, mean_offset=.1)
        self.assertEqual(moved['outside_probability_bound'], 1.)
        self.assertIn('no numerical slice-radius certificate', moved['interpretation'])


if __name__ == '__main__':
    unittest.main()
