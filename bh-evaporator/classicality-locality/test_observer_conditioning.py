import itertools
import unittest

import numpy as np
from numpy.polynomial.hermite_e import hermegauss

from observer_conditioning import (audit_example, conditioning_effect,
                                   gaussian_weight_moments, outcome_embedding,
                                   relative_weights)


class ObserverConditioningTests(unittest.TestCase):
    def setUp(self):
        self.x = np.eye(3)[:, :2]
        self.y = np.eye(3)[:, 2:]

    def test_normalized_rephasing_counterexample(self):
        report = audit_example()
        np.testing.assert_allclose(report["coarse_original"], [2/3, 1/3])
        np.testing.assert_allclose(report["coarse_rephased"], [2/3, 1/3])
        np.testing.assert_allclose(report["coherent_original"], [4/5, 1/5])
        np.testing.assert_allclose(report["coherent_rephased"], [0, 1], atol=1e-15)

    def test_coarse_effect_is_invariant_under_internal_unitary(self):
        unitary = np.array([[1, 1j], [1j, 1]]) / np.sqrt(2)
        np.testing.assert_allclose(conditioning_effect(self.x @ unitary),
                                   conditioning_effect(self.x), atol=1e-15)
        np.testing.assert_allclose(conditioning_effect(self.x)
                                   + conditioning_effect(self.y), np.eye(3))

    def test_coherent_sum_is_positive_but_not_a_povm_effect(self):
        effect = conditioning_effect(self.x, True)
        np.testing.assert_allclose(np.linalg.eigvalsh(effect), [0, 0, 2])
        np.testing.assert_allclose(effect @ effect, 2 * effect)

    def test_complete_unitary_record_dilation_gives_coarse_weights(self):
        # CNOTs from the coarse label into two blank records; keep all microstates.
        labels = np.array([0, 0, 1])
        unitary = np.zeros((12, 12))
        for micro, left, right in itertools.product(range(3), range(2), range(2)):
            source = 4*micro + 2*left + right
            target = 4*micro + 2*(left ^ labels[micro]) + (right ^ labels[micro])
            unitary[target, source] = 1
        np.testing.assert_allclose(unitary.T @ unitary, np.eye(12))
        state = np.kron(np.ones(3)/np.sqrt(3), [1, 0, 0, 0])
        output = (unitary @ state).reshape(3, 2, 2)
        np.testing.assert_allclose(np.sum(abs(output)**2, axis=(0, 2)), [2/3, 1/3])
        np.testing.assert_allclose(np.sum(abs(output)**2, axis=(0, 1)), [2/3, 1/3])
        # This compares an explicit physical measurement, not an amended path integral.
        rho = np.outer(np.ones(3), np.ones(3))/3
        np.testing.assert_allclose(relative_weights(rho, [conditioning_effect(self.x),
                                                         conditioning_effect(self.y)]),
                                   [2/3, 1/3])

    def test_literal_operator_embedding_requires_gram_metric(self):
        embedding = outcome_embedding([self.x, self.y])
        gram = embedding.conj().T @ embedding
        np.testing.assert_allclose(gram, np.diag([2, 1]))
        a = np.array([[0, 1], [1, 0]])
        b = np.diag([1, 2])
        lift = lambda matrix: embedding @ matrix @ embedding.conj().T
        np.testing.assert_allclose(lift(a) @ lift(b), lift(a @ gram @ b))
        self.assertGreater(np.linalg.norm(lift(a) @ lift(b) - lift(a @ b)), 1)
        orthonormal = embedding @ np.diag([1/np.sqrt(2), 1])
        np.testing.assert_allclose(orthonormal.conj().T @ orthonormal, np.eye(2),
                                   atol=1e-15)

    def test_refinement_additivity(self):
        rho = np.array([[0.4, 0.2, 0], [0.2, 0.4, 0], [0, 0, 0.2]])
        coarse = np.trace(rho @ conditioning_effect(self.x))
        refined = sum(np.trace(rho @ conditioning_effect(self.x[:, j:j+1]))
                      for j in range(2))
        self.assertAlmostEqual(coarse, refined)
        self.assertAlmostEqual(np.trace(rho @ conditioning_effect(self.x, True)), 1.2)

    def test_gaussian_moments_by_exact_polynomial_quadrature(self):
        # Three-point Gaussian quadrature is exact through degree five per variable.
        nodes, weights = hermegauss(3)
        weights /= np.sqrt(2*np.pi)
        indices = np.array(list(itertools.product(range(3), repeat=6)))
        samples = nodes[indices].reshape(-1, 2, 3)
        probabilities = np.prod(weights[indices], axis=1)
        for coherent in (False, True):
            effect = conditioning_effect(self.x, coherent).real
            values = np.einsum("bmi,ij,bmj->b", samples, effect, samples)
            moments = gaussian_weight_moments(effect, 2)
            mean = probabilities @ values
            variance = probabilities @ ((values-mean)**2)
            self.assertAlmostEqual(mean, moments["mean"], places=12)
            self.assertAlmostEqual(variance, moments["variance"], places=12)

    def test_rank_and_exterior_trace_are_distinct_resources(self):
        for rank in (1, 2, 8):
            for dimension in (1, 3, 10):
                projector = gaussian_weight_moments(np.eye(rank), dimension)
                coherent = gaussian_weight_moments(np.ones((rank, rank)), dimension)
                self.assertAlmostEqual(projector["relative_variance"], 2/(rank*dimension))
                self.assertAlmostEqual(coherent["relative_variance"], 2/dimension)
                self.assertAlmostEqual(projector["mean"], coherent["mean"])

    def test_validation_and_zero_conditioning(self):
        with self.assertRaises(ValueError):
            conditioning_effect(np.ones((3, 2)))
        with self.assertRaises(ValueError):
            relative_weights(np.eye(3), [np.zeros((3, 3))])
        for effect, dimension in ((np.diag([1, -1]), 1), (np.eye(2), 0),
                                  (np.eye(2), 1.5), (np.array([[1, 1j], [-1j, 1]]), 1)):
            with self.assertRaises(ValueError):
                gaussian_weight_moments(effect, dimension)


if __name__ == "__main__":
    unittest.main()
