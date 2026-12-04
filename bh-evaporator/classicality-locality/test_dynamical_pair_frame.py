import unittest

import numpy as np
from numpy.testing import assert_allclose

from dynamical_pair_frame import addition_removal_spectrum, analytic_poles, model


class DynamicalPairFrameTests(unittest.TestCase):
    def test_full_fock_spectrum_and_sum_rule(self):
        for parameters in ((0.3, 0.4, 0.7, 0.2), (0, 0, 0.7, 0.2),
                           (-0.3, 0.4, -0.7, 0.2), (0.3, 0, 0, 0.2),
                           (0.3, 0.4, 0.7, 0)):
            energies, weights = addition_removal_spectrum(*parameters)
            poles, expected = analytic_poles(*parameters)
            assert_allclose(weights.sum(), 1, atol=2e-15)
            # Compare moments to handle coincident poles and degeneracies.
            for power in range(1, 5):
                assert_allclose(np.dot(weights, energies**power),
                                np.dot(expected, poles**power), atol=2e-13)
            for energy, weight in zip(energies, weights):
                if weight > 1e-10:
                    self.assertLess(abs(poles-energy).min(), 2e-13)

    def test_fixed_instantaneous_square_but_nonconical_physical_pole(self):
        omega, d = 0.2, 0.0002
        h, _ = model(0, 0, d, omega)
        x = np.array([[0, 1], [1, 0]])
        h_fermion = h-omega*np.kron(x, np.eye(4))
        even = np.array([0, 3, 4, 7])
        assert_allclose((h_fermion @ h_fermion)[np.ix_(even, even)],
                        d*d*np.eye(4), atol=2e-23)
        energies, weights = analytic_poles(0, 0, d, omega)
        assert_allclose(energies[0], d*d/(2*omega), rtol=3e-7)
        self.assertGreater(weights[0], .999999)
        self.assertLess(energies[0]/abs(d), .00051)
        smaller, _ = analytic_poles(0, 0, d/2, omega)
        assert_allclose(energies[0]/smaller[0], 4, rtol=3e-7)

    def test_static_sign_limit_restores_cone(self):
        xi, a, d = 0.3, 0.4, 0.7
        poles, weights = analytic_poles(xi, a, d, 0)
        assert_allclose(poles, np.sqrt(xi*xi+a*a+d*d), atol=2e-15)
        assert_allclose(weights.sum(), 1, atol=2e-15)
        for omega in (.1, .01, .001):
            poles, _ = analytic_poles(xi, a, d, omega)
            self.assertLess(abs(poles[0]-np.sqrt(xi*xi+a*a+d*d)), omega)


if __name__ == "__main__":
    unittest.main()
