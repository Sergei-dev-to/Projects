import unittest
import numpy as np
import sympy as sp
from fuzzy_sphere_diagonal_normal_form import calculate, quartic_normal_form, poisson
from fuzzy_sphere_physical_modes import physical_modes, gradient, potential, comm
from fuzzy_sphere_radial_floquet import evaluate


class DiagonalNormalFormTests(unittest.TestCase):
    def test_classical_ansatz_matches_native_force_potential_and_gauss(self):
        background = physical_modes(4)['background']
        a = np.array([1.03, .97, 1.01])
        x = a[:, None, None]*background
        native_force = -gradient(x, 1.)
        reduced_force = np.array([-a[i]*sum(a[j]**2 for j in range(3) if j != i)
                                  +2*np.prod(np.delete(a, i)) for i in range(3)])
        np.testing.assert_allclose(native_force, reduced_force[:, None, None]*background, atol=1e-12)
        inertia = np.trace(background[0] @ background[0]).real
        expected_potential = sum(a[i]**2*a[j]**2 for i in range(3) for j in range(i))/2-2*np.prod(a)
        self.assertAlmostEqual(potential(x, 1.)/inertia, expected_potential)
        velocity = np.array([.01, -.02, .03])[:, None, None]*background
        np.testing.assert_allclose(sum(comm(q, p) for q, p in zip(x, velocity)), 0., atol=1e-13)

    def test_cubic_homological_equation_and_resonant_band_action(self):
        result = calculate()
        total_action = sum(a*b for a, b in zip(result['z'], result['bars']))
        self.assertEqual(sp.simplify(result['cubic']+poisson(result['omega']*total_action,
            result['generator'], result['z'], result['bars'])), 0)
        self.assertEqual(poisson(total_action, result['quartic'], result['z'], result['bars']), 0)

    def test_single_oscillator_duffing_and_cubic_shift(self):
        z, bar = sp.symbols('z bar')
        a, b, omega = sp.symbols('a b omega', positive=True)
        q = (z+bar)/sp.sqrt(2*omega)
        result = quartic_normal_form(a*q**3/3, b*q**4/4, (z,), (bar,), omega)
        expected = (3*b/(8*omega**2)-5*a*a/(12*omega**4))*z*z*bar*bar
        self.assertEqual(sp.simplify(result['quartic']-expected), 0)

    def test_native_pair_conversion_and_independent_degenerate_floquet(self):
        result = calculate()
        zr, zu, zv = result['z']
        br, bu, bv = result['bars']
        polynomial = sp.Poly(result['quartic'], *result['z'], *result['bars'])
        a = polynomial.coeff_monomial(zr**2*br**2)
        c = polynomial.coeff_monomial(zr*br*zu*bu)
        g = polynomial.coeff_monomial(zr**2*bu**2)
        self.assertEqual(g, -sp.Rational(1, 72))
        self.assertNotEqual(poisson(zr*br, result['quartic'], result['z'], result['bars']), 0)
        relative_frequency_per_energy = sp.sqrt((c-2*a)**2-(2*g)**2)*3*sp.sqrt(2)/2
        self.assertEqual(sp.simplify(relative_frequency_per_energy), 1)
        numerical = evaluate(.02, 1, 'plus')
        phase = np.arccos(numerical['trace_half'])
        self.assertAlmostEqual(phase/(numerical['period']*numerical['energy_per_radial_mass']), 1., delta=.003)


if __name__ == '__main__':
    unittest.main()
