# Public records versus a pairwise entropy geometry

Date: 2026-09-07. Active compatibility calculation, not an emergence model.

FOLLOW-UP: `PUBLIC_RECORD_CUT_ROBUSTNESS.md` establishes noisy-record and
decoder-based bounds, and corrects a possible overinterpretation: the
quadratic prescribed-MI defect is not unavoidable approximate graph error.
The optimal ideal-record fit has error below one label entropy. The core
redundancy/entropy-geometry conflict has explicit prior art. Twelve tests
pass. Next physical audit: `OBSERVER_REFERENCE_GATE.md`.

## Primary construction and distinction

[Cao, Carroll and Michalakis,1606.08444v3](https://arxiv.org/html/1606.08444)
defines redundancy-constrained (RC) states by an entropy cut formula:

    S(B) = (1/2) sum_(i in B,j outside B) I(A_i:A_j).

Read Sections II.2, III.1-III.2 and VI plus the start of Appendix A.
The tensor factors and special state class are inputs; dynamics and
Lorentz invariance remain open. Their redundancy is reconstructibility
of larger-region entropies from pairwise data, NOT many observers reading
the same classical variable. Coarse factors and approximate RC are allowed.
They do not claim that every classical record state is RC.

## Exact compatibility test (our calculation)

Let M>=3 sites each contain a record register R_i and another factor Q_i.
Consider the globally pure, perfectly recorded state

    |Psi> = sum_x sqrt(p_x) |x>_R1 ... |x>_RM |phi_x>_Q1...QM.

Every observer can read the same x locally. The geometric branches phi_x
are normalized pure states and need not be identical or orthogonal. For
every nonempty proper subset B, tracing its complement removes all
interbranch coherence; the retained record sectors are orthogonal. Hence

    S(B) = H(X) + sum_x p_x S_x(B),
    I(A_i:A_j) = H(X) + sum_x p_x I_x(Q_i:Q_j),  i != j.

Define D(B)=half the pairwise MI cut minus S(B). With m=|B|,

    D(B) = [m*(M-m)/2 - 1]*H(X) + sum_x p_x D_x(B).

Thus even if EACH conditional branch is exactly RC, globally broadcasting
one nontrivial classical label violates exact RC when M>=4. A bare
three-party GHZ state is an instructive exception: its cuts satisfy RC.
For M=4 an unbiased bit produces defect .5 bits for singleton cuts and
1 bit for balanced cuts. For M=6 the balanced defect is 3.5 bits.

This is not evidence against gravity or against the cited paper. It is
evidence against identifying public record redundancy with its geometric
RC condition. Ordinary shared classical information can add a dense
pairwise-correlation graph without creating physical spatial shortcuts.
The GHZ-versus-holographic-entropy distinction itself is familiar; we have
not established originality of this application or its conditional repair.

## Candidate repair and what would make it substantive

Conditioning on a physically readable record removes H(X). The averaged
conditional entropies satisfy the RC cut whenever every branch does.
But averaging conditional MI before metric reconstruction can mix distinct
branch geometries. Keep x-resolved data until after operational distances
have been checked. A public label is not automatically a sufficient
conditioning variable, particularly with overlapping, noisy or incompatible
records. Subtracting an arbitrarily chosen common-cause bit is not a
physical construction of spacetime.

For approximate RC, compare the explicit defect to the ALLOWED entropy
error and to the branch boundary term; exact failure alone is insufficient.
At growing M a single shared bit is counted O(M^2) times across balanced
cuts. Coarse-graining groups copies but does not remove their common label
unless it leaves at most three record-bearing groups in this ideal family.
Whether this overwhelms a physical background depends on its scaling.

## Executed and next

`public_record_cut.py` reuses existing density-matrix and entropy helpers.
Tests evaluate all cuts of ideal broadcasts, a pair-entangled RC background,
arbitrary complex branch states, and two distinct branch pairings. These
are exact small-state checks, not a claimed phase transition.

Verification: all four checks pass. Combined with the full Rabi and two
Hall control modules, 33 tests pass in 3.022s. The first run had an overly
strict exact-zero floating-point assertion (8.9e-16); it was corrected
to a 1e-12 tolerance. No mathematical identity changed. Full repository
suite was not rerun.

Next, before any new model:
1. Read the rest of the construction's Appendix A and its area-law entropy
   cone references; audit existing treatments of GHZ, common classical
   information and branch-resolved geometry.
2. Derive and test a noisy-record error bound, with an operational decoder
   and dimension-explicit tolerances. Determine whether the conflict is
   robust at the coarse scales the construction actually assumes.
3. Require branch-resolved geometry to match a unitary response observable.
   If conditioning merely redraws a known input graph, retain this as a
   compatibility constraint, not progress toward a common origin.

This reconnects the program to its original second arrow. No common
unitary transition, emergent G, universal scale or original priority has
been established. Do not convert a diagnostic into a replacement goal.
