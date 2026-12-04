# Berry shift: same rays, geometry prescription, and compensation

Status: audited diagnostic, not an original emergence mechanism. The central
phase/geometry ambiguity and a compensating construction already appear in
the author's follow-up. Do not present this as an overlooked published flaw.

## Primary-source scope

Viennot [2106.01913](https://arxiv.org/html/2106.01913), Sections II-III,
IV.1 and Appendix A, supplies Hermitian coordinate operators, localized
zero-mode states, an embedding metric and an adiabatically driven probe.
Berry connection is identified with shift. Weak adiabaticity assumes suppressed
transitions of the spatial state while permitting spin transport; it does
not establish redundant environmental records. Decoherence and comparison
with other probe types remain open questions in the conclusion.

PDF [v2](https://arxiv.org/pdf/2106.01913v2), page 20, equation 120 was
rendered and visually checked. The unversioned HTML uses equation 138 for
the same plane metric. Do not conflate those equation numbers. We use its
positive mixed-term convention below. A contrary sign in an earlier
general expression is immaterial to the curvature contrast.

The later [2305.15095v2](https://arxiv.org/html/2305.15095v2), Section 3.3,
Property 8, and Section 5.1.2, explicitly handles internal phase changes.
Property 9 compensates them with time-dependent spatial coordinates and
transformed spatial metric. Example 4 already changes a flat plane metric
to a reduced Painleve-Gullstrand metric using a radial phase, while noting
that compensation preserves flatness. PDF pages 35-36 were read; page 36
was also rendered and viewed. Its shift convention is opposite to ours.
The same section interprets the quantum-information measurement through
probe misalignment and time lag, rather than directly measured proper time.

This follow-up defeats any novelty claim for the central counterexample.
Our quadratic-phase calculation and fixed-setting control below are an
independent reproducible audit, not a priority claim.

## Independent calculation: the bare map

Use oscillator coherent states on the plane, with alpha=x+i*y and spin up.
In dimensionless coordinates,

```
P(u) = |0,alpha><0,alpha|,        gamma = I_2
A = (-y,x),                     chi = kappa*(x^2+y^2)/2
|Lambda_kappa> = exp(i chi)|Lambda>
A_kappa = A + grad chi = (kappa I + J)u
J = [[0,-1],[1,0]]
g[A] = dt^2 - |du - A dt|^2.
```

P, mean coordinates and every fixed-operator Born probability are unchanged.
The curvature of the Berry connection is unchanged: dA=2 dx wedge dy in
this explicit normalization. Closed overlap products are invariant too.
For any open adiabatic path, the extra connection integral chi(end)-chi(start)
cancels the eigenvector's endpoint phase, leaving only the initial global
phase. This is a representation change, not an applied phase gate.

Now set z=exp(-kappa*t) R(-t)u. Direct pullback gives

```
g[A_kappa] = dt^2 - exp(2*kappa*t)*(dz_1^2+dz_2^2)
Ricci = -2*kappa^2*g
R_LC = -6*kappa^2.
```

Convention: signature +--; R^r_smn = partial_m Gamma^r_ns minus
partial_n Gamma^r_ms plus the corresponding connection products.
The base kappa=0 is Minkowski in rotating coordinates. Nonzero kappa gives
a 2+1-dimensional de Sitter patch. They are not diffeomorphic metrics.
This is not a claim about the paper's independently supplied torsionful
connection. Levi-Civita scalar curvature is an invariant of the metric
regardless of whether another connection is also specified.

Thus the bare map with fixed point labels, clock and spatial metric is not
a map from quantum rays to spacetime metrics modulo diffeomorphisms.
No physical scale can be inferred from arbitrary kappa.

## Independent calculation: compensation works

Implement the follow-up's repair, with signs adapted to our convention.
Let v=exp(kappa*t)u. On each leaf the transformed spatial metric is
gamma_v=exp(-2*kappa*t)I and the rephased Berry covector is
A_v=exp(-2*kappa*t)(kappa I+J)v. The repaired metric is

```
g_repaired = dt^2 - exp(-2*kappa*t)*|dv-(kappa I+J)v dt|^2.
```

Pulling this back with v=exp(kappa*t)u gives exactly g[A], not g[A_kappa].
We verify this identity symbolically. Hence the bare counterexample does
NOT refute the compensated rule. Spatial metric and inter-leaf identification
must be transformed together; leaving them fixed is a different operation.

This repair is known prior art. It is not a unitary process that creates
public records, determines a physical clock, or derives gravitational
backreaction. Those are additional questions, not consequences of the
coordinate identity.

## Independent calculation: what changed in the measurement?

For the actual plane Dirac probe D_b, the spin-up coherent state centered
at u obeys

```
<D_b> = 0,             <D_b^2> = |u-b|^2.
```

This follows directly by applying its lower off-diagonal oscillator operator
a-(b_x+i*b_y) to |alpha>. A scalar rephasing leaves the result unchanged.
But choosing b=u-A_kappa*dt changes the probe's physical setting.
At u=(.4,.3), kappa=.8:

```
same probe setting, either phase:    <D_b^2> = .25*dt^2
new setting selected using A_kappa: <D_b^2> = .41*dt^2.
```

An exact oscillator identity and a converged 48-level numerical check agree.
The latter checks probabilities, not the exact infinite-dimensional CCR.
The observable difference comes from different b, not from different rays.
This does not deny that a specified moving apparatus is physical. It denies
that merely choosing b through a phase-dependent prescription derives a
different physical geometry of an unchanged preparation.

If the probe position itself is quantized, an uncompensated position-dependent
phase on the TOTAL wavefunction can instead change momentum. That is a
different state preparation. A change of the fast eigenvector basis requires
the slow amplitudes to transform inversely to represent the same total state.
The present fixed-path calculation does not decide a dynamical backreaction
problem with such physical phase preparation.

## Program consequence

No common transition is demonstrated here. The useful selection rule is:
require a specified preparation, probe Hamiltonian, clock and receiver
observables before identifying a phase or control parameter with geometry.
Then test that the inferred geometry survives all representation changes
that leave those data physically equivalent.

Retire further arbitrary phase-to-horizon examples. Next inspect whether a
physical, dynamical reference degree of freedom is supplied in this family
of proposals, with independently predicted probe response and record access.
Do not simply add a compensating scalar and call standard gauge covariance
an emergence mechanism. The next candidate must close an operational gap
not already tested by the earlier matrix BO or pairing-sign benchmarks.

## Reproduction

```
python berry_shift_gauge_gate.py
python -m unittest test_berry_shift_gauge_gate -v
```

Eight tests cover projectors, overlap holonomy, connection transformation,
adiabatic endpoint compensation, curvature in two coordinate systems,
coordinate repair, and fixed versus changed measurement settings.
