"""Verify the stretching coefficient and the spherical cap calculation."""

import sympy as sp


def christoffel(metric, coordinates):
    inverse = metric.inv()
    indices = range(len(coordinates))
    return [
        [
            [
                sp.simplify(sum(
                    inverse[a, m] * (
                        sp.diff(metric[m, b], coordinates[c])
                        + sp.diff(metric[m, c], coordinates[b])
                        - sp.diff(metric[b, c], coordinates[m])
                    ) for m in indices
                ) / 2)
                for c in indices
            ]
            for b in indices
        ]
        for a in indices
    ]


def check_stretching(kappa):
    t, x, Y, Z, w = sp.symbols("t x Y Z w", real=True)
    coordinates = (t, x, Y, Z)
    v = -1 - kappa * x
    scale_squared = sp.exp(2 * w * t)
    metric = sp.Matrix([
        [v**2 - 1, -v, 0, 0],
        [-v, 1, 0, 0],
        [0, 0, scale_squared, 0],
        [0, 0, 0, scale_squared],
    ])
    gamma = christoffel(metric, coordinates)
    for A in (2, 3):
        # R(t,e_A,t,e_A), where e_A is unit transverse and t is null at x=0.
        curvature = sum(
            metric[0, m] * (
                sp.diff(gamma[m][A][A], t) - sp.diff(gamma[m][0][A], coordinates[A])
                + sum(gamma[m][0][f] * gamma[f][A][A]
                      - gamma[m][A][f] * gamma[f][0][A] for f in range(4))
            )
            for m in range(4)
        ) / scale_squared
        assert sp.simplify(curvature.subs(x, 0) + w * (w + kappa)) == 0
    print("Both transverse null tidal coefficients are -w(w+kappa).")


def check_spherical_cap(kappa):
    U, V = sp.symbols("U V", real=True, nonzero=True)
    theta = sp.symbols("theta", real=True)
    r = 1 / kappa + U * V
    v = -kappa * r
    jacobian = sp.Matrix([[-1 / (kappa * U), 0], [V, U]])
    longitudinal = sp.Matrix([[v**2 - 1, -v], [-v, 1]])
    radial = (jacobian.T * longitudinal * jacobian).applyfunc(sp.simplify)
    assert radial == sp.Matrix([[0, -1 / kappa], [-1 / kappa, U**2]])
    full_metric = sp.diag(radial, r**2, r**2 * sp.sin(theta)**2)
    assert sp.simplify(full_metric.det().subs(U, 0)) == -sp.sin(theta)**2 / kappa**6

    radius = sp.Symbol("r", positive=True)
    radial_shift = sp.Function("v")(radius)
    extrinsic = sp.diag(sp.diff(radial_shift, radius), radial_shift / radius, radial_shift / radius)
    constraint = sp.trace(extrinsic)**2 - sp.trace(extrinsic**2)
    assert sp.simplify(constraint - 2 * sp.diff(radius * radial_shift**2, radius) / radius**2) == 0
    print("Smooth spherical join and the effective density of a radial taper verified.")


def main():
    kappa = sp.Symbol("kappa", positive=True)
    check_stretching(kappa)
    check_spherical_cap(kappa)


if __name__ == "__main__":
    main()

