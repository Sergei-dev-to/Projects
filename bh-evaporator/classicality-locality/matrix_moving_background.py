"""Fast-sector unitary dynamics on a contracting matrix background.

The radial coordinate is leading BO or self-consistent Ehrenfest, NOT a
quantized slow wavepacket. All fast modes and their residual Gauss constraint
are retained within the tested total-occupation cutoff.
"""

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp

from matrix_fast_transfer import sector


def bo_trajectory(time, initial_radius, mass=1.0, coupling=1.0):
    radius = initial_radius - 2 * coupling * np.asarray(time)**2 / mass
    momentum = -4 * coupling * np.asarray(time)
    phase = coupling * (initial_radius * np.asarray(time)
                        - 2 * coupling * np.asarray(time)**3 / (3 * mass))
    return radius, momentum, phase


def contraction_scales(initial_radius, fraction=0.5, mass=1.0, coupling=1.0):
    if initial_radius <= 0 or mass <= 0 or coupling <= 0 or not 0 < fraction < 1:
        raise ValueError("Positive scales and 0 < fraction < 1 required")
    delta = 1 - fraction
    duration = np.sqrt(delta * mass * initial_radius / (2 * coupling))
    root = np.sqrt(delta)
    angle = duration / (8 * initial_radius**2) * (1 / fraction + np.arctanh(root) / root)
    adiabatic = 4 * duration / (mass * fraction**2 * initial_radius**2)
    return {"bo_time": float(duration), "resonant_angle": float(angle),
            "resonant_transfer_probability": float(np.sin(angle)**2),
            "maximum_bo_adiabatic_parameter": float(adiabatic)}


def evolve(initial_radius, fraction=0.5, mass=1.0, coupling=1.0, cutoff=8,
           feedback="bo", interaction=True, squeezing=True, rtol=1e-9, atol=1e-11,
           input_state="pair"):
    if feedback not in ("bo", "ehrenfest"):
        raise ValueError("Unknown feedback prescription")
    if input_state not in ("pair", "vacuum"):
        raise ValueError("Unknown input state")
    scales = contraction_scales(initial_radius, fraction, mass, coupling)
    data = sector(cutoff)
    number = data["number"]
    difference = number[:, None] - number[None, :]
    potential, squeeze, radial = data["potential"], data["squeeze"], data["radius_squared"]
    initial = data["initial"][:, int(input_state == "pair")]

    def rhs(time, state):
        if feedback == "bo":
            radius, momentum, phase = bo_trajectory(time, initial_radius, mass, coupling)
        else:
            radius, momentum, phase = state[:3].real
        amplitudes = state[3:]
        phases = np.exp(1j * difference * phase)
        hamiltonian = np.zeros_like(potential)
        if interaction:
            hamiltonian += potential / (2 * radius**2)
        if squeezing:
            hamiltonian += (momentum / (mass * radius)) * squeeze
        derivative = -1j * ((hamiltonian * phases) @ amplitudes)
        force = (-4 * coupling if feedback == "bo" else
                 -coupling * np.vdot(amplitudes, (radial * phases) @ amplitudes).real)
        return np.concatenate(([momentum / mass, force, coupling * radius], derivative))

    def contracted(time, state):
        return state[0].real - fraction * initial_radius

    contracted.terminal = True
    contracted.direction = -1
    state0 = np.concatenate(([complex(initial_radius), 0j, 0j], initial))
    end = scales["bo_time"] * (2 if feedback == "ehrenfest" else 1)
    solution = solve_ivp(rhs, (0, end), state0, method="DOP853", rtol=rtol, atol=atol,
                         max_step=0.2 / (coupling * initial_radius),
                         events=contracted if feedback == "ehrenfest" else None)
    if not solution.success:
        raise RuntimeError(solution.message)
    if feedback == "ehrenfest" and not len(solution.t_events[0]):
        raise RuntimeError("The requested contraction was not reached")
    time = solution.t[-1]
    if feedback == "bo":
        radius, momentum, phase = bo_trajectory(time, initial_radius, mass, coupling)
    else:
        radius, momentum, phase = solution.y[:3, -1].real
    amplitudes = solution.y[3:, -1] * np.exp(-1j * number * phase)
    weights = np.abs(data["embedding"] @ amplitudes)**2
    energy_operator = np.diag(coupling * radius * (number + 2)).astype(complex)
    initial_operator = np.diag(coupling * initial_radius * (number + 2)).astype(complex)
    if interaction:
        energy_operator += potential / (2 * radius**2)
        initial_operator += potential / (2 * initial_radius**2)
    energy = momentum**2 / (2 * mass) + np.vdot(amplitudes, energy_operator @ amplitudes).real
    initial_energy = np.vdot(initial, initial_operator @ initial).real
    receiver_distribution = np.bincount(data["receiver_number"], weights=weights,
                                        minlength=cutoff + 1)
    return {
        **scales, "time": float(time), "final_radius": float(radius),
        "pair_transfer_probability": float(abs(np.vdot(data["pair_receiver"], amplitudes))**2),
        "receiver_occupied_probability": float(weights[data["receiver_number"] > 0].sum()),
        "receiver_distribution": receiver_distribution.tolist(),
        "shell_leakage": float(np.sum(np.abs(amplitudes[number != (2 if input_state == "pair" else 0)])**2)),
        "norm_error": float(abs(np.vdot(amplitudes, amplitudes).real - 1)),
        "relative_total_energy_change": float((energy - initial_energy) / initial_energy),
        "evaluations": int(solution.nfev),
    }


def gaussian_control(initial_radius, fraction=0.5, mass=1.0, coupling=1.0):
    """Independent fixed-coordinate mode-function solution without quartic coupling."""
    duration = contraction_scales(initial_radius, fraction, mass, coupling)["bo_time"]
    omega0 = coupling * initial_radius

    def rhs(time, state):
        radius = bo_trajectory(time, initial_radius, mass, coupling)[0]
        return [state[1], -(coupling * radius)**2 * state[0]]

    solution = solve_ivp(rhs, (0, duration),
                         [1 / np.sqrt(2 * omega0) + 0j, -1j * np.sqrt(omega0 / 2)],
                         method="DOP853", rtol=1e-12, atol=1e-13)
    if not solution.success:
        raise RuntimeError(solution.message)
    u, velocity = solution.y[:, -1]
    omega = fraction * omega0
    occupation = (abs(velocity)**2 + omega**2 * abs(u)**2) / (2 * omega) - 0.5
    return {"single_mode_occupation": float(occupation),
            "receiver_occupied_probability": float(occupation / (1 + occupation)),
            "pair_transfer_probability": float(occupation**2 / (1 + occupation)**4)}


def receiver_error(pair_result, vacuum_result):
    """Equal-prior error for receiver occupation measurement, not optimal POVM."""
    pair = np.asarray(pair_result["receiver_distribution"])
    vacuum = np.asarray(vacuum_result["receiver_distribution"])
    return float(0.5 - 0.25 * np.sum(np.abs(pair - vacuum)))


def scan():
    rows = []
    for radius in (8, 16, 32, 64):
        bo = evolve(radius)
        control = evolve(radius, interaction=False)
        vacuum = evolve(radius, input_state="vacuum")
        vacuum_control = evolve(radius, input_state="vacuum", interaction=False)
        feedback = evolve(radius, feedback="ehrenfest")
        fine = evolve(radius, cutoff=10)
        rows.append({"initial_radius": radius, "bo": bo, "no_quartic_same_bo_path": control,
                     "receiver_error_same_bo_path": receiver_error(bo, vacuum),
                     "receiver_error_no_quartic": receiver_error(control, vacuum_control),
                     "gaussian_control": gaussian_control(radius),
                     "ehrenfest": feedback,
                     "cutoff_pair_difference": abs(bo["pair_transfer_probability"] - fine["pair_transfer_probability"]),
                     "cutoff_leakage_difference": abs(bo["shell_leakage"] - fine["shell_leakage"])})
    return {"scope": "Unitary fast sector, semiclassical radial feedback; not fully quantum slow-fast co-emergence",
            "results": rows}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    payload = json.dumps(scan(), indent=2, allow_nan=False)
    if args.output:
        args.output.write_text(payload + "\n", encoding="utf-8")
    print(payload)
