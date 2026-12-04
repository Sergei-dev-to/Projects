# A center is not automatically a public record

## Result and relevance

A two-qubit unitary control distinguishes three things that the proposed
classical-record/spacetime bridge must not conflate:

1. An exactly recoverable observable central in one fragment's algebra.
2. The same observable recoverable from a disjoint fragment.
3. A center admitting the complementary-recovery entropy identities used
   in holographic error correction.

The first alone implies neither of the others. The general distinction is
established theory; this note applies it to a specific recent objectivity
claim and supplies quantitative, reproducible controls. It is not a new
emergence mechanism or a priority-cleared theorem.

This is more relevant to the original aspiration than refining another
fixed-background detector: it checks the actual proposed identification
between public classical variables and geometric center data. The geometry
must still be derived; no spacetime or causal order emerges in this example.

## Primary-source audit

Read Girard, Cheng and Cao, [2606.06588v2](https://arxiv.org/html/2606.06588v2),
main text through the dynamical-model setup. Following Definition 2, the
paper asserts accessibility on a fragment and its complement for logical
operators in the fragment's recoverable center. Its Definition 6 separately
requires intersections of centers for redundancy. The explicit numerical
models are stabilizer circuits with supplied spatial locality. The
counterexample below concerns the general assertion after Definition 2,
not the correctness of the stabilizer results or Definition 6.

Read Harlow, [1607.03901](https://arxiv.org/html/1607.03901), Theorem 5.1,
its proof and the additional complementary-recovery definition immediately
afterward. Recovery of M on A does not alone give recovery of M' on B.
The latter is an extra condition, and it supplies the shared center.

Also read Jones and Pollack, [2509.19299](https://arxiv.org/html/2509.19299),
introduction, Theorem 1.1, Definition 1.2 and the opening background. Their
separate correction concerns compressed operator images versus true
correctability. We have not reproduced their complete four-qubit example.
That existing correction is reason not to claim a new general discovery
about complementary recovery here.

## Closed unitary control

Let 0<=c<=1 and s=sqrt(1-c^2). Start with a logical qubit A and a blank
qubit B. Apply a controlled rotation to B, with the encoding isometry

    V_c |0> = |0>_A |0>_B,
    V_c |1> = |1>_A (c|0>_B+s|1>_B).

The conditional rotation has matrix [[c,-s],[s,c]], so the implementation
is unitary for every c. No stochastic collapse, postselection or initially
correlated environment is used. Registers and the interaction are supplied;
they do not count as emergent locality.

Use maximal exact recoverable logical algebras. The usual erasure criterion
computes M_A as the commutant of all V^dagger(I tensor B)V, and M_B by
exchanging A and B. For every 0<c<1,

    M_A = span{I,Z},  Z(M_A)=M_A,
    M_B = span{I},
    M_A intersection M_B = span{I}.

Indeed the compressed B operators span the logical diagonal algebra,
whereas the compressed A operators span I,Z,cX,cY and hence all M_2.
The physical Z_A exactly represents logical Z. No Hermitian operator on
B can represent it exactly: that would give the nonorthogonal conditional
B vectors distinct eigenvalues +1 and -1.

At c=0 the encoding is the repetition code and both fragments recover Z.
At c=1 A retains the whole logical matrix algebra and B is blank.
Throughout the open interval the exact recoverable center on A is the
same, despite radically different operational records in B.

This also checks a separate trap: although

    V^dagger (X_A/c) V = X_logical,

X_A/c does not preserve the code and does not implement logical X.
A compressed equality alone is insufficient for exact recovery.

## Optimal error, not just a nonexistence statement

Define a stringent observable reconstruction error, with the norm taken
on the complete logical input space:

    eta_B = min_{B=B^dagger, ||B||<=1} ||(I tensor B)V - VZ||.

The exact answer is eta_B=c. An attaining contraction is

    B_* = s^2 Z - cs X.

For a general Hermitian B, the squared Frobenius residual divided by two
is the average of ||B|e_0>-|e_0>||^2 and ||B|e_1>+|e_1>||^2.
Writing S=rho_0+rho_1 and R=rho_0-rho_1, its minimum satisfies
SB+BS=2R. B=R=B_* solves this equation; the minimum is c^2.
The operator norm squared is at least the squared Frobenius norm divided
by two. For B_* the two residual columns have equal norm c and orthogonal
A labels, attaining that lower bound. This proves optimality without
relying on a numerical optimizer.

The different task of reading a binary classical label on B has equal-prior
Helstrom error

    p_err(B) = [1-sqrt(1-c^2)]/2.

|e_0> and |e_1> denote the conditional B states above. This discrimination
formula is standard pure-state quantum detection, not a new bound.

| c | dim M_A | dim M_B | eta_B | p_err(B) |
| ---: | ---: | ---: | ---: | ---: |
| .1 | 2 | 1 | .1 | .00250628 |
| .5 | 2 | 1 | .5 | .06698730 |
| 1/sqrt(2) | 2 | 1 | .70710678 | .14644661 |
| .99 | 2 | 1 | .99 | .42946632 |

Thus a nontrivial center by itself supplies no small quantitative bound on
complementary reading error. Conversely, exact M_B can remain trivial while
its approximate record is excellent. Exact-algebra dimensions are not a
continuous order parameter for realistic record formation.

Repeated controlled rotations into fresh B registers give conditional
product records with overlap c^m on a fragment of m registers, so the
same reading formula uses c^(2m). This is ordinary imperfect broadcasting,
not a new redundancy mechanism. Any claim of an approximately shared
center must declare an error and a fragment size, rather than require
an exact algebra to appear at finite m.

## Entropy control relevant to geometric claims

For the logical inputs |0> and |1>, the A marginal is pure and its logical
diagonal-algebra entropy is zero. An identity

    S(rho_A) = S(rho,M_A) + Tr(rho L),  L in Z(M_A),

valid for all code states would therefore force both diagonal entries of
L to vanish. But the logical |+> input gives

    S(rho_A) = h_2((1+c)/2) < ln 2 = S(rho,M_A),  0<c<1,

where h_2 uses natural logarithms. No state-independent central L repairs
the identity. This is a concrete failure of its missing hypothesis, not a
counterexample to Harlow's theorem, which requires complementary recovery.
Nor does an entropy identity, when valid, automatically define a geometric
area or spatial metric.

## Adjustment to the research program

Do not revive the large-spin record result as a new algebraic-geometry
mechanism merely because a targeted keyword search found no identical
paper. Its state-family readout and global operator-norm obstruction still
need distinct operational interpretations and a broader priority audit.

Do not use a nontrivial center as the proxy for public access. Candidate
common-origin dynamics must produce quantitatively recoverable shared
observables on specified fragments, together with non-supplied causal or
geometric relations. Matching a center's dimension is insufficient.

The next substantive question is whether approximate complementary
recovery across overlapping, dynamically selected fragments supplies a
constraint beyond ordinary record broadcasting. Before coding, compare
the approximate erasure/reconstruction literature and identify a quantity
that genuinely changes the fragment organization. A fixed encoding with
another entropy curve does not meet this requirement.

Verification: seven focused tests cover the unitary dilation, independent
commutant calculation, least-squares optimum, direct Helstrom eigenvalues,
compression-versus-recovery distinction, and entropy obstruction. No
external dissemination or author contact has occurred.

## Next primary sources located, not yet audited

- [Cao et al., 2603.13475v2](https://arxiv.org/abs/2603.13475): approximate
  subsystem codes and state-dependent proto-area. Read the abstract only.
  Check the actual encoding, optimal-recovery convention and meaning of
  geometric response before proposing a record-versus-response calculation.
- [Faulkner, 2008.04810v2](https://arxiv.org/abs/2008.04810): conditional
  expectations, complementary recovery and nets of inclusions. Read the
  abstract only. Its existing treatment of overlapping regions is directly
  relevant prior art; do not claim a new net-of-records reconstruction.
- [1806.10324](https://arxiv.org/abs/1806.10324): approximate recovery under
  locality and symmetry constraints. Located the primary abstract. A
  recovery operation's mathematical existence is not physical access.

The first is the next read, not authorization to build an entropy-only
toy geometry. These leads have not established a new common mechanism.

Final full-suite verification: 519 tests pass in 40.074s. No live sessions.
