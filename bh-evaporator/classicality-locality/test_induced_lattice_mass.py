import unittest

import numpy as np

from induced_lattice_mass import (determinant_curvature, finite_determinant_action,
                                 response_coefficients)


class InducedLatticeMassTests(unittest.TestCase):
    def test_positive_rewriting_and_heavy_mass_scaling(self):
        for mass in (0.01, 0.7, 8., 100.):
            result = response_coefficients(mass, 12)
            self.assertGreater(result["zero_response"], 0.)
            self.assertGreater(result["stiffness"], 0.)
            self.assertAlmostEqual(result["zero_response"], result["positive_zero"], places=14)
        self.assertAlmostEqual(result["zero_response"]*100**2/4, 1., delta=0.002)
        self.assertAlmostEqual(result["stiffness"]*100**8/4, 1., delta=0.005)

    def test_independent_finite_matrix_determinant(self):
        mass, length = 0.7, 8
        direct = determinant_curvature(mass, length)
        formula = response_coefficients(mass, length, 2*np.pi/length, midpoint=False)
        self.assertAlmostEqual(direct, formula["response"], delta=2e-6)
        constant = determinant_curvature(mass, length, frequency=0)
        self.assertAlmostEqual(constant, 2*formula["zero_response"], delta=2e-6)

    def test_subtracted_slope_but_not_raw_kernel_is_massless(self):
        previous_error = None
        previous_ratio = None
        for momentum in (0.08, 0.04, 0.02):
            result = response_coefficients(1., 32, momentum)
            error = abs(result["subtracted_slope"]/result["stiffness"]-1)
            ratio = result["massless_covariance_ratio"]
            self.assertGreater(result["response"], result["zero_response"])
            self.assertLess(ratio, 1e-4)
            if previous_error is not None:
                self.assertLess(error, previous_error*0.3)
                self.assertLess(ratio, previous_ratio*0.26)
            previous_error, previous_ratio = error, ratio
        self.assertLess(error, 2e-5)

    def test_species_multiplicity_cannot_remove_restoring_term(self):
        result = response_coefficients(1., 24, momentum=0.05)
        phat_sq = 4*np.sin(0.05/2)**2
        for species in (1, 64, 10000):
            covariance = 1/(species*result["response"])
            ratio = species*result["stiffness"]*phat_sq*covariance
            self.assertAlmostEqual(ratio, result["massless_covariance_ratio"], places=14)

    def test_whole_band_positive_shift_identity(self):
        # Grid-compatible momenta make the translation identity exact even
        # before replacing the discrete sum by a Brillouin-zone integral.
        for mode in (1, 3, 7):
            result = response_coefficients(0.7, 16, 2*np.pi*mode/16, midpoint=False)
            difference = result["response"]-result["zero_response"]
            self.assertAlmostEqual(difference, result["positive_shift_increment"], places=14)
            self.assertGreaterEqual(difference, 0.)

    def test_uniform_fourth_derivative_against_finite_determinant(self):
        mass, length, step = 0.7, 8, 0.02
        formula = response_coefficients(mass, length, midpoint=False)
        approximations = []
        for spacing in (step, step/2):
            values = [finite_determinant_action(mass, length, j*spacing, frequency=0)
                      for j in (-2, -1, 0, 1, 2)]
            approximations.append((values[0]-4*values[1]+6*values[2]
                                   -4*values[3]+values[4])/spacing**4)
        expected = formula["uniform_fourth_derivative"]
        self.assertLess(abs(approximations[1]-expected), 0.3*abs(approximations[0]-expected))
        richardson = (4*approximations[1]-approximations[0])/3
        self.assertAlmostEqual(richardson, expected, delta=5e-5)

    def test_quadratic_only_subtraction_does_not_stabilize_uniform_shear(self):
        for mass in (0.7, 8.):
            result = response_coefficients(mass, 8, midpoint=False)
            q = 3/result["zero_response"]
            difference = (finite_determinant_action(mass, 8, q, frequency=0)
                          -finite_determinant_action(mass, 8, 0., frequency=0))
            self.assertLessEqual(difference, abs(q))
            self.assertLess(difference-result["zero_response"]*q*q, 0.)
        result = response_coefficients(0.7, 8, midpoint=False)
        self.assertLess(result["uniform_fourth_derivative"], 0.)
        q = 0.05
        difference = (finite_determinant_action(0.7, 8, q, frequency=0)
                      -finite_determinant_action(0.7, 8, 0., frequency=0))
        self.assertLess(difference-result["zero_response"]*q*q, 0.)


if __name__ == "__main__":
    unittest.main()
