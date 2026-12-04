import unittest

import sympy as sp

from ctm_matter_closure import MatterClosure


class CTMMatterClosureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.model = MatterClosure(2)

    def test_gravity_algebra_and_tensor_multiplicities(self):
        m = self.model
        self.assertEqual([p[2] for p in m.pairs[:4]], [6, 2, 2, 6])
        self.assertEqual(sp.expand(m.bracket(*m.gravity)
                                  - m.rotation(m.structure(0, 1))), 0)

    def test_general_quadratic_residual(self):
        m = self.model
        predicted = ((m.c**2-4*m.a*m.b-1)
                     * m.rotation(m.structure(0, 1, False), matter=True)
                     - m.rotation(m.structure(0, 1)-m.structure(0, 1, False), matter=True))
        self.assertEqual(sp.expand(m.residual()-predicted), 0)

    def test_rotation_covariance(self):
        m = self.model
        v = sp.Matrix([[0, 1], [-1, 0]])
        j = m.rotation(v)+m.rotation(v, matter=True)
        total = sp.Matrix([g+h for g, h in zip(m.gravity, m.matter)])
        for i in range(2):
            self.assertEqual(sp.expand(m.bracket(j, total[i])+(v*total)[i]), 0)

    def test_zero_cosmological_indefinite_couplings_close(self):
        m = self.model
        for a, b, c in [(sp.Rational(1, 2), -sp.Rational(1, 2), 0), (0, 0, 1)]:
            self.assertEqual(m.residual().subs({m.cosmological: 0, m.a: a, m.b: b, m.c: c}), 0)
        self.assertNotEqual(m.residual().subs({m.cosmological: 0, m.a: sp.Rational(1, 2),
                                              m.b: sp.Rational(1, 2), m.c: 0}), 0)

    def test_positive_cosmological_failure_on_constraint_surface(self):
        m = self.model
        fixed = dict(zip(m.p.values(), [1, 2, 4, 7]))
        fixed.update(dict(zip(m.x, [1, 0])))
        fixed.update(dict(zip(m.k, [0, 1])))
        fixed.update({m.cosmological: 1, m.a: sp.Rational(1, 2),
                      m.b: -sp.Rational(1, 2), m.c: 0})
        v = sp.Matrix([[0, 1], [-1, 0]])
        total = [g+h for g, h in zip(m.gravity, m.matter)]
        constraints = total+[m.rotation(v)+m.rotation(v, matter=True)]
        equations = [expression.subs(fixed) for expression in constraints]
        solutions = sp.linsolve(equations, list(m.q.values()))
        self.assertNotEqual(solutions, sp.EmptySet)
        point = dict(zip(m.q.values(), next(iter(solutions))))
        for equation in equations:
            self.assertEqual(sp.simplify(equation.subs(point, simultaneous=True)), 0)
        self.assertEqual(m.residual().subs(fixed), 2)
        self.assertEqual(sp.simplify(m.bracket(*total).subs(fixed)
                                    .subs(point, simultaneous=True)), 2)

    def test_frozen_mode_stability_discriminant(self):
        m = self.model
        flow = sp.Matrix([[m.c, 2*m.a], [-2*m.b, -m.c]])
        self.assertEqual(sp.simplify(flow*flow-(m.c**2-4*m.a*m.b)*sp.eye(2)),
                         sp.zeros(2))
        # Closure sets this discriminant to +1, not the negative value
        # required for an oscillatory frozen-background mode.
        self.assertEqual((m.a*m.b-m.c**2/4).subs(m.a*m.b, (m.c**2-1)/4),
                         -sp.Rational(1, 4))

    def test_dimension_three_pair_general_identity(self):
        m = MatterClosure(3)
        i, j = 0, 2
        expected = ((m.c**2-4*m.a*m.b-1)
                    * m.rotation(m.structure(i, j, False), matter=True)
                    - m.rotation(m.structure(i, j)-m.structure(i, j, False), matter=True))
        self.assertEqual(sp.expand(m.residual(i, j)-expected), 0)


if __name__ == "__main__":
    unittest.main()
