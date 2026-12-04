import unittest
import numpy as np
from numpy.testing import assert_allclose
from scipy.integrate import quad
from scipy.stats import norm

from fuzzy_sphere_receiver_covariance import (batch_hessian, plateau_jacobian,
    prepare, diagnostics, receiver_gradients, evolve, gaussian_chart,
    pure_gaussian_fidelity, variance_error, smooth_window_error, compare)
from fuzzy_sphere_physical_modes import hessian_action, hermitian_basis, inner, comm
from fuzzy_sphere_smooth_preparation import flow
from fuzzy_sphere_receiver_admission import block_smearing


class ReceiverCovarianceTests(unittest.TestCase):
    def test_batched_hessian_against_native_matrix_action(self):
        rng = np.random.default_rng(358)
        for n in (2, 4):
            x = rng.normal(size=(3, n, n))+1j*rng.normal(size=(3, n, n))
            x += x.conj().transpose(0, 2, 1)
            a = rng.normal(size=(5, 3, n, n))+1j*rng.normal(size=(5, 3, n, n))
            a += a.conj().transpose(0, 1, 3, 2)
            assert_allclose(batch_hessian(x, a, .7),
                            [hessian_action(x, v, .7) for v in a], atol=2e-13)

    def test_canonical_preparation_jacobian_against_smooth_flow(self):
        x = np.diag([-1.5, -.5, .5, 1.5]).astype(complex)
        basis = hermitian_basis(4)
        exact = plateau_jacobian(x, (1, 2), .1)
        step = 1e-5
        columns = []
        for a in basis:
            d = (flow(x+step*a, .1)[0]-flow(x-step*a, .1)[0])/(2*step)
            columns.append([np.trace(b @ d).real for b in basis])
        assert_allclose(exact, np.asarray(columns).T, atol=2e-9)

    def test_receiver_momentum_gradient_and_gauge_invariance(self):
        m = prepare(n=4, strain=(1, 2))
        x = m['initial'][0]
        rng = np.random.default_rng(743)
        p = rng.normal(size=x.shape)+1j*rng.normal(size=x.shape)
        p += p.conj().transpose(0, 2, 1)
        qg, pgx, pgp, means = receiver_gradients(x, p, (0, 3))
        self.assertAlmostEqual(inner(qg, pgp), 1.)
        for t in hermitian_basis(4)[:3]:
            dx = 1j*np.asarray([comm(t, a) for a in x])
            dp = 1j*np.asarray([comm(t, a) for a in p])
            self.assertAlmostEqual(inner(pgx, dx)+inner(pgp, dp), 0., places=11)
        dx = rng.normal(size=x.shape)
        dx += dx.transpose(0, 2, 1)
        def receiver_p(y):
            a = block_smearing(y[2], (0, 3))
            return np.trace(a @ p[0]).real/np.trace(a @ a).real
        step = 1e-5
        assert_allclose(inner(pgx, dx), (receiver_p(x+step*dx)-receiver_p(x-step*dx))/(2*step), atol=1e-8)

    def test_initial_matching_and_physical_chart(self):
        models = [prepare(epsilon=s*.03) for s in (-1, 1)]
        data = [diagnostics(m, m['initial']) for m in models]
        assert_allclose(data[0]['covariance'], data[1]['covariance'], atol=2e-13)
        for m, d in zip(models, data):
            self.assertLess(d['symplectic_error'], 1e-12)
            self.assertLess(d['tangent_gauss_error'], 1e-11)
            self.assertAlmostEqual(d['receiver_bracket'], 1., places=12)
            g = gaussian_chart(m, m['initial'])
            self.assertLess(g['canonical_error'], 1e-11)
            self.assertAlmostEqual(pure_gaussian_fidelity(g, g), 1., places=11)

    def test_unstrained_vacuum_is_stationary(self):
        r = evolve(prepare(n=4, epsilon=0., strain=(1, 2)),
                   scaled_times=(0., .2, .4), receiver=(0, 3), rtol=1e-9)
        for d in r['samples']:
            assert_allclose(d['covariance'], r['samples'][0]['covariance'], atol=1e-8)
            self.assertLess(d['tangent_gauss_error'], 1e-9)
            self.assertGreaterEqual(d['symplectic_eigenvalue'], .5-1e-9)

    def test_transported_covariance_preserves_constraints_and_uncertainty(self):
        r = evolve(prepare(n=4, epsilon=.03, strain=(1, 2)),
                   scaled_times=(0., .2, .4), receiver=(0, 3), rtol=1e-9, include_gaussians=True)
        for d, g in zip(r['samples'], r['gaussians']):
            self.assertLess(d['symplectic_error'], 1e-8)
            self.assertLess(d['tangent_gauss_error'], 1e-8)
            self.assertAlmostEqual(d['receiver_bracket'], 1., places=7)
            self.assertGreaterEqual(d['symplectic_eigenvalue'], .5-1e-8)
            self.assertLess(g['canonical_error'], 1e-8)

    def test_variance_readout_error_and_gaussian_overlap(self):
        numerical = quad(lambda x: min(norm.pdf(x), norm.pdf(x, scale=2))/2,
                         -np.inf, np.inf, epsabs=1e-10)[0]
        self.assertAlmostEqual(variance_error(1., 4.), numerical, places=8)
        self.assertEqual(variance_error(1., 1.), .5)
        a = dict(mean=np.asarray([0., 0.]), covariance=np.eye(2)/2)
        b = dict(mean=np.asarray([1., 0.]), covariance=np.eye(2)/2)
        self.assertAlmostEqual(pure_gaussian_fidelity(a, b), np.exp(-.5))

    def test_smooth_window_optimization(self):
        from scipy.optimize import minimize_scalar
        for ratio in (1.001, 2., 10.):
            def error(log_width2):
                width2 = np.exp(log_width2)
                return .5-abs(np.sqrt(width2/(width2+1))-
                             np.sqrt(width2/(width2+ratio)))/2
            optimum = minimize_scalar(error, bounds=(-8., 8.), method='bounded')
            self.assertAlmostEqual(smooth_window_error(1., ratio), optimum.fun, places=12)
            self.assertGreaterEqual(optimum.fun, variance_error(1., ratio))
        self.assertEqual(smooth_window_error(1., 1.), .5)

    def test_overlap_drift_is_not_integrator_error(self):
        comparisons = []
        for tolerance in (1e-8, 1e-10):
            branches = [evolve(prepare(n=4, epsilon=s*.03, strain=(1, 2)),
                scaled_times=(0., .4), receiver=(0, 3), rtol=tolerance,
                include_gaussians=True) for s in (-1, 1)]
            comparisons.append(compare(*branches))
        for result in comparisons:
            drift = result[-1]['approximate_global_fidelity']-result[0]['approximate_global_fidelity']
            self.assertGreater(abs(drift), 7e-4)
        self.assertAlmostEqual(comparisons[0][-1]['approximate_global_fidelity'],
                               comparisons[1][-1]['approximate_global_fidelity'], places=7)


if __name__ == '__main__':
    unittest.main()
