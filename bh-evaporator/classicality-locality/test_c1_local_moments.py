import unittest

import numpy as np
from numpy.testing import assert_allclose

from c1_local_moments import (classical_window, edge_moments, local_operators,
                              moment_statistics, two_edge_stress)
from c1_spatial_export import evolve, initial_orbitals


class LocalMomentTests(unittest.TestCase):
    def test_uniform_sea_against_plane_wave_spectrum(self):
        hbar, sites = .2, 128
        x, v = initial_orbitals(sites, hbar, amplitude=0)
        operators = local_operators(x, hbar)
        for a in operators:
            assert_allclose(a.toarray(), a.toarray().conj().T, atol=0)
        m, c = moment_statistics(v, operators, hbar)
        k = np.arange(-5, 6)
        dx = 2*np.pi/sites
        expected = hbar*np.array([len(k), 0, np.sum((hbar*np.sin(k*dx)/dx)**2)])
        assert_allclose(m, expected, atol=2e-14)
        self.assertGreaterEqual(np.linalg.eigvalsh(c)[0], -1e-13)

    def test_covariance_against_many_body_operators(self):
        rng = np.random.default_rng(853)
        v, _ = np.linalg.qr(rng.normal(size=(5, 2))+1j*rng.normal(size=(5, 2)))
        basis = [s for s in range(32) if s.bit_count() == 2]
        lookup = {s: i for i, s in enumerate(basis)}
        state = np.array([np.linalg.det(v[[i for i in range(5) if s >> i & 1]]) for s in basis])
        operators = []
        lifted = []
        for _ in range(3):
            a = rng.normal(size=(5, 5))+1j*rng.normal(size=(5, 5))
            a = (a+a.conj().T)/2
            operators.append(a)
            aa = np.zeros((len(basis), len(basis)), complex)
            for column, s in enumerate(basis):
                for j in range(5):
                    if not s >> j & 1:
                        continue
                    removed = s ^ (1 << j)
                    sign = (-1)**((s & ((1 << j)-1)).bit_count())
                    for i in range(5):
                        if removed >> i & 1:
                            continue
                        final = removed | (1 << i)
                        factor = sign*(-1)**((removed & ((1 << i)-1)).bit_count())
                        aa[lookup[final], column] += factor*a[i, j]
            lifted.append(aa)
        m, c = moment_statistics(v, operators, 1/(2*np.pi))
        expected = np.array([np.vdot(state, a@state).real for a in lifted])
        cov = np.array([[np.vdot(a@state, b@state).real for b in lifted] for a in lifted])
        assert_allclose(m, expected, atol=1e-13)
        assert_allclose(c, cov-np.outer(expected, expected), atol=1e-13)

    def test_two_edge_identity_and_multi_edge_excess(self):
        rng = np.random.default_rng(11)
        for _ in range(30):
            edges = np.sort(rng.normal(size=6))
            m = edge_moments(edges[:2])
            self.assertAlmostEqual(m[2], two_edge_stress(m[0], m[1]), delta=2e-13)
            m = edge_moments(edges)
            self.assertGreater(m[2], two_edge_stress(m[0], m[1]))
        with self.assertRaises(ValueError):
            edge_moments([0, 1, 2])

    def test_locality_and_reflection(self):
        hbar = .1
        x, v = initial_orbitals(256, hbar, sign=-1)
        v = evolve(v, hbar, .5)
        left = local_operators(x, hbar, center=-1.4, width=.65)
        right = local_operators(x, hbar, center=1.4, width=.65)
        for a in left:
            for b in right:
                self.assertEqual((a@b-b@a).nnz, 0)
        ml, cl = moment_statistics(v, left, hbar)
        mr, cr = moment_statistics(v, right, hbar)
        parity = np.array([1, -1, 1])
        assert_allclose(ml, parity*mr, atol=1e-12)
        assert_allclose(cl, parity[:, None]*cr*parity[None, :], atol=1e-12)

    def test_pointwise_not_averaged_closure(self):
        m, closure = classical_window(.5, -1, center=1.4, width=.65)
        self.assertGreater(m[2]-closure, .45)
        self.assertGreater(abs(closure-two_edge_stress(m[0], m[1])), .01)
        m, closure = classical_window(.5, 1)
        self.assertAlmostEqual(m[2], closure, delta=1e-12)

    def test_locally_resolved_extra_stress(self):
        hbar = .00625
        x, v = initial_orbitals(8192, hbar, sign=-1)
        m, c = moment_statistics(evolve(v, hbar, .5),
                                 local_operators(x, hbar, center=1.4, width=.65), hbar)
        _, closure = classical_window(.5, -1, center=1.4, width=.65)
        distance = m[2]-closure-.1
        self.assertGreater(distance, 0)
        cantelli = c[2, 2]/(c[2, 2]+distance**2)
        self.assertLess(cantelli, .04)


if __name__ == "__main__":
    unittest.main()
