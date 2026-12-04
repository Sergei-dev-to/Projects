"""Subsystem phase sensitivity versus charge variance and excluded records.

Standard metrological diagnostics used to audit 2007.00895's purification
interpretation. Generators and tensor factors are supplied, not emergent.
"""
import numpy as np

from syk_thermal_records import quantum_fisher


def phase_access(rho, generator):
    rho = np.asarray(rho, dtype=complex)
    generator = np.asarray(generator, dtype=complex)
    if (rho.ndim != 2 or rho.shape[0] != rho.shape[1]
            or generator.shape != rho.shape
            or not np.all(np.isfinite(rho)) or not np.all(np.isfinite(generator))
            or not np.allclose(rho, rho.conj().T)
            or not np.allclose(generator, generator.conj().T)
            or not np.isclose(np.trace(rho), 1)
            or np.linalg.eigvalsh(rho).min() < -1e-10):
        raise ValueError("density matrix and same-size Hermitian generator required")
    commutator = generator @ rho - rho @ generator
    mean = np.trace(rho @ generator).real
    variance = float(np.trace(rho @ generator @ generator).real - mean**2)
    return {
        "variance": variance,
        "purification_zeta": 2*variance,
        "accessible_qfi": quantum_fisher(rho, -1j*commutator),
        "commutator_norm": float(np.linalg.norm(commutator)),
    }


def excluded_charge_estimate(state, charges):
    """Pure bipartite amplitudes [charge eigenbasis, excluded readout basis]."""
    state = np.asarray(state, dtype=complex)
    charges = np.asarray(charges, dtype=float)
    if (state.ndim != 2 or charges.shape != (state.shape[0],)
            or not np.all(np.isfinite(state)) or not np.all(np.isfinite(charges))
            or not np.isclose(np.vdot(state, state), 1)):
        raise ValueError("normalized bipartite amplitudes and finite charges required")
    joint = abs(state)**2
    weights = joint.sum(axis=0)
    numerator = charges @ joint
    estimate = np.divide(numerator, weights, out=np.zeros_like(weights), where=weights > 0)
    mse = float(np.sum(joint * (charges[:, None]-estimate[None, :])**2))
    result = phase_access(state @ state.conj().T, np.diag(charges))
    result.update({"estimate": estimate, "mse": mse, "qfi_upper": 4*mse})
    return result
