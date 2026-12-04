"""Independent full-wavefunction and cutoff controls for the selection gate."""
from functools import reduce
import unittest

import numpy as np

from collective_selection_gate import (
    Parameters, canonical_stationary, canonical_stationary_orbit,
    full_tangent_action, pair_matrix, pair_spectrum, stationary_site,
)


def product(factors):
    return reduce(np.kron, factors)


def pair_basis(site, sites, first, second):
    vectors = []
    odd = site["odd_basis"]
    for left in range(odd.shape[1]):
        for right in range(odd.shape[1]):
            factors = [site["phi"]]*sites
            factors[first], factors[second] = odd[:, left], odd[:, right]
            vectors.append(product(factors))
    return np.column_stack(vectors)


class CollectiveSelectionTests(unittest.TestCase):
    def test_canonical_stationarity_and_excited_non_gaussian_state(self):
        for n in (0, 2, 4):
            for parameters in (Parameters(), Parameters(kinetic=.7, quartic=.8, gamma=.3, balance=1.2)):
                state = canonical_stationary(n, parameters)
                self.assertGreater(state["A"], 0)
                self.assertGreater(state["B"], 0)
                self.assertLess(state["stationarity_residual"], 1e-10)
                self.assertAlmostEqual(state["Q"]*state["P"], (n+.5)**2)
                self.assertAlmostEqual(state["A"]/state["B"], state["scale"]**2)

    def test_canonical_full_pair_spectrum(self):
        for level in (0, 2, 4):
            state = canonical_stationary(level)
            d, b = state["pair_D"], state["pair_b"]
            squared = np.diag(d*d)+4*np.outer(d*b, b)
            measured = np.sort(np.linalg.eigvals(squared).real)
            expected = np.sort(([0., 0.] if level else [])+state["nonzero_frequency_squared"])
            np.testing.assert_allclose(measured, expected, atol=1e-10)

    def test_canonical_zero_modes_have_one_jordan_chain(self):
        state = canonical_stationary()
        matrix = pair_matrix(state["pair_D"], state["pair_b"], .5)
        self.assertEqual(8-np.linalg.matrix_rank(matrix, tol=1e-9), 3)
        self.assertEqual(8-np.linalg.matrix_rank(matrix @ matrix, tol=1e-9), 4)
        self.assertEqual(8-np.linalg.matrix_rank(matrix @ matrix @ matrix, tol=1e-8), 4)
        self.assertGreater(state["zero_mode_shear"], 0)

    def test_stationary_orbit_changes_higher_moments_not_covariance(self):
        result = canonical_stationary_orbit()
        self.assertGreater(result["state_trace_distance"], .1)
        self.assertGreater(abs(result["onsite_fourth_moment_change"]), .1)
        self.assertLess(result["Q_error"], 1e-12)
        self.assertLess(result["P_error"], 1e-12)
        self.assertLess(result["frozen_eigenstate_residual"], 1e-10)

    def test_full_product_is_stationary_in_existing_model(self):
        for g in (0., .2):
            parameters = Parameters(non_gaussian=g)
            site = stationary_site(8, parameters=parameters)
            model = parameters.model(3, 8)
            state = product([site["phi"]]*3)
            residual = model.h_action(state)-3*site["onsite_eigenvalue"]*state
            self.assertLess(np.linalg.norm(residual), 1e-10)
            self.assertGreater(abs(site["fourth_cumulant"]), 1.)

    def test_full_tangent_against_exact_vector_field_difference(self):
        parameters = Parameters(non_gaussian=.2)
        site, model = stationary_site(8, parameters=parameters), parameters.model(2, 8)
        state = product([site["phi"]]*2)
        rng = np.random.default_rng(671)
        tangent = rng.normal(size=model.dimension)+1j*rng.normal(size=model.dimension)
        tangent -= state*np.vdot(state, tangent)
        tangent /= np.linalg.norm(tangent)
        energy = np.vdot(state, model.h_action(state)).real
        field = lambda psi: -1j*(model.h_action(psi)-energy*psi)
        step = 1e-6
        measured = (field(state+step*tangent)-field(state-step*tangent))/(2*step)
        expected = full_tangent_action(model, state, tangent)
        self.assertLess(np.linalg.norm(measured-expected), 1e-7)

    def test_full_non_gaussian_pair_tangent_and_no_other_pairs(self):
        parameters = Parameters(non_gaussian=.2)
        site, model = stationary_site(8, parameters=parameters), parameters.model(3, 8)
        state = product([site["phi"]]*3)
        rng = np.random.default_rng(672)
        count = len(site["pair_D"])
        coefficient = rng.normal(size=count)+1j*rng.normal(size=count)
        coefficient /= np.linalg.norm(coefficient)
        expected = -1j*(site["pair_D"]*coefficient+
                       8*parameters.gamma*site["pair_b"]*np.vdot(site["pair_b"], coefficient).real)
        for edge in ((0, 1), (0, 2), (1, 2)):
            basis = pair_basis(site, 3, *edge)
            full = full_tangent_action(model, state, basis @ coefficient)
            self.assertLess(np.linalg.norm(full-basis @ expected), 1e-10)

    def test_squared_spectrum_matches_real_tangent_matrix(self):
        site = stationary_site(10, parameters=Parameters(non_gaussian=.2))
        matrix = pair_matrix(site["pair_D"], site["pair_b"], .5)
        direct = np.linalg.eigvals(matrix)
        summary = pair_spectrum(site)
        self.assertLess(abs(direct.real.max()-summary["max_growth_rate"]), 1e-8)
        self.assertLess(abs(np.min(np.abs(direct.imag))**2-summary["min_frequency_squared_real"]), 1e-8)

    def test_harmonic_cutoff_false_instability_disappears(self):
        small, large = stationary_site(10), stationary_site(20)
        canonical = canonical_stationary()
        self.assertGreater(pair_spectrum(small)["max_growth_rate"], .01)
        self.assertLess(pair_spectrum(large)["max_growth_rate"], 1e-4)
        self.assertLess(abs(large["Q"]-canonical["Q"]), 1e-10)
        self.assertLess(large["top_two_probability"], 1e-12)

    def test_non_gaussian_pair_gaps_converge_without_growth(self):
        for g in (.2, .5):
            parameters = Parameters(non_gaussian=g)
            low = pair_spectrum(stationary_site(14, parameters=parameters))
            high = pair_spectrum(stationary_site(20, parameters=parameters))
            self.assertLess(low["max_growth_rate"], 1e-8)
            self.assertLess(high["max_growth_rate"], 1e-8)
            self.assertGreater(high["min_frequency_squared_real"], .09)
            self.assertLess(abs(high["min_frequency_squared_real"]-low["min_frequency_squared_real"]), .01)

    def test_guards(self):
        for level in (-2, 1, True, 2.5):
            with self.assertRaises(ValueError):
                canonical_stationary(level)
        with self.assertRaises(ValueError):
            canonical_stationary(parameters=Parameters(non_gaussian=.2))
        with self.assertRaises(ValueError):
            stationary_site(3, level=2)
        with self.assertRaises(ValueError):
            pair_matrix([1., 2.], [1.], .5)
        for changes in ({"gamma": 0.}, {"quartic": -.5}, {"kinetic": np.nan},
                        {"balance": np.inf}, {"non_gaussian": -.1}, {"gamma": True}):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                Parameters(**changes)


if __name__ == "__main__":
    unittest.main()
