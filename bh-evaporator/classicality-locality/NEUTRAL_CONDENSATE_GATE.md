# Neutral condensate: geometry lifetime and the actual fluctuation dynamics

2026-09-07. Diagnostic completed. No common-emergence mechanism established.

## Proposal and scope

Belenchia, Liberati and Mohd [1407.7896v2](https://arxiv.org/html/1407.7896)
derive a conformal acoustic metric and a sourced Nordstrom equation for a
real, massless condensate background. Read II-VI and parts of appendices A-C.
They acknowledge that the background is special and leave its further
characterization open. These assumptions are not a new criticism discovered
here. [Liberati's 2016 CERN slides](https://indico.cern.ch/event/469723/contributions/2208861/attachments/1300149/1944616/CERN-EG-2016.pdf)
also explicitly identify neutrality and the inherited Minkowski causality
(relevant search excerpt checked, not the full deck).

This gate reconstructs the physical homogeneous background, rather than
assuming a nonzero stationary amplitude. It asks whether weak coupling or
a large amplitude produces a long-lived geometric regime measured against
the SAME theory's massive excitation scale. It does not compute public
records, derive spatial locality, or test every inhomogeneous solution.

## Charged equilibrium is not the real neutral branch

Our reconstruction uses natural units and the physical field varphi:

```
ddot(varphi) - Laplacian(varphi) + m^2*varphi
    + 2*lambda*|varphi|^2*varphi = 0.
```

The stationary grand-canonical field phi=A corresponds to
varphi=A*exp(-i*mu*t), where A^2=(mu^2-m^2)/(2*lambda). It solves the
equation and carries charge density 2*mu*A^2. A real homogeneous field has
zero charge. A nonzero real constant is NOT a solution when m^2>=0 and
lambda>0. A time-dependent real solution is perfectly possible, however.

Independently linearizing around the charged equilibrium gives

```
omega_+/-^2 = k^2 + (3*mu^2-m^2)
             +/- sqrt((3*mu^2-m^2)^2 + 4*mu^2*k^2).
c_sound^2 = (mu^2-m^2)/(3*mu^2-m^2).
```

For m=0 its low-energy sound speed squared is 1/3, not one. The phase
rotation used to remove mu from the equation does not remove the charge
or its dynamical consequences. The tests check both the background
residual and this dispersion polynomial. This is standard finite-density
physics, not a new result.

## A valid homogeneous neutral solution

For m=0, take a(0)=A>0, a'(0)=0. Then

```
a'' + 2*lambda*a^3 = 0
a'^2 + lambda*a^4 = lambda*A^4
a(t) = A*cn(sqrt(2*lambda)*A*t | 1/2)
t_zero = K(1/2)/(sqrt(2*lambda)*A).
```

The last parameter is the elliptic parameter, not the elliptic modulus.
An independent second-order ODE integration agrees over a full cycle for
three amplitude/coupling choices. For A=lambda=1, t_zero=1.311028777146.
There is no phenomenological friction or stochastic collapse in this test.

With metric g=a^2*eta (normalization scale one), the geometric rest mass
is M_geo=2*sqrt(lambda). Restoring a normalization scale M0 changes these
to g=(a/M0)^2*eta and M_geo=2*sqrt(lambda)*M0; the products below are
unchanged. Proper time for comoving curves is d(tau)=a*dt/M0 before zero.

Our exact timescale calculation is

```
integral_max_to_zero M_geo*d(tau) = pi/2
integral_max_to_a/A=r M_geo*d(tau) = arccos(r^2).
```

Between consecutive zeros the integrated rest frequency is pi. Increasing
A or weakening lambda does not increase this dimensionless interval.
Numerical quadrature confirms it down to lambda=1e-5. This is NOT a count
of states or a universal classicality threshold. Nor is it a demonstrated
particle clock: the background is nonadiabatic, so instantaneous rest
frequency need not track a freely evolving wavepacket's actual phase.

Independently of this homogeneous specialization, the source-free conformal
equation and the excitation mass give R/M_geo^2=-3 in the massless quartic
model. There is no tunable scalar-curvature/Compton-scale hierarchy here.
That does not invalidate QFT on this geometry, forbid high-frequency probes,
or prove that no composite rods/clocks could exist in an extended model.

## Scalar curvature alone misses the degeneration

On this homogeneous solution, R=6*a''/a^3=-12*lambda is constant, but

```
R_abcd R^abcd = 12*[(a*a''-a'^2)^2 + a'^4]/a^8.
```

Since a crosses zero with nonzero velocity, this invariant diverges as
(t-t_zero)^(-8). At A=lambda=1:

| t/t_zero | R | Riemann squared |
| --- | ---: | ---: |
| .9 | -12 | 2.7505283e8 |
| .99 | -12 | 2.7498782e16 |
| .999 | -12 | 2.7498781e24 |

This is a degenerating conformal metric, not a demonstrated causal horizon.
The laboratory field evolution continues. A claim that a horizon hides
quantum information would require an actual accessible algebra and records,
neither of which follows from this metric zero.

## Canonical fluctuations and direct prior art

Writing varphi=a+chi_1+i*chi_2 gives the nonsingular canonical equations

```
chi_1,k'' + [k^2+6*lambda*a^2] chi_1,k = 0
chi_2,k'' + [k^2+2*lambda*a^2] chi_2,k = 0.
```

The fractional fields psi_i=chi_i/a used in the geometric representation
instead become singular near a zero. The numerical fundamental matrices
for chi remain finite and have determinant one across the zero. This
checks the linear Hamiltonian evolution, not nonlinear backreaction or
the validity of a small-fractional-fluctuation expansion at the crossing.

In z=sqrt(2*lambda)*A*t, kappa^2=k^2/(2*lambda*A^2), the equations are
X''+[kappa^2+q*cn(z|1/2)^2]X=0 with q=3,1. These are EXACTLY the known
Lame preheating equations. [Greene et al., hep-ph/9705347](https://arxiv.org/html/hep-ph/9705347),
read III and relevant IV-VII, supplies the instability bands and numerical
exponents. Our direct integration reproduces them:

| Channel | Instability band, kappa^2 | Example exponent per z |
| --- | --- | ---: |
| transverse, q=1 | (0,1/2) | .146454543836 at .25 |
| radial, q=3 | (3/2,sqrt(3)) | .035696464589 at 1.6 |

Thus neither the oscillation nor parametric amplification is new. Known
preheating equations also do not establish redundantly accessible records.
Global unitarity or global purity alone would not disprove such records;
no record claim in either direction is being made from this calculation.

## An explicit exception to a general lifetime claim

A spatially varying static real solution exists on z>0:

```
a(z)=1/(sqrt(lambda)*z)
d_z^2 a - 2*lambda*a^3=0.
```

Its metric is a Poincare AdS patch with R=-12*lambda. It does not repeatedly
cross zero in time. Its laboratory gradient-plus-potential energy density
is 2/(lambda*z^4), singular at z=0. A cutoff region can be maintained by
boundary data; this is different from an autonomous finite-energy uniform
condensate. The residual, curvature and energy density were checked with
SymPy. On a periodic spatial domain a static solution without sources obeys
integral[(grad a)^2+2*lambda*a^4]=0 and is zero. Appropriate decaying
finite-energy data give the same integration-by-parts restriction.

The conclusion is therefore limited: the simplest autonomous homogeneous
neutral branch does not supply a parametrically long-lived, slowly varying
massive-matter geometry. Boundary-supported or different microscopic models
are not excluded. The source/trace identity itself is not refuted.

## Reassessment and next physical possibility

Our recent comparison has separated three things that were being merged:
masslessness of a field, its sourcing by matter, and stability of its
physical background. Neither a formal Poisson operator nor a geometric
rewriting establishes the latter two, still less public classical records.
Retire further homogeneous neutral-condensate sweeps as the main route.

A scale-symmetry mode could evade the phase/amplitude dichotomy: a flat
direction need not be an internal phase, and matter masses may respond to
it. This is the familiar dilaton possibility, not a new framing to claim.
A concrete low-dimensional benchmark is the Bardeen-Moshe-Bander large-N
vector model. Before assigning it a geometry or attaching record carriers,
read its finite-N status: recent primary work 2502.07880 and 2001.07682
gives important qualifications. Follow-through read the introduction and
selected IV.1-IV.2 equations/discussion of
[2502.07880v2](https://arxiv.org/html/2502.07880): at leading order a flat
mass direction exists at the special coupling, but their next-order
potential contains a mass-cubed logarithm and selects zero dynamical mass.
They explicitly do not obtain a finite-N continuation of the flat direction.
The ring-diagram derivation and comparison with 2001.07682 remain to read;
do not promote either paper's abstract to a universal nonexistence theorem.
No new dilaton simulator has been started.

Next gate: establish a stable physical collective mode, its nonzero
mass-source vertex, and whether that mode survives at finite N. A negative
answer should end this route before a record-capacity simulation. A positive
answer would justify testing records carried by the same microscopic fields,
with physical access stated. Laboratory spacetime remains supplied.

Verification: `python neutral_condensate_gate.py`; seven focused tests pass.
Full repository suite: 604 tests in 39.210 s. No novelty priority is asserted
for the timescale application; broader literature audit remains incomplete.
