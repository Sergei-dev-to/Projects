import unittest

import numpy as np

from ctm_saddle_locality import (circle_saddle, constraints, deformation,
                                fixed_coordinate_gauge_residual, gauge_tangent,
                                saddle_nullspace, separated_packets)


class CTMSaddleLocalityTests(unittest.TestCase):
    def test_orbit_saddle_and_constraints(self):
        for cutoff in (2, 4, 6):
            m = circle_saddle(cutoff)
            self.assertTrue(m["replicas_exact"])
            v = m["orbit"]
            np.testing.assert_allclose(np.sum(v*v, axis=1), 1, atol=1e-13)
            np.testing.assert_allclose(np.einsum("abc,ib,ic->ia", m["P"], v, v),
                                       m["eigenvalue"]*v, atol=1e-12)
            h, j = constraints(m["Q"], m["P"], m["Lambda"])
            np.testing.assert_allclose(h, 0, atol=1e-11)
            np.testing.assert_allclose(j, 0, atol=1e-12)

    def test_cosmological_normalization_and_replica_rescaling(self):
        for cosmological in (.5, 4, 7):
            m = circle_saddle(2, cosmological=cosmological)
            count = len(m["orbit"])
            phi = m["orbit"]/count**(1/3)
            k = (27*cosmological/4)**(1/3)
            tilde = np.sqrt(k/3)/count**(1/3)
            np.testing.assert_allclose(k*np.sum(phi*phi, axis=1), 3*tilde**2)
            np.testing.assert_allclose(np.einsum("abc,ib,ic->ia", m["P"], phi, phi),
                                       (2*k*tilde/3)*phi, atol=1e-12)
            np.testing.assert_allclose(np.einsum("ia,ib,ic->abc", phi, phi, phi),
                                       m["Q"], atol=1e-13)

    def test_zero_mean_deformation_is_global_wedge(self):
        rng = np.random.default_rng(8197)
        for cutoff in (2, 4, 6):
            m = circle_saddle(cutoff)
            u, v = rng.normal(size=(2, 2*cutoff+1))
            u[0] = v[0] = 0
            expected = (m["b"]**2+2*m["Lambda"])*(np.outer(u, v)-np.outer(v, u))
            np.testing.assert_allclose(deformation(m["P"], u, v, m["Lambda"]),
                                       expected, atol=1e-11)

    def test_remote_block_survives_packet_localization(self):
        leaks = []
        for cutoff in (8, 16, 32, 64):
            result = separated_packets(cutoff)
            self.assertAlmostEqual(result["u"] @ result["v"], 0, places=12)
            leaks.append(result["left_leak"])
        self.assertTrue(all(a > b for a, b in zip(leaks, leaks[1:])))
        self.assertLess(abs(result["left_leak"]), 1e-12)
        self.assertAlmostEqual(result["cross_fraction"], 1/np.sqrt(2), places=10)

    def test_nullity_and_alternative_saddles(self):
        for cutoff, expected in ((1, 0), (2, 1), (4, 35)):
            m = circle_saddle(cutoff)
            null = saddle_nullspace(m["orbit"])
            self.assertEqual(len(null), expected)
            if not len(null):
                continue
            for strength in (-3., 1.):
                alternate = m["P"]+strength*null[0]
                np.testing.assert_allclose(np.einsum("abc,ib,ic->ia", alternate,
                                                     m["orbit"], m["orbit"]),
                                           m["eigenvalue"]*m["orbit"], atol=1e-11)
                h, j = constraints(m["Q"], alternate, m["Lambda"])
                np.testing.assert_allclose(h, 0, atol=1e-11)
                np.testing.assert_allclose(j, 0, atol=1e-12)

    def test_same_coordinate_data_different_unreduced_algebra(self):
        m = circle_saddle(2)
        alternate = m["P"]+saddle_nullspace(m["orbit"])[0]
        u, v = np.eye(5)[1:3]
        difference = (deformation(alternate, u, v, m["Lambda"])
                      - deformation(m["P"], u, v, m["Lambda"]))
        self.assertGreater(np.linalg.norm(difference), .01)

    def test_gauge_vectors_against_independent_symbolic_gradients(self):
        import sympy as sp
        from ctm_matter_closure import MatterClosure

        m = MatterClosure(2)
        fixed = dict(zip(m.q.values(), [1, 2, 3, 5]))
        fixed.update(dict(zip(m.p.values(), [2, -1, 4, 3])))
        fixed[m.cosmological] = 2
        q = np.empty((2,)*3)
        p = np.empty_like(q)
        for index in np.ndindex(q.shape):
            q[index] = fixed[m.tensor(m.q, *index)]
            p[index] = fixed[m.tensor(m.p, *index)]
        dq, dp = gauge_tangent(q, p, 2)
        generators = m.gravity+[m.rotation(sp.Matrix([[0, 1], [-1, 0]]))]
        for column, generator in enumerate(generators):
            for row, index in enumerate(np.ndindex(q.shape)):
                key = tuple(sorted(index))
                pair = m.pairs[m.keys.index(key)]
                expected_q = pair[2]*sp.diff(generator, pair[1])
                expected_p = -pair[2]*sp.diff(generator, pair[0])
                self.assertAlmostEqual(dq[row, column], float(expected_q.subs(fixed)))
                self.assertAlmostEqual(dp[row, column], float(expected_p.subs(fixed)))

    def test_alternative_saddle_not_fixed_coordinate_gauge_tangent(self):
        m = circle_saddle(2)
        direction = saddle_nullspace(m["orbit"])[0]
        for tolerance in (1e-8, 1e-10, 1e-12):
            self.assertGreater(fixed_coordinate_gauge_residual(m, direction, tolerance), .99)

    def test_input_validation(self):
        for cutoff in (0, -1, 1.5):
            with self.assertRaises(ValueError):
                circle_saddle(cutoff)
        for cosmological in (0, -1, np.nan):
            with self.assertRaises(ValueError):
                circle_saddle(cosmological=cosmological)


if __name__ == "__main__":
    unittest.main()
