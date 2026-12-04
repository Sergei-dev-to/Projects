import unittest

import numpy as np

from syk_thermal_records import (fragment, hamiltonian, majorana_product,
                                 quantum_fisher, thermal_state)
from thermal_overlap import even_noise_filter, mixed_overlap, triangle_variance
from thermal_weight_access import majorana_weights


class ThermalOverlapTests(unittest.TestCase):
    def setUp(self):
        self.h, _ = hamiltonian(8, 9)
        self.values, self.vectors = np.linalg.eigh(self.h)

    def state(self, beta):
        return thermal_state(self.values, self.vectors, beta)[0]

    def test_coefficient_channel_and_difference(self):
        first, second = self.state(2), self.state(7)
        difference = first-second
        weights = majorana_weights(difference)
        for z in (0, 0.1, 0.5, 1):
            channel_value = len(first)*np.trace(first @ even_noise_filter(second, z)).real
            self.assertAlmostEqual(mixed_overlap(first, second, z), channel_value, places=12)
            expanded = mixed_overlap(first, first, z) + mixed_overlap(second, second, z) - 2*mixed_overlap(first, second, z)
            self.assertAlmostEqual(expanded, weights @ z**np.arange(9), places=12)
        self.assertAlmostEqual(mixed_overlap(first, second, 0), 1)
        self.assertAlmostEqual(mixed_overlap(first, second, 1), len(first)*np.trace(first @ second).real)

    def test_square_root_temperature_and_normalization(self):
        beta = 3
        rho = self.state(beta)
        doubled = self.state(2*beta)
        values, vectors = np.linalg.eigh(doubled)
        root = (vectors*np.sqrt(values)) @ vectors.conj().T
        purity = np.trace(rho @ rho).real
        np.testing.assert_allclose(rho, np.sqrt(purity)*root, atol=1e-14)
        for z in (0, 0.3, 1):
            qs_normalized = mixed_overlap(root, root, z)/len(root)
            self.assertAlmostEqual(mixed_overlap(rho, rho, z), len(rho)*purity*qs_normalized, places=12)

    def test_parity_domain_and_isospectral_sign_flip(self):
        rows, amplitudes = majorana_product(8, (2,))
        psi = np.zeros_like(self.h)
        psi[rows, np.arange(16)] = amplitudes*np.sqrt(2)
        with self.assertRaises(ValueError):
            even_noise_filter(psi, 0.5)
        transformed = psi @ self.h @ psi
        np.testing.assert_allclose(np.linalg.eigvalsh(transformed), self.values, atol=1e-14)
        _, terms = hamiltonian(8, 9)
        reconstructed = np.zeros_like(self.h)
        for indices, coefficient in terms:
            rows, amplitudes = majorana_product(8, indices)
            reconstructed[rows, np.arange(16)] += coefficient*amplitudes*(-1 if 2 in indices else 1)
        np.testing.assert_allclose(transformed, reconstructed, atol=1e-14)

    def test_triangle_count_against_exact_gaussian_contractions(self):
        # At N=6 every disjoint pair of two-index sets forms one of three
        # unordered decompositions of each target four-index set.
        from itertools import combinations
        terms = list(combinations(range(6), 4))
        counts = {s: 0 for s in terms}
        for a, b in combinations(terms, 2):
            difference = tuple(sorted(set(a)^set(b)))
            if len(difference) == 4:
                counts[difference] += 1
        self.assertEqual(set(counts.values()), {3})
        variance = 6/(16*6**3)
        self.assertAlmostEqual(sum(counts.values())*variance**2, triangle_variance(6))
        self.assertAlmostEqual(triangle_variance(100000), 9/1024, delta=2e-6)

    def test_four_majorana_fragment_has_one_thermal_coefficient(self):
        rho, derivative, _ = thermal_state(self.values, self.vectors, 7)
        local, slope = fragment(rho, 4), fragment(derivative, 4)
        rows, amplitudes = majorana_product(4, (0, 1, 2, 3))
        gamma = np.zeros((4, 4), complex)
        gamma[rows, np.arange(4)] = -4*amplitudes
        coefficient = np.trace(local @ gamma).real
        response = np.trace(slope @ gamma).real
        np.testing.assert_allclose(local, (np.eye(4)+coefficient*gamma)/4, atol=1e-13)
        self.assertAlmostEqual(quantum_fisher(local, slope), response**2/(1-coefficient**2), places=12)


if __name__ == "__main__":
    unittest.main()
