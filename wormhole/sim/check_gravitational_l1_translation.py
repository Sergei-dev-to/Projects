"""Symbolic check of the static even-parity l=1 Schwarzschild translation.

The calculation verifies that h = -L_xi g for an infinitesimal displacement
along the polar axis has the components quoted in
notes/gravitational_dipole_thin_shell.md.
"""

from __future__ import annotations

import sympy as sp


def lie_derivative_metric(
    metric: sp.Matrix, coords: tuple[sp.Symbol, ...], vector: sp.Matrix
) -> sp.Matrix:
    """Return (L_vector metric) in the supplied coordinate basis."""

    dimension = len(coords)
    result = sp.zeros(dimension)
    for mu in range(dimension):
        for nu in range(dimension):
            advective = sum(
                vector[alpha] * sp.diff(metric[mu, nu], coords[alpha])
                for alpha in range(dimension)
            )
            index_mu = sum(
                metric[alpha, nu] * sp.diff(vector[alpha], coords[mu])
                for alpha in range(dimension)
            )
            index_nu = sum(
                metric[mu, alpha] * sp.diff(vector[alpha], coords[nu])
                for alpha in range(dimension)
            )
            result[mu, nu] = sp.simplify(advective + index_mu + index_nu)
    return result


def translated_perturbation(
    time_dependent: bool,
) -> tuple[sp.Matrix, sp.Matrix, tuple[str, ...]]:
    t, r, theta, phi = sp.symbols("t r theta phi", real=True)
    mass = sp.symbols("M", real=True)
    if time_dependent:
        displacement = sp.Function("d", real=True)(t)
    else:
        displacement = sp.symbols("d", real=True)
    f = 1 - 2 * mass / r

    metric = sp.diag(-f, 1 / f, r**2, r**2 * sp.sin(theta) ** 2)
    xi = sp.Matrix(
        [
            0,
            displacement * sp.cos(theta),
            -displacement * sp.sin(theta) / r,
            0,
        ]
    )

    perturbation = -lie_derivative_metric(metric, (t, r, theta, phi), xi)
    expected = sp.zeros(4)
    expected[0, 0] = 2 * mass * displacement * sp.cos(theta) / r**2
    expected[1, 1] = (
        2 * mass * displacement * sp.cos(theta) / (r**2 * f**2)
    )
    expected[1, 2] = expected[2, 1] = (
        2 * mass * displacement * sp.sin(theta) / (r * f)
    )
    if time_dependent:
        expected[0, 1] = expected[1, 0] = (
            -sp.diff(displacement, t) * sp.cos(theta) / f
        )
        expected[0, 2] = expected[2, 0] = (
            r * sp.diff(displacement, t) * sp.sin(theta)
        )

    return perturbation, expected, ("t", "r", "theta", "phi")


def check_case(time_dependent: bool) -> None:
    perturbation, expected, labels = translated_perturbation(time_dependent)

    residual = perturbation.applyfunc(sp.simplify) - expected
    residual = residual.applyfunc(sp.simplify)
    assert residual == sp.zeros(4), residual

    case = "time-dependent" if time_dependent else "static"
    print(f"Nonzero components of the {case} h = -L_xi g:")
    for mu in range(4):
        for nu in range(mu, 4):
            component = sp.simplify(perturbation[mu, nu])
            if component != 0:
                print(f"h_{labels[mu]}{labels[nu]} = {component}")
    print("All symbolic residuals vanish.")


def check_shell_junction_algebra() -> None:
    """Check the reflection-symmetric shell formulas in the companion note."""

    mass, radius, q, q_ddot, sound_speed_sq = sp.symbols(
        "M R q q_ddot c_s_sq", real=True
    )
    f_shell = 1 - 2 * mass / radius
    kappa_t = mass / (radius**2 * sp.sqrt(f_shell))
    kappa_s = sp.sqrt(f_shell) / radius

    # Mixed orthonormal Schwarzschild curvature components at the shell:
    # R_{n tau n}^tau and R_{n A n}^B / delta_A^B.
    curvature_t = 2 * mass / radius**3
    curvature_s = -mass / radius**3

    delta_k_t = q_ddot - q * (kappa_t**2 + curvature_t)
    delta_k_s = q * (1 / radius**2 - kappa_s**2 - curvature_s)
    assert sp.simplify(delta_k_s - 3 * mass * q / radius**3) == 0

    delta_sigma = -delta_k_s / (2 * sp.pi)
    delta_pressure = (delta_k_t + delta_k_s) / (4 * sp.pi)
    expected_sigma = -3 * mass * q / (2 * sp.pi * radius**3)
    expected_pressure = (
        q_ddot
        + q
        * (
            mass / radius**3
            - mass**2 / (radius**4 * f_shell)
        )
    ) / (4 * sp.pi)
    assert sp.simplify(delta_sigma - expected_sigma) == 0
    assert sp.simplify(delta_pressure - expected_pressure) == 0

    omega_sq = mass / radius**3 * (
        6 * sound_speed_sq + (radius - 3 * mass) / (radius - 2 * mass)
    )
    barotropic_residual = sp.simplify(
        delta_pressure.subs(q_ddot, -omega_sq * q)
        - sound_speed_sq * delta_sigma
    )
    assert barotropic_residual == 0

    source_jump_t, source_jump_s = sp.symbols("J_hat_t J_hat_s", real=True)
    forced_acceleration = (
        -omega_sq * q
        - (source_jump_t + (1 + 2 * sound_speed_sq) * source_jump_s) / 2
    )
    total_jump_t = 2 * delta_k_t + source_jump_t
    total_jump_s = 2 * delta_k_s + source_jump_s
    forced_eos_residual = sp.simplify(
        (
            (total_jump_t + total_jump_s) / (8 * sp.pi)
            + sound_speed_sq * total_jump_s / (4 * sp.pi)
        ).subs(q_ddot, forced_acceleration)
    )
    assert forced_eos_residual == 0

    print("Reflection-symmetric l=1 shell junction algebra checks out.")
    print(f"delta_sigma = {sp.simplify(delta_sigma)}")
    print(f"delta_pressure = {sp.simplify(delta_pressure)}")
    print(f"omega_1^2 = {sp.simplify(omega_sq)}")
    print("Forced barotropic junction equation checks out.")


def main() -> None:
    check_case(time_dependent=False)
    print()
    check_case(time_dependent=True)
    print()
    check_shell_junction_algebra()


if __name__ == "__main__":
    main()
