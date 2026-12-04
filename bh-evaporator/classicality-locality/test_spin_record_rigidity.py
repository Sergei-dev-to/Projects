import unittest

import numpy as np
from numpy.testing import assert_allclose
from scipy.linalg import expm

from spin_record_rigidity import (
    PAULI, analytic_certificate, bott_spectrum, coherent_state,
    collision_coefficients, collision_kraus, fragment_state, helstrom_error,
    ideal_probe, joint_history, spin_matrices, trace_distance,
    tomography_certificate, tomography_observables,
)


class SpinRecordRigidityTests(unittest.TestCase):
    def test_kraus_from_independent_spin_qubit_unitary(self):
        singlet = np.array([0, 1, -1, 0])/np.sqrt(2)
        pair_basis = np.stack([singlet]+[np.kron(p, np.eye(2))@singlet for p in PAULI], axis=1)
        assert_allclose(pair_basis.conj().T@pair_basis, np.eye(4), atol=1e-14)
        for j in [.5, 1, 2.5]:
            x = spin_matrices(j)/j
            dim = x.shape[1]
            h = sum(np.kron(matrix, p) for matrix, p in zip(x, PAULI))
            for pulse in [.2, np.pi/4, 1.4]:
                u = expm(-1j*pulse*h)
                isometry = np.kron(u, np.eye(2))@np.kron(np.eye(dim), singlet[:, None])
                extracted = (np.kron(np.eye(dim), pair_basis.conj().T)@isometry).reshape(dim, 4, dim)
                k = collision_kraus(j, pulse)
                assert_allclose(extracted.transpose(1, 0, 2), k, atol=2e-14)
                assert_allclose(sum(a.conj().T@a for a in k), np.eye(dim), atol=2e-14)

    def test_spin_obstruction_and_exact_commutant(self):
        for j in [.5, 1, 2, 8]:
            x = spin_matrices(j)/j
            dim = x.shape[1]
            assert_allclose(np.linalg.norm(x[0]@x[1]-x[1]@x[0], 2), 1/j, atol=1e-14)
            eig = bott_spectrum(j)
            assert_allclose(eig[:round(2*j)], -(j+1)/j, atol=1e-13)
            assert_allclose(eig[round(2*j):], 1, atol=1e-13)
            self.assertEqual(round(np.sign(eig).sum()/2), 1)
            # Sum of commutator quadratic forms has only the identity in its kernel.
            superoperator = sum(np.kron(a@a, np.eye(dim))+np.kron(np.eye(dim), (a@a).T)
                                -2*np.kron(a, a.T) for a in x)
            self.assertEqual(np.sum(np.linalg.eigvalsh(superoperator) < 1e-10), 1)

    def test_exact_joint_product_overlap(self):
        direction = np.array([.3, -.4, np.sqrt(.75)])
        for j in [1, 2.5, 6]:
            pulse, count = .7, 4
            state = joint_history(j, pulse, direction, count)
            probe = ideal_probe(j, pulse, direction)
            product = np.ones(1, dtype=complex)
            for _ in range(count):
                product = np.kron(product, probe)
            ideal = coherent_state(j, direction)[:, None]*product[None, :]
            q = analytic_certificate(j, pulse, count, 2, np.pi/2)["single_step_product_fidelity_squared"]
            assert_allclose(np.vdot(state, state), 1, atol=2e-14)
            assert_allclose(abs(np.vdot(ideal, state))**2, q**count, atol=2e-14)
            source = state@state.conj().T
            coherent = coherent_state(j, direction)
            self.assertGreaterEqual(np.vdot(coherent, source@coherent).real+1e-13, q**count)

    def test_disconnected_fragments_and_error_bound(self):
        j, pulse, count = 6, np.pi/4, 4
        directions = [np.array([0, 0, 1]), np.array([1, 0, 0])]
        histories = [joint_history(j, pulse, n, count) for n in directions]
        certificate = analytic_certificate(j, pulse, count, 2, np.pi/2)
        for selected in [[0, 1], [2, 3]]:
            actual = [fragment_state(h, count, selected) for h in histories]
            ideal = []
            for n in directions:
                p = ideal_probe(j, pulse, n)
                p = np.kron(p, p)
                ideal.append(np.outer(p, p.conj()))
            for a, b in zip(actual, ideal):
                self.assertLessEqual(trace_distance(a, b), certificate["joint_product_trace_distance"]+1e-13)
            self.assertLessEqual(helstrom_error(*actual), certificate["fragment_error_upper_bound"]+1e-13)
        early = joint_history(j, pulse, directions[0], 2)
        assert_allclose(fragment_state(early, 2, [0, 1]),
                        fragment_state(histories[0], 4, [0, 1]), atol=1e-14)

    def test_survival_bound_and_known_channel_eigenvalue(self):
        j, pulse = 4, .7
        x = spin_matrices(j)/j
        h = sum(np.kron(matrix, p) for matrix, p in zip(x, PAULI))
        u = expm(-1j*pulse*h)
        k = collision_kraus(j, pulse)
        _, b = collision_coefficients(j, pulse)
        for a in x:
            extended = np.kron(a, np.eye(2))
            self.assertLessEqual(np.linalg.norm(u.conj().T@extended@u-extended, 2), 2*pulse/j+1e-13)
            assert_allclose(sum(ka.conj().T@a@ka for ka in k), (1-abs(b)**2/j**2)*a, atol=1e-14)

    def test_large_spin_certificate_and_no_interaction_control(self):
        row = analytic_certificate(10000, np.pi/4, 40, 4, np.pi/2)
        self.assertEqual(row["fragments"], 10)
        self.assertLess(row["fragment_error_upper_bound"], .046)
        self.assertLess(row["source_operator_disturbance_upper_bound"], .0063)
        no_signal = analytic_certificate(10000, 0, 40, 4, np.pi/2)
        self.assertEqual(no_signal["fragment_error_upper_bound"], .5)
        self.assertEqual(no_signal["joint_product_trace_distance"], 0)

    def test_fixed_direction_readouts(self):
        direction = np.array([.3, -.4, np.sqrt(.75)])
        for pulse in [0, .2, np.pi/4, 1.4]:
            operators, visibility = tomography_observables(8, pulse)
            probe = ideal_probe(8, pulse, direction)
            for i, operator in enumerate(operators):
                assert_allclose(np.vdot(probe, operator@probe), visibility*direction[i], atol=1e-14)
                assert_allclose(np.linalg.eigvalsh(operator), [-1, 0, 0, 1], atol=1e-14)
        certificate = tomography_certificate(1e8, np.pi/4, 200, 10, .3)
        self.assertLess(certificate["per_fragment_failure_upper_bound"], .0063)


if __name__ == "__main__":
    unittest.main()
