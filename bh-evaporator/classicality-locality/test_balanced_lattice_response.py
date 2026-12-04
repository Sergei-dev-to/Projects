import math
import unittest

import numpy as np

from balanced_lattice_response import (balanced_response, heat_kernels,
                                       one_mode_functional_comparison, single_species)
from induced_lattice_mass import response_coefficients


class BalancedLatticeResponseTests(unittest.TestCase):
    def test_heat_kernels_against_independent_angular_moments(self):
        theta = 2*np.pi*(np.arange(8192)+0.5)/8192
        ell = 4*np.sin(theta/2)**2
        for time in (0., 0.1, 1., 10., 39.9, 40., 100.):
            weights = np.exp(-time*ell)
            z, u1, u2 = [np.mean(ell**n*weights) for n in range(3)]
            sine = np.mean(np.sin(theta)**2*weights)
            variance = u2*z-u1*u1
            expected_h = 2*z*z*(u1*z-time*variance)
            expected_c = (2/3)*time**3*variance*z*sine
            h, c = heat_kernels(time)
            self.assertAlmostEqual(h, expected_h, delta=max(1e-18, abs(h)*2e-9))
            self.assertAlmostEqual(c, expected_c, delta=max(1e-18, abs(c)*2e-10))

    def test_single_species_against_four_dimensional_quadrature(self):
        for mass in (1., 2., 8.):
            direct = response_coefficients(mass, 32)
            proper = single_species(mass**2)
            self.assertAlmostEqual(direct["zero_response"], proper["zero_response"], delta=2e-11)
            self.assertAlmostEqual(direct["stiffness"], proper["stiffness"], delta=2e-11)

    def test_finite_balanced_spectrum_against_direct_signed_sum(self):
        terms = [response_coefficients(np.sqrt(1+n), 32) for n in range(4)]
        for order in (2, 3):
            weights = [(-1)**n*math.comb(order, n) for n in range(order+1)]
            result = balanced_response(1., order=order)
            for field, target in (("zero_response", "physical_zero_response"),
                                  ("stiffness", "physical_stiffness")):
                direct = sum(w*term[field] for w, term in zip(weights, terms))
                self.assertAlmostEqual(direct, result[target], delta=5e-11)

    def test_continuum_stiffness_and_extra_moment(self):
        for order in (2, 3):
            limit = balanced_response(0., order=order)
            self.assertAlmostEqual(limit["physical_stiffness"], limit["continuum_stiffness"], places=13)
            self.assertGreater(limit["physical_stiffness"], 0.)
        self.assertEqual(limit["physical_zero_response"], 0.)
        two = balanced_response(0.)
        self.assertGreater(two["physical_zero_response"], 0.0075)
        self.assertLess(two["physical_zero_response"], 0.0076)
        changed_base = balanced_response(0., base_mass_squared=7., mass_step=2.)
        self.assertAlmostEqual(changed_base["physical_zero_response"], 4*two["physical_zero_response"], places=10)

    def test_large_time_coefficients_and_refinement(self):
        time = 1e6
        h, c = heat_kernels(time)
        self.assertAlmostEqual(h*time**4*(-128*np.pi**2), 1., delta=5e-6)
        self.assertAlmostEqual(c*time**2*(96*np.pi**2), 1., delta=5e-6)
        limit = balanced_response(0.)
        for order in (2, 3):
            coarse = balanced_response(0.0625, order=order)
            fine = balanced_response(0.015625, order=order)
            target = limit["physical_zero_response"] if order == 2 else 0.
            self.assertLess(abs(fine["physical_zero_response"]-target),
                            abs(coarse["physical_zero_response"]-target))
            self.assertLess(abs(fine["physical_stiffness"]-fine["continuum_stiffness"]),
                            abs(coarse["physical_stiffness"]-coarse["continuum_stiffness"]))

    def test_three_moment_repair_has_negative_finite_cutoff_curvature(self):
        import warnings
        from scipy.integrate import IntegrationWarning

        spacings = (0.001, 0.0001)
        with warnings.catch_warnings():
            warnings.simplefilter("error", IntegrationWarning)
            results = [balanced_response(a, order=3) for a in spacings]
        for result in results:
            self.assertLess(result["physical_zero_response"], 0.)
            self.assertGreater(result["physical_stiffness"], 0.)
        values = [result["physical_zero_response"]/a**2
                  for a, result in zip(spacings, results)]
        slope = (values[1]-values[0])/np.log((spacings[0]/spacings[1])**2)
        self.assertAlmostEqual(slope, -1/(128*np.pi**2), delta=1e-7)

    def test_positive_fock_hamiltonian_is_not_the_static_determinant(self):
        beta = 0.7
        direct = 0.
        for n in range(3):
            energy = 2+n
            occupations = np.arange(100) if n % 2 == 0 else np.arange(2)
            probabilities = np.exp(-beta*energy*occupations)
            mean = np.dot(occupations, probabilities)/sum(probabilities)
            direct += beta*math.comb(2, n)*mean
        result = one_mode_functional_comparison(beta=beta)
        self.assertAlmostEqual(direct, result["fock_thermal_derivative"], places=14)
        cold = one_mode_functional_comparison(beta=20.)
        self.assertAlmostEqual(cold["formal_derivative"], 1/12, places=14)
        self.assertLess(cold["fock_thermal_derivative"], 1e-15)


if __name__ == "__main__":
    unittest.main()
