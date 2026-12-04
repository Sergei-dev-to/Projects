# Native radial orbit: stability and common high-frequency response

Status: classical source/probe benchmark with an exact native background
orbit and infinitesimal native probes. Not quantum records or common emergence.
Script: `fuzzy_sphere_radial_floquet.py`.

## Native equations and protocol

The radial ansatz X_i=r(t)L_i is an exact solution family of the existing
three-matrix equations. With unit alpha,

    r'' = -2 r^2(r-1),
    r(0)=1+A, r'(0)=0, 0<A<0.1.

Nonradial infinitesimal physical multiplets obey q''+lambda(r(t))q=0, with

    lambda_(l,+)(r)=r l [r(l-1)+2],
    lambda_(l,-)(r)=r(l+1)[r(l+2)-2].

These are independently checked against the full native physical Hessian
away from equilibrium. The gauge directions scale with r and their span
does not rotate on this radial orbit, so the physical mode frame is fixed.
Probe backreaction starts beyond the infinitesimal probe approximation.
The l1 minus fluctuation is radial itself, not an independent receiver.

The script finds the first radial minimum and doubles its arrival time to
obtain the period. It then integrates the radial orbit and the two probe
fundamental solutions over that period. It records the monodromy matrix,
its determinant error, orbit return error and a numerical stability indicator.
Near-unit multipliers are not assigned a spurious instability rate. A unique
unwrapped probe frequency is not claimed for the degenerate l1 problem.

## Analytic small-amplitude shift

Let e=E_rad/M_rad=A^2+(4/3)A^3+A^4/2. This avoids cancellation in the energy
near r=1 and agrees with squared leading harmonic amplitude. Write

    lambda(r)=Omega_l^2+B_l(r-1)+C_l(r-1)^2,
    Omega_l=sqrt(l(l+1)).

For plus: B=2l^2, C=l(l-1). For minus: B=2(l+1)^2, C=(l+1)(l+2).
The radial oscillation has average <r-1>=-e+O(e^2). Keeping its oscillatory
part is essential; replacing lambda by its time average misses a virtual
sideband contribution. For nondegenerate l>=2,

    nu_l = Omega_l + e c_l + O(e^2),
    c_l = (-B_l+C_l/2)/(2 Omega_l)
          - B_l^2/[4 Omega_l(4 Omega_l^2-2)].

This follows by eliminating the two first sidebands in the Hill equation;
the source harmonic frequency squared is2. Frequencies commensurate with the
source require care at sufficiently high perturbative orders. The coefficient
above is used only as an order-e result, and numerical branch selection is
tested on l2 and l4, away from Floquet degeneracies.

At A=.01:

| l | polarization | measured (nu-Omega)/e | predicted c_l |
|---|---|---:|---:|
| 2 | plus | -1.72620903 | -1.72577686 |
| 2 | minus | -3.95369192 | -3.95258572 |
| 4 | plus | -3.64166192 | -3.64077735 |
| 4 | minus | -5.70624809 | -5.70484010 |

At A=.004 all four coefficient errors are below.001. At A=.01 the period
is4.443464698, <r>=.999898637482, and e=.0001013383333. Monodromy determinant
errors are below6.4e-12, orbit-return errors below2e-14 in these examples.
These are numerical diagnostics, not rigorous integration enclosures.

## What is common, and what is not proved

Both polarizations satisfy

    c_(l,+)/Omega_l -> -1,
    c_(l,-)/Omega_l -> -1,

as l grows. Thus high-frequency probes share the leading fractional shift
-e, equal to the leading mean-radius shift. This is the adiabatic geometric
interpretation of the native Laplacian, not a new gravity derivation.
At finite l the polarization terms are quantitatively important.

The l1 plus shape multiplier is elliptic at tested amplitudes .01 and .02.
The radial l1 minus multiplier is neutral to numerical precision, as expected
for variation along an autonomous periodic orbit. This does NOT establish
nonlinear stability, rule out other parametric bands, or protect radial
action against resonant interactions with populated shape modes.

In particular, the degree-six band-action result protects total J_l1, not
the radial oscillator's action separately. Inferring a nondemolition radial
pointer from this classical probe calculation would skip a necessary step.
The next native test is the l1 resonant quartic operator, including induced
cubic effects and reduced kinetic terms, followed by records under that same
unitary. Prescribed classical orbits are not a substitute for this test.

Follow-up completed: the diagonal native normal form has pair-conversion
coefficient -1/72 at unit inertia and predicts the measured relative shear
frequency. See `FUZZY_SPHERE_RADIAL_POINTER_RESULT.md`. Radial action is not
exactly conserved; practical record quality requires a disturbance comparison.

## Verification and originality

Four tests cover the native spectrum and radial force, Floquet invariants and
frequency coefficient, high-l polarization limit, and degenerate-band
reporting. They pass with the four resonance tests in0.890s.
The common geometric operator's prior is documented in
`FUZZY_SPHERE_SHARED_OPERATOR_RESULT.md`; the relevant normal-form literature
is audited in `FUZZY_SPHERE_RESONANCE_SELECTION_RESULT.md`. These established
ideas are tools for the common-origin question, not an originality claim.
