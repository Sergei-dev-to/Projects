import unittest
import numpy as np
from numpy.testing import assert_allclose
from cubic_even_readout_calibration import compare


class CubicEvenReadoutTests(unittest.TestCase):
    def test_common_unitarity_and_parity_relation(self):
        positive, negative = [compare(s*.04, cutoff=14) for s in (1, -1)]
        assert_allclose(positive['exact_probabilities'], negative['exact_probabilities'][::-1], atol=1e-12)
        self.assertLess(positive['maximum_norm_error'], 1e-12)
        self.assertAlmostEqual(positive['global_fidelity_initial'], positive['global_fidelity_final'], places=12)
        assert_allclose(positive['gaussian_probabilities'], negative['gaussian_probabilities'][::-1], atol=1e-12)
        initial = compare(.04, cutoff=14, time=0.)
        self.assertAlmostEqual(initial['exact_contrast'], 0., places=12)

    def test_error_orders_with_nonlinear_readout(self):
        large, small = [compare(lam, cutoff=16) for lam in (.04, .02)]
        branch_ratio = np.linalg.norm(large['branch_errors'])/np.linalg.norm(small['branch_errors'])
        contrast_ratio = abs(large['contrast_error']/small['contrast_error'])
        self.assertTrue(3.7 < branch_ratio < 4.3, branch_ratio)
        self.assertTrue(7. < contrast_ratio < 9., contrast_ratio)
        self.assertGreater(abs(small['exact_contrast']), 1e-4)

    def test_cutoff_refinement_and_zero_coupling(self):
        a, b = [compare(.04, cutoff=n) for n in (14, 18)]
        assert_allclose(a['exact_probabilities'], b['exact_probabilities'], atol=2e-7, rtol=0.)
        self.assertLess(b['maximum_edge_probability'], 1e-10)
        zero = compare(0., cutoff=18)
        assert_allclose(zero['exact_probabilities'], zero['gaussian_probabilities'], atol=2e-7, rtol=0.)

    def test_quadrature_refinement_and_linear_readout(self):
        a, b = [compare(.04, cutoff=18, quadrature_order=n) for n in (80, 110)]
        assert_allclose(a['exact_probabilities'], b['exact_probabilities'], atol=2e-12, rtol=0.)
        linear = compare(.04, cutoff=18, beta=0.)
        self.assertGreater(abs(linear['exact_contrast']), 1e-3)
        self.assertLess(abs(linear['contrast_error']), .01*abs(linear['exact_contrast']))


if __name__ == '__main__':
    unittest.main()
