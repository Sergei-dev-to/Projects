import itertools
import unittest

import numpy as np
from scipy.stats import binom

from public_locality_stability import (
    absolute_rate_error_bound, binary_trials_error, classical_probability,
    coupling_budget, exact_state, gamma_for_tolerance, intervention_case,
    intervention_rate_bound, rate_ratio, run_scan, typical_rate_distortion,
)
from record_zeno_geometry import liouvillian


class PublicLocalityTests(unittest.TestCase):
    def test_rate_from_schur_complement(self):
        for detuning in (0, 1, 16, 64):
            gamma, hopping = 8, 0.7
            h = np.array([[detuning / 2, hopping], [hopping, -detuning / 2]])
            full = liouvillian(h, np.array([[0, gamma], [gamma, 0]]))
            p, q = [0, 3], [1, 2]
            slow = full[np.ix_(p, p)] - full[np.ix_(p, q)] @ np.linalg.solve(
                full[np.ix_(q, q)], full[np.ix_(q, p)])
            rate = 2 * hopping**2 * gamma / (gamma**2 + detuning**2)
            np.testing.assert_allclose(slow, rate * np.array([[-1, 1], [1, -1]]), atol=1e-14)

    def test_spectator_sector_reduction(self):
        z, x = np.diag([1, -1]), np.array([[0, 1], [1, 0]])
        couplings, delta, gamma = [0.4, -0.7, 1.1], 0.3, 8
        configurations = list(itertools.product((1, -1), repeat=3))
        field = np.diag([delta + np.dot(couplings, s) for s in configurations])
        h = np.kron(x, np.eye(8)) + np.kron(z / 2, field)
        monitoring_z = np.kron(z, np.eye(8))
        rho = np.array([[0.6, 0.1 + 0.2j], [0.1 - 0.2j, 0.4]])
        for index, signs in enumerate(configurations):
            spectator = np.zeros((8, 8))
            spectator[index, index] = 1
            full_rho = np.kron(rho, spectator)
            derivative = (-1j * (h @ full_rho - full_rho @ h)
                          + gamma / 2 * (monitoring_z @ full_rho @ monitoring_z - full_rho))
            target_h = x + z / 2 * (delta + np.dot(couplings, signs))
            target_derivative = (-1j * (target_h @ rho - rho @ target_h)
                                 + gamma / 2 * (z @ rho @ z - rho))
            np.testing.assert_allclose(derivative, np.kron(target_derivative, spectator), atol=1e-14)

    def test_exact_states_are_physical(self):
        for detuning in (0, 1, 16, 64):
            for time in (0, 0.1, 4):
                rho = exact_state(detuning, 16, time)
                np.testing.assert_allclose(rho, rho.conj().T, atol=1e-13)
                self.assertAlmostEqual(np.trace(rho).real, 1, places=12)
                self.assertGreaterEqual(np.linalg.eigvalsh(rho).min(), -1e-13)

    def test_kinetic_limit_convergence(self):
        errors = []
        for gamma in (8, 16, 32):
            case = intervention_case(0, gamma / 2, gamma)
            errors.append(case['max_probability_approximation_error'])
        self.assertLess(errors[1], errors[0] / 3)
        self.assertLess(errors[2], errors[1] / 3)

    def test_blind_sign_control_and_nonzero_leak(self):
        for detuning in (1, 8, 64):
            self.assertLess(intervention_case(-detuning, detuning, 16)['exact_public_probability_gap'], 1e-12)
            self.assertGreater(intervention_case(0, detuning, 16)['exact_public_probability_gap'], 1e-5)
        self.assertAlmostEqual(exact_state(8, 16, 4, hopping=0)[1, 1].real, 0)

    def test_common_energy_shift_is_exactly_invisible(self):
        h = np.array([[0.3, 1], [1, -0.3]])
        for gamma in (0, 16):
            rates = np.array([[0, gamma], [gamma, 0]])
            np.testing.assert_allclose(liouvillian(h, rates), liouvillian(h + 7 * np.eye(2), rates), atol=1e-14)

    def test_uniform_rate_bound(self):
        couplings, gamma = np.array([0.1, -0.4, 0.8, 1.2, -0.3]), 7
        detunings = np.array(list(itertools.product((1, -1), repeat=5))) @ couplings
        for delta in (0, 0.8, -0.2):
            actual = np.max(1 - rate_ratio(delta + detunings, gamma))
            self.assertAlmostEqual(actual, absolute_rate_error_bound(couplings, gamma, delta))
        tolerance = 0.01
        required = gamma_for_tolerance(np.abs(couplings).sum(), tolerance)
        self.assertAlmostEqual(absolute_rate_error_bound(couplings, required), tolerance)

    def test_intervention_and_terminal_bounds(self):
        rng = np.random.default_rng(20260906)
        for _ in range(100):
            changed = rng.normal(size=5)
            detuning, gamma, u = rng.normal() * 10, 8, 0.5
            after = detuning + 2 * changed.sum()
            gap = abs(rate_ratio(detuning, gamma) - rate_ratio(after, gamma))
            self.assertLessEqual(gap, intervention_rate_bound(changed, gamma) + 1e-14)
            probability_gap = abs(classical_probability(detuning, gamma, u)
                                  - classical_probability(after, gamma, u))
            self.assertLessEqual(probability_gap, u * gap + 1e-14)

    def test_normalizations_and_typical_average(self):
        for count in (4, 16, 64):
            self.assertAlmostEqual(coupling_budget(count, 1)['l1'], 1)
            self.assertAlmostEqual(coupling_budget(count, 0.5)['l2'], 1)
        for exponent in (0, 0.5, 1):
            per_spin = coupling_budget(4, exponent)['per_spin']
            detunings = np.array(list(itertools.product((1, -1), repeat=4))).sum(axis=1) * per_spin
            self.assertAlmostEqual(typical_rate_distortion(4, exponent, 8), np.mean(1 - rate_ratio(detunings, 8)))

    def test_trial_discrimination_against_direct_sum(self):
        for low, high in ((0.2, 0.7), (0.334, 0.333), (0, 0.4), (0.4, 1), (0.5, 0.5), (0, 1)):
            for trials in (1, 5, 20, 100):
                counts = np.arange(trials + 1)
                direct = 0.5 * np.minimum(binom.pmf(counts, trials, low), binom.pmf(counts, trials, high)).sum()
                self.assertAlmostEqual(binary_trials_error(low, high, trials), direct, places=13)
                self.assertEqual(binary_trials_error(low, high, trials), binary_trials_error(high, low, trials))

    def test_invalid_inputs(self):
        for function, args in (
            (rate_ratio, (0, 0)), (absolute_rate_error_bound, ([1], 0)),
            (intervention_rate_bound, ([1], -1)), (gamma_for_tolerance, (1, 1)),
            (coupling_budget, (3, 1)), (classical_probability, (0, 1, -1)),
            (binary_trials_error, (0.2, 0.4, 0)), (binary_trials_error, (-0.2, 0.4, 10)),
        ):
            with self.assertRaises(ValueError):
                function(*args)

    def test_scan_invariants(self):
        data = run_scan()
        self.assertEqual(len(data['cases']), 72)
        for row in data['cases']:
            self.assertLess(row['global_sign_blind_control']['exact_public_probability_gap'], 1e-10)
            for key in ('single_flip_from_balanced', 'half_block_to_aligned'):
                case = row[key]
                self.assertLessEqual(case['effective_public_probability_gap'], case['effective_terminal_gap_bound'] + 1e-14)
                gap_error = abs(case['exact_public_probability_gap'] - case['effective_public_probability_gap'])
                self.assertLessEqual(gap_error, 2 * case['max_probability_approximation_error'] + 1e-14)
        for row in data['repeated_terminal_records']:
            errors = list(row['equal_prior_decision_errors'].values())
            self.assertTrue(all(a >= b for a, b in zip(errors, errors[1:])))


if __name__ == '__main__':
    unittest.main()
