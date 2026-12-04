# Native breakdown records and a Gauss-law false positive

Date: 2026-09-07. Seven focused tests pass. Originality unestablished.
Full regression suite:739 tests/366.453s; final Gauss checks additionally
verified by the focused seven-test rerun/.125s.
Code: `breakdown_record_gate.py`, `test_breakdown_record_gate.py`.

## Physical question and acceptance gate

Does the same unitary process that opens a propagation channel create
independently readable classical records, without adding meters? Test
native spins, not a mutual-information plateau. A positive answer must
survive controls on preparation and on propagation without recording.

This is a necessary-mechanism screen, not a model of emergent spacetime.
The chain, adjacency, time and initial low-entropy medium are supplied.
The calculation cannot establish the full program even if records form.
The proposed difference from prior spectral/entropy studies is an actual
fragment decision error and its relation to the propagation probability.
That difference has not passed a publication-priority audit.

## Model and primary provenance

[Chen et al., 2401.16480v1](https://arxiv.org/html/2401.16480v1),
Section II and III, supplies the extended fermion-spin breakdown model
and blocking mechanism. We use its zero-field, zero-potential, one-fermion
sector, with the first uncoupled spin omitted. In our convention,

    H = sum_(j=0)^(M-2) c_(j+1)^dagger c_j
                         [kappa s_(j+1)^+ - gamma I] + h.c.

The raising operator has unit matrix element, so kappa=2J if one uses
the primary text's stated sigma^+=sigma_x+i sigma_y convention.
Gamma permits ordinary hopping without changing spins. All coefficients
used numerically are real. The full sector has dimension M*2^(M-1).

The binary input is a particle injected at site zero versus no particle
in this chain, with identical spin preparations. A decoupled spectator
orbital can hold the particle in the latter branch, preserving total
fermion number/parity across a coherent dual-rail encoding. No collapse
is postulated. This choice does not preserve every local gauge charge.

## Exact trail and physical records

At gamma=0 with all destination spins down, the invariant subspace is

    |x>_head tensor |1...1,0...0>_spins,

with precisely the x destination spins to its left raised. Restricted H
is an M-site hopping chain with amplitude kappa. Direct full-sector sparse
evolution agrees with an independent M-dimensional calculation.

For destination spin k, let T_k(t)=Pr(head position >=k). Its active reduced
state is diag(1-T_k,T_k), versus diag(1,0) in the passive branch. The
equal-prior, optimal single-spin decision error is exactly

    p_error,k = (1-T_k)/2.

Measuring spin z attains it. Errors are correlated: conditional on an
active input, the probability that all spins 1..K say active equals T_K,
not the product of their marginal success probabilities. These are
separately readable records, not statistically independent samples.

At M=12, kappa=1, t=4.5, the first five spins each have error below .05;
their errors are .001486, .003558, .010833, .038675, .040545. Their joint
active-branch success is .918910. No thermodynamic transition is inferred.

## The apparent common mechanism is already gauge theory

Independent algebra gives conserved quantities, with e_j=s_j^+s_j^- and
e_0=e_M=0,

    G_j = n_j + e_(j+1) - e_j.

The code verifies every [G_j,H]=0 at gamma=0 and sum_j G_j=1 throughout
the one-particle sector. The injected blank-medium state has G_0=1 and
all other G_j=0. Telescoping gives, as an operator identity on that sector,

    e_k = sum_(j=k)^(M-1) n_j.

Thus the record/position identity is a Gauss-law relation. On returning
left the particle erases spins; a raised spin is not an irreversible
record of ever having crossed. Native records exist at the specified
time, but persistence is an additional requirement.

A targeted priority search then found
[Hu and Lian, 2405.08273v2](https://arxiv.org/html/2405.08273v2),
Sections III-IV. Their work explicitly maps the minimal breakdown model
to quantum links, identifies gauge generators and blocking sectors, and
reduces a special sector to free propagation. The gauge/fragmentation
connection is direct prior art. Recasting these charges as the mechanism
for a new geometric horizon would not be justified.

## Imperfect readiness: an all-size bound

Give each destination spin an independent initial up probability p, and
use the identical mixture for both input alternatives. An initially up
spin blocks forward passage at gamma=0. For spin k to change at all, all
first k spins must initially be down, an event of probability (1-p)^k.
Tracing the head leaves single-spin states diagonal. Therefore, at every
time and for every M>k,

    p_error,k >= [1-(1-p)^k]/2.

At error target delta, necessarily

    k <= log(1-2 delta)/log(1-p),       0<p<1, 0<delta<1/2.

For p=.01 and delta=.05, at most ten individual destination spins can
meet the target, however large the chain's Hilbert space becomes. This
does NOT bound arbitrary multi-spin fragments or optimized correlated
preparations. Full mixtures at M=5 and several times check the bound.
It is a consequence of the known blocking rule, not a universal
classicality threshold or a claimed new localization theorem.

## Non-recording transport and robustness

At kappa=0 particles propagate freely while every spin record has error
1/2. With both terms present, use full reduced states and Helstrom errors:
spin coherences can make a z measurement suboptimal.

At M=12, kappa=1, t=4.5:

| gamma | Mean head position | Spins with error <=.05 |
| --- | --- | --- |
| 0 | 6.67375 | 5 |
| .03 | 6.65167 | 5 |
| .15 | 6.16229 | 3 |
| .5 | 3.76618 | 0 |
| 1 | 4.05754 | 0 |

These are a finite example, not a phase diagram. In Q=1, the bare hopping
operator has norm <=2|gamma| independently of M. Duhamel therefore gives
state-vector error <=2|gamma|t against the exact trail solution and
single-fragment decision-error change <=|gamma|t. It does not control
times increasing without bound at fixed gamma. The new term also breaks
the local Gauss charges. No small difference in a position expectation
is substituted for a channel error bound.

## Direction decision

The minimal model is a useful checked false-positive control: native
records and a propagation constraint can share one microscopic coupling
without establishing a new emergence mechanism. Its record scale depends
on readiness, time and allowed hopping, not state count alone. Retire
further parameter sweeps of this minimal charge-string sector.

One bounded extension remains worth screening before a direction change:
the nonminimal, genuinely branching model of
[Lian, 2208.10509v2](https://arxiv.org/abs/2208.10509), with more than three
fermion modes per site. Its Sections II.1-II.2 and VI.1-VI.2 have now been
read in primary HTML. Ask whether published mean particle
amplification also gives many reliable native records. For a fragment
whose passive state is vacuum, fixed positive weighted charge removes
vacuum/nonvacuum coherence after tracing the complement, so its optimal
error is Pr(fragment empty | injected)/2. Mean occupation alone does not
determine this probability. A first full-counting test can therefore
reject an amplification-as-classicality inference without inventing a
meter. It still cannot derive the supplied lattice or GR. No promotion
without a substantive result and a separate novelty audit.

### Next calculation prerequisites now established

The primary interaction is sum J_(m,l)^(ijk)
c_(m+1,i)^dagger c_(m+1,j)^dagger c_(m+1,k)^dagger c_(m,l)+h.c., i<j<k.
Its Gaussian variance is J^2/binomial(N,3). The realized edge strength is
sqrt(sum|J_(m,l)^(ijk)|^2/N); retain and report its finite-sample fluctuation.
The injected state lies in weighted charge Q=3^(M-1).

An independent combinatorial count, with no dynamics yet, gives sector
dimensions: (N,M)=(3,5):43; (4,4):176; (4,6):6224; (5,4):1165;
(6,4):5732; (7,4):24157. The recurrence is

    D(N,M,Q)=sum_k binomial(N,k) D(N,M-1,Q-k*3^(M-1)),
    D(N,0,Q)=1 if Q=0, otherwise 0.

Thus N=4,5 and M=4 give an affordable first exact full-counting test,
with a tiny full-Fock-space fermionic-sign cross-check. Use the vacuum
as a null, check charge and norm conservation, and report conditional
fragment-empty probabilities rather than only n_m(t).

Input sensitivity also matters: the first conversion is a matrix from
N one-particle modes to binomial(N,3) triple modes. At N=3 it has a
two-dimensional dark input subspace, so the minimal bright-chain
preparation above is not a generic input in the original fermion model.
For N>=4 the matrix can be injective, but small singular values can still
delay response. This rank observation is elementary, not a new avalanche
mechanism. Test both a fixed input and singular input directions before
calling any finite result robust. No further minimal N=3 sweep.
