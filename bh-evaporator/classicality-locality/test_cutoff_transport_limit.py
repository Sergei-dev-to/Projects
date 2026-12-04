import unittest

import numpy as np

from dressed_graph_transport import (
    cutoff_channel_diagnostics,
    defect_radial,
    dressed_shortcut_coefficient,
    finite_time_defect_kernel,
    matching_ground,
    thermodynamic_coefficient_limit,
)
from matching_graph_limit import limiting_ground, matching_tridiagonal


class CutoffTransportLimitTests(unittest.TestCase):
    def test_exact_quadratic_form_identity(self):
        for n in (11, 40, 201):
            diagonal, off = matching_tridiagonal(n, 2., 1/np.sqrt(n))
            energy, vector = matching_ground(n, 2., 1/np.sqrt(n))
            g = np.abs(vector)
            potential = diagonal.copy()
            potential[:-1] -= off
            potential[1:] -= off
            kinetic = off@np.diff(g)**2
            self.assertGreaterEqual(kinetic, 0.)
            self.assertAlmostEqual(energy, potential@(g*g)+kinetic, places=11)

    def test_reduced_inverse_gives_limit(self):
        for gap, kappa in ((2., 1.), (5., -.7), (1., .99)):
            x = np.sqrt(2*limiting_ground(kappa, gap)["dimer_density"])
            matrix = abs(kappa)*np.array([[1/x, -np.sqrt(2*(1-x*x))],
                                         [-np.sqrt(2*(1-x*x)), 2*(1-x*x)/x]])
            self.assertGreater(np.linalg.eigvalsh(matrix)[0], 0.)
            amplitude = np.linalg.solve(matrix, [x*np.sqrt(1-x*x), 0.])
            self.assertAlmostEqual(amplitude[0]**2,
                                   thermodynamic_coefficient_limit(kappa, gap), places=13)

    def test_cutoff_residuals_and_finite_certificates(self):
        rows = [cutoff_channel_diagnostics(n, 2., 1.) for n in (200, 800, 3200)]
        for key in ("intertwining_residual", "source_residual"):
            self.assertGreater(rows[0][key], rows[1][key])
            self.assertGreater(rows[1][key], rows[2][key])
        np.testing.assert_allclose(rows[-1]["channel_gram"], np.eye(2), atol=4e-5)
        for n, row in zip((200, 800, 3200), rows):
            exact = dressed_shortcut_coefficient(n, 2., 1/np.sqrt(n), check_gap=False)
            value = exact["particles_times_coefficient"]
            self.assertLessEqual(row["scaled_coefficient_lower"], value)
            self.assertGreaterEqual(row["scaled_coefficient_upper"], value)
        self.assertLess(abs(value-rows[-1]["limit"]), 2e-5)

    def test_proved_domain_and_sign_equivalence(self):
        for kappa, gap in ((0., 2.), (2., 2.), (3., 2.), (1., np.inf), (np.nan, 2.)):
            with self.assertRaises(ValueError):
                thermodynamic_coefficient_limit(kappa, gap)
        positive = cutoff_channel_diagnostics(120, 2., 1.)
        negative = cutoff_channel_diagnostics(120, 2., -1.)
        for key in positive:
            np.testing.assert_allclose(positive[key], negative[key])

    def test_finite_time_kernel_against_dense_spectrum(self):
        n, gap, kappa = 15, 2., 1.
        result = dressed_shortcut_coefficient(n, gap, kappa/np.sqrt(n))
        h, basis = defect_radial(n, gap, kappa/np.sqrt(n))
        values, vectors = np.linalg.eigh(h.toarray())
        values -= result["matching_energy"]
        alpha = result["source"]
        mask = np.array([kind == "A" for kind, _ in basis])
        for left_time, right_time in ((0., 0.), (.2, .4), (-.2, .4)):
            left = vectors@(np.exp(1j*left_time*values)*(vectors.T@alpha))
            right = vectors@(np.exp(-1j*right_time*values)*(vectors.T@alpha))
            expected = n/(n-2)*np.vdot(left[mask], right[mask])
            row = finite_time_defect_kernel(n, gap, kappa, left_time, right_time)
            self.assertAlmostEqual(row["scaled_kernel"], expected, places=12)
            self.assertLessEqual(abs(row["scaled_kernel"]-row["scaled_trial_kernel"]),
                                 row["kernel_error_upper"]+1e-12)
            for side in ("left", "right"):
                self.assertLessEqual(row[side+"_vector_error"],
                                     row[side+"_vector_error_upper"]+1e-12)

    def test_finite_time_response_converges_in_sample(self):
        rows = [finite_time_defect_kernel(n, 2., 1., .2, .4) for n in (100, 400, 1600)]
        errors = [abs(row["scaled_kernel"]-row["limit_kernel"]) for row in rows]
        self.assertGreater(errors[0], errors[1])
        self.assertGreater(errors[1], errors[2])
        self.assertLess(errors[-1], 8e-5)
        backward = finite_time_defect_kernel(100, 2., 1., -.2, -.4)
        self.assertAlmostEqual(backward["scaled_kernel"], rows[0]["scaled_kernel"].conjugate())
        with self.assertRaises(ValueError):
            finite_time_defect_kernel(10, 2., 1., np.inf, 0.)


if __name__ == "__main__":
    unittest.main()
