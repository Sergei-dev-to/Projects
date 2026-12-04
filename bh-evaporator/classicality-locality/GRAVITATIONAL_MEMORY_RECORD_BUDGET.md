# Gravitational memory: a finite-access record budget

Status: independently checked application of known linearized gravity,
Gaussian fidelity and an interval Green function. Not priority-cleared.
Not a derivation of spacetime, G, or a common emergence transition.

The question here is narrower than the original aspiration: can the same
radiative gravitational field that changes relative separations also
carry independently readable records, and does its infrared orthogonality
force unlimited public access? The second answer is no for the ordinary
local news algebra and fixed pre-event access specified below.

## Physical normalization

Use c=1 until restoring the dimensionless mass and speed ratios. Write
the asymptotic angular metric as r^2 q_AB + r C_AB, and N_AB=partial_u C_AB.
The energy flux is

    dE/(du dOmega) = N_AB N^AB/(32 pi G).

This convention is explicitly checked against Eqs. (9)-(12) of
[Cunningham et al., 2410.23950](https://arxiv.org/html/2410.23950).
Their displayed equations use G=c=1. We do not use their nonlinear
binary-inspiral waveform for the source below.

For a real classical news profile, Parseval's identity and E=hbar omega
for each oscillator give the coherent displacement difference norm

    ||delta alpha||^2 = 1/(32 pi^2 G hbar)
        integral dOmega integral_0^infinity d omega |delta Nhat_AB|^2/omega.

The tensor contraction uses both polarizations with their tensor norm;
there is no extra polarization factor to insert. Comparing with the
normalization in `MEMORY_ACCESS_WINDOW.md` gives

    n_AB = delta N_AB/sqrt(8 pi G hbar),
    A_P^2 = 1/(8 pi G hbar) integral_P dOmega |delta C_AB|^2.

A_P^2 is a squared signal difference, not the radiation energy in either
branch. It is dimensionless. A nonzero net memory has divergent global
Fock displacement norm but well-defined local shifted Gaussian states.
All global coherent unitary statements require finite regulators; no
infinite-norm vector is claimed to exist in the vacuum Fock space.

## A conserved scattering alternative

Take two equal massive particles, each rest mass m. The incoming pair
is common to both alternatives. In one outgoing alternative their
momenta are opposite along unit axis a; in the other they are opposite
along b, with a dot b=cos(theta). The common outgoing speed is beta=v/c.
The pair's total four-momentum is (2 gamma m,0) in either alternative.
An incoming pair with this same total makes a momentum-conserving
point-scattering source. Thus the difference has no changed total energy
or momentum that could stand in for a resolved radiative record.

For a field direction n, ordinary memory obeys

    delta C_ij(n) = 4 G TT_n[sum_out p_i p_j/(E-p dot n)]_difference.

The incoming term cancels. This is the standard soft-memory formula;
Appendix B, especially (B.7), of
[Strominger and Zhiboedov, 1411.5745](https://arxiv.org/pdf/1411.5745)
provides the normalization. Their displacement tensor is half the
physical metric strain. Their mostly-plus p dot n is negative; the
positive denominator written here is E-p dot n in three-vector notation.

The exact massive-particle leading soft factor for the pair is

    delta C = 8 G m gamma beta^2 TT_n[
        aa^T/(1-beta^2(n dot a)^2) - bb^T/(1-beta^2(n dot b)^2)].

At nonrelativistic speed set S=aa^T-bb^T:

    delta C = 8 G m beta^2 TT_n S + O(G m beta^4).
    integral dOmega |TT_n S|^2 = (8 pi/5) tr(S^2)
                             = (16 pi/5) sin(theta)^2.

The last identity follows from spherical second and fourth moments and
is independently checked by angular quadrature. Therefore

    A_sphere^2 = (128/5) (m/m_P)^2 beta^4 sin(theta)^2,
    m_P = sqrt(hbar c/G), the unreduced Planck mass.

The code also retains the relativistic denominators to check the
nonrelativistic limit. It does not include nonlinear gravitational
memory, radiative recoil, or strong-field scattering corrections.

### Source and waveform limitations

A momentum-conserving vertex gives a distributionally conserved
linearized point-particle stress tensor. Its instantaneous memory rise
can be convolved in time with the unit-area triangular pulse
h_tau(u)=(1-|u|/tau)_+/tau; conservation survives this convolution.
Linearity then gives delta N_AB=delta C_AB h_tau. This defines a
conserved smoothed external source, not a derived finite-duration
two-particle collision Hamiltonian. Both branch profiles use the same
width and event time. The pulse is a modeling input beyond the universal
zero-frequency soft factor.

Conditioned coherent radiation is the leading soft/source approximation
to unitary emission; arbitrary prescribed currents alone do not complete
the matter-plus-gravity dynamics. A full quantum scattering realization,
including source recoil and the interaction stress, is still missing.

## Angular records with temporal access

On the supplied free-radiation boundary, disjoint angular patches have
orthogonal one-particle spaces. Vacuum and coherent conditional states
factor across these angular spaces. Unlike overlapping temporal filters,
these can serve as independent conditional record fragments in this
idealized algebra. They are not yet separate bulk measuring devices.

For access I=(-L,T), L,T in pulse half-width units, let q(L,T) be the
unit-amplitude optimum in `memory_scale_readout.py`. The common temporal
profile separates from the angular integral:

    Q_P = A_P^2 q(L,T),
    F_P = exp(-Q_P/4),
    (1-sqrt(1-exp(-Q_P/4)))/2 <= p_error(P) <= Phi(-sqrt(Q_P)/2).

F is squared Uhlmann fidelity; the upper error is achieved by ideal
linear readout and the lower error applies to every measurement of this
local algebra. Neither is asserted to be the exact Helstrom error.
We specify equal branch priors and binary discrimination.

If every disjoint fragment has error at most epsilon, define

    q_necessary = -4 ln[4 epsilon(1-epsilon)],
    q_linear = 4 [Phi^-1(epsilon)]^2.

Additivity across patches gives the necessary bound

    number_of_records <= Q_sphere/q_necessary.

Equal-memory-norm patches achieve the linear-readout criterion whenever
Q_sphere/number_of_records >= q_linear. This is an ideal partition
existence criterion, not a guarantee for prescribed receiver locations.
The finite interval states need not have a literal tensor-product
decomposition across time for this angular statement to hold.

## Numbers and interpretation

Take L=4, T=infinity, theta=pi/2, epsilon=.05. Then
q(4,infinity)=1.2502510 and

    .455576 sqrt(R)/beta^2 <= m/m_P (necessary),
    m/m_P >= .581485 sqrt(R)/beta^2 (linear-sufficient).

Here R is the requested number of independent ideal angular records;
the inequalities bracket the unknown exact minimal mass, not the mass
of an arbitrary system. The table gives per-particle masses:

| beta | R | Necessary m/m_P | Linear-sufficient m/m_P |
| ---: | ---: | ---: | ---: |
| .1 | 1 | 45.5576 | 58.1485 |
| .01 | 1 | 4555.76 | 5814.85 |
| .001 | 1 | 455576 | 581485 |
| .001 | 100 | 4555763 | 5814852 |

The .1 row is a leading nonrelativistic estimate, not the exact
relativistic result. The controlling source scale is m v^2, equal to
the leading total kinetic energy of the two-particle pair, relative to
m_P c^2. G and hbar enter as supplied constants. The Planck unit appearing
here is dimensional normalization, not an emergent universal threshold.
Vanishing speed or coincident unoriented axes erases this ordinary-memory
record even for a large rest mass. Other channels can still carry records.

Fixed L means Q_sphere saturates as T grows. Thus complete soft-sector
orthogonality does not force arbitrarily many readable angular records
for observers sharing a fixed start time. Expanding the past baseline
as well as the future would change the accessible algebra and restore
logarithmic growth. Waiting longer and possessing an older reference
are not interchangeable resources.

## What this does not establish

- The vacuum boundary covariance already assumes spacetime and angular
  locality. This is not the emergence of locality from records.
- Metric memory describes a relational geometric change, not formation
  of a causal horizon. Orthogonality, record redundancy, and an event
  horizon are three different criteria here.
- At finite radius r a fixed collecting area subtends shrinking solid
  angle proportional to area/r^2. A fixed angular patch at null infinity
  is not a fixed-size laboratory. The far-zone approximation also cannot
  be extended to arbitrary late T at fixed r without an error analysis.
- Extra soft-charge observables, material records made before the chosen
  start time, or measurements of Coulomb fields are not in this algebra.
  They cannot silently be added while retaining the same access bound.
- Readable conditional records alone do not establish the full spectrum
  broadcast structure of the source-plus-observed state. Residual source
  coherence and the unobserved radiation must also be accounted for.

## Priority and next decision

Known ingredients: coherent radiation, ordinary memory/soft factors,
angular mode factorization, Gaussian fidelity, distinguishability budgets,
and the restricted-|D| Green function. Their combination is not by itself
an originality claim. The focused candidate is the operational fixed-start
restriction on soft gravitational record redundancy, not any of these
general principles.

Read Sections I-V of
[Tuziemski, Witas and Korbicz, 1710.01632](https://arxiv.org/html/1710.01632).
They use a moving-dipole QED Hamiltonian, initially factorized charge and
thermal radiation, and momentum-controlled displacements. Their observed
fractions are angular sets of frequency modes at evolution time t,
Eqs. (23)-(26), not a compact interval algebra of received radiation.
Their B is root Uhlmann fidelity. Equations (27)-(33) already distinguish
thermal saturation of readable records from continuing decoherence;
vacuum fidelity in that model keeps decreasing. Angular redundancy,
Gaussian fidelity and a decoherence/readability separation are explicit
prior. The different temporal algebra and vacuum fixed-start limit here
are not a contradiction of their result. Their approximations also have
a finite spreading-time validity limit, Eq. (3).
The gravitational coherent-completion prior is already recorded in
`MEMORY_ACCESS_WINDOW.md`. Search results alone do not clear priority.

The fixed-start question survives this comparison as a distinct access
problem, but this is not a complete priority audit. An immediate physical
check is the curvature restriction below. The remaining bulk-receiver
question is still essential; do not grow this into another prescribed-source
simulator without identifying a meaningful unmatched observable.
The original common-emergence goal remains open.

Verification: 18 focused tests pass in 1.309s. Run
`python gravitational_memory_records.py` to reproduce the mass table.

## Curvature-access check

In the leading outgoing wave on a flat supplied background, an
orthonormal transverse component obeys

    R_0i0j = -(1/(2r)) partial_u N_ij + O(r^-2).

This follows directly from linearized Riemann curvature and h_ij=C_ij/r.
It is not an assumption that all finite-size antenna responses reduce
to a single worldline component. For the importance of full curvature
and light-path response, see the introduction and Section II of
[Koop and Finn, 1310.2871](https://arxiv.org/html/1310.2871).
That paper's general detector calculation has not been reproduced here.

A smooth compact smearing g of partial_u N corresponds to a news test
f=-g'. Thus integral_I f=0. Conversely, any smooth compact zero-area f
has a compact primitive. The ideal derivative-field algebra is therefore
a proper restriction on a finite interval, not unrestricted news access.

The covariance Hilbert-space representer of f -> integral_I f is

    h_0(u)=G_I 1=sqrt((u+L)(T-u)),
    ||h_0||_K^2=integral_I h_0=pi(L+T)^2/8.

Projecting the signal representer orthogonally off h_0 gives

    Q_curvature = Q_news
        - [integral_I n(u) sqrt((u+L)(T-u)) du]^2
          / [pi(L+T)^2/8].

The zero-area constraint is continuous in the finite-interval covariance
norm, and compact zero-area tests are dense in its kernel. The same
Riesz-plus-measurement proof then gives F_curvature=exp(-Q_curvature/4).
This is a constrained Gaussian quadratic-form calculation, not a new
principle of gravitational detection.

For a fixed pulse and L, as T grows the subtracted term tends to zero
(it is O(1/T)). Hence Q_curvature and Q_news have the SAME fixed-start
half-line limit. For a symmetric window expanding both ways, the loss
tends instead to 2 A^2/pi; it does not remove the logarithmic growth.
These claims concern the supremum over arbitrarily long compact
measurements, with no apparatus resource bound. No finite duration is
asserted to attain the half-line supremum.

Therefore the table's limiting record budget survives this curvature
restriction. News access at finite duration is still more informative.
Neither calculation silently measures an exact zero-frequency charge.
Finite-radius corrections, spatial smearing, detector noise and physical
implementation of the temporal weights remain uncomputed.

Three added checks compare the subtraction with independent quadrature,
with a constrained finite tent-filter optimization, and with both large
window limits. The focused suite now passes 21 tests in 1.308s. Before
these three tests, the full suite passed 490 tests in 39.953s.

Final verification: 493 tests pass in 38.956s. No live execution sessions.

### First bulk-access calculation to attempt

Do not merely rescale a boundary patch by its solid angle. The timelike
vacuum spectrum of a local curvature component and the null-boundary
spectrum need not coincide. A preliminary dimensional check of the
four-dimensional free-field mode expansion gives omega^5 for pointwise
tidal curvature, whereas differentiating the boundary news gives omega^3.
Spatial/angular smearing and the order of large-radius and long-time
limits are therefore part of the calculation, not cosmetic corrections.
This power-counting observation is not yet a normalized receiver result.

Located Cho and Hu, *Graviton noise on tidal forces and geodesic
congruences*, Phys. Rev. D 107, 084005 (2023),
https://doi.org/10.1103/PhysRevD.107.084005. Its actual noise kernel must
be read and matched before using this observation quantitatively.
The next bounded task is the vacuum two-point function for an explicitly
spatially smeared curvature receiver and its controlled radiation-zone
limit. Only then add the source signal and temporal optimization. An
arbitrarily late point-particle scattering signal at fixed radius also
requires Coulomb/near-zone terms, not just the memory wavefront.

Follow-through: `CURVATURE_APERTURE_ACCESS.md` now derives the finite
planar-aperture auto/cross covariance. Its long-wavelength fluctuations
are shared across disjoint apertures; angular boundary independence
cannot be imported unchanged. The omega^5 to omega^3 crossover and its
nonuniform infrared limit are explicitly checked. This is a constraint
on applying the record budget, not a completed physical receiver model.
