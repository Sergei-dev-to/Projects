"""Canonical algebra checks; these tests do not prove continuum existence."""
import math
import unittest

import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm

from relative_locality_continuum_gate import (
    chirped_gaussian, collapse_time, collective_soft_mode, energy,
    even_coherent_tail, fixed_energy_gaussian, low_total_excess_gate, one_site_gate,
)


class ContinuumGateTests(unittest.TestCase):
    def test_gaussian_purity_and_fixed_energy_divergence(self):
        for variance in (2., 8., 32., 128.):
            data = fixed_energy_gaussian(variance)
            self.assertAlmostEqual(data["q"]*data["p"]-data["c"]**2, .25, places=8)
            self.assertAlmostEqual(data["energy"], .65, places=9)
        self.assertGreater(fixed_energy_gaussian(128.)["p"], 100.)

    def test_energy_flat_and_unbounded_directions(self):
        for chirp in (0., 2., 20.):
            m = chirped_gaussian(1., chirp)
            self.assertAlmostEqual(energy(m["q"], m["p"], m["fourth"], .2), 1.6)
        m = chirped_gaussian(2., 100.)
        self.assertLess(energy(m["q"], m["p"], m["fourth"], .2), -10000.)

    def test_one_site_gate_and_source_convention(self):
        m = chirped_gaussian(chirp=.3)
        e = energy(m["q"], m["p"], m["fourth"], .2)
        self.assertAlmostEqual(e, .6725)
        gate = one_site_gate(.5, e, .2)
        self.assertGreater(gate["kinetic_gap"], .25)
        self.assertLess(m["p"], gate["p_bound"])
        with self.assertRaises(ValueError):
            one_site_gate(1., e, .2)
        with self.assertRaises(ValueError):
            one_site_gate(.5, 1.2, .2)

    def test_collective_soft_mode_energy_and_purity(self):
        for sites in (2, 5, 16):
            row = collective_soft_mode(sites)
            q, p, c = (row[key] for key in ("Q", "P", "C"))
            np.testing.assert_allclose(q@p-c@c, np.eye(sites)/4, atol=2e-12)
            calculated = np.trace((np.eye(sites)-q)@p)+1.6*np.sum(np.diag(q)**2)
            self.assertAlmostEqual(calculated, row["energy"], places=10)
            self.assertAlmostEqual(row["excess"], row["energy"]-row["vacuum_energy"])
            self.assertGreater(row["local_p"], sites)

    def test_low_excess_identity_and_uniform_bounds(self):
        rng = np.random.default_rng(42)
        for sites in (2, 7, 15):
            rotation, _ = np.linalg.qr(rng.normal(size=(sites, sites)))
            eigenvalues = .5 + rng.uniform(-.02, .02, sites)
            q = (rotation*eigenvalues)@rotation.T
            c = rotation@np.diag(rng.uniform(-.01, .01, sites))@rotation.T
            p = np.linalg.inv(q)/4+c@np.linalg.inv(q)@c
            a, d = np.eye(sites)-q, p-np.linalg.inv(q)/4
            excess = float(np.trace(a@p)+np.sum(np.diag(q)**2)-sites/2)
            exact = np.trace(a@d)+np.trace((q-.5*np.eye(sites))@(q-.5*np.eye(sites))@np.linalg.inv(q))
            exact += np.sum((np.diag(q)-.5)**2)
            self.assertAlmostEqual(excess, exact, places=12)
            gate = low_total_excess_gate(excess)
            self.assertGreaterEqual(np.linalg.eigvalsh(q).min(), gate["q_lower"]-1e-12)
            self.assertLessEqual(np.linalg.eigvalsh(q).max(), gate["q_upper"]+1e-12)
            self.assertLessEqual(np.linalg.eigvalsh(p).max(), gate["p_operator_bound"]+1e-12)
        with self.assertRaises(ValueError):
            low_total_excess_gate(.25)

    def test_kinetic_congruence_preserves_inertia(self):
        c = np.array([[.3, -.2], [.5, -.1]])
        a = np.array([[.5, .1], [.1, .4]])
        step = 1e-6
        evolved = lambda t: expm(-2*c*t)@a@expm(-2*c.T*t)
        numerical = (evolved(step)-evolved(-step))/(2*step)
        np.testing.assert_allclose(numerical, -2*(c@a+a@c.T), atol=1e-10)
        self.assertGreater(np.linalg.eigvalsh(evolved(2.)).min(), 0.)

    def test_finite_collapse_time_and_moment_evolution(self):
        result = collapse_time(2.)
        self.assertAlmostEqual(result["time"], .467063367623853, places=11)
        self.assertLess(result["elementary_lower_bound"], result["time"])
        self.assertGreater(result["elementary_upper_bound"], result["time"])

        def rhs(_, z):
            q, p, c = z
            a, b = 1-q, 2*q-p
            return [4*a*c, -4*b*c, 2*a*p-2*b*q]

        m = chirped_gaussian(chirp=2.)
        solution = solve_ivp(rhs, (0., .45), [m["q"], m["p"], m["c"]],
                             method="DOP853", rtol=2e-11, atol=2e-12)
        self.assertTrue(solution.success)
        q, p, c = solution.y[:, -1]
        self.assertGreater(p, 500.)
        self.assertAlmostEqual(energy(q, p, 3*q*q), 1.5, places=7)
        self.assertAlmostEqual(q*p-c*c, .25, places=7)
        with self.assertRaises(ValueError):
            collapse_time(math.sqrt(2))

    def test_pure_even_tails_break_moment_closure(self):
        rows = [even_coherent_tail(scale) for scale in (4., 16., 64., 256.)]
        for row in rows:
            scale = row["scale"]
            self.assertLess(row["energy"], .67)
            self.assertLess(row["default_square_energy"], .92)
            self.assertLess(row["q"], .51)
            self.assertLess(row["p"], .511)
            self.assertLess(row["fourth"], .77)
            self.assertAlmostEqual(row["mixed31"], .01*scale+.015/scale, places=7)
            self.assertGreater(one_site_gate(row["q"], row["energy"], .2)["kinetic_gap"], .25)
        self.assertGreater(abs(rows[-1]["p_derivative"]), 4.)
        self.assertGreater(abs(rows[-1]["default_square_p_derivative"]), 4.)
        self.assertGreater(rows[-1]["mixed31"]/rows[0]["mixed31"], 50.)


if __name__ == "__main__":
    unittest.main()
