# Can Choosing Subsystems Rescue Typical Public Records?

Status: a quantitative application of known entropy, equilibration and
Dirichlet-moment results. Priority of this combined formulation is not
established. This is an obstruction to a genericity claim, not a common
mechanism of records and geometry.

## Question and Quantifiers

Fix a finite-dimensional nondegenerate Hamiltonian H on dimension D = 2M.
Draw one initial pure state from Haar measure, then keep it fixed. Can a
choice of tensor factors, possibly optimized after inspecting both H and
the state, support multiple reliable public records for long times?

We allow any fixed identification S tensor E, with S a qubit, any fixed
binary projective measurement on S, and any disjoint factors of E as
recorders. The source observable need NOT commute with H. Neither the
identification nor the source measurement can track time. The receiver's
optimal decoding measurement may depend on time. This is deliberately
more permissive than requiring a stable classical pointer.

No spatial geometry, operation complexity, or physical observers are
derived. The Haar assumption is a benchmark, not a cosmological proposal.

## Deterministic Budget, Including Nonstationary Sources

Write the diagonal ensemble as Omega = sum_n p_n |n><n| and define
Delta = log2 D - H(p). All entropies below are in bits.

For a candidate source measurement, pinch Omega in its two outcomes:

    sigma = sum_s q_s |s><s| tensor omega_s.

Pinching is unital, so S(sigma) >= S(Omega) = H(p). Entropy subadditivity
on each conditional environment state, including any unused remainder,
gives

    sum_j chi(S:F_j)_sigma
      <= log2 M - sum_s q_s S(omega_s)
       = log2 D - 1 - S(sigma) + H(q)
      <= Delta - 1 + H(q).                         (1)

For completeness, the unused remainder contributes a nonnegative entropy
deficit: subtract its dimension bound after applying subadditivity to
the full conditional E state. Conditional independence is not assumed.

This extends the earlier stationary-pointer budget: the extra source
pinching can only lower the available budget. It is not a physical
collapse postulate; it represents the joint statistics of a specified
source measurement and commuting fragment measurements.

If each of R fragments guesses the binary source outcome with error at
most e <= 1/2, Fano and Holevo imply chi_j >= H(q)-h2(e). Thus

    Delta >= 1 + (R-1) H(q) - R h2(e).              (2)

Require H(q) >= h_min and h_min > h2(e), to exclude uninformative biased
guesses. The scalar necessary condition is Delta >= a, where

    a = 1 + (R-1) h_min - R h2(e).                  (3)

Every choice of factors obeys the SAME scalar condition for the SAME
state. This is why optimization over factors does not require a union
bound over their continuous parameter space. Neither a TPS search nor a
claim that typicality holds simultaneously by Haar invariance is used.

## From the Diagonal Ensemble to Time-Dependent Records

Assume in addition distinct global nonzero ordered energy gaps. Let
P = sum_n p_n^2 = 1/d_eff, and bound each fragment dimension by d_max.
The standard subsystem equilibration inequality gives

    mean_t D(rho_SF(t), Omega_SF) <= d_max sqrt(P).  (4)

The factor is d_max, not d_max/2, because S tensor F has dimension 2d_max.
Source pinching contracts trace distance. Optimal binary guessing
probability is Lipschitz with constant one in that distance. Consequently

    e_j(Omega) <= mean_t e_j(t) + d_max sqrt(P).     (5)

Here q in (2) is the outcome distribution in Omega, even if the source is
not stationary. Equations (1)-(5) hold for each fixed candidate with a
right-hand side independent of its choice. Thus they hold uniformly over
the existence search. They do not allow time-dependent tensor factors.

These are infinite-time averages. They do not establish an onset time,
exclude long transient recording intervals, or exchange large-D and
large-time limits. A finite-time gap-Gram bound could replace (4), but
near resonances can make it uninformative; the preceding spectral gate
explicitly demonstrated this failure mode.

## Haar Probability Bound

For Haar initial states, p is Dirichlet(1,...,1). Standard moments give

    mu_Delta = log2 D - [psi(D+1)-psi(2)] / ln 2
    var_Delta = [2 psi_1(2)/(D+1)-psi_1(D+1)] / (ln 2)^2
    mu_P = 2/(D+1)
    var_P = 4(D-1)/[(D+1)^2(D+2)(D+3)].             (6)

The limiting mean deficit is (1-EulerGamma)/ln 2, about 0.60995 bits.
It is an ensemble statistic, NOT a universal classicality threshold.
Its variance is asymptotically [pi^2/3-3]/[D (ln 2)^2].

Cantelli's inequality bounds an upper tail at a > mu by
v/[v+(a-mu)^2]. For static records use this directly with (3).
For dynamical records choose a purity cap P_cap = c/D > mu_P, and set

    eta = d_max sqrt(P_cap)
    a = 1 + (R-1) h_min - R h2(e+eta).

Provided e+eta < 1/2 and h_min > h2(e+eta), existence probability is at most

    var_P / [var_P + (P_cap-mu_P)^2]
      + var_Delta / [var_Delta + (a-mu_Delta)^2],   (7)

capped at one; the second term is replaced by one if a <= mu_Delta.
No independence of purity and entropy is assumed. The bound is sufficient,
not an estimate of the actual tail or an optimized concentration result.

For R=2, e=0.05, h_min=0.99, d_max=2, c=4:

| Total dimension | Static existence upper bound | Dynamical NRC upper bound |
| --- | --- | --- |
| 256 | 0.00354078 | 1 (vacuous) |
| 4096 | 0.000225730 | 0.00134470 |
| 65536 | 0.0000141257 | 0.0000350882 |

Thus in the specified D=65536 ensemble, the probability that ANY fixed
factorization supports two such small-fragment records with mean error
at most 5% is at most about 3.51e-5. This does not bound physical universes
drawn from a different ensemble, and does not assign a mass to D.

## Prior-Art Audit

- [Blume-Kohout and Zurek, quant-ph/0505031](https://arxiv.org/html/quant-ph/0505031):
  Section I.2 fixes the fragment tensor structure; Section II uses Page
  averages to show lack of redundancy for Haar states. Therefore the
  general message that random states lack Darwinist redundancy is old.
  Our quantifier concerns optimized fixed factors over an entire orbit,
  not instantaneous correlations in one supplied factorization.
- [Zwolak, Quan and Zurek, 0911.4307](https://arxiv.org/html/0911.4307):
  Section III and the redundancy analysis connect recording capacity to
  entropy increase in initially product, pure-dephasing environments.
  Entropy-limited record capacity is not new. Equation (1) instead uses
  a global spectral resource without an initial product assumption.
- [Short and Farrelly, 1110.5759](https://arxiv.org/html/1110.5759):
  subsystem equilibration and finite-time gap methods supply (4), not a
  new dynamical law derived here.
- [Bianchi and Dona, 1904.08370](https://arxiv.org/html/1904.08370):
  center-sector Dirichlet statistics, Eqs. 23-24 and Appendix B, supply
  the entropy moments after specialization to one-dimensional sectors.
  Formula (6) and its concentration are not claimed as new probability theory.
- [Schwarzhans et al., 2302.11253v3](https://arxiv.org/html/2302.11253v3):
  Sections VII-IX and Appendix C study equilibration-based measurements
  with specified factors and conditional recording Hamiltonians, including
  coarse-grained observers. Our global-Haar assumption is not theirs;
  this obstruction does not contradict their structured construction.
- [Adil et al., 2403.10895v4](https://arxiv.org/html/2403.10895v4):
  pointer searches can vary subsystem identification and, in some
  constructions, initial state. Fixing the state is essential here;
  pointer robustness alone does not guarantee multiple readable records.

The exact combined all-factorizations statement has not been located in
these sources. This is NOT proof of originality; broader resource-theory
and subsystem-optimization searches remain necessary. Its ingredients
and physical moral substantially overlap established work.

## Verification and Research Decision

The Python module generates the JSON. Nine focused tests cover exact
D=2 entropy quadrature, purity fourth moments, seeded Dirichlet sampling,
probability scaling, vacuous regimes, pointer entropy accounting, invalid
inputs, noncommuting-source pinching, and structured preexisting records
that saturate the entropy budget. Sampling checks moments, not all TPSs;
uniformity comes from the deterministic proof.

Do not launch a generic-Haar subsystem optimizer: even allowing the
optimizer to choose its own nonstationary source cannot evade this bound.
The next useful question is whether a physically justified structured
initial-state restriction supplies BOTH record resources and operational
organization, rather than supplying each separately. The current result
only diagnoses a needed resource. No emergent locality, horizon, gravity,
or priority-cleared common mechanism has been obtained.
