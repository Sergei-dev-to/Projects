"""Spectator-controlled leakage into a monitored local hop.

This is a conditional stability diagnostic using known Zeno rates, not a
derivation of spatial locality. See PUBLIC_LOCALITY_STABILITY.md.
"""
import argparse
import json
from functools import lru_cache
from pathlib import Path

import numpy as np
from scipy.linalg import expm
from scipy.stats import binom

from record_zeno_geometry import liouvillian, record_time


def rate_ratio(detuning, gamma):
    if gamma <= 0:
        raise ValueError("gamma must be positive")
    return 1 / (1 + (np.asarray(detuning) / gamma)**2)


def classical_probability(detuning, gamma, kinetic_time):
    if kinetic_time < 0:
        raise ValueError("time must be nonnegative")
    return -0.5 * np.expm1(-2 * kinetic_time * rate_ratio(detuning, gamma))


@lru_cache(maxsize=4096)
def exact_state(detuning, gamma, physical_time, hopping=1.0):
    if gamma <= 0 or physical_time < 0:
        raise ValueError("invalid rate or time")
    h = np.array([[detuning / 2, hopping], [hopping, -detuning / 2]])
    generator = liouvillian(h, np.array([[0.0, gamma], [gamma, 0.0]]))
    rho = (expm(physical_time * generator) @ np.array([1, 0, 0, 0])).reshape((2, 2), order="F")
    rho.setflags(write=False)
    return rho


def absolute_rate_error_bound(couplings, gamma, local_detuning=0.0):
    """Relative to resonant hopping, in the leading effective generator."""
    if gamma <= 0:
        raise ValueError("gamma must be positive")
    budget = abs(local_detuning) + np.abs(couplings).sum()
    return float(budget**2 / (gamma**2 + budget**2))


def intervention_rate_bound(changed_couplings, gamma):
    if gamma <= 0:
        raise ValueError("gamma must be positive")
    return min(1.0, 3 * np.sqrt(3) * np.abs(changed_couplings).sum() / (4 * gamma))


def gamma_for_tolerance(budget, tolerance):
    if budget < 0 or not 0 < tolerance < 1:
        raise ValueError("invalid budget or tolerance")
    return budget * np.sqrt((1 - tolerance) / tolerance)


def coupling_budget(count, exponent, strength=1.0):
    if count < 2 or int(count) != count or count % 2 or strength < 0:
        raise ValueError("positive even spectator count and nonnegative strength required")
    per_spin = strength / count**exponent
    return {"per_spin": per_spin, "l1": count * per_spin,
            "l2": np.sqrt(count) * per_spin}


def typical_rate_distortion(count, exponent, gamma, strength=1.0):
    """Average of conditional rates; not a generator for the averaged state."""
    budget = coupling_budget(count, exponent, strength)
    minus_count = np.arange(count + 1)
    probabilities = binom.pmf(minus_count, count, 0.5)
    detunings = budget["per_spin"] * (count - 2 * minus_count)
    return float(probabilities @ (1 - rate_ratio(detunings, gamma)))


def binary_trials_error(p0, p1, trials):
    """Optimal equal-prior discrimination of independent Bernoulli trials."""
    if not 0 <= p0 <= 1 or not 0 <= p1 <= 1 or trials < 1 or int(trials) != trials:
        raise ValueError("invalid probabilities or trial count")
    low, high = sorted((p0, p1))
    if low == high:
        return 0.5
    if low == 0:
        return 0.5 * (1 - high)**trials
    if high == 1:
        return 0.5 * low**trials
    slope = np.log(high / low) - np.log((1 - high) / (1 - low))
    crossing = -trials * np.log((1 - high) / (1 - low)) / slope
    threshold = int(np.floor(crossing)) + 1
    return float((binom.sf(threshold - 1, trials, low)
                  + binom.cdf(threshold - 1, trials, high)) / 2)


def intervention_case(detuning0, detuning1, gamma, kinetic_time=0.5):
    physical_time = kinetic_time * gamma / 2  # J=1; u = (2 J^2/gamma) t.
    states = [exact_state(d, gamma, physical_time) for d in (detuning0, detuning1)]
    exact = [float(rho[1, 1].real) for rho in states]
    predicted = [float(classical_probability(d, gamma, kinetic_time))
                 for d in (detuning0, detuning1)]
    rate_difference = float(abs(rate_ratio(detuning0, gamma) - rate_ratio(detuning1, gamma)))
    return {
        "detunings": [detuning0, detuning1], "physical_time": physical_time,
        "kinetic_time": kinetic_time, "exact_probabilities": exact,
        "effective_probabilities": predicted,
        "exact_public_probability_gap": abs(exact[0] - exact[1]),
        "effective_public_probability_gap": abs(predicted[0] - predicted[1]),
        "effective_rate_difference": rate_difference,
        "effective_terminal_gap_bound": min(1.0, kinetic_time * rate_difference),
        "max_probability_approximation_error": max(abs(a - b) for a, b in zip(exact, predicted)),
        "max_remaining_offdiagonal": max(float(abs(rho[0, 1])) for rho in states),
    }


def run_scan():
    cases = []
    for count in (4, 16, 64, 256, 1024, 4096):
        for exponent, label in ((0.0, "fixed_pair"), (0.5, "fixed_rms"), (1.0, "fixed_l1")):
            budget = coupling_budget(count, exponent)
            for gamma in (4.0, 8.0, 16.0, 32.0):
                cases.append({
                    "spectators": count, "normalization": label, "exponent": exponent,
                    "gamma": gamma, "coupling_budget": budget,
                    "single_flip_from_balanced": intervention_case(0, 2 * budget["per_spin"], gamma),
                    "half_block_to_aligned": intervention_case(0, budget["l1"], gamma),
                    "global_sign_blind_control": intervention_case(-budget["l1"], budget["l1"], gamma),
                    "worst_effective_relative_rate_distortion": float(1 - rate_ratio(budget["l1"], gamma)),
                    "fair_independent_background_mean_rate_distortion": typical_rate_distortion(count, exponent, gamma),
                    "gamma_for_1pct_uniform_rate_distortion": gamma_for_tolerance(budget["l1"], 0.01),
                    "fixed_label_two_stream_read_time_over_baseline_dwell": record_time(gamma) * 2 / gamma,
                })
    repeats = []
    for gamma in (8.0, 16.0, 32.0):
        result = intervention_case(0, 1, gamma)
        # Explicit extra readout channel: 5% symmetric error per terminal
        # record. Trials are fresh runs, NOT extra copies of a single run.
        p0, p1 = [0.05 + 0.9 * p for p in result["exact_probabilities"]]
        repeats.append({"gamma": gamma, "terminal_record_error": 0.05,
                        "record_probabilities": [p0, p1],
                        "physical_time_per_run_excluding_reset_and_readout": result["physical_time"],
                        "equal_prior_decision_errors": {
                            str(n): binary_trials_error(p0, p1, n)
                            for n in (1, 100, 10000, 1000000, 100000000)}})
    return {
        "status": "known-mechanism stability diagnostic, not emergent spatial locality",
        "hopping": 1.0, "cases": cases, "repeated_terminal_records": repeats,
        "normalization_warning": "fixed_pair and fixed_rms have growing worst-case incident strength",
        "collective_control_warning": "half-block intervention changes M/2 spins; cost grows with M",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    data = run_scan()
    if args.output:
        args.output.write_text(json.dumps(data, indent=2) + "\n", encoding="ascii")
    print("M=4096, gamma=16, J=1, kinetic time=0.5:")
    for row in data["cases"]:
        if row["spectators"] == 4096 and row["gamma"] == 16:
            print(row["normalization"], json.dumps({
                "budget": row["coupling_budget"],
                "single_flip_gap": row["single_flip_from_balanced"]["exact_public_probability_gap"],
                "half_block_gap": row["half_block_to_aligned"]["exact_public_probability_gap"],
                "mean_rate_distortion": row["fair_independent_background_mean_rate_distortion"],
                "worst_rate_distortion": row["worst_effective_relative_rate_distortion"],
            }))
    print(json.dumps(data["repeated_terminal_records"], indent=2))
