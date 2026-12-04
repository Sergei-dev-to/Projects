import unittest

import numpy as np

from warped_measurement_gate import (
    apparatus_kernel, coherence_limit, example, phase_matrix, triangle_phase, warp_kernel,
)


class WarpedMeasurementGateTests(unittest.TestCase):
    def setUp(self):
        rapidities = np.array([-1., 0., 1.])
        self.charges = np.column_stack((np.cosh(rapidities), np.sinh(rapidities)))

    def test_explicit_nonpositive_effect(self):
        result = example()
        np.testing.assert_allclose(result["warped_rank_one_effect_eigenvalues"], [-1/3, 2/3, 2/3])
        self.assertGreaterEqual(min(result["actual_reduced_channel_effect_eigenvalues"]), -1e-14)

    def test_two_charge_control_cannot_expose_problem(self):
        for kappa in (.1, 1., 3.):
            kernel = warp_kernel(self.charges[:2], kappa)
            np.testing.assert_allclose(np.linalg.eigvalsh(kernel), [0., 2.], atol=1e-14)

    def test_triangle_determinant(self):
        for kappa in (0., .01, .5, 3.):
            loop = triangle_phase(self.charges, kappa)
            self.assertAlmostEqual(np.linalg.det(warp_kernel(self.charges, kappa)).real, 2 * np.cos(loop) - 2)

    def test_physical_kernel_from_full_unitary(self):
        rng = np.random.default_rng(573)
        probabilities = np.array([.2, .3, .5])
        pointer = self.charges
        phases = phase_matrix(self.charges, .5)
        unitary = np.diag(np.exp(-1j * phases).ravel())
        raw = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
        effect = raw @ raw.conj().T
        evolved = unitary.conj().T @ np.kron(effect, np.eye(3)) @ unitary
        full = evolved.reshape(3, 3, 3, 3)
        reduced = sum(probabilities[a] * full[:, a, :, a] for a in range(3))
        np.testing.assert_allclose(reduced, effect * apparatus_kernel(self.charges, pointer, probabilities, .5))
        self.assertGreaterEqual(np.linalg.eigvalsh(reduced).min(), -1e-14)

    def test_uniform_coherence_threshold(self):
        for kappa in (0., .01, .5, 1.3, 3.):
            kernel = warp_kernel(self.charges, kappa)
            limit = coherence_limit(triangle_phase(self.charges, kappa))
            critical = np.eye(3) + limit * (kernel - np.eye(3))
            self.assertAlmostEqual(np.linalg.eigvalsh(critical).min(), 0.)
            excessive = np.eye(3) + (limit + .001) * (kernel - np.eye(3))
            self.assertLess(np.linalg.eigvalsh(excessive).min(), 0.)

    def test_equal_charge_and_free_controls(self):
        np.testing.assert_allclose(warp_kernel(np.tile([3., 1.], (3, 1)), 10), np.ones((3, 3)))
        np.testing.assert_allclose(warp_kernel(self.charges, 0), np.ones((3, 3)))

    def test_invalid_pointer_weights(self):
        for probabilities in ([.2, .3, .4], [-.1, .5, .6]):
            with self.assertRaises(ValueError):
                apparatus_kernel(self.charges, self.charges, probabilities, .5)


if __name__ == "__main__":
    unittest.main()
