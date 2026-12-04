"""Finite-dimensional controls for spatial records versus collective purity.

The modular sum/difference example is not an inflation simulation or a
continuum Fourier discretization. See BOUNDARY_PHASE_RECORD_GATE.md.
"""

import json
from pathlib import Path

import numpy as np


def reduced_state(state, keep):
    state = np.asarray(state, dtype=complex)
    keep = tuple(keep)
    if len(set(keep)) != len(keep) or any(j < 0 or j >= state.ndim for j in keep):
        raise ValueError("keep must contain distinct valid axes")
    rest = tuple(j for j in range(state.ndim) if j not in keep)
    size = int(np.prod([state.shape[j] for j in keep]))
    matrix = state.transpose(keep + rest).reshape(size, -1)
    return matrix @ matrix.conj().T


def distance(first, second, keep):
    delta = reduced_state(first, keep) - reduced_state(second, keep)
    return float(np.abs(np.linalg.eigvalsh(delta)).sum() / 2)


def conditioned(state, mask):
    masked = np.asarray(state, dtype=complex) * np.asarray(mask, dtype=bool)
    norm = np.linalg.norm(masked)
    if norm == 0:
        raise ValueError("conditioning event has zero probability")
    return masked / norm


def collective_coordinates(state):
    """Relabel a two-site odd-dimensional state by Q=x+y, R=x-y modulo d."""
    state = np.asarray(state)
    if state.ndim != 2 or state.shape[0] != state.shape[1] or state.shape[0] % 2 == 0:
        raise ValueError("expected two equal odd-dimensional site factors")
    d = state.shape[0]
    x, y = np.indices((d, d))
    result = np.empty_like(state)
    result[(x + y) % d, (x - y) % d] = state
    return result


def prime_example(prime):
    if not isinstance(prime, int) or prime < 5 or any(prime % k == 0 for k in range(2, int(prime**.5) + 1)):
        raise ValueError("expected a prime greater than three")
    x, y = np.indices((prime, prime))
    initial = np.ones((prime, prime), dtype=complex) / prime
    phase = np.exp(2j * np.pi * ((x**3 + y**3) % prime) / prime)
    final = initial * phase
    modes = collective_coordinates(final)
    mode_density = reduced_state(modes, (0,))
    alternatives = [conditioned(final, (x + y) % prime == q) for q in (0, 1)]
    mode_alternatives = [conditioned(modes, np.indices(modes.shape)[0] == q) for q in (0, 1)]
    return {
        "prime": prime,
        "collective_purity": float(np.trace(mode_density @ mode_density).real),
        "analytic_collective_purity": (2 * prime - 1) / prime**2,
        "collective_record_distance": distance(*mode_alternatives, (1,)),
        "analytic_collective_record_distance": float(np.sqrt(1 - 1 / prime)),
        "site_record_distances": [distance(*alternatives, (j,)) for j in (0, 1)],
        "unconditioned_site_purity": float(np.trace(reduced_state(final, (0,)) @ reduced_state(final, (0,))).real),
    }


def example():
    return {
        "scope": "Exact modular finite-dimensional diagnostic, not cosmological dynamics",
        "rows": [prime_example(p) for p in (5, 11, 31, 101)],
    }


if __name__ == "__main__":
    result = example()
    Path(__file__).with_name("boundary_phase_records_results.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="ascii"
    )
    print(json.dumps(result, indent=2))
