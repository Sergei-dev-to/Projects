import unittest
import numpy as np
from numpy.testing import assert_allclose

from fuzzy_sphere_physical_modes import gradient, hessian_action, inner, reduced_kinetic
from fuzzy_sphere_quantum_chart import chart, geometry, laplacian, matrices, sphere_point
from bmn_orbit_source_gate import su2_generators


class FuzzySphereQuantumChartTests(unittest.TestCase):
    def test_jacobian_and_metric_from_full_coordinate_change(self):
        rng = np.random.default_rng(63)
        for n in (2, 3):
            c = chart(n)
            q = sphere_point(c, .8)+.03*rng.normal(size=len(c['matrices']))
            g = geometry(c, q)
            gx = np.einsum('p,pdg->dg', q, c['gauge_derivatives'])
            full_jacobian = np.column_stack((c['e'], gx))
            _, logdet = np.linalg.slogdet(full_jacobian.T @ full_jacobian)
            self.assertAlmostEqual(logdet/2, g['log_mu'], places=12)
            orbit = gx.T @ gx
            direct_metric = np.eye(len(q))-g['b'] @ np.linalg.solve(orbit, g['b'].T)
            assert_allclose(g['metric'], direct_metric, atol=2e-14)
            velocity = rng.normal(size=len(q))
            reduced = reduced_kinetic(matrices(c, q), matrices(c, velocity))
            self.assertAlmostEqual(velocity @ g['metric'] @ velocity/2,
                                   reduced['kinetic'], places=12)

    def test_jacobian_homogeneity_and_sphere_radial_drift(self):
        for n in (2, 3, 4):
            c = chart(n)
            q = sphere_point(c, .73)
            g = geometry(c, q)
            rank = n*n-1
            self.assertAlmostEqual(geometry(c, 1.3*q)['log_mu']-g['log_mu'],
                                   rank*np.log(1.3), places=12)
            expected = np.zeros_like(q)
            expected[0] = rank/q[0]
            assert_allclose(g['log_gradient'], expected, atol=2e-14)
            assert_allclose(g['drift'], expected, atol=3e-14)
            assert_allclose(g['inverse_metric'], np.eye(len(q)), atol=1e-14)

    def test_reduced_laplacian_matches_ambient_radial_polynomials(self):
        rng = np.random.default_rng(163)
        for n in (2, 3):
            c = chart(n)
            q = sphere_point(c, .8)+.08*rng.normal(size=len(c['matrices']))
            p, d = len(q), 3*(n*n-1)
            self.assertAlmostEqual(laplacian(c, q, 2*q, 2*np.eye(p)), 2*d, places=11)
            r2 = q @ q
            self.assertAlmostEqual(laplacian(c, q, 4*r2*q,
                                            8*np.outer(q, q)+4*r2*np.eye(p)),
                                   4*(d+2)*r2, places=10)
            self.assertNotEqual(2*p, 2*d)

    def test_reduced_laplacian_matches_full_flux_potential(self):
        rng = np.random.default_rng(763)
        for n in (2, 3):
            c = chart(n)
            q = sphere_point(c, .81)+.07*rng.normal(size=len(c['matrices']))
            x = matrices(c, q)
            alpha = 1.13
            grad = np.asarray([inner(v, gradient(x, alpha)) for v in c['matrices']])
            hess = np.asarray([[inner(a, hessian_action(x, b, alpha))
                                for b in c['matrices']] for a in c['matrices']])
            self.assertAlmostEqual(laplacian(c, q, grad, hess), 4*n*inner(x, x), places=10)

    def test_drift_against_finite_difference_divergence(self):
        rng = np.random.default_rng(873)
        c = chart(2)
        q = sphere_point(c, .81)+.05*rng.normal(size=len(c['matrices']))
        g = geometry(c, q)
        eps = 1e-5
        numerical = np.zeros(len(q))
        for j in range(len(q)):
            shift = np.eye(len(q))[j]*eps
            plus, minus = geometry(c, q+shift), geometry(c, q-shift)
            numerical += (np.exp(plus['log_mu']-g['log_mu'])*plus['inverse_metric'][j]
                          -np.exp(minus['log_mu']-g['log_mu'])*minus['inverse_metric'][j])/(2*eps)
        assert_allclose(g['drift'], numerical, atol=3e-9)

    def test_invariant_oscillator_ground_state_uses_ambient_dimension(self):
        rng = np.random.default_rng(573)
        for n in (2, 3):
            c = chart(n)
            q = sphere_point(c, .81)+.05*rng.normal(size=len(c['matrices']))
            divided_laplacian = laplacian(c, q, -q, np.outer(q, q)-np.eye(len(q)))
            self.assertAlmostEqual((-divided_laplacian+q@q)/(2*n),
                                   3*(n*n-1)/(2*n), places=11)

    def test_su2_symmetric_matrix_jacobian_and_complete_scalar(self):
        rng = np.random.default_rng(773)
        c = chart(2)
        q0 = sphere_point(c, 1.)
        q = q0+.06*rng.normal(size=len(q0))
        l = su2_generators(2)
        x = matrices(c, q)
        symmetric = np.asarray([[inner(a, np.sqrt(2)*b) for b in l] for a in x])
        assert_allclose(symmetric, symmetric.T, atol=1e-14)
        fp_symmetric = np.trace(symmetric)*np.eye(3)-symmetric
        ratio = np.linalg.det(fp_symmetric)/(np.sqrt(2)**3)
        self.assertAlmostEqual(np.exp(geometry(c, q)['log_mu']-geometry(c, q0)['log_mu']),
                               ratio, places=13)
        for kappa in (.7, 1., 1.3):
            scalar = geometry(c, sphere_point(c, kappa))['flat_measure_scalar']
            self.assertAlmostEqual(scalar, -3/(16*kappa*kappa), places=13)
            self.assertNotAlmostEqual(scalar, 1/(8*kappa*kappa), places=10)

    def test_flat_measure_scalar_by_direct_conjugation(self):
        rng = np.random.default_rng(973)
        c = chart(2)
        q = sphere_point(c, .81)+.05*rng.normal(size=len(c['matrices']))
        g = geometry(c, q)
        eps = 1e-4
        def divided_wave(point):
            return np.exp(-(geometry(c, point)['log_mu']-g['log_mu'])/2)
        shifts = np.eye(len(q))*eps
        grad = np.asarray([(divided_wave(q+s)-divided_wave(q-s))/(2*eps) for s in shifts])
        hess = np.empty((len(q), len(q)))
        for a, sa in enumerate(shifts):
            hess[a, a] = (divided_wave(q+sa)+divided_wave(q-sa)-2)/eps**2
            for b in range(a):
                sb = shifts[b]
                hess[a, b] = hess[b, a] = (divided_wave(q+sa+sb)+divided_wave(q-sa-sb)
                                           -divided_wave(q+sa-sb)-divided_wave(q-sa+sb))/(4*eps**2)
        self.assertAlmostEqual(-laplacian(c, q, grad, hess)/(2*c['n']),
                               g['flat_measure_scalar'], delta=2e-7)


if __name__ == '__main__':
    unittest.main()
