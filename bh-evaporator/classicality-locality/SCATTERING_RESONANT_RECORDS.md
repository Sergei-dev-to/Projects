# Overlapping records: resonance, packet width and readout calibration

2026-09-06. A quantitative extension of candidate I, not a common-emergence
result. Priority is unresolved. Readout remains intrinsic and asymptotic.

## Why this calculation

SCATTERING_RECORD_BOUNDS.md left a real loophole: the separated-band Bessel
bound does not constrain receivers whose mutual controlled phases equal
2*pi*n. Such phases can decouple logical alternatives without orthogonal
Gram vectors. We now construct that case and test its preparation dependence.

Use the same full massive gravitational scattering phase and parity-shaped
three-particle fragments. All fragments have ratio E_COM/m = 3.01 and the
same central boost. If g is the positive screened self-Gram value for unit
constituent mass, choose

    g = .23046008331523626,
    m_receiver = sqrt(2*pi/g) = 5.221461461330591,
    m_source = m_receiver/2 = 2.6107307306652956.

Units are ell=1. For every pair of ideal receivers theta_RR=-2*pi, while
theta_SR=-pi. The ideal source therefore produces perfectly distinguishable
records in arbitrarily many labelled receiver factors. This is an ideal
phase recurrence, not robustness or a universal mass threshold.

The fixed reader is the Y quadrature between the two parity windows, not
ordinary parity X. At ideal resonance the source-conditioned relative
phases are +/-pi/2; X is blind and Y distinguishes them. All initial
receiver wavefunctions are real and even. No self-phase compensation is
inserted: self phases of parity partners are identical exactly.

## Exact packet reduction

Let z label a receiver's COM energy, boost and offset within its first
angular window. Its partner has the same charges and angle increased by pi.
Let Delta(x,z) be the full cross phase with that partner minus the cross
phase with the first window. For independent initial fragments define

    a_s(z) = E_source_branch_s exp(i*Delta(source,z)),
    c(z)   = E_other_receiver exp(i*Delta(other,z)),
    h_N(z) = [a_0(z)-a_1(z)] c(z)^(N-1) / 2.

Then the achieved classical distances are

    D_fixed = |Im integral p(z) h_N(z) dz|,
    D_match = integral p(z) |h_N(z)| dz.

Crucially, the power precedes the target integral. Replacing it by a power
of the averaged neighbor response discards correlations induced by the
same target preparation coordinate appearing in all its interactions.

The reduction is exact: when tracing unobserved fragments, every phase
involving only traced coordinates cancels between bra and ket. Phases
connecting the observed receiver to each other fragment remain. Charge
weights result from the trace and the declared charge-preserving reader;
they do not postulate a mixed initial state.

D_match is achieved within a specified paired-observable class: in each z
block use Q_beta = [[0,exp(-i*beta)],[exp(i*beta),0]] with beta=arg h_N(z).
It satisfies Q_beta^2=I, and E_+/-=(I+/-Q_beta)/2 are effects. An arbitrary
extension outside the two supported windows completes the observable.
This is a calibrated, N- and preparation-dependent intrinsic reader. It
is NOT a localized implementation or the optimum over all fragment POVMs.
It commutes with total energy and momentum. Boost-dependent calibration
is a covariant family when the preparation frame is transformed as well;
it is not an invariant fixed function of an absolute boost.

## Finite-width results and an unsuccessful refinement

For angular half-width .001 and both charge-coordinate half-widths .0001,
the refined calculation gives the following per-receiver distances:

| N | Fixed Y | Matched paired |
| --- | --- | --- |
| 1 | .9999454 | .9999457 |
| 10 | .9978971 | .9979916 |
| 100 | .9687051 | .9787091 |
| 1000 | .3829 | .8091 |

Five-to-nine-node refinement changes the N=1000 fixed distance by .0020
and the matched distance by .00012. These are approximate values, not
high-precision certificates. At N=10000 the fixed readout changes from
.0953 to .0365: it is UNCONVERGED. The JSON retains this failure explicitly;
the apparent revival must not be interpreted physically.

For an ideal packet but common fractional receiver-mass detuning epsilon,
with source mass fixed, the exact achieved distance is

    D_N = |sin[pi*(1+epsilon)/2]
           cos[pi*(1+epsilon)^2]^(N-1)|.

The leading attenuation near epsilon=0 is exp(-2*pi^2*N*epsilon^2).
Recurrence is therefore not robust uniformly in N at fixed mass precision.
This is the usual product-of-phase-overlaps physics, not a new principle.

## A controlled two-scale limit

The pure boost-width limit permits an independent analytic check. Write the
central receiver rapidities as (a2,-a1,-a1), and let d be target boost minus
neighbor boost. For |d| below min(a2-a1,2*a1), averaging the neighbor's two
logical branches gives EXACTLY

    c_pair(d) = exp(i*A*sinh d)
                cos(pi*cosh d - B*|sinh d|),
    A = m^2/2 * [-cosh(2*a2)-4*cosh(a2-a1)+4*cosh(2*a1)],
    B = 5*m^2/2.

Here A=-13.722256378873487, B=68.15914948040148 and the allowed relative
boost interval has half-width .05758319292926048. Direct full-sinh evaluation
checks the formula, including both signs of d and the coincidence cusp.

Let target t and each neighbor boost be independent and uniform in [-w,w].
Uniformly on this support,

    c_pair(d) = -exp(i*A*d) cos(B*d) + O(w^3),
    log[-c(t)] = i*A*t
      - [B^2*t^2 + (A^2+B^2)*w^2/3]/2 + O(w^3).

There are consequently two distinct limits, with sinc(x)=sin(x)/x:

    w -> 0, N*w -> L:
        D_fixed -> |sinc(A*L)|, D_match -> 1;

    w -> 0, N*w^2 -> K:
        D_match -> exp[-K*(A^2+B^2)/6]
                   integral_0^1 exp[-K*B^2*u^2/2] du.

The first is a preparation-dependent rotation that the matched reader can
remove; the second attenuates this paired coherence even with calibration.
Neither is proved to be a bound on every possible reader.

The boost-only state is not normalizable in all momenta. To avoid relying
on it, take strictly positive angular and COM-r half-widths w^2. Smoothness
of the shell parametrization and Lipschitz continuity of the pair phase on
the compact support change each small residual phase by O(w^2). This can
change its mean at O(w^2), but its leading variance at O(w^2) is unchanged.
Hence it does not change the fixed-reader N*w limit or the matched N*w^2
limit. It need not preserve the full complex log expansion through order
w^2; no such claim is required.

Full normalizable-packet integrations confirm the matched limit. For
w=.000125, other widths=1.5625e-8:

| N | Matched distance | Analytic limit at N*w^2 |
| --- | --- | --- |
| 13776 | .719411687 | .719398658 |
| 41329 | .394276222 | .394269249 |

Nine-to-thirteen-node charge refinement changes these distances by less
than 2.5e-9. The finite-width discrepancy decreases as w is reduced.
The fixed-reader N*w limit converges more slowly: its finite-w damping
correction is retained in the JSON, not presented as numerical agreement
to all displayed digits with sinc.

## Interpretation and priority

This resolves the stated recurrence loophole within the labelled scattering
model. Mutual gravity need not preclude ideal overlapping records, but
finite preparation precision and readout calibration strongly affect the
number of usable receiver records. Scaling N alone does not give a universal
public/private threshold. This is not yet an explanation of classicality.

The general loss of redundant records through commuting inter-environment
interactions is already explicit in
[Riedel, Zurek and Zwolak (2012/2013), sections 3-4](https://arxiv.org/html/1205.3197).
Their reduced coherences contain products of cosine factors. Our ideal
logical construction is a gravitational realization of that known structure,
not a discovery of it. The candidate added content is the resonance with
equal-charge massive packets and the computed correlated-preparation
scaling tied to the full gravitational phase. These targeted readings and
searches do not establish that this application or scaling is unpublished.

Important resource and scope qualifications:

- N counts distinguishable, addressable receiver factors. Arbitrarily many
  overlapping factors require correspondingly many labels in this model.
  Follow-through in SCATTERING_MODE_CAPACITY_GATE.md supplies fixed-species
  spectral factors by separating their momentum supports, at a detuning
  cost. It does not implement the identical-band construction unchanged.
- Rest energy grows with N; increasingly narrow packets are an additional
  resource. There is no bounded-energy thermodynamic limit here.
- A per-receiver error bound is not a claim that all N outcomes are correct
  simultaneously. Their errors can be correlated. A union bound gives only
  1-N*error as a lower bound on all-correct probability, when positive.
- The S-matrix limit is taken for each finite N and width. No uniform bound
  on collision completion time or finite spatial apparatus is provided.
- Geometry is not derived, and the earlier equal-charge wedge-response
  null remains. No common onset of records and causal organization follows.

Reproduction: python scattering_resonant_records.py and
python -m unittest test_scattering_resonant_records -v.

Next gate: qualify the factorization physically before extending N again.
In particular, separate independent-species records from mode-labelled
records of identical particles. The linked follow-through handles this
factorization but not spatial access. An assumed tensor factor is not an
emergent spatial receiver. Preserve the candidate application without
presenting it as satisfaction of the original common-emergence objective.
