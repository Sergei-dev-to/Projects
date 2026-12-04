# Joint singlet dynamics and information beyond quadratic source data

Date: 2026-09-07. Status: exact finite-cutoff unitary benchmark, numerical
cutoff comparisons and independent short-time moment check. No novelty
claim, no demonstrated classicality or spacetime transition.

UPDATE: `MATRIX_SOURCE_RESPONSE_RESULT.md` completes the bounded follow-up.
The radius delay is kinematic; the noncommutativity invariant changes at
the same order as the receiver signal. The actual quadratic coupling
operators already have different second moments. Do not promote the
matched-source result as fixed geometry with distinct public records.
The response result's next action supersedes the proposal near the end.

## What changed from earlier local work

`MATRIX_INVARIANT_READOUT.md` calculated conditional fixed-source information.
`MATRIX_MOVING_BACKGROUND.md` and `matrix_quantum_radius.py` evolved a
declared radial completion, explicitly not the full gauge-reduced matrix
Hamiltonian. This benchmark instead evolves both full SU(2) matrix vectors
with the original gauge constraint retained. The source is quantum and the
two preparations undergo the SAME linear unitary evolution.

The primary starting point is [Rinaldi et al., 2108.02942v1](https://arxiv.org/html/2108.02942),
Sections II.1 and III.1-III.3.1, now read. Their orthonormal generators
sigma_a/sqrt(2) give, for two matrices and m=hbar=1,

    H = (p_x^2 + p_y^2 + x^2 + y^2)/2 + g^2 |x cross y|^2.

This is a known bosonic model, not BFSS with its fermions removed while
retaining all gravitational predictions. The paper studies componentwise
truncation and its gauge violations. Here the cutoff is on TOTAL oscillator
occupation, which commutes with simultaneous rotations. The full quartic
polynomial is projected after multiplication, not formed from prematurely
projected coordinates. The computational basis retains nonsinglets, but
both inputs are exact singlets and the projected Hamiltonian preserves them.

Implementation: `matrix_joint_singlet.py`. Direct commutator tests, nested
projection checks, vacuum moments, and state Gauss norms verify this finite
model. These are not a proof of continuum convergence.

## Physical receiver and baseline

The receiver is matrix Y, with no reference to an X eigenframe. An extended
tensor-space partial trace constructs its density matrix for evaluating
Y-only observables. Global singlet invariance makes this reduced matrix
rotation invariant. The equal-prior Helstrom measurement distinguishing the
two receiver states can therefore also be chosen rotation invariant.
This does not assert factorization of the physical gauge-singlet Hilbert
space into unconstrained matrix components.

We separately evaluate the directly specified invariant receiver number
N_Y, whose spectral projectors are unaffected by the total cutoff on their
retained support. Its error bounds the optimized receiver error from above.
Tr(P_Y^2) is also tracked, but no claim is made that its full distribution
has been reconstructed from its mean.

First compare the X vacuum with its normalized two-quantum radial singlet,
both tensor the SAME Y vacuum. At g=0.3 and t=0.5:

| Total cutoff | Optimal Y error | N_Y error |
| --- | --- | --- |
| 6 | 0.46647631 | 0.48962918 |
| 8 | 0.46679582 | 0.48949108 |
| 10 | 0.46681527 | 0.48947033 |
| 12 | 0.46682491 | 0.48947355 |
| 14 | 0.46682404 | 0.48947330 |

The free g=0 control has error 1/2 exactly. Interacting norm and energy
errors are below 4e-13 in these runs; squared Gauss norms are below 7e-29.
The last-cutoff agreement is numerical evidence, not a rigorous error bound.
This signal alone is unsurprising: the source inputs differ in energy and
size. It is a baseline, not an interesting mechanism by itself.

## Matched quadratic data control

Let |n>_r denote the normalized SO(3)-singlet oscillator state with TOTAL
occupation 2n. The two source alternatives are

    |A> = |1>_r,
    |B> = (|0>_r + |2>_r)/sqrt(2).

They are orthogonal physical states. Initially both have zero vector means,
identical isotropic position and momentum covariances, zero symmetrized
position-momentum covariance, and

    <x^2> = <p_x^2> = 7/2,
    <H> = 5 + (7/2) g^2.

The initial Y state remains the same vacuum. Thus neither initial total
energy nor quadratic source data distinguishes the preparations. However,

    <(x^2)^2>_A = 75/4,
    <(x^2)^2>_B = 99/4 + sqrt(15/2).

At g=0.3, t=0.2 the calculated readout errors are:

| Total cutoff | Optimal Y error | N_Y error |
| --- | --- | --- |
| 8 | 0.49785080 | 0.49877384 |
| 10 | 0.49792020 | 0.49878231 |
| 12 | 0.49794019 | 0.49878238 |
| 14 | 0.49794002 | 0.49878241 |

At cutoff14 the receiver momentum means are 1.54755570 and 1.55773154.
The source radius means are 3.47543796 and 3.47550610: their INITIAL
quadratic equality does not remain exact throughout the evolution.
The maximum edge-shell probability is 2.20e-6. Norm/energy errors are
below 3e-14; squared Gauss norm below 6e-30. These internal diagnostics
do not bound cutoff errors in the readout by themselves.

A longer t=0.5 run gives optimal errors 0.49181671 and 0.49189184 at
cutoffs12 and14, respectively. That is a noticeably less converged case;
do not quote its many digits or treat it as a controlled long-time result.

## Independent analytic explanation

At the initial time the receiver force is -K(x)y, with

    K(x) = I + 2 g^2 (x^2 I - x x^T).

For these real, isotropic source states and the Y vacuum, direct Heisenberg
commutators give the short-time expansion

    <p_y^2(t)> = 3/2
                + [2 g^2 <x^2> + 4 g^4 <(x^2)^2>] t^2 + O(t^3).

The initial derivative vanishes. Consequently the matched pair has

    <p_y^2(t)>_B - <p_y^2(t)>_A
      = 4 g^4 [6 + sqrt(15/2)] t^2 + O(t^3).

This is an actual receiver observable and a nonzero exact short-time
coefficient of the untruncated polynomial theory. The projected double
commutator reproduces it when the cutoff retains all one-Hamiltonian
excursions. An initial failed test at cutoff6 exposed precisely this
requirement: the N=4 input reaches N=8 after one H action. Cutoff8 yields
0.283131054315838 versus the analytic 0.283131054315837 at g=0.3.

Interpretation: the full interaction transmits information hidden by a
quadratic source description. It is NOT mysterious loss of information in
a unitary model. Replacing both non-Gaussian source states by their common
Gaussian moments discards their distinction before dynamics starts.
Neither the Hamiltonian, singlet projection, Helstrom formula nor the
general inadequacy of low-moment closures is new physics. Priority of this
particular comparison has not been established.

## Relation to the original aspiration and next decision

This removes an approximation ambiguity in a usable quantum substrate.
It does not derive public redundancy, independent spatial observers,
relational causal structure, a horizon, or gravitational dynamics. Matrix
species and their preparations are inputs. The tested states are not a
large-N semiclassical geometric regime, and their gap was not measured.

Next evaluate whether an operationally retained coarse geometry can be
defined in THIS same evolution, so that geometric-response agreement and
record disagreement can be compared quantitatively over a time interval,
not merely at the initial instant. First derive the leading difference in
the two source response functions and compare its order with the receiver
signal above. Audit the connection to non-Gaussian bath spectroscopy and
moment-closure literature before any novelty claim. Stop a parameter scan
if it only reproduces generic higher-moment sensing; a common-origin claim
needs a separately justified geometric/causal regime, not a renamed radius.

## Reproduction

    python -m unittest test_matrix_joint_singlet -v
    python matrix_joint_singlet.py --cutoff 14 --coupling 0.3 --time 0.2 --preparation matched

Ten new tests pass. Latest focused run: 28 tests in 1.801s, including the
invariant-readout and CTM saddle/normal-form tests. Earlier in this turn,
30 tests including quantum-radius regression tests passed in 17.497s.
The historical full suite was not rerun. All command sessions completed.
