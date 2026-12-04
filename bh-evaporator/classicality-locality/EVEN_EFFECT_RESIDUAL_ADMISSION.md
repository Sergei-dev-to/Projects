# From odd leakage to an observable error budget

Status: analytic work specification with a conditional bound, not an
implemented native matrix error estimate or a novel approximation theorem.
Read after `FUZZY_SPHERE_RECEIVER_COVARIANCE_RESULT.md`.

## Why a residual, not an overlap repair

The separate tangent Gaussians have a drifting mutual overlap. Restoring
their Gram matrix by hand does not show that either solves the native
Schrodinger equation. A corrected state's residual does address that
question through common-unitary Duhamel propagation.

In a time-dependent canonical fluctuation frame suppose, on an admitted
domain, the actual generator is

    H=H2+lambda H3+lambda^2 H4,

with self-adjoint evolution. H2 is quadratic/even, H3 cubic/odd, and H4
even. Let phi0 be the normalized even Gaussian propagated by H2. Define

    (i d_t-H2) phi1=H3 phi0, phi1(0)=0,
    Phi=phi0+lambda phi1.

Then phi1 is odd, <phi0,phi1>=0, and the residual is exactly

    (i d_t-H)Phi=-lambda^2(H3 phi1+H4 phi0)-lambda^3 H4 phi1.

If psi is the exact common-unitary evolution with the same initial state,

    ||psi(t)-Phi(t)|| <= lambda^2 B(t),
    B(t)=integral_0^t ||H3 phi1+H4 phi0+lambda H4 phi1|| ds.

The integrand is an ordinary vector norm. Replacing it by a sum of norms
gives a looser upper bound. The exact unknown propagator has disappeared
from the estimate because it is unitary, not because it was approximated.
Initial residuals or higher Hamiltonian terms must be added explicitly.

For 0<=E<=1, A(t)=||phi1(t)||, use ||Phi||=sqrt(1+lambda^2 A^2):

    |<psi,E psi>-<Phi,E Phi>|
      <= (1+sqrt(1+lambda^2 A^2))*lambda^2 B.

If E is also even, its phi0/phi1 cross term vanishes. Consequently

    |<psi,E psi>-<phi0,E phi0>|
      <= lambda^2 A^2
         +(1+sqrt(1+lambda^2 A^2))*lambda^2 B.

This is a conditional finite-time bound, not an assertion that its
constants are small, uniform in N, or finite on an unadmitted domain.
For a nonlinear effect E_lambda, evaluate its expectation in Phi directly
and retain the first inequality; do not assume its cross term vanishes.
An expansion E_lambda=E0+lambda E1+... needs separate control. Even a
smooth bounded effect can have nonuniform derivatives at shrinking
physical resolution. Fluctuation-coordinate treatment is essential.

## Computability and the native obstruction

Quadratic propagation maps a polynomial times a Gaussian to another
polynomial times a Gaussian. Cubic forcing produces odd degrees up to
three; the residual products above reach degree seven. Gaussian moments
can evaluate their norms without a full tensor-product Fock grid. This
does not mean the coefficient storage or time integration is cheap at
large N; those costs must be measured before implementation is expanded.

The native unreduced matrix Hamiltonian has flat kinetic energy and a
polynomial potential, but a generic Cartesian Gaussian is not a physical
singlet. One cannot simply ignore Gauss constraints to obtain the simple
polynomial residual above. In the physical local chart the metric and
measure are nontrivial, and their remainder is not a finite quartic
polynomial. The prior `fuzzy_sphere_quantum_chart.py` gives the native
operator and `fuzzy_sphere_initial_residual.py` checks some initial terms.

Required admission before quoting a native error bound:

1. Fix the exact physical initial states and their common domain, including
   the smooth source unitary, chart tails and any cutoff residual.
2. Derive H3 and H4 in the MOVING canonical frame, including kinetic,
   measure, ordering and inertial terms. Static potential H3 alone is
   insufficient for a general strained trajectory.
3. Propagate the odd corrector with the same quadratic propagator used
   for the full physical tangent covariance.
4. Evaluate the native residual of Phi. Bound omitted chart/ordering
   terms and integration errors, rather than inserting a fitted power
   law or the Gaussian-overlap drift as B.
5. Compare the two bounded probability intervals. Only disjoint intervals
   establish a resolved receiver signal at that parameter/time.

The exact two-oscillator calibration already shows the proposed hierarchy
can occur with a common Hamiltonian. It does not discharge any of these
native gauge-theory requirements.

## A simpler fixed-distinguishability route to check first

The preceding moving-frame requirements allow a generic finite strain.
Our actual scaling is more restricted: strain epsilon=O(lambda),
lambda=sqrt(h), at fixed N and bounded rescaled time. This distinction
can reduce the leading-order calculation, though not remove tail bounds.

Use the fixed transverse slice at the unstrained sphere Y0, and write
Y=Y0+lambda xi, P=lambda pi. The displaced source has an O(1) center
in xi, not a parity-even state about xi=0. Since the native inverse
metric is I+B(F^T F)^(-1)B^T with B(Y0)=0, its first correction is
quadratic in lambda xi. In the fluctuation generator (Hbar-Hbar0)/h:

    kinetic metric correction: O(lambda^2),
    flat-measure quantum scalar: O(lambda^2),
    cubic potential: O(lambda), quartic potential: O(lambda^2).

This is local power counting in a regular fixed chart, not a uniform
operator norm estimate. Displacing to the source's classical trajectory
and performing quadratic tangent propagation leaves an odd cubic
potential residual at leading order. Metric terms can then enter B at
the next order. A finite-strain moving-chart expansion would obscure
this simplification and should not be the first implementation target.

For a smooth source map F_epsilon with F_0=id, its second derivative
in position is O(epsilon). At width lambda, its nonlinear contribution
to normalized fluctuations is O(epsilon*lambda)=O(lambda^2). Translation
and the O(lambda) linear canonical squeezing must still be included,
as the tangent preparation already does. Chart conversion and the
half-density factor must be checked explicitly before upgrading this
power counting to an initial-state error estimate.

Implemented check: `fuzzy_sphere_weak_strain_expansion.py` derives the
quadratic metric coefficient C=B_xi(F0^T F0)^(-1)B_xi^T, its divergence,
and scalar coefficient N*Q_mu(Y0). N=2,3 local evaluations confirm O(lambda)
convergence after removing the leading lambda^2 factor. Independent
finite differences check divergence(C) and the absence of a linear
metric term. The full physical-direction potential equals its quartic
Taylor polynomial to floating precision, including radial directions.
The old `cubic_tensor` default omits radial coordinates and must NOT be
reused unchanged for the full physical odd corrector.

An additional unreduced source-map check verifies that subtracting the
exact canonical tangent map leaves O(lambda^2) normalized-position
nonlinearity when epsilon=.7*lambda. This is pointwise preparation power
counting, not a singlet wavefunction norm estimate or chart-tail bound.

NEXT: construct a physical Gaussian times a smooth chart cutoff, admit
the source preparation in that domain, and implement the all-physical
odd corrector with native remainder estimates. Neither the cutoff nor
fixed-time uniformity has yet been established in the implemented work.

Update: physical packet-family existence and conditional cutoff budgets are
now in `FUZZY_SPHERE_PHYSICAL_PACKET_ADMISSION.md`. The all-physical leading
corrector is implemented in `FUZZY_SPHERE_ODD_CORRECTOR_RESULT.md`; it is
dominated by common radial backreaction. Quantitative radius certification
and the recentered contrast residual, not the leading corrector itself,
are the active remaining admission work. RESEARCH_PROGRAM.md governs.

## Relevance to the original aspiration

This is an admission tool, not the desired physical mechanism. Its value
is to decide whether the weak covariance channel in a geometric matrix
branch is real at its advertised order. Once admitted, the scientific
test is the joint scaling of geometric stability, individual receiver
information, inter-receiver dependence and phase access at fixed input
distinguishability. Do not equate many small signals with many public
records by assuming independent receivers.

If admission costs become disproportionate, report that limitation and
test the same access-versus-geometry scaling in an exactly solvable
common-unitary model. Do not relabel another toy approximation as an
original emergence result or quietly abandon the geometry requirement.
