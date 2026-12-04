import unittest
import numpy as np
from numpy.testing import assert_allclose
from scipy.linalg import expm

from bmn_orbit_source_gate import su2_generators
from fuzzy_sphere_physical_modes import (
    comm, gradient, hermitian_basis, hessian_action, inner, physical_modes,
    potential, sphere_hessian_action,
    thermal_force, thermal_spinodal,
    reduced_kinetic,
)


class FuzzySpherePhysicalModesTests(unittest.TestCase):
    def test_basis_and_direct_potential_derivatives(self):
        rng = np.random.default_rng(937)
        for n in (2, 3, 4):
            b = hermitian_basis(n)
            assert_allclose([[inner(a, c) for c in b] for a in b],
                            np.eye(n*n-1), atol=1e-14)
            assert_allclose(np.trace(b, axis1=1, axis2=2), 0, atol=1e-14)
            x = np.einsum('ia,ajk->ijk', rng.normal(size=(3, len(b))), b)
            a = np.einsum('ia,ajk->ijk', rng.normal(size=(3, len(b))), b)
            a /= np.sqrt(inner(a, a))
            eps, alpha = 1e-4, .73
            derivative = (potential(x+eps*a, alpha)-potential(x-eps*a, alpha))/(2*eps)
            self.assertAlmostEqual(derivative, inner(gradient(x, alpha), a), places=7)
            curvature = (potential(x+eps*a, alpha)+potential(x-eps*a, alpha)
                         - 2*potential(x, alpha))/eps**2
            self.assertAlmostEqual(curvature, inner(a, hessian_action(x, a, alpha)),
                                   delta=2e-5)
            assert_allclose((gradient(x+eps*a, alpha)-gradient(x-eps*a, alpha))/(2*eps),
                            hessian_action(x, a, alpha), atol=1e-8)

    def test_analytic_hessian_and_radial_normalization(self):
        rng = np.random.default_rng(731)
        for n in (2, 3, 4):
            l = np.asarray(su2_generators(n))
            b = hermitian_basis(n)
            a = np.einsum('ia,ajk->ijk', rng.normal(size=(3, len(b))), b)
            k, alpha = .71, 1.13
            assert_allclose(hessian_action(k*l, a, alpha),
                            sphere_hessian_action(l, a, k, alpha), atol=2e-14)
            assert_allclose(gradient(k*l, alpha), 2*k*k*(k-alpha)*l, atol=2e-14)
            mass = n*n*(n*n-1)/4
            self.assertAlmostEqual(n*inner(l, l), mass)
            self.assertAlmostEqual(n*potential(k*l, alpha),
                                   mass*(k**4/2-2*alpha*k**3/3))

    def test_physical_spectrum_and_gauss_count(self):
        for n in (2, 3, 4):
            for k in (.6, 2/3, 1., 1.3):
                m = physical_modes(n, k)
                self.assertEqual(m['physical'].shape, (2*(n*n-1),)*2)
                assert_allclose(m['eigenvalues'], m['expected'], atol=6e-14)
                assert_allclose(m['gauge'].T @ m['transverse'], 0, atol=1e-14)
                assert_allclose(m['hessian'], m['hessian'].T, atol=1e-14)
                assert_allclose(m['hessian'] @ m['gauge'],
                                2*k*(k-1)*m['gauge'], atol=2e-14)

    def test_radial_soft_mode_is_not_a_nonradial_gap_closure(self):
        for n in (2, 3, 4):
            m = physical_modes(n, 2/3)
            assert_allclose(m['hessian'] @ m['radial'], 0, atol=1e-14)
            q = m['nonradial']
            self.assertAlmostEqual(np.linalg.eigvalsh(q.T @ m['hessian'] @ q)[0], 4/3)
            self.assertEqual(np.count_nonzero(abs(m['eigenvalues']) < 1e-12), 1)

    def test_off_shell_gauge_orbit_curvature_cancellation(self):
        l = np.asarray(su2_generators(3))
        x, alpha = .71*l, 1.13
        t = hermitian_basis(3)[3]
        a = 1j*np.asarray([comm(t, y) for y in x])
        acceleration = -np.asarray([comm(t, comm(t, y)) for y in x])
        self.assertAlmostEqual(inner(a, hessian_action(x, a, alpha))
                               + inner(gradient(x, alpha), acceleration), 0, places=13)
        u = expm(.23j*t)
        rotated = np.asarray([u @ y @ u.conj().T for y in x])
        self.assertAlmostEqual(potential(rotated, alpha), potential(x, alpha), places=13)

    def test_thermal_spinodal_limits_and_nonradial_gap(self):
        zero = thermal_spinodal(0)
        self.assertAlmostEqual(zero['alpha'], 9**(1/3), places=12)
        self.assertAlmostEqual(zero['ratio'], 2/3, places=12)
        hot = thermal_spinodal(1e6)
        self.assertAlmostEqual(hot['ratio'], 3/4, places=9)
        self.assertAlmostEqual(hot['alpha']/(1024e6/27)**.25, 1., places=9)
        for temperature in (0., .1, 1., 10., 1e3):
            s = thermal_spinodal(temperature)
            self.assertGreaterEqual(s['ratio'], 2/3-1e-12)
            self.assertLessEqual(s['ratio'], 3/4+1e-12)
            self.assertAlmostEqual(s['effective_curvature'], 0., delta=1e-10)
            m = physical_modes(3, s['kappa'], s['alpha'])
            q = m['nonradial']
            self.assertAlmostEqual(np.linalg.eigvalsh(q.T @ m['hessian'] @ q)[0],
                                   s['minimum_nonradial_curvature'], delta=1e-10)
            self.assertGreater(s['minimum_nonradial_curvature'], 0)

    def test_thermal_force_derivative(self):
        for temperature in (.1, 1., 10.):
            k, eps = 1.3, 1e-5
            numerical = (thermal_force(k+eps, temperature)[0]
                         - thermal_force(k-eps, temperature)[0])/(2*eps)
            self.assertAlmostEqual(numerical, thermal_force(k, temperature)[1],
                                   delta=3e-9)

    def test_moving_radial_gauss_reduction_starts_at_fourth_order(self):
        rng = np.random.default_rng(324)
        m = physical_modes(3, .8)
        q, vectors = m['nonradial'], m['vectors']
        a = np.einsum('a,aijk->ijk', q @ rng.normal(size=q.shape[1]), vectors)
        v = np.einsum('a,aijk->ijk', q @ rng.normal(size=q.shape[1]), vectors)
        a /= np.sqrt(inner(a, a))
        v /= np.sqrt(inner(v, v))
        l = np.asarray(su2_generators(3))
        corrections = []
        for eps in (.002, .001, .0005):
            x = .8*l+eps*a
            r = reduced_kinetic(x, .13*l+eps*v)
            assert_allclose(r['gauss_residual'], 0, atol=1e-15)
            self.assertAlmostEqual(r['kinetic'], r['unreduced']-r['correction'], places=14)
            self.assertAlmostEqual(r['unreduced'], .13**2*inner(l, l)/2+eps**2/2,
                                   places=14)
            self.assertGreater(r['correction'], 0.)
            corrections.append(r['correction']/eps**4)
            radial = reduced_kinetic(x, .13*l)
            self.assertLess(radial['correction'], 1e-28)
        assert_allclose(corrections, corrections[-1], rtol=.003)


if __name__ == '__main__':
    unittest.main()
