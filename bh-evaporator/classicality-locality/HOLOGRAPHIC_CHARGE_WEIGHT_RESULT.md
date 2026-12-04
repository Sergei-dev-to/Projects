# Born weight of charge-selected branches

Date: 2026-09-07. Status: checked restriction, not an original common mechanism.
Predecessor: `HOLOGRAPHIC_BRANCH_WEIGHT_GATE.md`.

## Exact statement

Let Q be centered total occupation, rho its initial state, and K_r the
measurement instrument, with [K_r,Q]=0 and sum_r K_r^dag K_r=1. Coherent
record formation realizes these Kraus operators without fundamental collapse.
The joint law of a charge-sector measurement and the transcript R is positive
and has the original Q marginal. Its conditional mean is

    X_r = Tr(Q K_r rho K_r^dag)/p_r = E[Q|R=r].

Conditional Jensen gives, for any real s,

    E_R exp(s X_R) <= Tr(rho exp(s Q)).

For s>0, Markov's inequality therefore gives the finite-size bound

    P_R(X_R >= a N) <= exp(-s a N) Tr(rho exp(s Q)).

This bounds the TOTAL probability of every transcript producing that shift,
not just one all-positive record. Negative shifts use s<0. The same bound
holds for any retained/coarsened classical transcript. Adaptive instruments
are included if their full Kraus operators preserve Q. A measurement that
exchanges charge with an apparatus does not satisfy this hypothesis for the
system's charge alone.

For rho_mu = exp[-beta(H-mu Q)]/Z(mu), [H,Q]=0,

    Tr(rho_mu exp(s Q)) = Z(mu+s/beta)/Z(mu).

Thus no independence assumption, Gaussian tail, or invented charge prior
is needed. For a fixed disorder realization this is an exact thermal ratio.
Disorder averaging requires averaging this normalized ratio, not replacing
it by a ratio of averages without an additional justification.

Suppose the scaled cumulant generator has a limit L(s), differentiable
at zero with L'(0)=0. For every fixed a>0 there is a sufficiently small
positive s with s*a-L(s)>0. Then

    P_R(X_R >= a N) <= exp[-N*(s*a-L(s))+o(N)].

This establishes exponential suppression under a smooth thermodynamic
pressure assumption, without needing a complete large-deviation principle.
Finite variance O(N) alone only established the earlier O(1/N) bound and
must not be silently upgraded to this conclusion. At charge coexistence
the pressure may have a cusp and the stronger conclusion can fail.

These are standard convex-order and thermal identities. The application
is a gate on a candidate mechanism, not an originality claim.

## Numerical thermodynamic scale

`holographic_charge_weights.py` solves the q=4 replica-diagonal complex-SYK
equations in the convention Sigma(tau)=J^2 G(tau)^2 G(beta-tau), with J=1.
It restores the exact free high-frequency tail in the time propagator and
charge. The on-shell action retains a finite Matsubara cutoff. Neutral
solutions agree with the existing `syk_thermal_kernels.py` solver.

At beta=30, mu step 0.0001:

| Grid | q/mu | log[Z(.02)/Z(0)]/N | .6*.3 - log ratio/N |
| --- | --- | --- | --- |
| 2048 | 0.964332210 | 0.005789902 | 0.174210098 |
| 4096 | 0.964328827 | 0.005788765 | 0.174211235 |
| 8192 | 0.964327982 | 0.005788200 | 0.174211800 |
| 16384 | 0.964327771 | 0.005787919 | 0.174212081 |

If this neutral-connected saddle gives the equilibrium pressure throughout
the required interval, the last column estimates a one-sided bound
exp[-0.1742 N+o(N)] for posterior density >=.3. The value .3 is an illustrative
charge cutoff, NOT a measured threshold extracted from the source figure.
This is not a certified finite-N cSYK probability. It does not determine the
unspecified o(N) term or control rare disorder samples. Starting the solver
from strongly positive/negative free propagators also reaches the same
solution at mu=.02; that is a stability check, not proof that all competing
replica or thermodynamic saddles have been excluded.

The susceptibility approaches 1.00388, 1.02486, 1.03568 at beta=60,120,240,
consistent with the known low-temperature scale approximately 1.04/J.
See the primary [SYK-dot thermodynamics calculation](https://harvest.aps.org/v2/journals/articles/10.1103/PhysRevLett.119.216601/fulltext).
Neither this susceptibility nor the example exponent is a universal
classicality number; both depend on physical parameters and the chosen event.

The rounded neutral fit in Appendix B of
[2501.05905v2](https://arxiv.org/html/2501.05905v2) instead gives K=1.70810
at its beta=30. Normalization/fit matching is unresolved. Do not identify
our J=1 numerics with that fit or extrapolate it to highly charged sectors.
The qualitative exact gate does not depend on resolving this discrepancy.

## Exact controls and source audit

The source's Section 2.4 already contains the sector-binomial weighting.
It is prior art, not our formula. The implementation includes outcome
multiplicity and uses normalized sector probabilities. Site permutation
invariance of diagonal probabilities suffices; it need not hold for an
individual disorder realization.

At infinite temperature each specific M-bit record has probability 2^-M.
If a of those bits are occupied, the posterior total centered charge has
mean a-M/2 and variance (N-M)/4. An all-positive transcript changes the
mean but does not eliminate residual charge fluctuations. At fixed initial
total charge, no charge-preserving record changes that charge; some extreme
transcripts simply have probability zero.

The source Section 2.5's assertion that each occupation commutes with H is
not valid for generic interacting cSYK. The test uses a four-mode pair
transfer to verify [H,Q]=0 but [H,n_0]!=0. Total-charge conservation is enough
for our result. This check does not invalidate the source's insertion-time
calculation or establish that all its numerical curves are wrong.

Nine new tests cover these controls, an explicit coherent record isometry
without exchangeability, convex ordering, total variance, exact Gibbs
ratios, free-field limits, particle-hole reflection, action differentiation,
and grid convergence. With four existing thermal tests: 13 pass in2.281s.
CLI output is saved in `holographic_charge_weights_results.json`.

## Decision

Close charge-selected typical geometry formation in a smooth neutral
charge-preserving ensemble as the current positive candidate. The observed
conditional geometry can still describe rare branches. This is not a
refutation of a paper explicitly studying postselection.

The gate says nothing by itself about a neutral entanglement-wedge switch,
geometry inside an individual branch, phase-coexistent initial ensembles,
charge-exchanging detectors, or an order parameter other than total charge.
It also does not identify an entanglement-wedge change with causal signaling.

Next: `PROJECTED_ENSEMBLE_ACCESS_GATE.md`. Do not continue parameter sweeps
merely to refine the suppression coefficient. The original common-unitary-
origin objective remains unmet.
