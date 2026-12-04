# Are record-conditioned geometries typical or selected rare branches?

Date: 2026-09-07. New evidence gate; no claimed original mechanism.
This follows the closure in `C1_NATIVE_READOUT_RESULT.md`, not another
gap-pulse calculation. The original common-origin objective is unchanged.

FOLLOW-UP COMPLETED: `HOLOGRAPHIC_CHARGE_WEIGHT_RESULT.md` now reads the
source's charge/thermal sections, identifies its combinatorial prior art,
tests coherent-record identities, and adds an exponential-moment bound.
Smooth neutral thermodynamics excludes a typical extensive posterior
charge shift under charge-preserving records. Numerical J=1 saddle inputs
remain distinct from the source's unresolved rounded-fit normalization.
This is a checked restriction, not an original common mechanism.
Next: `PROJECTED_ENSEMBLE_ACCESS_GATE.md`; the old execution order below
is retained as historical context.

## Why inspect this connection

A different physical literature explicitly connects measurement records
to a changed holographic description. It may let us compare quantum
record production and a geometric transition in the SAME protocol. But
three distinct questions must remain separate: a conditional entanglement
wedge, actual signal transmission under feedback, and publicly accessible
classical geometric data. None is interchangeable with either of the others.

## Primary readings completed

[Antonini et al.,2211.07658](https://arxiv.org/html/2211.07658): introduction,
measurement setup, Section3.2, Section4.1 and AppendixE read. Measurement
outcomes condition the wedge construction and determine the decoder.
Measurement alone does not let a particle escape to the other boundary;
the outcome-dependent feedback is a further operation. The explicit
decoding analysis uses full measurement, leaving a partial-measurement
threshold to later work. AppendixE supplies a random-unitary estimate,
not a theorem for the full SYK dynamics. Its printed definition of Renyi
entropy lacks the negative logarithm; use S2=-log Tr rho_L^2.

[Ferte and Cao,2305.03694](https://arxiv.org/html/2305.03694): the main-text
two-replica comparison and eavesdropping/MIPT discussion now read, beyond
the earlier abstract lead. Their unitary tree model distinguishes redundant
information from full-transcript trajectory reconstruction. In the stated
eavesdropping model the transition disappears for any incomplete classical
record fraction. This is not a general theorem for holographic systems.

[Brinster et al.,2501.05905v2](https://arxiv.org/html/2501.05905v2): arXiv
history verified; introduction-to-measurement passages, explicit postselection
statement, relevant Section3.2/4 passages and conclusion excerpts read.
They measure site charges in complex SYK, CONDITION ON EVERY OUTCOME BEING
POSITIVE, and find a charge-related thermodynamic transition with a bulk
interpretation. They explicitly identify this as postselection and propose
other outcome charges as future work. A complete reading of the charge
calculation in Section2.5 and its appendix is NEXT, before a quantitative
claim about the physical ensemble.

## First exact check: partial access is not partial feedback

Represent commuting projective measurements coherently:

    V|psi>_LR=sum_r P_r|psi>_LR |r>_E.

This is an isometry extendible to a unitary. If an observer retains a raw
subset k of outcome bits and traces the rest, together with the measured
side L, then

    rho_(R,E_kept)=sum_k |k><k| tensor Tr_L(P_k rho_LR P_k).

Here P_k projects ONLY the retained measured coordinates. Summing the
other outcomes has no effect on this marginal. The identity also holds
with a spectator reference included in R. It follows from completeness,
commutation and cyclicity of the partial trace, not from SYK averaging.
For zero retained outcomes the R marginal is unchanged.

This standard channel identity does NOT permit replacing total measurement
fraction by retained fraction in every bulk formula: the original full
conditional state and its complementary algebra have changed. It also
does not describe a receiver that has already applied feedback using the
discarded outcomes. Passive ignorance and changing the physical feedback
unitary are different experiments.

Nor would failure to reconstruct a full quantum wedge establish failure
of public classical geometry. A coarse geometric label may be redundant
while the full microscopic decoding transcript is not.

## Next candidate: Born weights of charge-selected geometry branches

The cSYK extension offers a concrete issue beyond merely incomplete
decoders: its geometric/thermodynamic change depends on an extensive
measurement-selected charge. Does this occur in typical unitary branches,
or only in an exponentially atypical selected transcript?

Let Q=sum_i(n_i-1/2), and initially [rho,Q]=0 with mean0. Let R be the
charge-measurement transcript. Since each measured n_i commutes with Q,
the coherent measurement preserves the global charge distribution.
Classical conditioning on the record obeys the EXACT identity

    Var(Q)=E_R Var(Q|R)+Var_R[E(Q|R)].

Consequently, for any a>0,

    P_R(|E(Q|R)|>=a N) <= Var(Q)/(a^2 N^2).

This needs no independence of outcomes and no Gaussian approximation. It
also applies to a coarse retained transcript, which conditions on less
information. With extensive finite-susceptibility variance Var(Q)=O(N),
branches whose conditional mean charge changes by a finite fraction have
total Born weight at most O(1/N). An exponential bound needs an actual
large-deviation/free-energy calculation; it must not be assumed.

This is a standard conditional-variance consequence, not a novelty claim.
Its usefulness is as a gate on a claimed generic record-driven geometric
transition. It does not exclude rare semiclassical branches, an initially
phase-coexistent ensemble with Var(Q)=O(N^2), charge-exchanging detectors,
or a transition depending on a different observable than conditional charge.

For a flavor-rotation-invariant AVERAGED state, another exact relation is
available. Write w_K for the normalized probability of K occupied sites.
For a specified record of M measured sites, with a occupied and M-a empty,

    P(record)=sum_K w_K binom(N-M,K-a)/binom(N,K),
    P(K|record) proportional to w_K binom(N-M,K-a)/binom(N,K).

Establish the needed ensemble invariance from the actual cSYK couplings;
do not assert it for an individual disorder sample. For disorder-averaged
NORMALIZED thermal states use w_K=E[Z_K/Z], not E[Z_K]/E[Z]. Typical
records, all-positive records, and annealed postselection are different.

## Execution order and rejection conditions

1. Read the source's actual initial ensemble, charge normalization,
   Section2.5, AppendixA and relevant thermodynamic references. Identify
   the threshold charge and whether the source already evaluates its
   Born weight. Audit citing work before claiming an unstudied question.
2. Verify the full coherent-record conditional-charge law and the ensemble
   combinatorics in small exact charge-conserving systems. Then calculate
   weights using the source's cSYK charge-sector thermodynamics, not an
   invented Gaussian prior presented as a cSYK result.
3. Only if nontrivial branch weight survives, ask whether disjoint raw
   record fragments identify the SAME changing geometric phase with
   controlled error and without sharing a quantum decoder.
4. If all that remains is standard postselection or a supplied geometry
   plus ordinary inference, retain the limitation and reject the route.

The target is not to refute a paper that already declares its postselection.
It is to decide whether a known record-conditioned geometric transition
can become a physical common-formation mechanism under the user's unitary
requirements. This is still unestablished; do not redefine the objective
as proving a conditional-variance inequality or simulating teleportation.
