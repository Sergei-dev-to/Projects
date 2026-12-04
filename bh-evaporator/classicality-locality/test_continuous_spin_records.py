import unittest

import numpy as np
from numpy.testing import assert_allclose
from scipy.linalg import expm
from scipy.special import roots_hermitenorm

from continuous_spin_records import (
    cat_certificate, cat_output_overlap, effect_spectrum_summary,
    isotropic_effect_quantile, output_overlap, record_certificate,
)
from instrument_radial_measure import radial_cdf
from spin_record_rigidity import coherent_state, spin_matrices


def gaussian_meter(operator, dt, order=48):
    """Independent quadrature of the exact von Neumann Gaussian-meter pulse."""
    nodes, weights = roots_hermitenorm(order)
    values, vectors = np.linalg.eigh(operator)
    ratios = np.exp(np.sqrt(dt)*nodes[:, None]*values-dt*values**2)
    kraus = np.einsum("im,zm,jm->zij", vectors, ratios, vectors.conj())
    return nodes, weights/np.sqrt(2*np.pi), kraus


class ContinuousSpinRecordsTests(unittest.TestCase):
    def test_gaussian_meter_completeness_and_coherent_contraction(self):
        n = np.array([.3, -.4, np.sqrt(.75)])
        j, dt = 2, .037
        for a, component, rate in zip(spin_matrices(j), n, [.8, 1, 1.2]):
            operator, amplitude = np.sqrt(rate)*a, np.sqrt(rate)*j*component
            nodes, weights, kraus = gaussian_meter(operator, dt)
            assert_allclose(sum(w*k.conj().T@k for w, k in zip(weights, kraus)),
                            np.eye(5), atol=3e-14)
            reference = np.exp(np.sqrt(dt)*nodes*amplitude-dt*amplitude**2)
            contracted = np.einsum("z,z,zij->ij", weights, reference, kraus)
            delta = operator-amplitude*np.eye(5)
            assert_allclose(contracted, expm(-dt*delta@delta/2), atol=3e-14)

    def test_finite_pulse_convergence_to_joint_overlap(self):
        j, tau, rates = 2, .31, [.8, 1, 1.2]
        n = np.array([.3, -.4, np.sqrt(.75)])
        source = coherent_state(j, n)
        target = output_overlap(j, tau, rates, n)
        errors = []
        for count in [4, 8, 16]:
            cycle = np.eye(5, dtype=complex)
            dt = tau/count
            for a, component, rate in zip(spin_matrices(j), n, rates):
                amplitude = np.sqrt(rate)*j*component
                nodes, weights, kraus = gaussian_meter(np.sqrt(rate)*a, dt)
                reference = np.exp(np.sqrt(dt)*nodes*amplitude-dt*amplitude**2)
                cycle = np.einsum("z,z,zij->ij", weights, reference, kraus)@cycle
            overlap = np.vdot(source, np.linalg.matrix_power(cycle, count)@source)
            errors.append(abs(overlap-target))
        self.assertLess(errors[1], .6*errors[0])
        self.assertLess(errors[2], .6*errors[1])

    def test_isotropic_exact_overlap_and_anisotropic_jensen_bound(self):
        n = np.array([.3, -.4, np.sqrt(.75)])
        for j in [.5, 1, 3, 8]:
            for tau in [.001, .03, .2]:
                assert_allclose(output_overlap(j, tau, [1, 1, 1], n),
                                np.exp(-j*tau/2), atol=3e-14)
                for rates in [[.8, 1, 1.2], [.2, 1, 3]]:
                    exact = output_overlap(j, tau, rates, n)**2
                    bound = record_certificate(j, tau, rates, 2, .3, n)
                    uniform = record_certificate(j, tau, rates, 2, .3)
                    self.assertGreaterEqual(exact+3e-14, bound["source_fidelity_lower_bound"])
                    self.assertGreaterEqual(bound["source_fidelity_lower_bound"]+3e-14,
                                            uniform["source_fidelity_lower_bound"])

    def test_actual_homodyne_characteristic_function(self):
        j, tau = 1, .02
        n = np.array([.3, -.4, np.sqrt(.75)])
        rates, wave = np.array([.8, 1, 1.2]), np.array([.7, -.4, 1.1])
        matrices = np.sqrt(rates)[:, None, None]*spin_matrices(j)
        identity = np.eye(3)
        generator = np.zeros((9, 9), dtype=complex)
        for a, k in zip(matrices, wave):
            generator += (np.kron(a.conj(), a)-.5*np.kron(identity, a@a)
                          -.5*np.kron((a@a).T, identity)
                          +1j*k*(np.kron(identity, a)+np.kron(a.T, identity)))
        generator -= np.dot(wave, wave)/2*np.eye(9)
        state = coherent_state(j, n)
        rho = np.outer(state, state.conj())
        exact = np.trace((expm(tau*generator)@rho.ravel(order="F")).reshape(3, 3, order="F"))
        errors = []
        for count in [4, 8, 16]:
            result, dt = rho.copy(), tau/count
            meters = [gaussian_meter(a, dt) for a in matrices]
            for _ in range(count):
                for (nodes, weights, kraus), k in zip(meters, wave):
                    result = sum(w*np.exp(1j*k*np.sqrt(dt)*z)*a@result@a.conj().T
                                 for w, z, a in zip(weights, nodes, kraus))
            errors.append(abs(np.trace(result)-exact))
        self.assertLess(errors[2], .3*errors[0])
        ideal = np.exp(2j*tau*j*np.dot(wave, np.sqrt(rates)*n)-tau*np.dot(wave, wave)/2)
        distance = record_certificate(j, tau, rates, 1, .3, n)["joint_trace_distance_upper_bound"]
        self.assertLessEqual(abs(exact-ideal), 2*distance)

    def test_effect_spectrum_and_born_quantiles(self):
        for j in [.5, 1, 8]:
            for a in [0, .0001, .2, 4]:
                probabilities = np.exp(-2*a*np.arange(round(2*j)+1))
                probabilities /= probabilities.sum()
                summary = effect_spectrum_summary(j, a)
                assert_allclose(summary["second_first_ratio"], probabilities[1]/probabilities[0])
                assert_allclose(summary["largest_eigenvalue"], probabilities[0])
                assert_allclose(summary["effective_rank"], 1/np.sum(probabilities**2))
        for j in [10, 1e4, 1e8]:
            tau = j**-1.5
            row = isotropic_effect_quantile(j, tau)
            assert_allclose(radial_cdf(row["radius"], tau, j), .95, atol=2e-10)

    def test_many_records_while_effect_far_from_rank_one(self):
        for j, count, failure in [(1e8, 100, .011), (1e12, 1000, .0011)]:
            tau = j**-1.5
            for rates in [[1, 1, 1], [.8, 1, 1.2]]:
                row = record_certificate(j, tau, rates, count, .3)
                self.assertLess(row["any_fragment_failure_upper_bound"], failure)
            effect = isotropic_effect_quantile(j, tau)
            self.assertGreater(effect["second_first_ratio"], .9995)
            self.assertLess(effect["largest_eigenvalue"], .0005)
            self.assertGreater(effect["effective_rank"], 4900)

    def test_parameter_and_no_signal_controls(self):
        row = record_certificate(100, 0, [1, 1, 1], 10, .3)
        self.assertEqual(row["any_fragment_failure_upper_bound"], 1)
        self.assertEqual(row["joint_trace_distance_upper_bound"], 0)
        for rates in [[0, 1, 1], [-1, 1, 1], [1, 1], [np.nan, 1, 1]]:
            with self.assertRaises(ValueError):
                record_certificate(100, .1, rates, 10, .3)
        with self.assertRaises(ValueError):
            record_certificate(100, .1, [1, 1, 1], 10, .3, [1, 1, 1])

    def test_coherent_superposition_not_just_a_classical_input_prior(self):
        n = np.array([.3, -.4, np.sqrt(.75)])
        for j in [.5, 1, 3]:
            for rates in [[1, 1, 1], [.8, 1, 1.2]]:
                tau = .013
                actual_overlap = cat_output_overlap(j, tau, rates, n)
                bounds = cat_certificate(j, tau, rates, 3, n)
                distance = np.sqrt(max(0, 1-abs(actual_overlap)**2))
                self.assertLessEqual(distance, bounds["joint_branch_state_trace_distance_upper_bound"]+1e-12)
                if rates == [1, 1, 1]:
                    assert_allclose(actual_overlap, np.exp(-j*tau/2), atol=2e-14)
                plus, minus = coherent_state(j, n), coherent_state(j, -n)
                cat = (plus+minus)/np.sqrt(2)
                rho = np.outer(cat, cat.conj())
                d = len(plus)
                generator = sum(rate*(np.kron(a.conj(), a)-.5*np.kron(np.eye(d), a@a)
                                     -.5*np.kron((a@a).T, np.eye(d)))
                                for rate, a in zip(rates, spin_matrices(j)))
                evolved = (expm(tau*generator)@rho.ravel(order="F")).reshape(d, d, order="F")
                mixture = (np.outer(plus, plus.conj())+np.outer(minus, minus.conj()))/2
                trace_distance = np.abs(np.linalg.eigvalsh(evolved-mixture)).sum()/2
                self.assertLessEqual(trace_distance, bounds["source_distance_from_equal_mixture_upper_bound"]+1e-12)
        large = cat_certificate(1e8, 1e-12, [.8, 1, 1.2], 100, n)
        self.assertLess(large["any_fragment_branch_failure_upper_bound"], .014)
        self.assertLess(large["source_fragment_distance_from_branch_mixture_upper_bound"], .014)


if __name__ == "__main__":
    unittest.main()
