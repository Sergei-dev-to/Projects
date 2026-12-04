import unittest

import numpy as np

from record_orbit_ambiguity import (
    NUMBER, X, evolve, fixed_controller_check, intervention_transfer, model, on_qubit, record_metrics,
)


class RecordOrbitAmbiguityTests(unittest.TestCase):
    def test_same_state_entire_sampled_orbit_and_common_ready(self):
        for n in (2, 3, 4):
            data = model(n)
            np.testing.assert_allclose(data["w"]@data["ready"], data["ready"], atol=1e-14)
            self.assertGreater(np.linalg.norm(data["w"]@data["h"]-data["h"]@data["w"]), .1)
            for t in (0., .31, np.pi/2, 4.7):
                a = evolve(data["h"], t)@data["ready"]
                b = evolve(data["h_frame"], t)@data["ready"]
                np.testing.assert_allclose(a, b, atol=2e-14)
                metrics = record_metrics(a, n)
                np.testing.assert_allclose(metrics["distinguishability_each_fragment"], abs(np.sin(t)), atol=2e-14)
                self.assertAlmostEqual(metrics["source_coherence_magnitude"], abs(np.cos(t))**n)

    def test_original_coordinates_transformed_algebras(self):
        data = model(2)
        state = evolve(data["h"], .67)@data["ready"]
        for j in range(2):
            for op in (X, NUMBER):
                observable = np.kron(np.eye(2), on_qubit(op, 2, j))
                alternative = data["w"].conj().T@observable@data["w"]
                self.assertAlmostEqual(np.vdot(state, observable@state),
                                       np.vdot(state, alternative@state))
        a = data["w"].conj().T@np.kron(np.eye(2), on_qubit(X, 2, 0))@data["w"]
        b = data["w"].conj().T@np.kron(np.eye(2), on_qubit(NUMBER, 2, 1))@data["w"]
        np.testing.assert_allclose(a@b-b@a, 0., atol=1e-14)

    def test_intervention_transfer_exact_two_qubit_formula(self):
        for theta in (.0, .2, np.pi/4):
            data = model(2, theta)
            for t in (.3, 1.1, np.pi):
                original = intervention_transfer(data["h0"], 2, 0, 1, t)
                alternative = intervention_transfer(data["h0_frame"], 2, 0, 1, t)
                self.assertAlmostEqual(original, 0.)
                self.assertAlmostEqual(alternative, np.sin(2*theta)**2*np.sin(t/2)**2)

    def test_intervention_in_same_abstract_hamiltonian(self):
        data = model(2)
        w, h = data["w"], data["h"]
        vacuum = np.eye(8)[:, 0]
        kick = np.kron(np.eye(2), on_qubit(X, 2, 0))
        readout = np.kron(np.eye(2), on_qubit(NUMBER, 2, 1))
        new_kick, new_readout = w.conj().T@kick@w, w.conj().T@readout@w
        state = evolve(h, np.pi)@new_kick@vacuum
        self.assertAlmostEqual(np.vdot(state, new_readout@state).real, 1.)
        state = evolve(h, np.pi)@kick@vacuum
        self.assertAlmostEqual(np.vdot(state, readout@state).real, 0.)

    def test_all_outcomes_of_repeated_record_readings(self):
        from itertools import product
        data = model(2)
        w = data["w"]
        steps = [(.37, 0), (.84, 1), (.22, 0)]
        total = 0.
        for outcomes in product((0, 1), repeat=len(steps)):
            a, b = data["ready"].copy(), data["ready"].copy()
            for (dt, site), outcome in zip(steps, outcomes):
                p = NUMBER if outcome else np.eye(2)-NUMBER
                projector = np.kron(np.eye(2), on_qubit(p, 2, site))
                alternate = w.conj().T@projector@w
                u = evolve(data["h"], dt)
                a, b = projector@u@a, alternate@u@b
            np.testing.assert_allclose(a, b, atol=2e-14)
            total += np.vdot(a, a).real
        self.assertAlmostEqual(total, 1.)

    def test_interaction_norm_not_a_local_basis_change(self):
        data = model(2)
        def interaction_norm(h):
            tensor = h.reshape(2, 2, 2, 2)
            ha = np.trace(tensor, axis1=1, axis2=3)/2
            hb = np.trace(tensor, axis1=0, axis2=2)/2
            local = np.kron(ha, np.eye(2))+np.kron(np.eye(2), hb)-np.trace(h)*np.eye(4)/4
            return np.linalg.norm(h-local)
        self.assertAlmostEqual(interaction_norm(data["h0"]), 0.)
        self.assertAlmostEqual(interaction_norm(data["h0_frame"]), 1/np.sqrt(2))

    def test_fixed_controller_all_hardware_covariance(self):
        for theta in (.13, .4, np.pi/4):
            result = fixed_controller_check(theta, 1.7)
            self.assertAlmostEqual(result["original_hardware_conditional_receiver_probability"], 0.)
            self.assertAlmostEqual(result["same_hardware_in_alternative_coordinates"], 0.)
            self.assertLess(result["whole_hardware_covariance_error"], 1e-13)
            self.assertAlmostEqual(result["setting_copy_disagreement_probability"], 0.)

    def test_replacing_local_hardware_is_not_coordinate_change(self):
        for theta in (.13, .4, np.pi/4):
            result = fixed_controller_check(theta, 1.7)
            self.assertAlmostEqual(result["replacement_candidate_local_hardware"],
                                   np.sin(2*theta)**2*np.sin(1.7/2)**2)
            self.assertAlmostEqual(result["same_controller_but_alternative_reader"], np.sin(theta)**2)


if __name__ == "__main__":
    unittest.main()
