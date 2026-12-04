"""Environment-only SU(2) Gaussian momentum readout, hbar=1.

S = |p_Y|^2 is Gamma(1/2, scale=m) + Gamma(1, scale=omega).
Fisher information is for log(omega), keeping the longitudinal mass m fixed.
"""

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.special import erf, gammainc, gammaln


def _validate(mass, omega):
    if not np.isfinite(mass) or not np.isfinite(omega) or mass <= 0 or omega < mass:
        raise ValueError("Require finite omega >= mass > 0")


def momentum_pdf(s, mass, omega):
    _validate(mass, omega)
    if s <= 0:
        return 0.0
    ratio = omega / mass
    t = s / omega
    if ratio == 1:
        return float(np.exp(0.5 * np.log(t) - t - gammaln(1.5)) / omega)
    return float(np.exp(-t) * erf(np.sqrt((ratio - 1) * t))
                 / (omega * np.sqrt(1 - 1 / ratio)))


def momentum_cdf(s, mass, omega):
    _validate(mass, omega)
    if s <= 0:
        return 0.0
    if omega == mass:
        return float(gammainc(1.5, s / omega))
    ratio, t = omega / mass, s / omega
    return float(erf(np.sqrt(s / mass))
                 - np.exp(-t) * erf(np.sqrt((ratio - 1) * t)) / np.sqrt(1 - 1 / ratio))


def log_omega_score(s, mass, omega):
    _validate(mass, omega)
    t, excess = s / omega, omega / mass - 1
    if excess == 0:
        return 2 * t / 3 - 1
    z = excess * t
    # Expand the cancellation between the two 1/(2*excess) terms.
    if z < 1e-4:
        return 2 * t / 3 - 1 + 4 * excess * t**2 / 45 - 8 * excess**2 * t**3 / 945
    return t - 1 - 1 / (2 * excess) + t * np.exp(-z) / (np.sqrt(np.pi * z) * erf(np.sqrt(z)))


def invariant_fisher(mass, omega):
    _validate(mass, omega)
    # Scale the integration variable so the tail remains O(1) at large omega.
    integrand = lambda t: omega * momentum_pdf(t * omega, mass, omega) * log_omega_score(t * omega, mass, omega)**2
    return float(quad(integrand, 0, np.inf, epsabs=1e-10, epsrel=1e-10, limit=200)[0])


def information_lower_bound(mass, omega):
    _validate(mass, omega)
    return 1 / (1 + 0.5 * (mass / omega)**2)


def invariant_binary_error(mass, omega0, omega1):
    _validate(mass, omega0)
    _validate(mass, omega1)
    scale = max(omega0, omega1)
    integrand = lambda t: scale * min(momentum_pdf(scale * t, mass, omega0),
                                     momentum_pdf(scale * t, mass, omega1)) / 2
    return float(quad(integrand, 0, np.inf, epsabs=1e-10, limit=200)[0])


def scan():
    return {
        "scope": "SU(2) conditional vacuum; one invariant environment observable; no emergent-locality claim",
        "information": [{"omega_over_mass": ratio,
                         "fisher_log_omega": invariant_fisher(1, ratio),
                         "analytic_lower_bound": information_lower_bound(1, ratio),
                         "fixed_frame_qfi": 1.0}
                        for ratio in (1, 1.01, 1.1, 2, 4, 10, 30, 100)],
        "binary_error": [{"omega0_over_mass": ratio,
                          "omega1_over_mass": 2 * ratio,
                          "invariant_error": invariant_binary_error(1, ratio, 2 * ratio)}
                         for ratio in (1, 2, 10, 100)],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    payload = json.dumps(scan(), indent=2, allow_nan=False)
    if args.output:
        args.output.write_text(payload + "\n", encoding="utf-8")
    print(payload)
