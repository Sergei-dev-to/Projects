import unittest

import numpy as np
import sympy as sp

from berry_shift_gauge_gate import (
    adm_metric, berry_shift, coherent_state, plane_curvature, ricci_tensor,
)


class BerryShiftGaugeGateTests(unittest.TestCase):
    def test_projectors_and_overlap_holonomy_unchanged(self):
        points = [(0.2, 0.3), (0.8, -0.1), (-0.4, 0.6), (0.2, 0.3)]
        original = [coherent_state(x, y) for x, y in points]
        changed = [coherent_state(x, y, 0.7) for x, y in points]
        for a, b in zip(original, changed):
            np.testing.assert_allclose(np.outer(a, a.conj()),
                                       np.outer(b, b.conj()), atol=1e-14)
        loop = lambda states: np.prod([
            np.vdot(a, b) for a, b in zip(states[:-1], states[1:])])
        self.assertAlmostEqual(abs(loop(original) - loop(changed)), 0, places=14)

    def test_connection_changes_by_exact_differential(self):
        x, y, kappa, h = 0.4, -0.3, 0.7, 1e-5
        state = coherent_state(x, y, kappa)
        derivatives = [
            (coherent_state(x+h, y, kappa) - coherent_state(x-h, y, kappa))/(2*h),
            (coherent_state(x, y+h, kappa) - coherent_state(x, y-h, kappa))/(2*h),
        ]
        measured = [-1j * np.vdot(state, d) for d in derivatives]
        np.testing.assert_allclose(measured, [kappa*x-y, x+kappa*y], atol=1e-9)
        sx, sy, sk = sp.symbols('x y kappa', real=True)
        ax, ay = berry_shift(sx, sy, sk)
        self.assertEqual(sp.diff(ay, sx) - sp.diff(ax, sy), 2)

    def test_open_path_endpoint_cancels_connection_gauge(self):
        start, end, kappa = (0.2, 0.1), (0.7, -0.3), 0.8
        chi = lambda p: kappa * (p[0]**2 + p[1]**2) / 2
        # For a straight line, integral of x dy - y dx is this determinant.
        integral = start[0]*end[1] - start[1]*end[0]
        original = np.exp(-1j*integral) * coherent_state(*end)
        changed = np.exp(-1j*(integral + chi(end)-chi(start))) * coherent_state(*end, kappa)
        np.testing.assert_allclose(changed, np.exp(1j*chi(start))*original, atol=1e-14)

    def test_metric_is_lorentzian_and_ricci_changes(self):
        kappa, metric, ricci, scalar = plane_curvature()
        self.assertEqual(sp.simplify(metric.det()), 1)
        self.assertEqual(scalar, -6*kappa**2)
        self.assertEqual(sp.simplify(ricci + 2*kappa**2*metric), sp.zeros(3))
        self.assertEqual(scalar.subs(kappa, 0), 0)

    def test_expanding_rotating_coordinate_pullback(self):
        t, q, r, kappa = sp.symbols('t q r kappa', real=True)
        scale = sp.exp(kappa*t)
        x = scale*(sp.cos(t)*q - sp.sin(t)*r)
        y = scale*(sp.sin(t)*q + sp.cos(t)*r)
        jacobian = sp.Matrix([t, x, y]).jacobian([t, q, r])
        pulled = sp.simplify(jacobian.T * adm_metric(x, y, kappa) * jacobian)
        self.assertEqual(pulled, sp.diag(1, -scale**2, -scale**2))

    def test_independent_flrw_curvature(self):
        t, q, r, kappa = sp.symbols('t q r kappa', real=True)
        metric = sp.diag(1, -sp.exp(2*kappa*t), -sp.exp(2*kappa*t))
        ricci = ricci_tensor(metric, (t, q, r))
        self.assertEqual(sp.simplify(sp.trace(metric.inv()*ricci)), -6*kappa**2)

    def test_compensated_phase_coordinate_repair(self):
        t, x, y, kappa = sp.symbols('t x y kappa', real=True)
        v, w = sp.symbols('v w', real=True)
        scale = sp.exp(kappa*t)
        # Minus-shift convention: f_t = Df grad(chi), opposite to paper 2024.
        # Spatial metric and Berry covector both transform on each time leaf.
        spatial_scale = scale**-2
        ax, ay = berry_shift(v, w, kappa)
        repaired = sp.Matrix([
            [1-spatial_scale*(ax**2+ay**2), spatial_scale*ax, spatial_scale*ay],
            [spatial_scale*ax, -spatial_scale, 0],
            [spatial_scale*ay, 0, -spatial_scale],
        ])
        jacobian = sp.Matrix([t, scale*x, scale*y]).jacobian([t, x, y])
        pullback = jacobian.T * repaired.subs({v: scale*x, w: scale*y}) * jacobian
        self.assertEqual(sp.simplify(pullback - adm_metric(x, y, 0)), sp.zeros(3))

    def test_fixed_probe_observable_versus_changed_probe_setting(self):
        x, y, kappa, dt, cutoff = 0.4, 0.3, 0.8, 0.1, 48
        a = np.diag(np.sqrt(np.arange(1, cutoff)), 1)
        identity = np.eye(cutoff)

        def displacement_energy_squared(state, probe):
            # D_probe [[0, a^dagger-alpha*], [a-alpha, 0]] on spin-up.
            displaced = (a-complex(*probe)*identity) @ state
            return float(np.vdot(displaced, displaced).real)

        original = coherent_state(x, y)
        changed = coherent_state(x, y, kappa)
        old_a = np.array([-y, x])
        new_a = old_a + kappa*np.array([x, y])
        old_probe = np.array([x, y]) - old_a*dt
        new_probe = np.array([x, y]) - new_a*dt
        fixed = displacement_energy_squared(original, old_probe)
        self.assertAlmostEqual(fixed, displacement_energy_squared(changed, old_probe))
        moved = displacement_energy_squared(changed, new_probe)
        self.assertAlmostEqual(fixed, 0.25*dt**2)
        self.assertAlmostEqual(moved, 0.41*dt**2)
        self.assertGreater(moved, fixed)


if __name__ == '__main__':
    unittest.main()
