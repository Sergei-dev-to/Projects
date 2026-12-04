from fractions import Fraction
import unittest

import numpy as np
from numpy.testing import assert_allclose

from bmn_orbit_source_gate import su2_generators
from bmn_radial_orbit_vertex import gamma_matrices, mass_vertices
from bmn_probe_pair_vertex import (
    ghost_probe_pair_resummed, probe_mass_vertices, probe_pair_casimir_degree_bound,
    probe_pair_coefficient, probe_pair_vertices,
)


class ProbePairVertexTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.results = {(n, p): probe_pair_coefficient(n, p, exact=True)
                       for p in (3, 5, 7, 9)
                       for n in range(1, max(2, probe_pair_casimir_degree_bound(p)+2))}

    def test_fermion_vertices_from_first_order_operator(self):
        n, y = 3, .13
        generators, gamma = su2_generators(n), gamma_matrices()
        unit = np.eye(16*n)
        h0 = (sum(np.kron(j/3, g) for j, g in zip(generators, gamma))
              - 1j*np.kron(np.eye(n), gamma[0] @ gamma[1] @ gamma[2])/4)
        assert_allclose(h0 @ h0, mass_vertices(n, 'fermion')[0], atol=2e-15)
        for direction in (0, 1, 2):
            static, velocity = probe_mass_vertices(n, 'fermion', direction)
            h = h0 + y*np.kron(np.eye(n), gamma[direction])
            assert_allclose(h @ h, h0 @ h0 + y*static+y*y*unit, atol=2e-15)
            assert_allclose(velocity, np.kron(np.eye(n), gamma[direction]))
            # An unused gamma anticommutes with H: paired first-order spectrum.
            chiral = np.kron(np.eye(n), gamma[5])
            assert_allclose(chiral @ h+h @ chiral, 0., atol=2e-15)

    def test_boson_vertices_from_general_commutator_operator(self):
        n, y = 2, .13
        generators = su2_generators(n)
        for direction in (0, 1, 2):
            k = [j/3 + (y*np.eye(n) if i == direction else 0.)
                 for i, j in enumerate(generators)]
            actual = np.kron(np.eye(10), sum(j @ j for j in k))
            for i in range(1, 10):
                actual[i*n:(i+1)*n, i*n:(i+1)*n] += np.eye(n)*(1/9 if i < 4 else 1/36)
            for i, j, d in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
                insertion = 2*(k[i] @ k[j]-k[j] @ k[i])-1j*k[d]
                actual[(i+1)*n:(i+2)*n, (j+1)*n:(j+2)*n] += insertion
                actual[(j+1)*n:(j+2)*n, (i+1)*n:(i+2)*n] -= insertion
            static, velocity = probe_mass_vertices(n, 'boson', direction)
            expected = mass_vertices(n, 'boson')[0]+y*static+y*y*np.eye(10*n)
            assert_allclose(actual, expected, atol=2e-15)
            assert_allclose(velocity[:n, (direction+1)*n:(direction+2)*n], 2j*np.eye(n))

    def test_ghost_against_independent_resummed_loops(self):
        for (n, power), result in self.results.items():
            self.assertEqual(result['ghost']['exact_weighted'],
                             (ghost_probe_pair_resummed(n, power), Fraction()))

    def test_exact_rank_polynomial_cancellation(self):
        for (n, power), result in self.results.items():
            self.assertEqual(result['exact_total'], (Fraction(), Fraction()), (n, power))
        self.assertEqual(probe_pair_casimir_degree_bound(7), 2)
        self.assertEqual(probe_pair_casimir_degree_bound(9), 3)
        self.assertEqual(probe_pair_coefficient(2, 1, exact=True)['exact_total'],
                         (Fraction(), Fraction()))

    def test_rotation_and_representation_controls(self):
        reference = self.results[2, 7]
        for direction in (0, 1, 2):
            result = probe_pair_coefficient(2, 7, direction=direction)
            for sector in ('boson', 'fermion', 'ghost'):
                assert_allclose(result[sector]['weighted'], reference[sector]['weighted'], atol=1e-12)
        self.assertEqual(reference['boson']['exact_weighted'][0], Fraction(69755, 41472))
        self.assertEqual(reference['fermion']['exact_weighted'][0], Fraction(-34433, 20736))

    def test_velocity_and_quadratic_controls(self):
        self.assertEqual(probe_pair_coefficient(2, 7, exact=True, include_velocity=False)['exact_total'],
                         (Fraction(-35, 288), Fraction()))
        self.assertEqual(probe_pair_coefficient(2, 7, exact=True,
                                               include_direct_quadratic=False)['exact_total'],
                         (Fraction(-35, 2304), Fraction()))
        with self.assertRaises(ValueError):
            probe_pair_vertices(2, 'boson', include_source_leg=True)


if __name__ == '__main__':
    unittest.main()
