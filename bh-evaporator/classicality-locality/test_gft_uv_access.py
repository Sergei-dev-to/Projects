"""Finite-box checks of a free GFT rod-sector ultraviolet obstruction.

These are known Gaussian identities applied to a candidate setup, not a
simulation of emergent spacetime or classical records.
"""

import unittest

import numpy as np
from scipy.linalg import expm


def shell_log_overlap(first, last, time, mass=1.):
    """One-dimensional box; positive k labels independent (k,-k) pairs."""
    k = np.arange(first+1, last+1, dtype=float)
    r = np.sqrt(mass**2+k*k)*abs(time)
    return float(-np.sum(np.logaddexp(r, -r)-np.log(2.)))


def smeared_variance(cutoff, time, width=.7, mass=1., compact=True):
    """Nonzero paired modes; common positive normalization factors omitted.

    sinc^4 is the Fourier transform of a compact cubic B-spline. Its
    finite smoothness is sufficient for the finite-cutoff illustration;
    the note's analytic argument also covers compact C-infinity tests.
    """
    k = np.arange(1, cutoff+1, dtype=float)
    omega = np.sqrt(mass**2+k*k)
    f = np.sinc(k*width/np.pi)**4 if compact else np.exp(-.5*(width*k)**2)
    return float(np.sum(f*f*np.cosh(2*omega*time)/omega))


class GftUvAccessTests(unittest.TestCase):
    def test_covariance_from_independent_hamiltonian_flow(self):
        for omega in (.7, 2., 7.):
            generator = np.array([[0., 1.], [omega**2, 0.]])
            initial = np.diag([1/(2*omega), omega/2])
            for time in (0., .1, -.3):
                flow = expm(time*generator)
                covariance = flow@initial@flow.T
                self.assertAlmostEqual(covariance[0, 0],
                                       np.cosh(2*omega*time)/(2*omega), places=10)
                self.assertAlmostEqual(np.linalg.det(covariance), .25, places=9)

    def test_pair_vacuum_overlap_from_geometric_distribution(self):
        for r in (.2, .7, 1.2):
            probabilities = (1-np.tanh(r)**2)*np.tanh(r)**(2*np.arange(10000))
            self.assertAlmostEqual(probabilities.sum(), 1., places=12)
            self.assertAlmostEqual(np.sqrt(probabilities[0]), 1/np.cosh(r), places=12)
        self.assertEqual(shell_log_overlap(10, 20, 0.), 0.)
        logs = [shell_log_overlap(n, 2*n, .1) for n in (10, 20, 40)]
        self.assertGreater(logs[0], logs[1])
        self.assertGreater(logs[1], logs[2])
        self.assertLess(logs[-1], -200.)

    def test_local_noise_vs_noncompact_gaussian_control(self):
        initial = [smeared_variance(n, 0.) for n in (40, 80, 160)]
        self.assertLess(abs(initial[-1]-initial[-2]), 1e-10)
        later = [smeared_variance(n, .2) for n in (40, 80, 160)]
        self.assertGreater(later[-1], 1e8*later[0])
        gaussian = [smeared_variance(n, .2, compact=False) for n in (40, 80, 160)]
        np.testing.assert_allclose(gaussian, gaussian[0], atol=1e-13)


if __name__ == "__main__":
    unittest.main()
