# Native tangent covariance and a common-unitary calibration

Status: partial approximation progress, not an original emergence mechanism.
Predecessor: `FUZZY_SPHERE_SMOOTH_PREPARATION_RESULT.md`.

## What was calculated

`fuzzy_sphere_receiver_covariance.py` evolves the native classical matrix
background and ALL physical linearized fluctuations. It uses the local
derivative of the admitted smooth source preparation, including its inverse
transpose on momenta. Source fluctuations are retained, not replaced by a
prescribed trajectory. Nevertheless, the two conditional Gaussian states
are separate approximations, NOT an exact common quantum evolution.

The source dilates the traceless part of the X3 spectral block S=(2,3).
For N=6 the receiver is R=(4,5). There is no emitter in this calculation.
It measures strain-dependent vacuum covariance, not the earlier mixed
emitter/strain mean response. Initial receiver covariances match exactly.

The receiver pair is q=Tr[A_R(X3) X1], p=Tr[A_R(X3) Pi1]/Tr[A_R^2].
Transport includes the FULL gradient of this nonlinear pair, including the
momentum observable's X3 dependence and normalization derivative. Its
Poisson bracket is one. All tangent columns satisfy linearized Gauss;
their physical symplectic form is preserved. The single-mode covariance
obeys sqrt(det V)>=1/2. Initial receiver V at kappa=1 is diagonal with
entries .0879185007767626 and 10.8597628056686. It is mixed, not a pure
receiver vacuum.

The code optimizes one linear quadrature and its variance threshold. This
is an attainable Gaussian readout, not the quantum Helstrom optimum, nor
a simultaneous measurement of noncommuting quadratures.

## Fixed-input-distinguishability scaling

Use epsilon from `fuzzy_sphere_signal_noise.vacuum_data(kappa)`, fixing the
LEADING displaced-vacuum source squared overlap to exp(-1). The exact
overlap of the initial tangent Gaussians differs slightly because the
source preparation also squeezes. Time tau=kappa*t. At tau=1:

| kappa | epsilon | best quadrature error | advantage over chance |
| --- | --- | --- | --- |
| 4 | .02281435791 | .4933772220 | .0066227780 |
| 8 | .00806609359 | .4976584484 | .0023415516 |
| 16 | .00285179474 | .4991721345 | .0008278655 |

The advantage scales as kappa^(-3/2). This is a fixed-N, finite-time
comparison, not a large-N limit, optimized time search or record budget.

Rescale Y=X/kappa, P=Pi/(N*kappa^2), tau=kappa*t. With native hbar=1,
the dimensionless commutator is [Y,P]=i h, h=1/(N*kappa^3), and the
rescaled Schrodinger equation is i h d_tau psi=Hbar psi. Fixed leading
source overlap requires epsilon=O(sqrt(h)) at fixed N. The measured
covariance-readout advantage has that order. There is no emergent Planck
mass or universal number in this parameter identification.

## The Gaussian pair fails exact common unitarity

`gaussian_chart` reduces the tangent states into ONE fixed local canonical
gauge slice, rejecting centers outside that slice. It does not silently
equate separately chosen frames. A pure Gaussian squared overlap in that
chart is

    F=exp[-(log det(Va+Vb)+delta^T(Va+Vb)^(-1)delta)/2].

Exact common unitary evolution must preserve this overlap. The Gaussian
approximations do not:

| kappa | F(0) | F(2.6) | decrease |
| --- | --- | --- | --- |
| 4 | .3667817778 | .3652589539 | .0015228238 |
| 8 | .3677420669 | .3675509425 | .0001911245 |
| 16 | .3678622668 | .3678383653 | .0000239015 |

The drift scales as kappa^(-3), one extra power of sqrt(h) relative to
the receiver advantage. This is a diagnostic, NOT an upper bound on the
receiver's error relative to the native quantum evolution. Reorthogonalizing
the approximate states would not repair the physics.

An independent N=4 check at tau=.4 gives a drift about .000729696.
Tightening ODE rtol from 1e-8 to 1e-10 changes final F only 4.2e-9.
Thus the drift is not an integration artifact. In the N=6 scaling runs,
canonical errors are at most about 1.1e-8, much smaller than the drift.

Gaussian fidelity is prior technology already cited in
`RECEIVER_RESPONSE_BOUND.md`, not a new measure introduced here.

## A smoother physical measurement

A binary POVM effect E=exp[-q^2/(2 a^2)] has probability
p=sqrt(a^2/(a^2+v)) for a centered normal quadrature with variance v.
For variances v0<=v1, its optimized width is

    r=(v1/v0)^(1/3), a^2=v0*r^2/(r+1).

Equal-prior decision error is (1-|p1-p0|)/2. Implemented and checked
against independent scalar optimization. This trades some signal for a
smooth bounded effect; it is not optimal quantum discrimination.
Smoothness in normalized fluctuation coordinates does not by itself give
a uniform Egorov bound for an h-dependent physical-resolution measurement.

## Why an even measurement can be more accurate than the state

The earlier cubic residual audit already found that leading cubic action
on a centered Gaussian is odd under fluctuation parity. In a moving
canonical frame, write formally

    H_fluct=H2+lambda H3+O(lambda^2), lambda=sqrt(h).

H2 preserves parity; H3 reverses it. For even leading state psi0, the
first Dyson correction psi1 is odd. For a fixed even effect E0,
2 Re <psi0|E0|psi1>=0. If the physical normalized readout is L+lambda B,
where L is linear/odd and B quadratic/even, an even smooth function of
it has an odd first derivative E1, so <psi0|E1|psi0>=0 too.

This gives a first-order cancellation, conditional on an admitted
expansion of state, Hamiltonian, preparation and observable with controlled
remainders. It is not a native finite-time error bound. Possible chart,
tail, ordering and growing-time problems remain to be bounded. It also
does not restrict observers to even measurements or hide source phase.

Expectation errors and state errors are distinct in established
semiclassical analysis. Keller and Lasser's
[Propagation of Quantum Expectations with Husimi Functions](https://arxiv.org/html/1207.7211)
develops corrected expectation propagation. Ohsawa's
[Approximation of Semiclassical Expectation Values](https://arxiv.org/abs/2012.05464)
proves improved position/momentum estimates for a symplectic Gaussian
scheme under its assumptions. Neither result, as reviewed here, proves
our gauge-reduced, fluctuation-resolution measurement bound. No novelty
claim is made for parity cancellation or semiclassical observable estimates.

## Common-unitary calibration, not gravity

`cubic_even_readout_calibration.py` checks the idea in two oscillators:

    H=(ps^2+pr^2+xs^2+xr^2)/2
      +lambda xs xr^2 +lambda^2 (xs^2+xr^2)^2/2.

The quartic stabilizes the cubic potential. The source starts in coherent
positions +/- .7; the receiver starts in the same vacuum. Both inputs
evolve with the SAME Hamiltonian, with all source/receiver quantum modes
inside the truncated Fock basis. The receiver-only effect is

    E=exp[-(xr+.3 lambda xr^2)^2/(2*.25)].

It has identical initial probabilities in the two inputs. Measurement is
evaluated by Gauss-Hermite integration of the wavefunction, NOT by applying
the exponential to the truncated position operator. The latter caused
false convergence and was rejected. Native matrix dynamics is not
approximated by this oscillator model; this is a methodological calibration.

At time1, cutoff18 per oscillator, quadrature order80:

| lambda | exact probability contrast | Gaussian contrast | contrast error |
| --- | --- | --- | --- |
| .08 | .02731755571 | .02744661756 | -.00012906185 |
| .04 | .01372409388 | .01373869683 | -.00001460295 |
| .02 | .00686948449 | .00687126202 | -.00000177752 |

Individual branch errors at .04 are .000742292 and .000727689; at .02
they are .000184973 and .000183195. These are O(lambda^2). Contrast
errors approach O(lambda^3), while the contrast itself is O(lambda).
Global squared overlap .37531109885 is preserved to floating precision.
Fock cutoff14/18 and quadrature80/110 refinements pass the stated tests;
edge probability at cutoff18 is below 1.1e-12 for these runs. Edge weight
alone is not a truncation-error bound. The linear-readout control also passes.

The stronger contrast cancellation has an explicit symmetry in this toy:
global fluctuation parity maps H(lambda) to H(-lambda), the +/- coherent
inputs into each other, and E(lambda) to E(-lambda). Therefore signed
contrast is odd in lambda. Its leading coefficient agrees with tangent
propagation, leaving a cubic discrepancy if the expansion is regular.
Do not transfer that exact symmetry to the full strained matrix model
without checking its preparation and chart terms.

## Decision and next work

UPDATE: `FUZZY_SPHERE_DIRECT_RECORD_RESULT.md` finds an O(1) signal-to-noise
channel in the receiver's own spectral spread. The weakening below is
specific to transverse covariance sensing, NOT an upper bound on receiver
information or a general geometry-versus-record tradeoff.

There is a usable covariance channel at leading semiclassical order,
but it weakens as the fixed-N geometry becomes more classical at fixed
input distinguishability. Public records do not automatically improve
with geometric semiclassicality in this calculation. One weak receiver
is neither redundant public information nor a horizon.

Next admit the native even-effect expansion and estimate its remainder.
Then compare multiple receiver marginals and their correlations under
fixed source distinguishability, rather than multiplying one receiver's
signal by an assumed number of independent samples. The meaningful
question is whether a large-N record-enhancement regime exists, or
whether this branch has geometry without public records. A non-geometric
control and accessible-source-phase test remain mandatory.

Reproduce the new tests with:

    python -m unittest test_fuzzy_sphere_receiver_covariance test_cubic_even_readout_calibration

Full-suite status is recorded in `RESEARCH_PROGRAM.md`.
