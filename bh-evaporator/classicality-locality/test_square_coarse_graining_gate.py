"""Microscopic identity, spectral separation, SW and dressing controls."""
import unittest

import numpy as np

from square_coarse_graining_gate import (site_data, perturbation_columns, low_band,
                                       sw_audit, coefficient_report, exact_comparison,
                                       connected_diagonal)


class SquareCoarseGrainingTests(unittest.TestCase):
    def test_parameter_guards(self):
        for arguments in ({"cutoff": True}, {"flavors": 1.5}, {"cutoff": 4.},
                          {"kinetic": float("nan")}, {"quartic": 0},
                          {"balance": float("inf")}, {"non_gaussian": -1}):
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                site_data(**arguments)

    def test_full_square_identity_including_same_flavor_and_both_orientations(self):
        for flavors in (1, 2):
            site = site_data(cutoff=4, flavors=flavors, non_gaussian=.25, balance=.7)
            q, p = site["qops"], site["pops"]
            dimension = q[0].shape[0]
            identity = np.eye(dimension)
            diagonal = sum(a @ a-.7*b @ b for a, b in zip(q, p))
            cross = sum(np.kron(a, a)-.7*np.kron(b, b) for a, b in zip(q, p))
            direct = (np.kron(diagonal @ diagonal, identity)
                      + np.kron(identity, diagonal @ diagonal)+2*cross @ cross)/flavors
            transform = np.kron(site["vectors"], site["vectors"])
            expected = transform.conj().T @ direct @ transform
            got = perturbation_columns(site, np.arange(expected.shape[0]))["total"]
            np.testing.assert_allclose(got, expected, atol=3e-12)
            self.assertGreaterEqual(np.linalg.eigvalsh(got).min(), -1e-10)
            parity = np.kron(site["parity"], identity)
            self.assertLess(np.linalg.norm(direct @ parity-parity @ direct), 1e-11)

    def test_parity_is_exact_before_energy_reduction(self):
        site = site_data(cutoff=16)
        self.assertLess(np.linalg.norm(site["h0_full"] @ site["parity"]
                                       -site["parity"] @ site["h0_full"]), 1e-12)
        np.testing.assert_allclose(site["parity"] @ site["vectors"], site["vectors"])
        energies, low, high, gap = low_band(site)
        self.assertEqual(len(low), 4)
        self.assertGreater(gap, 2.)
        self.assertGreater(energies[high].min(), energies[low].max())

    def test_bare_connected_contraction_keeps_cutoff_commutator(self):
        site = site_data(cutoff=24)
        vectors = site["vectors"][:, :2]
        q, p = site["qops"][0], site["pops"][0]
        def change(operator):
            return float(np.diff(np.diag(vectors.conj().T @ operator @ vectors).real)[0])
        dq, dp = change(q @ q), change(p @ p)
        dc, dk = change((q @ p+p @ q)/2), change((q @ p-p @ q)/1j)
        expected = 2*(dq*dq+dp*dp-2*dc*dc+.5*dk*dk)
        self.assertAlmostEqual(connected_diagonal(sw_audit(site)["h1"]), expected, places=10)

    def test_genuine_virtual_term_and_onsite_null(self):
        audit = sw_audit(site_data(cutoff=24))
        np.testing.assert_allclose(audit["h2"], audit["h2"].conj().T, atol=1e-11)
        self.assertLess(connected_diagonal(audit["h2"]), -500.)
        self.assertLess(abs(audit["h2_components"]["onsite"]), 1e-9)
        self.assertEqual(audit["h2_components"]["distinct_flavor"], 0.)
        self.assertTrue(np.all(audit["inverse_denominators"] < 0))

    def test_coefficient_cutoff_convergence(self):
        small = coefficient_report(site_data(cutoff=32))
        large = coefficient_report(site_data(cutoff=40))
        self.assertLess(abs(small["connected_first_coefficient"]-large["connected_first_coefficient"]), .001)
        self.assertLess(abs(small["connected_second_coefficient"]-large["connected_second_coefficient"]), .01)
        self.assertLess(abs(small["high_band_gap"]-large["high_band_gap"]), .001)

    def test_exact_dressing_and_perturbation_order(self):
        site = site_data(cutoff=16)
        coarse = exact_comparison(site, 2e-4)
        fine = exact_comparison(site, 1e-4)
        for row in (coarse, fine):
            self.assertGreater(row["weyl_gap_lower_bound"], 0.)
            self.assertLess(row["isometry_error"], 1e-11)
            self.assertLess(row["intertwining_residual"], 1e-9)
            self.assertLess(row["dressed_expectation_error"], 1e-10)
            self.assertGreater(row["undressed_expectation_error"], 1e-5)
            self.assertLess(row["second_order_error"], row["first_order_error"]/100)
            exact = row["spectral_nonadditivity_exact"]
            first = row["spectral_nonadditivity_first"]
            second = row["spectral_nonadditivity_second"]
            self.assertGreater(abs(exact-first), 1e-6)
            self.assertLess(abs(exact-second), abs(exact-first)/100)
        ratio = coarse["second_order_error"]/fine["second_order_error"]
        self.assertGreater(ratio, 7.)
        self.assertLess(ratio, 9.)

    def test_nonproduct_projection_can_fake_onsite_connected_diagonal(self):
        audit = sw_audit(site_data(cutoff=8, flavors=2, non_gaussian=.25))
        self.assertGreater(len(audit["low"]), 4)
        self.assertGreater(audit["gap"], 0.)
        self.assertGreater(abs(audit["h2_components"]["onsite"]), 1.)
        self.assertGreater(abs(audit["h2_components"]["distinct_flavor"]), 1.)

    def test_exact_product_band_guard(self):
        with self.assertRaises(ValueError):
            exact_comparison(site_data(cutoff=6, flavors=2, non_gaussian=.25))


if __name__ == "__main__":
    unittest.main()
