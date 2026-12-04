import unittest

import numpy as np
from scipy.linalg import expm

from syk_projected_parity import (finite_product_joint, paired_hamiltonian,
                                  parity_record_joint, record_metrics, tfd_state)
from syk_thermal_records import majorana_product


def matrix(number, indices):
    rows, values = majorana_product(number, indices)
    result = np.zeros((len(rows), len(rows)), complex)
    result[rows, np.arange(len(rows))] = values
    return result


class ProjectedParityTests(unittest.TestCase):
    def test_pair_conventions_and_anticommutation(self):
        number = 4
        identity = np.eye(2**number)
        chi = [matrix(2*number, (2*j,)) for j in range(number)]
        eta = [-matrix(2*number, (2*j+1,)) for j in range(number)]
        for j in range(number):
            z = 1-2*((np.arange(2**number) >> (number-1-j)) & 1)
            np.testing.assert_allclose(2j*chi[j] @ eta[j], np.diag(z), atol=1e-14)
            for k in range(number):
                np.testing.assert_allclose(chi[j] @ chi[k]+chi[k] @ chi[j],
                                           identity if j == k else 0, atol=1e-14)
                np.testing.assert_allclose(chi[j] @ eta[k]+eta[k] @ chi[j], 0, atol=1e-14)

    def test_thermal_normalization_and_dense_evolution(self):
        paired, physical = paired_hamiltonian(6, 3)
        state, norm = tfd_state(paired, 1.7, 0.6)
        expected = expm((-1.7/2-0.6j)*paired.toarray())[:, 0]
        np.testing.assert_allclose(state, expected/np.linalg.norm(expected), atol=1e-13)
        self.assertAlmostEqual(norm, np.exp(-1.7*np.linalg.eigvalsh(physical)).mean(), places=12)
        np.testing.assert_allclose(paired.toarray(), paired.toarray().conj().T, atol=1e-14)

    def test_full_transcript_parity_exact(self):
        paired, _ = paired_hamiltonian(8, 1)
        state, _ = tfd_state(paired, 2, 3)
        full = parity_record_joint(state, (0, 1), range(2, 8))
        self.assertEqual(record_metrics(full)["error"], 0)
        self.assertGreater(record_metrics(full)["prior_error"], 0.01)
        for record in range(full.shape[1]):
            self.assertEqual(full[1-record.bit_count() % 2, record], 0)

    def test_coherent_record_trace(self):
        paired, _ = paired_hamiltonian(4)
        state, _ = tfd_state(paired, 2, 1)
        joint = parity_record_joint(state, (0,), (2, 3))
        # Explicit isometry records the last two pair occupations.
        v = np.zeros((64, 16))
        v[4*np.arange(16)+(np.arange(16) & 3), np.arange(16)] = 1
        evolved = (v @ state).reshape(16, 4)
        expected = np.zeros((2, 4))
        for basis in range(16):
            expected[(basis >> 3) & 1] += abs(evolved[basis])**2
        np.testing.assert_allclose(joint, expected, atol=1e-14)

    def test_fixed_fragment_product_limit(self):
        for polarization in (-0.7, 0, 0.4, 1):
            for target_size in (1, 2, 3):
                metrics = record_metrics(finite_product_joint(6, polarization,
                                         range(target_size), range(3, 6)))
                self.assertAlmostEqual(metrics["gain"], 0, places=13)
                self.assertAlmostEqual(metrics["mutual_information_bits"], 0, places=13)
                self.assertAlmostEqual(metrics["error"], (1-abs(polarization)**target_size)/2, places=13)

    def test_replica_sign_is_not_a_state(self):
        g = 0.37
        rho = np.diag(np.kron([(1+g)/2, (1-g)/2], [(1+g)/2, (1-g)/2]))
        parity = np.diag([1, -1, -1, 1])
        signed = rho @ parity
        self.assertLess(np.linalg.eigvalsh(signed).min(), -0.2)
        for sign in (-1, 1):
            projected = rho+sign*signed
            self.assertGreaterEqual(np.linalg.eigvalsh(projected).min(), 0)

    def test_no_cross_party_even_response_without_coupling(self):
        number = 6
        paired, _ = paired_hamiltonian(number, 2)
        h = paired.toarray()
        source = 1j*matrix(2*number, (0, 2))
        receiver = 1j*matrix(2*number, (1, 3))
        np.testing.assert_allclose(h @ receiver-receiver @ h, 0, atol=1e-14)
        u = expm(-1j*h*2)
        evolved_source = u.conj().T @ source @ u
        np.testing.assert_allclose(evolved_source @ receiver-receiver @ evolved_source, 0, atol=1e-13)


if __name__ == "__main__":
    unittest.main()
