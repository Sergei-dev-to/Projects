import unittest

import numpy as np
import sympy as sp
from numpy.testing import assert_allclose

from ikkt_dilaton_response import dilaton_ratio, evolve, exponents, linear_matrix, rhs


class DilatonResponseTests(unittest.TestCase):
    def test_original_equation_change_of_variables(self):
        t = sp.symbols("t", real=True)
        b = sp.Function("b")(t)
        a = sp.exp(-3 * t / 2) * b
        transformed = sp.expand(sp.exp(3 * t / 2) *
                                (sp.diff(a, t, 2) + 5 * sp.diff(a, t) + 6 * a))
        self.assertEqual(sp.simplify(transformed -
                         (sp.diff(b, t, 2) + 2 * sp.diff(b, t) + 3 * b / 4)), 0)
        eps = sp.diff(a, t) / (2 * a)
        rho2 = sp.exp(3 * t) * a**2 * (1 + eps)
        self.assertEqual(sp.simplify(4 * rho2 - b**2 - 2 * b * sp.diff(b, t)), 0)

    def test_independent_symbolic_linearization(self):
        x, velocity, p = sp.symbols("x velocity p", real=True)
        b = 1 + x
        ratio = sp.sqrt(b**2 + 2 * b * velocity)
        acceleration = 3 * b**(-sp.Rational(1, 3)) * ratio**p / 4 - 2 * velocity - 3 * b / 4
        stiffness = sp.diff(acceleration, x).subs({x: 0, velocity: 0})
        damping = sp.diff(acceleration, velocity).subs({x: 0, velocity: 0})
        self.assertEqual(sp.simplify(stiffness - (3 * p / 4 - 1)), 0)
        self.assertEqual(sp.simplify(damping - (3 * p / 4 - 2)), 0)
        z = sp.symbols("z")
        self.assertEqual(sp.factor(z**2 - damping * z - stiffness),
                         sp.factor((z + 1) * (z + 1 - 3 * p / 4)))

    def test_nonlinear_jacobian_and_spectrum(self):
        step = 1e-6
        for p in (-2.0, 0.0, 1.0, 4 / 3, 2.0):
            columns = []
            for direction in np.eye(2):
                columns.append((rhs(0, step * direction, p) - rhs(0, -step * direction, p)) / (2 * step))
            assert_allclose(np.column_stack(columns), linear_matrix(p), atol=3e-9)
            assert_allclose(np.sort(np.linalg.eigvals(linear_matrix(p))),
                            np.sort(exponents(p)), atol=2e-8)

    def test_nonlinear_modes_and_critical_family(self):
        for p in (-2.0, 0.0, 1.0, 2.0):
            rate = exponents(p)[1]
            initial = np.array([1e-6, rate * 1e-6])
            result = evolve(p, initial, end=2.0).y[:, -1]
            assert_allclose(result, np.exp(2 * rate) * initial, rtol=2e-4, atol=3e-11)
        for h in (-1.0, -0.1, 0.0, 0.3, 1.0):
            assert_allclose(rhs(0, [h, 0], 4 / 3), [0, 0], atol=1e-14)

    def test_scaling_exception_and_domain(self):
        eps, p = sp.symbols("eps p")
        mismatch = 2 * eps - (p * (3 + 4 * eps) / 2 - 2 - 2 * eps / 3)
        self.assertEqual(sp.simplify(mismatch - (3 + 4 * eps) * (sp.Rational(2, 3) - p / 2)), 0)
        for state in ([0, -0.5], [0, -0.6], [float("nan"), 0]):
            with self.assertRaises(ValueError):
                dilaton_ratio(state)
        self.assertAlmostEqual(dilaton_ratio([0, 0]), 1)


if __name__ == "__main__":
    unittest.main()
