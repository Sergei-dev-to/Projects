"""Physical electric-field weights for the single-mode Hall Hopfield model.

The Hamiltonian is the single-matter-mode reduction of arXiv:2405.12292,
not a microscopic simulation of a nematic phase. Dimensionless quadratures
obey [q,p]=i; physical electric field is proportional to p_c-2G*q_m.
"""

import json

import numpy as np
from scipy.linalg import eig


def _parameters(cavity, matter, coupling):
    if not all(np.isfinite(value) for value in (cavity, matter, coupling)):
        raise ValueError("Parameters must be finite")
    if cavity <= 0 or matter <= 0 or coupling <= 0:
        raise ValueError("Frequencies and coupling must be positive")


def analytic_modes(cavity, matter, coupling):
    _parameters(cavity, matter, coupling)
    total = cavity**2 + matter**2 + 4*coupling**2*cavity*matter
    discriminant = np.sqrt((cavity**2 - matter**2)**2
                           + 8*coupling**2*cavity*matter*(cavity**2 + matter**2)
                           + 16*coupling**4*cavity**2*matter**2)
    high2 = (total + discriminant) / 2
    low2 = (cavity*matter)**2 / high2
    modes = []
    for value, other in ((low2, high2), (high2, low2)):
        frequency = np.sqrt(value)
        q_weight = cavity * (value - matter**2) / (2*frequency*(value - other))
        electric_weight = (frequency/cavity)**2 * q_weight
        matter_weight = (4*coupling**2*matter**2*value
                         / (matter**2 - value)**2 * q_weight)
        creation_weight = (1 + cavity/frequency)**2 * q_weight / 2
        modes.append(dict(frequency=frequency, q_weight=q_weight,
                          electric_weight=electric_weight,
                          matter_weight=matter_weight,
                          creation_weight=creation_weight))
    return modes


def symplectic_modes(cavity, matter, coupling):
    """Independent canonical-matrix diagonalization, with symplectic norm."""
    _parameters(cavity, matter, coupling)
    hessian = np.array([
        [cavity, 0, 0, 0],
        [0, cavity, -2*coupling*cavity, 0],
        [0, -2*coupling*cavity, matter + 4*coupling**2*cavity, 0],
        [0, 0, 0, matter],
    ])
    symplectic = np.kron(np.eye(2), [[0, 1], [-1, 0]])
    eigenvalues, vectors = eig(symplectic @ hessian)
    modes = []
    for index, eigenvalue in enumerate(eigenvalues):
        if eigenvalue.imag >= 0:
            continue
        vector = vectors[:, index]
        norm = (1j * np.vdot(vector, symplectic @ vector)).real
        if norm <= 0:
            raise ArithmeticError("Unexpected symplectic mode norm")
        vector = vector / np.sqrt(norm)
        modes.append(dict(frequency=-eigenvalue.imag,
                          q_weight=abs(vector[0])**2,
                          electric_weight=abs(vector[1]-2*coupling*vector[2])**2,
                          matter_weight=abs(vector[2])**2,
                          creation_weight=abs(vector[0]+1j*vector[1])**2/2))
    return sorted(modes, key=lambda item: item["frequency"])


def output_records(mode, beta, bath_weights, time):
    """Weak, secular two-or-more-port emission of coherent +/- beta branches.

    bath_weights include the physical port spectral density at the polariton
    frequency. They are held fixed only for this declared port model.
    No source-driving, microscopic leakage, or spatial patch claim is made.
    """
    bath_weights = np.asarray(bath_weights, dtype=float)
    if (bath_weights.ndim != 1 or len(bath_weights) < 1
            or np.any(~np.isfinite(bath_weights)) or np.any(bath_weights < 0)
            or not np.isfinite(time) or time < 0 or not np.isfinite(abs(beta))):
        raise ValueError("Invalid bath, time or preparation")
    rates = bath_weights * mode["electric_weight"]
    total = rates.sum()
    if total == 0:
        separation = np.zeros_like(rates)
    else:
        separation = 4*abs(beta)**2 * rates/total * (-np.expm1(-total*time))
    error = (1-np.sqrt(-np.expm1(-separation))) / 2
    return dict(rates=rates.tolist(), separation_squared=separation.tolist(),
                helstrom_error=error.tolist(),
                remaining_mode_separation_squared=float(4*abs(beta)**2*np.exp(-total*time)))


def matched_signal_flux(mode, matter_separation, bath_weight=1, particles=1):
    """Initial coherent output separation rate for fixed q_m/sqrt(N) signal."""
    if particles <= 0 or bath_weight < 0:
        raise ValueError("Invalid particles or bath weight")
    beta2 = particles * matter_separation**2 / (16*mode["matter_weight"])
    return dict(beta_squared=beta2, initial_separation_rate=4*beta2*bath_weight
                * mode["electric_weight"], excitation_energy=mode["frequency"]*beta2)


def report():
    table = []
    for coupling in (0.1, 0.5, 1, 2, 5, 20):
        mode = analytic_modes(1, 1.5, coupling)[0]
        table.append(dict(coupling=coupling, **mode,
                          signal_separation=.02,
                          fixed_collective_signal=matched_signal_flux(mode, .02),
                          fixed_intensive_signal=matched_signal_flux(
                              mode, .02, particles=(coupling/0.02)**2)))
    return table


if __name__ == "__main__":
    print(json.dumps(report(), indent=2))
