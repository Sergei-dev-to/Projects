"""Center data need not be redundantly recoverable without extra hypotheses."""

import unittest

import numpy as np

from central_record_recovery import (
    I, X, Y, Z, PAULIS, best_complement_observable, binary_record_error,
    complement_error, encoding, encoding_unitary, recoverable_algebra,
)


class CentralRecordRecoveryTests(unittest.TestCase):
    def test_unitary_dilation(self):
        for c in (0., .2, .9, 1.):
            u = encoding_unitary(c)
            np.testing.assert_allclose(u.conj().T @ u, np.eye(4), atol=1e-14)
            np.testing.assert_allclose(u[:, [0, 2]], encoding(c), atol=1e-14)

    def test_exact_algebra_dimensions_and_nontrivial_center(self):
        for c in (.01, .4, .99):
            v = encoding(c)
            a = recoverable_algebra(v, 'A')
            b = recoverable_algebra(v, 'B')
            self.assertEqual(len(a), 2)
            self.assertEqual(len(b), 1)
            for operator in a:
                np.testing.assert_allclose(operator @ Z, Z @ operator, atol=1e-12)
            np.testing.assert_allclose(np.kron(Z, I) @ v, v @ Z, atol=1e-14)
        self.assertEqual(len(recoverable_algebra(encoding(0.), 'B')), 2)
        self.assertEqual(len(recoverable_algebra(encoding(1.), 'A')), 4)

    def test_optimal_observable_from_independent_least_squares(self):
        for c in (0., .1, .5, .99, 1.):
            v = encoding(c)
            columns = np.column_stack([(np.kron(I, p) @ v).ravel() for p in PAULIS])
            target = (v @ Z).ravel()
            solution = np.linalg.lstsq(np.vstack([columns.real, columns.imag]),
                                      np.concatenate([target.real, target.imag]),
                                      rcond=None)[0]
            fitted = sum(coefficient*p for coefficient, p in zip(solution, PAULIS))
            residual = np.kron(I, fitted) @ v-v @ Z
            self.assertAlmostEqual(np.linalg.norm(residual, 'fro')**2/2, c*c)
            self.assertAlmostEqual(complement_error(c), c)
            self.assertLessEqual(np.linalg.norm(best_complement_observable(c), 2), 1+1e-12)

    def test_helstrom_from_density_matrices(self):
        for c in (0., .1, .7, .99, 1.):
            for copies in (1, 2, 4):
                e0, e1 = np.array([1., 0.]), np.array([c, np.sqrt(1-c*c)])
                p0, p1 = np.ones(1), np.ones(1)
                for _ in range(copies):
                    p0, p1 = np.kron(p0, e0), np.kron(p1, e1)
                delta = np.outer(p0, p0)-np.outer(p1, p1)
                direct = (1-np.sum(abs(np.linalg.eigvalsh(delta)))/2)/2
                self.assertAlmostEqual(direct, binary_record_error(c, copies), places=12)

    def test_compressed_image_not_recoverable_algebra(self):
        c = .7
        v = encoding(c)
        np.testing.assert_allclose(v.conj().T @ np.kron(X, I) @ v, c*X)
        # Matching the compression alone does not preserve the code space.
        residual = np.kron(X/c, I) @ v-v @ X
        self.assertGreater(np.linalg.norm(residual), .5)
        self.assertEqual(len(recoverable_algebra(v, 'A')), 2)

    def test_no_state_independent_central_area_term(self):
        # The two logical basis states force both diagonal area entries to zero.
        # A coherent input then violates S(A)=S(logical diagonal algebra).
        for c in (.1, .7, .99):
            v = encoding(c)
            for state in (np.array([1., 0.]), np.array([0., 1.])):
                joint = (v @ state).reshape(2, 2)
                marginal = joint @ joint.conj().T
                self.assertAlmostEqual(np.trace(marginal @ marginal).real, 1.)
            joint = (v @ (np.ones(2)/np.sqrt(2))).reshape(2, 2)
            eigenvalues = np.linalg.eigvalsh(joint @ joint.conj().T)
            entropy = -np.sum(eigenvalues*np.log(eigenvalues))
            self.assertLess(entropy, np.log(2))
            np.testing.assert_allclose(eigenvalues, [(1-c)/2, (1+c)/2])

    def test_validation(self):
        for c in (-.1, 1.1, np.nan):
            with self.assertRaises(ValueError):
                encoding(c)
        with self.assertRaises(ValueError):
            binary_record_error(.5, 0)


if __name__ == '__main__':
    unittest.main()
