import unittest
import numpy as np
from fuzzy_sphere_resonance_audit import radical, signature, exact_relations, cubic_gap, adjacent_quartic_gap
from fuzzy_sphere_physical_modes import physical_modes


class ResonanceAuditTests(unittest.TestCase):
    def test_integer_radical_factorization(self):
        for ell in range(1, 1000):
            d, k = radical(ell)
            self.assertEqual(d*k*k, ell*(ell+1))
            for square_root in range(2, int(np.sqrt(d))+1):
                self.assertNotEqual(d % (square_root*square_root), 0)
        self.assertEqual(radical(1), (2, 1))
        self.assertEqual(radical(8), (2, 6))

    def test_matches_actual_physical_hessian_spectrum(self):
        for n in (2, 4, 6):
            spectrum = np.linalg.eigvalsh(physical_modes(n)['physical'])
            for value in spectrum:
                ell = round((np.sqrt(1+4*value)-1)/2)
                d, k = radical(ell)
                self.assertAlmostEqual(value, d*k*k, places=10)

    def test_exact_low_degree_enumeration_and_first_allowed_relation(self):
        self.assertEqual(exact_relations(16, 6), [])
        self.assertEqual(exact_relations(9, 7), [dict(left=[8], right=[1]*6, degree=7)])
        self.assertEqual(signature((8,)), signature((1,)*6))
        self.assertEqual(exact_relations(8, 7), [])

    def test_uniform_cubic_and_shrinking_quartic_detuning(self):
        gap = cubic_gap(32)
        self.assertEqual(gap['left'], [1, 1])
        self.assertEqual(gap['right'], [2])
        self.assertAlmostEqual(gap['gap'], 2*np.sqrt(2)-np.sqrt(6))
        gaps = [adjacent_quartic_gap(l) for l in (8, 16, 32, 64, 128)]
        self.assertTrue(all(a > b > 0 for a, b in zip(gaps, gaps[1:])))
        self.assertAlmostEqual(4096**3*adjacent_quartic_gap(4096), .25, delta=.0001)


if __name__ == '__main__':
    unittest.main()
