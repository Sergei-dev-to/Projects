# What kind of public causal closure can be required?

Date: 2026-09-10. Fourth bounded framework probe. This supplies an elementary
definition control, not a novel theorem or an emergent-locality mechanism.

## The question

The program asks whether publicly recordable variables can also predict
physical response. Before testing that connection, specify whether the
proposed classical description is deterministic, stochastic, history
dependent, state restricted, or exact on the entire microscopic state space.
Those requirements are different. Two direct controls prevent the strongest
one from silently replacing the others.

## 1. Exact finite projective closure freezes the recorded variables

Let H act on a finite-dimensional Hilbert space, and let nonzero mutually
orthogonal projectors P_a sum to the identity. The proposed classical state
is p_a=Tr(P_a rho). Suppose its instantaneous dynamics closes linearly for
EVERY microscopic density matrix:

    d p_a/dt = sum_b K_ab p_b,
    d rho/dt = -i[H,rho],    hbar=1.

Equality for all rho implies

    i[H,P_a] = sum_b K_ab P_b.

But P_b [H,P_a] P_b=0 for every a,b. Multiplying the equality by P_b on
both sides gives K_ab P_b=0, so every K_ab=0 and [H,P_a]=0. The coarse
probabilities are therefore constant.

Equivalently, a continuously evolving unitary cannot act nontrivially by
automorphisms on a finite commutative algebra: its minimal projections
could only be permuted, and a continuous path cannot change that discrete
permutation. This conclusion concerns the coarse variables; H can still
generate nontrivial quantum dynamics inside their projector blocks.

This is a direct elementary special case of dynamical coarse-graining
compatibility. [Kabernik, Theorem 3](https://arxiv.org/html/1801.09770)
gives the general invariant-observable-space condition for the specified
unitary coarse-graining framework. No priority claim is made here.

The result is NOT a no-go for classical dynamics emerging from unitarity.
It assumes a fixed finite projective description, all initial quantum
states, and exact instantaneous closure. An infinite classical phase-space
limit can support continuous automorphisms. A specified prepared family,
finite time resolution, an open effective process, or a controlled
approximation has different hypotheses. Time-dependent observables also
need their own physical identification rather than a moving definition.

## 2. Single-time transition probabilities need not form a Markov process

Take H=X/2 and P_0=(I+Z)/2. The two states

    rho_plus=(I+Y)/2,   rho_minus=(I-Y)/2

have the same initial coarse probabilities (1/2,1/2). Nevertheless,

    p_0,plus(t)  = (1+sin t)/2,
    p_0,minus(t) = (1-sin t)/2.

Thus this population-only description does not predict later populations
for arbitrary initial quantum states.

Even restricting the initial state to be Z-diagonal gives only

    T(t) = [[cos(t/2)^2, sin(t/2)^2],
            [sin(t/2)^2, cos(t/2)^2]].

Every T(t) is a stochastic matrix, but T(t+s) is not generally T(t)T(s).
At t=s=pi/2, the product is complete mixing whereas T(pi) is a swap.
The coherent information omitted at an intermediate time affects the
later population. A repeated physical measurement/reset changes the
process; it does not establish closure of the original undisturbed one.

These are ordinary quantum controls, not unexplained anomalies. They do
not yet include physical redundant record formation.

## 3. Relation to the other probes

The collective-spin probe makes the opposite caution necessary: a quantum
source with a conserved QND observable can induce an EXACT classical
mixture of probe evolutions for the allowed probe-only interventions.
Its deterministic mean-field approximation can fail while the stochastic
description remains correct. Thus failure of one approximation is not
failure of classical causal sufficiency.

An intervention on the source that does not preserve the recorded algebra
can make previously irrelevant information observable. That is a distinct
test and requires including the operation, its physical resource cost and
its effect on the source/records in the allowed process family.

The general task of obtaining classical predictability, noise and retarded
equations from closed quantum dynamics is not new.
[Gell-Mann and Hartle](https://arxiv.org/html/gr-qc/9210010), especially
Secs. II, VI and VII, already analyze the interplay of decoherence,
coarse-graining, inertia, noise and causal response. Their distinguished
variables and microscopic structure are supplied; neither that fact nor
this elementary closure control derives spatial organization.

For our next candidate, admissibility must say:

- What microscopic preparations and physical interventions are allowed?
- Which finite-resolution observable statistics must be predicted?
- Are a classical distribution and its history allowed, or only a mean?
- What error and time window remain controlled as the system grows?
- Which restriction follows from the microscopic mechanism rather than
  excluding every experiment that could expose missing information?

This is a prerequisite to interpreting a mechanism, not a mechanism itself.

## Verification and decision

A direct NumPy/SciPy matrix-exponential check gave initial probabilities
(.5,.5), final probabilities (1,0) at t=pi/2 to floating-point precision,
and spectral norm 1 for T(pi)-T(pi/2)T(pi/2). The proof is analytic and
does not depend on this numerical control. No code file or suite was added.

Retain the two controls. Do not launch an algebra optimizer or claim a
finite-dimensional obstruction to emergent spacetime. In particular, an
exact invariant finite classical algebra is too restrictive a target for
nontrivial closed-system classical dynamics.
