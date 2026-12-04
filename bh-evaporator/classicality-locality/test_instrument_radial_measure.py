import unittest

import numpy as np
from numpy.testing import assert_allclose
from scipy.integrate import quad

from instrument_radial_measure import purity_time, radial_cdf, radial_density, radial_drift


class InstrumentRadialMeasureTests(unittest.TestCase):
    def test_normalization_and_independent_cdf(self):
        for j, tau in [(0, .2), (.5, 1), (2, .3), (100, .01)]:
            upper = (2*j+1)*tau+12*np.sqrt(tau)
            assert_allclose(quad(lambda a: radial_density(a, tau, j), 0, upper)[0], 1, atol=2e-12)
            radius = (2*j+1)*tau
            assert_allclose(quad(lambda a: radial_density(a, tau, j), 0, radius)[0],
                            radial_cdf(radius, tau, j), atol=2e-12)

    def test_character_reweighting(self):
        for j in [.5, 1, 2, 4.5]:
            for tau in [.1, .5]:
                for radius in [.05, .5, 2]:
                    m = j-np.arange(round(2*j)+1)
                    character = np.exp(2*radius*m).sum()
                    weight = np.exp(-2*tau*j*(j+1))*character/(2*j+1)
                    assert_allclose(radial_density(radius, tau, j),
                                    weight*radial_density(radius, tau, 0), rtol=1e-13)

    def test_forward_equation_and_large_spin_time(self):
        for j, tau, radius in [(0, .5, 1), (2, .2, 1), (20, .03, 1.2)]:
            step = 1e-5
            time_step = 1e-6
            p = lambda a: radial_density(a, tau, j)
            dt = (radial_density(radius, tau+time_step, j)
                  -radial_density(radius, tau-time_step, j))/(2*time_step)
            second = (p(radius+step)-2*p(radius)+p(radius-step))/step**2
            flux = (radial_drift(radius+step, j)*p(radius+step)
                    -radial_drift(radius-step, j)*p(radius-step))/(2*step)
            assert_allclose(dt, .5*second-flux, rtol=2e-6, atol=2e-5)
        threshold = -.5*np.log(.01)
        tau = purity_time(1e6)
        assert_allclose(radial_cdf(threshold, tau, 1e6), .05, atol=2e-8)
        self.assertLess(abs((2e6+1)*tau/threshold-1), .002)


if __name__ == "__main__":
    unittest.main()
