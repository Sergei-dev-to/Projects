"""Self-consistency diagnostic for vacuum-induced radial inertia.

Independent real modes of frequency g*r; no cancellation of zero-point force.
The induced-only limit is an effective-action test, not a zero-mass bare
Hamiltonian. Failure of the derivative expansion is not an exact no-go.
"""

import numpy as np


def coefficients(radius, modes, coupling=1.0):
    if radius <= 0 or coupling <= 0 or modes <= 0:
        raise ValueError("Positive radius, coupling and mode count required")
    return {"vacuum_energy": modes * coupling * radius / 2,
            "force_magnitude": modes * coupling / 2,
            "quantum_fisher_information": modes / (2 * radius**2),
            "induced_mass": modes / (8 * coupling * radius**3)}


def adiabatic_parameter_squared(initial_radius, fraction, modes, bare_mass=0.0, coupling=1.0):
    if not 0 < fraction < 1 or bare_mass < 0:
        raise ValueError("0 < fraction < 1 and nonnegative bare mass required")
    final_radius = initial_radius * fraction
    induced = coefficients(final_radius, modes, coupling)["induced_mass"]
    return 8 * (1 / fraction - 1) / (1 + bare_mass / induced)


def log_vacuum_fidelity(radius0, radius1, modes):
    if radius0 <= 0 or radius1 <= 0 or modes <= 0:
        raise ValueError("Positive radii and mode count required")
    return modes * np.log(2 * np.sqrt(radius0 * radius1) / (radius0 + radius1))
