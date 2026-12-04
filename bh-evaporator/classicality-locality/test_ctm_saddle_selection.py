from itertools import combinations_with_replacement, permutations
import unittest

import numpy as np
import sympy as sp

from ctm_saddle_locality import circle_saddle, saddle_nullspace, symmetric_basis
from ctm_saddle_selection import (circle_null_tensor, hessian_diagnostic,
                                  phase_action, phase_hessian, saddle_variables)


class CTMSaddleSelectionTests(unittest.TestCase):
    def test_analytic_determinant_gradient_and_nullity(self):
        x = sp.symbols("x0:5")
        determinant = (x[0]**3-2*x[0]*(x[1]**2+x[2]**2)-x[0]*(x[3]**2+x[4]**2)
                       +2*(x[1]**2-x[2]**2)*x[3]+4*x[1]*x[2]*x[4])
        t = sp.symbols("t")
        curve = [(1+t*t)**2, (1-t*t)*(1+t*t), 2*t*(1+t*t),
                 1-6*t*t+t**4, 4*t*(1-t*t)]
        substitution = dict(zip(x, curve))
        for variable in x:
            self.assertEqual(sp.expand(sp.diff(determinant, variable).subs(substitution)), 0)
        columns = []
        for key in combinations_with_replacement(range(5), 3):
            entries = set(permutations(key))
            column = []
            for a in range(5):
                polynomial = sp.Poly(sum(curve[b]*curve[c] for i, b, c in entries if i == a), t)
                column.extend(polynomial.nth(power) for power in range(9))
            columns.append(column)
        matrix = sp.Matrix.hstack(*(sp.Matrix(column) for column in columns))
        self.assertEqual(matrix.rank(), 34)

    def test_analytic_null_matches_svd_with_smoothing(self):
        for smoothing in (0., .5, 1.):
            m = circle_saddle(2, smoothing=smoothing)
            w = circle_null_tensor(m)
            numerical = saddle_nullspace(m["orbit"])[0]
            self.assertAlmostEqual(abs(np.sum(w*numerical)), 1)
            np.testing.assert_allclose(np.einsum("abc,ib,ic->ia", w, m["orbit"], m["orbit"]),
                                       0, atol=1e-13)

    def test_action_flat_on_saddle_family(self):
        m = circle_saddle(2)
        w = circle_null_tensor(m)
        phi, tilde, _ = saddle_variables(m)
        for strength in (-10., -3., 0., 1., 10.):
            self.assertAlmostEqual(phase_action(m, m["P"]+strength*w, phi, tilde), -2.)

    def test_hessian_quadratic_form_by_action_finite_difference(self):
        m = circle_saddle(2)
        p = m["P"]+circle_null_tensor(m)
        phi, tilde, _ = saddle_variables(m)
        basis = symmetric_basis(5)
        rng = np.random.default_rng(78123)
        hessian = phase_hessian(m, p)
        for _ in range(4):
            vector = rng.normal(size=len(hessian))
            vector /= np.linalg.norm(vector)
            dp = np.einsum("a,aijk->ijk", vector[:len(basis)], basis)
            dphi = vector[len(basis):len(basis)+phi.size].reshape(phi.shape)
            dtilde = vector[-len(tilde):]
            step = 1e-4
            plus = phase_action(m, p+step*dp, phi+step*dphi, tilde+step*dtilde)
            minus = phase_action(m, p-step*dp, phi-step*dphi, tilde-step*dtilde)
            central = (plus+minus-2*phase_action(m, p, phi, tilde))/step**2
            self.assertAlmostEqual(central, vector @ hessian @ vector, delta=3e-6)

    def test_exact_phase_flat_direction_is_hessian_null(self):
        m = circle_saddle(2)
        w = circle_null_tensor(m)
        basis = symmetric_basis(5)
        for strength in (-3., 0., 1.):
            hessian = phase_hessian(m, m["P"]+strength*w)
            direction = np.zeros(len(hessian))
            direction[:len(basis)] = np.einsum("aijk,ijk->a", basis, w)
            np.testing.assert_allclose(hessian @ direction, 0, atol=1e-12)

    def test_transverse_rank_changes_at_symmetric_branch(self):
        m = circle_saddle(2)
        w = circle_null_tensor(m)
        for tolerance in (1e-8, 1e-10, 1e-12):
            self.assertEqual(hessian_diagnostic(m, m["P"], tolerance)["nullity"], 28)
            self.assertEqual(hessian_diagnostic(m, m["P"]+w, tolerance)["nullity"], 16)
            self.assertEqual(hessian_diagnostic(m, m["P"]-3*w, tolerance)["nullity"], 16)

    def test_regulator_only_width_is_not_selection_after_removal(self):
        m = circle_saddle(2)
        w = circle_null_tensor(m)
        center = -np.sum(m["P"]*w)
        minimum = np.sum(m["P"]*m["P"])-center**2
        for strength in (-3., 0., 1., 10.):
            self.assertAlmostEqual(np.linalg.norm(m["P"]+strength*w)**2,
                                   minimum+(strength-center)**2)
        # exp(-|P|^2/(4*lambda_reg)) has amplitude width sqrt(2*lambda_reg)
        # on this fixed slice. This is not a physical Born distribution.
        for regulator in (1., 10., 100.):
            offset = np.sqrt(2*regulator)
            self.assertAlmostEqual(np.exp(-offset**2/(4*regulator)), np.exp(-.5))


if __name__ == "__main__":
    unittest.main()
