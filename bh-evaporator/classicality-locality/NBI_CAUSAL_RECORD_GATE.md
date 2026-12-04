# Causal support versus sign-sensitive records in the NBI matrix integral

Date: 2026-09-07. Goal ACTIVE and unmet. A checked insertion-selection
rule, not a physical detector, emergent classicality, or a novelty claim.

## Primary construction and what it supplies

[Asano 2408.04000v3](https://arxiv.org/html/2408.04000v3), Sections 3,
5.2 and 6, obtains a cancellation between opposite auxiliary-sign
contributions for spacelike world-sheet area. The associated NBI matrix
integral has zero auxiliary-integrated weight whenever
M=[X^mu,X^nu][X_mu,X_nu] has a negative eigenvalue. This is prior work.
The construction begins with a specified target-space Minkowski metric;
it does not derive records or that metric from a space-free state.

The more recent [2604.25052v2](https://arxiv.org/html/2604.25052v2), Sections
2.2, 3 and 4, explicitly displays the sign sum and notes that its relation
to ordinary field-theory causality remains to be established. The matrix
measure coefficient is chosen to preserve the desired support property.
Incoming/outgoing string information is assigned to vertex insertions.
We read these derivations, not only the abstracts.

The question tested here: can the auxiliary sign alternatives simply be
made classical public alternatives while retaining this cancellation?

## A sign-sensitive insertion, without calling it a detector

Use the 2024 normalization of Eq. (5.11), with unit coefficient in the
exponential. The 2026 convention instead has N multiplying the square
root. Rescaling m by N^2 relates the exponential conventions; omitted
column/overall constants have no bearing on zeros. Our numerical kernel
values below use the 2024 convention and omit those constants.

Define, for alpha>0 and nonzero real m,

    a_+(m,alpha) = exp[-i sqrt(m-i0) sqrt(alpha)] / sqrt(m-i0),
    a_-(m,alpha) = exp[+i sqrt(m+i0) sqrt(alpha)] / sqrt(m+i0).

For m=-a^2<0, these equal respectively

    +i exp[-a sqrt(alpha)]/a,
    -i exp[-a sqrt(alpha)]/a.

They cancel as functions of alpha, not only at one evaluation point.

For distinct nonzero eigenvalues m_i introduce

    K_z(M) = det_(i,j) [d_alpha^(j-1)
                     (z a_+(m_i,alpha)+a_-(m_i,alpha))]_(alpha=1)
             / product_(i<j)(m_j-m_i).

This is the determinant with a fugacity for one auxiliary sign. More
explicitly it corresponds, up to the same common constants, to inserting
z^(n_-(Y)), where n_-(Y) counts negative eigenvalues of the Hermitian
auxiliary Y. This insertion is invariant under matrix conjugation, but
its physical admissibility is NOT established.

To see the insertion correspondence, the angular integration leaves
Delta(y)^2/Delta(1/y), proportional to Delta(y) product_i y_i^(N-1).
Combined with the logarithmic measure this reduces each one-eigenvalue
weight to (-iy)^(-3/2), times the Vandermonde. Expanding the latter into
monomials converts powers of y into alpha derivatives. Multiplication
by product_i z^(1_(y_i<0)) weights the negative half of each scalar
integral. Its boundary-value contribution is a_+; the positive half
gives a_-, with a shared normalization. The permutation-symmetric
insertion permits the same angular-integration reduction.

## Exact selection rule

If M has k negative eigenvalues, each corresponding determinant row
contains the common factor z-1. Therefore

    K_z(M) = (z-1)^k R_z(M),
    d_z^r K_z(M)|_(z=1) = 0 for 0 <= r < k.

R_z is a polynomial. It need not vanish at z=1; explicit checks below
show it does not in those examples. We prove divisibility, not an exact
multiplicity theorem for every spectrum. No statement is made at zero
eigenvalues, coincident eigenvalues, or about uniform regulator limits
near those boundaries.

Thus the uninserted support zero is compatible with nonzero sufficiently
high sign-count insertions. These are unnormalized complex integrals,
NOT moments of a positive probability distribution at a forbidden M.
One must not divide by K_1(M)=0 and call the result a conditional state.

Examples, unit exponential convention, common constants omitted:

| Eigenvalues of M | k | First checked nonzero derivative at z=1 |
|---|---:|---:|
| (-1,4) | 1 | -0.0822115524 i |
| (-4,-1,9) | 2 | -0.0000602111550 |
| (-4,-1,4,9) | 2 | 0.00000123760775 |

The first table is a determinant check for general Hermitian M, not a
claim that every such spectrum is realizable as a commutator square.
We separately test a realizable N=3 example. Generate three complex
Gaussian matrices with numpy seed8, Hermitian-symmetrize each, and scale
X0 by .5. With eta=(-1,1,1) and remaining X matrices zero, M has spectrum

    (-4.85524761, -1.04354834, 7.01205122).

It has k=2. The second fugacity derivative is -1.58948639e-6, while
the zeroth and first vanish. At z=exp(.2i), |K_z|=1.78918710e-7.
These numbers are kernel checks, not communication probabilities.

## Hypothetical record interpretation and its limit

If two cancelling scalar contributions were marked with normalized
ancilla vectors r_+ and r_-, the vector-valued kernel at m=-a^2 would be

    i exp(-a)/a (r_+ - r_-).

Its squared norm is 2 exp(-2a)/a^2 * (1-Re<r_-|r_+>). Hence retaining
the zero requires identical marker vectors, including relative phase.
Distinguishable sign markers spoil it. This is elementary which-path
interference, NOT a new quantum-information theorem. It does not prove
that a unitary, gauge-compatible sign-marking detector exists here.

In contrast, ANY operator-valued insertion F(M) independent of Y can
be pulled outside the Y integral at fixed M. It preserves the zero
support. In particular, marking different allowed area values need not
mark the two cancelling sign sectors. This is a compatibility statement,
not proof of spontaneous formation of area records. Causal cancellation
alone does not select a unique classical basis or force redundancy.

The fugacity insertion is nonanalytic at Y eigenvalue zero. Matrix
conjugation invariance does not establish BRST invariance, a physical
vertex-operator correspondence, or validity under the contour
deformations defining the theory. We therefore do NOT infer physically
possible acausal signalling or an inconsistency in the original model.

## Matrix fluctuation audit

[Steinacker 2605.13294v1](https://arxiv.org/html/2605.13294v1), Sections
2, 3.2-3.3 and the displayed covariant-background fluctuation estimates,
distinguishes background noncommutativity from matrix-integral quantum
fluctuations. The Lorentzian estimate is complex; the text explicitly
limits the unitary-field interpretation to the IR. It also already
identifies incompatible causal cones for the Moyal-Weyl background and
proposes a covariant background to avoid that issue. These are not our
discoveries. We have not completed every derivation in Sections 4-5.

Neither the matrix representation Hilbert space nor its coherent states
can simply be identified with a physical many-observer density operator.
A physical record calculation requires the latter construction or an
equivalent real-time probability functional. A complex in-out correlator
is not a positive noise kernel for such a calculation.

## Verification, priority and decision

    python -m unittest test_nbi_sign_support -v
    python nbi_sign_support.py

Six tests pass: scalar cancellation/regulator limit, independent rotated
auxiliary quadrature, multilinear determinant expansion, fugacity zero
orders/permutation symmetry, marker vectors, and realizable matrix M.
Together with the previous two standalone modules,17 tests pass/.368s.
No full suite was rerun;739/366.453s remains the last complete run.

The original causal determinant and its sign expansion are explicit
prior art. The insertion rule is a simple further consequence; priority
is unestablished. Targeted searches do not certify novelty. No external
contact or dissemination occurred.

Keep this as a constraint on candidate record constructions, not as the
new main mechanism. It suggests asking WHICH coherences a causal
description requires to remain unrecorded, rather than equating all
loss of quantum access with causality formation. It does not answer how
the compatible classical variables become public.

Next physical lead:2509.24753v2, on dynamical covariant matrix spacetime
with stabilized fuzzy extra dimensions. Its abstract is read, not its
derivation. Audit the coupled background equations and state/loop
assumptions before any simulation. The immediate question is whether
the same intrinsic modes that sustain the background admit a physical
record channel, not whether another chosen geometric configuration
has a small variance. Do not introduce an external measurement bath
or identify stochastic sampling with unitary physical evolution.
