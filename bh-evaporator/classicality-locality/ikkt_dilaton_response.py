"""Conditional late-time response closure, not the full IKKT equations."""

import json

import numpy as np
from scipy.integrate import solve_ivp


def dilaton_ratio(state):
    """State is (log(B/B_star), d log(B)/d tau); retain epsilon response."""
    h, v = np.asarray(state, dtype=float)
    if not np.isfinite([h, v]).all() or v <= -0.5:
        raise ValueError("Finite state with epsilon > -1 is required")
    return np.exp(h) * np.sqrt(1.0 + 2.0 * v)


def rhs(tau, state, slope):
    h, v = state
    ratio = dilaton_ratio(state)
    if not np.isfinite(slope):
        raise ValueError("Finite response slope required")
    force = 0.75 * np.exp(-4.0 * h / 3.0) * ratio**slope
    return np.array([v, force - v * v - 2.0 * v - 0.75])


def linear_matrix(slope):
    return np.array([[0.0, 1.0], [0.75 * slope - 1.0, 0.75 * slope - 2.0]])


def exponents(slope):
    return np.array([-1.0, 0.75 * slope - 1.0])


def evolve(slope, initial, end=4.0):
    dilaton_ratio(initial)
    if not np.isfinite(end) or end <= 0:
        raise ValueError("Positive finite end time required")
    sol = solve_ivp(
        lambda t, y: rhs(t, y, slope), (0.0, end), initial,
        method="DOP853", rtol=2e-11, atol=2e-13,
    )
    if not sol.success:
        raise RuntimeError(sol.message)
    return sol


if __name__ == "__main__":
    results = []
    for p in (-2.0, 0.0, 1.0, 4.0 / 3.0, 2.0):
        rate = exponents(p)[1]
        initial = np.array([1e-5, rate * 1e-5])
        sol = evolve(p, initial)
        results.append({"slope": p, "exponents": exponents(p).tolist(),
                        "h_final_over_initial": float(sol.y[0, -1] / initial[0]),
                        "linear_ratio": float(np.exp(rate * 4.0))})
    print(json.dumps(results, indent=2))
