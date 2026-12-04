import unittest

import numpy as np
from scipy.integrate import quad

from matrix_record_response import (
    bulk_symbol, configuration_log_fidelity, fock_spectral_check,
    helstrom_error, laplacian, link_coefficients, radial_readout_error,
    retarded_kernel, vacuum_log_fidelity,
)


class MatrixRecordResponseTests(unittest.TestCase):
    def test_gaussian_overlap_by_radial_integration(self):
        for a, b in ((1, 1), (1, 2), (0.3, 5)):
            amplitude = quad(lambda s: np.sqrt(a * b) * np.exp(-(a + b) * s / 2), 0, np.inf)[0]
            self.assertAlmostEqual(amplitude**2, np.exp(vacuum_log_fidelity(a, b)), places=12)

    def test_metric_is_overlap_curvature(self):
        x = np.array([-2.0, -0.2, 0.7, 3.1])
        v = np.array([0.3, -0.5, 1.0, -0.7])
        for mass in (0.0, 0.8):
            prediction = v @ laplacian(x, "metric", mass) @ v
            step = 1e-4
            curvature = -configuration_log_fidelity(x - step * v / 2, x + step * v / 2, mass) / step**2
            self.assertAlmostEqual(curvature / prediction, 1, places=7)

    def test_spectral_metric_mass_and_stiffness(self):
        for r in (0.4, 1.3, 4.1):
            for mass in (0.0, 0.6, 2.0):
                expected = link_coefficients(r, mass, 1.4)
                actual = fock_spectral_check(r, mass, 1.4)
                for key in actual:
                    self.assertAlmostEqual(actual[key], float(expected[key]), places=12)

    def test_stiffness_is_vacuum_energy_hessian(self):
        r, mass, coupling, step = 1.7, 0.9, 1.3, 1e-3
        energy = lambda q: float(link_coefficients(q, mass, coupling)["omega"])
        actual = (energy(r + step) - 2 * energy(r) + energy(r - step)) / step**2
        self.assertAlmostEqual(actual, float(link_coefficients(r, mass, coupling)["stiffness"]), places=7)

    def test_response_has_inertial_coefficient(self):
        r, mass, coupling, nu = 1.4, 0.7, 1.2, 1e-3
        expected = link_coefficients(r, mass, coupling)
        delta = (retarded_kernel(r, 0, mass, coupling) - retarded_kernel(r, nu, mass, coupling)) / nu**2
        self.assertAlmostEqual(float(delta), float(expected["inertia"]), places=8)
        self.assertAlmostEqual(float(retarded_kernel(r, 0, mass, coupling)), float(expected["stiffness"]), places=12)

    def test_laplacian_constraints_and_permutation_covariance(self):
        x = np.array([-3.0, -0.4, 0.8, 2.1])
        permutation = [2, 0, 3, 1]
        for kind in ("metric", "inertia", "stiffness"):
            matrix = laplacian(x, kind)
            np.testing.assert_allclose(matrix.sum(axis=1), 0, atol=1e-15)
            self.assertGreater(np.linalg.eigvalsh(matrix).min(), -1e-14)
            np.testing.assert_allclose(laplacian(x + 5, kind), matrix, atol=1e-14)
            np.testing.assert_allclose(laplacian(x[permutation], kind), matrix[np.ix_(permutation, permutation)])

    def test_massless_records_do_not_require_static_stiffness(self):
        result = link_coefficients(np.array([1.0, 3.0, 10.0]), 0, 2)
        np.testing.assert_allclose(result["metric"], [1 / 4, 1 / 36, 1 / 400])
        np.testing.assert_array_equal(result["stiffness"], 0)
        self.assertTrue(np.all(result["inertia"] > 0))

    def test_symbol_against_exact_inverse_square_series(self):
        for k in (0.02, 0.1, 0.8):
            actual = bulk_symbol(k, "metric", mass=0, cutoff=100000)
            exact = np.pi * abs(k) / 4 - k**2 / 8
            self.assertLess(abs(actual - exact), 6e-6)

    def test_inertia_nonanalytic_asymptotic(self):
        k = 0.01
        actual = bulk_symbol(k, "inertia", mass=0)
        expected = k**2 / 4 * (-np.log(k) + 1.5)
        self.assertLess(abs(actual - expected), 1e-10)

    def test_radial_readout_against_direct_classical_overlap(self):
        a, b = 0.8, 2.1
        direct = quad(lambda s: min(a * np.exp(-a * s), b * np.exp(-b * s)), 0, np.inf, epsabs=1e-10)[0] / 2
        self.assertAlmostEqual(radial_readout_error(a, b), direct, places=8)
        self.assertEqual(radial_readout_error(1, 1), 0.5)
        for count in (1, 4, 16):
            bound = helstrom_error(count * vacuum_log_fidelity(a, b))
            self.assertGreaterEqual(radial_readout_error(a, b, count), bound - 1e-14)

    def test_invalid_gap(self):
        with self.assertRaises(ValueError):
            link_coefficients(0, 0)
        with self.assertRaises(ValueError):
            vacuum_log_fidelity(0, 1)
        with self.assertRaises(ValueError):
            laplacian([0, 0], "metric")


if __name__ == "__main__":
    unittest.main()
