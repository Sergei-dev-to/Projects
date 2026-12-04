"""Operational checks of a restricted, short-time activation witness."""
import unittest

import numpy as np

from relative_locality_square_model import SquareHartreeModel
from relative_locality_activation_witness import (
    SquareDensityDynamics, analytic_harmonic, entangled_state, fixed_marginal_xstate,
    marginals, partial_transpose, phase_scan, separable_extremizer, source_phase,
    witness_bounds,
)


class ActivationWitnessTests(unittest.TestCase):
    def test_fixed_marginals_positivity_and_PPT(self):
        for w in (.01, .1, .25, .5):
            entangled, separable = entangled_state(4, w), separable_extremizer(4, w)
            expected_a, expected_b = np.zeros((4, 4)), np.zeros((4, 4))
            expected_a[0, 0], expected_a[3, 3] = 1-w, w
            expected_b[0, 0], expected_b[1, 1] = 1-w, w
            for density in (entangled, separable):
                self.assertGreaterEqual(np.linalg.eigvalsh(density).min(), -1e-12)
                self.assertAlmostEqual(np.trace(density).real, 1.)
                a, b = marginals(density, 4)
                np.testing.assert_allclose(a, expected_a, atol=1e-14)
                np.testing.assert_allclose(b, expected_b, atol=1e-14)
            self.assertLess(np.linalg.eigvalsh(partial_transpose(entangled, 4)).min(), 0.)
            self.assertGreaterEqual(np.linalg.eigvalsh(partial_transpose(separable, 4)).min(), -1e-12)

    def test_constructor_validation(self):
        for arguments in ((3, .1, .1), (4, 1.1, .1), (4, .1, .2), (4, .1, .1, 1.)):
            with self.assertRaises(ValueError):
                fixed_marginal_xstate(*arguments)
        with self.assertRaises(ValueError):
            source_phase(entangled_state(4, .1), 4, float("nan"))

    def test_separable_extremizer_has_explicit_product_decomposition(self):
        w = .1
        first, second = np.zeros(4, dtype=complex), np.zeros(4, dtype=complex)
        first[0] = second[0] = np.sqrt(1-w)
        first[3], second[1] = np.sqrt(w)*np.exp(-.25j*np.pi), np.sqrt(w)*np.exp(.25j*np.pi)
        product = np.kron(first, second)
        parity = np.array([(-1)**(a+b) for a in range(4) for b in range(4)])
        reflected = parity*product
        mixture = .5*(np.outer(product, product.conj())+np.outer(reflected, reflected.conj()))
        np.testing.assert_allclose(mixture, separable_extremizer(4, w), atol=1e-14)

    def test_initial_source_invariance_and_energy_matching(self):
        model = SquareHartreeModel(2, 6, non_gaussian=.2)
        dynamics = SquareDensityDynamics(model)
        reference = entangled_state(6, .1)
        for density in (reference, separable_extremizer(6, .1)):
            for phase in (0., .3, 1.2):
                phased = source_phase(density, 6, phase)
                for first, second in zip(marginals(phased, 6), marginals(reference, 6)):
                    np.testing.assert_allclose(first, second, atol=1e-13)
                np.testing.assert_allclose(dynamics.h_dense(phased), dynamics.h_dense(reference), atol=1e-12)
                self.assertAlmostEqual(dynamics.energy(phased), dynamics.energy(reference), places=12)

    def test_pure_state_and_density_evolution_agree(self):
        model = SquareHartreeModel(2, 6, non_gaussian=.2)
        dynamics = SquareDensityDynamics(model)
        w, phase = .1, .3
        state = np.zeros(model.dimension, dtype=complex)
        state[0], state[19] = np.sqrt(1-w), np.sqrt(w)*np.exp(1j*phase)
        density = np.outer(state, state.conj())
        np.testing.assert_allclose(dynamics.h_dense(density) @ state, model.h_action(state), atol=1e-12)
        self.assertAlmostEqual(dynamics.energy(density), model.energy(state), places=12)
        final_state = model.evolve(state, .005)
        final_density = dynamics.evolve(density, .005)
        self.assertLess(np.linalg.norm(final_density-np.outer(final_state, final_state.conj())), 1e-9)

    def test_Taylor_formula_for_random_Xstates_and_parameters(self):
        rng = np.random.default_rng(206)
        for gamma, balance in ((.5, 1.), (.3, .7)):
            dynamics = SquareDensityDynamics(SquareHartreeModel(2, 6, gamma=gamma, balance=balance, non_gaussian=.2))
            for _ in range(3):
                w = rng.uniform(.05, .4)
                joint = rng.uniform(0., w)
                c = np.sqrt((1-2*w+joint)*joint)*rng.uniform(0., .8)*np.exp(1j*rng.uniform(0., 2*np.pi))
                d = (w-joint)*rng.uniform(0., .8)*np.exp(1j*rng.uniform(0., 2*np.pi))
                density = fixed_marginal_xstate(6, w, joint, c, d)
                measured = phase_scan(dynamics, density)["cubic_harmonic"]
                expected = analytic_harmonic(c, d, gamma, balance, .2)
                for key in ("sine", "cosine", "amplitude"):
                    self.assertAlmostEqual(measured[key], expected[key], places=9)

    def test_tight_separable_harmonic_and_entangled_gap(self):
        dynamics = SquareDensityDynamics(SquareHartreeModel(2, 6, non_gaussian=.2))
        for w in (.01, .25, .5):
            exact = witness_bounds(w)
            entangled = phase_scan(dynamics, entangled_state(6, w))["cubic_harmonic"]["amplitude"]
            separable = phase_scan(dynamics, separable_extremizer(6, w))["cubic_harmonic"]["amplitude"]
            self.assertAlmostEqual(entangled, exact["entangled_amplitude"], places=10)
            self.assertAlmostEqual(separable, exact["separable_upper_bound"], places=10)
            self.assertGreater(entangled, separable)

    def test_dephased_control_has_no_source_channel(self):
        dynamics = SquareDensityDynamics(SquareHartreeModel(2, 4, non_gaussian=.2))
        density = fixed_marginal_xstate(4, .1, .1)
        np.testing.assert_array_equal(source_phase(density, 4, .8), density)
        first = dynamics.evolve(source_phase(density, 4, 0.), .01)
        second = dynamics.evolve(source_phase(density, 4, .8), .01)
        self.assertLess(np.linalg.norm(first-second), 1e-12)

    def test_g0_cubic_vanishes_and_short_time_regulator_control(self):
        errors = []
        for cutoff in (6, 8):
            dynamics = SquareDensityDynamics(SquareHartreeModel(2, cutoff, non_gaussian=0.))
            density = entangled_state(cutoff, .01)
            result = phase_scan(dynamics, density, time=.002)
            self.assertLess(result["cubic_harmonic"]["amplitude"], 1e-11)
            errors.append(max(result["receiver_values"])-min(result["receiver_values"]))
        self.assertLess(max(errors), 1e-10)

    def test_finite_time_numerical_channel_and_conservation(self):
        dynamics = SquareDensityDynamics(SquareHartreeModel(2, 6, non_gaussian=.2))
        density = entangled_state(6, .01)
        final = [dynamics.evolve(source_phase(density, 6, phase), .005, rtol=1e-13, atol=1e-15)
                 for phase in (-np.pi/4, np.pi/4)]
        values = [np.trace(dynamics.receiver @ state).real for state in final]
        predicted = 32*.2**2*.01*.99*.005**3
        self.assertLess(abs((values[1]-values[0])/predicted-1), .03)
        for state in final:
            self.assertLess(abs(np.trace(state)-1), 1e-10)
            self.assertLess(np.linalg.norm(state-state.conj().T), 1e-10)
            self.assertGreaterEqual(np.linalg.eigvalsh(state).min(), -1e-10)
            self.assertLess(abs(dynamics.energy(state)-dynamics.energy(density)), 1e-9)

    def test_global_parity_twirl_preserves_even_dynamics_for_non_X_input(self):
        cutoff, w = 6, .2
        dynamics = SquareDensityDynamics(SquareHartreeModel(2, cutoff, non_gaussian=.2))
        amplitude = w*(1-w)
        density = fixed_marginal_xstate(cutoff, w, w*w, .2*amplitude, .15j*amplitude)
        reference_marginals = marginals(density, cutoff)
        # Opposite coherences cancel in the B marginal while making rho non-X.
        for first, second, coefficient in ((0, 1, .001j), (3*cutoff, 3*cutoff+1, -.001j)):
            density[first, second] += coefficient
            density[second, first] += coefficient.conjugate()
        self.assertGreaterEqual(np.linalg.eigvalsh(density).min(), -1e-12)
        for actual, expected in zip(marginals(density, cutoff), reference_marginals):
            np.testing.assert_allclose(actual, expected, atol=1e-14)
        density = source_phase(density, cutoff, .37)
        parity = np.array([(-1)**(a+b) for a in range(cutoff) for b in range(cutoff)])
        twirled = .5*(density+parity[:, None]*density*parity[None, :])
        self.assertGreater(np.linalg.norm(density-twirled), .001)
        np.testing.assert_allclose(dynamics.h_dense(density), dynamics.h_dense(twirled), atol=1e-13)
        self.assertAlmostEqual(dynamics.cubic_receiver_coefficient(density),
                               dynamics.cubic_receiver_coefficient(twirled), places=11)
        first, second = dynamics.evolve(density, .005), dynamics.evolve(twirled, .005)
        self.assertLess(abs(np.trace(dynamics.receiver @ (first-second))), 1e-11)

    def test_covariance_criterion_already_detects_harmonic_violations(self):
        cutoff = 4
        first_x, second_x = np.zeros((4, 4), dtype=complex), np.zeros((4, 4), dtype=complex)
        first_y, second_y = first_x.copy(), second_x.copy()
        first_x[0, 3] = first_x[3, 0] = 1/np.sqrt(2)
        second_x[0, 1] = second_x[1, 0] = 1/np.sqrt(2)
        first_y[0, 3], first_y[3, 0] = -1j/np.sqrt(2), 1j/np.sqrt(2)
        second_y[0, 1], second_y[1, 0] = -1j/np.sqrt(2), 1j/np.sqrt(2)
        rng, detected = np.random.default_rng(207), 0
        for w in (.01, .1, .25, .5):
            cases = [(w, np.sqrt(w*(1-w)), 0.)]
            for _ in range(4):
                joint = rng.uniform(0., w)
                c = np.sqrt((1-2*w+joint)*joint)*rng.uniform(0., 1)*np.exp(1j*rng.uniform(0., 2*np.pi))
                d = (w-joint)*rng.uniform(0., 1)*np.exp(1j*rng.uniform(0., 2*np.pi))
                cases.append((joint, c, d))
            for joint, c, d in cases:
                density = fixed_marginal_xstate(cutoff, w, joint, c, d)
                transverse = np.array([[np.trace(np.kron(a, b) @ density).real
                                        for b in (second_x, second_y)] for a in (first_x, first_y)])
                nuclear_norm = np.linalg.svd(transverse, compute_uv=False).sum()
                self.assertAlmostEqual(nuclear_norm, 2*max(abs(c), abs(d)), places=12)
                if analytic_harmonic(c, d)["amplitude"] > witness_bounds(w)["separable_upper_bound"]+1e-12:
                    detected += 1
                    self.assertGreater(nuclear_norm, 2*w*(1-w))
        self.assertGreaterEqual(detected, 4)


if __name__ == "__main__":
    unittest.main()
