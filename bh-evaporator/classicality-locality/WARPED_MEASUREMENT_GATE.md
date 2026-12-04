# Warping is not automatically a measurement channel

Status: known positivity constraint, independently checked. A rejected
identification, not a rejection of unitary measurement models or deformation
quantization, and not a new mechanism for classical spacetime.

## Read the actual connection

Andersson's Theorem 1, Remark 3 and operational discussion retain the system
and apparatus algebras. The no-tensor-product version requires the relevant
apparatus generator to commute with the system observable. His later paper
also explicitly distinguishes the enlarged-space operator from its
single-space analogue. Read the introductory construction, Theorem 1 and
remarks in the first paper, and the second paper's relevant section 2;
not a complete review of its electromagnetic claims.
[1304.2806](https://arxiv.org/html/1304.2806),
[1509.04888](https://arxiv.org/html/1509.04888).

Thus the resemblance of a measurement unitary to a deformation formula
does not establish the missing I1 instrument. Here is a small decisive
test of an identification we might otherwise make.

## Three-charge positivity test

For commuting generators with joint eigenvalues p_i, define the
single-system warp using the ordinary operator product:

    W_Q(A)_ij = K_ij A_ij,   K_ij = exp(i p_i.Q.p_j).

The convention for Q here defines this map; factors of two in alternative
warping conventions do not affect the test. A physical Heisenberg channel
must be completely positive. For this Schur map positivity already requires
K >= 0: apply it to the positive rank-one effect with every entry 1/n.
Conversely a Gram decomposition of K supplies diagonal Kraus operators.

For three charges, let Phi=p_1.Q.p_2+p_2.Q.p_3+p_3.Q.p_1. Then

    det K = 2*cos(Phi)-2.

Except at trivial loop phase, this is negative. Two charges would not
expose the problem: their kernel always has eigenvalues 0 and 2. This is
ordinary Schur-multiplier mathematics, not an original result; see also
[Schur multipliers and matrix products](https://www.unb.ca/faculty-staff/directory/_resources/pdf/science/schur.pdf).

Our explicit witness uses three future-timelike, unit-mass momenta at
rapidities (-1,0,1). Taking

    kappa = pi/[2*sinh(1)*(cosh(1)-1)] = 2.461179766971867

makes Phi=pi. The warped positive effect has eigenvalues

    (-1/3, 2/3, 2/3).

Consequently this bare map cannot be the reduced action of a unitary with
a fixed, independently prepared apparatus state on the ordinary algebra.
This finite-generator example is an algebraic witness, not a model of
localized relativistic wavepackets. Deformed algebras have a different
product and positive cone; the witness does not contradict their consistency.

## Keep the apparatus

For an actual unitary U=exp(-i P.Q.R) and pointer spectral probabilities w_a,
the reduced Heisenberg map instead has kernel

    C_ij = sum_a w_a exp[i (p_i-p_j).Q.q_a].

This is a Gram matrix and hence positive. Direct conjugation on the full
tensor-product space, followed by the apparatus expectation, agrees with
this formula in the tests. With the same three pointer charges and equal
weights, the positive effect's eigenvalues are (1/9,4/9,4/9), not those of
the bare warp. Retaining a pointer outcome gives an instrument rather than
this nonselective channel; it still cannot violate positivity.

If, purely as a mathematical repair, every off-diagonal entry of K is
attenuated by a common factor r, positivity requires

    r <= -1/[2*cos((2*pi+|Phi|)/3)],   |Phi| <= pi.

At Phi=pi this is r<=1/2. That number is NOT a predicted classicality scale:
the attenuation prescription and the chosen charges were supplied by us.
It is only a useful check that a claimed physical channel is possible.

## Consequences for the program

The I1 records lie inside equal-charge multiplicity spaces. A warp generated
by those total charges acts trivially on charge-commuting observables; it
does not itself explain the nontrivial parity-record formation. There is no
contradiction: the scattering state changes, and the state/algebra
identification matters. Neither this map nor its positivity repair is a
substitute for the physical scattering process.

Completely positive links between deformed and undeformed algebras are
already known. Kaschek, Neumaier and Waldmann construct Gaussian smoothing
maps using a positive inner product; the introduction and section 2 were
read, followed by section 3 through Theorem 3.3 and section 4. Positivity
uses compatibility of that inner product with the symplectic form.
[Primary paper](https://ems.press/content/serial-article-files/30455).
Next audit its covariance, physical apparatus realization and extra metric
choice before interpreting such smoothing as emergent classical access.
In particular, an auxiliary positive Gaussian metric is not a derived
Lorentzian spacetime metric.

## Reproduction

    python -m unittest test_warped_measurement_gate -v
    python warped_measurement_gate.py

Seven tests cover the witness, loop determinant, two-charge control, full
unitary reduction, the chosen attenuation threshold, equal-charge/free
controls and invalid pointer weights. Results are saved in
warped_measurement_gate_results.json. No novelty claim follows from these
checks or from the absence of matching search terms.
