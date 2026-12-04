from fractions import Fraction
import unittest

import numpy as np
from numpy.testing import assert_allclose
import sympy as sp

from bmn_nonlinear_source_vertex import determinant_coefficient
from bmn_orbit_source_gate import su2_generators
from bmn_quantum_receiver_gate import conditional_quantum_bounds
from bmn_source_pair_vertex import (
    add_radial_pair_bound, casimir_degree_bound, ghost_pair_resummed,
    radial_pair_normal_form_g, rational_su2_generators, source_pair_coefficient,
)


class SourcePairVertexTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pair = {n: source_pair_coefficient(n, 7, exact=True) for n in range(1, 5)}
        cls.single = {n: source_pair_coefficient(n, 8, ellipse_order=3,
                                                radial_order=1, exact=True) for n in range(1, 5)}

    def test_rational_basis_and_hermitian_similarity(self):
        for n in range(1, 6):
            rational = rational_su2_generators(n)
            diagonal = np.sqrt([float(sp.binomial(n-1, i)) for i in range(n)])
            for actual, original in zip(rational, su2_generators(n)):
                assert_allclose(actual, original*diagonal[None, :]/diagonal[:, None], atol=1e-14)
            assert_allclose(rational[0] @ rational[1]-rational[1] @ rational[0], 1j*rational[2])

    def test_source_nonlinear_positive_frequency_solution(self):
        z, u, a = sp.symbols('z u a', nonzero=True)
        q = a+z*u+z*z*u*u/a
        time_derivative = lambda f: sp.I*a*u*sp.diff(f, u)
        residual = time_derivative(time_derivative(q))+q*(q-a)*(2*q-a)
        self.assertEqual(sp.series(residual, z, 0, 3).removeO().expand(), 0)
        self.assertEqual(sp.expand(q*q).coeff(z, 2), 3*u*u)

    def test_source_leg_matches_dressed_oscillator_matrix_element(self):
        omega, c = 1/3, 60.
        lowering = np.diag(np.sqrt(np.arange(1, 12)), 1)
        coordinate = (lowering+lowering.T)/np.sqrt(2*c*omega)
        cubic = c*omega*np.linalg.matrix_power(coordinate, 3)
        energies = omega*np.arange(12)
        correction = 0.
        for m in range(12):
            if m != 2:
                correction += cubic[2, m]*coordinate[m, 0]/(energies[2]-energies[m])
            if m != 0:
                correction += coordinate[2, m]*cubic[m, 0]/(energies[0]-energies[m])
        assert_allclose(correction, np.sqrt(2)/(2*omega**2*c), rtol=1e-14)

    def test_pair_frequency_channel_has_no_lower_ellipticity_term(self):
        for ellipse_order in (0, 1):
            self.assertEqual(source_pair_coefficient(2, 7, ellipse_order=ellipse_order,
                                                     exact=True)['exact_total'],
                             (Fraction(), Fraction()))

    def test_lower_pair_orders_cancel_exactly(self):
        for power in (1, 3, 5):
            degree = casimir_degree_bound(power, 2)
            for n in range(1, degree+2):
                self.assertEqual(source_pair_coefficient(n, power, exact=True)['exact_total'],
                                 (Fraction(), Fraction()))

    def test_exact_rank_polynomials_for_pair_and_single(self):
        x = sp.Symbol('C2')
        for power, ellipse_order, values, expected in (
                (7, 2, self.pair, sp.Rational(35, 288)*x),
                (8, 3, self.single, -sp.Rational(35, 288)*x)):
            self.assertEqual(casimir_degree_bound(power, ellipse_order), 3)
            points = []
            for n, result in values.items():
                real, imag = result['exact_total']
                self.assertEqual(imag, 0)
                points.append((sp.Rational(n*n-1, 4), sp.Rational(real)/n))
            self.assertEqual(sp.expand(sp.interpolate(points, x)), expected)

    def test_same_single_vertex_in_independent_enumerators(self):
        hermitian = determinant_coefficient(2)
        for sector in ('boson', 'fermion', 'ghost'):
            assert_allclose(self.single[2][sector]['weighted'], hermitian[sector]['weighted'], atol=2e-14)
        floating_pair = source_pair_coefficient(3, 7)
        for sector in ('boson', 'fermion', 'ghost'):
            assert_allclose(floating_pair[sector]['weighted'], self.pair[3][sector]['weighted'], atol=1e-12)

    def test_ghost_pair_against_resummed_scalar_integrals(self):
        for n in (2, 3, 4):
            for power in (3, 5, 7):
                result = self.pair[n] if power == 7 else source_pair_coefficient(n, power, exact=True)
                self.assertEqual(result['ghost']['exact_weighted'],
                                 (ghost_pair_resummed(n, power), Fraction()))

    def test_source_leg_correction_is_not_optional(self):
        undressed = source_pair_coefficient(2, 7, include_source_leg=False, exact=True)
        self.assertEqual(undressed['exact_total'][0], Fraction(35, 256))
        self.assertEqual(self.pair[2]['exact_total'][0], Fraction(35, 192))

    def test_pair_normalization_and_conditional_size_scaling(self):
        c, r, epsilon, amplitude = 6., 12., .8, .02
        beta2, a, b = c*amplitude**2/6, r*r/6, epsilon**2/6
        assert_allclose(2*radial_pair_normal_form_g(a, a)*beta2*a*b,
                        float(self.pair[3]['exact_total'][0])*amplitude**2*epsilon**2/(2*r**7),
                        rtol=1e-14)
        small = add_radial_pair_bound(conditional_quantum_bounds(100000), (1, 2))
        large = add_radial_pair_bound(conditional_quantum_bounds(100000000), (1, 2))
        assert_allclose(large['pair_trace_distance_bound']*1e6,
                        small['pair_trace_distance_bound'], rtol=1e-12)
        self.assertLess(large['conditional_receiver_error_upper_bound'], .01)
        self.assertLess(small['pair_trace_distance_bound'], 2e-7)
        assert_allclose(large['pair_trace_distance_bounds'][1],
                        2*large['pair_trace_distance_bounds'][0])

    def test_coincident_u2_radial_pair_is_a_physical_singlet(self):
        lowering = np.diag(np.sqrt(np.arange(1, 3)), 1)
        identity = np.eye(3)
        modes = []
        for position in range(4):
            operator = np.ones((1, 1))
            for index in range(4):
                operator = np.kron(operator, lowering if position == index else identity)
            modes.append(operator)
        vacuum = np.eye(81)[0]
        pair = sum(mode.T @ mode.T @ vacuum for mode in modes)
        assert_allclose(np.vdot(pair, pair), 8.)
        # Adjoint rotations of the three traceless modes; the U(1) mode is invariant.
        for j, k in ((1, 2), (2, 3), (3, 1)):
            gauss = -1j*(modes[j].T @ modes[k]-modes[k].T @ modes[j])
            assert_allclose(gauss @ pair, 0., atol=1e-14)
        pauli = [np.eye(2), np.array([[0, 1], [1, 0]]),
                 np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]
        color = [matrix/np.sqrt(2) for matrix in pauli]
        assert_allclose([[np.trace(x @ y) for y in color] for x in color], np.eye(4), atol=1e-14)


if __name__ == '__main__':
    unittest.main()
