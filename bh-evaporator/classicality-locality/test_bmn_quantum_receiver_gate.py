import unittest

import numpy as np
from numpy.testing import assert_allclose
from scipy.linalg import eigh
from scipy.special import gammaln
from scipy.stats import skellam

from bmn_quantum_receiver_gate import (
    classical_resonant_symbol, conditional_quantum_bounds,
    difference_lower_tail_log_bound, normal_form_sector, orbital_chi, resonant_g,
)


def coherent_vector(mean, size):
    n = np.arange(size)
    return np.exp((n*np.log(mean)-mean-gammaln(n+1))/2)


class QuantumReceiverGateTests(unittest.TestCase):
    def test_resonant_symbol_and_force_normalization(self):
        for c, r, e, amplitude in ((1.5, 10., .3, .01), (6., 14., 1., .1)):
            assert_allclose(classical_resonant_symbol(c, r, e, amplitude),
                            -35*c*amplitude*e**3/(288*r**8), rtol=1e-14)
            rate = abs(resonant_g(r*r/6, c, r*r/6))*(r/np.sqrt(6))*(e/np.sqrt(6))**3
            assert_allclose(rate, 35*np.sqrt(3*c/2)*e**3/(288*r**8), rtol=1e-14)

    def test_charge_sector_and_normal_ordered_matrix_elements(self):
        k, l = 12, 4
        h = normal_form_sector(k, l, 1.5, 2., -.5, 6., .03)
        assert_allclose(h, h.T)
        for m in range(l):
            expected = resonant_g(k-m-1, 1.5, 6.)*np.sqrt((m+1)*(k-m)*(l-m))*(l-m)
            assert_allclose(h[m+1, m], expected)
            self.assertEqual((k-m)+(l-m)+2*m, k+l)
            self.assertEqual((k-m)-(l-m), k-l)

    def test_duhamel_source_bound_without_harmonic_approximation(self):
        for anharmonicity in (0., -1., 10.):
            h = normal_form_sector(10, 3, 6., 1., -.2, 5., anharmonicity)
            time = .2/abs(h[1, 0])
            # Subtract the irrelevant initial-state energy before diagonalizing.
            shifted = h-np.eye(len(h))*h[0, 0]
            energies, vectors = eigh(shifted)
            state = vectors @ (np.exp(-1j*time*energies)*vectors[0, :])
            reference = np.eye(len(h))[0]
            self.assertLessEqual(np.linalg.norm(state-reference), .2+1e-8)
            self.assertLessEqual(float(np.sum(abs(state[1:])**2)), .04+1e-8)

    def test_carrier_bound_against_explicit_two_mode_unitary(self):
        a, b, floor, c7, c9 = 50., 3., 40., 1., -.2
        time = .03/(abs(orbital_chi(a, c7, c9, floor))*b)
        k, l = np.arange(140), np.arange(50)
        initial = coherent_vector(a, len(k))[:, None]*coherent_vector(b, len(l))[None, :]
        chi = orbital_chi(k, c7, c9, floor)
        chi0 = orbital_chi(a, c7, c9, floor)
        actual = initial*np.exp(-1j*time*chi[:, None]*l[None, :]**2)
        mean_n_squared = b*b+b
        reference = initial*np.exp(-1j*time*((chi-chi0)[:, None]*mean_n_squared
                                              + chi0*l[None, :]**2))
        lipschitz = 756*c7/(6*floor)**4.5+972*abs(c9)/(6*floor)**5.5
        bound = time*lipschitz*np.sqrt(a*(4*b**3+6*b*b+b))
        difference = np.linalg.norm(actual-reference)
        self.assertGreater(difference, 1e-3)
        self.assertLess(difference, bound)
        rho = actual.T @ actual.conj()
        target = coherent_vector(b, len(l))*np.exp(-1j*time*chi0*l*l)
        trace_distance = np.sum(abs(eigh(rho-np.outer(target, target.conj()), eigvals_only=True)))/2
        self.assertLessEqual(trace_distance, difference+1e-12)

    def test_charge_tail_bound_against_exact_skellam(self):
        for a, b, threshold in ((100., 5., 70.), (20., 3., 10.), (20., 3., 18.)):
            bound = np.exp(difference_lower_tail_log_bound(a, b, threshold))
            self.assertGreaterEqual(bound, skellam.cdf(threshold, a, b))
            self.assertLessEqual(bound, 1.)

    def test_feedback_bound_matches_classical_limit_with_explicit_margin(self):
        result = conditional_quantum_bounds(100000)
        screen = result['screen']
        b = screen['occupation']
        ratio = np.sqrt(1+3/b+1/b**2)/.95**4.5
        assert_allclose(result['radial_feedback_trace_distance_bounds'],
                        screen['coherent_source_displacements']*ratio, rtol=1e-13)

    def test_large_rank_conditional_window_and_scaling(self):
        small = conditional_quantum_bounds(100000)
        large = conditional_quantum_bounds(100000000)
        self.assertGreater(small['conditional_receiver_error_upper_bound'], .05)
        self.assertLess(large['conditional_receiver_error_upper_bound'], .01)
        self.assertLess(max(large['radial_source_escape_probability_bounds']), 2e-5)
        self.assertLess(large['log_bad_charge_sector_probability_bound'], -1e10)
        assert_allclose(large['carrier_trace_distance_bounds']*1000,
                        small['carrier_trace_distance_bounds'], rtol=1e-6)
        assert_allclose(large['radial_feedback_trace_distance_bounds']*np.sqrt(1000),
                        small['radial_feedback_trace_distance_bounds'], rtol=1e-6)


if __name__ == '__main__':
    unittest.main()
