import unittest

import numpy as np
from numpy.testing import assert_allclose
from scipy.special import gammaln
import sympy as sp

from bmn_nonlinear_source_vertex import (coherent_record_screen,
                                         determinant_coefficient, kerr_quadrature_data)
from bmn_radial_orbit_vertex import mixed_vertex


class NonlinearSourceVertexTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rank_two = determinant_coefficient(2)

    def test_general_word_enumerator_reproduces_linear_gate(self):
        for power in (6, 8):
            actual = determinant_coefficient(2, 1, power)
            prior = mixed_vertex(2, power)
            for sector in ('boson', 'fermion', 'ghost'):
                assert_allclose(actual[sector]['weighted'], prior[sector]['weighted'], atol=2e-15)

    def test_known_orbital_quartic_normalization(self):
        for n in (1, 2):
            value = determinant_coefficient(n, 4, 7, radial=False)['total']
            assert_allclose(value, -35*n/384, atol=2e-14)

    def test_nonlinear_vertex_survives_and_has_casimir_scaling(self):
        for n, data in ((2, self.rank_two), (3, determinant_coefficient(3))):
            c = n*(n*n-1)/4
            assert_allclose(data['total'], -35*c/288, atol=2e-13)
            for order in (2, 4):
                summed = sum(data[s]['by_frequency_order'].get(order, 0.)
                             for s in ('boson', 'fermion', 'ghost'))
                assert_allclose(summed, 0., atol=2e-13)
        assert_allclose(determinant_coefficient(1)['total'], 0.)

    def test_quadratic_ellipticity_insertion_cannot_be_dropped(self):
        missing = determinant_coefficient(2, include_seagull=False)['total']
        self.assertGreater(abs(missing-self.rank_two['total']), .01)
        summed = sum(self.rank_two[s]['by_seagull_count'].get(1, 0.)
                     for s in ('boson', 'fermion', 'ghost'))
        assert_allclose(missing+summed, self.rank_two['total'], atol=5e-14)

    def test_independent_static_angular_series(self):
        e, c = sp.symbols('e c')
        radius2 = 1+e**2+2*e*c
        velocity2 = (1+e**2-2*e*c)/36
        f = (-sp.Rational(1, 20736)*radius2**(-sp.Rational(5, 2))
             - sp.Rational(25, 288)*velocity2*radius2**(-sp.Rational(7, 2))
             + sp.Rational(35, 16)*velocity2**2*radius2**(-sp.Rational(9, 2)))
        cubic = sp.Poly(sp.series(f*c, e, 0, 4).removeO().expand().coeff(e, 3), c)
        average = sum(coefficient*sp.binomial(power[0], power[0]//2)/2**power[0]
                      for power, coefficient in cubic.terms() if power[0] % 2 == 0)
        self.assertEqual(average, -sp.Rational(35, 288))

    def test_kerr_moments_against_explicit_fock_state(self):
        nbar, phase = 12., .037
        n = np.arange(100)
        psi = np.exp((n*np.log(nbar)-nbar-gammaln(n+1))/2-1j*phase*n*n)
        mean = np.vdot(psi[:-1], np.sqrt(n[1:])*psi[1:])
        second = np.vdot(psi[:-2], np.sqrt(n[2:]*(n[2:]-1))*psi[2:])
        result_mean, base, anomalous = kerr_quadrature_data(nbar, phase)
        assert_allclose(result_mean, mean, atol=1e-14)
        assert_allclose(anomalous, second-mean*mean, atol=2e-14)
        assert_allclose(base, nbar+.5-abs(mean)**2, atol=1e-14)

    def test_conditional_screen_is_not_a_universal_source_obstruction(self):
        data = coherent_record_screen(100000)
        self.assertLess(data['kerr_error_upper_bound'], .008)
        self.assertLess(data['force_source_excitation_probabilities'][0], .01)
        self.assertLess(data['common_kerr_shear'], .03)
        assert_allclose(12/data['coherent_source_displacements'][0],
                        data['coherent_signal_to_source_displacement'], rtol=1e-14)
        changed = coherent_record_screen(100000, ellipticity=.05)
        assert_allclose(changed['force_source_occupations'], data['force_source_occupations'])
        small = coherent_record_screen(100)
        self.assertGreater(small['force_source_excitation_probabilities'][0], .99)

    def test_known_source_anharmonicity_is_secularly_large(self):
        from bmn_nonlinear_source_vertex import irreducible_source_secular_audit
        data = irreducible_source_secular_audit(coherent_record_screen(100000))
        self.assertGreater(abs(data['two_excitation_phase']), 1e9)
        self.assertLess(data['drive_to_two_excitation_detuning'], 1e-9)
        self.assertLess(data['harmonic_probability_of_two_or_more'], 4e-5)
        self.assertLess(abs(data['harmonic_excitation_probability']
                            - data['two_level_limit_excitation_probability']), 2e-5)
        larger = irreducible_source_secular_audit(coherent_record_screen(200000))
        assert_allclose(larger['two_excitation_phase'], data['two_excitation_phase'],
                        rtol=1e-9)


if __name__ == '__main__':
    unittest.main()
