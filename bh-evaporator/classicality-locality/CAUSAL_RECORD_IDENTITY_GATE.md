# Causal organization: representation and record-identity gates

## Decision

Pause further fixed-background inflation detector refinements. They are
useful application diagnostics, but do not address the missing emergence
of causal organization. This turn instead tested proposed bridges from
histories/records to causal order against explicit ordinary quantum controls.

Outcome: a representation problem in one recent bridge, and a verified
counterexample to the unrestricted claim that redundant classical records
select a definite operational causal order. Neither is a no-go for a common
physical origin of classicality and spacetime. Neither is a new mechanism.

## 1. A history operator is not a process matrix by unitary permutation

Target: [Anastopoulos and Savvidou, 2608.16694v1](https://arxiv.org/html/2608.16694),
sections 2.2.4, 3.2-3.4, 4.1-4.4 and 5. We read these sections, not every
reference. Equation 43 identifies a process matrix with B X B^dagger,
where X is the tracial ILS history operator and B is a unitary permutation
of tensor factors. This literal identification fails a canonical control.
The paper distinguishes intervention order from event order and assumes
temporal supports; it does not derive a spacetime metric from records.

Our independent one-time calculation uses rho=I/2 and arbitrary projectors:

    d(P,Q)=Tr(P rho Q)=Tr(PQ)/2.

This is strongly positive: for any projectors P_j and complex coefficients,
the associated quadratic form is the squared Hilbert-Schmidt norm of a
linear combination of P_j, divided by two. Its unique bilinear tracial
representative on H tensor H is

    X=SWAP/2,  d(P,Q)=Tr[X(P tensor Q)].

X has eigenvalues (-1/2,1/2,1/2,1/2). No unitary conjugation makes it positive.
Strong positivity of the decoherence-functional Gram matrix is NOT
positivity of this different operator X. For a two-time history A tensor B,
let C(A tensor B)=BA. The tracial representative of

    d(P tensor Q,R tensor S)=Tr(QP rho RS)

is generally not even Hermitian. At rho=I/2, our explicit 16x16 construction
has ||X-X^dagger||_F=sqrt(6), and Tr X=1. A unitary permutation cannot
remove that non-Hermiticity. The distinction is already intrinsic to the
[ILS representation theorem](https://arxiv.org/abs/gr-qc/9406015);
this audit is an application, not a new theorem. We located the original
theorem but its HTML retrieval failed; the target paper states its conditions.

The proper fixed-order two-laboratory process is instead, in a specified
Choi convention,

    W=rho_AI tensor |I><I|_(AO,BI) tensor I_BO;
    p(A,B)=Tr[W(J_A^T tensor J_B^T)],

where |I>=sum_i |ii> is unnormalized and J uses input-first vectorization.
W is positive, has trace 4 for qubit laboratories, and returns
Tr[B(A(rho))]. Tested with complex operations and nonunital channels.
These positivity and instrument-normalization requirements are standard in
[Oreshkov, Costa, Brukner, 1105.4464](https://arxiv.org/html/1105.4464).

Scope of criticism: Eq. 43 as written needs a different index map and
normalization/operational restrictions. This does not disprove the existence
of histories/process correspondences, nor invalidate every other part of
the paper. A repair cannot be a unitary tensor-factor permutation alone.
No contact with authors or external dissemination has occurred.

Artifacts: history_process_gate.py, four tests, and result JSON. We did not
count a search result or a theorem name as a substitute for this calculation.

## 2. A classical noncausal process survives outcome broadcasting

The following process and unitary extension are known, not new. Primary
background: [Baumeler and Wolf, 1507.01714](https://arxiv.org/abs/1507.01714)
and [Wechs, Branciard, Oreshkov, 2201.11832v3](https://arxiv.org/html/2201.11832v3).
For the latter we read the process definitions, classical construction and
Supplementary Note 4, plus targeted discussion in Note 6. Its temporal
realization and classical interpretation are prior work. We have not
independently reproduced its general tripartite realization theorem.

Let the three laboratory outputs be o=(a,b,c), and set their inputs to

    w(o)=((1-b)c, (1-c)a, (1-a)b).

For all 4^3=64 deterministic local maps input_j -> output_j, there is
exactly one self-consistent assignment. We verified this exhaustively.
Introduce three past bits p and three future bits f. The environment
extension is the permutation

    U_env: |p,o> -> |w(o) xor p, f=o>.

After arbitrary local unitaries, with local ancillas allowed, the resulting
past-to-future amplitude is the product of local matrix elements

    V[(o,b_anc),(p,a_anc)]
      = product_j U_j[(o_j,b_j),(w_j(o) xor p_j,a_j)].

We independently tested V's unitarity with both trivial and qubit ancillas.
There is also a direct all-ancilla argument. For any o!=o', there exists a
j with o_j!=o'_j but w_j(o)=w_j(o'). Summing over p_j and its incoming
ancilla then makes the two local rows orthogonal. If o=o' but outgoing
ancillas differ, ordinary local row orthogonality suffices. Row norms are
one. The required discrete condition was checked on every pair of outputs.

Take each local operation to be SWAP between its input and a freely chosen
setting bit x_j. With p=000, the outputs sent into the environment are x,
and the recorded laboratory outcomes are r=w(x). All these values are
definite computational-basis values; copying r into fresh future registers
by CNOT is unitary and leaves the statistics unchanged. Each register can
distinguish its outcome bit perfectly. Any finite number of copies is
possible with additional blank registers, with no claim of free resources.

For uniform independent settings, define the game: all three parties must
report r=w(x). This process wins with probability 1. Any causal strategy,
including adaptive order, wins with probability at most 3/4: some party
must act first without the other settings, and its required bit is zero
with probability 3/4. A first guess of zero is optimal. The bound is tight:
A first guesses zero; if x_A=0 put B second (its required bit is known
zero), otherwise put C second; the last party knows the earlier settings.

Thus arbitrary outcome redundancy does not enforce causal correlations.
This is a straightforward record extension of established prior physics,
not a discovery of classical noncausality, actual time travel, or a
counterexample to ordinary background spacetime causality.

## 3. Persistent intermediate records: the hoped-for repair also fails

The temporal implementation matters. We specialized the published circuit's
operations to SWAP laboratories, obtaining a completely classical permutation
circuit, and checked all 64 assignments of past bits and settings against
the independently constructed V above. The final outputs agree exactly.

For p=000, the temporal description first applies Charlie's SWAP, producing
the initial ancillary outcome r_C^early=0. It then chooses the order of A,B
using x_C, and finally performs a conditional correction to Charlie's
ancillary output. The correction flips it precisely when (1-x_A)x_B=1.
That condition occurs in two of the eight equally likely settings.

Place fresh CNOT recorders on every intermediate computational-basis value.
Such copying changes no classical value used later in the circuit. Old
records need not be erased when the original bit changes: they persist as
records of its earlier value. Consequently:

    final-report game success                 = 1;
    first-record game success                 = 3/4;
    early/final Charlie-record disagreement   = 1/4.

All three statements remain true with arbitrarily many persistent copies.
There is no conflict between quantum no-cloning and copying these orthogonal
alternatives. For mixed classical inputs the copying is nondisturbing on
the original computational distribution; for a purified input it can change
coherence, but not these probabilities in a permutation circuit.

This rejects the tempting next hypothesis that public recording necessarily
decoheres away the noncausal correlations in this example. The issue is
which variable constitutes one event. Charlie's final time-delocalized
outcome is not always his first time-local recorded value. These are not
contradictory facts: they describe different variables or different times.
It would be incorrect to call their disagreement a failure of objectivity.

For this temporal implementation, the generic bounded-score inequality

    success(final) <= success(first) + Pr(any reported value revised)

is saturated. This is the elementary coupling bound, not a new universal
relation between record redundancy and causal order. The value 1/4 is a
property of this binary game, NOT a universal emergence constant.

Artifacts: noncausal_record_control.py, seven tests, result JSON. The
classical record arrays implement copy values; CNOT reversibility and
preservation of the distribution follow analytically. No spatial detector,
energetic restriction, or autonomous Hamiltonian is claimed here.

## 4. Consequence for the original program

The unrestricted arrow "redundantly public classical variables -> definite
causal order" is not supplied by these notions alone. This control is
stronger than merely observing that a density matrix can be diagonal:
it includes local unitary dilation, arbitrary future outcome copies, and
persistent records along an explicit temporal implementation. Nevertheless,
the process's time-delocalized variables retain their noncausal correlation.

The remaining possible mechanism must select physically privileged
subsystem/event algebras, not just amplify values on algebras supplied by us.
This is not a positive result for that mechanism. Selecting a fixed temporal
ordering by definition would assume the sought conclusion. Neither the
current controls nor the past scattering/inflation applications solve it.

Next evidence gate: read Adil et al.'s current
[Search for classical subsystems in quantum worlds](https://arxiv.org/abs/2403.10895)
against [Cotler, Penington, Ranard's locality-from-spectrum work](https://arxiv.org/abs/1702.06142).
We located these papers and current publication information, not yet read
their full relevant derivations in this turn. Ask whether redundant records
over a dynamical time interval constrain subsystem ambiguities left by
pointer-state robustness, without assuming spatial locality or choosing
the initial state after the factorization. Search prior work before coding.
Reject a mere scrambling/relabeling experiment: that has already been done.
