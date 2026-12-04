"""Checks of non-Gaussian Hartree response and the limits of its rigidity."""
import unittest

import numpy as np
from scipy import sparse

from relative_locality_parity import site_operators, two_site_hamiltonian
from relative_locality_rigidity import HartreeModel


class LocalityRigidityTests(unittest.TestCase):
    def test_hartree_action_is_variational_derivative(self):
        model = HartreeModel(2, 4, non_gaussian=.2, density=.1)
        state = model.prepare([(0, 1, .12)], .3)
        rng = np.random.default_rng(914)
        direction = rng.normal(size=model.dimension) + 1j * rng.normal(size=model.dimension)
        direction -= state * np.vdot(state, direction).real
        direction /= np.linalg.norm(direction)
        step = 1e-6
        derivative = (model.energy(state + step*direction) - model.energy(state - step*direction)) / (2*step)
        expected = 2 * np.vdot(direction, model.h_action(state)).real
        self.assertAlmostEqual(derivative, expected, places=7)

    def test_energy_matches_native_product_expectation_with_finite_N_correction(self):
        flavors, cutoff, g = 2, 3, .2
        model = HartreeModel(2, cutoff, non_gaussian=g)
        single = model.prepare([(0, 1, .13)], .2)
        joint = np.kron(single, single).reshape((cutoff,)*4).transpose(0, 2, 1, 3).ravel()
        native, _ = two_site_hamiltonian(flavors, cutoff)
        qs, _ = site_operators(flavors, cutoff)
        fourth = sum(q @ q @ q @ q for q in qs)
        eye = sparse.eye(cutoff**flavors, format="csr")
        native = native + g * (sparse.kron(fourth, eye) + sparse.kron(eye, fourth))
        q, _ = model.moments(single)
        fourth_values = np.array([np.vdot(single, op @ single).real for op in model.fourth])
        correction = model.quartic * np.sum(fourth_values - q[model.diagonal]**2) / flavors
        self.assertAlmostEqual(np.vdot(joint, native @ joint).real / flavors,
                               model.energy(single) + correction, places=12)

    def test_norm_energy_and_non_gaussian_cumulants(self):
        model = HartreeModel(3, 8, non_gaussian=.2)
        result = model.response([(0, 1, .08), (1, 2, .08)], .3)
        self.assertLess(result["norm_error"], 1e-10)
        self.assertLess(result["energy_error"], 1e-9)
        self.assertGreater(np.max(np.abs(result["fourth_cumulants"])), .05)

    def test_removed_path_edge_prevents_hartree_response(self):
        model = HartreeModel(3, 5, non_gaussian=.3)
        for bonds in ([], [(0, 1, .12)], [(1, 2, .12)]):
            response = model.response(bonds, .4)["response"]
            self.assertLess(abs(response[2]), 2e-11)

    def test_disconnected_block_purity_is_preserved(self):
        model = HartreeModel(3, 5, non_gaussian=.3)
        final = model.evolve(model.prepare([(0, 1, .12)], .3), .4)
        matrix = final.reshape(25, 5)
        reduced = matrix.conj().T @ matrix
        self.assertAlmostEqual(np.trace(reduced @ reduced).real, 1., places=10)

    def test_response_is_even_in_each_tree_bond(self):
        model = HartreeModel(3, 5, non_gaussian=.3)
        reference = model.response([(0, 1, .1), (1, 2, .13)], .3)["response"]
        for first, second in [(-.1, .13), (.1, -.13), (-.1, -.13)]:
            result = model.response([(0, 1, first), (1, 2, second)], .3)["response"]
            np.testing.assert_allclose(result, reference, atol=2e-11)

    def test_distance_exponents_survive_non_gaussian_dynamics(self):
        model = HartreeModel(3, 6, non_gaussian=.2)
        values = []
        for epsilon in (.04, .08):
            values.append(model.response([(0, 1, epsilon), (1, 2, epsilon)], .3)["response"])
        slopes = np.log(np.abs(np.array(values[1][1:]) / values[0][1:])) / np.log(2)
        self.assertTrue(1.9 < slopes[0] < 2.2)
        self.assertTrue(3.9 < slopes[1] < 4.2)

    def test_source_does_not_change_initial_receiver_marginal(self):
        model = HartreeModel(3, 6, non_gaussian=.2)
        response = model.response([(0, 1, .1), (1, 2, .1)], 0.)["response"]
        np.testing.assert_allclose(response[1:], 0., atol=1e-14)

    def test_allowed_density_perturbation_bypasses_initial_bonds(self):
        model = HartreeModel(3, 8, non_gaussian=.2, density=.1)
        time, theta = .01, .3
        response = model.response([], time, theta)["response"]
        expected_cubic = -model.density * theta / (3 * (model.sites - 1))
        for value in response[1:]:
            self.assertLess(abs(value / time**3 - expected_cubic), 2e-6)


if __name__ == "__main__":
    unittest.main()
