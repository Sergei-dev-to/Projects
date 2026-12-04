import unittest

import numpy as np

from observer_reference_gate import reference_diagnostics
from record_geometry_gate import pure_reduced


class ObserverReferenceTests(unittest.TestCase):
    @staticmethod
    def random_unitary(n, seed):
        rng = np.random.default_rng(seed)
        q, r = np.linalg.qr(rng.normal(size=(n, n)) + 1j*rng.normal(size=(n, n)))
        return q * (np.diag(r) / np.abs(np.diag(r)))

    def test_unitary_copy_matches_classical_complement(self):
        a, b, c, d = 3, 2, 3, 2
        u = self.random_unitary(a*b, 4)
        result = reference_diagnostics(u, a, b, d)
        # Copy the reference label to E; keep R in the recovery region.
        state = np.zeros((c, d, b, a, a), dtype=complex)
        for x in range(a):
            state[:, :, :, x, x] = u[:, x*b:(x+1)*b].reshape(c, d, b) / np.sqrt(a*b)
        complementary = pure_reduced(state, state.shape, (4, 1, 2))
        expected = np.zeros_like(complementary)
        for x, branch in enumerate(result["branches"]):
            expected[x*d*b:(x+1)*d*b, x*d*b:(x+1)*d*b] = branch/a
        np.testing.assert_allclose(complementary, expected, atol=1e-14)
        error = np.abs(np.linalg.eigvalsh(complementary-np.eye(a*d*b)/(a*d*b))).sum()
        self.assertAlmostEqual(error, result["classical_error"])
        np.testing.assert_allclose(pure_reduced(state, state.shape, (0, 1)),
                                   np.eye(c*d)/(c*d), atol=1e-14)

    def test_coherent_reference_complement(self):
        a, b, d = 4, 2, 2
        u = self.random_unitary(a*b, 11)
        state = u.reshape(a*b//d, d, a, b).transpose(0, 1, 3, 2)/np.sqrt(a*b)
        result = reference_diagnostics(u, a, b, d)
        np.testing.assert_allclose(pure_reduced(state, state.shape, (1, 2)),
                                   result["average"], atol=1e-14)

    def test_variance_and_convexity(self):
        for a, b, d in ((2, 2, 2), (3, 2, 3), (4, 3, 2), (2, 3, 1)):
            r = reference_diagnostics(self.random_unitary(a*b, a+b+d), a, b, d)
            self.assertAlmostEqual(r["classical_square_bound"],
                                   r["coherent_square_bound"]+r["branch_variance"])
            self.assertLessEqual(r["coherent_error"], r["classical_error"]+1e-13)
            self.assertLessEqual(r["coherent_error"]**2, r["coherent_square_bound"]+1e-13)
            self.assertLessEqual(r["classical_error"]**2, r["classical_square_bound"]+1e-13)

    def test_swap_has_perfect_coherent_but_failed_classical_recovery(self):
        swap = np.eye(4).reshape(2, 2, 4).transpose(1, 0, 2).reshape(4, 4)
        r = reference_diagnostics(swap, 2, 2, 2)
        self.assertAlmostEqual(r["coherent_error"], 0)
        self.assertAlmostEqual(r["classical_error"], 1)
        self.assertAlmostEqual(r["branch_variance"], 1)

    def test_known_bell_label_permits_classical_recovery(self):
        bell_basis = np.array([[1, 1, 0, 0], [0, 0, 1, 1],
                               [0, 0, 1, -1], [1, -1, 0, 0]]) / np.sqrt(2)
        r = reference_diagnostics(bell_basis, 4, 1, 2)
        self.assertAlmostEqual(r["coherent_error"], 0)
        self.assertAlmostEqual(r["classical_error"], 0)

    def test_invalid_inputs(self):
        for a, b, d in ((0, 2, 2), (2, 2, 3), (2.5, 2, 1)):
            with self.assertRaises(ValueError):
                reference_diagnostics(np.eye(4), a, b, d)
        with self.assertRaises(ValueError):
            reference_diagnostics(np.ones((4, 4)), 2, 2, 2)


if __name__ == "__main__":
    unittest.main()
