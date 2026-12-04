"""Positive integrated lapse in a commuting boundary-energy meter.

This is a restricted unitary readout model, not a derived bulk geometry.
The optimal cost uses Hornedal/Sonnerborn, arXiv:2301.10063, Eq. (5).
"""
import numpy as np
from scipy.optimize import minimize_scalar


def ml_cost(fidelity):
    """Minimum dimensionless mean-generator cost for squared pure overlap."""
    if not np.isfinite(fidelity) or not 0 <= fidelity <= 1:
        raise ValueError("squared fidelity must lie in [0,1]")
    if fidelity == 1:
        return 0., 0.
    if fidelity == 0:
        return np.pi/2, .5
    population_min = (1-fidelity)/(2*(1+np.sqrt(fidelity)))

    def cost(population):
        ratio = (1-fidelity)/(4*population*(1-population))
        return 2*population*np.arcsin(np.sqrt(np.clip(ratio, 0, 1)))

    result = minimize_scalar(cost, bounds=(population_min, .5), method="bounded",
                             options={"xatol": 1e-14})
    candidates = (population_min, float(result.x), .5)
    population = min(candidates, key=cost)
    return float(cost(population)), population


def meter_access(lapses, probabilities, energy_difference):
    """Unitary U=exp(-i Phi L), pure meter with amplitudes sqrt(p), hbar=1.

    L is a time-valued positive integrated lapse on the occupied support.
    All interactions commute; arbitrary time-ordered meters are not covered.
    """
    lapses = np.asarray(lapses, dtype=float)
    p = np.asarray(probabilities, dtype=float)
    if (lapses.ndim != 1 or not len(lapses) or p.shape != lapses.shape
            or not np.all(np.isfinite(lapses)) or not np.all(np.isfinite(p))
            or np.any(lapses < 0) or np.any(p < 0) or not np.isclose(p.sum(), 1)
            or not np.isfinite(energy_difference)):
        raise ValueError("nonnegative finite lapses and normalized weights required")
    amplitude = np.sqrt(p).astype(complex)
    record = amplitude*np.exp(-1j*energy_difference*lapses)
    overlap = np.vdot(amplitude, record)
    fidelity = float(np.clip(abs(overlap)**2, 0, 1))
    mean = float(p @ lapses)
    floor = float(lapses[p > 0].min())
    variance = float(p @ (lapses-mean)**2)
    bound, _ = ml_cost(fidelity)
    return {
        "records": (amplitude, record), "overlap": overlap,
        "fidelity": fidelity, "error": (1-np.sqrt(1-fidelity))/2,
        "mean_elapsed": mean, "phase_qfi": 4*variance,
        "normalized_cost": abs(energy_difference)*(mean-floor),
        "positive_cost": abs(energy_difference)*mean,
        "cost_lower": bound,
    }


def driven_meter_access(initial, segments, energies=(0., 1.)):
    """Piecewise-constant H_x=control+E_x*lapse, same controls in both branches.

    Integrates each branch's lapse expectation by exact spectral quadrature.
    Positivity is required on the full finite meter space at every segment.
    """
    initial = np.asarray(initial, dtype=complex)
    energies = np.asarray(energies, dtype=float)
    if (initial.ndim != 1 or not len(initial) or not np.all(np.isfinite(initial))
            or not np.isclose(np.vdot(initial, initial), 1)
            or energies.shape != (2,) or not np.all(np.isfinite(energies))):
        raise ValueError("normalized pure meter and two finite energies required")
    states = [initial.copy(), initial.copy()]
    elapsed = np.zeros(2)
    duration = 0.
    for time, control, lapse in segments:
        control, lapse = np.asarray(control, complex), np.asarray(lapse, complex)
        shape = (len(initial), len(initial))
        if (not np.isfinite(time) or time < 0 or control.shape != shape
                or lapse.shape != shape or not np.all(np.isfinite(control))
                or not np.all(np.isfinite(lapse))
                or not np.allclose(control, control.conj().T)
                or not np.allclose(lapse, lapse.conj().T)
                or np.linalg.eigvalsh(lapse).min() < -1e-12):
            raise ValueError("nonnegative duration, Hermitian control and positive lapse required")
        duration += time
        for branch, energy in enumerate(energies):
            values, basis = np.linalg.eigh(control+energy*lapse)
            c = basis.conj().T @ states[branch]
            delta = values[:, None]-values[None, :]
            integral = time*np.exp(.5j*delta*time)*np.sinc(delta*time/(2*np.pi))
            weighted_lapse = (basis.conj().T @ lapse @ basis)*integral
            elapsed[branch] += np.vdot(c, weighted_lapse @ c).real
            states[branch] = basis @ (np.exp(-1j*time*values)*c)
    overlap = np.vdot(states[0], states[1])
    magnitude = float(np.clip(abs(overlap), 0, 1))
    return {
        "states": states, "overlap": overlap, "elapsed": elapsed,
        "duration": duration, "error": (1-np.sqrt(1-magnitude**2))/2,
        "two_branch_cost": abs(energies[1]-energies[0])*np.sqrt(max(0., np.prod(elapsed))),
        "cost_lower": 1-magnitude,
    }
