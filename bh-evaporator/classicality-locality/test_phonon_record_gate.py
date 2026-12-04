"""Independent finite-Fock checks and frequency-ladder cutoff controls."""

import unittest

import numpy as np
from numpy.testing import assert_allclose
from scipy.linalg import expm

from phonon_record_gate import (
    coherent_ladder, infinite_ladder, ladder_heterodyne, ladder_unitary, thermal_pair,
)


class PhononRecordGateTests(unittest.TestCase):
    def test_pair_against_number_sectors(self):
        low, gap, angle = 0.8, 0.27, 0.41
        r_low, r_high = np.exp(-low), np.exp(-low-gap)
        visibility = 0j
        entropy = 0.0
        mass = 0.0
        # Total occupation is conserved; each sector is represented exactly.
        for total in range(51):
            high = np.arange(total+1)
            low_n = total-high
            probabilities = (1-r_low)*(1-r_high)*r_low**low_n*r_high**high
            off = np.sqrt((high[:-1]+1)*(total-high[:-1]))
            generator = np.diag(off, 1)+np.diag(off, -1)
            relative = expm(-2j*angle*generator)
            visibility += np.dot(np.diag(relative), probabilities)
            initial_energy = low*low_n+(low+gap)*high
            final_energy = initial_energy @ (abs(relative)**2 @ probabilities)
            entropy += final_energy-np.dot(initial_energy, probabilities)
            mass += probabilities.sum()
        expected = thermal_pair(low, gap, angle)
        self.assertLess(1-mass, 1e-14)
        assert_allclose(visibility, np.exp(expected["log_visibility"]), atol=1e-13)
        assert_allclose(entropy, expected["relative_entropy"], atol=1e-12)

    def test_degenerate_pair_has_no_record_but_loses_visibility(self):
        result = thermal_pair(1, 0, np.pi/4, pairs=10)
        self.assertEqual(result["relative_entropy"], 0)
        self.assertEqual(result["trace_distance_upper_bound"], 0)
        self.assertLess(np.exp(result["log_visibility"]), 4e-5)

    def test_pair_soft_gap_scaling(self):
        first = thermal_pair(1, 1e-3, 0.4)["relative_entropy"]
        second = thermal_pair(1, 5e-4, 0.4)["relative_entropy"]
        assert_allclose(first/second, 4, rtol=1e-3)

    def test_ladder_unitarity_and_direct_thermal_energy(self):
        gap, angle = 0.3, 0.21
        modes, relative = ladder_unitary(3, 23, 2*angle)
        assert_allclose(relative @ relative.conj().T, np.eye(len(modes)), atol=2e-13)
        occupations = 1/np.expm1(gap*modes)
        direct = gap*np.dot(modes, abs(relative)**2 @ occupations-occupations)
        positive = coherent_ladder(gap, angle, 23, first_mode=3)
        assert_allclose(direct, positive["relative_entropy"], atol=2e-13)

    def test_infinite_ladder_limit_and_cutoff(self):
        for gap, angle in ((0.2, 0.15), (0.1, 0.15), (0.1, 0.03)):
            limit = infinite_ladder(gap, angle)["relative_entropy"]
            coarse = coherent_ladder(gap, angle, int(12/gap))["relative_entropy"]
            fine = coherent_ladder(gap, angle, int(32/gap))["relative_entropy"]
            self.assertLess(abs(fine-limit), abs(coarse-limit))
            assert_allclose(fine, limit, rtol=2e-6)

    def test_many_step_limit_is_not_isolated_pair_scaling(self):
        # At a fixed acoustic-time fraction, angle is fixed, not angle/gap.
        angle = 0.1
        scaled = [gap*infinite_ladder(gap, angle)["relative_entropy"]
                  for gap in (0.01, 0.005)]
        asymptotic = (np.pi**2/6)*2*np.sinh(2*angle)**2
        assert_allclose(scaled[-1], asymptotic, rtol=0.002)
        self.assertLess(abs(scaled[-1]-asymptotic), abs(scaled[0]-asymptotic))

    def test_single_mode_has_no_branch_record(self):
        for mode in (1, 8, 20):
            result = ladder_heterodyne(0.1, 0.2, 100, mode, mode)
            assert_allclose(result["equal_prior_error_upper_bound"], 0.5, atol=1e-14)

    def test_heterodyne_band_and_cutoff(self):
        coarse = ladder_heterodyne(0.05, 0.15, 240, 10, 40)
        fine = ladder_heterodyne(0.05, 0.15, 480, 10, 40)
        assert_allclose(coarse["log_bhattacharyya"], fine["log_bhattacharyya"], atol=1e-9)
        wider = ladder_heterodyne(0.025, 0.15, 480, 20, 80)
        self.assertLess(wider["equal_prior_error_upper_bound"],
                        fine["equal_prior_error_upper_bound"])
        self.assertLess(fine["equal_prior_error_upper_bound"], 0.5)

    def test_heterodyne_overlap_against_gaussian_integration(self):
        # Independent real quadrature in two complex coordinates.
        from numpy.polynomial.hermite import hermgauss

        gap, angle = 0.2, 0.15
        modes, branch = ladder_unitary(1, 80, angle)
        selected = branch[4:6]
        covariance = np.eye(2)+(selected/np.expm1(gap*modes)) @ selected.conj().T
        inverse = np.linalg.inv(covariance)
        nodes, weights = hermgauss(16)
        grid = np.stack(np.meshgrid(nodes, nodes, nodes, nodes, indexing="ij"), -1)
        complex_points = grid[..., :2]+1j*grid[..., 2:]
        exponent = np.einsum("...i,ij,...j->...", complex_points.conj(),
                             inverse.real, complex_points).real
        products = np.einsum("i,j,k,l->ijkl", weights, weights, weights, weights)
        integral = np.sum(products*np.exp(np.sum(grid**2, axis=-1)-exponent))
        overlap = integral/(np.pi**2*np.linalg.det(covariance).real)
        result = ladder_heterodyne(gap, angle, 80, 5, 6)
        assert_allclose(overlap, np.exp(result["log_bhattacharyya"]), rtol=2e-7)


if __name__ == "__main__":
    unittest.main()
