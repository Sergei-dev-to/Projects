import unittest

import numpy as np
from numpy.testing import assert_allclose
from scipy.integrate import quad
from scipy.special import jv

from c1_map_regime import (C, boundary, contact_correction, fold_sample, kernel,
                           linear_bulk_kernel, mapped_pulse, noncontact_bound,
                           profile, scattering_derivative, slice_sampler)


class MapRegimeTests(unittest.TestCase):
    def test_flow_energy_and_derivatives(self):
        y = np.linspace(-.4, .4, 31)
        eps, t, step = .02, .13, 1e-6
        a, first, second = profile(y, eps)
        assert_allclose(first, (profile(y+step, eps)[0]-profile(y-step, eps)[0])/(2*step), atol=1e-9)
        assert_allclose(second, (profile(y+step, eps)[1]-profile(y-step, eps)[1])/(2*step), atol=1e-8)
        q, p = boundary(y, t, eps)
        assert_allclose(p*p-q*q, -(1-a), atol=1e-14)
        qp, pp = boundary(y, t+step, eps)
        qm, pm = boundary(y, t-step, eps)
        assert_allclose((qp-qm)/(2*step), p, atol=2e-10)
        assert_allclose((pp-pm)/(2*step), q, atol=2e-10)

    def test_particle_balance_and_phase_space_measure(self):
        eps, sigma = .01, np.sqrt(.005)
        area = quad(lambda y: profile(y, eps)[0], -1, 1, epsabs=1e-14)[0]
        self.assertLess(abs(area), 1e-14)
        negative = quad(lambda y: profile(y, eps)[0], -sigma, sigma)[0]
        self.assertAlmostEqual(negative, -2*eps*sigma*np.exp(-.5), delta=1e-14)
        def phase(y, a):
            left, right = (1-a)*np.exp(-y), np.exp(y)
            return np.array([-(left+right)/2, -(left-right)/2])
        s = 1e-6
        jac = np.column_stack([(phase(.13+s, .02)-phase(.13-s, .02))/(2*s),
                               (phase(.13, .02+s)-phase(.13, .02-s))/(2*s)])
        self.assertAlmostEqual(np.linalg.det(jac), -.5, delta=1e-10)

    def test_interior_fold_with_unfolded_scattering(self):
        z = np.linspace(-12, 12, 4001)
        for eps in (.04, .02, .01, .005):
            y = np.sqrt(.5*eps)*z
            self.assertGreater(scattering_derivative(y, eps).min(), .5)
            result = fold_sample(eps)
            self.assertEqual(len(result["extrema"]), 3)
            self.assertEqual(len(result["momenta"]), 4)
            self.assertLess(max(boundary(y, 0, eps)[0]), -1)

    def test_kernel_and_regularized_linear_correction(self):
        x = np.geomspace(1e-8, 10, 101)
        assert_allclose(kernel(x), jv(0, 2*np.sqrt(C*x))/(2*np.sqrt(np.pi)), atol=1e-14)
        assert_allclose(kernel(x, 1)+x*kernel(x, 2), -C*kernel(x), atol=1e-14)
        self.assertLessEqual(np.max(abs(kernel(x, 2))), C*C/(4*np.sqrt(np.pi)))
        assert_allclose(linear_bulk_kernel(np.array([0, 1e-9]), 3),
                        [linear_bulk_kernel(0, 3)]*2, atol=1e-12)

    def test_amplitude_expansion_and_scaled_limit(self):
        errors = []
        for eps in (.02, .01, .005):
            data = mapped_pulse(eps, xi=3)
            self.assertLess(data["taylor_error"], data["taylor_bound"])
            errors.append(abs(data["scaled_kernel"]-data["t0_scaled_limit"]))
        self.assertGreater(errors[0], errors[1])
        self.assertGreater(errors[1], errors[2])
        self.assertLess(errors[-1], 2.2e-5)

    def test_slices_against_independent_phase_strip(self):
        eps, xi = .01, 3.
        moments, points = slice_sampler(eps)
        def value(d):
            q, n0, _ = moments(d)
            return 2*eps*n0*(kernel(-2*np.exp(-xi)*q)-kernel(2*np.exp(-xi)))
        sliced = quad(value, 0, 20, points=points, epsabs=1e-13, limit=200)[0]
        area = quad(lambda d: eps*moments(d)[1], 0, 20, points=points,
                    epsabs=1e-12, limit=200)[0]
        self.assertLess(abs(area), 2e-12)
        self.assertAlmostEqual(sliced, mapped_pulse(eps, xi=xi)["exact_kernel"], delta=2e-12)

    def test_contact_not_canceled_by_displayed_regular_terms(self):
        eps, xi = .005, 3.
        data = mapped_pulse(eps, xi=xi)
        contact, error = contact_correction(eps, xi=xi)
        control, _ = contact_correction(eps, xi=xi, max_depth=30)
        self.assertAlmostEqual(contact, control, delta=2e-12)
        self.assertLess(error, 1e-12)
        self.assertGreater(abs(contact), 2*abs(data["exact_kernel"]))
        self.assertGreater(abs(contact), 100*(noncontact_bound(eps, xi=xi)
                                            + abs(data["linear_bulk_correction"])))

    def test_same_contact_enhancement_without_fold(self):
        coefficients = []
        ratios = []
        for eps in (.005, .0025):
            shape = fold_sample(eps, kappa=2, depth=.75)
            self.assertEqual(len(shape["extrema"]), 1)
            self.assertEqual(len(shape["momenta"]), 2)
            contact, _ = contact_correction(eps, kappa=2, xi=3)
            signal = mapped_pulse(eps, kappa=2, xi=3)["exact_kernel"]
            coefficients.append(contact/eps**2)
            ratios.append(abs(contact/signal))
        self.assertAlmostEqual(coefficients[0], coefficients[1], delta=1.1e-5)
        self.assertAlmostEqual(ratios[1]/ratios[0], np.sqrt(2), delta=.01)


if __name__ == "__main__":
    unittest.main()
