# Robustness and limits of the public-record cut test

Date: 2026-09-07. Follow-up to `PUBLIC_RECORD_CUT_GATE.md`.
This is a compatibility certificate, not a derived common-origin mechanism.

## A decoder-based statement, without ideal copies

Let S be the source and F_1,...,F_R disjoint factors, with all other
degrees of freedom allowed. Measure a specified observable of S to define
an alphabet of d labels X with probabilities p_x and entropy h=H(X).
Suppose a specified local decoder on F_i guesses X with error e_i.
No product-state or independent-noise assumption is needed.

Fano's inequality and data processing give, in bits,

    f_i = h2(e_i) + e_i*log2(d-1),
    I(S:F_i) >= I(X:guess_i) >= max(0, h-f_i) =: l_i.

Consequently the singleton defect of a pair-MI cut satisfies

    D(S) = (1/2)*sum_i I(S:F_i)-S(S)
         >= (1/2)*sum_i l_i-S(S).

If additional factors outside the decoded fragments exist, their mutual
information contributions are nonnegative, so the same lower bound holds
for the full singleton cut. A positive bound excludes exact RC at this
partition. It DOES NOT exclude approximate geometric descriptions.

There is also a monogamy version. Order the fragments and define

    t_j = I(S:F_1...F_(j-1)) + I(S:F_j) - I(S:F_1...F_j),  j=2,...,R.

Telescoping and I(S:F_1...F_R)<=2S(S) imply

    sum_j max(t_j,0) >= max(0, sum_i l_i-2S(S)).

Thus a source with entropy h and R high-fidelity records needs a positive
tripartite-information budget of at least approximately (R-2)h. Exact
monogamy of mutual information cannot hold for all these partitions.
The factor 2 is the familiar quantum mutual-information bound, not a new
universal classicality threshold. The source entropy can greatly exceed
the entropy of the recorded label, in which case the constraint weakens.

If an exact pair-cut entropy vector fits ALL relevant actual entropies
to absolute error at most eta, then each of its mutual informations is
accurate to at most 3*eta. The singleton equality therefore requires

    eta >= max(0, sum_i l_i-2S(S))/(3*R+2).

This assumes the source and its complement are among the reconstructed
factors; arbitrary laboratory registers cannot be silently identified
with holographic boundary regions. It is an operational necessary
condition derived from standard inequalities, not a novelty claim.

## Smooth imperfect records from a unitary

Use the explicit pure state

    sqrt(p)|0>_S product_i |0>_i
       + sqrt(1-p)|1>_S product_i(q_i|0>+sqrt(1-q_i^2)|1>)_i.

Controlled rotations from pure ready registers produce this state without
collapse. Include the source as a factor with q_0=0. For a subset B, write
a=product_(i in B) q_i and b=product_(i outside B) q_i. Its two nonzero
Schmidt eigenvalues are

    lambda_+/- = [1 +/- sqrt(1-4*p*(1-p)*(1-a^2)*(1-b^2))]/2.

The local optimal decoder has error

    e_i = [1-sqrt(1-4*p*(1-p)*q_i^2)]/2.

Coarse-graining replaces each group's overlap by the product of its
constituent overlaps. It improves discrimination but preserves the common
label. Let K be the number of surviving groups and max q_group<=q.
Set s(q)=h2([1-sqrt(1-4*p*(1-p)*(1-q^2))]/2) and f=h2(p)-s(q).
Every nontrivial region entropy is h2(p)-delta_B, with 0<=delta_B<=f.
For a region of m groups, expanding the pair-MI cut gives

    D(B) >= [m*(K-m)/2-1]*h2(p) - m*(K-m)*f.

The bound is independent of the full Hilbert-space dimension ONLY because
this explicit family has Schmidt rank at most two. Do not apply it to
arbitrary noisy many-body records. Tensoring an independent exact RC
background preserves the defect by entropy additivity.

Example: three record fragments with q=.2, plus their source, p=.5.
Each fragment has decoding error .01010205144. The source singleton
defect is .4581345043 bits and the balanced defect .9162690086 bits.
The uniform lower bound over all nontrivial cuts is .4128517834 bits.
The errors are verified using the actual Helstrom measurement projectors,
not inferred solely from a mutual-information plateau.

## Correction: quadratic overcounting is not unavoidable fitting error

Our earlier O(K^2) defect uses the construction's PRESCRIBED weights I/2.
It must not be read as a lower bound on every approximate graph fit.
For an ideal shared label of entropy h, all nontrivial cut entropies equal h.
Fit them instead by arbitrary nonnegative pair weights, minimizing the
largest absolute cut error. Permutation averaging cannot worsen that
convex objective, so an optimum has uniform edge weight w.

The crossing count ranges from a=K-1 to b=floor(K^2/4). Balancing endpoint
errors gives the exact optimum

    w_* = 2*h/(a+b),
    eta_* = h*(b-a)/(b+a) < h.

Independent linear programs over every individual edge verify this value.
For K=4,6,8 and h=1, the prescribed-MI maximum defects are 1,3.5,7 bits;
the optimum errors are 1/7,2/7,9/23 bits. In the noisy four-factor example,
the optimum is .1308955727 bits. The altered weights generally no longer
equal the observed pair mutual informations divided by two.

Even simply ignoring a tensor-product shared label gives an error h on
each nontrivial cut while retaining the background graph. If background
boundary entropies are much larger than h, that error can be subleading.
Thus our result does NOT say a single recorded bit destroys semiclassical
geometry. It says exact RC, a prescribed-MI reconstruction, and a good
approximate fit are different requirements. Their limits in group count,
coarse size and background entropy must be kept separate.

## Priority audit and next physical question

[Bao et al.,1507.05650v2](https://arxiv.org/html/1507.05650), Section4,
already characterizes the exact pair-cut cone using Bell-pair entropy
vectors and vanishing higher multivariate informations. Our ideal-copy
obstruction is an elementary consequence of that characterization.

[Hayden, Headrick and Maloney,1107.2940](https://arxiv.org/html/1107.2940),
Sections1-2, explicitly contrasts redundant classical correlations with
holographic monogamy and gives the shared-bit positive-I3 example.
[Relationship between Information Scrambling and Quantum Darwinism](https://www.mdpi.com/1099-4300/26/1/19),
Section3's Eq.16-21, explicitly connects perfect Darwinist broadcasting to
positive tripartite information. Neither sign nor broad connection is new.

Cao/Carroll/Michalakis Appendix A was read in full. Its coarse-graining
procedure expressly allows failure and does not infer that non-RC states
lack a geometric description. This agrees with the distinction above.

The remaining physical question is whether a unitary geometry model has
public labels whose conditional correlations predict ACTUAL propagation,
and whether the dynamics producing those labels selects that organization.
A freely fitted graph, a GHZ hyperedge, or record-conditioned mutual
information is not by itself such a model. Susskind1412.8483's measurement
example has now been read: it already connects unitary record copying to
a conjectural GHZ obstruction in an ER bridge, without calculating a metric
or propagation response for that core. Follow-up: `OBSERVER_REFERENCE_GATE.md`
compares public and coherent reference access in Yoshida's explicit model.
No further ideal GHZ parameter sweeps.

Verification: all 12 tests in `test_public_record_cut.py` pass. These include
independent density matrices, actual Helstrom projectors, coarse groups,
unrestricted pair-weight linear programs and general-state decoder bounds.
