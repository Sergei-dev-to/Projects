"""Independent checks of preparation, partial traces, and commutator formula."""
import unittest

import numpy as np
from scipy.linalg import expm

from record_graph_null import copied_state, energies, graph_couplings, reduced, scan, response_matrix


class RecordGraphTests(unittest.TestCase):
    def test_product_and_bell_reductions(self):
        np.testing.assert_allclose(reduced(np.array([1, 0, 0, 0]), [0], 2), np.diag([1, 0]))
        bell = np.array([1, 0, 0, 1]) / np.sqrt(2)
        np.testing.assert_allclose(reduced(bell, [1], 2), np.eye(2) / 2)

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            copied_state(0, 3)
        with self.assertRaises(ValueError):
            copied_state(1, 2)
        with self.assertRaises(ValueError):
            graph_couplings(6, "unknown")

    def test_unitary_path_and_star_preparations(self):
        groups, copies = 2, 3
        n = groups * copies
        indices = np.arange(2**n)
        for topology in ("path", "star"):
            state = np.zeros(2**n, dtype=complex)
            # Product of |+00> states before controlled copying.
            for label in range(2**groups):
                bits = "".join(bit + "0" * (copies - 1) for bit in f"{label:0{groups}b}")
                state[int(bits, 2)] = 2 ** (-groups / 2)
            for group in range(groups):
                root = group * copies
                for offset in range(1, copies):
                    target = root + offset
                    control = target - 1 if topology == "path" else root
                    active = ((indices >> (n - control - 1)) & 1).astype(bool)
                    perm = indices.copy()
                    perm[active] ^= 1 << (n - target - 1)
                    state = state[perm]
            np.testing.assert_allclose(state, copied_state(groups, copies))

    def test_global_coherence_not_classical_mixture(self):
        state = copied_state(1, 6)
        # X on every factor flips every computational basis bit.
        self.assertAlmostEqual(float(np.vdot(state, state[::-1]).real), 1)
        mixture = np.diag(np.abs(state) ** 2)
        global_x = np.eye(64)[::-1]
        self.assertAlmostEqual(float(np.trace(mixture @ global_x).real), 0)

    def test_dense_commutators_independent_of_phase_implementation(self):
        n = 4
        x = np.array([[0, 1], [1, 0]], dtype=complex)
        z = np.diag([1, -1])

        def embed(operator, site):
            result = np.ones((1, 1))
            for k in range(n):
                result = np.kron(result, operator if site == k else np.eye(2))
            return result

        xs, zs = [embed(x, i) for i in range(n)], [embed(z, i) for i in range(n)]
        rng = np.random.default_rng(921)
        coupling = np.triu(rng.normal(size=(n, n)), 1)
        coupling += coupling.T
        hamiltonian = sum(coupling[i, j] * zs[i] @ zs[j] for i in range(n) for j in range(i + 1, n))
        np.testing.assert_allclose(np.diag(hamiltonian), energies(coupling))
        for time in (1e-4, 0.37, 1.1):
            unitary = expm(-1j * time * hamiltonian)
            response = response_matrix(energies(coupling), n, time)
            for i in range(n):
                evolved = unitary.conj().T @ xs[i] @ unitary
                for j in range(n):
                    if i != j:
                        commutator = evolved @ xs[j] - xs[j] @ evolved
                        value = np.linalg.norm(commutator, "fro") ** 2 / (4 * 2**n)
                        self.assertAlmostEqual(value, response[i, j], places=12)
                        self.assertAlmostEqual(value, np.sin(2 * coupling[i, j] * time) ** 2, places=12)

    def test_full_scan(self):
        result = scan()
        self.assertEqual(result["case_count"], 60)
        self.assertLess(max(result["max_errors"].values()), 1e-10)


if __name__ == "__main__":
    unittest.main()
