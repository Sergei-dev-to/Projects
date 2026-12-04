"""Numerical test of the PREMISE of the half-energy Page time paper.

The paper's Theorem 1 and Proposition 1 are one-line substitutions into the
dimension-balance condition

    (BAL)   S_A(E*) = S_B(E0 - E*)

and are algebraically correct.  What is NOT established is the premise: that the
entanglement entropy of a typical energy-constrained state actually PEAKS at E*.

This script tests that.  For a Haar-random pure state on C^m (x) C^n (m <= n) the
mean entropy of the smaller factor is exactly

    <S> = psi(mn+1) - psi(n+1) - (m-1)/(2n)                       (Page/Lubkin)

whose large-dimension form in log space is

    <S>(x) = min(f,g) - (1/2) exp(-|f-g|),
    f(x) = S_A(x),  g(x) = S_B(E0-x).

ANALYTIC PREDICTION (derived before running, confirmed below):
    Approaching the crossing from either side the derivative of <S> is the SAME,
        d<S>/dx -> (f' + g')/2   at x = x*,
    so the balance point is a stationary point of the typical entropy IF AND ONLY IF
        f'(x*) + g'(x*) = 0,  i.e.  S_A'(x*) = |S_B'|(E0-x*).
    - equal slopes (Theorem 1)            -> f'+g' = 0 -> peak exactly at x*.
    - power law with alpha_A = alpha_B    -> slopes match at x* = E0/2 -> peak at x*.
    - UNEQUAL slopes (general Prop 1)     -> f'+g' != 0 -> the true entropy peak is
      NOT at the balance point; (BAL) gives the wrong turnover.
"""
from __future__ import annotations

import numpy as np
from scipy.special import digamma
from scipy.optimize import brentq, minimize_scalar

# ---------------------------------------------------------------- Page entropy

def page_mean_entropy_exact(m: int, n: int) -> float:
    """Exact <S> for Haar-random pure state on C^m (x) C^n (entropy of C^m side)."""
    m, n = (m, n) if m <= n else (n, m)
    return float(digamma(m * n + 1) - digamma(n + 1) - (m - 1) / (2.0 * n))

def page_mean_entropy_log(logdA: float, logdB: float) -> float:
    """Large-dimension <S> in log space: min - (1/2)exp(-|diff|). Overflow-free."""
    lo, hi = (logdA, logdB) if logdA <= logdB else (logdB, logdA)
    return lo - 0.5 * np.exp(lo - hi)

# ---------------------------------------------------------------- models

class Model:
    """S_A, S_B as callables; total energy E0."""
    def __init__(self, name, SA, SB, dSA, dSB, E0):
        self.name, self.SA, self.SB, self.dSA, self.dSB, self.E0 = name, SA, SB, dSA, dSB, E0

    def f(self, x):   return self.SA(x)              # S_A(E_A)
    def g(self, x):   return self.SB(self.E0 - x)    # S_B(E0 - E_A)
    def fp(self, x):  return self.dSA(x)
    def gp(self, x):  return -self.dSB(self.E0 - x)

    def balance_point(self):
        h = lambda x: self.f(x) - self.g(x)
        a, b = 1e-9 * self.E0, self.E0 * (1 - 1e-9)
        if h(a) * h(b) > 0:
            return None
        return brentq(h, a, b, xtol=1e-14, rtol=1e-15)

    def entropy(self, x):
        return page_mean_entropy_log(self.f(x), self.g(x))

    def peak_point(self):
        r = minimize_scalar(lambda x: -self.entropy(x),
                            bounds=(1e-9 * self.E0, self.E0 * (1 - 1e-9)),
                            method="bounded",
                            options={"xatol": 1e-13 * max(1.0, self.E0)})
        return float(r.x)

    def predicted_displacement(self):
        """Closed form for (peak - balance).

        Near x*, <S> = min(f,g) - (1/2)exp(-|f-g|).  With a = S_A'(x*),
        b = S_B'(E0-x*) (both > 0) and D = a + b, setting d<S>/dx = 0 on the
        appropriate branch gives

            a <= b :  delta = ln(2a/D)/D   (<= 0)
            a >= b :  delta = ln(D/(2b))/D (>= 0)

        Both branches give 0 when a = b, recovering the slope-matched case.
        """
        xb = self.balance_point()
        if xb is None:
            return None
        a = self.fp(xb)                 # S_A'(x*)
        b = -self.gp(xb)                # S_B'(E0-x*)
        D = a + b
        return np.log(2 * a / D) / D if a <= b else np.log(D / (2 * b)) / D

def linear(E0, beta_A, beta_B, cA=0.0, cB=0.0):
    return Model(f"linear bA={beta_A} bB={beta_B} cA={cA} cB={cB}",
                 lambda E: beta_A * E + cA, lambda E: beta_B * E + cB,
                 lambda E: beta_A, lambda E: beta_B, E0)

def powerlaw(E0, aA, aB, gamma):
    return Model(f"power aA={aA} aB={aB} gamma={gamma}",
                 lambda E: aA * E ** gamma, lambda E: aB * E ** gamma,
                 lambda E: aA * gamma * E ** (gamma - 1),
                 lambda E: aB * gamma * E ** (gamma - 1), E0)

# ---------------------------------------------------------------- report

def report(mdl, predicted=None):
    xb = mdl.balance_point()
    xp = mdl.peak_point()
    slope_sum = mdl.fp(xb) + mdl.gp(xb) if xb is not None else float("nan")
    print(f"  {mdl.name}")
    print(f"    balance x*        = {xb!r}")
    if predicted is not None:
        print(f"    paper prediction  = {predicted!r}   (matches balance: "
              f"{abs(xb - predicted) < 1e-8 * max(1, abs(predicted))})")
    print(f"    actual entropy peak = {xp!r}")
    dpred = mdl.predicted_displacement()
    print(f"    peak - balance      = {xp - xb:+.6e}   "
          f"(as fraction of E0: {(xp - xb) / mdl.E0:+.6e})")
    print(f"    closed-form delta   = {dpred:+.6e}   "
          f"[rel. err {abs((xp-xb)-dpred)/max(abs(dpred),1e-300):.2e}]")
    print(f"    f'(x*) + g'(x*)     = {slope_sum:+.6e}   "
          f"[zero <=> balance is stationary]")
    return xb, xp

if __name__ == "__main__":
    print("=" * 78)
    print("0. Validate log-space Page formula against exact digamma formula")
    print("=" * 78)
    for m, n in [(2, 2), (4, 16), (30, 45), (100, 100), (200, 5000)]:
        ex = page_mean_entropy_exact(m, n)
        ap = page_mean_entropy_log(np.log(m), np.log(n))
        print(f"  m={m:5d} n={n:5d}  exact={ex:.8f}  logform={ap:.8f}  diff={ex-ap:+.2e}")

    print()
    print("=" * 78)
    print("1. THEOREM 1 — common slope. Prediction: x* = E0/2 + (cB-cA)/(2 beta)")
    print("=" * 78)
    for E0, beta, cA, cB in [(200.0, 1.0, 0.0, 0.0),
                             (200.0, 1.0, 5.0, 25.0),
                             (400.0, 2.0, -10.0, 30.0)]:
        pred = E0 / 2 + (cB - cA) / (2 * beta)
        report(linear(E0, beta, beta, cA, cB), pred)
        print()

    print("=" * 78)
    print("2. UNEQUAL slopes — balance still solvable, but is it the peak?")
    print("=" * 78)
    for E0, bA, bB in [(200.0, 1.0, 2.0), (200.0, 1.0, 4.0), (200.0, 3.0, 1.0)]:
        pred = bB * E0 / (bA + bB)          # balance for pure linear, cA=cB=0
        report(linear(E0, bA, bB), pred)
        print()

    print("=" * 78)
    print("3. PROPOSITION 1 — power law. Prediction: E0/(1+(aA/aB)^(1/gamma))")
    print("=" * 78)
    for E0, aA, aB, gam in [(100.0, 1.0, 1.0, 0.5),
                            (100.0, 1.0, 1.0, 2.0),
                            (100.0, 1.0, 8.0, 3.0),
                            (100.0, 2.0, 1.0, 2.0)]:
        pred = E0 / (1 + (aA / aB) ** (1.0 / gam))
        report(powerlaw(E0, aA, aB, gam), pred)
        print()

    print("=" * 78)
    print("4. Subextensive-corrections claim: does (peak - E0/2)/E0 -> 0 ?")
    print("=" * 78)
    print("  common slope beta=1, cA=0, cB=20 (constant offset -> shift (cB-cA)/2beta=10)")
    for E0 in [50.0, 100.0, 200.0, 400.0, 800.0, 1600.0]:
        m = linear(E0, 1.0, 1.0, 0.0, 20.0)
        xp = m.peak_point()
        print(f"    E0={E0:7.1f}  peak={xp:12.6f}  (peak-E0/2)/E0={(xp-E0/2)/E0:+.6e}")
    print("  unequal slopes bA=1,bB=2 (balance fraction 2/3, NOT 1/2)")
    for E0 in [50.0, 200.0, 800.0]:
        m = linear(E0, 1.0, 2.0)
        xb, xp = m.balance_point(), m.peak_point()
        print(f"    E0={E0:7.1f}  balance/E0={xb/E0:.6f}  peak/E0={xp/E0:.6f}  "
              f"(peak-bal)/E0={(xp-xb)/E0:+.3e}")
