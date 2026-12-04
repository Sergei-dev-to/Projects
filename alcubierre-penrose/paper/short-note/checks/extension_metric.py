"""Exact check of the note's compact regular extension metric."""
import sympy as s

U, V, kappa, d = s.symbols("U V kappa d", nonzero=True, real=True)
v = -1-kappa*U*V+U**2*V**2*d
# t=-log(U)/kappa, x=x_H+UV; d denotes d(UV,y,z).
# The pullback uses the value of d but no derivatives of it.
jacobian = s.Matrix([[-1/(kappa*U), 0], [V, U]])
original = s.Matrix([[v*v-1, -v], [-v, 1]])
pulled_back = s.simplify(jacobian.T*original*jacobian)
b = V**2*d/kappa
compact = s.Matrix([[U**2*b*b-2*b/kappa, U**2*b-1/kappa],
                    [U**2*b-1/kappa, U**2]])
assert s.simplify(pulled_back-compact) == s.zeros(2)
assert s.simplify(compact.det()) == -1/kappa**2
print("Exact pullback and determinant verified; coefficients are smooth at U=0.")

# Appendix B.3: kappa=1, v=-1-s-s^2/2 (so b=-V^2/2), A=-V/(1+s/2), B=-U(1+s/2).
A, B, h = s.symbols("A B h", real=True)
cap = compact.subs({kappa: 1, d: -s.Rational(1, 2)})
Aexpr, Bexpr = -V/(1+U*V/2), -U*(1+U*V/2)
J = s.Matrix([[s.diff(Aexpr, U), s.diff(Aexpr, V)],
              [s.diff(Bexpr, U), s.diff(Bexpr, V)]])
f = 2*B**2+A*B**3+A**2*B**4/4
gAB = s.Matrix([[f, -1], [-1, 0]])
assert s.simplify(J.T*gAB.subs({A: Aexpr, B: Bexpr})*J-cap) == s.zeros(2)
# Translated join: mismatch vanishes with two B-derivatives, third is 6h.
mismatch = s.expand(f.subs(A, A+h)-f)
assert [s.diff(mismatch, B, k).subs(B, 0) for k in range(4)] == [0, 0, 0, 6*h]
# Scalar curvature of the axial metric (transverse part is flat).
X = [A, B]
gi = gAB.inv()
Gam = [[[sum(gi[a, e]*(s.diff(gAB[e, b_], X[c])+s.diff(gAB[e, c], X[b_])
                        - s.diff(gAB[b_, c], X[e]))/2 for e in range(2))
         for c in range(2)] for b_ in range(2)] for a in range(2)]
def ricci(b_, c):
    return sum(s.diff(Gam[a][c][b_], X[a])-s.diff(Gam[a][a][b_], X[c])
               + sum(Gam[a][a][e]*Gam[e][c][b_]-Gam[a][c][e]*Gam[e][a][b_]
                     for e in range(2)) for a in range(2))
R = s.simplify(sum(gi[b_, c]*ricci(b_, c) for b_ in range(2) for c in range(2)))
assert s.simplify(R-(4+6*A*B+3*A**2*B**2)) == 0
# Reflection (U,V)->(-U,-V) sends (A,B) to (-A,-B).
assert s.simplify(Aexpr.subs({U: -U, V: -V}, simultaneous=True)+Aexpr) == 0
assert s.simplify(Bexpr.subs({U: -U, V: -V}, simultaneous=True)+Bexpr) == 0
print("Translated join verified: C^2 but not C^3 at B=0, scalar curvature 4 there.")
