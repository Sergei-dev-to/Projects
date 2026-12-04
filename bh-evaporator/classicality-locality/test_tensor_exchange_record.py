import unittest

import numpy as np
from scipy.integrate import solve_ivp

from tensor_exchange_record import amplitudes, assemble_correlator, correlator, quadrature_modes


class ExchangeRecordTests(unittest.TestCase):
    k = np.array([.7, 1.3, .8, 1.1, 1.2])

    def test_contour_independence(self):
        for eta in (-.3, -.03):
            a = amplitudes(self.k, eta, .3)
            b = amplitudes(self.k, eta, .7)
            np.testing.assert_allclose(a[:3], b[:3], atol=2e-8, rtol=2e-10)

    def test_numeric_ordered_dyson_amplitudes(self):
        eta, direction, length = -.2, 1-.6j, 35.
        k = self.k
        def rhs(x, values):
            t = eta-direction*(length-x)
            create = (1-1j*k*t)*np.exp(1j*k*t)
            destroy_b = (1+1j*k[4]*t)*np.exp(-1j*k[4]*t)
            first = -1j*np.prod(create[[0, 1, 4]])/t**2
            second = -1j*np.prod(create[[2, 3, 4]])/t**2
            exchange = -1j*destroy_b*(np.prod(create[:2])*values[1]
                                       + np.prod(create[2:4])*values[0])/t**2
            return direction*np.array([first, second, exchange])
        result = solve_ivp(rhs, (0., length), np.zeros(3, complex),
                           rtol=2e-10, atol=2e-11)
        self.assertTrue(result.success)
        np.testing.assert_allclose(result.y[:, -1], amplitudes(k, eta)[:3],
                                   rtol=3e-8, atol=2e-8)

    def test_field_divergence_cancels(self):
        a = correlator(self.k, -.002)
        b = correlator(self.k, -.001)
        self.assertLess(abs(a['total']-b['total']), .002)
        self.assertGreater(abs(b['virtual']), 1e6)
        self.assertLess(abs(b['total']), 100.)

    def test_mixed_divergence_survives(self):
        for eta in (-.002, -.001):
            result = correlator(self.k, eta, (1, 2))
            self.assertAlmostEqual(eta**2*result['total'], 1., delta=4e-5)
            self.assertAlmostEqual(eta**2*result['virtual'], .5, delta=4e-5)
            self.assertAlmostEqual(eta**2*result['cut'], .5, delta=4e-5)

    def test_state_matrix_element_against_finite_unitary(self):
        # Two levels per mode suffice at order g1*g2. Higher-order truncation
        # errors are controlled by reducing the coupling, not interpreted as physics.
        k, start, end = self.k, -1.2, -.4
        lowering = np.array([[0., 1.], [0., 0.]], complex)
        operators = []
        for j in range(5):
            op = np.array([[1.]])
            for i in range(5):
                op = np.kron(op, lowering if i == j else np.eye(2))
            operators.append(op)
        def mode(t):
            return (1+1j*k*t)*np.exp(-1j*k*t)
        def rhs(t, state, g):
            u = mode(t)
            q = [u[j]*a+u[j].conjugate()*a.T for j, a in enumerate(operators)]
            psi, f1, f2, h = state[:32], state[32], state[33], state[34]
            evolved = -1j*g/t**2*(q[0]@q[1]@q[4]@psi + q[2]@q[3]@q[4]@psi)
            dc = u.conjugate()
            derivatives = [-1j*np.prod(dc[[0, 1, 4]])/t**2,
                           -1j*np.prod(dc[[2, 3, 4]])/t**2,
                           -1j*u[4]*(dc[0]*dc[1]*f2+dc[2]*dc[3]*f1)/t**2]
            return np.concatenate((evolved, derivatives))
        errors = []
        for g in (.002, .001):
            initial = np.zeros(35, complex)
            initial[0] = 1
            result = solve_ivp(lambda t, y: rhs(t, y, g), (start, end), initial,
                               rtol=1e-11, atol=1e-12)
            self.assertTrue(result.success)
            psi = result.y[:32, -1]
            v = quadrature_modes(k, end, (1, 2))
            observable = np.eye(32, dtype=complex)
            for j in range(4):
                a = operators[j]
                observable = observable@(v[j]*a+v[j].conjugate()*a.T)
            exact = np.vdot(psi, observable@psi).real/g**2
            estimate = assemble_correlator(*result.y[32:, -1], v)['total']
            errors.append(abs(exact-estimate))
        self.assertLess(errors[1], errors[0]/3)
        self.assertLess(errors[1], .01)


if __name__ == '__main__':
    unittest.main()
