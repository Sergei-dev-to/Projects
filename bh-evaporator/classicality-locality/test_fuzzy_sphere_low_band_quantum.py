import unittest
import numpy as np
import sympy as sp
from fuzzy_sphere_low_band_quantum import evaluate, weyl_matrix, occupations, high_vacuum_quadratic, report, vacuum_access
from fuzzy_sphere_full_low_band import calculate
from fuzzy_sphere_quantum_chart import chart
from fuzzy_sphere_weak_strain_expansion import coefficients


class LowBandQuantumTests(unittest.TestCase):
    def test_weyl_contractions_of_one_oscillator(self):
        z, b = sp.symbols('z b')
        for number in range(4):
            matrix = weyl_matrix(z*z*b*b, (z,), (b,), [(number,)])
            self.assertAlmostEqual(matrix[0, 0].real, number*number+number+.5)

    def test_n2_independent_virtual_sum_matches_symbolic_normal_form(self):
        result, symbolic = evaluate(2), calculate()
        expected = weyl_matrix(symbolic['quartic'], symbolic['z'], symbolic['bars'], occupations())
        difference = result['effective']-expected
        difference -= np.trace(difference)/len(difference)*np.eye(len(difference))
        np.testing.assert_allclose(difference, 0., atol=2e-12)
        block = result['scalar_block']
        self.assertAlmostEqual((block[1, 1]-block[0, 0]).real, -10/9)
        self.assertAlmostEqual(block[0, 1].real, -np.sqrt(5)/36)
        self.assertAlmostEqual(report(2)['maximum_effective_conversion'], 1/81)

    def test_full_virtual_modes_and_scalar_symmetry_at_n3(self):
        result = evaluate(3)
        self.assertGreater(result['virtual_states'], 1000)
        self.assertLess(result['hermiticity_error'], 1e-11)
        self.assertLess(result['scalar_leakage'], 1e-11)
        self.assertAlmostEqual(result['scalar_block'][0, 1].real, -np.sqrt(5)/36)
        self.assertGreater((result['scalar_block'][1, 1]-result['scalar_block'][0, 0]).real, 8.)
        self.assertLess(np.linalg.norm(result['data']['tensor'][:6, :6, 6:]), 1e-11)

    def test_high_vacuum_contractions_against_native_quartic_symbol(self):
        result, c = evaluate(3), chart(3)
        data = result['data']
        transform = np.einsum('aijk,bikj->ab', c['matrices'], data['basis']).real
        rng = np.random.default_rng(70241)
        q, p = np.zeros((2, len(data['omega'])))
        q[:6], p[:6] = rng.normal(size=(2, 6))

        def symbol(q, p):
            terms = coefficients(3, transform @ q)
            momentum = transform @ p
            return terms['potential4']+.5*momentum @ terms['metric2'] @ momentum

        baseline, accumulated = symbol(q, p), 0.
        for j in range(6, len(q)):
            shift = np.zeros_like(q)
            shift[j] = np.sqrt(1/(2*data['omega'][j]))
            accumulated += (symbol(q+shift, p)+symbol(q-shift, p))/2-baseline-symbol(shift, np.zeros_like(p))
            shift[j] = np.sqrt(data['omega'][j]/2)
            accumulated += (symbol(q, p+shift)+symbol(q, p-shift))/2-baseline
        qq, pp = high_vacuum_quadratic(data)
        expected = .5*q[:6] @ qq @ q[:6]+.5*p[:6] @ pp @ p[:6]
        self.assertAlmostEqual(accumulated, expected, places=9)

    def test_label_and_phase_access_from_reduced_density_matrices(self):
        for n in (2, 3):
            for time in (0., .2, None):
                result = vacuum_access(n, time)
                p = result['conversion']
                self.assertAlmostEqual(result['collective_label_distance'], p)
                self.assertAlmostEqual(result['collective_phase_distance'], np.sqrt(p))
                self.assertAlmostEqual(result['single_label_distance'], p/5)
                self.assertAlmostEqual(result['single_phase_distance'], np.sqrt(p/5))
                if time is None:
                    self.assertAlmostEqual(p, report(n)['maximum_effective_conversion'])


if __name__ == '__main__':
    unittest.main()
