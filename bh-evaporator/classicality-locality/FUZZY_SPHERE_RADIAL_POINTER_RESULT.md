# Radial action is not protected by band-action rigidity

Status: exact classical sector and symbolic resonant quartic calculation,
cross-checked by an independent native Floquet experiment. No quantum-record
or originality claim. Script: `fuzzy_sphere_diagonal_normal_form.py`.

## Native invariant sector, not an invented oscillator model

The ansatz X_i=a_i L_i, with one real amplitude per matrix direction, closes
under the full native classical force for every N. Its Gauss constraint is
identically zero, and its kinetic energy is flat. Dividing its Lagrangian by
the common inertia C=N Tr(L_i^2)=N^2(N^2-1)/12 gives

    T = .5 sum_i (a_i')^2,
    V = .5 sum_(i<j) a_i^2 a_j^2 - 2 a_1 a_2 a_3.

The full native matrix potential, force and Gauss constraint independently
verify this restriction. The other angular matrix components are not sourced
by these classical trajectories. This does NOT imply that quantizing this
three-coordinate restriction gives an invariant subspace of the full quantum
matrix Hamiltonian.

Around a_i=1, choose orthonormal coordinates r,u,v:

    a1-1 = r/sqrt(3)+u/sqrt(2)+v/sqrt(6),
    a2-1 = r/sqrt(3)-u/sqrt(2)+v/sqrt(6),
    a3-1 = r/sqrt(3)-2v/sqrt(6).

r is radial; u,v are two of the five degenerate l1 shape directions. All
three have frequency sqrt(2). Let z=(sqrt(omega) q+i p/sqrt(omega))/sqrt(2),
so {z,bar z}=-i, and J_a=|z_a|^2. Coefficients below use the divided,
unit-inertia convention. In physical unit-mass oscillator coordinates the
quartic coefficients carry an additional factor1/C.

## Do not drop the virtual cubic contribution

The script solves the cubic homological equation exactly and projects

    H4_effective = H4 + .5 {H3,chi3}

onto resonant monomials. It checks {H2,chi3}=-H3 symbolically and reproduces
the standard single-oscillator cubic/Duffing frequency shift as a sign and
normalization test. The selected coefficients are

    J_r^2:                         a = -31/72,
    J_r J_u (or J_r J_v):           c = -7/18,
    z_r^2 bar(z_u)^2 + conjugate:   g = -1/72,
    J_u^2:                             -3/8.

The full polynomial also has further shape and radial/shape exchange terms;
the script prints it. Total J_r+J_u+J_v commutes with the quartic normal form,
but J_r alone does NOT. In particular the nonzero g term converts radial
pairs to shape pairs while preserving the degenerate band action.

There is no missing reduced kinetic contribution on this exact diagonal
classical ansatz: its gauge angular momentum vanishes and its induced kinetic
energy is flat. That simplification does not authorize omitting the reduced
kinetic terms when extending to all six physical l1 coordinates or other
angular bands. Full quantum normal-ordering and transverse vacuum effects
have not been computed here.

## Independent dynamical check

Linearize the resonant system in u,v around a radial orbit of action J_r.
In the frame rotating with the radial oscillator, a shape mode has

    detuning = (c-2a) J_r = (17/36) J_r,
    pair mixing = 2g J_r = -(1/36) J_r.

It is elliptic, not exponentially unstable, at this order. The positive
relative frequency is

    sqrt((c-2a)^2-(2g)^2) J_r = (sqrt(2)/3) J_r.

For the radius convention in the Floquet note, J_r=(3 sqrt(2)/2)e+O(e^2),
where e is energy per radial mass. Consequently the relative shear frequency
is e+O(e^2). The independently integrated full native radial orbit gives

    arccos(Tr(M_shear)/2)/(T e) = 1.0007871453 at turning amplitude .02.

The limiting coefficient is1 exactly. This confirms the combined quartic
coefficients, including the small pair-conversion term; the pure cross-phase
coefficient alone would give the wrong relative-frequency coefficient.
This dimensionless number is specific to the normalized model and process.
It is NOT a universal public/private threshold or a Planck-scale estimate.

## Consequence for the research program

The protected collective quantity is band action, not automatically radial
action. It is inconsistent to simply declare the latter a nondemolition
classical geometric pointer. Conversely, a nonzero exchange coefficient
does not prove it is a bad APPROXIMATE pointer: detuning suppresses exchange
and probes might acquire records on a shorter timescale.

Next test that competition using native coefficients: record acquisition,
source disturbance and common probe response must be compared under the same
quantum Hamiltonian and resource scaling. Do not replace the full native
quantum problem by a silently quantized diagonal classical ansatz. At minimum,
the other three l1 shape directions, quantum ordering and relevant bath
effects must be admitted or bounded. The old full-theory omission audit still
applies. A successful phase-meter model alone would be ordinary dispersive
measurement, not yet the requested common emergence of geometry and records.

## Verification and novelty

Four tests pass in1.102s: native restriction; homological and total-action
identities; single-oscillator calibration; and conversion coefficient plus
independent Floquet prediction. Focused-suite status is in the program.
The general normal-form and geometric-probe ideas have prior art documented
in the companion notes. Targeted searches did not identify an exact prior
for this coefficient table, but those searches were not exhaustive and do
not establish novelty. No original common mechanism has been established.
