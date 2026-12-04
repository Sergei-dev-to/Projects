import unittest
import numpy as np
from numpy.testing import assert_allclose

from fuzzy_sphere_initial_residual import (preparation, residual_at, sample,
    cubic_tensor, cubic_gaussian_variance, cubic_leakage)
from fuzzy_sphere_physical_modes import potential
from fuzzy_sphere_quantum_chart import geometry, matrices, sphere_point


class InitialResidualTests(unittest.TestCase):
    def test_residual_against_native_weighted_divergence(self):
        p = preparation(n=2)
        c = p['chart']
        q = p['mean']+np.linspace(-.03, .04, len(p['mean']))
        def phi(x):
            dx = x-p['mean']
            return np.exp(-.5*dx @ p['precision'] @ dx)
        def flux(x):
            g = geometry(c, x)
            psi = phi(x)*np.exp(-g['log_mu']/2)
            grad = -p['precision'] @ (x-p['mean'])-.5*g['log_gradient']
            return np.exp(g['log_mu'])*psi*(g['inverse_metric'] @ grad)
        eps = 2e-5
        divergence = 0.
        for j in range(len(q)):
            step = np.eye(len(q))[j]*eps
            divergence += (flux(q+step)[j]-flux(q-step)[j])/(2*eps)
        g = geometry(c, q)
        native = -divergence/(2*p['n']*np.exp(g['log_mu']/2)*phi(q))
        native += p['n']*potential(matrices(c, q), p['alpha'])
        grad = -p['precision'] @ (q-p['mean'])
        leading = -(grad @ grad-np.trace(p['precision']))/(2*p['n'])
        kappa = q[0]/c['radial_norm']
        k = kappa**2*p['ka']+p['alpha']*kappa*p['kb']
        leading += p['n']*(potential(matrices(c, sphere_point(c, kappa)), p['alpha'])
                           +.5*q[1:] @ k @ q[1:])
        assert_allclose(sum(residual_at(p, q)), native-leading, atol=2e-7)

    def test_nonradial_potential_remainder_is_cubic_plus_quartic(self):
        p = preparation(n=3)
        direction = np.random.default_rng(42).normal(size=len(p['mean']))*.05
        direction[0] = 0
        def remainder(t):
            return residual_at(p, p['mean']+t*direction)[2]
        cubic = (remainder(1)-remainder(-1))/2
        quartic = (remainder(1)+remainder(-1))/2
        for t in (-2., .3, 1.5):
            assert_allclose(remainder(t), cubic*t**3+quartic*t**4, atol=2e-12)

    def test_sampling_discloses_excluded_points(self):
        r = sample(preparation(n=2), count=24, seed=71, core=.3)
        self.assertEqual(r['accepted']+r['excluded'], 24)
        self.assertGreater(r['excluded'], 0)
        self.assertIn('no norm', r['interpretation'])
        for d in r['conditional_local_diagnostics'].values():
            self.assertGreaterEqual(d['rms']+1e-14, d['centered_rms'])

    def test_cubic_tensor_symmetry_and_potential_polarization(self):
        p = preparation(n=3)
        kappa = p['mean'][0]/p['chart']['radial_norm']
        t = cubic_tensor(p, kappa)
        assert_allclose(t, t.transpose(1, 0, 2), atol=2e-13)
        assert_allclose(t, t.transpose(0, 2, 1), atol=2e-13)
        a = np.random.default_rng(317).normal(size=t.shape[0])*.04
        dq = np.concatenate(([0.], a))
        odd = (residual_at(p, p['mean']+dq)[2]-residual_at(p, p['mean']-dq)[2])/2
        assert_allclose(odd, p['n']*np.einsum('ijk,i,j,k->', t, a, a, a)/6,
                        atol=5e-13)

    def test_wick_cubic_variance_against_tensor_gaussian_quadrature(self):
        from itertools import product
        from numpy.polynomial.hermite import hermgauss
        p = preparation(n=2)
        t = cubic_tensor(p, p['mean'][0]/p['chart']['radial_norm'])
        covariance = np.linalg.inv(2*p['precision'])[1:, 1:]
        root = np.linalg.cholesky(covariance)
        nodes, weights = hermgauss(4)
        indices = np.asarray(list(product(range(4), repeat=t.shape[0])))
        a = np.sqrt(2)*nodes[indices] @ root.T
        w = np.prod(weights[indices]/np.sqrt(np.pi), axis=1)
        v = np.einsum('ijk,si,sj,sk->s', t, a, a, a)/6
        assert_allclose(w @ (v*v), cubic_gaussian_variance(t, covariance), atol=1e-13)
        self.assertGreater(cubic_leakage(p)['cubic_action_norm'], 0.)


if __name__ == '__main__':
    unittest.main()
