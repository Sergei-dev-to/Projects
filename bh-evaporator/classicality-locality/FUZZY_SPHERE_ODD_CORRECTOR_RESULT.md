# The leading native odd correction is mostly common radial backreaction

Status: implemented all-physical leading correction and recentering;
no complete finite-h native error certificate or original emergence claim.
Read with `FUZZY_SPHERE_PHYSICAL_PACKET_ADMISSION.md`.

## Implemented calculation

`fuzzy_sphere_odd_corrector.py` constructs the full third derivative of
the native potential in all 2(N^2-1) physical normal modes, INCLUDING the
radial mode. Hessian polarization is exact because the native Hessian
is quadratic in the matrices. Independent potential differences check
the tensor; oscillator operators and Gaussian Wick moments check its
vacuum action and multiplicity factors.

For omega_i>0, write H3=T_ijk q_i q_j q_k/6 and
C_ijk=T_ijk/[6 sqrt(8 omega_i omega_j omega_k)]. Its action on the vacuum
has single-excitation amplitudes L_j=3 sum_i C_iij. For a sorted triple,
the normalized Fock amplitude is 6 C_ijk/sqrt(product of multiplicity
factorials). All other sectors vanish. For excitation frequency Delta,
the first forced correction, relative to the vacuum phase, is

    c_Delta(t)=A_Delta [exp(-i Delta t)-1]/Delta.

Its forced Schrodinger equation, short-time limit and norm bound
||phi1(t)||<=|t| ||H3 phi0|| pass independent tests. At fixed N and
epsilon=O(sqrt(h)), this is the leading cubic residual about a centered
packet: source-dependent changes to the Gaussian propagator enter the
next correction order. The implemented object is not the complete
strained, cutoff-corrected native wavefunction.

| N | physical modes | one/three-excitation states | ||H3 phi0|| | ||phi1(1)|| |
| --- | --- | --- | --- | --- |
| 2 | 6 | 62 | 2.70037751 | 1.67514717 |
| 3 | 16 | 832 | 4.84472441 | 3.24409533 |
| 6 | 70 | 59710 | 12.94469305 | 10.29689527 |

All entries use normalized Y=X/kappa coordinates and the generator
H2+sqrt(h) H3+..., h=1/(N kappa^3). No extra native N multiplier should
be inserted into this normalized H3. Constants grow with N; a fixed-N
expansion is not automatically a uniform large-N result.

## What dominates the correction

The entire single-excitation vector is radial. An independent expression
comes from differentiating the physical zero-point energy at fixed
Myers coupling. If r0=sqrt(N(N^2-1)/4), omega_r=sqrt(2), then

    dE_vac/dkappa = (1/2) sum_{l=1}^{N-1}
                       (4 l^3+6 l^2-1)/sqrt(l(l+1)),
    L_radial = (dE_vac/dkappa)/(r0 sqrt(2 omega_r)).

This matches the all-mode cubic contraction. At N=6,
L_radial=11.1716972173. At t=1, the radial component of phi1 has norm
10.263721658; its squared norm is 99.3567% of the total. The remaining
three-excitation norm is about .826. This is ordinary zero-point radial
backreaction, not new record formation or a classicality transition.

The single-excitation component can be represented by a common leading
quantum-force correction to the Gaussian center. With
f=sqrt(2 omega_r) L_radial and original zero initial shifts:

    delta q_r=-h f (1-cos(omega_r t))/omega_r^2,
    delta p_r=-h f sin(omega_r t)/omega_r.

The code checks this against both the excitation amplitude and the
forced radial oscillator equation. This is a perturbative change of
representation of the same approximate state, not a different initial
state, an altered source, or a repair of the states' Gram matrix.
All induced observable and residual terms must follow the recentering.

At N6, kappa16, t1, the leading state correction has norm .0656827,
while the fractional radius-parameter shift is only -4.45289e-5.
A whole-state norm change and geometric accuracy are very different
diagnostics. This is not a reason to discard either diagnostic.

Correcting Gaussian expectation dynamics is established semiclassical
technology; see [Ohsawa's expectation-value approximation paper](https://arxiv.org/abs/2012.05464).
The radial calculation here is an application and consistency check,
not a novelty claim.

## A receiver-only smooth signal remains

To keep the effect argument in configuration space, use q alone rather
than an optimized q/p quadrature. At N6, tau1, define
z=q_R(Y)/sqrt(h), E=exp[-z^2/(2a^2)],
a^2=6*.0879185007767626/2. At the same fixed leading source overlap:

| kappa | Gaussian probabilities for the two sources | decision advantage |
| --- | --- | --- |
| 8 | .57917243839, .57550849058 | .00183197391 |
| 16 | .57799674476, .57670134245 | .00064770116 |

The advantage is about .10154 sqrt(h), not a nonzero classical-limit
record. These remain leading Gaussian probabilities, not bounded native
probability intervals. The recentering above has not yet been inserted
into their nonlinear readout or higher-order dynamics.

## Contrast cancellation: opportunity and a trap

For source alternatives epsilon=+/- a lambda, lambda=sqrt(h), introduce
a formal signed lambda. In normalized fluctuation coordinates, parity
maps H_lambda to H_-lambda and swaps the source families; an even
receiver window obeys the corresponding transformation. The signed
source contrast is therefore odd in lambda, for both the exact family
and the consistently defined Gaussian family.

Oddness ALONE does not establish an O(lambda^3) contrast error: a term
lambda*abs(lambda) is odd but has size lambda^2. Relabeling the source
sign is not a new physical result. The substantive requirement is a
controlled regular semiclassical expansion through second order, with
an O(lambda^3) remainder. Only then does matching the leading coefficient
and canceling the common second-order term improve the contrast estimate.
The finite oscillator calibration had this regularity; the native
gauge-reduced calculation has not yet established its remainder constant.

## Next calculation

Recenter by the derived common radial force and retain the three-quantum
odd correction. Include the induced nonlinear receiver effect, quartic
potential, metric/measure terms, and source preparation remainder in a
contrast-specific budget. Do not use the small remaining triple norm as
an error bound or simply drop the radial contribution. Numerical slice
radius and cutoff-commutator control remain separate requirements for a
finite-h certificate.

The scientific target remains whether geometry and genuinely public
records strengthen together in a controlled large-N regime. No record
redundancy, phase-inaccessibility or common emergence mechanism follows
from this correction calculation.
