from fractions import Fraction
import unittest

import numpy as np
from numpy.testing import assert_allclose
from scipy.integrate import quad

from bmn_radial_orbit_vertex import (exact_rank_two_vertex, gamma_matrices,
                                     loop_moment, mass_sum_coefficient, mass_vertices,
                                     mixed_vertex, shifted_loop_coefficient)
from bmn_orbit_source_gate import su2_generators


class BmnRadialOrbitVertexTests(unittest.TestCase):
    def test_clifford_algebra_and_known_point_probe_kernel(self):
        gamma = gamma_matrices()
        for i in range(9):
            for j in range(9):
                assert_allclose(gamma[i] @ gamma[j] + gamma[j] @ gamma[i],
                                2*np.eye(16)*(i == j), atol=1e-14)
        for velocity in (0., .1, 1/6, .25):
            expected = -(15*velocity**4/16 - 7*velocity**2/96 + 1/768)
            assert_allclose(mass_sum_coefficient(1, q=0, velocity_ratio=velocity,
                                                inverse_power=3), expected, atol=1e-16)

    def test_shifted_loop_matches_exact_two_propagator_integral(self):
        self.assertEqual(loop_moment(1), Fraction(1, 2))
        for frequency in (1, 2, 3):
            for order in (0, 2, 4, 6):
                self.assertEqual(shifted_loop_coefficient((frequency, -frequency), order),
                                 Fraction(frequency**order, 2**(order+2)))
        for harmonics in ((2, -1, -1), (2, 0, -1, -1), (2, -2, 1, -1)):
            for order in (0, 2, 4, 6):
                self.assertEqual(shifted_loop_coefficient(harmonics, order),
                                 shifted_loop_coefficient(harmonics[1:]+harmonics[:1], order))
            offsets = np.array([0]+list(np.cumsum(harmonics[:-1])), dtype=float)
            offsets -= np.mean(offsets)
            ratio = .04
            integral = quad(lambda u: np.real(np.prod(1/((u+1j*ratio*offsets)**2+1))),
                            -np.inf, np.inf, epsabs=1e-13)[0]/(2*np.pi)
            series = sum(float(shifted_loop_coefficient(harmonics, order))*ratio**order
                         for order in (0, 2, 4, 6))
            assert_allclose(series, integral, rtol=2e-10)

    def test_fermionic_squared_operator_and_chiral_pairing(self):
        n, q, x4, x5 = 2, .27, 1.1, -.7
        gamma = gamma_matrices()
        identity = np.eye(n)
        h = sum(q*np.kron(j, gamma[i]) for i, j in enumerate(su2_generators(n)))
        h += np.kron(identity, x4*gamma[3]+x5*gamma[4]-1j*gamma[0]@gamma[1]@gamma[2]/4)
        constant = mass_vertices(n, 'fermion', q)[0]
        assert_allclose(h @ h, constant+(x4*x4+x5*x5)*np.eye(16*n), atol=1e-14)
        chirality = np.kron(identity, gamma[5])
        assert_allclose(chirality @ h + h @ chirality, 0., atol=1e-14)

    def test_static_radial_vertex_polynomial_is_not_zero(self):
        for n in (2, 3, 4):
            c = n*(n*n-1)/4
            for velocity in (0., 1/6, .25):
                expected = c*(-1/20736-25*velocity**2/288+35*velocity**4/16)
                assert_allclose(mass_sum_coefficient(n, velocity_ratio=velocity,
                                                    radial_derivative=True), expected, atol=2e-13)

    def test_ghost_sector_matches_resummed_scalar_bubble(self):
        n, q, omega = 3, 1/3, 1/6
        casimir = (n*n-1)/4
        a = casimir*q*q
        b = a-omega*omega
        coefficient = -n*casimir*q/2*(3*a*a/8+a*b/2+b*b)
        assert_allclose(mixed_vertex(n, 6)['ghost']['raw'], coefficient, rtol=1e-13)

    def test_on_shell_mixed_vertex_and_off_shell_control(self):
        for n in (1, 2, 3, 4):
            for power in (2, 4, 6, 8):
                assert_allclose(mixed_vertex(n, power)['total'], 0., atol=5e-12)
        assert_allclose(mixed_vertex(2, 8, breathing_phase=np.pi/2)['total'],
                        0., atol=1e-13)
        casimir_trace = 2*(2**2-1)/4
        for omega in (0., .1, .25):
            expected = (-5*casimir_trace/41472*(36*omega**2-1)*(3276*omega**2+1))
            assert_allclose(mixed_vertex(2, 6, orbit_frequency=omega)['total'],
                            expected, rtol=1e-10)
            self.assertGreater(abs(expected), 1e-5)

    def test_next_order_cancellation_requires_frequency_dependence(self):
        full = exact_rank_two_vertex(8)
        instantaneous = exact_rank_two_vertex(8, include_frequency_shifts=False)
        self.assertEqual(full['total'], (0, 0))
        self.assertEqual(instantaneous['total'], (Fraction(245, 373248), 0))
        self.assertTrue(all(full[s][0] != 0 for s in ('boson', 'fermion', 'ghost')))
        numerical = mixed_vertex(2, 8)
        for sector in ('boson', 'fermion', 'ghost'):
            assert_allclose(numerical[sector]['weighted'], float(full[sector][0]), atol=2e-15)


if __name__ == '__main__':
    unittest.main()
