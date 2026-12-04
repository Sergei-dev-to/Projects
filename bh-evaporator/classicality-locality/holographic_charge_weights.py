"""Conserved-charge branch weights and the replica-diagonal cSYK saddle.

The probability identities are exact; saddle thermodynamics is numerical
large-N input, not a certified finite-N probability or a geometry model.
"""

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.special import gammaln, logsumexp

from syk_thermal_kernels import fermion_forward, fermion_inverse


def log_binomial(n, k):
    k = np.asarray(k)
    valid = (k >= 0) & (k <= n) & (k == np.floor(k))
    safe = np.where(valid, k, 0)
    return np.where(valid, gammaln(n+1)-gammaln(safe+1)-gammaln(n-safe+1), -np.inf)


def record_distribution(weights, measured):
    """Count-transcript probabilities and posterior centered total charges.

    Requires exchangeable diagonal occupation probabilities, e.g. a
    permutation-invariant ensemble average. Includes transcript multiplicity.
    This assumption is not required by the convex-order bound below.
    """
    weights = np.asarray(weights, dtype=float)
    n = len(weights)-1
    if n < 1 or measured != int(measured) or not 0 <= measured <= n:
        raise ValueError("Require N >= 1 and integer 0 <= measured <= N")
    measured = int(measured)
    if not np.all(np.isfinite(weights)) or np.any(weights < 0) or not np.isclose(weights.sum(), 1):
        raise ValueError("Sector weights must be normalized nonnegative probabilities")
    k = np.arange(n+1)
    logw = np.full(n+1, -np.inf)
    positive = weights > 0
    logw[positive] = np.log(weights[positive])
    rows = []
    for occupied in range(measured+1):
        joint = logw+log_binomial(n-measured, k-occupied)-log_binomial(n, k)
        log_specific = float(logsumexp(joint))
        log_probability = log_specific+float(log_binomial(measured, occupied))
        if np.isfinite(log_specific):
            posterior = np.exp(joint-log_specific)
            mean = float(posterior @ (k-n/2))
            variance = float(posterior @ (k-n/2-mean)**2)
        else:
            mean, variance = None, None
        rows.append(dict(occupied=occupied, log_specific=log_specific,
                         log_probability=log_probability, mean=mean, variance=variance))
    return rows


def posterior_log_mgf(rows, tilt):
    return float(logsumexp([r["log_probability"]+tilt*r["mean"]
                            for r in rows if r["mean"] is not None]))


def charge_log_mgf(weights, tilt):
    weights = np.asarray(weights, dtype=float)
    k = np.arange(len(weights))-(len(weights)-1)/2
    positive = weights > 0
    return float(logsumexp(np.log(weights[positive])+tilt*k[positive]))


def solve_complex(beta, mu=0.0, count=4096, coupling=1.0, mixing=0.05,
                  tolerance=1e-12, max_steps=20000, initial=None):
    """Positive-time G, q=<n>-1/2, and centered log Z/N.

    q=4, J convention of 2501.05905 Eq1.12. An exact free tail is restored
    in G(tau) and charge. The action still has a finite Matsubara cutoff.
    Convergence alone does NOT establish equilibrium saddle dominance.
    """
    if (not np.isfinite(beta) or beta <= 0 or not np.isfinite(mu)
            or count < 16 or count % 2 or coupling < 0 or not np.isfinite(coupling)
            or not 0 < mixing <= 1 or tolerance <= 0 or max_steps < 1):
        raise ValueError("Invalid saddle parameters")
    modes = np.fft.fftfreq(count)*count
    omega = (2*modes+1)*np.pi/beta
    tau = beta*(np.arange(count)+0.5)/count
    free_frequency = -1/(1j*omega+mu)
    free_time = np.exp(mu*tau-np.logaddexp(0, beta*mu))
    g = free_time.copy() if initial is None else np.asarray(initial, dtype=float).copy()
    if g.shape != (count,) or not np.all(np.isfinite(g)):
        raise ValueError("Initial propagator has wrong shape or nonfinite values")
    for step in range(max_steps):
        sigma = fermion_forward(coupling**2*g*g*g[::-1], beta)
        frequency = -1/(1j*omega+mu+sigma)
        updated = free_time+fermion_inverse(frequency-free_frequency, beta).real
        residual = float(np.max(np.abs(updated-g)))
        if residual < tolerance:
            g = updated
            break
        g += mixing*(updated-g)
    else:
        raise RuntimeError(f"Complex saddle failed: residual={residual}")
    sigma = fermion_forward(coupling**2*g*g*g[::-1], beta)
    frequency = -1/(1j*omega+mu+sigma)
    charge = 0.5*np.tanh(beta*mu/2)-np.sum((frequency-free_frequency).real)/beta
    free_logz = np.logaddexp(beta*mu/2, -beta*mu/2)
    correction = np.log(np.abs((1j*omega+mu+sigma)/(1j*omega+mu)))
    correction += 0.75*(frequency*sigma).real
    return dict(beta=beta, mu=mu, count=count, coupling=coupling, iterations=step+1,
                residual=residual, charge=float(charge),
                logz_per_site=float(free_logz+correction.sum()), g=g)


def numerical_report():
    rows = []
    for count in (2048, 4096, 8192, 16384):
        neutral = solve_complex(30, count=count)
        for mu in (0.0001, 0.0002, 0.01, 0.02):
            result = solve_complex(30, mu, count=count, initial=neutral["g"])
            result.pop("g")
            result["charge_over_mu"] = result["charge"]/mu
            result["logz_difference"] = result["logz_per_site"]-neutral["logz_per_site"]
            result["chernoff_rate_at_a_0_3"] = 30*mu*0.3-result["logz_difference"]
            rows.append(result)
            print(json.dumps(result), flush=True)
    controls = []
    for beta in (30, 60, 120, 240):
        result = solve_complex(beta, 0.0001, count=8192)
        result.pop("g")
        result["charge_over_mu"] = result["charge"]/0.0001
        controls.append(result)
    initial_controls = []
    for initial_mu in (-0.5, 0.5):
        initial = solve_complex(30, initial_mu, count=8192, coupling=0)["g"]
        result = solve_complex(30, 0.02, count=8192, initial=initial)
        result.pop("g")
        result["initial_free_mu"] = initial_mu
        initial_controls.append(result)
    return dict(status="numerical neutral-connected saddle; no certified phase dominance",
                rows=rows, low_temperature_controls=controls, initial_guess_controls=initial_controls)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path("holographic_charge_weights_results.json"))
    args = parser.parse_args()
    args.output.write_text(json.dumps(numerical_report(), indent=2), encoding="ascii")
