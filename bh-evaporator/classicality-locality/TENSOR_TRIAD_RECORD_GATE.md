# Tensor-exchange records: kinematics, exchange and instruments

## Status

This is a selected-mode diagnostic on an assumed de Sitter background. It
does not produce spacetime, spatially redundant records, or a universal
classicalization threshold. It verifies an allowed scalar-only phase witness
and identifies its readout cost. Originality is NOT established.

The one-scalar A^2 B toy in MIXED_FIELD_RECORD_GATE.md is not a literal TT
Fourier vertex. This calculation replaces it with distinct scalar modes.

## Momentum and polarization gate

Choose external momenta q=(delta,0,0), p=(-delta,0,T),
c=(Kx,Ky,-T/2), d=(-Kx,-Ky,-T/2). Their sum vanishes and the shared tensor
momentum is t=q+p. For polarizations normalized epsilon:epsilon=2, define
lambda_raw_sigma=q epsilon_sigma p and mu_raw_sigma=c epsilon_sigma d.
The contraction is delta^2 (Kx^2-Ky^2). It vanishes for Kx=Ky, reverses
sign on exchanging x/y, and is nonzero for permitted noncollinear modes.

The exchange diagram and its cos(2 angle) polarization dependence are prior
work, not discoveries here: [Seery, Sloth, Vernizzi, 0811.3934](https://arxiv.org/html/0811.3934).
We read the action, exchange construction, angular contraction and limiting
discussion, but did not independently reproduce all appendix integrations.
Their field trispectrum includes additional channels/contact contributions.

Real standing-wave packets can select these vertices, but keeping only them
is a spectral truncation, not a closed cosmological field evolution.

## Exact phase model

Let A,C,D and the two tensor coordinates B be independent unit-variance
Gaussian coordinates. Conditional on a source sign s=+/-1,

    psi_s = psi_0 exp[-i B . (s lambda A + mu C D)].

The conjugate vacuum momentum variances are 1/4. Lambda and mu incorporate
packet normalization, vertex factors and integrated coupling; the example
values below are not inferred cosmological parameters. Tracing B gives

    rho_s(a,c,d; a',c',d') = psi_0(a,c,d) psi_0*(a',c',d')
        exp[-|s lambda(a-a') + mu(cd-c'd')|^2/2].

Consequences, derived for this model:

- Source coherence L=(1+4|lambda|^2)^(-1/2), independent of mu.
- Every proper subset of {A,C,D} is sign blind. Tracing A sets a=a';
  tracing either C or D leaves an odd Gaussian integral for the sign difference.
- The full scalar sector is sign blind when lambda.mu=0.
- With both couplings O(epsilon), full scalar trace distance is
  4|lambda.mu|+O(epsilon^4). The leading difference has two 2x2 blocks
  in the orthonormal span {1,A,CD,ACD}, each with offdiagonal magnitude
  2|lambda.mu|.

An explicit positive measurement uses the commuting observables p_A,p_C,D.
At fixed D=d, the two momenta are a centered Gaussian with covariance

    [1/4+|lambda|^2,        s d lambda.mu    ]
    [s d lambda.mu,         1/4+d^2|mu|^2   ].

Thus <p_A p_C D>_s=s lambda.mu. The optimal sign decision for this
measurement yields total variation

    E_D [(2/pi) asin(|D lambda.mu| /
                    sqrt[(1/4+|lambda|^2)(1/4+D^2|mu|^2)])].

For lambda=(.2,0), mu=(.15,0), scalar distance is .0970219994
at 10 quadrature nodes/coordinate (.0970228194 at eight), and the
commuting reader achieves .0526396268. Source coherence is .9284766909.
Rotating mu to (0,.15) erases the scalar record while leaving coherence
unchanged. Quadrature nodes are numerical integration points, not receivers.
Three jointly needed modes are not three redundant spatial records.

## Full two-vertex tree check

Use five canonical free oscillators S,A,C,D,B with

    u_k(eta)=N_k(1+i k eta) exp(-i k eta), N_k=(2k^3)^(-1/2), H=1;
    H_int=eta^(-2)[g1 Q_S Q_A Q_B + g2 Q_C Q_D Q_B].

Physical graviton normalization and the polarization product belong in the
couplings. No physical zeta normalization is claimed. From the vacuum, the
first-order amplitudes f1 and f2 populate SAB and CDB respectively. The
relevant second-order amplitude h populates SACD with B back in vacuum.
They obey

    f1'=-i g1 eta^(-2) u_S* u_A* u_B*,
    f2'=-i g2 eta^(-2) u_C* u_D* u_B*,
    h' =-i eta^(-2) u_B [g1 u_S* u_A* f2 + g2 u_C* u_D* f1].

For O_j=v_j a_j+v_j* a_j^dagger, the connected order-g1*g2 fourpoint is

    2 Re[h v_S v_A v_C v_D + f1* f2 v_S* v_A* v_C v_D].

These are respectively vacuum/second-order and first/first-order state
matrix elements. Both are needed. Define K=sum k, S2=sum pairs, S3=product:

    integral d eta eta^(-2) product(1-i k_j eta) exp(i K eta)
      = exp(i K eta)[-1/eta + S3 eta/K + i(S2/K+S3/K^2)].

This gives f1,f2 analytically and h as one damped-contour integral.
The boundary-normalized cubic kernel has real part ~-1/eta and finite
imaginary part. This standard integral is not a new result.

Choose X=Q/N and residual momentum Pbar=N(pi-alpha Q), where
alpha=k^2/[eta(1+k^2 eta^2)]. Then [X,Pbar]=i, free covariance is zero,
and the Pbar mode coefficient is
-i(1+i k eta)exp(-i k eta)/[2(1+k^2 eta^2)].

After stripping g1*g2*N_S*N_A*N_C*N_D*N_B^2:

- The leading eta^(-2) terms cancel in <X_S X_A X_C X_D>.
- In <X_S Pbar_A Pbar_C X_D>, both terms contribute +1/(2 eta^2).
  The sum is 1/eta^2 at leading order, matching the phase-model witness.

For the conserved example above with delta=.1,T=10,Kx=3,Ky=0,
eta^2 times the mixed result at eta=-.01,-.003,-.001 is
.9806947013,.9982452912,.9998048623. The field-only coefficient tends
to about 683.70 while its separately divergent terms reach ~2 million.

Five tests check contour independence, independently integrated ordered
Dyson amplitudes, both late-time limits, and the matrix-element formula
against a finite-time 32-state unitary calculation at decreasing coupling.
The latter is an order-g1*g2 control, not an all-orders Fock convergence test.
The tree result validates the leading term, not arbitrarily late perturbation
theory at fixed coupling. Other exchanges, constraints, and contact vertices
are not included. A full fourpoint is not automatically a conditional
fragment distinguishability calculation.

## Instrument resolution gate

Phase-sensitive records and their relation to momenta, squeezing and later
spatial propagation are already explicit in
[Nelson and Riedel, 1711.05719](https://arxiv.org/html/1711.05719).
Our nonzero momentum correlator does not by itself go beyond that framing.

For the canonical massless action, pi=a^3 dQ/dt. Consequently the residual
proper velocity is Pbar/(N a^3). In the leading phase model lambda=a lambda0,
mu=a mu0. Consider independent additive Gaussian proper-velocity errors
sigma_j a^(-p), absorbing the fixed N_j into sigma_j. They add variances
sigma_j^2 a^(6-2p) to the measured Pbar values.

The same one-dimensional Gaussian reader integral remains exact with these
variances added on its covariance diagonal. For fixed resolution p=0,

    TV ~ (2/pi) sqrt(2/pi) |lambda0.mu0|/(sigma_A sigma_C) a^(-4).

More generally it falls as a^(2p-4) for p<2. At p=2 a finite nonzero limit
is possible; for p>2 the detector errors become asymptotically negligible
relative to the growing momentum signal. This is an assumed noise model,
not a fundamental measurement bound or a derivation of detector technology.
It also assumes access to D and exact subtraction of the free field drift.

For lambda0=(.2,0),mu0=(.15,0),sigma_A=sigma_C=.1: at a=100,
TV is 1.5238472e-8 for p=0, .39972478 for p=2, and .91923980 for p=3.
Large-a values concern the exactly specified phase state, not a proven
nonperturbative solution of interacting inflation. Three tests check noise
degradation, the a^(-4) coefficient and the resolution scaling distinction.

## Canonical and spatial caveats

### Quantum-pointer extension of the resolution check

This extension goes beyond discarding information in a classical noisy
readout, but still uses spectral, impulsive instruments. Supply D=d as an
ideal classical register and couple two initially pure Gaussian pointers:

    U_det=exp[-i a^(-3)(g_A p_A P_1 + g_C p_C P_2)].

Their initial position variances are sigma_A^2,sigma_C^2, so momentum
variances are 1/(4 sigma_j^2). The g_j are integrated gains; this is the
short-pulse approximation, NOT a solved finite-duration detector theory.
Tracing the scalars gives a Gaussian random displacement of the pointers.
The sign-dependent displacement cross covariance is

    s c, c=g_A g_C d (lambda0.mu0) a^(-4).

In pointer momentum coordinates P,P', the exact conditional density kernel
is the initial pure kernel times exp[-(P-P')^T C_s(P-P')/2], with
diagonals C_AA=g_A^2 a^(-6)(1/4+a^2|lambda0|^2) and
C_CC=g_C^2 a^(-6)(1/4+a^2 d^2|mu0|^2). This tests all pointer measurements,
not only their positions. At fixed d,

    D_pointer = |c|/(sigma_A sigma_C) + O(a^(-8)).

To derive the coefficient, expand the sign difference as
-2c [P_1,[P_2,rho_0]]. For a product pure Gaussian pointer the two
commutators factorize and each has trace norm 1/sigma_j.
Moreover D_pointer <= |c|/(sigma_A sigma_C) is an all-strength bound:
interpolate the covariance cross term from -c to c, whose density derivative
is -[P_1,[P_2,rho]]. The momentum probability distribution stays the original
product Gaussian throughout. Schatten Cauchy-Schwarz bounds the double
commutator norm by 1/(sigma_A sigma_C). The covariance remains positive
along this interpolation. This is an application of standard norm bounds,
not a new measurement theorem.

With the D register retained, the trace distance is E_D D_pointer(D), so
dominated convergence gives the asymptotic coefficient
sqrt(2/pi)|g_A g_C lambda0.mu0|/(sigma_A sigma_C). Optimal joint quantum
pointer measurements improve on position readout by pi/2 at leading order,
but cannot remove the a^(-4) loss for this apparatus.

For unit gains, d=1 and the parameter values above, a^4 D_pointer tends
to 3. Three tests check the asymptote, blind geometries, quadrature
refinement and the positive position-readout lower bound. Code and JSON:
tensor_pointer_record.py and tensor_pointer_record_results.json.
This remains a specified Gaussian apparatus with two prescribed mode
couplings. It is not a bound on all detectors or a spatial-observer result.

### Subsystem specification

The leading phase U=exp(-i W) can be removed by a joint canonical
transformation. Under the same change, the measured momentum transforms to
U p U^dagger=p+partial W. Since partial W contains B, this changes the
scalar-only instrument algebra. It is not legitimate to transform the state
but hold the apparatus/subsystem fixed and then declare the record absent.
Conversely, neither an arbitrary canonical momentum nor its growing
correlation establishes a realizable gravitational observer.

Do not apply the onsite spatial-phase theorem from BOUNDARY_PHASE_RECORD_GATE
directly to gamma_TT. Its equal-time canonical projector is spatially
nonlocal. A local-looking density gamma_TT (partial zeta)^2 does not prove
factorization into spatial-site unitaries on the constrained Hilbert space.
That theorem retains its original regulated tensor-product assumptions.

## Decision and next gate

Confirmed: allowed noncollinear vertices can transfer sign information into
a joint scalar phase observable, without making any proper scalar subset a
record in the phase model. The leading witness survives full selected-channel
tree exchange. Growing ideal correlations can coexist with a vanishing
fixed-resolution reader. This is measurable computational progress in a
diagnostic, NOT evidence that a common origin of records and spacetime has
been found, nor priority clearance.

Next test: go beyond the impulsive pointer control to a finite-duration detector coupling to the scalar
field/velocity and compare its conditional output states in consistently
transformed canonical descriptions. Determine whether a fixed local coupling
and fixed resources implement the growing-resolution reader. Reject this
branch as common-emergence progress if it merely reproduces the known
inflationary phase-record mechanism on prescribed geometry. No additional
parameter/capacity sweep is justified before that operational test.
