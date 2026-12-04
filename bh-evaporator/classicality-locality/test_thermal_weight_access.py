import unittest

import numpy as np

from syk_thermal_records import fragment, hamiltonian, majorana_product, thermal_state
from thermal_weight_access import (majorana_pauli_indices, majorana_weights,
                                   mean_error_lower_bound, mean_fragment_square,
                                   pauli_coefficients, readable_fraction_upper_bound)


class WeightAccessTests(unittest.TestCase):
    def test_coefficients_against_direct_majoranas(self):
        rng = np.random.default_rng(2)
        a = rng.normal(size=(16, 16)) + 1j*rng.normal(size=(16, 16))
        a += a.conj().T
        indices, _ = majorana_pauli_indices(8)
        self.assertEqual(len(set(indices)), 256)
        coefficients = pauli_coefficients(a)[indices]
        for mask in range(256):
            selected = tuple(j for j in range(8) if mask & (1 << j))
            rows, amplitudes = majorana_product(8, selected)
            direct = np.sum(a[np.arange(16), rows] * amplitudes) * 2**(len(selected)/2)
            self.assertAlmostEqual(abs(coefficients[mask]), abs(direct), places=11)

    def test_parseval_and_first_fragment(self):
        h, _ = hamiltonian(8, 3)
        e, u = np.linalg.eigh(h)
        a, _, _ = thermal_state(e, u, 3)
        b, _, _ = thermal_state(e, u, 9)
        difference = a-b
        weights = majorana_weights(difference)
        self.assertAlmostEqual(weights.sum(), len(h)*np.trace(difference @ difference).real, places=12)
        indices, _ = majorana_pauli_indices(8)
        coefficients = pauli_coefficients(difference)[indices]
        local = fragment(difference, 4)
        self.assertAlmostEqual(sum(abs(coefficients[:16])**2),
                               4*np.trace(local @ local).real, places=12)
        self.assertAlmostEqual(mean_fragment_square(weights, 8), weights.sum(), places=12)
        self.assertAlmostEqual(sum(weights[k] for k in (1, 2, 3, 5, 6, 7)), 0, places=12)

    def test_exact_combinatorics_and_bound(self):
        # Two opposite eigenvalue mixtures of one degree-four observable.
        # Exactly one of choose(8,4) fragments can resolve this bit.
        weights = np.zeros(9)
        weights[4] = 4
        self.assertAlmostEqual(mean_fragment_square(weights, 4), 4/70)
        self.assertAlmostEqual(readable_fraction_upper_bound(weights, 4, 0), 1/70)
        self.assertEqual(mean_error_lower_bound(weights, 8), 0)
        self.assertEqual(mean_error_lower_bound(weights, 2), 0.5)


if __name__ == "__main__":
    unittest.main()
