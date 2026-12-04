"""Finite-time weak response of a collisionless Maxwell gas to a dark density mode."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from scipy.constants import h, k as k_B
from scipy.integrate import quad
from scipy.linalg import expm, svdvals


def coefficients(r, b, drift=0.0):
    """Return visibility and root-fidelity exponents divided by A^2/4.

    r = hbar*k/(m*sigma), b = k*sigma*tau, drift = u_parallel/sigma.
    A = m*delta_Phi*tau/hbar. Integrate the two ends of a momentum link
    separately, each over its own centered unit Maxwell distribution.
    """
    def integrand(z, record):
        total = 0.0
        for sign in (-1, 1):
            midpoint = z + sign*r/2
            filt = np.sinc(b*(midpoint + drift)/(2*np.pi))**2
            if record:
                # Factor out r^2 at small r for relative quadrature accuracy.
                filt *= (np.tanh(r*midpoint/2)/min(r, 1.0))**2
            total += filt/2
        return np.exp(-z*z/2)*total/np.sqrt(2*np.pi)
    visibility = quad(integrand, -11, 11, args=(False,), epsabs=1e-13)[0]
    fidelity = quad(integrand, -11, 11, args=(True,), epsabs=1e-13)[0]
    return visibility, fidelity*min(r, 1.0)**2


def check_unitary():
    """Compare with an independent finite-box, finite-pulse unitary calculation."""
    r, b, drift, A = 0.5, 0.8, 0.7, 0.003
    p = r*np.arange(-25, 26)
    prob = np.exp(-(p-drift)**2/2)
    prob /= prob.sum()
    free = np.diag(b*p**2/(2*r))
    link = np.diag(np.ones(len(p)-1), 1)
    U = np.diag(np.exp(1j*np.diag(free))) @ expm(-1j*(free+A*(link+link.T)/2))
    V = abs(np.dot(prob, np.diag(U)))
    B = svdvals(np.sqrt(prob[:, None]*prob[None, :])*U).sum()
    measured = -4*np.log([V, B])/A**2
    expected = coefficients(r, b, drift)
    np.testing.assert_allclose(measured, expected, rtol=2e-5)
    return measured, expected


if __name__ == "__main__":
    print("Direct unitary and quadratic calculation:", check_unitary())
    m_H, T = 1.6735575e-27, 100.0
    lambda_T = h/np.sqrt(m_H*k_B*T)
    L = 3.085677581e19
    R = (lambda_T/(2*L))**2
    print("Thermal length (m), response ratio at 1 kpc, crossover (m):",
          lambda_T, R, L*R**0.25)
    print("Fine visibility exponent at 1 km for coarse record exponent 1:",
          (1e3/L)**4/R)
    x = np.logspace(-3, 1.2, 100)
    fig, ax = plt.subplots(figsize=(6.4, 4.1), layout="constrained")
    for b, drift, label in [(0, 0, "Short pulse"), (1, 0, "Finite pulse, gas at rest"),
                             (1, 2, "Finite pulse, drift = 2 thermal speeds")]:
        values = [coefficients(r, b, drift) for r in x]
        ax.loglog(x, [rec/vis for vis, rec in values], label=label)
    ax.set(xlabel="Momentum transfer / thermal momentum",
           ylabel="Record exponent / visibility-loss exponent", ylim=(1e-7, 1.3))
    ax.grid(alpha=0.25)
    ax.legend()
    fig.savefig(Path(__file__).with_name("halo_gas_response.png"), dpi=180)
