# I1 continuation: intrinsic trajectory-shape records

2026-09-06. Status: relational asymptotic observable and readout calculation.
No physical apparatus, persistent public memory, new spacetime or original
common-emergence mechanism has been established.

## What this tests

The previous optimal POVM was not a demonstrated geometric measurement.
Here the same flat-JT packets are read through a specified intrinsic
three-particle trajectory observable. No reference is made nongravitating,
and the observer's own scattering phase is retained. This is still an
asymptotic observable, not a localized detector construction.

The exact S-matrix, geometric delays, Gaussian packet broadening and
decoherence are prior results. In particular,
[1205.6805 section 5](https://arxiv.org/html/1205.6805) already discusses
the external-interferometer/classical-quantum-cut difficulty. We do not
claim those connections as new. Kinematic rotations/hyperangular variables
also have extensive few-body prior art; [1701.04684](https://arxiv.org/abs/1701.04684) is a source lead whose
abstract, not full derivation, has been checked. Precise priority of the
equal-charge readout/precision dependency below remains unresolved.

## A Poincare-invariant asymptotic observable

Use the already defined labeled three-particle energy-shell coordinate
phi, with p_i=p_i(r,B,phi), total energy m*r*cosh(B) and momentum
m*r*sinh(B). On asymptotically free trajectories define

    J = -sum_i x_i * partial_phi p_i.

Under a common shift x_i -> x_i+a+v_i*t, J is invariant because

    sum_i partial_phi p_i = 0,
    sum_i v_i partial_phi p_i = partial_phi E_total = 0.

For a boost of rapidity b, the zero-time trajectory intercept and momentum
tangent transform oppositely:

    x_i' = x_i / (cosh(b)+v_i*sinh(b)),
    partial_phi p_i' = (cosh(b)+v_i*sinh(b))*partial_phi p_i.

Their product, and hence J, is unchanged. This is a property of relative
free worldlines, not their origin or an assumed external classical clock.
The test checks both charge tangencies, the analytic shell derivative
against finite differences, and all three transformations.

In the flattened shell measure used to define our packets, the quantum
operator is J=-i*partial_phi on periodic functions. Its standard periodic
H^1 domain makes it self-adjoint with integer spectrum. Before flattening
a measure mu(r,phi)dphi, the operator is

    -i*(partial_phi + (partial_phi log(mu))/2).

Total E and P are independent of phi; the boost shifts B and leaves the
invariant shell measure and phi unchanged. Thus this internal observable
commutes with the asymptotic Poincare generators. Its bounded spectral
projections act on the top-hat packet states even though those states are
not in the domain of J itself. We claim no finite J variance for them.

The chosen parametrization of the internal shell matters: this is ONE
relational observable, not a unique spacetime metric or universal geometry.
Joint access to a fragment's three trajectories has not been implemented
by a finite spacetime apparatus.

## An exact finite coarse graining, without Fourier truncation

Measure the residue of the integer J modulo four. Let T=exp(i*pi*J/2).
The four spectral projections are

    E_r = (1/4)*sum_{k=0}^3 exp(-i*pi*r*k/2)*T^k, r=0,1,2,3.

The packets occupy equal windows of half-width w<pi/4 centered at pi/2
and pi. Translation by pi gives disjoint support. Translation by pi/2
has only the overlap of the two occupied windows, denoted

    a = integral_{-w}^w rho(pi+delta, pi/2+delta) d(delta).

Therefore the complete probabilities, with no omitted outcome or tail, are

    p_r = [1+2*Re(exp(-i*pi*r/2)*a)]/4.

For conditional overlaps a_0,a_1, their total-variation distance is

    D = (|Re(a_0-a_1)|+|Im(a_0-a_1)|)/2.

Positivity follows from the spectral projections, not clipping numerical
probabilities. An independent full four-sector translation matrix verifies
the formula. This is not a two-state Hadamard installed as an apparatus.

An important limitation of this coarse graining is D<=1/sqrt(2), since
|a_s|<=1/2. It cannot yield arbitrarily reliable single-fragment records,
even for ideal opposite phases. Consequently a poor result is NOT a bound
on all geometric observables or all physical readers. The ideal zero-offset
opposite-phase pair has D=.5; an incoherent mixture is uniform.

## Self-gravity and energy-blind readout

The previous effective states compensated the known observer self phase
separately in each charge fiber. J modulo four does not do that. Its
probabilities instead average the uncompensated overlaps over the coherent
COM packet's charge distribution. Source-only phases cancel in the trace;
separated inter-observer phases remain independent of internal angle and
therefore do not affect these probabilities.

The direct integral uses the FULL sinh scattering phase. It agrees with
the independently computed density-matrix integral using the residual
exp(-abs(rapidity difference)) kernel. This checks that the signal is not
an artifact of the residual-phase subtraction.

For a fixed charge fiber, self-scattering is a common unitary and cannot
reduce the optimal trace distance. The tests check that fact. The decrease
after charge averaging is a restriction of this energy-blind readout, not
information destruction by self-gravity.

## A calculable preparation/readout precision scale

Let r=3+epsilon, and m be each observer particle's rest mass. At the two
window centers, the self-phase gap is exactly

    Delta_self(r) = ell^2*m^2/4 * [sqrt((r-3)(r+3)(r-1)(r+1))
                                  -(r+1)^(3/2)*sqrt(r-3)].

Near threshold it is -(2-sqrt(3))*ell^2*m^2*sqrt(epsilon). The center at
phi=pi contains two equal velocities, giving a cusp in the self phase:

    Delta_self(r,delta) = Delta_self(r,0) + b(r)*|delta| + O(delta^2),
    b(r) = ell^2*m^2*sqrt(3)*q/sqrt(1+q^2),
    q = sqrt((r-3)(r+3)(r-1)(r+1))/(4*r).

For flat narrow packets in r and delta, linearizing this gap gives the
self-phase visibility factor, up to its constant center phase,

    V_self ~ sinc(Delta_self'(r)*Delta_r)
             * exp(i*b*w/2)*sinc(b*w/2),

where sinc(x)=sin(x)/x. This is a local approximation, not a rigorous
bound or the full source-dependent readout. Its two controlling scales are

    kappa_r ~ -(2-sqrt(3))*ell^2*m^2*Delta_r/(2*sqrt(epsilon)),
    kappa_phi ~ ell^2*m^2*sqrt(epsilon)*w/2.

The exact center gap, derivative and cusp coefficient are independently
checked against the original scattering phase. The m^2 scaling is exact
for this specified self-phase/readout, unlike a claimed universal onset
of classicality. Both precision requirements can be relaxed by a different
preparation or charge-dependent readout; those alternatives have costs
that have not been derived here. The mechanism is ordinary unitary phase
dispersion, not stochastic collapse.

## Numerical audit

The first unsplit Gauss calculation FAILED convergence: the heaviest
observer's D changed from .0537 to .0366 when increasing angular and charge
nodes. Those values are not accepted as converged results. The cause was
the self-phase cusp and insufficient resolution of its r dependence.
The current implementation splits each observer window at its center and
uses separate convergence controls for source and observer charge packets.

The generated scattering_shape_results.json contains all four-outcome
probabilities, direct/density checks and quadrature resolutions. Numerical
refinement is a convergence check, not interval-certified integration.
There is no Fourier-tail approximation in these four-outcome probabilities.

Final refinement gives errors (.48081446,.29080739,.48095732), with the
largest change from the preceding quadrature about 6e-7 in error. The
full-sinh direct integral agrees with the residual-kernel density method
within 1e-14. The heavy-fragment phase scales are kappa_r=-5.48448 and
kappa_phi=2.05602, explaining substantial dispersion for this readout.

IMPORTANT FOLLOW-THROUGH: SCATTERING_PARITY_RECORDS.md changes the two
observer windows to a parity-related pair. Their self-phase difference
then vanishes exactly, and an intrinsic parity readout gives three good
records. The m^2 precision cost here is therefore NOT unavoidable.

This calculation can establish a finite, specified relational record and
its precision dependence. It cannot establish that such an observable is
redundantly accessible to localized observers, nor that spacetime emerges
when those records become classical. Those remain the program's aims.
