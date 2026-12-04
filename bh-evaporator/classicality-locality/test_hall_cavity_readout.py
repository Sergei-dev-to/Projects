import unittest

import numpy as np

from hall_cavity_readout import (analytic_modes, matched_signal_flux,
                                 output_records, symplectic_modes)


class HallCavityReadoutTests(unittest.TestCase):
    def test_independent_symplectic_spectrum_and_weights(self):
        for cavity, matter, coupling in ((1, 1.5, .1), (1.5, 1, .3),
                                         (1, 1, .5), (1, 1.5, 2)):
            analytic = analytic_modes(cavity, matter, coupling)
            numerical = symplectic_modes(cavity, matter, coupling)
            for left, right in zip(analytic, numerical):
                for key in left:
                    self.assertAlmostEqual(left[key], right[key], delta=1e-10)

    def test_frequency_product_and_sum_rules(self):
        for coupling in (.001, .1, 1, 5):
            modes = analytic_modes(1.2, .8, coupling)
            self.assertAlmostEqual(np.prod([m["frequency"] for m in modes]), .96)
            self.assertAlmostEqual(sum(2*m["frequency"]*m["q_weight"] for m in modes), 1.2)
            self.assertAlmostEqual(sum(2*m["electric_weight"]/m["frequency"] for m in modes), 1/1.2)

    def test_exact_electric_to_bare_creation_ratio(self):
        for coupling in (.1, .5, 1, 5):
            for mode in analytic_modes(1, 1.5, coupling):
                ratio = 2*mode["frequency"]**4/(1+mode["frequency"])**2
                self.assertAlmostEqual(mode["electric_weight"]/mode["creation_weight"], ratio)

    def test_lower_mode_asymptotic_weights(self):
        coupling = 1000
        mode = analytic_modes(1, 1.5, coupling)[0]
        self.assertAlmostEqual(mode["electric_weight"] * coupling**3,
                               1.5**1.5/16, delta=1e-6)
        self.assertAlmostEqual(mode["creation_weight"] / coupling,
                               .5/np.sqrt(1.5), delta=.001)

    def test_record_dilation_preserves_branch_overlap(self):
        mode = analytic_modes(1, 1.5, .5)[0]
        result = output_records(mode, 1.2, [.02, .03], 100)
        total = sum(result["separation_squared"]) + result["remaining_mode_separation_squared"]
        self.assertAlmostEqual(total, 4*1.2**2)
        self.assertLess(result["helstrom_error"][1], result["helstrom_error"][0])

    def test_unexcited_ground_produces_no_records(self):
        result = output_records(analytic_modes(1, 1.5, 1)[0], 0, [1, 1], 100)
        self.assertEqual(result["separation_squared"], [0, 0])
        self.assertEqual(result["helstrom_error"], [.5, .5])

    def test_fixed_intensive_signal_cancels_dark_mode_power(self):
        rates = []
        for coupling in (100, 200):
            mode = analytic_modes(1, 1.5, coupling)[0]
            data = matched_signal_flux(mode, 1, particles=(coupling/.1)**2)
            rates.append(data["initial_separation_rate"])
        self.assertAlmostEqual(rates[0], rates[1], delta=.001)
        self.assertAlmostEqual(rates[1], 1.5**2/(16*.1**2), delta=.001)

    def test_fixed_collective_signal_has_inverse_square_flux(self):
        values = [matched_signal_flux(analytic_modes(1, 1.5, g)[0], 1)
                  ["initial_separation_rate"] for g in (100, 200)]
        self.assertAlmostEqual(values[0]/values[1], 4, delta=.001)

    def test_validation(self):
        for parameters in ((0, 1, 1), (1, -1, 1), (1, 1, 0), (1, 1, np.nan)):
            with self.assertRaises(ValueError):
                analytic_modes(*parameters)


if __name__ == "__main__":
    unittest.main()
