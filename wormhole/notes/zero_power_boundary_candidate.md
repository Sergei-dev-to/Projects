# Zero-power boundary control: an exact field model, not a GR counterexample

## Status and target

Research calculation, 2026-09-12. The manuscript is unchanged.

The target remains a source-motion-induced observer-side gravitational monopole
change in a traversable wormhole, with no cross-throat energy transfer, fixed
matter dynamics, and identical initial observer/throat state.

**This note does not construct that counterexample.** It constructs an exact
flat-spacetime field-plus-controller model in which a controller changes a
boundary response without doing work, and stored static field energy escapes
as outgoing radiation. Gravitational backreaction, the other end, and a
gravity-only distant-source trigger have not been constructed.

## 1. Bulk fields and initial state

Use two real massless scalar fields, collected into a vector Phi, on r >= R
in Minkowski spacetime, with the standard positive-kinetic-energy action

    I_bulk = (1/2) integral dt d^3x (|Phi_t|^2 - |grad Phi|^2).

Let J = [[0,-1],[1,0]], so J^T = -J and J^2 = -I. Set

    Phi(t,r) = F(u)/r,  u = t-r+R.

This solves both wave equations exactly. Choose F(u) = Q_i for u <= 0.
Then the entire exterior is initially static, Phi = Q_i/r, with no incoming
radiative disturbance and finite energy

    E_static,i = 2 pi |Q_i|^2/R.

## 2. A pointwise zero-flux boundary history

Choose any smooth real function kappa(t), supported in 0 < t < T. Impose,
temporarily as a boundary control law,

    Phi_t = kappa(t) J Phi_r  at r = R.

The total scalar energy flux is proportional to Phi_t dot Phi_r and is
identically zero at each boundary point and time. This is stronger than
zero integrated flux over a cycle. It is a statement about the total stress
tensor, not separate component-wise energy currents.

The outgoing ansatz reduces this boundary condition to the exact ODE

    F' = -(kappa^2 I + kappa J) F / [R(1+kappa^2)].

Therefore

    (|F|^2)' = -2 kappa^2 |F|^2/[R(1+kappa^2)],

and the power reaching future null infinity is

    P_infinity(u) = 4 pi |F'(u)|^2
                  = 4 pi kappa^2 |F|^2/[R^2(1+kappa^2)] >= 0.

For nonzero kappa and Q_i, this is strictly positive somewhere. After the
pulse F = Q_f is constant, with

    |Q_f|^2 = |Q_i|^2 exp[-(2/R) integral_0^T kappa^2/(1+kappa^2) du].

The total radiated energy is exactly

    E_rad = 2 pi (|Q_i|^2 - |Q_f|^2)/R > 0.

At finite time the radiation is still on the spatial slice; total exterior
energy remains constant. Behind the outgoing disturbance the static field
has lower energy. No negative-kinetic-energy fields are used.

## 3. An autonomous action for the target history

Prescribing kappa(t) is not by itself a physical controller. The following
inverse-designed boundary potential supplies an autonomous realization of
the target history in this flat-space model.

First solve the ODE above once, to define fixed smooth functions

    f(chi) = F(chi)/R,
    g(chi) = -F'(chi)/R - F(chi)/R^2.

They obey g dot f' = 0. Introduce a boundary controller coordinate chi with
positive inertia I_c, and set (lambda > 0)

    V(chi,varphi) = g(chi) dot [varphi-f(chi)]
                 + (lambda/2)|varphi-f(chi)|^2,

    L_boundary = (I_c/2) chi_dot^2 - 4 pi R^2 V(chi,Phi(t,R)).

The exterior bulk action gives +4 pi R^2 Phi_r delta Phi at the inner
boundary. Consequently its natural boundary equation is

    Phi_r(R) = partial V/partial varphi.

The controller equation is

    I_c chi_ddot = -4 pi R^2 partial V/partial chi.

Along chi=t, Phi(t,R)=f(t), the potential and its controller derivative are

    V = 0,
    partial V/partial chi = -g dot f' = 0.

Its field derivative is g, precisely the required normal derivative.
Thus the outgoing field history and uniform controller motion solve the
coupled bulk, boundary, and controller equations. Controller kinetic energy
is unchanged, boundary potential energy is zero along the history, and the
field receives no boundary power. For each chi the potential is bounded
below by -|g(chi)|^2/(2 lambda); the constructed g is bounded.

The functions in V are fixed in advance; V has no explicit time dependence.
The construction is deliberately engineered and proves no genericity claim.
The controller is a boundary degree of freedom, NOT an already constructed
distant gravitating body. One may hold it in the pre-pulse region for a
static comparison solution, but this does not establish the required
same-initial-throat-state comparison for a gravitational wormhole.

## 4. What is and is not learned

Established in this model:

- Static positive-energy field storage can be converted into outgoing
  radiation with pointwise zero total field-energy flux at an inner wall.
- A fixed autonomous boundary action can realize the control without work
  by the controller on the constructed trajectory.
- Zero power is not, by itself, equivalent to unchanged boundary data.

Not established:

- A gravitational monopole change: gravity is absent from this model.
- A traversable two-ended spacetime satisfying the full junction equations.
- Control induced solely by the gravity of a displaced body at the other end.
- A definition-independent zero gravitational-energy-transfer statement.
- Equality of the initial observer AND throat data in the desired pair of
  wormhole experiments.

Maxwell charge rigidity is untouched: these scalar amplitudes are not
Maxwell Gauss charges. The model has matter radiation and does not model a
vacuum gravitational wave simply by renaming its two scalar components.

## 5. A candidate gravitational boundary condition, not an existence result

In a boundary frame with fixed lapse and zero shift, the metric-work term
contains the spatial stress contracted with the rate of the two-metric.
With area-preserving deformation, only the trace-free stress contributes.
A candidate zero-work rule is to rotate that trace-free stress by the
two-dimensional antisymmetric operator and take the deformation rate
proportional to the result. Algebraically, stress dot rotated-stress = 0.

For an initially spherical static boundary the trace-free stress vanishes,
so this rule supplies no trigger. A static nonspherical exterior can have
nonzero trace-free boundary stress.

This is NOT yet a valid GR boundary-value problem. Constraint preservation,
well-posedness, non-gauge response, asymptotic radiation, shell constitutive
equations, and a local gravity-only source coupling must all be checked.
The scalar calculation supplies neither those results nor permission to
identify a chosen boundary stress power with physical throat transfer.

## Checks and related literature

SymPy checks performed on the exact ODE verified:

    F' dot (-F' - F/R) = 0,
    2 F dot F' = -2 kappa^2 |F|^2/[R(1+kappa^2)],
    |F'|^2 + (F dot F')/R = 0,
    partial V/partial chi on the target trajectory = 0.

Related boundary-flux classification (not a proof of this GR extension):
M. Asorey and F. Ezquerro, Energy preserving boundary conditions in field
theory, https://arxiv.org/abs/2305.02712. Their analysis explicitly excludes
gravitation. The explicit outgoing solution and engineered controller above
are calculations in this note, not results attributed to that paper.
