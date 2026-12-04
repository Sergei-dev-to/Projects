import unittest
import numpy as np
from numpy.testing import assert_allclose
from scipy.linalg import expm

from fuzzy_sphere_mixed_response import (setup, observable, initial_position,
    finite_mixed, variational, taylor)
from fuzzy_sphere_physical_modes import inner, hessian_action
from fuzzy_sphere_receiver_admission import shape_gradient, shape_hessian, block_smearing


class MixedResponseTests(unittest.TestCase):
    def test_spectral_hessian_against_gradient_difference_and_gauge_rotation(self):
        m = setup()
        rng = np.random.default_rng(897)
        u, v = [rng.normal(size=m['x'].shape)+1j*rng.normal(size=m['x'].shape) for _ in range(2)]
        u, v = u+u.conj().transpose(0, 2, 1), v+v.conj().transpose(0, 2, 1)
        step = 1e-5
        numerical = inner((shape_gradient(m['x']+step*u, m['receiver'])
                           -shape_gradient(m['x']-step*u, m['receiver']))/(2*step), v)
        exact = shape_hessian(m['x'], u, v, m['receiver'])
        assert_allclose(exact, numerical, atol=2e-7)
        assert_allclose(exact, shape_hessian(m['x'], v, u, m['receiver']), atol=1e-12)
        rotation = expm(.1j*u[0])
        rotate = lambda x: np.asarray([rotation @ a @ rotation.conj().T for a in x])
        assert_allclose(exact, shape_hessian(rotate(m['x']), rotate(u), rotate(v), m['receiver']), atol=2e-12)

    def test_finite_strain_leaves_initial_receiver_and_emitter_smearing_unchanged(self):
        m = setup()
        for epsilon in (-.1, .1):
            x = initial_position(m, epsilon, .05)
            assert_allclose(block_smearing(x[2], m['receiver']),
                            block_smearing(m['x'][2], m['receiver']), atol=1e-14)
            assert_allclose(block_smearing(x[2], m['emitter']),
                            block_smearing(m['x'][2], m['emitter']), atol=1e-14)
            self.assertAlmostEqual(observable(x, m['receiver']), 0.)
            self.assertAlmostEqual(np.trace(x[2]).real, 0.)

    def test_force_second_derivative_is_symmetric(self):
        m = setup()
        x, u, v = m['x'], m['u'], m['v']
        mixed = lambda a, b: (hessian_action(x+a, b, 1.)-hessian_action(x-a, b, 1.))/2
        assert_allclose(mixed(u, v), mixed(v, u), atol=1e-14)

    def test_mixed_variational_response_against_full_trajectories(self):
        m = setup()
        times = (0., .2, .4, .6)
        exact = variational(m, times=times)
        for epsilon in (.002, .001):
            finite = finite_mixed(m, epsilon=epsilon, eta=epsilon, times=times, rtol=1e-11)
            assert_allclose(finite['mixed'], exact['mixed'], atol=3e-9, rtol=3e-5)
            self.assertLess(finite['max_gauss_residual'], 1e-10)
            self.assertLess(finite['max_energy_drift'], 1e-9)
            self.assertGreater(finite['minimum_axis_gap'], .99)
        numerical_readout = variational(m, times=times, readout_step=1e-4)
        assert_allclose(numerical_readout['mixed'], exact['mixed'], atol=1e-10)

    def test_short_time_cancellation_and_first_surviving_coefficient(self):
        series = taylor(setup())
        assert_allclose([s['total'] for s in series[:4]], 0., atol=1e-14)
        assert_allclose(series[3]['dynamical'], .05, atol=1e-14)
        assert_allclose(series[3]['readout'], -.05, atol=1e-14)
        assert_allclose(series[4]['total'], 129/140, atol=1e-13)


if __name__ == '__main__':
    unittest.main()
