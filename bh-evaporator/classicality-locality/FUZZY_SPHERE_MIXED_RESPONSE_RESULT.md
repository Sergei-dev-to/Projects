# Evolving geometric strain and intrinsic transmission

Date: 2026-09-07. Status: verified native classical mixed response. No quantum
record formation, universal transition or original mechanism established.

## Experiment and scope

Use the same flux-only three-matrix Hamiltonian as the earlier work. At the
classical N=6 sphere kappa=alpha=1, divide the ordered X3 eigenvalues into
emitter E=(0,1), strain S=(2,3), and receiver R=(4,5). With

    A_J(X3) = P_J X3 P_J - Tr(P_J X3)/rank(P_J) * P_J,

the source strain changes X3 by the local eigenvalue-dilation flow

    X3(epsilon) = X3 + (exp(epsilon)-1) A_S(X3).

The emitter changes X1 by eta*A_E(X3). The receiver measures
O_R=Tr[A_R(X3) X1]. All momenta initially vanish. These are configurations
and intrinsic operations in one fixed Hamiltonian, not three Hamiltonians
or an externally pinned deformation. The strain evolves during transmission.

In the gapped spectral sector, the strain flow leaves all eigenvectors and
the E/R eigenvalues unchanged. It therefore leaves A_E and A_R unchanged.
The emitter does not change X3. Disjoint block supports give identical
initial receiver readout and commuting restricted source/receiver operations.
The strain preserves matrix tracelessness. Finite preparations and the
trajectory diagnostics verify that the tested configurations stay gapped.

These facts admit the CLASSICAL preparation. A globally defined self-adjoint
quantum strain generator using hard rank projectors has not been established.
Do not infer it merely from the finite-sector flow or from Gauss conservation.

## Two independent computations

`fuzzy_sphere_mixed_response.py` calculates

    C(t) = partial_epsilon partial_eta O_R[X(t;epsilon,eta)] at epsilon=eta=0.

First, four full nonlinear trajectories with independently signed preparations
give the central mixed difference. Second, matrix-valued variational equations
about the stationary unperturbed sphere evolve

    u'' = -K u,   v'' = -K v,
    w'' = -K w - D^2(gradient V)[u,v],

with u(0)=A_S in species3, v(0)=A_E in species1, w(0)=0 and zero velocities.
The force derivative is evaluated exactly by polynomial polarization of the
native Hessian. The measured response includes BOTH contributions

    C(t) = D O_R[w(t)] + D^2 O_R[u(t),v(t)].

The spectral readout Hessian is calculated from first and second divided
differences of P(X3) and P(X3)X3, including derivatives of the block mean.
It agrees with finite differences of the independently derived gradient,
is symmetric in its arguments, and is invariant under simultaneous gauge
rotation of the background and perturbations.

| t | Variational C(t) | Four trajectories, epsilon=eta=.002 |
|---:|---:|---:|
|.1|8.79037989e-9|8.79224078e-9|
|.2|1.94770623e-6|1.94772231e-6|
|.4|2.63520177e-4|2.63520228e-4|
|.6|1.45317188e-3|1.45317367e-3|

The displayed finite run has maximum energy drift2.24e-13 (common N omitted
from energy), maximum Gauss residual1.71e-15, and minimum X3 eigenvalue gap
.998002. Tests also halve both preparation amplitudes and tighten integration
tolerance. Initial values vanish. This comparison tests the native nonlinear
equations rather than just consistency of two quadratic truncations.

## The early-time cancellation

Taylor recursion in the variational equations and the spectral Hessian gives

| Power | Dynamical term | Readout term | Total |
|---:|---:|---:|---:|
|0,2,4|0|0|0|
|6|.05|-.05|0 to numerical roundoff|
|8|-.382142857143|1.303571428571|.921428571429|

Thus the verified floating-point series begins as C(t) approximately
(129/140)*t^8 + O(t^10). The rational identification is numerically verified,
not an independent symbolic proof. It is specific to these operators,
normalizations, source profile, matrix size and background; it is not a
universal dimensionless number. The unstrained E-to-R response starts at
-t^6/5. No exact finite-speed cone is inferred from these finite-size tails.

At t=.6, the dynamical contribution is -.0008792494 whereas the readout
contribution is +.0023324213. Omitting the latter gives the wrong sign and
wrong first nonzero time power. The split is representation dependent;
the complete specified observable response is the physical comparison.

This corrects an overly broad sentence in the previous checkpoint. LINEAR
canonical response of a quadratic Hamiltonian is state independent, but
nonlinear readouts can show state dependence even with quadratic dynamics.
Keeping only the readout term is not automatically an admissible gauge-theory
control, either: dropping the mixed force term can violate second-order Gauss
relations. A nonzero component alone is not evidence for changed geometry.

## What this does and does not contribute

There is now an explicit intrinsic three-region comparison in which a
geometric strain changes later transmission without a different initial
receiver value. Its first measured effect depends on the same nonlinear
matrix interactions and operator corrections omitted by the pair model.
That makes it a better starting observable than ordinary global-radius sensing.

However, nonlinear transmission through a deformed medium is standard physics.
No quantum source, redundant receiver records, loss of accessible phase,
transition to locality, or GR-like dynamics has been demonstrated. The
background sphere, clock and flux remain supplied. A positive mixed response
does not establish that classicality and geometry emerge by a common mechanism.

## Literature audit

The model's nonlinear fuzzy-sphere dynamics are longstanding prior:
[Jatkar et al.](https://arxiv.org/html/hep-th/0110172), previously used for the
physical fluctuation spectrum. The specific numerical coefficient above has
not been matched to a paper, but that is not evidence of significant novelty.

Nested-commutator nonlinear response and gauge-consistent comparisons are
also established: [Rostami et al.](https://arxiv.org/abs/2102.04425).
Its abstract was checked; HTML body retrieval subsequently timed out, so no
new claim of reading or reproducing its detailed identities is made here.

A newly located related paper,
[Hrmo et al.,2609.00328v1](https://arxiv.org/html/2609.00328), studies metastability
and accretion in a three-matrix ensemble. Introduction and Section2 were read,
along with displayed subsequent discussion. Its metastability is defined
using Hamiltonian Monte Carlo steps in a zero-dimensional matrix integral.
Those steps are not unitary physical time. It is relevant geometric-phase
prior, not a supplied common mechanism of quantum records and causal dynamics.

## Next admission before a quantum calculation

Replace hard spectral-rank projectors with smooth disjoint windows and define
complete, gauge-equivariant preparation flows on the unreduced traceless
matrix configuration space. For a nonnegative smooth source window f_S,

    A_S = chi(Tr f_S) f_S(X3) [X3 - mu_S I],
    mu_S = Tr[f_S(X3) X3]/Tr f_S(X3),

where chi vanishes smoothly near zero denominator. A compact window bounds
the strain velocity and preserves trace. The source flow changes only
eigenvalues in its own support; disjoint receiver windows should remain
unchanged. This needs verification, including behavior outside the plateau.
On the plateau containing the reference eigenvalues it can reproduce the
rank-projector calculation and all its local derivatives.

A complete smooth flow Phi_epsilon induces the usual Jacobian-weighted
unitary pullback on Cartesian wavefunctions. Gauge equivariance preserves
singlets. This would admit a quantum preparation without an arbitrary chart
boundary condition; it would NOT by itself calculate quantum transmission.

NEXT: implement and verify that preparation, then estimate receiver signal
against native vacuum fluctuations at fixed source distinguishability and
controlled perturbation size. Only then choose a quantum approximation that
retains the cubic channels and test multiple receivers and accessible phase.
Do not spend a large calculation on a classically detectable signal that is
below the approximation error or is present in the initial state.

## Reproduction

    python fuzzy_sphere_mixed_response.py
    python -m unittest test_fuzzy_sphere_mixed_response

Five new focused tests pass in7.548s. A broader focused run is recorded in
RESEARCH_PROGRAM.md. No full quantum evolution has been added in this step.
