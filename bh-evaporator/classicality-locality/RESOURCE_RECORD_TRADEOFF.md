# Resource-changing unitary: known tradeoff, not emergent organization

Status: reproduced known mechanism and recovery optimum. Not an original
common-origin result. This closes the candidate proposed at the end of
REGIONAL_RECOVERY_OBJECTIVE_GATE.md without interpreting entropy as geometry.

## Contract and independent calculation

Three qubits L,C,D start in |psi>_L tensor |Phi+>_CD. Set

    U = exp(i theta Z_L X_C Y_D), 0 <= theta <= pi/4,
    A = LC, B = D.

The logical identity is the initial qubit L. Recovery is deterministic,
from LC to one output qubit, without D, communication from D, or
postselection. The quantity optimized below is entanglement fidelity on a
maximally entangled input/reference pair, not coherent information.

This coupling genuinely changes the code projector, unlike the previous
logical-only mixing control. It supplies the fragment split, the pointer
basis, the interaction, and an initially entangled resource. No metric,
causal cone, regional net, or dynamical subsystem selection is obtained.
It is a benchmark for the proposed resource/record association, not a
candidate satisfying the program's full acceptance conditions.

Writing alpha=(cos(theta)+sin(theta))/sqrt(2),
beta=(cos(theta)-sin(theta))/sqrt(2), the exact isometry is

    |0> -> |0>(alpha|00>+beta|11>),
    |1> -> |1>(beta|00>+alpha|11>).

Thus p=alpha^2=(1+sin(2 theta))/2. For equally likely classical input
labels 0,1, either C or D has the commuting conditional density matrices
diag(p,1-p) and diag(1-p,p). Their trace distance, optimal binary error,
and classical mutual information are respectively

    d = sin(2 theta), e = (1-d)/2, I = 1-h2(p).

The conditional CD entanglement entropy is h2(p) bits for either input.
The source's reduced coherence is multiplied by t=cos(2 theta). Hence
d^2+t^2=1. Z measurements on C and D always agree, even when wrong about
L. Their errors are perfectly correlated. For 0<theta<pi/4 these are
separately readable imperfect records, not conditionally independent
fragments or a spectrum-broadcast structure. At theta=pi/4 they are
perfect records. At theta=0 they contain no source-label information.

For the pure source input |+>, tracing L instead gives

    rho_CD = (|00><00|+|11><11|
              +t|00><11|+t|11><00|)/2.

Its concurrence is t and its entanglement of formation is h2(p).
For the pure LCD state, measuring L in Z produces classical correlation
1-h2(p) with C. This saturates the established entanglement/classical-
correlation complementarity, rather than providing an unexplained new
resource law. Conditional pure-state entanglement and unconditional
entanglement of formation coincide here; they are not generally identical.

## Exact deterministic recovery

After discarding D, the channel is flagged in C:

    N_A(rho) = sum_i K_i rho K_i^dagger tensor |i><i|_C,
    K_0=diag(alpha,beta), K_1=diag(beta,alpha).

Any CPTP decoder on this block-diagonal input induces two conditional
CPTP maps on L. If R_ik are their Kraus operators, its fidelity is

    F_e = (1/4) sum_ik |Tr(R_ik K_i)|^2.

For K=diag(alpha,beta), Cauchy-Schwarz and trace preservation imply

    sum_k |alpha (R_k)_00 + beta (R_k)_11|^2
       <= (alpha sqrt(sum_k |(R_k)_00|^2)
           + beta sqrt(sum_k |(R_k)_11|^2))^2
       <= (alpha+beta)^2.

Applying this to both flags gives

    max_{CPTP LC -> qubit} F_e = (1+t)/2 = cos(theta)^2.

The identity conditional maps attain it. The bound includes decoders
that process C coherently: their restriction to the two diagonal input
blocks is still a pair of CPTP maps. No claim covers access to D or
postselected recovery. Full LCD access permits exact unitary reversal.

This is a direct special case of established optimal classical-feedback
recovery, not an original recovery theorem.

For comparison, with a maximally entangled logical reference:

    I_c(R:LC) = h2(p),
    I_c(R:L) after discarding C = 1-h2(sin(theta)^2).

Data processing bounds the optimal qubit-output coherent information
between the second quantity and the first. Its exact finite-theta
optimization is NOT established here. Therefore no optimized proto-area
is calculated. The solved fidelity objective cannot be silently used as
the optimizer of another objective.

## Primary-source match

- [Koashi and Winter, Theorem 1](https://arxiv.org/html/quant-ph/0310037):
  pure-tripartite entanglement of formation plus optimized one-way
  classical correlation equals marginal entropy. The three-qubit identity
  above is an instance. Read Section II definitions and theorem/proof
  setup; do not conflate its single-copy and regularized versions.
- [Wootters, Eqs. 9-10](https://arxiv.org/html/quant-ph/9709029):
  the two-qubit concurrence formula supplies the stated mixed-resource
  entanglement of formation. Read definitions through these equations,
  not the entire decomposition proof.
- [Gregoratti and Werner, Proposition 4](https://arxiv.org/html/quant-ph/0403092):
  fixed-instrument optimal channel fidelity is the sum of squared traces
  of Kraus absolute values divided by dimension squared, attained by
  polar-decomposition corrections. Read Section IV.1 including its proof.
  Our positive diagonal Kraus operators need no correction.
- [Englert, PRL 77, 2154](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.77.2154):
  the distinguishability/coherence relation belongs to established
  which-way/interference duality. Abstract-level source check only here.

The source-specific proto-area issue remains as documented in
REGIONAL_RECOVERY_OBJECTIVE_GATE.md. This model does not disprove that
framework's results. It shows that matching records to resource-entropy
change in one small example would not, by itself, distinguish the
aspiration from known measurement physics.

## Disposition

Retire this as an original common-emergence candidate. Keep the exact
benchmark to prevent a later entropy/record match being misidentified as
a new mechanism. Do not pursue its unsolved coherent-information
optimizer unless a separate physical organization variable makes the
answer relevant. Next examine what algebraic net reconstruction actually
assumes about regions and dynamics before proposing another code model.

Six tests independently check the exponential, changed code projector,
flagged channel on random inputs, correlated record errors, entropies,
Choi coherent information, and fidelity attainment. Random CPTP checks
are sanity checks, not the proof of the optimum.

## Follow-through: regional nets

Read [Faulkner 2008.04810v2](https://arxiv.org/html/2008.04810): Sections
1-2, Section 3 definitions, Section 6 including proofs, Section 7 opening
assumptions, and Section 8 Theorem 9 with proof. The boundary net and its
index order are inputs. Theorem 5 transfers nesting to recovered algebras;
Theorems 6-7 provide consistent conditional expectations under standard
complementary recovery. This is not selection of boundary regions from
unstructured quantum dynamics. Theorem 9's overlapping-region additivity
uses a cyclic vector for the overlap. The paper explicitly identifies
exact recovery as too restrictive for holographic additivity violations.
The rest of Section 7 and the full recovery appendix remain unread.

An independent possible connection to examine, not yet a research result:
two commuting projective record observables have a disagreement projector
Q. For a pure global state, ||Q psi||^2 is the disagreement probability.
Thus near-agreement makes one nonzero operator almost annihilate the
state. Exact agreement with Q nonzero prevents that state from being
separating for an algebra containing Q. This elementary observation alone
is not novel, and agreement alone does not imply information about a
source: our Bell resource has perfect outcome agreement even at theta=0,
when it contains no source-label information.

Next decide whether a genuine source-record assumption gives any stronger
constraint on approximate compatibility across overlapping reconstructed
regions than ordinary state-conditioning bounds. Keep three distinctions:
state-specific versus uniform code error; boundary versus reconstructed
regions; agreement versus source information. Abort this lead if it merely
reproduces poor conditioning of nearly rank-deficient states. No claim
that failure of exact additivity proves emergent spacetime is admissible.

## Decision on the proposed gluing connection

The existing isometry already settles its immediate diagnostic. For every
theta, including theta=0 with no source information, the nonzero operator

    Q = I_L tensor (|01><01|+|10><10|)_CD

annihilates the entire code: Q V_theta=0. Therefore no encoded vector is
separating for the CD algebra. This failure remains unchanged while the
source information in each receiver grows from zero to one bit. It is
stronger than a small eigenvalue in a particular state, but it still does
not diagnose informative publicness. In the overlapping regions LC and LD,
the join of the complementary algebras is precisely the CD algebra; this
is the relevant location of the separating-vector assumption. We do not
claim all the other standard-recovery assumptions hold in this finite code.

For encoded logical |+> and |->, either LC or LD has trace distance
t=cos(2 theta), whereas their union LCD distinguishes them perfectly.
Thus source information does control *phase access* here, through the
already established identity t^2+d^2=1. It has not supplied a stronger
net-consistency law or a geometry. At theta=pi/4 this is just the familiar
repetition/GHZ encoding: Z is readable in each fragment, X needs their
union. Neither the algebraic nonadditivity nor the phase-access tradeoff
is a new mechanism.

Two additional tests verify Q V=0 uniformly and the phase distances by
direct partial traces. Retire the proposed agreement/separating-state
route; do not build a new small-eigenvalue simulator for it. This does not
rule out more structured dynamical relations between records and nets.
