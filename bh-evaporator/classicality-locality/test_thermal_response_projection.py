import unittest

import numpy as np
from numpy.polynomial.hermite import hermgauss

from syk_thermal_records import hamiltonian, majorana_product
from thermal_response_projection import projection_bound, response_data


class ResponseProjectionTests(unittest.TestCase):
    def test_energy_identity_and_sample_bound(self):
        h, _ = hamiltonian(8, seed=17)
        data = response_data(h, 8, 0.3)
        self.assertAlmostEqual(data["h"]@data["x"], data["heat_capacity"], places=12)
        projection = projection_bound(data["x"][None],
                                      np.array([data["h"][None], data["q"][None]]))
        self.assertGreaterEqual(projection["residual"], 0)
        self.assertAlmostEqual(projection["bound"]+projection["residual"],
                               projection["norm"], places=12)

    def test_noncommuting_entropy_maxwell_relation(self):
        h, _ = hamiltonian(8, seed=9)
        temperature, epsilon = 0.4, 1e-5
        rows, amplitudes = majorana_product(8, (0, 1, 2, 3))
        gamma = np.zeros_like(h)
        gamma[rows, np.arange(len(h))] = 4*amplitudes

        def entropy(matrix):
            values = np.linalg.eigvalsh(matrix)
            weights = np.exp(-(values-values.min())/temperature)
            weights /= weights.sum()
            return -weights@np.log(weights)

        gradient = (entropy(h+epsilon*gamma)-entropy(h-epsilon*gamma))/(2*epsilon)
        self.assertAlmostEqual(gradient, -response_data(h, 8, temperature)["x"][0],
                               delta=2e-9)

    def test_empirical_gram_and_degenerate_directions(self):
        rng = np.random.default_rng(81)
        x, h, q = rng.normal(size=(3, 9, 7))
        for directions in (np.array([h, q]), np.array([h, h, q])):
            result = projection_bound(x, directions, np.arange(1, 10))
            self.assertAlmostEqual(result["norm"], result["bound"]+result["residual"],
                                   places=12)
            self.assertLessEqual(result["bound"], result["norm"]+1e-12)

    def test_gaussian_triangle_integration_by_parts(self):
        # Three commuting involutions with Gamma_1 Gamma_2 Gamma_3=I.
        nodes, weights = hermgauss(32)
        variance, temperature = 0.08, 0.7
        coordinates = np.meshgrid(*(np.sqrt(2*variance)*nodes for _ in range(3)),
                                  indexing="ij")
        couplings = np.stack(coordinates, axis=-1).reshape(-1, 3)
        grid_weights = np.meshgrid(*(weights/np.sqrt(np.pi) for _ in range(3)),
                                   indexing="ij")
        measure = np.prod(grid_weights, axis=0).ravel()
        signs = np.array([[a, b, a*b] for a in (-1, 1) for b in (-1, 1)])
        energy = couplings@signs.T
        probabilities = np.exp(-(energy-energy.min(axis=1, keepdims=True))/temperature)
        probabilities /= probabilities.sum(axis=1, keepdims=True)
        c = probabilities@signs
        mean = np.sum(probabilities*energy, axis=1, keepdims=True)
        x = (probabilities*(energy-mean))@signs/temperature**2
        q = couplings[:, [1, 0, 0]]*couplings[:, [2, 2, 1]]
        projected = measure@np.sum(q*x, axis=1)/(3*variance**2)
        cumulant = 1-np.sum(c*c, axis=1)+2*np.prod(c, axis=1)
        cumulant_slope = (-2*np.sum(c*x, axis=1)
                         +2*np.sum(x*c[:, [1, 0, 0]]*c[:, [2, 2, 1]], axis=1))
        derivative = -2*cumulant/temperature**3+cumulant_slope/temperature**2
        self.assertAlmostEqual(projected, measure@derivative, delta=2e-6)


if __name__ == "__main__":
    unittest.main()
