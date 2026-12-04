import unittest

import numpy as np

from syk_thermal_records import (energy_fisher, fragment, hamiltonian, helstrom_error,
                                 majorana_product, quantum_fisher, thermal_state)


class ThermalRecordsTests(unittest.TestCase):
    def test_clifford_algebra(self):
        matrices = []
        for i in range(8):
            rows, amplitudes = majorana_product(8, (i,))
            matrix = np.zeros((16, 16), complex)
            matrix[rows, np.arange(16)] = amplitudes
            matrices.append(matrix)
        for i, a in enumerate(matrices):
            for j, b in enumerate(matrices):
                np.testing.assert_allclose(a @ b + b @ a, np.eye(16)*(i == j), atol=1e-14)
        rows, amplitudes = majorana_product(8, (0, 2, 5, 7))
        product = np.zeros((16, 16), complex)
        product[rows, np.arange(16)] = amplitudes
        np.testing.assert_allclose(product, matrices[0] @ matrices[2] @ matrices[5] @ matrices[7])

    def test_high_temperature_exact_identity(self):
        h, terms = hamiltonian(12, 3)
        np.testing.assert_allclose(h, h.conj().T)
        values, vectors = np.linalg.eigh(h)
        rho, derivative, global_qfi = thermal_state(values, vectors, 0)
        for n in (2, 4, 8, 12):
            expected = sum(c*c/16 for inds, c in terms if max(inds) < n)
            local = fragment(rho, n)
            slope = fragment(derivative, n)
            self.assertAlmostEqual(quantum_fisher(local, slope), expected, places=12)
            self.assertAlmostEqual(energy_fisher(local, slope, fragment(h, n)), expected, places=12)
        self.assertAlmostEqual(global_qfi, np.trace(h @ h).real / len(h), places=12)

    def test_derivative_and_information_order(self):
        h, _ = hamiltonian(12, 4)
        values, vectors = np.linalg.eigh(h)
        beta = 4.0
        rho, derivative, global_qfi = thermal_state(values, vectors, beta)
        plus, _, _ = thermal_state(values, vectors, beta+1e-5)
        minus, _, _ = thermal_state(values, vectors, beta-1e-5)
        np.testing.assert_allclose(derivative, (plus-minus)/2e-5, atol=1e-10)
        previous = 0
        for n in range(2, 13, 2):
            local, slope = fragment(rho, n), fragment(derivative, n)
            qfi = quantum_fisher(local, slope)
            cfi = energy_fisher(local, slope, fragment(h, n))
            self.assertLessEqual(cfi, qfi+1e-12)
            self.assertLessEqual(previous, qfi+1e-12)
            previous = qfi
        self.assertAlmostEqual(previous, global_qfi, places=12)

    def test_degenerate_energy_does_not_resolve_hidden_basis(self):
        rho = np.eye(2)/2
        derivative = np.diag([0.2, -0.2])
        self.assertEqual(energy_fisher(rho, derivative, np.zeros((2, 2))), 0)
        self.assertAlmostEqual(quantum_fisher(rho, derivative), 0.16)
        self.assertEqual(helstrom_error(np.diag([1, 0]), np.diag([0, 1])), 0)
        self.assertEqual(helstrom_error(rho, rho), 0.5)


if __name__ == "__main__":
    unittest.main()
