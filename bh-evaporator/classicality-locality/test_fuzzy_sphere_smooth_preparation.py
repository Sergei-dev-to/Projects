import unittest
import numpy as np
from numpy.testing import assert_allclose
from scipy.linalg import expm

from fuzzy_sphere_smooth_preparation import (smooth_step, window, eigen_velocity,
    smearing, flow, pullback_value)
from fuzzy_sphere_physical_modes import hermitian_basis
from fuzzy_sphere_receiver_admission import block_smearing


class SmoothPreparationTests(unittest.TestCase):
    def test_window_plateau_derivative_and_empty_support(self):
        x = np.asarray([-1.1, -.91, -.5, .5, .87, 1.1])
        f, derivative = window(x)
        step = 1e-6
        numeric = (window(x+step)[0]-window(x-step)[0])/(2*step)
        assert_allclose(derivative, numeric, atol=2e-8)
        assert_allclose(f[[0, 2, 3, 5]], [0., 1., 1., 0.])
        assert_allclose(eigen_velocity([-3., 2.])[0], 0.)
        self.assertEqual(eigen_velocity([-3., 2.])[1], 0.)
        extreme = np.asarray([np.nextafter(0., 1.), 1e-200, np.nextafter(1., 0.)])
        self.assertTrue(np.all(np.isfinite(smooth_step(extreme)[1])))

    def test_plateau_reproduces_rank_strain(self):
        x = np.diag(np.arange(6)-2.5)
        a = block_smearing(x, (2, 3))
        assert_allclose(smearing(x), a, atol=1e-14)
        y, _ = flow(x, .1)
        assert_allclose(y, x+np.expm1(.1)*a, atol=1e-11)

    def test_trace_reversibility_and_covariance_in_ramp(self):
        x = np.diag([-1.4, -.9, .55, 1.75]).astype(complex)
        rng = np.random.default_rng(873)
        a = rng.normal(size=(4, 4))+1j*rng.normal(size=(4, 4))
        rotation = expm(.2j*(a+a.conj().T))
        y, jac = flow(x, .7)
        back, reverse_jac = flow(y, -.7)
        assert_allclose(back, x, atol=3e-10)
        self.assertAlmostEqual(np.trace(y).real, np.trace(x).real, places=12)
        self.assertAlmostEqual(jac+reverse_jac, 0., places=8)
        rotated, rotated_jac = flow(rotation @ x @ rotation.conj().T, .7)
        assert_allclose(rotated, rotation @ y @ rotation.conj().T, atol=2e-10)
        self.assertAlmostEqual(jac, rotated_jac, places=9)

    def test_disjoint_smearings_are_unchanged_beyond_plateau(self):
        x = np.diag([-2.5, -1.5, -.85, .65, 1.65, 2.5])
        y, _ = flow(x, 2.)
        for bounds in ((-3., -1.), (1., 3.)):
            assert_allclose(smearing(y, bounds), smearing(x, bounds), atol=1e-12)
        self.assertGreater(np.linalg.norm(y-x), .01)

    def test_cartesian_jacobian_including_offdiagonal_directions(self):
        x = np.diag([-.87, .33, .54]).astype(complex)
        basis = hermitian_basis(3)
        y, log_jac = flow(x, .2)
        step = 1e-5
        columns = []
        for t in basis:
            plus = flow(x+step*t, .2)[0]
            minus = flow(x-step*t, .2)[0]
            derivative = (plus-minus)/(2*step)
            columns.append([np.trace(s @ derivative).real for s in basis])
        sign, numeric = np.linalg.slogdet(np.asarray(columns).T)
        self.assertGreater(sign, 0.)
        self.assertAlmostEqual(log_jac, numeric, places=7)

    def test_degenerate_spectrum_remains_regular(self):
        x = np.diag([-.5, -.5, 1.])
        y, jac = flow(x, .5)
        assert_allclose(y, x, atol=1e-14)
        self.assertTrue(np.isfinite(jac))

    def test_unitary_pullback_group_law_and_inverse(self):
        x = np.diag([-.87, .33, .54]).astype(complex)
        psi = lambda y: np.exp((-.3+.2j)*np.trace(y @ y).real)
        evolved = lambda y: pullback_value(psi, y, .2)
        assert_allclose(pullback_value(evolved, x, .3), pullback_value(psi, x, .5), atol=2e-9)
        assert_allclose(pullback_value(evolved, x, -.2), psi(x), atol=2e-9)


if __name__ == '__main__':
    unittest.main()
