"""Quantum radial completion of the conditional matrix fast-sector model.

This is a declared half-line radial Hamiltonian, not the full gauge-reduced
matrix theory. The fixed-coordinate solver does not assume a BO trajectory.
"""

import argparse
import json
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.sparse.linalg import expm_multiply

from matrix_fast_transfer import sector
from matrix_moving_background import contraction_scales


def grid_and_packet(radius, width, points, lower=0.15, upper=1.4):
    if radius <= 0 or width <= 0 or points < 16 or not 0 < lower < 1 < upper:
        raise ValueError("Positive radius, width and valid grid required")
    edges = np.linspace(lower * radius, upper * radius, points + 2)
    grid = edges[1:-1]
    packet = np.exp(-(grid - radius)**2 / (4 * width**2))
    packet /= np.linalg.norm(packet)
    return grid, edges[1] - edges[0], packet


def kinetic(points, spacing, mass, grid=None, coupling=1.0, correction=False):
    """Sixth-order symmetric stencil; wavefunctions must avoid the edges."""
    if mass <= 0:
        raise ValueError("Positive radial mass required")
    coefficients = [-1 / 90, 3 / 20, -3 / 2, 49 / 18, -3 / 2, 3 / 20, -1 / 90]
    result = sparse.diags(coefficients, range(-3, 4), shape=(points, points),
                          format="csr") / (2 * mass * spacing**2)
    if correction:
        if np.min(mass * coupling * grid**3) <= 1:
            raise ValueError("Velocity expansion is uncontrolled on this grid")
        p = momentum(points, spacing)
        result = result - p @ sparse.diags(1 / grid**3) @ p / (2 * mass**2 * coupling)
    return result


def momentum(points, spacing):
    coefficients = [-1 / 60, 3 / 20, -3 / 4, 3 / 4, -3 / 20, 1 / 60]
    return -1j * sparse.diags(coefficients, [-3, -2, -1, 1, 2, 3],
                              shape=(points, points), format="csr") / spacing


def clean_sparse(array):
    result = np.array(array, copy=True)
    result[np.abs(result) < 1e-12] = 0
    return sparse.csr_matrix(result)


def evolve(radius=16.0, width=1.0, points=320, mass=1.0, coupling=1.0,
           cutoff=8, fraction=0.5, model="full", interaction=True,
           geometric=True, velocity_correction=True, lower=0.15, upper=1.4):
    if model not in ("full", "moving", "projected"):
        raise ValueError("Unknown model")
    grid, spacing, packet = grid_and_packet(radius, width, points, lower, upper)
    duration = contraction_scales(radius, fraction, mass, coupling)["bo_time"]
    radial_kinetic = kinetic(points, spacing, mass, grid, coupling,
                             correction=model == "projected" and velocity_correction)
    if model in ("full", "moving"):
        data = sector(cutoff)
        count = len(data["number"])
        omega0 = coupling * radius
        fixed = np.diag(omega0 * (data["number"] + 2)).astype(complex)
        if interaction:
            fixed += data["potential"] / (2 * radius**2)
        hamiltonian = (sparse.kron(radial_kinetic, sparse.eye(count), format="csr")
                       + sparse.kron(sparse.eye(points), clean_sparse(fixed), format="csr")
                       + sparse.kron(sparse.diags(((coupling * grid)**2 - omega0**2)
                                                  / (2 * omega0)),
                                     clean_sparse(data["radius_squared"]), format="csr"))
        values, vectors = np.linalg.eigh(data["squeeze"])
        phases = np.exp(1j * np.log(grid / radius)[:, None] * values)
        dressed = (phases * (vectors.conj().T @ data["initial"][:, 1])) @ vectors.T
        initial = packet[:, None] * dressed
        if model == "moving":
            p = momentum(points, spacing)
            inverse = sparse.diags(1 / grid)
            hamiltonian = (sparse.kron(radial_kinetic, sparse.eye(count), format="csr")
                           + sparse.kron(sparse.diags(coupling * grid),
                                         sparse.diags(data["number"] + 2, dtype=float), format="csr")
                           + sparse.kron((p @ inverse + inverse @ p) / (2 * mass),
                                         clean_sparse(data["squeeze"]), format="csr")
                           + sparse.kron(sparse.diags(1 / (2 * mass * grid**2)),
                                         clean_sparse(data["squeeze"] @ data["squeeze"]), format="csr"))
            if interaction:
                hamiltonian += sparse.kron(sparse.diags(1 / (2 * grid**2)),
                                            clean_sparse(data["potential"]), format="csr")
            initial = packet[:, None] * data["initial"][:, 1]
    else:
        count = 2
        strength = (int(interaction) + int(geometric) / mass) / (2 * grid**2)
        pair_matrix = np.array([[1.5, 0.5], [0.5, 1.5]])
        hamiltonian = (sparse.kron(radial_kinetic + sparse.diags(4 * coupling * grid),
                                  sparse.eye(2), format="csr")
                       + sparse.kron(sparse.diags(strength), pair_matrix, format="csr"))
        initial = np.column_stack((packet, np.zeros(points))).astype(complex)
    vector = initial.ravel()
    offset = np.vdot(vector, hamiltonian @ vector).real
    generator = -1j * duration * (hamiltonian - offset * sparse.eye(len(vector)))
    final = expm_multiply(generator, vector, traceA=generator.diagonal().sum()).reshape(points, count)
    density = np.sum(np.abs(final)**2, axis=1)
    mean = grid @ density
    if model in ("full", "moving"):
        local = ((final @ vectors.conj()) * phases.conj()) @ vectors.T if model == "full" else final
        pair_probability = float(np.sum(np.abs(local @ data["pair_receiver"].conj())**2))
        leakage = float(np.sum(np.abs(local[:, data["number"] != 2])**2))
    else:
        pair_probability = float(np.sum(np.abs(final[:, 1])**2))
        leakage = 0.0
    final_energy = np.vdot(final.ravel(), hamiltonian @ final.ravel()).real
    edge_count = max(1, points // 20)
    return {"model": model, "radius": radius, "width": width, "points": points,
            "cutoff": cutoff if model in ("full", "moving") else None, "mass": mass,
            "interaction": interaction, "geometric": geometric if model == "projected" else None,
            "velocity_correction": velocity_correction if model == "projected" else None,
            "time": duration, "mean_radius": float(mean),
            "radial_standard_deviation": float(np.sqrt(np.sum((grid - mean)**2 * density))),
            "pair_transfer_probability": pair_probability, "shell_leakage": leakage,
            "edge_probability": float(density[:edge_count].sum() + density[-edge_count:].sum()),
            "norm_error": float(abs(density.sum() - 1)),
            "relative_energy_error": float(abs(final_energy - offset) / abs(offset))}


def scan():
    rows = []
    for radius in (16, 32):
        rows.append({"radius": radius,
                     "moving": evolve(radius, model="moving"),
                     "projected": evolve(radius, model="projected"),
                     "projected_no_geometry": evolve(radius, model="projected", geometric=False),
                     "moving_no_quartic": evolve(radius, model="moving", interaction=False),
                     "projected_no_quartic": evolve(radius, model="projected", interaction=False)})
    return {"scope": "Declared quantum radial completion, relational joint pair diagnostic; not public records",
            "results": rows}


def validation_scan():
    specifications = [
        {"model": "moving", "points": 480, "cutoff": 6},
        {"model": "moving", "points": 640, "cutoff": 6},
        {"model": "moving", "points": 480, "cutoff": 8},
        {"model": "projected", "points": 640},
        {"model": "projected", "points": 640, "width": 0.7},
        {"model": "projected", "points": 640, "width": 1.5},
        {"model": "projected", "points": 704, "lower": 0.1, "upper": 1.475},
    ]
    results = []
    for specification in specifications:
        result = evolve(32, **specification)
        results.append({"settings": specification, "result": result})
        print(json.dumps(result), flush=True)
    return {"scope": "Convergence and packet-width checks; no observer-access claim", "results": results}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--validate", action="store_true")
    args = parser.parse_args()
    payload = json.dumps(validation_scan() if args.validate else scan(), indent=2, allow_nan=False)
    if args.output:
        args.output.write_text(payload + "\n", encoding="utf-8")
    print(payload)
