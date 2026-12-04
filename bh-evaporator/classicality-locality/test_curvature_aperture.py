"""Independent real-space and angular checks of finite-aperture curvature noise."""

import unittest

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import quad

from curvature_aperture import (
    aperture_angular_integral, canonical_curvature_spectrum, disk_transform,
    normalized_aperture_transfer, spectral_correlation,
)
from gravitational_memory_records import tt_projection


class CurvatureApertureTests(unittest.TestCase):
    def test_disk_transform_from_real_space(self):
        phi = 2*np.pi*np.arange(512)/512
        for x in (0., .1, 2., 7.):
            value = quad(lambda rho: 2*rho*np.mean(np.cos(x*rho*np.cos(phi))), 0, 1)[0]
            self.assertAlmostEqual(disk_transform(x), value, places=12)

    def test_azimuth_reduction_against_tt_projector(self):
        nodes, weights = leggauss(20)
        phi = 2*np.pi*np.arange(64)/64
        tensor = np.diag([1., -1., 0.])/np.sqrt(2)
        for x, separation in ((.3, 0.), (.5, 3.), (2., 3.)):
            value = 0.
            for z, weight in zip(nodes, weights):
                sine = np.sqrt(1-z*z)
                for azimuth in phi:
                    direction = [sine*np.cos(azimuth), sine*np.sin(azimuth), z]
                    projection = tt_projection(tensor, direction)
                    value += (weight*2*np.pi/len(phi)*np.sum(projection**2)
                              * disk_transform(x*sine)**2
                              * np.cos(x*separation*direction[0]))
            self.assertAlmostEqual(value, aperture_angular_integral(x, separation), places=11)

    def test_point_limit_and_small_frequency_series(self):
        self.assertAlmostEqual(aperture_angular_integral(0), 8*np.pi/5, places=12)
        # Weighted angular moments: <sin^2>=10/21, <sin^4>=20/63.
        x = .01
        self.assertAlmostEqual((1-normalized_aperture_transfer(x))/x**2,
                               5/42-25*x*x/3024, places=10)
        self.assertEqual(spectral_correlation(0., 3.), 1.)

    def test_large_aperture_asymptotic(self):
        errors = []
        for x in (30., 100., 300.):
            errors.append(abs(x*x*aperture_angular_integral(x)/(8*np.pi)-1))
        self.assertLess(errors[-1], .01)
        self.assertLess(errors[-1], errors[0])

    def test_disjoint_apertures_are_not_independent_at_long_wavelength(self):
        self.assertGreater(spectral_correlation(.01, 3.), .999)
        self.assertLess(abs(spectral_correlation(100., 3.)), .02)
        for x in (.01, 1., 10.):
            ratio = spectral_correlation(x, 3.)
            self.assertLessEqual(abs(ratio), 1.+1e-12)
            self.assertGreaterEqual(np.linalg.eigvalsh([[1, ratio], [ratio, 1]])[0], -1e-12)

    def test_canonical_spectrum_dimensions_and_limits(self):
        small, large = .001, 300.
        self.assertAlmostEqual(canonical_curvature_spectrum(small, 1.)
                               / (4/(5*np.pi)*small**5), 1., places=6)
        self.assertLess(abs(canonical_curvature_spectrum(large, 1.)
                            / (4/np.pi*large**3)-1), .01)
        self.assertAlmostEqual(canonical_curvature_spectrum(2., .5),
                               2**5*canonical_curvature_spectrum(1., 1.), places=12)
        self.assertEqual(canonical_curvature_spectrum(1., 1., 0.), 0.)

    def test_invalid_arguments(self):
        for value in (-1., np.nan, np.inf):
            with self.assertRaises(ValueError):
                aperture_angular_integral(value)
        with self.assertRaises(ValueError):
            canonical_curvature_spectrum(1., 0.)


if __name__ == "__main__":
    unittest.main()
