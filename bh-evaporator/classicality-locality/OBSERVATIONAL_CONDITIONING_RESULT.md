# Coarse observation versus coherent conditioning

Date: 2026-09-07. A reproducible source-specific consistency finding,
not a new common-emergence mechanism. Priority is unestablished.

## Source and scope

[Nomura and Ugajin,2602.13387v3](https://arxiv.org/html/2602.13387v3),
dated1 September2026, proposes partial observability as a route to stable
semiclassical predictions. Read Sections3.1-3.2,4.2,5.1-5.3 and relevant
references. Eq4.6 sums independently over two unresolved microstate indices;
footnote10 makes each outcome's microstates orthonormal. Eq5.4 repeats this
structure. These details agree in the primary HTML and PDF.

The issue below concerns that literal coarse-outcome contraction. It does
not refute the exterior partial trace, all gravitational path integrals,
or the possibility of a coherent measurement with specified phases.

## Basis-independent coarse outcomes

Our finite-dimensional audit takes an outcome X to specify a subspace with
orthonormal frame columns f_a. Its ordinary coarse effect is

    P_X = sum_a |f_a><f_a| = F_X F_X^dagger.

The literal independent sum instead inserts

    E_X = sum_aa' |f_a><f_a'| = |s_X><s_X|,
    s_X = sum_a f_a.

The former is invariant under F_X -> F_X U for any internal unitary U.
The latter generally is not. Its rank is one, not dim(X), and its nonzero
eigenvalue is dim(X). It is positive but need not be bounded by identity.
It can be interpreted as an unnormalized coherent filter if the relative
phases are physically specified. It is not ignorance of the microstate.

An exact normalized counterexample uses the real state

    |psi>=(|0>+|1>+|2>)/sqrt(3),
    X=span{|0>,|1>}, Y=span{|2>}.

True coarse probabilities are (2/3,1/3). The independent sum gives raw
weights (4/3,1/3), normalized to (4/5,1/5). Replace only the basis vector
|1> by -|1>, leaving X unchanged. The same rule now gives (0,1).
This is not a choice of gravitational gauge or a changed physical state.
It changes a redundant description of the same coarse subspace.
Dividing by the trace does not repair it.

An explicitly unitary pair of coarse-label copy interactions preserves the
unresolved microstates and gives two perfectly agreeing records with
probabilities (2/3,1/3). This verifies the operational comparator, not a
substitution of that channel into the gravitational prescription.

## A second, related normalization issue

Let T have columns s_X. For mutually orthogonal outcome subspaces of
dimensions k_X, T^dagger T=D=diag(k_X). The literal operator embedding
J(A)=T A T^dagger then satisfies

    J(A) J(B) = J(A D B),

not J(AB). Coefficient matrices form an algebra with a weighted product;
using the ordinary matrix product requires orthonormalization or an
explicit Gram metric. T D^(-1/2) provides a normalized coherent embedding,
but still selects one coherent ray per outcome, not the whole coarse
subspace. This is the finite-dimensional issue with combining source
Eq5.5 with ordinary outcome-space products in Eq5.7 as written.

This does not establish that no consistent GNS construction exists. It
identifies the missing distinction between a coefficient convention, an
operational coarse algebra, and a chosen coherent subspace.

## Why the distinction matters for replica suppression

For an analytic contraction check only, let z_mu be D independent real
standard Gaussian vectors and define W_E=sum_mu z_mu^T E z_mu for a real
symmetric positive E. Standard Gaussian moments give

    mean(W_E)=D Tr(E),
    Var(W_E)=2D Tr(E^2),
    Var(W_E)/mean(W_E)^2=2/[D r_eff(E)],
    r_eff(E)=(Tr E)^2/Tr(E^2).

A rank-k projector gives 2/(Dk). An equal-amplitude coherent sum has the
same mean but gives 2/D, independently of k. Genuine exterior tracing can
still suppress fluctuations through D; the disputed contraction does not
erase that suppression. It fails to count additional unresolved
microstates INSIDE an outcome as an incoherent multiplicity.

These are unnormalized Gaussian moments, NOT exact finite-dimensional
Haar moments, moments of normalized outcome ratios, or a gravitational
saddle calculation. They are used solely to locate the changed index
contraction. Three-point Gaussian quadrature verifies the fourth moments
exactly without a Monte Carlo sweep.

## Prior art and interpretation limits

The authors' earlier [2505.20390](https://arxiv.org/html/2505.20390),
Eq3.21, explicitly sums diagonal microstate probabilities for a coarse
measurement. Sections3.2-4.1 already establish the partial-trace/random-
coefficient mechanism; our Gaussian-rank calculation is not a new version
of it. Its constrained microscopic model explicitly neglects
constraint-induced correlations in factorizing accessible and environment
states (footnotes13-14). Do not assume those correlations were solved.

The newer equation can be repaired by a matched microstate index for a
coarse probability, or reinterpreted as a deliberately coherent filter.
Those choices are operationally different. Subsequent reading of all of
Sections3.3-3.4 and5.3 found no implicit matched index. The gauge discussion
correlates clock slices and field data, not arbitrary microstate phases.
The histories prescription instead uses ordinary coarse projectors; for
one time, its probability is <psi|P_X|psi>, agreeing with the coarse
comparator above. This does not repair the earlier independent sums as
written. We have not checked an author clarification, obtained expert
review, or established publication priority.
Targeted searches did not locate a discussion of this index issue; that
absence is not evidence of novelty. Do not contact authors automatically.

## Verification and decision

    python -m unittest test_observer_conditioning -v
    python observer_conditioning.py

Nine tests pass/0.249s: normalized phase counterexample, internal-unitary
invariance, positive versus POVM effects, full unitary duplicate records,
operator Gram product, refinement additivity, exact moment quadrature,
independent rank/exterior multiplicities, and basic validation.
No full repository suite rerun. No physical emergence claim.

This changes the next action: before using an entropy or dimension as a
classicality threshold, specify the actual observational instrument and
the state contraction it induces. Next gate: RECORD_CONDITIONED_GRAVITY_GATE.md.
