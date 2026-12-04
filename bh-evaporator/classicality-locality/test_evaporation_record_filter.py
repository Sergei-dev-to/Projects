import unittest

import numpy as np
from numpy.testing import assert_allclose

from evaporation_record_filter import (
    count_filter_coefficients, diagonal_outcomes, emission_unitary,
    evaporation_variance, gaussian_observation_step, jump_operators,
    quantum_outcomes, stationary_variance, variance_derivative,
    prior_variance_rate, thermal_filter_coefficients, thermal_split_distribution,
    scale_free_thermal_coefficients,
)


class EvaporationRecordFilterTests(unittest.TestCase):
    def setUp(self):
        rng = np.random.default_rng(37)
        self.rates = rng.uniform(.1, .9, (9, 3))
        self.rates[np.arange(9)[:, None] < np.arange(1, 4)] = 0
        self.step = .1
        self.operators = jump_operators(self.rates, self.step)

    def test_isometry_and_energy_preserving_unitary_completion(self):
        v = np.vstack(self.operators)
        u = emission_unitary(self.operators)
        energy = np.tile(np.arange(9), 4)+np.repeat(np.arange(4), 9)
        assert_allclose(v.T @ v, np.eye(9), atol=1e-13)
        assert_allclose(u.T @ u, np.eye(36), atol=1e-13)
        assert_allclose(u[:, :9], v, atol=1e-13)
        assert_allclose((energy[:, None]-energy[None, :])*u, 0, atol=1e-13)

    def test_coherent_input_and_independent_diagonal_filter(self):
        state = np.zeros(9, complex)
        state[5], state[8] = 1/np.sqrt(2), 1j/np.sqrt(2)
        rho = np.outer(state, state.conj())
        for efficiency in (0, .2, 1):
            outputs = quantum_outcomes(rho, self.operators, efficiency)
            classical = diagonal_outcomes(abs(state)**2, self.rates, self.step, efficiency)
            assert_allclose([output.diagonal().real for output in outputs], classical, atol=1e-13)
            assert_allclose(sum(np.trace(output) for output in outputs), 1, atol=1e-13)
        self.assertGreater(abs(outputs[1][4, 7]), .001)
        # A known photon energy leaves a pure conditional superposition.
        conditioned = outputs[1]/np.trace(outputs[1])
        assert_allclose(np.trace(conditioned @ conditioned), 1, atol=1e-13)

    def test_observer_efficiency_does_not_change_average_channel(self):
        state = np.ones(9)/3
        rho = np.outer(state, state)
        reference = sum(k @ rho @ k.T for k in self.operators)
        for efficiency in (0, .1, .7, 1):
            assert_allclose(sum(quantum_outcomes(rho, self.operators, efficiency)), reference, atol=1e-13)
        # Independently trace the emitted ancilla of the pure isometric output.
        output = (np.vstack(self.operators) @ state).reshape(4, 9)
        assert_allclose(output.T @ output, reference, atol=1e-13)

    def test_correlated_gaussian_update_converges_to_riccati(self):
        energy = np.array([.3, .7, 1.2])
        rates = np.array([.7, .3, .1])
        derivatives = np.array([.2, -.1, -.4])
        k, noise, information = count_filter_coefficients(energy, rates, derivatives)
        self.assertGreaterEqual(information, k*k/noise)
        for f in (0, .17, 1):
            target = variance_derivative(.8, k, noise, information, f)
            errors = []
            for step in (1e-3, 1e-4):
                actual = (gaussian_observation_step(.8, energy, rates, derivatives, f, step)-.8)/step
                errors.append(abs(actual-target))
            self.assertLess(errors[1], errors[0]/8)
            self.assertLess(errors[1], 2e-4)

    def test_full_observation_tracks_known_initial_energy_exactly(self):
        energy = np.array([.3, .7, 1.2])
        rates = np.array([.7, .3, .1])
        derivatives = np.array([.2, -.1, -.4])
        self.assertAlmostEqual(gaussian_observation_step(0, energy, rates, derivatives, 1, .01), 0)
        assert_allclose(evaporation_variance([1, .8, .3], 0, 6, 24, 8, 1), 0)
        prior = np.eye(9)[8]
        for outcome in diagonal_outcomes(prior, self.rates, self.step, 1):
            self.assertLessEqual(np.count_nonzero(outcome), 1)

    def test_unobserved_amplification_and_observed_fixed_point(self):
        ratios = np.array([1, .8, .5, .2])
        actual = evaporation_variance(ratios, .3, 6, 24, 8, 0)
        reference = (.3+24/(4*6))*ratios**-4-24/(4*6)
        assert_allclose(actual, reference, rtol=3e-10)
        for f in (.01, .2, 1):
            stationary = stationary_variance(12, 24, 8, f)
            self.assertAlmostEqual(variance_derivative(stationary, 12, 24, 8, f), 0, places=9)
            assert_allclose(evaporation_variance(ratios, stationary, 6, 24, 8, f), stationary,
                            rtol=1e-10, atol=1e-12)

    def test_invalid_energy_and_probability_rejected(self):
        rates = self.rates.copy()
        rates[0, 0] = 1
        with self.assertRaises(ValueError):
            jump_operators(rates, self.step)
        with self.assertRaises(ValueError):
            jump_operators(self.rates, 10)

    def test_exact_prior_filter_approaches_gaussian_mass_limit(self):
        from numpy.polynomial.hermite import hermgauss
        from numpy.polynomial.legendre import leggauss
        nodes, weights = hermgauss(64)
        prior = weights/np.sqrt(np.pi)
        z, dz = leggauss(160)
        z, dz = 18*(z+1), 18*dz
        variance, f = .8, .17
        target = variance_derivative(variance, 12, 24, 8, f)
        errors = []
        for mass in (20, 40, 80):
            masses = mass+np.sqrt(2*variance)*nodes
            energies = z/mass
            argument = masses[:, None]*energies
            table = argument**2*np.exp(-argument)*dz/mass
            actual = prior_variance_rate(masses, prior, energies, table, f)*mass**3
            errors.append(abs(actual-target))
        self.assertLess(errors[2], errors[1]/3)
        self.assertLess(errors[1], errors[0]/3)
        self.assertLess(errors[2]/abs(target), .002)

    def test_thermal_loss_moments_and_conditional_recoil(self):
        n, f = 4., .17
        joint, tail = thermal_split_distribution(n, f, 200)
        self.assertLess(tail, 1e-18)
        total = np.arange(len(joint))[:, None]
        seen = np.arange(len(joint))[None, :]
        assert_allclose(np.sum(joint*total), n, atol=1e-12)
        assert_allclose(np.sum(joint*seen), f*n, atol=1e-12)
        assert_allclose(np.sum(joint*(total-n)**2), n*(1+n), atol=1e-11)
        assert_allclose(np.sum(joint*(seen-f*n)**2), f*n*(1+f*n), atol=1e-11)
        assert_allclose(np.sum(joint*(total-n)*(seen-f*n)), f*n*(1+n), atol=1e-11)
        observed_probability = joint.sum(axis=0)
        first = (joint*total).sum(axis=0)
        second = (joint*total**2).sum(axis=0)
        valid = observed_probability > 1e-30
        conditional_variance = np.sum(second[valid]-first[valid]**2/observed_probability[valid])
        assert_allclose(conditional_variance, (1-f)*n*(1+n)/(1+f*n), atol=1e-11)

    def test_thermal_coefficients_against_unsimplified_covariance(self):
        omega = np.array([.3, .7, 1.2])
        modes = np.array([.7, .3, .1])
        n, dn = np.array([4., .3, .1]), np.array([.2, -.1, -.4])
        v = .8
        k = -np.sum(modes*omega*dn)
        q = np.sum(modes*omega**2*n*(1+n))
        for f in (0, .17, 1):
            a, b, c = thermal_filter_coefficients(omega, modes, n, dn, f)
            reference = 2*k*v+q-np.sum(modes*f*(v*dn-omega*n*(1+n))**2/(n*(1+f*n)))
            assert_allclose(-a*v*v+2*b*v+c, reference, atol=1e-13)
            if f == 1:
                assert_allclose([b, c], 0, atol=1e-13)

    def test_thermal_fisher_information_from_count_probabilities(self):
        n, dn, f = 4., -.7, .17
        values = np.arange(300)
        mean = f*n
        probabilities = mean**values/(1+mean)**(values+1)
        score = f*dn*(values-mean)/(mean*(1+mean))
        information = np.dot(probabilities, score**2)
        a, _, _ = thermal_filter_coefficients([1.], [1.], [n], [dn], f)
        assert_allclose(a, information, atol=1e-13)

    def test_scale_free_thermal_drift_identity_and_mass_scaling(self):
        from numpy.polynomial.legendre import leggauss
        nodes, weights = leggauss(220)
        z, weights = 22*(nodes+1), 22*weights
        # A bounded transmission profile, not a calculated Schwarzschild greybody factor.
        occupation = z**2/(1+z**2)*np.exp(-z)/(-np.expm1(-z))
        derivative = occupation*(2/(z*(1+z**2))-1/(-np.expm1(-z)))
        self.assertTrue(np.any(derivative > 0) and np.any(derivative < 0))
        kappa = 8*np.pi
        for f in (.01, .2, .8):
            first = np.array(scale_free_thermal_coefficients(z, weights, occupation, derivative, 10, f))
            second = np.array(scale_free_thermal_coefficients(z, weights, occupation, derivative, 20, f))
            assert_allclose(first, 8*second, atol=1e-15)
            positive_drift = (1-f)/(np.pi*kappa**2*f)*np.dot(weights, z*np.log1p(f*occupation))
            assert_allclose(first[1]*10**3, positive_drift, rtol=1e-11)
            self.assertGreater(first[1], 0)

    def test_exact_thermal_bayes_update_approaches_tracking_equation(self):
        from numpy.polynomial.hermite import hermgauss
        from scipy.stats import binom
        nodes, weights = hermgauss(64)
        variance, f, z = .8, .17, 1.
        offsets = np.sqrt(2*variance)*nodes
        prior = weights/np.sqrt(np.pi)
        counts = np.arange(180)
        splitter = binom.pmf(counts[None, :], counts[:, None], f)
        occupation = 1/np.expm1(z)
        dn = -z*occupation*(1+occupation)
        a, b, c = thermal_filter_coefficients([z], [1.], [occupation], [dn], f)
        target = -a*variance**2+2*b*variance+c
        errors = []
        for mass in (20, 40, 80, 160, 320):
            omega = z/mass
            n = 1/np.expm1((mass+offsets)*omega)
            probability = prior[:, None]*(n[:, None]/(1+n[:, None]))**counts/(1+n[:, None])
            assert_allclose(probability.sum(), 1, atol=1e-13)
            residual = offsets[:, None]-omega*counts
            seen_probability = probability.sum(axis=0) @ splitter
            seen_first = (probability*residual).sum(axis=0) @ splitter
            valid = seen_probability > 1e-30
            posterior_variance = np.sum(probability*residual**2)-np.sum(
                seen_first[valid]**2/seen_probability[valid])
            errors.append(abs((posterior_variance-variance)*mass**2-target))
        for previous, current in zip(errors, errors[1:]):
            self.assertLess(current, previous/3)
        self.assertLess(errors[-1], 1e-4)


if __name__ == "__main__":
    unittest.main()
