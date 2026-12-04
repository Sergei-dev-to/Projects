import unittest

import numpy as np
from numpy.testing import assert_allclose

from lorentz_invariant_width import (
    invariant_moments, scaled_orbit_quadrature, scaled_orbit_weight,
)


class LorentzInvariantWidthTests(unittest.TestCase):
    def test_exact_orbit_weight_against_independent_quadrature(self):
        for q in (-4., -1., -.001, 0., .001, 1., 4.):
            for epsilon in (.001, .1, 1.):
                assert_allclose(scaled_orbit_weight(q, epsilon),
                                scaled_orbit_quadrature(q, epsilon),
                                atol=2e-10, rtol=2e-10)

    def test_uniform_bound_and_pointwise_limit(self):
        for q in np.linspace(-20, 20, 81):
            for epsilon in (.001, .1, 1.):
                value = scaled_orbit_weight(q, epsilon)
                self.assertGreaterEqual(value, 0.)
                self.assertLessEqual(value, 2.)
            self.assertAlmostEqual(scaled_orbit_weight(q, 1e-10), 1., places=6)

    def test_mean_classical_but_variance_and_action_remain(self):
        for gamma in (2., 10.):
            result = invariant_moments(gamma, 1e-6)
            self.assertAlmostEqual(result['mean_q'], -1., places=4)
            assert_allclose(result['variance_q'], 1/gamma, rtol=1e-5)
            assert_allclose(result['mean_action'], .5, rtol=1e-5)
            assert_allclose(result['fourth_about_minus_one'], 3/gamma**2, rtol=1e-5)
            assert_allclose(result['scaled_partition_without_pi'], np.sqrt(2*np.pi/gamma), rtol=2e-5)

    def test_invalid_regulators(self):
        for epsilon in (0., -.1):
            with self.assertRaises(ValueError):
                scaled_orbit_weight(1., epsilon)
            with self.assertRaises(ValueError):
                scaled_orbit_quadrature(1., epsilon)
        with self.assertRaises(ValueError):
            invariant_moments(0., .1)


if __name__ == '__main__':
    unittest.main()
