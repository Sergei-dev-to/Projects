# Scale protection, physical scalar poles, and internal mass readout

2026-09-07. Reproduced known source cancellation. Not an emergent-spacetime
mechanism or a novelty claim. Four focused verification tests pass.

## Why this calculation

The BMB gate found a nonzero mass vertex on supplied Minkowski spacetime.
The next question was whether scale protection could keep such a source
while allowing the gravitational scale and apparatus to arise together.
A scalar-tensor action permits a concrete check of the source cancellation,
but already supplies geometry. It cannot establish the original aspiration.

Hypothesis tested: a massless scale mode still produces an unscreened
matter response after gravitational mixing is included. Favoring evidence
would be a nonzero massless-pole residue of the physical exchange amplitude.
A finite derivative of a coordinate-frame mass is not sufficient.
Controls: explicit mass breaking, massive shape exchange, invertible field
reparameterization, and positivity of the scalar kinetic matrix.

No public fragments or finite-access instruments are constructed here.
The internal readout statement below concerns only homogeneous scale
changes and dimensionless mass/clock ratios, not redundant classicality.
The coupling is the actual matter mass in the same scalar-tensor action;
no measurement reservoir is added. Free parameters and supplied geometry
are explicit. The proposed difference from prior work is verification of
the source criterion for our candidate selection, not new physics.

## Primary literature scope

- [Ferreira, Hill and Ross, 1612.03157](https://arxiv.org/html/1612.03157):
  read introduction, selected II-III, IV.1-IV.3 and V. Scale-invariant
  scalar-tensor matter can lose its nonderivative dilaton source. Their
  treatment includes fermions, gauge fields, higher-derivative operators,
  and a proposed scale-invariant renormalization prescription. We do not
  infer an all-orders UV completion or cancel ordinary anomalies merely
  by changing the name of a renormalization scale.
- [Bamber, 2210.06396](https://arxiv.org/html/2210.06396): read II.1 and
  the exchange construction in IV-V; selected VI, not all loop terms.
  Its tree amplitude uses full mixed propagators and vertices, with frame
  invariance. This is direct prior art for the cancellation being tested.
  The metric and the local field action are supplied, not reconstructed
  from public quantum records.

## Independent two-field check

Use signature (-+++), four spacetime dimensions, and the Jordan action

```
S = integral sqrt(-g) [F(phi,h)*R/2 - ((partial phi)^2+(partial h)^2)/2 - V]
    - sum_A integral m_A(phi,h) ds_g
F = xi*phi^2 + zeta*h^2
V = lambda*(h^2-a^2*phi^2)^2
m_A = y_A*h + m0_A.
```

xi,lambda>0 and zeta>=0. The vacuum is (phi,h)=(r,a*r), r>0,
with V=0. Point particles are dilute probes of this vacuum. A nonzero m0
explicitly breaks scale symmetry; its vacuum loop corrections are not
included in the control. This is a tree effective theory, not a complete
microscopic unitary regulator.

With g_E=(F/M_P^2)*g, the correctly normalized point-particle mass and
scalar kinetic metric are

```
m_E = M_P*m/sqrt(F)
K_ij = M_P^2 [delta_ij/F + (3/2)*(partial_i F)*(partial_j F)/F^2]
U_E = M_P^4*V/F^2.
```

K is positive definite in the stated domain. Set M_P=1 in the code.
At the vacuum, let H=Hessian(U_E), j=gradient(m_E), and v=(phi,h).
Scale invariance gives H*v=0 and, for m0=0, j dot v=0, by homogeneity.
Crucially, v^T K v>0: the zero mode is a physical propagating scalar,
not a zero-norm gauge direction removed from the theory.

The static Euclidean exchange kernel is

```
A(k^2) = j^T (k^2*K+H)^(-1) j
       = sum_n (j dot e_n)^2/(k^2+mu_n^2)
H e_n = mu_n^2 K e_n,  e_n^T K e_m = delta_nm.
```

The massless residue is (j dot v)^2/(v^T K v)=0, including kinetic mixing.
The shape-mode pole generally remains. Numerically, at
r=1,a=.3,xi=.7,zeta=.2,lambda=.4,y=.8:

```
mu^2 = [0, .422498098]
residues(m0=0) = [roundoff below 3e-34, .640743014]
residues(m0=.2) = [.00741015, .65352399].
```

For the explicit-mass control, j dot v=-m0/sqrt(F), so the massless
residue is strictly positive. Direct inversion and generalized spectral
decomposition agree across momentum scales. Congruence-transforming K,H
and transforming j with an invertible field-coordinate change leaves the
kernel unchanged. This last check tests scalar reparameterization, not
independently the full spacetime Weyl transformation of the Jordan action.

## Internal readout and limits

Along a pure scale orbit, every degree-one mass divided by sqrt(F) is
constant. The same holds for a clock gap generated from such masses and
fixed dimensionless couplings. Comparing two such clocks gives no record
of the constant orbit parameter r. Holding a Jordan-frame clock fixed
while changing all other masses would introduce a reference absent from
this comparison. A common rescaling of a complete Hamiltonian H=s H0
also gives the same evolution at equal internal phase tau=s*t. This is
a conditional operational statement, not an autonomous clock construction.

The absence of a massless static matter pole does NOT imply that all
dilaton states are inaccessible or that information is lost. Gradients,
time dependence, dilaton stress energy, higher-derivative interactions,
explicit symmetry breaking, and additional fields can change the readout.
Nor does the cancellation remove the ordinary metric gravitational force.
It is not an argument that gravity needs classical sources.

The fixed-background BMB result is unchanged: it has no dynamical F*R
mixing to perform this cancellation. A global change of units, a physical
local mass perturbation on Minkowski space, and a field redefinition in a
scalar-tensor theory are three different operations.

## Decision for the original program

Do not promote a protected scalar zero mode into a common geometry/record
mechanism solely because a constituent mass depends on it. Verify the
physical pole and actual readout first. This cancellation is already known;
more two-field sweeps would not advance the original goal.

The recent gates expose proposal-specific failures, not a general theorem:
internal phases can lack static mass sources; the BMB amplitude is unstable
at finite N; and this covariant scale mode decouples from the tested source.
These facts do not combine into a universal source/protection no-go.

Return candidate selection to unitary models with dynamical spatial
organization and physical outgoing record carriers. Any matrix-scattering
continuation must differ from the retired Gaussian-valley/protective-meter
calculations and from known D-particle spacetime-uncertainty results before
new simulation is justified.
