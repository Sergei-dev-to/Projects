# Joint information versus recovery of specified regions

## Decision

Before using a recovery-based matter/geometry split to study public
records, specify which logical observable algebra belongs to each region.
Joint coherent information cannot fix that identification. This remains
true arbitrarily close to the identity, not only for a large scrambling
unitary. We give an exact small control and an operational lower bound.

The control is a criterion audit, not a model of emergent geometry. Its
code subspace does not even change. That is essential to its interpretation:
the issue is a logical-region identification, not a physical area response.

## Source and reading scope

Read [Cao et al., 2603.13475v2](https://arxiv.org/html/2603.13475v2),
Sections 1-4.1, the opening pure-state results, and targeted Appendix A.4
definitions. Equations (10)-(11) optimize the coherent information of the
joint recovered output. Definition 3.2 subtracts a recovered marginal
entropy from boundary entropy to define proto-area. The text explicitly
qualifies the connection to geometric area and gravitational constraints.
Its general encodings and fragments are supplied, not dynamically selected.
The full perturbative and magic derivations have not been audited here.

Our control below tests use of this objective to certify recovery of a
fixed logical bipartition. It does not contradict the formula for joint
coherent information, invalidate the paper's averaged proto-area results,
or show an ambiguity in every optimized proto-area. An interpretation that
allows a changed logical identification must be distinguished from one
that promises recovery of the original regional variables.

## Hypothesis, variables and control

Candidate implication to test: a maximal joint recovery score guarantees
that the prescribed regional logical information has been recovered by
local decoders. If true, that score could help anchor public record labels
to a matter/geometry decomposition. If false, a separate identification
condition is required before a claimed connection to causal organization.

There is no dynamical spacetime here. The only dynamical operation is a
unitary mixing two initially specified logical regions. The independently
measurable controls are regional reference correlations, faithful recovery
of the fixed input, and signalling of the inverse channel. Records themselves
are not simulated in this test. No new universal or gravitational scale
can be inferred.

## Exact example

Use two logical qubits a,b and physical outputs A1,B1. Let

    U_theta = exp(i theta X_a tensor X_b)
            = cos(theta) I + i sin(theta) X tensor X.

An optional fixed Bell pair on A2,B2 supplies a nonzero entangled resource.
The encoding and physical regions are

    V_theta |psi> = U_theta |psi>_(A1 B1) tensor |Phi+>_(A2 B2),
    A=A1 A2, B=B1 B2.

Identity local recovery followed by discarding A2,B2 yields the unitary
logical-to-output channel U_theta. With a normalized maximally entangled
reference for both logical qubits, its joint Choi state is pure and its
output marginal is I_4/4. Thus, in bits,

    I_c(reference-ab -> output-A1B1) = 2

for every theta. This is the absolute maximum allowed by the output
dimension, so identity recovery is a global-score optimizer.

But U_theta is not the identity channel. On input |00> it creates
cos(theta)|00>+i sin(theta)|11>, whose A1 entropy is
h_2(sin^2(theta)), not zero. The fixed-identity entanglement fidelity is

    F_e = |Tr U_theta/4|^2 = cos^2(theta).

If the other logical input is maximally mixed, the regional channel is

    N_a(rho) = cos^2(theta) rho + sin^2(theta) X rho X.

Consequently the regional coherent information, retaining reference-a
but tracing out B1 and reference-b, is

    I_c(reference-a -> A1) = 1 - h_2(sin^2(theta)).

These are separate tasks. A joint unitary preserves all quantum information
while moving it away from the prescribed regional access.

## No local decoder can undo the mixing exactly

Any pair of local decoders with a fixed shared entangled resource, local
ancillas and discarded outputs defines a nonsignalling channel T on A1,B1
before composition with U_theta. Exact recovery of all original inputs
would require T=U_theta^dagger, which is signalling for generic theta.

There is a quantitative bound. Feed U_theta^dagger either of the product
states |0>_A1|+>_B1 or |0>_A1|->_B1. The A1 outputs have trace distance

    D_A = |sin(2 theta)|.

For a nonsignalling T, its A1 marginal is the same for these two inputs.
The triangle inequality therefore gives

    (1/2)||T-U_theta^dagger||_diamond >= |sin(2 theta)|/2.

Diamond norm invariance under unitary precomposition then implies

    (1/2)||T composed with U_theta - identity||_diamond
        >= |sin(2 theta)|/2.

The bound permits arbitrary local decoding resources and is not a claim
that it is tight. Its content is that a maximal joint score supplies no
certificate of exact region-preserving recovery. For small theta the
lower bound is order theta, while the joint-score deficit is identically
zero. There is no contradiction with continuity or ordinary approximate
error correction: the actual recovery error still tends to zero.

| theta | joint I_c | regional I_c | identity F_e | local error lower bound |
| ---: | ---: | ---: | ---: | ---: |
| .01 | 2 | .998527 | .999900 | .009999 |
| .1 | 2 | .919428 | .990033 | .099335 |
| .3 | 2 | .572498 | .912668 | .282321 |
| pi/4 | 2 | 0 | .5 | .5 |

The last row is a limiting illustration, not a small-perturbation example.
`python regional_recovery_gate.py` prints values at greater precision.

## The logical relabeling qualification matters

For the Bell-resource construction,

    V_theta V_theta^dagger = V_0 V_0^dagger.

The physical code subspace is unchanged. One can obtain exact subsystem
recovery by redefining the logical factors using U_theta. In that sense
the same subspace remains a perfectly good exact code. But that redefines
which observables constitute the input region a. For example, with the
original identification,

    U_theta (Z tensor I) U_theta^dagger
       = cos(2 theta) Z tensor I + sin(2 theta) Y tensor X.

This distinction is the point of the control, not a loophole to hide.
If a common-origin proposal must determine physically privileged regional
algebras, it cannot count their redefinition as their recovery without an
additional argument. Conversely, a theory intentionally defined only up
to such logical reidentifications is not contradicted by this example.

The proto-area computed with the displayed maximizing decoder is exactly
one bit for every logical input: S(A1 A2)-S(A1)=S(A2)=1. Its constancy is
appropriate for this unchanged resource and code subspace. We do not call
the altered regional matter entropy gravitational backreaction.

## Priority and next action

Unitary invariance of coherent information, the need to track input/output
identifications, and nonsignalling constraints are established facts.
No original general theorem is claimed. The specific finite-error control
is new to this workspace; a targeted priority review remains necessary.

This does not justify replacing the full objective by a recovery-metric
project. It establishes an acceptance condition for the next physical
comparison: declare fixed logical reference observables or explain how
their physical identity is dynamically selected. Then use a deformation
that actually changes the physical code subspace/resource, and compute
both recoverable records and a separately justified organization variable.

The suggested controlled resource-entangling unitary has not yet been
evaluated with the source's globally optimized decoder. Do not substitute
an arbitrary decoder's entropy for the optimized proto-area. Before that
calculation, finish the source's recovery lemma and compare with local
information-disturbance results. The original emergence goal remains open.

Verification: six focused tests, including an independent matrix
exponential, Choi partial traces, inverse signalling witness, unchanged
code projector, transformed logical observable, and random-state resource
entropy check. No source contact or external dissemination occurred.

Reading follow-through: Appendix A.3 was read through Eq. (132). Its
recovery comparison is perturbative and regulated. It is not, without
further work, an exact finite-perturbation global optimization certificate.

Next candidate to analyze, not yet implemented: a logical qubit L and
Bell resource on C,D with W=Z_L tensor X_C tensor Y_D, A=LC and B=D.
Unlike the matter-only rotation above, this interaction changes the
conditional resource's Schmidt coefficients. It gives a finite model
in which to compare exported records and resource change, with no claim
that either establishes a metric. Prove or bound the specified recovery
objective before attaching an optimized proto-area to it. The needed
independent organization variable remains an open acceptance condition.

Final full-suite verification: 525 tests pass in 41.266s. No live sessions.
