import unittest

import numpy as np
from numpy.testing import assert_allclose
from scipy.linalg import expm
from scipy.stats import poisson

from bmn_quantum_receiver_gate import orbital_chi
from bmn_relational_pair_gate import (
    leading_mutual_to_signal_ratio, orbital_remainder_rate, pair_setup,
    poisson_shift_bounds, relational_coherent_moments, relational_pair_bounds,
    relational_phase_rate, tangent_generators, uniform_action_shift,
)
from bmn_stokes_receiver_gate import orbital_derivatives


class RelationalPairTests(unittest.TestCase):
    def test_edge_kinematics_total_center_and_noncommutation(self):
        setup = pair_setup(8)
        v = setup['vectors']
        assert_allclose(np.sum(v*v, axis=1), 1.)
        assert_allclose(v @ np.array([np.sqrt(8), 1., 1.]), 0., atol=1e-15)
        assert_allclose(v[0] @ v[1], 1/9)
        p, q = np.outer(v[0], v[0]), np.outer(v[1], v[1])
        self.assertGreater(np.linalg.norm(p @ q-q @ p), .1)
        for matrix in tangent_generators(setup, 0):
            assert_allclose(matrix @ np.array([np.sqrt(8), 1., 1.]), 0., atol=1e-15)

    def test_tangent_matches_independent_real_symbol_gradient(self):
        setup = pair_setup(4, distance_ratio=6.)
        mp, mm = tangent_generators(setup, 0)

        def energy(plus, minus):
            k, l = (setup['vectors'] @ plus)**2, (setup['vectors'] @ minus)**2
            return np.sum(orbital_chi(k, setup['c7'], setup['c9'][0], .5*setup['a'])*l*l)

        step = 1e-6
        for sign, matrix in ((0, mp), (1, mm)):
            initial = setup['plus'] if sign == 0 else setup['minus']
            derivative = []
            for index in range(3):
                change = np.eye(3)[index]*step
                if sign == 0:
                    value = (energy(initial+change, setup['minus'])-energy(initial-change, setup['minus']))/(2*step)
                else:
                    value = (energy(setup['plus'], initial+change)-energy(setup['plus'], initial-change))/(2*step)
                derivative.append(value)
            assert_allclose(derivative, 2*matrix @ initial, rtol=2e-7, atol=1e-13)

    def test_closed_form_mutual_to_source_drift(self):
        for s, rho in ((100, 1.2), (1000, 2.), (10000, 1.05)):
            setup = pair_setup(s, rho)
            setup['c9'][:, 2] = 0.
            rates = [relational_phase_rate(setup, *tangent_generators(setup, branch, (1., 1., 0.)))
                     for branch in (0, 1)]
            mutual = relational_phase_rate(setup, *tangent_generators(setup, 0, (0., 0., 1.)))
            assert_allclose(abs(mutual/(rates[0]-rates[1])),
                            leading_mutual_to_signal_ratio(s, rho), rtol=1e-12)
        small = leading_mutual_to_signal_ratio(1000, 1.001)*.001**5
        limit = (16/231)*100/1000*(2*.1**2+3.5*.1**4)/(2*.1**2+4.5*.1**4)
        assert_allclose(small, limit, rtol=.004)

    def test_four_mode_moments_against_fock_state(self):
        n = 12
        amplitudes = [.31+.13j, -.24+.28j, .34-.1j, .43+.05j]
        state = np.ones(())
        for alpha in amplitudes:
            one = np.ones(n, complex)
            for k in range(1, n):
                one[k] = one[k-1]*alpha/np.sqrt(k)
            one /= np.linalg.norm(one)
            state = np.multiply.outer(state, one)
        lowering = np.diag(np.sqrt(np.arange(1, n)), 1)

        def apply_q(adjoint=False):
            result = state
            for axis in range(4):
                creation = (axis in (0, 2)) != adjoint
                matrix = lowering.T if creation else lowering
                result = np.moveaxis(np.tensordot(matrix, result, axes=(1, axis)), 0, axis)
            return result

        plus = np.array([0., amplitudes[0], amplitudes[3]])
        minus = np.array([0., amplitudes[1], amplitudes[2]])
        q, variance = relational_coherent_moments(plus, minus)
        for theta in (.3, 1.2):
            measured = np.exp(-1j*theta)*apply_q()+np.exp(1j*theta)*apply_q(True)
            mean = np.vdot(state, measured).real
            assert_allclose(mean, 2*np.real(np.exp(-1j*theta)*q), atol=2e-12)
            assert_allclose(np.vdot(measured, measured).real-mean*mean, variance, atol=2e-12)

    def test_clock_and_planar_rotation_invariance(self):
        p = np.array([0., .3+.5j, .7-.1j])
        m = np.array([0., -.2+.1j, .6+.2j])
        expected = relational_coherent_moments(p, m)
        for clock, angle in ((.3, .7), (2., -1.)):
            actual = relational_coherent_moments(p*np.exp(-1j*(clock+angle)),
                                                 m*np.exp(-1j*(clock-angle)))
            assert_allclose(actual, expected)
        changed = m.copy()
        changed[1] *= np.exp(.8j)
        self.assertGreater(abs(relational_coherent_moments(p, changed)[0]-expected[0]), .01)

    def test_uniform_action_shift_for_noncommuting_network(self):
        rng = np.random.default_rng(381)
        for scale in (.01, .5, 3.):
            matrix = rng.normal(size=(3, 3))
            matrix = scale*(matrix+matrix.T)/2
            initial = rng.normal(size=3)
            vector = rng.normal(size=3)
            vector /= np.linalg.norm(vector)
            bound = uniform_action_shift(initial, matrix, vector)
            for fraction in np.linspace(0, 1, 31):
                actual = abs(abs(vector @ expm(-1j*fraction*matrix) @ initial)**2
                             - abs(vector @ initial)**2)
                self.assertLessEqual(actual, bound+1e-14)

    def test_poisson_bounds_and_clipped_taylor_remainder(self):
        k = np.arange(65)
        for mean, shift in ((3.3, .4), (12., 2.)):
            bound2, bound4, _ = poisson_shift_bounds(mean, shift)
            for actual in (mean-shift, mean, mean+shift):
                weights = poisson.pmf(k, actual)
                self.assertLessEqual(np.sum(weights*(k-mean)**2), bound2+1e-10)
                self.assertLessEqual(np.sum(weights*(k-mean)**4), bound4+1e-10)
        a, b, da, db, c7, c9 = 3.3, .7, .4, .2, .13, -.04
        floor = .95*a
        bound, _, terms = orbital_remainder_rate(a, b, da, db, c7, c9)
        self.assertGreater(terms[-1], 0.)
        chi = orbital_chi(a, c7, c9, floor)
        first, _ = orbital_derivatives(a, c7, c9)
        h = orbital_chi(k, c7, c9, floor)[:, None]*k[None, :]**2
        linear = chi*(2*b*k[None, :]-b*b)+first*b*b*(k[:, None]-a)
        for actual_a in (a-da, a+da):
            for actual_b in (b-db, b+db):
                probabilities = np.outer(poisson.pmf(k, actual_a), poisson.pmf(k, actual_b))
                residual = np.sqrt(np.sum(probabilities*(h-linear)**2))
                self.assertLessEqual(residual, bound)

    def test_conditional_window_without_independent_receivers(self):
        result = relational_pair_bounds(100000000, target_half_gap=16.)
        assert_allclose(result['conditional_error'], .008160943238, rtol=2e-9)
        self.assertLess(result['conditional_error'], .01)
        self.assertLess(max(result['included_source_escape']), .008)
        self.assertGreater(min(result['source_center_occupations']), .001)
        self.assertTrue(np.all(result['orbital_edge_bounds'][:, 2] > 0.))
        self.assertTrue(np.all(result['log_tail_bounds'] < -1e10))
        # The previously specified shorter interval does not certify <1%.
        self.assertGreater(relational_pair_bounds(100000000)['conditional_error'], .01)


if __name__ == '__main__':
    unittest.main()
