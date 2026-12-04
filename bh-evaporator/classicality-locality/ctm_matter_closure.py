"""Exact finite-rank audit of a restricted CTM vector-matter ansatz.

Classical Poisson algebra only; no physical Hilbert space is asserted.
Conventions for the gravity sector follow 2109.09896 Appendix A.
"""

from collections import Counter
from itertools import combinations_with_replacement, product
from math import factorial, prod

import sympy as sp


class MatterClosure:
    def __init__(self, dimension=2):
        if dimension not in (2, 3):
            raise ValueError("This exact audit supports dimensions 2 and 3")
        self.n = dimension
        self.keys = list(combinations_with_replacement(range(dimension), 3))
        self.q = dict(zip(self.keys, sp.symbols(f"Q0:{len(self.keys)}")))
        self.p = dict(zip(self.keys, sp.symbols(f"P0:{len(self.keys)}")))
        self.x = sp.symbols(f"x0:{dimension}")
        self.k = sp.symbols(f"k0:{dimension}")
        self.cosmological, self.a, self.b, self.c = sp.symbols("Lambda a b c", real=True)
        self.pairs = [(self.q[key], self.p[key],
                       prod(factorial(count) for count in Counter(key).values()))
                      for key in self.keys]
        self.pairs += list(zip(self.x, self.k, [1]*dimension))
        self.gravity = [self._gravity(i) for i in range(dimension)]
        self.matter = [self._matter(i) for i in range(dimension)]

    def tensor(self, values, *indices):
        return values[tuple(sorted(indices))]

    def bracket(self, left, right):
        return sp.expand(sum(weight*(sp.diff(left, q)*sp.diff(right, p)
                                      - sp.diff(left, p)*sp.diff(right, q))
                             for q, p, weight in self.pairs))

    def _gravity(self, a):
        indices = range(self.n)
        cubic = sum(self.tensor(self.p, a, b, c)*self.tensor(self.p, b, d, e)
                    * self.tensor(self.q, c, d, e)
                    for b, c, d, e in product(indices, repeat=4))
        trace = sum(self.tensor(self.q, a, b, b) for b in indices)
        return sp.expand((cubic-self.cosmological*trace)/2)

    def _matter(self, i):
        return sp.expand(sum(self.tensor(self.p, i, j, k)
                             * (self.a*self.k[j]*self.k[k]
                                + self.b*self.x[j]*self.x[k]
                                + self.c*(self.x[j]*self.k[k]+self.k[j]*self.x[k])/2)
                             for j, k in product(range(self.n), repeat=2)))

    def structure(self, i, j, include_cosmological=True):
        left = sp.Matrix(self.n, self.n, lambda a, b: self.tensor(self.p, i, a, b))
        right = sp.Matrix(self.n, self.n, lambda a, b: self.tensor(self.p, j, a, b))
        result = left*right-right*left
        if include_cosmological:
            result[i, j] += 2*self.cosmological
            result[j, i] -= 2*self.cosmological
        return result

    def rotation(self, matrix, matter=False):
        if matter:
            return sp.expand(sum(self.k[a]*matrix[a, b]*self.x[b]
                                 for a, b in product(range(self.n), repeat=2)))
        return sp.expand(sum(matrix[a, b]
                             * (self.tensor(self.p, a, c, d)*self.tensor(self.q, b, c, d)
                                - self.tensor(self.p, b, c, d)*self.tensor(self.q, a, c, d))/4
                             for a, b, c, d in product(range(self.n), repeat=4)))

    def residual(self, i=0, j=1):
        total = [g+m for g, m in zip(self.gravity, self.matter)]
        structure = self.structure(i, j)
        return sp.factor(self.bracket(total[i], total[j])
                         - self.rotation(structure)-self.rotation(structure, matter=True))


if __name__ == "__main__":
    model = MatterClosure()
    print("N=2 closure residual:", model.residual())
