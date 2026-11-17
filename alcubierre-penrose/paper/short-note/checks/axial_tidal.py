"""Exact check of the note's axial tidal identity and the appendix curvature identities."""
import sympy as s

t, x, y, z = X = s.symbols("t x y z", real=True)
v = s.Function("v")(x, y, z)
g = s.Matrix([[v*v-1, -v, 0, 0], [-v, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
gi = g.inv().applyfunc(s.simplify)
G = [[[sum(gi[a, d]*(s.diff(g[d, b], X[c])+s.diff(g[d, c], X[b])-s.diff(g[b, c], X[d]))
           for d in range(4))/2 for c in range(4)] for b in range(4)] for a in range(4)]


def riemann_up(a, b, c, d):
    # (nabla_c nabla_d - nabla_d nabla_c) V^a = R^a_{bcd} V^b
    return (s.diff(G[a][d][b], X[c])-s.diff(G[a][c][b], X[d])
            + sum(G[a][c][e]*G[e][d][b]-G[a][d][e]*G[e][c][b] for e in range(4)))


cache = {}


def riemann(a, b, c, d):
    if (a, b, c, d) not in cache:
        cache[a, b, c, d] = s.simplify(sum(g[a, e]*riemann_up(e, b, c, d) for e in range(4)))
    return cache[a, b, c, d]


def contract(A, B, C, D):
    return s.simplify(sum(A[a]*B[b]*C[c]*D[d]*riemann(a, b, c, d)
                          for a in range(4) for b in range(4) for c in range(4) for d in range(4)
                          if A[a] != 0 and B[b] != 0 and C[c] != 0 and D[d] != 0))


def on_axis(expr):
    # Name every derivative first, so that setting v_y=v_z=0 keeps v_yy, v_yz, v_zz.
    expr = expr.replace(lambda q: isinstance(q, s.Derivative),
                        lambda q: s.Symbol("v_"+"".join(sorted(map(str, q.variables)))))
    return s.simplify(expr.subs({s.Symbol("v_y"): 0, s.Symbol("v_z"): 0}))


e0, e1 = [1, v, 0, 0], [0, 1, 0, 0]
ell, nu = [1, v+1, 0, 0], [s.Rational(1, 2), (v-1)/2, 0, 0]
screen = {y: [0, 0, 1, 0], z: [0, 0, 0, 1]}

# Appendix identities, at a general point.
for A, eA in screen.items():
    for B, eB in screen.items():
        assert s.simplify(contract(ell, eA, ell, eB)
                          - (s.diff(v, A, B)-s.diff(v, A)*s.diff(v, B))) == 0
    assert s.simplify(contract(ell, eA, ell, nu)
                      - ((v-1)*s.diff(v, x, A)/2+s.diff(v, x)*s.diff(v, A))) == 0

# Axial tidal identity: u = Gamma (e0 + beta e1), p_x = Gamma beta.
Gamma, beta = s.symbols("Gamma beta", positive=True)
for A, eA in screen.items():
    for B, eB in screen.items():
        vAB = s.Symbol("v_"+"".join(sorted([str(A), str(B)])))
        r00, r01, r10, r11 = (on_axis(contract(p, eA, q, eB))
                              for p, q in ((e0, e0), (e0, e1), (e1, e0), (e1, e1)))
        tidal = Gamma**2*(r00+beta*(r01+r10)+beta**2*r11)
        assert s.simplify(tidal-Gamma*(Gamma*beta)*vAB) == 0

# The transverse coordinate vectors are parallel along axial curves.
for A in (2, 3):
    assert all(on_axis(s.simplify(G[m][n][A])) == 0 for m in range(4) for n in (0, 1))

# Approach to a wall with v = -1 + kappa*delta: Gamma*p_x*delta^2 -> (E/kappa)^2,
# and delta = E*(tau_*-tau) to leading order, so Gamma*p_x*(tau_*-tau)^2 -> kappa^-2.
E, kappa, delta = s.symbols("E kappa delta", positive=True)
w = -1+kappa*delta
xdot = s.sqrt(E**2-(1-w**2))
gam = (E-w*xdot)/(1-w**2)
px = xdot-w*gam
assert s.limit(gam*px*delta**2, delta, 0, "+") == E**2/kappa**2
assert s.limit(xdot, delta, 0, "+") == E
print("Axial tidal identity, appendix curvature identities and wall limit verified.")
