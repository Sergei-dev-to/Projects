import unittest
import numpy as np
from numpy.testing import assert_allclose
from fuzzy_sphere_diagonal_chain import stiffness, compare, chain_model, receiver_map
from fuzzy_sphere_direct_records import symplectic


class DiagonalChainTests(unittest.TestCase):
    def test_laplacian_spectrum_and_trace_constraint(self):
        for n in range(2, 11):
            k = stiffness(n)
            assert_allclose(k @ np.ones(n), 0., atol=1e-13)
            assert_allclose(np.linalg.eigvalsh(k), np.arange(n)*(np.arange(n)+1), atol=2e-13)

    def test_native_invariant_sector_and_information_equivalence(self):
        for time in (0., .6, 1., 1.75):
            result = compare(time=time)
            self.assertLess(result['invariant_sector_residual'], 2e-12)
            self.assertLess(result['trace_projector_error'], 1e-12)
            for receiver in result['receivers']:
                for key in ('label_q_error', 'offdiagonal_trace_norm', 'cat_phase_guessing_advantage_upper_bound'):
                    self.assertAlmostEqual(receiver['matrix'][key], receiver['chain'][key], places=12)

    def test_center_constraint_reproduces_receiver_noncommutativity(self):
        m = chain_model()
        a, b = [receiver_map(m, group) for group in ((0, 1), (4, 5))]
        self.assertAlmostEqual(np.max(abs(a @ symplectic(5) @ b.T)), .5)


if __name__ == '__main__':
    unittest.main()
