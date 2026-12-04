"""Focused checks for a distinct positive-square completion."""
import unittest

import numpy as np
from scipy import sparse

from relative_locality_square_model import SquareHartreeModel, gaussian_energy, gaussian_solution
from relative_locality_uniform_bound import prepare_unitary_circuit


class SquareModelTests(unittest.TestCase):
    def test_parameter_guards_and_derived_coupling(self):
        self.assertAlmostEqual(SquareHartreeModel(1, 3, gamma=.3, balance=.4).coupling, .24)
        for changes in ({"gamma": 0}, {"balance": -1}, {"kinetic": 0}, {"quartic": 0},
                        {"non_gaussian": -.1}, {"density": .01}, {"coupling": .8},
                        {"gamma": float("nan")}):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                SquareHartreeModel(1, 3, **changes)

    def test_positive_square_energy_identity(self):
        model = SquareHartreeModel(2, 4, gamma=.3, balance=.7, non_gaussian=.2)
        rng = np.random.default_rng(102)
        state = rng.normal(size=model.dimension) + 1j*rng.normal(size=model.dimension)
        state /= np.linalg.norm(state)
        q, p = model.moments(state)
        bare = np.vdot(state, model.bare @ state).real
        expected = (bare + model.quartic * np.dot(q[model.diagonal], q[model.diagonal])
                    + model.gamma * np.dot(model.weights, (q-model.balance*p)**2))
        self.assertAlmostEqual(model.energy(state), expected)
        self.assertGreaterEqual(model.energy(state), model.kinetic * p[model.diagonal].sum())

    def test_variational_derivative(self):
        model = SquareHartreeModel(2, 3, gamma=.3, balance=.7, non_gaussian=.2)
        rng = np.random.default_rng(103)
        state = rng.normal(size=model.dimension) + 1j*rng.normal(size=model.dimension)
        state /= np.linalg.norm(state)
        tangent = rng.normal(size=model.dimension) + 1j*rng.normal(size=model.dimension)
        tangent -= state * np.vdot(state, tangent)
        tangent /= np.linalg.norm(tangent)
        step = 1e-6
        measured = (model.energy(state+step*tangent)-model.energy(state-step*tangent))/(2*step)
        predicted = 2*np.vdot(tangent, model.h_action(state)).real
        self.assertAlmostEqual(measured, predicted, places=7)

    def test_conservation_and_non_gaussian_evolution(self):
        model = SquareHartreeModel(2, 6, non_gaussian=.2)
        initial = prepare_unitary_circuit(model, [[(0, 1, .04)]], theta=.3)
        final = model.evolve(initial, .08)
        self.assertLess(abs(np.linalg.norm(final)-1), 1e-9)
        self.assertLess(abs(model.energy(final)-model.energy(initial)), 1e-8)
        q, _ = model.moments(final)
        cumulants = [np.vdot(final, operator @ final).real-3*q[index]**2
                     for operator, index in zip(model.fourth, model.diagonal)]
        self.assertGreater(max(map(abs, cumulants)), 1e-4)

    def test_cut_autonomy(self):
        model = SquareHartreeModel(3, 4, non_gaussian=.2)
        layers = [[(0, 1, .04)]]
        final = [model.evolve(prepare_unitary_circuit(model, layers, theta=theta), .05)
                 for theta in (0., .3)]
        q = [model.moments(state)[0][model.diagonal] for state in final]
        self.assertLess(abs(q[1][2]-q[0][2]), 1e-10)
        self.assertGreater(abs(q[1][0]-q[0][0]), 1e-5)

    def test_separate_bond_sign_invariance(self):
        model = SquareHartreeModel(3, 4, non_gaussian=.2)
        results = []
        for signs in ((1, 1), (-1, 1), (1, -1)):
            layers = [[(0, 1, signs[0]*.04)], [(1, 2, signs[1]*.03)]]
            final = model.evolve(prepare_unitary_circuit(model, layers, theta=.3), .05)
            results.append(model.moments(final)[0][model.diagonal])
        for values in results[1:]:
            self.assertLess(np.max(np.abs(values-results[0])), 1e-10)

    def test_continuum_gaussian_strong_source_remains_bounded(self):
        result = gaussian_solution(theta=2., time=2.)
        self.assertEqual(result["initial_energy"], 4.75)
        self.assertLess(result["energy_error"], 1e-8)
        self.assertLess(result["purity_error"], 1e-8)
        self.assertLessEqual(result["sampled_max_Q"], result["Q_energy_bound"]+1e-8)
        self.assertLessEqual(result["sampled_max_P"], result["P_energy_bound"]+1e-8)
        self.assertTrue(np.all(result["moments"][:2] > 0))
        self.assertLess(result["sampled_min_kinetic_coefficient"], 0.)
        self.assertAlmostEqual(gaussian_energy(result["moments"][:, -1]), 4.75, places=7)

    def test_finite_N_positive_operator_and_exact_product_energy(self):
        model = SquareHartreeModel(2, 3, gamma=.3, balance=.7, non_gaussian=.2)
        identity = sparse.eye(model.dimension, format="csr")
        def lift(operator):
            return sparse.kron(operator, identity, format="csr") + sparse.kron(identity, operator, format="csr")
        qq, pp = [lift(operator) for operator in model.qq], [lift(operator) for operator in model.pp]
        hamiltonian = lift(model.bare)
        for index in model.diagonal:
            hamiltonian += model.quartic / 2 * (qq[index] @ qq[index])
        for weight, qop, pop in zip(model.weights, qq, pp):
            difference = qop-model.balance*pop
            hamiltonian += model.gamma / 2 * weight * (difference @ difference)
        dense = hamiltonian.toarray()
        self.assertLess(np.linalg.norm(dense-dense.conj().T), 1e-12)
        self.assertGreaterEqual(np.linalg.eigvalsh(dense).min(), -1e-10)
        state = prepare_unitary_circuit(model, [[(0, 1, .06)]], theta=.3)
        product = np.kron(state, state)
        direct = np.vdot(product, hamiltonian @ product).real / 2
        self.assertAlmostEqual(direct, model.product_energy_per_flavor(state, 2), places=10)

    def test_vacuum_variance_correction_and_flavor_validation(self):
        model = SquareHartreeModel(3, 3, gamma=.3, balance=.7)
        state = prepare_unitary_circuit(model, [])
        flavors = 5
        expected = (model.quartic * model.sites / 2
                    + model.gamma*(1+model.balance)**2*model.sites*(model.sites+1)/4) / flavors
        self.assertAlmostEqual(model.product_energy_per_flavor(state, flavors)-model.energy(state), expected)
        for value in (0, -1, 1.5, True):
            with self.assertRaises(ValueError):
                model.product_energy_per_flavor(state, value)

    def test_canonical_gaussian_product_minimum_control(self):
        # Canonical covariance matrices, not truncated-oscillator uncertainty.
        rng = np.random.default_rng(104)
        for sites in (1, 2, 5):
            vacuum = .5*np.eye(sites)
            vacuum_energy = np.trace(vacuum) + np.dot(np.diag(vacuum), np.diag(vacuum))
            self.assertEqual(vacuum_energy, .75*sites)
            for _ in range(10):
                rotation, _ = np.linalg.qr(rng.normal(size=(sites, sites)))
                q = rotation @ np.diag(rng.uniform(.1, 1.5, sites)) @ rotation.T
                chirp = rng.normal(size=(sites, sites))
                chirp = .5*(chirp+chirp.T)
                c = q @ chirp
                p = .25*np.linalg.inv(q) + c.T @ np.linalg.solve(q, c)
                energy = np.trace(p) + np.dot(np.diag(q), np.diag(q)) + .5*np.linalg.norm(q-p)**2
                local_bound = np.sum(.25/np.diag(q) + np.diag(q)**2)
                self.assertGreaterEqual(energy+1e-12, local_bound)
                self.assertGreaterEqual(local_bound+1e-12, .75*sites)


if __name__ == "__main__":
    unittest.main()
