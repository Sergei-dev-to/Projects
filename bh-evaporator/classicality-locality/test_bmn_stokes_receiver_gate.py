import unittest

import numpy as np
from numpy.testing import assert_allclose
from scipy.linalg import eigh
from scipy.special import gammaln

from bmn_nonlinear_source_vertex import kerr_quadrature_data
from bmn_quantum_receiver_gate import orbital_chi
from bmn_stokes_receiver_gate import (
    orbital_derivatives, physical_stokes_symbol, stokes_moments, stokes_receiver_bounds,
)


def coherent(mean, size):
    n = np.arange(size)
    return np.exp((n*np.log(mean)-mean-gammaln(n+1))/2)


class StokesReceiverGateTests(unittest.TestCase):
    def test_moments_against_explicit_two_mode_state(self):
        a, b, phase, carrier_phase, axis = 5., 2., .07, -.13, .41
        size = 40
        k, l = np.indices((size, size))
        state = (coherent(a, size)[:, None]*coherent(b, size)[None, :]
                 *np.exp(-1j*(carrier_phase*k+phase*l*l)))
        # Apply L=a_plus^dagger a_minus and its adjoint without a large tensor matrix.
        forward, backward = np.zeros_like(state), np.zeros_like(state)
        factors = np.sqrt(np.arange(1, size)[:, None]*np.arange(1, size)[None, :])
        forward[1:, :-1] = factors*state[:-1, 1:]
        backward[:-1, 1:] = factors*state[1:, :-1]
        applied = (np.exp(-1j*axis)*forward+np.exp(1j*axis)*backward)/np.sqrt(2*a)
        actual_mean = np.vdot(state, applied).real
        actual_variance = np.vdot(applied, applied).real-actual_mean**2
        data = kerr_quadrature_data(b, phase)
        expected = stokes_moments(np.sqrt(a)*np.exp(-1j*carrier_phase), *data, axis, a)
        assert_allclose(expected, [actual_mean, actual_variance], atol=2e-13)

    def test_free_clock_invariance_but_not_rotation_invariance(self):
        carrier = 2.*np.exp(.2j)
        data = kerr_quadrature_data(3., .04)
        original = stokes_moments(carrier, *data, .7, 4.)
        phase = .39
        rotated_time = (data[0]*np.exp(-1j*phase), data[1], data[2]*np.exp(-2j*phase))
        assert_allclose(stokes_moments(carrier*np.exp(-1j*phase), *rotated_time, .7, 4.), original)
        rotated_space = (data[0]*np.exp(1j*phase), data[1], data[2]*np.exp(2j*phase))
        altered = stokes_moments(carrier*np.exp(-1j*phase), *rotated_space, .7, 4.)
        self.assertGreater(abs(altered[0]-original[0]), .01)

    def test_physical_quadratic_symbol_and_free_orbit(self):
        x, p, omega, axis = np.array([1.2, -.7]), np.array([.3, .5]), 1/6, .8
        linear = np.sqrt(omega/2)*x+1j*p/np.sqrt(2*omega)
        plus, minus = (linear[0]-1j*linear[1])/np.sqrt(2), (linear[0]+1j*linear[1])/np.sqrt(2)
        expected = np.sqrt(2/4)*np.real(np.exp(-1j*axis)*plus.conjugate()*minus)
        assert_allclose(physical_stokes_symbol(x, p, axis, 4.), expected, atol=1e-15)
        for time in (.7, 3., 19.):
            moved_x = x*np.cos(omega*time)+p*np.sin(omega*time)/omega
            moved_p = p*np.cos(omega*time)-omega*x*np.sin(omega*time)
            assert_allclose(physical_stokes_symbol(moved_x, moved_p, axis, 4.), expected, atol=2e-15)

    def test_carrier_taylor_bound_against_exact_state(self):
        a, b, c7, c9, floor = 50., 3., 1., -.2, 35.
        time = .03/(abs(orbital_chi(a, c7, c9, floor))*b)
        n = np.arange(160)
        chi0 = orbital_chi(a, c7, c9, floor)
        first, _ = orbital_derivatives(a, c7, c9)
        actual = coherent(a, len(n))*np.exp(-1j*time*(b*b+b)*(orbital_chi(n, c7, c9, floor)-chi0))
        reference = coherent(a, len(n))*np.exp(-1j*time*(b*b+b)*first*(n-a))
        good = n >= floor
        second_bound = 20412*c7/(6*floor)**5.5+32076*abs(c9)/(6*floor)**6.5
        bound = .5*time*(b*b+b)*second_bound*np.sqrt(3*a*a+a)
        self.assertLess(np.linalg.norm((actual-reference)[good]), bound)
        actual_bad = np.linalg.norm((actual-reference)[~good])
        self.assertLessEqual(actual_bad, 2*np.linalg.norm(coherent(a, len(n))[~good]))

    def test_charge_invariant_algebra_is_number_diagonal(self):
        k, l = np.indices((6, 6))
        number, angular = (k+l).ravel(), (k-l).ravel()
        allowed = (number[:, None] == number[None, :]) & (angular[:, None] == angular[None, :])
        assert_allclose(allowed, np.eye(len(number), dtype=bool))
        initial = coherent(2., 6)[:, None]*coherent(1., 6)[None, :]
        initial /= np.linalg.norm(initial)
        phases = [np.exp(-1j*strength*(k+1)*l*l) for strength in (.1, .7)]
        states = [(initial*phase).ravel() for phase in phases]
        twirled = [np.outer(state, state.conj())*allowed for state in states]
        assert_allclose(twirled[0], twirled[1], atol=1e-16)

    def test_number_information_is_bounded_by_source_escape(self):
        # Charge blocks |k-m,l-m,m>, with initially coherent probe charge weights.
        rng = np.random.default_rng(53)
        weights = rng.random((6, 6))
        weights /= weights.sum()
        output = np.zeros_like(weights)
        escape = 0.
        for k in range(6):
            for l in range(6):
                size = min(k, l)+1
                raw = rng.normal(size=(size, size))+1j*rng.normal(size=(size, size))
                h = (raw+raw.conj().T)/2
                eigenvalues, vectors = eigh(h)
                state = vectors @ (np.exp(-.3j*eigenvalues)*vectors[0, :].conj())
                probabilities = abs(state)**2
                escape += weights[k, l]*(1-probabilities[0])
                for m, probability in enumerate(probabilities):
                    output[k-m, l-m] += weights[k, l]*probability
        self.assertLessEqual(np.sum(abs(output-weights))/2, escape+1e-14)
        self.assertGreater(escape, 0.)

    def test_extra_relational_modes_invalidate_the_multiplicity_free_obstruction(self):
        occupations = np.array([[1, 0, 0, 1], [0, 1, 1, 0]])
        total = occupations.sum(axis=1)
        angular = occupations @ np.array([1, -1, 1, -1])
        assert_allclose(total, [2, 2])
        assert_allclose(angular, [0, 0])
        states = [np.array([1., sign])/np.sqrt(2) for sign in (1., -1.)]
        invariant_exchange = np.array([[0., 1.], [1., 0.]])
        assert_allclose([state @ invariant_exchange @ state for state in states], [1., -1.])

    def test_clock_neutral_window_and_reference_restricted_control(self):
        result = stokes_receiver_bounds(100000000)
        self.assertLess(result['clock_neutral_receiver_error_bound'], .01)
        self.assertGreater(result['invariant_two_mode_error_lower_bound'], .49)
        assert_allclose(result['carrier_linearization_bounds'],
                        [4.2179488574e-6, 3.95414537e-6], rtol=2e-9)
        self.assertGreater(min(result['stokes_variances']), .5)


if __name__ == '__main__':
    unittest.main()
