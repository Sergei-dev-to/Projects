UPDATE: the follow-up `FUZZY_SPHERE_MIXED_RESPONSE_RESULT.md` completes the
native classical mixed response and corrects the overly broad quadratic
statement below: nonlinear readouts can be state dependent even when the
canonical propagator is not. Both force and readout terms are required.

# Regional receivers: trace constraints and pre-existing source information

Date: 2026-09-07. Status: exact algebra check and linearized preparation
diagnostic. No dynamical record-production, emergent-locality or novelty claim.

## Why this changes the next experiment

The previous radius benchmark matched the initial normal-mode bath states.
That does not match the initial restrictions to regional matrix observables.
Also, dropping the free trace coordinates changes projected regional canonical
brackets. Both effects must be accounted for before interpreting several
regional readouts as separately acquired records of geometry.

## Exact projected canonical bracket

Let X^I and Pi_I be traceless Hermitian matrices expanded in trace-orthonormal
SU(N) generators, with [x_a,p_b]=i delta_ab. Let P_r be disjoint spectral
projectors of X^1, of ranks k_r. For I different from1, define

    Q_r = Tr(P_r X^I),   K_r = Tr(P_r Pi_I).

These are gauge invariant. The projector entries commute with the canonical
coordinates and momenta of species I. Generator completeness therefore gives
the operator identity

    [Q_r,K_s]/i = Tr(P_r P_s) - Tr(P_r)Tr(P_s)/N
               = delta_rs*k_r - k_r*k_s/N.

Ranks are fixed within each spectral-rank sector. Dividing each Q_r,K_r by
sqrt(k_r), the bracket matrix is

    C_rs = delta_rs - sqrt(k_r*k_s)/N.

For a complete partition, C has a null vector sqrt(k), expressing the removed
trace mode. Equal-rank partitions give C=I-11^T/R. Individual cross brackets
can be small while the collective defect ||C-I||_2 remains exactly1. Thus
small pairwise brackets do not give a uniform tensor-factorization guarantee.
This is a kinematic constraint, not a propagation effect or horizon.

For complementary projectors, Q_complement=-Q_region exactly. Two readouts
of this pair are not two independent copies of a source variable. This does
not rule out independent records in other observables or other algebras.

Restoring the quantum trace coordinate adds sqrt(k_r*k_s)/N and restores
the identity bracket matrix for these species-I observables. This is not an
operation that generates spacetime or classicality. Nor does it establish
commutation of the full regional algebras including the momentum Pi_1;
projector derivatives and domain issues still need treatment there.

The trace-mode obstruction can also be avoided for restricted observables:
take traceless smearing matrices A_r=P_r A_r P_r with disjoint supports and
depending only on X^1. Then Tr(A_r X^I), Tr(A_s Pi_I) have bracket i Tr(A_r A_s),
which vanishes across regions. This establishes a commuting restricted
measurement family, not a complete observer factorization. Rank-one blocks
have no nonzero traceless internal smearing of this kind.

## Initial cap information in the previous preparation

`fuzzy_sphere_receiver_admission.py` uses the same native radial width and
physical nonradial vacuum covariance as the previous leading model. For
O_P=Tr[P(X^3) X^3], a spectral cap containing a fixed ordered set of eigenvalues,
the first variation at a gapped diagonal background is Tr(P delta X^3).
Projector-derivative terms vanish in this first variation; a direct finite
difference of the eigenvalue sum verifies it.

Let b be its radial slope and v its vector of nonradial coefficients. Then

    Var(O_P) = b^2*sigma_k^2 + v^T [2N sqrt(K_nonradial)]^(-1) v,
    error = Phi(-abs(b*k0*separation)/sqrt(Var(O_P))).

This is the equal-prior error of a particular linearized Gaussian coordinate
measurement, not an optimal quantum error or a validated nonlinear spectrum
measurement. Projector axes and rank caps are supplied operational choices,
not emergently selected spatial regions.

For scaled alpha3 and symmetric top/bottom floor(N/2)-rank caps:

| N | Error at relative separation .06 | Error at separation = one radial width |
|---:|---:|---:|
|2|.36694696|.27598500|
|3|.26673563|.29295152|
|4|.15288513|.28547301|
|6|.02770372|.28550503|

All entries are at TIME ZERO, with identical initial normal-mode vacua.
For even N these complementary eigenvalue-sum readouts are exactly negatives
of one another. They must not be counted as independent receiver copies.

In the last column the global input pure-state Helstrom error is held fixed
at .10246995: the half-separation in units of radial width is d=1, so the
squared source overlap is exp(-d^2). The striking size trend in the middle
column does not survive this control over the small sizes tested. This is
not a large-N theorem or a bound on all possible classicality transitions.
The preparations at fixed relative separation simply become more distinct
in units of their source quantum width as N grows.

Pre-existing spatially distributed information can be physically meaningful.
The conclusion is not that it can never be called a record, but that the
previous common-bath condition does not isolate its dynamical production.
Classicality additionally requires testing accessible phase information and
readout independence; branch discrimination alone does not establish it.

## Literature boundary

Projected gauge-invariant target-space subalgebras are established work:
[Das et al., Section2.2](https://arxiv.org/html/2011.13857).
Their D-brane construction does not justify silently deleting the trace
canonical pair when transferring the construction to our traceless model.
This note does not allege an error in their construction. Reread the
projector/operator construction, alongside the previously inspected Section3.

[Casini, Huerta and Rosabal, Sections3.1-3.2](https://arxiv.org/html/1312.1183)
explain how constraints and algebra centers affect regional factorization
and entropy. Their explicit model concerns lattice gauge fields, not this
matrix benchmark. The rank-one canonical defect above is not the same claim
as their boundary-center construction. The broad constraint/factorization
issue is known, and no new general theorem is being claimed here.

## Next admitted question

Do not build an N=2 nonlinear radial solver and reinterpret its spectral
output as regional records. Instead use source and receiver operations from
a specified commuting family, with enough matrix rank to support them.
One candidate in the same flux-matrix Hamiltonian is

    A_r(X^1) = P_r X^1 P_r - Tr(P_r X^1)/k_r * P_r,
    G_source = Tr[A_source(X^1) Pi_2],
    O_receiver = Tr[A_receiver(X^1) X^2].

Away from spectral boundaries these are gauge invariant, and disjoint support
gives [G_source,O_receiver]=0. The same holds for the restricted receiver
family made only from X^1-dependent smearings and species2 coordinates and
momenta. Subject to self-adjoint/domain admission, source preparations
U_+/-=exp(+/- i epsilon G_source) leave this receiver restriction identical
at time zero, for any common initial physical state. These are local shape
preparations, not global radius displacements or added meter systems.

## First dynamical check completed

The code now computes the leading physical response to the source displacement
at the on-shell classical sphere kappa=alpha. It includes the exact spectral
Frechet derivative of the receiver observable, not just its species2 piece,
and projects onto the Gauss-transverse tangent space. In that space,

    response(t) = g_receiver^T cos(sqrt(K_physical)*t) a_source,

where a_source is the displacement generated by G_source. Matrix species
are relabelled in the implementation: the spectral axis is X^3 and the
transverse source/readout uses X^1. No change in physical content is implied.

For N=6,kappa=alpha=1, source eigenvalue indices(0,1):

| Receiver | Leading short-time response | Response at t=.4 |
|---|---|---:|
|(2,3)|-t^2 + O(t^4)|-.08166625|
|(4,5)|-t^6/5 + O(t^8)|-.00066805|

The spectral moments g^T K^j a are (0,2,...) for the nearer receiver and
(0,0,0,144,...) for the farther receiver. The exact-gradient gauge residual
is numerical roundoff. Finite-difference spectral gradients agree. A separate
integration of the FULL nonlinear classical matrix equations, from positive
and negative small source displacements, reproduces the linear response
at t=0,.1,.3,.6 within the tested tolerances.

This is a verified operational response of intrinsic shape variables with
initially matched restricted receiver statistics. It is not a quantum record
channel, a strict causal cone (finite systems have analytic early tails), or
an emergent-gravity result. The sphere background and flux are supplied.

## Next comparison relevant to the aspiration

The purely quadratic response is state independent. Consequently this
calculation alone cannot establish that a newly public geometric variable
changes causal organization. A first nonlinear comparison is now available:
use three initially disjoint restricted regions, a local geometric strain
in one, an intrinsic transverse signal in another, and readout in the third.
Compare the source-conditional retarded response under ONE Hamiltonian, allowing
the geometric strain to evolve rather than holding it externally fixed.

A candidate strain generator is the symmetrically ordered Tr[A_source(X^3)
Pi_3]; within a gapped spectral sector its flow changes only the selected
eigenvalues. Its exact receiver-commutation/domain properties must be checked,
not inferred from the simpler transverse generator. The mixed source-strain /
signal response is absent in the quadratic theory and requires the same cubic
matrix interactions flagged by the previous omission audit, together with
nonlinear observable and preparation terms. Dropping those terms would remove
the first possible state-dependent causal comparison by construction.

NEXT: verify this mixed response using the native classical equations and
independent derivatives, check symmetries and coordinate/readout artifacts,
then decide whether a controlled quantum-source and multi-receiver calculation
is warranted. Known nonlinear wave scattering is the immediate novelty
baseline. Neither a nonzero mixed response nor record formation separately
would establish a common transition. A comparison with a non-geometric regime
and explicit nonlinear quantum error control remains necessary.

## Verification

    python -m unittest test_fuzzy_sphere_receiver_admission
    python fuzzy_sphere_receiver_admission.py

Ten new tests cover projected brackets, trace restoration, gauge covariance,
collective defect, traceless-block repair, initial cap information, fixed-input
comparison, cap derivative, physical response and full-classical cross-check.
