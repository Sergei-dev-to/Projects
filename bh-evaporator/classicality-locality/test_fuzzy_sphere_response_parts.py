import unittest
import numpy as np
from scipy.integrate import solve_ivp

from fuzzy_sphere_mixed_response import setup, variational, observable
from fuzzy_sphere_response_parts import evaluate, invariant_emitter
from fuzzy_sphere_receiver_admission import shape_gradient
from fuzzy_sphere_physical_modes import gradient


class ResponsePartsTests(unittest.TestCase):
    def test_sum_matches_independent_native_variation(self):
        m = setup()
        times = (0., .2, .6, 1.)
        split = evaluate(m, times)
        native = variational(m, times)
        np.testing.assert_allclose(split['total'], native['mixed'], atol=2e-10, rtol=2e-8)
        np.testing.assert_allclose(split['readout'], native['nonlinear_readout_term'], atol=2e-10)
        np.testing.assert_allclose(np.sum([split[k] for k in ('laplace', 'curvature', 'gauge')], axis=0),
                                   native['dynamical_term'], atol=2e-10)

    def test_zero_source_zero_mixed_response(self):
        m = setup()
        m['u'][:] = 0.
        result = evaluate(m, (0., .2))
        for key in ('laplace', 'curvature', 'gauge', 'readout', 'total'):
            np.testing.assert_allclose(result[key], 0., atol=1e-13)

    def test_invariant_emitter_preparation_and_vertical_response(self):
        m = invariant_emitter(setup())
        step = 1e-5
        numerical = (shape_gradient(m['x']+step*m['u'], m['emitter'])
                     -shape_gradient(m['x']-step*m['u'], m['emitter']))/(2*step)
        np.testing.assert_allclose(m['initial_mixed'], numerical, atol=2e-9)
        result = evaluate(m, (0., .2, .6))
        np.testing.assert_allclose(result['gauge'], 0., atol=1e-12)

    def test_invariant_protocol_against_nonlinear_native_trajectories(self):
        m = invariant_emitter(setup())
        times, step = (.2, .6), .0003

        def trajectory(source_sign, emitter_sign):
            x = m['x'].copy()
            x += np.expm1(source_sign*step)*m['u']
            # Euler preparation has the exact first emitter derivative. Its
            # symmetric mixed limit equals the invariant canonical flow's.
            x += emitter_sign*step*shape_gradient(x, m['emitter'])
            initial = np.asarray([x, np.zeros_like(x)])

            def rhs(t, state):
                position, velocity = state.reshape(2, 3, m['n'], m['n'])
                return np.asarray([velocity, -gradient(position, m['alpha'])]).reshape(-1)

            sol = solve_ivp(rhs, (0., max(times)), initial.reshape(-1), t_eval=times,
                            rtol=1e-12, atol=1e-14)
            self.assertTrue(sol.success, sol.message)
            return np.asarray([observable(state[0], m['receiver'])
                               for state in sol.y.T.reshape(-1, 2, 3, m['n'], m['n'])])

        numerical = sum(a*b*trajectory(a, b) for a in (-1, 1) for b in (-1, 1))/(4*step**2)
        np.testing.assert_allclose(evaluate(m, times)['total'], numerical, atol=1e-6, rtol=1e-5)


if __name__ == '__main__':
    unittest.main()
