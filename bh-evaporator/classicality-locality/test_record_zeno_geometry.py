"""Checks of the unitary origin and effective-rate calculation."""
import unittest

import numpy as np
from scipy.linalg import expm

from record_zeno_geometry import (
    collision_overlap, collision_records, dense_hamiltonian, dephasing_rates,
    effective_generator, liouvillian, readout_vectors, record_time,
)


class RecordZenoTests(unittest.TestCase):
    def test_generator_against_commutators(self):
        n = 4
        h = dense_hamiltonian(n, "signed")
        a = readout_vectors(n, "line")
        rng = np.random.default_rng(32)
        v = rng.normal(size=n) + 1j * rng.normal(size=n)
        v /= np.linalg.norm(v)
        rho = np.outer(v, v.conj())
        observable = np.diag(a[:, 0])
        comm = observable @ rho - rho @ observable
        expected = -1j * (h @ rho - rho @ h) - 3 * (observable @ comm - comm @ observable)
        actual = (liouvillian(h, dephasing_rates(a, 3)) @ rho.ravel(order="F")).reshape((n, n), order="F")
        np.testing.assert_allclose(actual, expected, atol=1e-13)

    def test_collision_is_unitary_and_has_stated_overlap(self):
        a = readout_vectors(3, "line")
        gamma, dt = 2.0, 0.003
        y = np.array([[0, -1j], [1j, 0]])
        writer = expm(-1j * np.sqrt(2 * gamma * dt) * np.kron(np.diag(a[:, 0]), y))
        np.testing.assert_allclose(writer.conj().T @ writer, np.eye(6), atol=1e-14)
        records = collision_records(a, gamma, dt)
        for state in range(3):
            initial = np.zeros(6)
            initial[2 * state] = 1
            expected = np.zeros((3, 2))
            expected[state] = records[state]
            np.testing.assert_allclose(writer @ initial, expected.ravel(), atol=1e-14)
        for geometry in ("line", "equidistant"):
            a = readout_vectors(3, geometry)
            records = collision_records(a, gamma, dt)
            np.testing.assert_allclose(records @ records.T, collision_overlap(a, gamma, dt), atol=1e-14)

    def test_collision_limit_matches_continuous_generator(self):
        n, gamma = 3, 2.0
        a, h = readout_vectors(n, "line"), dense_hamiltonian(n, "signed")
        rho = np.ones((n, n), dtype=complex) / n
        exact_derivative = (liouvillian(h, dephasing_rates(a, gamma)) @ rho.ravel(order="F")).reshape((n, n), order="F")
        errors = []
        for dt in (1e-4, 5e-5):
            u = expm(-1j * dt * h)
            evolved = (u @ rho @ u.conj().T) * collision_overlap(a, gamma, dt)
            errors.append(np.linalg.norm((evolved - rho) / dt - exact_derivative))
        self.assertLess(errors[1], 0.51 * errors[0])

    def test_record_time_and_fixed_label_overlap(self):
        rate, fragments, error = 3.0, 2, 0.05
        time = record_time(rate, fragments, error)
        distance = np.sqrt(1 - np.exp(-2 * rate * time / fragments))
        self.assertAlmostEqual((1 - distance) / 2, error)
        a = np.array([[0.0], [1.0]])
        time, gamma = 0.3, 2.0
        exact_overlap = np.exp(-gamma * time)
        errors = []
        for steps in (1000, 2000):
            overlap = collision_overlap(a, gamma, time / steps)[0, 1]**steps
            errors.append(abs(overlap - exact_overlap))
        self.assertLess(errors[1], 0.51 * errors[0])

    def test_two_level_rate_from_coherence_elimination(self):
        j, gamma, detuning = 0.7, 5.0, 1.3
        h = np.array([[0, j], [j, detuning]])
        rates = dephasing_rates(np.array([[0.0], [1.0]]), gamma)
        classical = effective_generator(h, rates)
        # Independent Schur complement of the population/coherence blocks.
        full = liouvillian(h, rates)
        p, q = [0, 3], [1, 2]
        schur = full[np.ix_(p, p)] - full[np.ix_(p, q)] @ np.linalg.solve(full[np.ix_(q, q)], full[np.ix_(q, p)])
        np.testing.assert_allclose(classical, schur.real, atol=1e-13)
        self.assertAlmostEqual(classical[1, 0], 2 * j**2 * gamma / (gamma**2 + detuning**2))

    def test_strong_monitoring_population_convergence(self):
        n = 4
        h, a = dense_hamiltonian(n, "uniform"), readout_vectors(n, "line")
        initial = np.zeros((n, n))
        initial[0, 0] = 1
        errors = []
        for gamma in (4.0, 16.0):
            rates = dephasing_rates(a, gamma)
            rho = (expm(gamma * liouvillian(h, rates)) @ initial.ravel(order="F")).reshape((n, n), order="F")
            population = expm(gamma * effective_generator(h, rates))[:, 0]
            errors.append(np.abs(np.diag(rho).real - population).sum() / 2)
        self.assertLess(errors[1], errors[0] / 8)

    def test_rate_ratios_gamma_scaling_and_permutation_covariance(self):
        n = 5
        h, a = dense_hamiltonian(n, "uniform"), readout_vectors(n, "line")
        w = effective_generator(h, dephasing_rates(a, 8))
        stronger = effective_generator(h, dephasing_rates(a, 32))
        np.testing.assert_allclose(w, 4 * stronger)
        self.assertAlmostEqual(w[4, 0] / w[1, 0], 1 / 16)
        permutation = [2, 4, 0, 3, 1]
        permuted = effective_generator(h[np.ix_(permutation, permutation)], dephasing_rates(a[permutation], 8))
        np.testing.assert_allclose(permuted, w[np.ix_(permutation, permutation)])

    def test_equidistant_control_and_degenerate_guard(self):
        n = 5
        w = effective_generator(dense_hamiltonian(n, "uniform"), dephasing_rates(readout_vectors(n, "equidistant"), 8))
        self.assertLess(np.ptp(w[~np.eye(n, dtype=bool)]), 1e-14)
        with self.assertRaises(ValueError):
            effective_generator(np.ones((2, 2)), np.zeros((2, 2)))

    def test_hamiltonian_can_cancel_readout_distance_bias(self):
        a = readout_vectors(5, "line")
        h = np.abs(a - a.T)
        h /= np.abs(h).sum(axis=1).max()
        w = effective_generator(h, dephasing_rates(a, 16))
        offdiagonal = ~np.eye(5, dtype=bool)
        self.assertLess(np.ptp(w[offdiagonal]), 1e-14)


if __name__ == "__main__":
    unittest.main()
