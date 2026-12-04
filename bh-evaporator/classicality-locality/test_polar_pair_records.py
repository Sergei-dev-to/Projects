import unittest

import numpy as np
from numpy.testing import assert_allclose
from scipy.linalg import expm

from polar_pair_records import (
    TAU_Y, access_rates, captured_pair_density, captured_root_fidelity,
    pair_states, physical_pair_states, quench_coefficients, repeated_access,
)
from polar_weyl_response import bdg


class PolarPairRecordTests(unittest.TestCase):
    def setUp(self):
        self.h0 = np.array([[1, -1j], [1j, -1]]) / np.sqrt(2)
        self.vertex = TAU_Y / np.sqrt(2)

    def test_direct_quench_population_formula(self):
        for epsilon in (0.01, 0.2, 0.7):
            for duration in (0.3, 1, 2.7):
                states = pair_states(self.h0, self.vertex, epsilon, duration)
                for sign, state in zip((-1, 1), states):
                    es = np.sqrt(1 + sign*epsilon + epsilon*epsilon/2)
                    expected = epsilon**2/4 * np.sin(es*duration)**2/es**2
                    assert_allclose(abs(state[1])**2, expected, rtol=1e-10)
                    assert_allclose(np.vdot(state, state), 1, atol=2e-15)

    def test_asymptotic_orders(self):
        coeff = quench_coefficients(self.h0, self.vertex, 1)
        eps = 0.002
        rates = access_rates(pair_states(self.h0, self.vertex, eps, 1))
        p, q = rates["probabilities"]
        assert_allclose((p+q)/(2*eps**2), coeff["A"], rtol=3e-6)
        assert_allclose((q-p)/(2*eps**3), coeff["B"], rtol=3e-6)
        assert_allclose(rates["global_exponent"]/eps**2,
                        coeff["global_quadratic"], rtol=3e-6)
        assert_allclose(rates["partner_exponent"]/eps**4,
                        coeff["partner_quartic"], rtol=1e-5)

    def test_embedding_in_positive_distorted_band(self):
        b, energy, py = 0.005, 0.005, 1/np.sqrt(2)
        xi = energy / np.sqrt(2)
        pz = np.sqrt(100 - py*py + 2*xi)
        h = bdg((0, py, pz), b)
        assert_allclose(h/energy, self.h0, atol=3e-12)
        states = pair_states(h, b*py*TAU_Y, 0.01, 1/energy)
        reference = pair_states(self.h0, self.vertex, 0.01, 1)
        assert_allclose(access_rates(states)["probabilities"],
                        access_rates(reference)["probabilities"], rtol=1e-9)

    def test_quadratic_decoherence_with_unreadable_partner_stream(self):
        states = pair_states(self.h0, self.vertex, 0.01, 1)
        result = repeated_access(states, 1_000_000)
        self.assertLess(result["source_visibility"], 5e-16)
        self.assertGreater(result["receiver_error_lower_bound"], 0.492)

    def test_quasiparticle_tunnel_receiver(self):
        # These R,L operators are quasiparticles, not physical particle modes.
        z = np.diag([1, -1])
        a = np.array([[0, 1], [0, 0]])
        eye = np.eye(2)
        c_r = np.kron(np.kron(a, eye), eye)
        c_d = np.kron(np.kron(z, z), a)
        n_d = c_d.conj().T @ c_d
        hopping = c_d.conj().T @ c_r + c_r.conj().T @ c_d
        for theta in (0.2, 0.7, np.pi/2):
            unitary = expm(-1j*theta*hopping)
            for state in pair_states(self.h0, self.vertex, 0.2, 1):
                initial = np.zeros(8, complex)
                initial[0], initial[6] = state
                final = unitary @ initial
                direct = np.vdot(final, n_d @ final).real
                assert_allclose(direct, np.sin(theta)**2*abs(state[1])**2,
                                atol=2e-15)

    def test_exact_phase_blind_control_and_no_pulse_control(self):
        h = np.diag([1, -1])
        states = pair_states(h, TAU_Y, 0.4, 1)
        assert_allclose(access_rates(states)["partner_exponent"], 0, atol=1e-30)
        self.assertGreater(access_rates(states)["global_exponent"], 0.1)
        no_pulse = pair_states(h, TAU_Y, 0, 1)[0]
        self.assertGreater(access_rates((no_pulse, states[1]))["partner_exponent"], 0)

    def test_capture_density_and_independent_fidelity(self):
        states = pair_states(self.h0, self.vertex, 0.4, 1)
        for right, left in ((0, 0), (1, 0), (1, 1), (0.3, 0.6)):
            densities = [captured_pair_density(s, right, left) for s in states]
            roots = []
            for rho in densities:
                values, vectors = np.linalg.eigh(rho)
                assert_allclose(np.trace(rho), 1, atol=2e-15)
                self.assertGreaterEqual(values.min(), -1e-15)
                roots.append((vectors*np.sqrt(np.maximum(0, values))) @ vectors.conj().T)
            reference = np.linalg.svd(roots[0] @ roots[1], compute_uv=False).sum()
            assert_allclose(captured_root_fidelity(states, right, left), reference,
                            atol=2e-10)
        rates = access_rates(states)
        assert_allclose(captured_root_fidelity(states, 1, 0),
                        np.exp(-rates["partner_exponent"]), atol=2e-15)
        assert_allclose(captured_root_fidelity(states, 1, 1),
                        np.exp(-rates["global_exponent"]), atol=2e-15)

    def test_any_fixed_joint_capture_restores_quadratic_order(self):
        epsilon = 0.002
        states = pair_states(self.h0, self.vertex, epsilon, 1)
        coefficient = quench_coefficients(self.h0, self.vertex, 1)["global_quadratic"]
        for right, left in ((1, 0.01), (0.7, 0.2), (0.3, 0.6), (1, 1)):
            exponent = -np.log(captured_root_fidelity(states, right, left))
            assert_allclose(exponent/epsilon**2, coefficient*right*left, rtol=3e-5)

    def test_capture_phase_readout_is_parity_even(self):
        states = pair_states(np.diag([1, -1]), TAU_Y, 0.2, 1)
        minus, plus = [captured_pair_density(s, 0.7, 0.2) for s in states]
        # Number-only measurements miss the difference in this exact control.
        assert_allclose(np.diag(minus), np.diag(plus), atol=2e-15)
        delta = plus-minus
        parity = np.diag([1, -1, -1, 1])
        assert_allclose(delta @ parity, parity @ delta, atol=2e-15)
        self.assertGreater(np.linalg.norm(delta), 0.05)

    def test_physical_occupation_has_linear_branch_signal(self):
        epsilon = 0.001
        states = pair_states(self.h0, self.vertex, epsilon, 1)
        physical = physical_pair_states(self.h0, states)
        rates = access_rates(physical)
        p, q = rates["probabilities"]
        slope = np.sin(1)**2/(2*np.sqrt(2))
        p0 = (1-1/np.sqrt(2))/2
        assert_allclose((q-p)/(2*epsilon), slope, rtol=3e-6)
        coefficient = slope*slope/(2*p0*(1-p0))
        assert_allclose(rates["partner_exponent"]/epsilon**2, coefficient, rtol=4e-6)
        assert_allclose(rates["global_exponent"], access_rates(states)["global_exponent"],
                        atol=2e-15)

    def test_fixed_number_pair_reservoir_and_physical_dot(self):
        # Five physical modes R,L,A,B,d; exactly two particles throughout.
        z, eye = np.diag([1, -1]), np.eye(2)
        lowering = np.array([[0, 1], [0, 0]])
        operators = []
        for k in range(5):
            op = np.array([[1]])
            for j in range(5):
                op = np.kron(op, z if j < k else lowering if j == k else eye)
            operators.append(op)
        r, l, a, b, d = operators
        occupations = [op.conj().T @ op for op in operators]
        total = sum(occupations)
        transfer = r.conj().T @ l.conj().T @ b @ a
        vertex = 1j*(transfer.conj().T-transfer)/np.sqrt(2)
        diagonal = (occupations[0]+occupations[1]-occupations[2]-occupations[3]) \
            /(2*np.sqrt(2))
        h0 = diagonal+vertex
        # |11000>, |00110> reproduce the original two-level block exactly.
        embedding = np.eye(32)[:, [24, 6]]
        assert_allclose(embedding.conj().T @ h0 @ embedding, self.h0)
        assert_allclose(h0 @ total, total @ h0, atol=1e-15)
        assert_allclose(vertex @ total, total @ vertex, atol=1e-15)
        _, basis = np.linalg.eigh(self.h0)
        initial = embedding @ basis[:, 0]
        theta = 0.7
        hopping = d.conj().T @ r + r.conj().T @ d
        assert_allclose(hopping @ total, total @ hopping, atol=1e-15)
        tunnel = expm(-1j*theta*hopping)
        epsilon = 0.02
        reference = physical_pair_states(
            self.h0, pair_states(self.h0, self.vertex, epsilon, 1))
        for sign, physical in zip((-1, 1), reference):
            state = expm(-1j*(h0+sign*epsilon*vertex)) @ initial
            assert_allclose(total @ state, 2*state, atol=2e-15)
            measured = np.vdot(state, occupations[0] @ state).real
            assert_allclose(measured, abs(physical[1])**2, atol=2e-15)
            final = tunnel @ state
            assert_allclose(total @ final, 2*final, atol=2e-15)
            dot = np.vdot(final, occupations[4] @ final).real
            assert_allclose(dot, np.sin(theta)**2*measured, atol=2e-15)

    def test_physical_particle_readout_escapes_quasiparticle_bound(self):
        states = pair_states(self.h0, self.vertex, 0.01, 1)
        physical = physical_pair_states(self.h0, states)
        count = 1_000_000
        exponent = count*access_rates(physical)["partner_exponent"]
        self.assertGreater(exponent, 25)
        self.assertLess(np.exp(-exponent)/2, 7e-12)
        self.assertGreater(repeated_access(states, count)["receiver_error_lower_bound"], .492)


if __name__ == "__main__":
    unittest.main()
