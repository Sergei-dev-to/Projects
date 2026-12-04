import unittest
import numpy as np
from numpy.testing import assert_allclose
from scipy.linalg import expm
from fuzzy_sphere_direct_records import model, evaluate, symplectic
from fuzzy_sphere_block_receivers import block_gram, block_map, evaluate_blocks, momentum_completion, report
from fuzzy_sphere_physical_modes import hermitian_basis, comm


class BlockReceiverTests(unittest.TestCase):
    def test_full_spectral_gradients_and_gauge_covariance(self):
        m = model()
        x = m['background']
        rng = np.random.default_rng(971)
        perturbation = rng.normal(size=x.shape)+1j*rng.normal(size=x.shape)
        perturbation += perturbation.conj().transpose(0, 2, 1)
        perturbation -= np.trace(perturbation, axis1=1, axis2=2)[:, None, None]*np.eye(6)/6
        x = x+.01*perturbation
        values, gradients = block_gram(x, (0, 1), True)
        step = 1e-6
        finite = (block_gram(x+step*perturbation, (0, 1), True)[0]-block_gram(x-step*perturbation, (0, 1), True)[0])/(2*step)
        assert_allclose(finite, np.einsum('aijk,ikj->a', gradients, perturbation).real, atol=2e-8)
        t = hermitian_basis(6)[3]
        gauge = 1j*np.asarray([comm(t, a) for a in x])
        assert_allclose(np.einsum('aijk,ikj->a', gradients, gauge), 0., atol=1e-12)
        u = expm(.31j*t)
        rotated = np.asarray([u @ a @ u.conj().T for a in x])
        assert_allclose(block_gram(rotated, (0, 1), True)[0], values, atol=1e-12)

    def test_original_pair_is_contained_and_source_is_initially_unseen(self):
        m = model()
        b = block_map(m, (0, 1))
        old = m['receiver_map'][[0, 2]]
        projection = old @ b.T @ np.linalg.inv(b @ b.T) @ b
        assert_allclose(projection, old, atol=1e-12)
        result = evaluate_blocks(m, 0.)
        self.assertLess(result['cross_receiver_bracket'], 1e-12)
        for receiver in result['receivers']:
            self.assertLess(receiver['canonical_error'], 1e-12)
            self.assertLess(receiver['maximum_mean'], 1e-12)
            self.assertAlmostEqual(receiver['label_q_error'], .5)

    def test_expanding_algebra_does_not_improve_phase_privacy_bound(self):
        m = model()
        small, large = evaluate(m, 1., 32.), evaluate_blocks(m, 1., 32.)
        for a, b in zip(small['singles'], large['receivers']):
            self.assertLessEqual(b['label_q_error'], a['label_q_error']+1e-12)
            self.assertGreaterEqual(b['offdiagonal_trace_norm']+1e-12, a['offdiagonal_trace_norm'])

    def test_traces_obstruct_independence_and_completion_contains_algebra(self):
        m = model()
        result = evaluate_blocks(m, 1., include_traces=True)
        self.assertAlmostEqual(result['cross_receiver_bracket'], .5)
        self.assertIsNone(result['joint'])
        self.assertLess(result['combined_access']['canonical_error'], 1e-12)
        old = block_map(m, (0, 1), True)
        complete = momentum_completion(m, (0, 1))
        assert_allclose(old @ complete.T @ complete, old, atol=1e-12)
        assert_allclose(complete @ symplectic(len(m['omega'])) @ complete.T,
                        symplectic(len(complete)//2), atol=1e-12)


if __name__ == '__main__':
    unittest.main()
