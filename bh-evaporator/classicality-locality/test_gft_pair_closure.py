"""Finite-mode audit of a pair-perturbed coherent-state closure.

These are algebra and dynamics controls, not a GFT cosmology simulator.
"""

import unittest

import numpy as np
from scipy.integrate import quad
from scipy.sparse import diags, eye, kron
from scipy.stats import poisson


def coherent(amplitude, size):
    state = np.zeros(size, dtype=complex)
    state[0] = np.exp(-abs(amplitude)**2/2)
    for n in range(1, size):
        state[n] = state[n-1]*amplitude/np.sqrt(n)
    return state/np.linalg.norm(state)


def modes(size):
    lowering = diags(np.sqrt(np.arange(1, size)), 1, format="csr")
    return kron(lowering, eye(size), format="csr"), kron(eye(size), lowering, format="csr")


def expectation(state, operator):
    return np.vdot(state, operator@state)


def first_variation(state, tangent, operator):
    """Derivative of the normalized state (state + epsilon*tangent)."""
    return (np.vdot(tangent, operator@state)
            + np.vdot(state, operator@tangent)
            - 2*np.vdot(state, tangent).real*expectation(state, operator))


def monomial_derivative(powers, values, indices):
    powers = list(powers)
    coefficient = 1
    for index in indices:
        coefficient *= powers[index]
        if powers[index] == 0:
            return 0j
        powers[index] -= 1
    return coefficient*np.prod([z**p for z, p in zip(values, powers)])


def relational_pair_excess(mean_number, fraction, volume_difference=1.):
    """Real positive coherent amplitudes; derivative at zero pair strength.

    Difference of clock-conditioned volume between a pair-perturbed
    coherent state and the coherent product with the same field means.
    """
    number = mean_number
    pq = fraction*(1-fraction)
    if number == 0:
        return 0.
    integrand = lambda t: ((1-t)**2*(2*number**2*pq*t+number)
                          * np.exp(number*(t-1)))
    mixed_difference = -.5*volume_difference*(np.exp(-number)
                          + quad(integrand, 0., 1., epsabs=1e-13)[0])
    return 2*number*np.sqrt(pq)*mixed_difference


class GftPairClosureTests(unittest.TestCase):
    def test_normal_ordered_polynomial_variation(self):
        a, b = modes(24)
        alpha, beta = .6+.2j, -.3+.5j
        state = np.kron(coherent(alpha, 24), coherent(beta, 24))
        tangent = a.conj().T@b.conj().T@state
        values = (alpha.conjugate(), alpha, beta.conjugate(), beta)
        cases = [(0, 0, 0, 0), (0, 1, 0, 0), (0, 1, 0, 1),
                 (1, 0, 1, 0), (1, 1, 1, 1), (2, 2, 1, 2),
                 (2, 1, 2, 2), (0, 2, 0, 2)]
        for powers in cases:
            with self.subTest(powers=powers):
                k, l, m, n = powers
                operator = (a.conj().T**k)@(a**l)@(b.conj().T**m)@(b**n)
                d = lambda *indices: monomial_derivative(powers, values, indices)
                ket_term = beta.conjugate()*d(1)+alpha.conjugate()*d(3)+d(1, 3)
                bra_term = beta*d(0)+alpha*d(2)+d(0, 2)
                for direction in (1., 1j):
                    predicted = direction*ket_term+np.conjugate(direction)*bra_term
                    self.assertAlmostEqual(first_variation(state, direction*tangent, operator),
                                           predicted, places=11)

    def test_mixed_contraction_survives_connected_subtraction(self):
        a, b = modes(28)
        for alpha, beta in [(0j, 0j), (.6+.2j, -.3+.5j), (1.8, -1.2j)]:
            with self.subTest(alpha=alpha, beta=beta):
                state = np.kron(coherent(alpha, 28), coherent(beta, 28))
                tangent = a.conj().T@b.conj().T@state
                connected_derivative = (first_variation(state, tangent, a@b)
                    - first_variation(state, tangent, a)*expectation(state, b)
                    - expectation(state, a)*first_variation(state, tangent, b))
                self.assertAlmostEqual(connected_derivative, 1., places=9)

    def test_normalized_vacuum_pair_exact_and_finite_difference(self):
        a, b = modes(4)
        vacuum = np.zeros(16, dtype=complex)
        vacuum[0] = 1.
        pair = a.conj().T@b.conj().T@vacuum
        for epsilon in (.03, -.2, .1+.04j):
            state = (vacuum+epsilon*pair)/np.sqrt(1+abs(epsilon)**2)
            self.assertAlmostEqual(expectation(state, a), 0.)
            self.assertAlmostEqual(expectation(state, b), 0.)
            self.assertAlmostEqual(expectation(state, a@b),
                                   epsilon/(1+abs(epsilon)**2))
        observable = a@b+(a@b).conj().T
        epsilon = 1e-5
        plus = (vacuum+epsilon*pair)/np.sqrt(1+epsilon**2)
        minus = (vacuum-epsilon*pair)/np.sqrt(1+epsilon**2)
        finite_difference = (expectation(plus, observable)
                             - expectation(minus, observable))/(2*epsilon)
        self.assertAlmostEqual(finite_difference, 2., places=8)

    def test_free_unitary_evolution_has_independent_pair_dynamics(self):
        a, b = modes(4)
        energy = np.array([.7*i+1.3*j for i in range(4) for j in range(4)])
        initial = np.zeros(16, dtype=complex)
        epsilon = .12+.07j
        initial[0], initial[5] = 1., epsilon
        initial /= np.linalg.norm(initial)
        for time in (0., .2, 1.1, -2.):
            state = np.exp(-1j*time*energy)*initial
            self.assertAlmostEqual(np.linalg.norm(state), 1.)
            self.assertAlmostEqual(expectation(state, a), 0.)
            self.assertAlmostEqual(expectation(state, b), 0.)
            self.assertAlmostEqual(expectation(state, a@b),
                np.exp(-2j*time)*epsilon/(1+abs(epsilon)**2))

    def test_all_one_body_means_have_a_coherent_product_control(self):
        operators = modes(24)
        amplitudes = np.array([.6+.2j, -.3+.5j])
        state = np.kron(*(coherent(z, 24) for z in amplitudes))
        pair_kernel = np.array([[.3+.1j, -.2+.4j], [-.2+.4j, .1-.3j]])
        tangent = sum(.5*pair_kernel[i, j]
                      * (operators[i].conj().T@operators[j].conj().T@state)
                      for i in range(2) for j in range(2))
        mean_shift = pair_kernel@amplitudes.conjugate()
        for i in range(2):
            for j in range(2):
                with self.subTest(i=i, j=j):
                    observable = operators[i].conj().T@operators[j]
                    coherent_derivative = (np.conjugate(mean_shift[i])*amplitudes[j]
                                           + np.conjugate(amplitudes[i])*mean_shift[j])
                    self.assertAlmostEqual(first_variation(state, tangent, observable),
                                           coherent_derivative, places=11)
                    pair_observable = operators[i]@operators[j]
                    connected = (first_variation(state, tangent, pair_observable)
                                 - mean_shift[i]*amplitudes[j]
                                 - amplitudes[i]*mean_shift[j])
                    self.assertAlmostEqual(connected, pair_kernel[i, j], places=11)

    def test_relational_volume_excess_matches_fock_space_variation(self):
        size = 34
        a, b = modes(size)
        counts = np.indices((size, size)).reshape(2, -1)
        n, m = counts
        total = n+m
        volumes = (1.7*n+.4*m)*np.divide(n, total, out=np.zeros_like(n, dtype=float),
                                       where=total != 0)
        observable = diags(volumes)
        for number, fraction in [(1., .3), (3., .5), (5., .7)]:
            alpha, beta = np.sqrt(number*fraction), np.sqrt(number*(1-fraction))
            state = np.kron(coherent(alpha, size), coherent(beta, size))
            pair_tangent = a.conj().T@b.conj().T@state
            coherent_tangent = (beta*a.conj().T+alpha*b.conj().T)@state
            excess = (first_variation(state, pair_tangent, observable)
                      - first_variation(state, coherent_tangent, observable))
            self.assertAlmostEqual(excess, relational_pair_excess(number, fraction, 1.3),
                                   places=10)

    def test_relational_volume_excess_poisson_and_large_number_limit(self):
        for number in (.03, .3, 3., 30., 300.):
            for fraction in (.2, .5, .8):
                pq = fraction*(1-fraction)
                s = np.arange(1, int(number+15*np.sqrt(number)+80))
                expected_mixed = (-.5*np.exp(-number)
                    - np.sum(poisson.pmf(s, number)*(2*(s-1)*pq+1)/((s+1)*(s+2))))
                expected_excess = 2*number*np.sqrt(pq)*expected_mixed
                self.assertAlmostEqual(relational_pair_excess(number, fraction),
                                       expected_excess, places=10)
        for fraction in (.2, .5, .8):
            pq = fraction*(1-fraction)
            limiting_excess = -4*pq**1.5
            self.assertLess(abs(relational_pair_excess(1000., fraction)-limiting_excess),
                            .0011)
            self.assertEqual(relational_pair_excess(30., fraction, 0.), 0.)


if __name__ == "__main__":
    unittest.main()
