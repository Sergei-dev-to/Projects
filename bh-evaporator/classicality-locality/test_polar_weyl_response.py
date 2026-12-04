import unittest

import numpy as np
from numpy.testing import assert_allclose
from numpy.polynomial.legendre import leggauss
from scipy.integrate import quad

from polar_weyl_response import (
    bdg, crossover, full_response, full_spectral, shell_spectral,
    transverse_cone_ratio,
)


class PolarWeylResponseTests(unittest.TestCase):
    def test_crossover_against_angular_integral(self):
        for x in (0.001, 0.01, 0.02, 0.1, 0.6, 0.999, 1.0, 2.0, 100):
            upper = np.arcsin(x) if x < 1 else np.pi / 2
            # Rescaling the endpoint keeps the small-x quadrature well resolved.
            direct = 4 * upper * quad(
                lambda t: np.sin(upper*t)**2
                * (1 - np.sin(upper*t)**2 / x**2), 0, 1,
                epsabs=1e-20, epsrel=1e-11)[0]
            assert_allclose(crossover(x), direct, rtol=2e-9, atol=1e-20)

    def test_interband_matrix_element(self):
        tau_y = np.array([[0, -1j], [1j, 0]])
        for p in ((0.3, 0.7, 9.9), (-0.2, -0.4, -10.01), (0, 0.8, 10)):
            for b in (0, 0.03, 0.5):
                eigenvalues, vectors = np.linalg.eigh(bdg(p, b))
                direct = abs(np.vdot(vectors[:, 1], p[1] * tau_y @ vectors[:, 0]))**2
                expected = p[1]**2 * (1 - (b * p[1] / eigenvalues[1])**2)
                assert_allclose(direct, expected, rtol=1e-11, atol=1e-13)

    def test_full_band_matches_shell_in_controlled_limit(self):
        for b, omega in ((0, 0.01), (0.005, 0.01), (0.005, 0.2),
                         (0.04, 0.08)):
            exact = full_spectral(omega, b)
            refined = full_spectral(omega, b, order=120)
            assert_allclose(exact, refined, rtol=2e-10)
            assert_allclose(exact, shell_spectral(omega, b), rtol=2e-4)

    def test_low_frequency_power_and_polar_limit(self):
        b = 0.01
        assert_allclose(shell_spectral(2e-5, b) / shell_spectral(1e-5, b),
                        16, rtol=1e-8)
        assert_allclose(shell_spectral(2e-5, 0) / shell_spectral(1e-5, 0), 2)
        assert_allclose(shell_spectral(0.01, 1e-8), shell_spectral(0.01, 0),
                        rtol=1e-8)

    def test_full_band_by_independent_cartesian_root_integration(self):
        nodes, weights = leggauss(90)
        alpha = (nodes[:, None] + 1) * np.pi / 4
        theta = (nodes[None, :] + 1) * np.pi / 4
        quadrature = weights[:, None] * weights[None, :] * (np.pi / 4)**2
        for b, omega in ((0.005, 0.01), (0.04, 0.08), (0.03, 0.4)):
            energy, c, p_f, mass = omega / 2, 0.8, 10, 1
            px = energy / c * np.sin(alpha) * np.cos(theta)
            py = energy / b * np.sin(alpha) * np.sin(theta)
            interband = py**2 * (1 - (b*py/energy)**2)
            total = np.zeros_like(px)
            velocity_total = np.zeros_like(px)
            # Integrate the delta function over p_z, not over |p|.
            for sign in (-1, 1):
                pz = np.sqrt(p_f*p_f - px*px - py*py
                             + sign * 2 * mass * energy * np.cos(alpha))
                density = mass * omega * energy / (2 * c * b) \
                    * np.sin(alpha) / pz * interband
                xi = sign * energy * np.cos(alpha)
                vy2 = py**2 * (xi / mass + b*b)**2 / energy**2
                total += density
                velocity_total += density * vy2
            direct = 4 * np.sum(total * quadrature) / (2*np.pi)**3
            assert_allclose(full_spectral(omega, b), direct, rtol=1e-10)
            mean_vy2 = np.sum(velocity_total * quadrature) / np.sum(total * quadrature)
            assert_allclose(full_response(omega, b)["mean_vy2"], mean_vy2,
                            rtol=1e-10)

    def test_weighted_velocity_and_nonzero_fraction_bound(self):
        b, omega = 0.005, 0.01
        r = omega / (2*b*b)
        result = full_response(omega, b)
        mean_ratio = result["mean_vy2"] / (b*b)
        assert_allclose(mean_ratio, 3/7 + 2*r*r/21, rtol=0.003)
        self.assertGreater(np.sqrt(mean_ratio), 61)
        # |v_y|/b <= 1+r/2 follows from n_y^2+n_3^2<=1 on shell.
        fraction_bound = (mean_ratio - 1) / ((1+r/2)**2 - 1)
        self.assertGreater(fraction_bound, 0.37)

    def test_spectral_scaling_does_not_validate_linear_cone(self):
        b, omega = 0.005, 0.01
        leading = omega**4 / (240 * np.pi**2 * 0.8 * 10 * b**3)
        assert_allclose(full_spectral(omega, b), leading, rtol=0.003)
        energy = omega / 2
        direct = np.linalg.eigvalsh(bdg((0, energy/b, 10), b))[1] / energy
        assert_allclose(direct, transverse_cone_ratio(energy, b))
        self.assertGreater(direct, 100)

    def test_validation(self):
        self.assertEqual(crossover(0), 0)
        for value in (-1, np.nan, np.inf):
            with self.assertRaises(ValueError):
                crossover(value)
        for args in ((0, 0.1), (1, -0.1), (1, 0.8)):
            with self.assertRaises(ValueError):
                full_spectral(*args)
        with self.assertRaises(ValueError):
            full_spectral(100, 0.1)
        with self.assertRaises(ValueError):
            transverse_cone_ratio(1, 0)


if __name__ == "__main__":
    unittest.main()
