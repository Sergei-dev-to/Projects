import unittest

import numpy as np
from numpy.testing import assert_allclose
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
from scipy.special import zeta

from bmb_source_stability_gate import (
    beta_rescaled, bubble, bubble_parameter_integral, collective_kinetic,
    log_coefficient, reduced_slope_derivative, ring_integral,
    slope_over_mass_squared, rg_reduced_slope, rg_reduced_slope_derivative,
)


class BMBSourceStabilityTests(unittest.TestCase):
    def test_bubble_against_feynman_parameter_integral(self):
        for mass in (.3, 1., 2.):
            for momentum in (0., .01, .7, 5.):
                assert_allclose(bubble(momentum, mass),
                                bubble_parameter_integral(momentum, mass), rtol=1e-12)

    def test_positive_collective_kinetic_from_bubble(self):
        for mass, count in ((.3, 100), (1., 1000), (2., 200)):
            momentum = mass*1e-3
            determinant_coefficient = count*mass**2*(bubble(0, mass)-bubble(momentum, mass))/momentum**2
            assert_allclose(2*determinant_coefficient, collective_kinetic(mass, count),
                            rtol=2e-7)
            self.assertGreater(determinant_coefficient, 0)

    def test_logarithm_and_rg_normalization(self):
        for coupling, count in ((.2, 100), (.9, 1000), (1., 200)):
            assert_allclose(log_coefficient(coupling),
                            -count*beta_rescaled(coupling, count)/(24*np.pi))
            self.assertLess(log_coefficient(coupling), 0)

    def test_ring_endpoint_reproduces_published_shift(self):
        f1 = ring_integral(1.)
        shift = (np.pi**2/2*(2*np.log(2)-1)+48/np.pi*f1
                 +3*(10+7*zeta(3)-16*np.log(2)))
        assert_allclose(shift, 9.0584, atol=5e-5)
        assert_allclose(ring_integral(0), 0, atol=1e-15)
        with self.assertRaises(ValueError):
            ring_integral(1.01)

    def test_finite_n_tachyon_scaling_not_a_stable_mass(self):
        c1 = log_coefficient(1.)
        for count in (100, 1000, 10000):
            mass = 1.7
            curvature = 3*c1*mass
            pole = curvature/collective_kinetic(mass, count)
            assert_allclose(pole, -12*(12-np.pi**2)*mass**2/count)
            self.assertLess(pole, 0)

    def test_same_field_populations_do_not_create_a_mass_minimum(self):
        c1, c0 = log_coefficient(1.), 0.
        for momenta, populations in (([], []), ([0.], [.2]), ([.3, 1., 5.], [.1, .2, .7])):
            func = lambda m: slope_over_mass_squared(m, c0, c1, momenta, populations)
            stationary = brentq(func, .001, 100.)
            derivative = reduced_slope_derivative(stationary, c1, momenta, populations)
            self.assertLess(derivative, 0)
            step = stationary*1e-5
            assert_allclose(derivative, (func(stationary+step)-func(stationary-step))/(2*step),
                            rtol=1e-8)
            for mass in np.geomspace(.01, 10., 31):
                self.assertLess(reduced_slope_derivative(mass, c1, momenta, populations), 0)

    def test_positive_log_and_flat_potential_controls(self):
        root = np.exp(-1/3)
        assert_allclose(slope_over_mass_squared(root, 0., .1), 0, atol=1e-15)
        self.assertGreater(reduced_slope_derivative(root, .1), 0)
        for mass in (.1, 1., 10.):
            assert_allclose(slope_over_mass_squared(mass, 0., 0.), 0)
            assert_allclose(reduced_slope_derivative(mass, 0.), 0)
            self.assertGreater(slope_over_mass_squared(mass, 0., 0., [1.], [.1]), 0)

    def test_running_coupling_derivative_and_occupation_sign(self):
        for count in (100, 1000, 10000):
            for coupling in (.9, 1., 1.05):
                for momenta, populations in (([], []), ([0., 1., 3.], [.1, .2, .3])):
                    mass, step = 1.7, 1e-4
                    def value(t):
                        solution = solve_ivp(lambda _, y: beta_rescaled(y, count),
                                             [0., t], [coupling], rtol=1e-12, atol=1e-13)
                        return rg_reduced_slope(mass*np.exp(t), solution.y[0, -1],
                                                count, momenta, populations)
                    numeric = (value(step)-value(-step))/(2*step*mass)
                    analytic = rg_reduced_slope_derivative(mass, coupling, count,
                                                          momenta, populations)
                    assert_allclose(numeric, analytic, rtol=1e-7, atol=1e-9)
                    self.assertLess(analytic, 0)


if __name__ == "__main__":
    unittest.main()
