# Finite apertures do not inherit boundary independence

Status: checked free-field observable calculation. No source-to-pointer
channel, emergent spacetime, or priority claim. This tests a physical
assumption needed to apply `GRAVITATIONAL_MEMORY_RECORD_BUDGET.md` to
real observers, rather than treating that boundary result as the goal.

## Observable and normalization

Work in Minkowski space, c=1, with the physical dimensionless TT metric
perturbation h_ij and action

    S_TT = (64 pi G)^-1 integral d^4x
           [(partial_t h_ij)^2 - (grad h_ij)^2].

In a polarization basis e^lambda with e^lambda:e^lambda'=delta_lambda,lambda',

    h_ij = sqrt(32 pi G hbar) sum_lambda integral d^3k
       e_ij^lambda(n) [a_lambda(k) exp(-i omega t+i k.x)+h.c.]
       / [(2 pi)^(3/2) sqrt(2 omega)].

The sum of polarization outer products is the TT projector Lambda, not
twice Lambda. Linearized electric curvature is E_ij=R_0i0j=-ddot h_ij/2.
For D=diag(1,-1,0)/sqrt(2), form

    E_a(t) = (pi a^2)^-1 integral_{x^2+y^2<a^2} dx dy D:E(t,x,y,z_0).

This is a finite planar spatial average, with a zero-thickness idealization.
It still needs a smooth temporal smearing to have finite variance. It is
not the output of an instantaneous apparatus: spatial data collection,
meter coupling, switching and measurement backaction are not modeled.

With cosine-integral spectral weight J defined by
K(t,t')=integral_0^infinity d omega J(omega) cos[omega(t-t')], direct mode
quantization gives

    J_a(omega) = G hbar omega^5/(2 pi^2) I(omega a),
    I(x) = integral dOmega |TT_n D|^2
             [2 J_1(x sin(theta))/(x sin(theta))]^2.

The function J_1 here is a Bessel function, not the noise weight J_a.
For real temporal tests g, variance is integral J_a |ghat|^2. Thus no
unsmeared coincident-time variance is claimed to be finite.

### Source normalization audit

[Cho and Hu, 2301.06325](https://arxiv.org/pdf/2301.06325), Sections II-III,
Eqs. (11)-(13), (20), (27)-(30), confirms the omega^5 tidal-noise spectrum.
Their printed coefficient, using alpha=m kappa/[2 sqrt(2)(2 pi)^3]
and kappa^2=16 pi G, yields 8 G/(5 pi) for our unit-norm traceless D,
twice the canonical coefficient above. This comparison is not settled by
calling a Hadamard function a covariance: their (11) already includes 1/2.

Read the normalization and vacuum sections of the preceding paper,
[2112.08174](https://arxiv.org/html/2112.08174), III.1-III.2, IV.1 and A.2.
Its action and polarization normalization agree with the canonical
construction above. The source in (16) uses epsilon_i epsilon_j, while
(43) uses epsilon_ij=sqrt(2) epsilon_i epsilon_j with the same alpha.
This appears to account for the factor of two; a complete erratum audit
is not attempted. We do not claim its printed noise coefficient has been
matched. All transfer ratios and correlations below are independent of
this coefficient. Do not use this discrepancy as the program's novelty.

## Exact aperture transfer

The azimuthal average of |TT_n D|^2 is

    W(z)=z^2+(1-z^2)^2/8, z=cos(theta).
    I(x)=2 pi integral_-1^1 dz W(z)
                    [2 J_1(x sqrt(1-z^2))/(x sqrt(1-z^2))]^2.

The disk transform follows by integrating exp(i k_perp.x) over the disk.
Independent two-angle quadrature of the actual TT matrix checks this
one-dimensional reduction. The limits are

    I(0)=8 pi/5,
    I(x)/I(0)=1-5 x^2/42+25 x^4/3024+O(x^6),
    I(x) ~ 8 pi/x^2 as x -> infinity.

For the last limit, each of the two axial cones gives
(2 pi/x^2) integral_0^infinity y [2 J_1(y)/y]^2 dy=4 pi/x^2.
There are two cones because local electric curvature receives vacuum
fluctuations from both propagation directions. Therefore

    J_a ~ 4 G hbar omega^5/(5 pi)    for omega a << 1,
    J_a ~ 4 G hbar omega^3/(pi a^2)  for omega a >> 1.

The second limit has the boundary spectral power, but includes incoming
as well as outgoing vacuum fluctuations. A locally planar outgoing-only
boundary field with the same transverse average would contribute half
that leading weight. Removing the other half requires a directional
observable or channel; setting its vacuum fluctuations to zero is not
justified by the absence of incoming classical radiation.

## Two disjoint apertures

Place identical disks a distance d apart along x in the same plane, with
the same D. They are disjoint if d>2a. Their cross spectrum is obtained by
inserting cos(omega d n_x) in the angular integral. The azimuth reduction is

    I_cross(x,d/a)=4 pi integral_0^(pi/2) dtheta sin(theta)
       [A(theta) J_0(y)+B(theta) J_4(y)]
       [2 J_1(x sin(theta))/(x sin(theta))]^2,
    y=omega d sin(theta),
    B=sin(theta)^4/8, A=cos(theta)^2+B.

This includes the tensor angular pattern; replacing it by isotropic
scalar noise would change the answer. Define rho=I_cross/I. For d=3a:

| omega a | J_a/J_point | x^2 I/(8 pi) | rho |
| ---: | ---: | ---: | ---: |
| .01 | .9999881 | .0000200 | .9998929 |
| .1 | .9988104 | .0019976 | .9893336 |
| 1 | .8888624 | .1777725 | .3060346 |
| 10 | .0453050 | .9061002 | .0000864 |
| 100 | .0004953 | .9906923 | -.0000111 |
| 300 | .0000554 | .9968649 | .0000006 |

At fixed d, rho -> 1 as omega -> 0, despite disjoint spatial supports.
This is ordinary shared long-wavelength vacuum noise, not an emergent
nonlocal interaction. Equal-time microcausality does not require a
product vacuum state. The corresponding coherent conditional states
inherit these correlations. Frequency-resolved rho is not yet a finite
switching detector-output correlation.

## Consequence for the research program

The independent angular-fragment assumption in the boundary record budget
is not a justified identification of physical receiver fragments. In
particular, taking longer temporal scales at fixed aperture eventually
leaves the large-omega*a regime; taking the large-aperture limit first
is nonuniform at zero frequency. Source distance alone does not change
the translation-invariant Minkowski vacuum noise of a fixed apparatus.

This does not invalidate the boundary calculation, nor prove that two
local observers cannot each read a reliable record. Correlated conditional
noise prevents importing that product-state/additive-budget argument
unchanged. Redundancy and conditional independence are different notions.
The actual signal and its covariance must be evaluated on the same
physical observation algebra.

No new causal horizon appears. The crossover scale omega a ~ 1 is an
ordinary wavelength-to-aperture ratio, not a dimensionless universal
number of states or a Planck threshold. Spectral overlap calculations
for gravitational detectors are an established subject; this application
has not been priority-cleared.

Next: introduce compact temporal switching and an actual source response.
Keep tau, aperture a, receiver separation d, and distance r distinct.
Determine a controlled regime for the memory wavefront before attempting
any T->infinity inference at fixed r. Near-zone fields of the outgoing
massive particles then matter and cannot be discarded. A full autonomous
source-plus-receiver unitary model remains further work.

Verification: seven focused tests pass in .577s, covering the real-space
disk transform, TT angular projection, cross spectrum, low-frequency
series, high-frequency limits and positive two-receiver spectral matrix.
The initial series test failed because the omitted fourth-order term
exceeded its tolerance; the corrected analytic expansion is tested.
`python curvature_aperture.py` reproduces the table.

Follow-through: `POINT_CURVATURE_MEMORY_ACCESS.md` computes the ideal
compact-time point limit with the known restricted-|D|^5 Green kernel.
Fixed-start saturation survives mathematically, with a new L/r dependence.
Uniform finite-aperture and weighted near-zone errors remain the next
physical validity tests. The full suite passed 500 tests in 40.313s
before the six new point-readout tests were added.
