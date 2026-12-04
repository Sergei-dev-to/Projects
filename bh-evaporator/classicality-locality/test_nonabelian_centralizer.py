"""Finite-group checks of the compact-charge centralizer source audit."""

import itertools
import unittest

import numpy as np


def compose(left, right):
    return tuple(left[right[i]] for i in range(len(left)))


def crossed_product_fixture():
    group = list(itertools.permutations(range(3)))
    indices = {g: i for i, g in enumerate(group)}
    unitaries = []
    for g in group:
        permutation = np.eye(3)[:, g]
        implementer = np.kron(permutation, permutation)
        right = np.zeros((6, 6))
        for row, h in enumerate(group):
            right[row, indices[compose(h, g)]] = 1.
        unitaries.append(np.kron(implementer, right))
    matter = []
    for i in range(3):
        for j in range(3):
            unit = np.zeros((3, 3))
            unit[i, j] = 1.
            matter.append(np.kron(np.kron(unit, np.eye(3)), np.eye(6)))
    basis = [a@u for a in matter for u in unitaries]
    omega = np.eye(3).ravel()/np.sqrt(3)
    return group, unitaries, matter, basis, omega


class NonabelianCentralizerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.group, cls.units, cls.matter, cls.basis, cls.omega = crossed_product_fixture()

    def state(self, f):
        f = np.asarray(f, dtype=complex)
        return np.kron(self.omega, f/np.linalg.norm(f))

    def residual(self, vector):
        return max(abs(np.vdot(vector, u@(a@vector)-a@(u@vector)))
                   for u in self.units for a in self.basis)

    def test_group_law_and_noncommutativity(self):
        indices = {g: i for i, g in enumerate(self.group)}
        for i, g in enumerate(self.group):
            for j, h in enumerate(self.group):
                np.testing.assert_allclose(self.units[i]@self.units[j],
                                           self.units[indices[compose(g, h)]])
        self.assertGreater(np.linalg.norm(self.units[1]@self.units[2]
                                         -self.units[2]@self.units[1]), 1.)

    def test_class_apparatus_gives_full_group_centralizer_inclusion(self):
        # Fixed-point count labels the three conjugacy classes of S_3.
        class_f = [1. if g == (0, 1, 2) else
                   (.13 if sum(g[i] == i for i in range(3)) == 1 else .21)
                   for g in self.group]
        for f in ([1., 0., 0., 0., 0., 0.], class_f):
            vector = self.state(f)
            self.assertLess(self.residual(vector), 1e-13)
            # A separating vector makes the state faithful on this algebra.
            columns = np.column_stack([a@vector for a in self.basis])
            self.assertEqual(np.linalg.matrix_rank(columns), len(self.basis))

    def test_nonclass_apparatus_can_break_inclusion(self):
        vector = self.state([1., .2, .35, .1, .17, .42])
        self.assertGreater(self.residual(vector), .01)

    def test_correlation_criterion_matches_full_algebra(self):
        indices = {g: i for i, g in enumerate(self.group)}
        for f in ([1., 0., 0., 0., 0., 0.], [1., .2, .35, .1, .17, .42]):
            vector = self.state(f)
            gamma = [np.vdot(vector, u@vector) for u in self.units]
            defect = max(abs(gamma[indices[compose(g, h)]]
                             -gamma[indices[compose(h, g)]])
                         for g in self.group for h in self.group)
            self.assertEqual(defect < 1e-13, self.residual(vector) < 1e-13)

    def test_group_center_is_not_automatically_centralizer_center(self):
        vector = self.state([1., 0., 0., 0., 0., 0.])
        projection = sum(self.units)/6
        np.testing.assert_allclose(projection@projection, projection, atol=1e-14)
        for u in self.units:
            np.testing.assert_allclose(projection@u, u@projection, atol=1e-14)
        # Here the state is tracial on the full finite crossed product.
        a = self.matter[1]
        self.assertLess(max(abs(np.vdot(vector, a@(b@vector)-b@(a@vector)))
                            for b in self.basis), 1e-13)
        self.assertGreater(np.linalg.norm(projection@a-a@projection), .1)

    def test_canonical_extension_modular_operator_is_spectator(self):
        trivial = np.ones((3, 3))/3
        rho = .5*trivial+.25*(np.eye(3)-trivial)
        values, vectors = np.linalg.eigh(rho)
        root = (vectors*np.sqrt(values))@vectors.conj().T
        vector = np.kron(root.ravel(), [1., 0., 0., 0., 0., 0.])
        columns = np.column_stack([a@vector for a in self.basis])
        adjoints = np.column_stack([a.conj().T@vector for a in self.basis])
        # S=T conjugation; solve S(a Omega)=a^* Omega on a complete basis.
        tomita = np.linalg.solve(columns.conj().T, adjoints.T).T
        modular = tomita.T@tomita.conj()
        expected = np.kron(np.kron(rho, np.linalg.inv(rho).T), np.eye(6))
        np.testing.assert_allclose(modular, expected, atol=1e-12)
        self.assertGreater(np.linalg.norm(modular-np.eye(54)), 1.)


if __name__ == "__main__":
    unittest.main()
