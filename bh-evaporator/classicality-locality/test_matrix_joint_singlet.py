"""Finite-cutoff algebra and operational checks, not continuum certification."""

import unittest

import numpy as np
from scipy.sparse.linalg import expm_multiply

from matrix_joint_singlet import build, evaluate, preparation, receiver_density


class JointSingletTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.model = build(4, 0.3)

    def test_hermiticity_gauge_and_initial_singlets(self):
        model = self.model
        h = model["hamiltonian"]
        self.assertLess(np.linalg.norm((h - h.T).toarray()), 1e-12)
        for generator in model["gauge"]:
            self.assertLess(np.linalg.norm((h @ generator - generator @ h).toarray()), 1e-11)
            self.assertLess(np.linalg.norm(generator @ model["initial"]), 1e-12)

    def test_unprojected_polynomial_vacuum_moments(self):
        model = self.model
        vacuum = model["initial"][:, 0]
        for key in ("radius2", "receiver_p2", "cross2"):
            self.assertAlmostEqual(np.vdot(vacuum, model[key] @ vacuum).real, 1.5)
        self.assertAlmostEqual(np.vdot(vacuum, model["hamiltonian"] @ vacuum).real,
                               3 + 0.09 * 1.5)

    def test_initial_receiver_equal_and_source_orthogonal(self):
        initial = self.model["initial"]
        np.testing.assert_allclose(initial.conj().T @ initial, np.eye(2), atol=1e-14)
        np.testing.assert_allclose(receiver_density(self.model, initial[:, 0]),
                                   receiver_density(self.model, initial[:, 1]), atol=1e-14)

    def test_free_evolution_has_no_record(self):
        result = evaluate(build(4, 0), 0.7)
        self.assertAlmostEqual(result["optimal_receiver_error"], 0.5)
        self.assertAlmostEqual(result["number_receiver_error"], 0.5)

    def test_joint_evolution_and_operational_bound(self):
        result = evaluate(self.model, 0.4)
        self.assertLess(result["optimal_receiver_error"], result["number_receiver_error"])
        self.assertLess(result["number_receiver_error"], 0.5)
        for key in ("norm_error", "energy_error", "gauge_error"):
            self.assertLess(result[key], 1e-11)

    def test_short_time_momentum_response(self):
        model = build(6, 0.3)
        h, observable = model["hamiltonian"], model["receiver_p2"]
        initial = model["initial"]
        hp = h @ initial
        # -<[H,[H,S]]>/2 is the coefficient of t^2 in <S(t)>.
        coefficient = (np.sum(hp.conj() * (observable @ hp), axis=0)
                       - np.real(np.sum(initial.conj() * (observable @ (h @ hp)), axis=0)))
        expected = [3 * 0.3**2 + 15 * 0.3**4,
                    7 * 0.3**2 + 75 * 0.3**4]
        np.testing.assert_allclose(coefficient, expected, atol=2e-13)

    def test_nested_cutoffs_project_same_hamiltonian(self):
        small, large = self.model, build(6, 0.3)
        index = {state: i for i, state in enumerate(large["states"])}
        select = [index[state] for state in small["states"]]
        difference = large["hamiltonian"][select, :][:, select] - small["hamiltonian"]
        self.assertLess(np.linalg.norm(difference.toarray()), 1e-12)

    def test_matched_source_moments_and_energy(self):
        model = build(6, 0.3)
        initial = preparation(model, "matched")
        np.testing.assert_allclose(initial.conj().T @ initial, np.eye(2), atol=1e-14)
        for generator in model["gauge"]:
            self.assertLess(np.linalg.norm(generator @ initial), 1e-13)
        radius = model["radius2"]
        r2 = np.sum(initial.conj() * (radius @ initial), axis=0)
        np.testing.assert_allclose(r2, [3.5, 3.5], atol=1e-13)
        nx = np.sum(np.array(model["states"])[:, :3], axis=1)
        p2 = np.sum(np.abs(initial)**2 * (2 * nx[:, None] + 3), axis=0) - r2
        np.testing.assert_allclose(p2, r2, atol=1e-13)
        r4 = np.sum(np.abs(radius @ initial)**2, axis=0)
        np.testing.assert_allclose(r4, [75 / 4, 99 / 4 + np.sqrt(15 / 2)], atol=1e-13)
        energy = np.sum(initial.conj() * (model["hamiltonian"] @ initial), axis=0)
        np.testing.assert_allclose(energy, [5.315, 5.315], atol=1e-13)

    def test_matched_momentum_curvature_and_free_control(self):
        # H raises occupation by four from the preparation's N=4 component.
        model = build(8, 0.3)
        initial = preparation(model, "matched")
        h, s = model["hamiltonian"], model["receiver_p2"]
        hp = h @ initial
        coefficient = np.real(np.sum(hp.conj() * (s @ hp), axis=0)
                              - np.sum(initial.conj() * (s @ (h @ hp)), axis=0))
        self.assertAlmostEqual(coefficient[1] - coefficient[0],
                               4 * 0.3**4 * (6 + np.sqrt(15 / 2)), places=12)
        self.assertAlmostEqual(evaluate(build(4, 0), 0.5, "matched")
                               ["optimal_receiver_error"], 0.5)

    def test_receiver_density_is_positive_and_rotation_invariant(self):
        model = self.model
        state = expm_multiply(-0.3j * model["hamiltonian"], model["initial"][:, 1])
        rho = receiver_density(model, state)
        self.assertGreater(np.linalg.eigvalsh(rho).min(), -1e-13)
        self.assertAlmostEqual(np.trace(rho).real, 1)
        from matrix_joint_singlet import annihilator
        a = [annihilator(model["local"], i) for i in range(3)]
        rotation = -1j * (a[0].T @ a[1] - a[1].T @ a[0])
        self.assertLess(np.linalg.norm(rotation @ rho - rho @ rotation), 1e-12)


if __name__ == "__main__":
    unittest.main()
