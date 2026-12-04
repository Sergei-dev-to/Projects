"""Adiabatic meter export in the leading clamped supersymmetric fast sector.

A prescribed qubit-controlled pulse is not an autonomous or full radial
model. 'Compensated' denotes matching the fast zero-point energy, not a
proof of supersymmetry of the complete driven apparatus.
"""

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq

from supersymmetric_valley import oscillator


def phase_area(amplitude, duration):
    if amplitude < 0 or duration <= 0:
        raise ValueError("Nonnegative amplitude and positive duration required")
    return duration * quad(lambda s: (np.sqrt(1 + amplitude * np.sin(np.pi*s)**2) - 1) / 2,
                            0, 1, epsabs=1e-12)[0]


def calibrate(duration, frequency_difference):
    if frequency_difference <= 0:
        raise ValueError("Positive frequency difference required")
    target = np.pi / frequency_difference
    upper = 1.0
    while phase_area(upper, duration) < target:
        upper *= 2
    return brentq(lambda amplitude: phase_area(amplitude, duration) - target, 0, upper)


def evolve(omega, duration, amplitude, compensated=False, cutoff=24):
    if omega <= 0 or duration <= 0 or amplitude < 0 or cutoff < 4:
        raise ValueError("Invalid oscillator, pulse or cutoff")
    _, p = oscillator(cutoff + 2)
    p2 = (p @ p)[:cutoff, :cutoff]
    number = np.arange(cutoff)
    difference = number[:, None] - number[None, :]
    initial = np.zeros(cutoff, dtype=complex)
    initial[0] = 1

    def rhs(time, state):
        a = 1 + amplitude * np.sin(np.pi*time/duration)**2
        interaction = omega * (a - 1) * p2 / 2
        if compensated:
            interaction = interaction - omega * (np.sqrt(a) - 1) * np.eye(cutoff) / 2
        return -1j * ((interaction * np.exp(1j * omega * difference * time)) @ state)

    solution = solve_ivp(rhs, (0, duration), initial, method="DOP853", rtol=1e-10, atol=1e-12,
                         max_step=0.3 / omega)
    if not solution.success:
        raise RuntimeError(solution.message)
    final = solution.y[:, -1]
    coherence = final[0]
    return {"coherence": [float(coherence.real), float(coherence.imag)],
            "excitation_number_branch_one": float(number @ np.abs(final)**2),
            "norm_error": float(abs(np.vdot(final, final).real - 1)),
            "adiabatic_phase": float(0 if compensated else -omega * phase_area(amplitude, duration))}


def error(first, second):
    a, b = [complex(*result["coherence"]) for result in (first, second)]
    return float(0.5 - abs(a - b) / 4)


def adiabatic_recoil(area, coupling=1.0, records=1):
    """Consequences of exp(-i*g*r*area*sum(n_meter)), not a radial simulation."""
    if coupling <= 0 or area < 0 or records < 1:
        raise ValueError("Positive coupling and record count, nonnegative area required")
    slope = coupling * area
    return {"meter_qfi": records * slope**2,
            "mean_impulse": -records * slope / 2,
            "impulse_variance": records * slope**2 / 4}


def scan():
    rows = []
    for duration in (4, 16, 64):
        amplitude = calibrate(duration, 4)
        ordinary = [evolve(omega, duration, amplitude) for omega in (4, 8)]
        compensated = [evolve(omega, duration, amplitude, compensated=True) for omega in (4, 8)]
        rows.append({"duration": duration, "amplitude": amplitude,
                     "ordinary": ordinary, "compensated": compensated,
                     "ordinary_receiver_error": error(*ordinary),
                     "compensated_receiver_error": error(*compensated)})
    return {"scope": "Clamped leading fast sector with prescribed meter pulse; no autonomous geometry",
            "results": rows}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    payload = json.dumps(scan(), indent=2, allow_nan=False)
    if args.output:
        args.output.write_text(payload + "\n", encoding="utf-8")
    print(payload)
