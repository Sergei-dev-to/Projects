import unittest
import numpy as np
from numpy.testing import assert_allclose
from scipy.linalg import expm

from fuzzy_sphere_receiver_admission import (spectral_projectors,
    projected_brackets, initial_cap_readout, block_smearing, shape_response)
from fuzzy_sphere_physical_modes import hermitian_basis, physical_modes, gradient


class ReceiverAdmissionTests(unittest.TestCase):
    def test_projected_brackets_and_trace_restoration(self):
        rng = np.random.default_rng(539)
        for n in (2, 3, 5, 8):
            x = rng.normal(size=(n, n))+1j*rng.normal(size=(n, n))
            x += x.conj().T
            groups = np.array_split(np.arange(n), min(n, 3))
            ps = spectral_projectors(x, groups)
            ranks = np.asarray([len(g) for g in groups])
            expected = np.eye(len(ps))-np.sqrt(np.outer(ranks, ranks))/n
            assert_allclose(projected_brackets(ps), expected, atol=2e-14)
            assert_allclose(projected_brackets(ps, restore_trace=True),
                            np.eye(len(ps)), atol=2e-14)
            assert_allclose(projected_brackets(ps) @ np.sqrt(ranks), 0, atol=3e-14)

    def test_gauge_covariance_and_two_region_identity(self):
        rng = np.random.default_rng(791)
        x, y = [rng.normal(size=(3, 3))+1j*rng.normal(size=(3, 3)) for _ in range(2)]
        x, y = x+x.conj().T, y+y.conj().T
        y -= np.trace(y)*np.eye(3)/3
        u = expm(1j*x*.17)
        ps = spectral_projectors(y, ([0], [1, 2]))
        rotated = spectral_projectors(u @ y @ u.conj().T, ([0], [1, 2]))
        assert_allclose(rotated, [u @ p @ u.conj().T for p in ps], atol=2e-14)
        values = [np.trace(p @ y).real for p in ps]
        self.assertAlmostEqual(sum(values), 0., places=13)

    def test_collective_defect_does_not_vanish_with_small_pairwise_brackets(self):
        for n in (4, 8, 16):
            ps = spectral_projectors(np.diag(np.arange(n)), [[i] for i in range(n)])
            c = projected_brackets(ps)
            self.assertAlmostEqual(c[0, 1], -1/n)
            self.assertAlmostEqual(np.linalg.norm(c-np.eye(n), 2), 1.)

    def test_block_traceless_smearings_remove_trace_obstruction(self):
        n = 6
        a = np.diag([1., -1., 0., 0., 0., 0.])/np.sqrt(2)
        b = np.diag([0., 0., 0., 1., -1., 0.])/np.sqrt(2)
        coefficients = np.asarray([[np.trace(v @ t).real for t in hermitian_basis(n)]
                                   for v in (a, b)])
        assert_allclose(coefficients @ coefficients.T, np.eye(2), atol=1e-14)

    def test_common_mode_vacuum_does_not_give_common_regional_readout(self):
        r = initial_cap_readout(3)
        self.assertEqual(r['scaled_time'], 0.)
        for cap in r['caps']:
            self.assertLess(cap['gaussian_readout_error'], .4)
            self.assertGreater(cap['bath_variance'], 0.)
        assert_allclose(r['caps'][0]['gaussian_readout_error'],
                        r['caps'][1]['gaussian_readout_error'], atol=1e-14)
        zero = initial_cap_readout(3, separation=0.)
        self.assertEqual(zero['caps'][0]['gaussian_readout_error'], .5)

    def test_size_comparison_at_fixed_input_distinguishability(self):
        results = [initial_cap_readout(n, source_separation_widths=1.) for n in (2, 3, 4, 6)]
        for r in results:
            self.assertAlmostEqual(r['source_separation_widths'], 1.)
            self.assertAlmostEqual(r['source_input_error'], results[0]['source_input_error'])
            for cap in r['caps']:
                self.assertGreater(cap['gaussian_readout_error'], r['source_input_error'])
                self.assertGreater(cap['gaussian_readout_error'], .25)

    def test_spectral_cap_derivative(self):
        rng = np.random.default_rng(631)
        x = np.diag([-3., -1., 1., 3.]).astype(complex)
        a = rng.normal(size=(4, 4))+1j*rng.normal(size=(4, 4))
        a += a.conj().T
        p = spectral_projectors(x, ([0, 1], [2, 3]))[1]
        eps = 1e-5
        derivative = (sum(np.linalg.eigvalsh(x+eps*a)[2:])
                      -sum(np.linalg.eigvalsh(x-eps*a)[2:]))/(2*eps)
        assert_allclose(derivative, np.trace(p @ a).real, atol=2e-8)

    def test_shape_source_and_receiver_are_initially_matched(self):
        x = np.diag(np.arange(6)-2.5)
        a = block_smearing(x, (0, 1))
        b = block_smearing(x, (4, 5))
        self.assertAlmostEqual(np.trace(a).real, 0.)
        self.assertAlmostEqual(np.trace(b).real, 0.)
        assert_allclose(a @ b, 0., atol=1e-14)
        r = shape_response()
        self.assertLess(abs(r['equal_time_bracket']), 1e-12)
        self.assertLess(r['gradient_gauge_residual'], 1e-8)
        self.assertLess(abs(r['response'][0]), 1e-10)
        refined = shape_response(derivative_step=5e-6)
        assert_allclose(r['response'], refined['response'], atol=1e-9)

    def test_shape_response_short_time_orders(self):
        near = shape_response(receiver=(2, 3))
        far = shape_response(receiver=(4, 5))
        assert_allclose(near['moments'][:2], [0., 2.], atol=1e-11)
        assert_allclose(far['moments'][:4], [0., 0., 0., 144.], atol=2e-10)

    def test_shape_response_against_full_nonlinear_classical_equations(self):
        from scipy.integrate import solve_ivp
        n, epsilon = 6, 2e-4
        x = physical_modes(n)['background']
        a = block_smearing(x[2], (0, 1))
        times = np.asarray([0., .1, .3, .6])
        def rhs(t, state):
            position, velocity = state.reshape(2, 3, n, n)
            return np.asarray([velocity, -gradient(position, 1.)]).reshape(-1)
        readouts = []
        for sign in (-1, 1):
            initial = np.zeros((2, 3, n, n), complex)
            initial[0] = x
            initial[0, 0] += sign*epsilon*a
            sol = solve_ivp(rhs, (0., times[-1]), initial.reshape(-1), t_eval=times,
                            rtol=1e-10, atol=1e-12)
            self.assertTrue(sol.success)
            readouts.append([np.trace(block_smearing(y[2], (4, 5)) @ y[0]).real
                             for y in sol.y.T.reshape(-1, 2, 3, n, n)[:, 0]])
        numerical = (np.asarray(readouts[1])-readouts[0])/(2*epsilon)
        linear = shape_response(times=times)['response']
        assert_allclose(numerical, linear, atol=2e-8, rtol=2e-5)


if __name__ == '__main__':
    unittest.main()
