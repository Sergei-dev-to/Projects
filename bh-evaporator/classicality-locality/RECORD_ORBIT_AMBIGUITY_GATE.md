# Identical Public Records, Different Intervention Structure

Date: 2026-09-06. Status: exact small countercontrol. No originality claim.

## Why This Test

The preceding spectral gate rules out substantial late-time records for
some states, but does not answer whether actual records select a spatial
subdivision. This example holds H and the initial state fixed. It varies
candidate tensor-factor algebras, preserving record formation, redundant
readability, and repeated record-reading statistics. The algebras disagree
on which interventions are local, and on propagation between those factors.

This is not two physically different Hamiltonians presented as one model.
The two displayed Hamiltonian matrices are coordinate representations of
the same operator in the two proposed factorizations. The tests also hold
the original Hamiltonian matrix fixed and transform the observables and
interventions instead, with the same result.

## Construction

Take a binary source and n environment qubits. Write

    H = P0 tensor H0 + P1 tensor H1,
    H0 = sum_j omega_j |1><1|_j,
    H1 = g sum_j X_j,
    |ready> = |+>_S tensor |0...0>_E.

The source-zero environment remains vacuum; the source-one branch rotates
as a product. For every fragment,

    D_j(t) = |sin(gt)|,
    |source coherence factor| = |cos(gt)|^n.

At gt=pi/2, each fragment perfectly records the same source bit. This is a
known central-spin recording mechanism, not a newly proposed one. The
records recur and are not permanent. The countercontrol concerns finite
record intervals and the complete repeating reading process, not a
thermodynamic stable-memory phase.

Let V be any environment unitary fixing the vacuum. Define

    W = P0 tensor V + P1 tensor I.

It fixes the ready state and every state on the unperturbed orbit. The
alternative factor algebras are A'_j = W^dagger A_j W, with the source
pointer P_s unchanged. In their coordinates

    H' = W H W^dagger
       = P0 tensor (V H0 V^dagger) + P1 tensor H1.

For all t, exp(-i H' t)|ready> = exp(-i H t)|ready>. Every reduced-state
record diagnostic is therefore identical in the two descriptions.

## Repeated Reading Does Not Resolve It

The subspace

    K = span{|0>_S |0...0>_E} direct-sum (|1>_S tensor H_E)

is invariant under H and under computational-basis record projectors.
W is the identity on K. Each possible sequence of record projectors and
Hamiltonian evolution maps the ready state into K. Thus the original and
transformed record-reading instruments have identical history amplitudes
for every outcome sequence, not merely equal single-time marginals.

Unitary copies of these diagonal record values into fresh registers obey
the same argument after tensoring W with the register identity. This is a
statement about those explicitly defined readers, not all interventions or
all possible observer implementations.

## A Measurable Difference

For n=2, choose omega_1=1, omega_2=2. Let V rotate the one-excitation
subspace spanned by |10>,|01> through angle theta while fixing |00>,|11>.
In the source-zero branch, prepare a sender bit by applying its candidate
local X. Read the receiver's candidate local number operator after time t.
The change in receiver probability is

    original factors:     0,
    alternative factors:  sin^2(2 theta) sin^2(t/2).

At theta=pi/4 and t=pi, the alternative transfer probability is 1.
The source-zero branch can be obtained by a source-pointer reading from
the same initial superposition, so no replacement initial preparation is
needed beyond the stated intervention protocol.

The alternative sender operation is W^dagger X_sender W in the original
coordinates. It is generally nonlocal there, but local in the candidate
alternative factors. The same applies to the receiver. There is no
contradictory prediction for the SAME specified physical intervention.
There is ambiguity in identifying physical interventions from the public
record data alone.

This change is not W commuting with H: its commutator norm is nonzero.
Nor is it just a product basis rotation of the environment: the source-zero
Hamiltonian originally has no environment interaction, whereas the
alternative has Hilbert-Schmidt interaction norm 1/sqrt(2). Product basis
rotations and factor permutations cannot create that interaction.
The comparison keeps the identified source pointer fixed.

For larger n, V can mix the one-excitation sector by an arbitrary n by n
unitary, producing a dense matrix V_1 diag(omega_j) V_1^dagger for
conditional excitation propagation. No spatial metric or relativistic
causal cone is implied by this transfer matrix.

## What the Countercontrol Changes

The proposed implication

    fixed H + fixed ready state + redundant readable histories
      => unique intervention locality

fails without additional conditions. In this example, the unconstrained
operations act outside the subspace reached by ordinary record readings.
Repeated passive verification does not explore that freedom.

The construction does not say subsystem choice is experimentally
undecidable. Deliberate interventions distinguish the choices once their
physical realization is specified. It also does not refute conditional
uniqueness under a locality or complexity requirement: those would be
additional assumptions, which the alternative representation may violate.

There is a direct relation to the original aspiration: a public classical
description can omit quantum operational structure needed to determine
propagation. Consequently a common mechanism for records and geometry must
also constrain operational capabilities, not only produce more copies.
This is a missing requirement, not proof that such a mechanism exists.

## Prior Art and Remaining Audit

[Kumar's 2023 thesis](https://scholarship.claremont.edu/pitzer_theses/187/)
already tests the dependence of Darwinist redundancy on tensor structure.
Its abstract describes scrambling away redundancy. Our control instead
preserves the recording process, so a random-TPS degradation test would
not find this ambiguity. The full thesis has not been re-audited here.

[Stoica, 2401.01793](https://arxiv.org/html/2401.01793) uses
Hamiltonian-preserving unitary symmetries in a subsystem-uniqueness
argument. The W used here does not preserve H by conjugation, and fixes
the actual record-accessible subspace instead. This distinction is not a
claim to have resolved the larger debate about equivalence classes.

[Chiribella, 1804.01943](https://arxiv.org/html/1804.01943) constructs
subsystems from sets of operations. Therefore adding operational structure
to subsystem definitions is already established, not an original proposal.
The general difference between observational and interventional
identification is also not new. A full comparison with operational-locality
and system-identification results remains necessary before judging the
specific record-preserving construction's priority.

## Verification and Next Decision

`record_orbit_ambiguity.py` generates the JSON. Six focused tests check
the full sampled state orbit, transformed algebras in original coordinates,
all outcomes of three successive record readings, the exact transfer
formula, the same-Hamiltonian intervention implementation, and the
nonzero conditional interaction invariant.

Next: read Chiribella's construction and the related operational-locality
work. Determine whether requiring self-contained, publicly recorded
interventions supplies a noncircular physical restriction, or simply
assumes the local operation algebra whose origin we meant to explain.
Do not count a definition of subsystems from supplied operations as the
emergence of spacetime. Do not start an intervention optimizer before this
logical and literature boundary is established.

## Fixed-Controller Closure

The operational literature separates knowledge from available actions.
[Chiribella, Sections 2.1-2.5](https://arxiv.org/html/1804.01943) starts from
an agent's action set and constructs subsystems using commutants and
equivalence classes. It does not select physical action sets or derive
a propagation speed. [Kraemer and del Rio, Sections 4.1-4.3 and Appendix C](https://arxiv.org/html/1701.03280)
relate secrecy to signalling under time evolution and discuss approximate,
time-limited agents. Their possible signalling-time distance still needs
a choice of agents and dynamics. These are prior operational approaches,
not a missing novel proposal to add actions to our model.

`fixed_controller_check` now includes a quantum setting register and a
unitary setting copy. It is a staged circuit, NOT an autonomous clock.
In the source-zero branch, theta=pi/4 and duration=pi give:

| Experiment | Conditional receiver probability |
| --- | --- |
| Original physical sender and receiver | 0 |
| Same entire hardware in transformed coordinates | 0 |
| Replaced hardware declared local in alternate factors | 1 |
| Original controller with alternate receiver | 1/2 |

The setting copy agrees exactly and full-hardware covariance holds to
floating-point tolerance. Two additional tests check general angles and
times. Publicly recording a setting does not determine which physical
coupling its label denotes. Once that coupling is supplied, predictions
are unambiguous. Retire further controller elaboration unless a new
physical selection principle is proposed: enlarging this staged circuit
would not by itself derive operational locality.
