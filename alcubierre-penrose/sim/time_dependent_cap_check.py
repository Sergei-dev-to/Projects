"""Verify the time-dependent cap pullback and the radiation counterexample."""

import sympy as sp


def longitudinal_metric(shift):
    return sp.Matrix([[shift**2 - 1, -shift], [-shift, 1]])


def assert_zero(matrix):
    assert matrix.applyfunc(sp.simplify) == sp.zeros(*matrix.shape)


def main():
    U, kappa = sp.symbols("U kappa", positive=True)
    V = sp.Symbol("V", real=True)
    y, z, p, d, h, epsilon = sp.symbols("y z p d h epsilon", real=True)
    jacobian = sp.Matrix([[-1 / (kappa * U), 0], [V, U]])
    # d and h denote smooth functions evaluated at (UV,y,z).
    # The pullback is algebraic in them.
    shift = -1 - kappa * U * V + U**2 * V**2 * d + epsilon * U**p * h
    pulled_back = jacobian.T * longitudinal_metric(shift) * jacobian
    b = (V**2 * d + epsilon * U**(p - 2) * h) / kappa
    cap = sp.Matrix([
        [U**2 * b**2 - 2 * b / kappa, U**2 * b - 1 / kappa],
        [U**2 * b - 1 / kappa, U**2],
    ])
    assert_zero(pulled_back - cap)
    assert sp.simplify(cap.det()) == -kappa**-2
    cap_at_join = cap.subs({p: 2, h: y**2 + z**2}).subs(U, 0)
    expected_at_join = -2 * (V**2 * d + epsilon * (y**2 + z**2)) / kappa**2
    assert sp.simplify(cap_at_join[0, 0] - expected_at_join) == 0
    print("Exact cap pullback and nondegenerate rounded-front example verified.")

    Ttt, Ttx, Txx = sp.symbols("Ttt Ttx Txx")
    stress = sp.Matrix([[Ttt, Ttx], [Ttx, Txx]])
    Tuu = (jacobian.T * stress * jacobian)[0, 0]
    assert sp.simplify(kappa**2 * U**2 * Tuu
                       - (Ttt - 2 * kappa * U * V * Ttx + kappa**2 * U**2 * V**2 * Txx)) == 0

    # In the affine-profile cap (b=0), phi=V is null and harmonic.
    # Its stress is dV tensor dV, extended by zero in the transverse directions.
    affine_cap = sp.diag(cap.subs({d: 0, epsilon: 0}), 1, 1)
    inverse = affine_cap.inv()
    volume = sp.sqrt(-affine_cap.det())
    coordinates = (U, V, y, z)
    assert inverse[1, 1] == 0
    assert sp.simplify(sum(sp.diff(volume * inverse[i, 1], c)
                           for i, c in enumerate(coordinates))) == 0
    dV_original = jacobian.inv()[1, :]
    null_stress = dV_original.T * dV_original
    assert null_stress[0, 0] == kappa**2 * V**2
    assert sp.simplify((jacobian.T * null_stress * jacobian)[0, 0]) == 0
    print("Full stress transformation and regular null stress with nonzero T_tt verified.")


if __name__ == "__main__":
    main()

