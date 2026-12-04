import unittest
import numpy as np
from numpy.testing import assert_allclose
from scipy import sparse

from fuzzy_sphere_joint_radius import build, evaluate, pair_operators, shell_density
from matrix_joint_singlet import annihilator, occupations


class FuzzySphereJointRadiusTests(unittest.TestCase):
    def test_pair_compression_against_full_cartesian_fock_space(self):
        cutoff = 3
        for d in (2, 3, 5):
            full = occupations(d, 2*cutoff+2)
            ops = [annihilator(full, i) for i in range(d)]
            kp = sum(a.T @ a.T for a in ops)/2
            basis = []
            v = np.zeros(len(full))
            v[full.index((0,)*d)] = 1
            for n in range(cutoff+1):
                basis.append(v.copy())
                v = kp @ v/np.sqrt((n+1)*(n+d/2))
            embedding = np.column_stack(basis)
            assert_allclose(embedding.T @ embedding, np.eye(cutoff+1), atol=1e-14)
            pair_states = occupations(1, cutoff)
            k0, raising, lowering = pair_operators(pair_states, 0, d)
            q2 = sum((a+a.T) @ (a+a.T)/2 for a in ops)
            number = sparse.diags(np.sum(full, axis=1)+d/2)
            assert_allclose(embedding.T @ q2 @ embedding,
                            (raising+lowering+2*k0).toarray(), atol=2e-14)
            assert_allclose(embedding.T @ number @ embedding, 2*k0.toarray(), atol=2e-14)

    def test_common_initial_bath_and_hermitian_hamiltonian(self):
        m = build(n=3, points=48, cutoff=2)
        self.assertEqual((m['h']-m['h'].T).nnz, 0)
        self.assertEqual(m['mass'], 18.)
        r = evaluate(m, 0.)
        self.assertAlmostEqual(r['bath_error'], .5, places=14)
        for s in r['shells']:
            self.assertAlmostEqual(s['error'], .5, places=14)

    def test_unitary_signal_and_data_processing(self):
        r = evaluate(build(n=3, points=64, cutoff=3), .1)
        self.assertLess(r['bath_error'], .5)
        self.assertGreaterEqual(r['bath_error'], r['source_input_error']-1e-12)
        self.assertLess(r['overlap_error'], 1e-11)
        for d in r['diagnostics']:
            self.assertAlmostEqual(d['norm'], 1., places=11)
            self.assertLess(abs(d['energy_drift']), 1e-9)
        for shell in r['shells']:
            self.assertGreaterEqual(shell['error'], r['bath_error']-1e-12)
            self.assertGreaterEqual(shell['pair_number_error'], shell['error']-1e-12)

    def test_shell_partial_trace_for_truncated_total_pair_basis(self):
        rng = np.random.default_rng(781)
        states = occupations(3, 2)
        a = rng.normal(size=(4, len(states)))+1j*rng.normal(size=(4, len(states)))
        a /= np.linalg.norm(a)
        full = np.zeros((4, 3, 3, 3), complex)
        for col, state in enumerate(states):
            full[(slice(None),)+state] = a[:, col]
        for j in range(3):
            arranged = np.moveaxis(full, j+1, -1).reshape(-1, 3)
            assert_allclose(shell_density(a, states, j), arranged.T @ arranged.conj(), atol=1e-14)

    def test_cutoff_grid_and_domain_convergence(self):
        results = [evaluate(build(n=3, points=p, cutoff=k, lower=lo, upper=hi), .15)
                   for p, k, lo, hi in ((96, 4, .65, 1.35),
                                        (144, 5, .65, 1.35),
                                        (177, 5, .57, 1.43))]
        assert_allclose([r['bath_error'] for r in results], results[-1]['bath_error'],
                        rtol=0, atol=5e-8)
        self.assertLess(max(d['pair_edge'] for d in results[-1]['diagnostics']), 1e-7)
        self.assertLess(max(d['radial_edge'] for d in results[-1]['diagnostics']), 2e-10)


if __name__ == '__main__':
    unittest.main()
