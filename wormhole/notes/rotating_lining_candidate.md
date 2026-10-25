# Rotating lining: zero-work excitation and finite-length transmission

Research note, 2026-09-12. Not a manuscript result or an Einstein-matter
counterexample. No change to the paper is proposed here.

## Question

Can source-side interaction with a rotating lining change the observer-side
motion without transmitting mechanical energy through a dividing cut? If that
motion subsequently radiates stored rotational energy, the final observer-side
mass could change. These are separate steps; mechanical zero power does not
establish zero total gravitational energy transfer.

The experiment must compare the same initial observer and lining state, with
the same constitutive equations, with and without source-side forcing. The
construction below uses a controllable mechanical source, not a freely orbiting
mass coupled only through gravity.

## 1. Exact rigid-body receiver test

In body coordinates, with constant principal inertia matrix I,

    I omega_dot + omega x (I omega) = tau,
    E = (1/2) omega . I omega,
    E_dot = tau . omega.

Choose tau = g(t) e_1 x omega. Then E_dot = 0 identically, at finite amplitude.
This does not imply that the direction of rotation, or the magnitude of angular
momentum, is constant.

A numerical integration of these full equations used

    I = diag(2,2,3), omega(0) = (0,0,1),
    g(t) = 0.4 sin^2(pi t/5) for 0 < t < 5, and zero otherwise.

The pulse is C^1 at its endpoints. At the end of the pulse,

    omega(5) = (0.41195197, -0.16102589, 0.93251139),
    E(0) = 1.5,
    max numerical |E(t)-E(0)| < 4.0e-13,
    |L(5)| = 2.93406416, versus |L(0)| = 3,
    angle(body symmetry axis, L) = 17.5475 degrees.

With the torque switched off this is a freely precessing symmetric top. The
energy identity is exact; the numbers are numerical, not an exact solution.
No gravitational radiation reaction is included. The prescribed torque is a
receiver diagnostic, not yet a source-side transmission mechanism.

## 2. Nonlinear rotational elastic continuum

To test transmission without instantaneous rigidity, consider an orientation
field R(s,t) in SO(3). This is a rotational elastic continuum with fixed
centers, not a complete three-dimensional wormhole lining. Define body-frame
angular velocity and strain by

    omega = vee(R^T R_t),   kappa = vee(R^T R_s).

For constant positive inertia I and elastic energy W(kappa), m = W_kappa is
the internal moment. The equations are

    I omega_t + omega x (I omega) = m_s + kappa x m,
    kappa_t = omega_s + kappa x omega.

Their exact energy identity is

    e = (1/2) omega . I omega + W(kappa),
    e_t = (m . omega)_s.

In the derivation the two terms omega . (kappa x m) and
m . (kappa x omega) cancel. Thus the energy current toward increasing s is
-m . omega. This is the total current of this reduced mechanical model, not
just its linear perturbation current.

A full rod has translational power as well: its cross-section power includes
n . v + m . omega. Fixing centers suppresses that channel by assumption;
one must restore it when developing an unconstrained lining.

The standard Cosserat balance equations provide the mechanical starting point:
[Elastica theory](https://www.cosseratrods.org/cosserat_rods/theory/).
The particular reduced model and construction here are our derivation.

## 3. An exact zero-power boundary condition is dynamically nontrivial

Use nondimensional units with W = (1/2) kappa . I kappa. Then m = I kappa,
and all principal propagation speeds have magnitude one. Keeping both cross
products above retains the nonlinear rotational dynamics.

At s = 0 impose

    m = G(t) omega,   G(t) x = g_vector(t) x x,

where G is skew-symmetric. Consequently m . omega = 0 at every time.
Initially take uniform principal-axis spin omega = Omega e_3, kappa = 0,
and g_vector = 0. With no forcing this remains an exact solution.

This boundary condition is not a simultaneous specification of all six traces.
Let

    a = omega + kappa,   b = omega - kappa.

Take a finite observer segment 0 <= s <= B with free-end condition m(B,t)=0,
so its initial rotational energy is finite. At its left boundary, a is the outgoing
characteristic variable and b is incoming. The condition determines

    b = A a,   A = (I + G)^(-1) (I - G).

Positive I makes I+G invertible. Moreover

    A^T I A = I,
    m . omega = (a . I a - b . I b)/4 = 0.

Thus the boundary changes the incoming rotational state without net mechanical
power. These are finite-amplitude algebraic identities. A nonzero transverse
g_vector is incompatible with the unchanged initial spin at the boundary, so
the resulting solution cannot remain the unforced solution.

For an algebraic example, take I = diag(2,2,3), a = (0,0,1), and
g_vector = (g,0,0). The boundary map gives

    omega = (0, 3g/(g^2+6), 6/(g^2+6)),
    kappa = (0, -3g/(g^2+6), g^2/(g^2+6)).

Its power is identically zero. The assumption a=(0,0,1) is an example of
instantaneous characteristic data, not a claim that a stays constant during
the nonlinear evolution. Symbolic checks verified both the general Cayley
identity for this I,G and the zero-power example.

## 4. Moving the prescribed forcing to the source end

There is a local construction for a finite source-side segment -L <= s <= 0.
Its scope is the reduced mechanical PDE, with full control of the endpoint
moment. It is not a global-in-time relaxation result.

First solve the observer-side initial-boundary problem with the zero-power
condition. For a sufficiently small smooth pulse over a fixed finite time
window, the constant-speed semilinear hyperbolic equations give a smooth
solution. Extend its s=0 traces to the source side by writing the same equations
as evolution in s:

    omega_s = kappa_t - kappa x omega,
    kappa_s = omega_t + I^(-1)[omega x (I omega) - kappa x (I kappa)].

This system is also semilinear hyperbolic, with characteristic slopes +/-1.
Its Cauchy data are the six traces at s=0. On a finite segment, sufficiently
small smooth deviations from uniform spin permit this sideways construction
on a suitably padded time interval. No linearization of the solution is used;
smallness is an existence-time condition.

If the cut traces are unperturbed for t<0, finite propagation gives an
unperturbed source segment wherever t<s (s<0). Hence any initial slice
t_i < -L has the same uniform state throughout the segment and observer side.
Read off m(-L,t) from the constructed solution and apply that moment at the
source endpoint. The constructed solution then solves the ordinary forward
initial-boundary problem, with matching omega and m at s=0: no actuator or
singular torque remains at the cut. R itself can be matched there and
reconstructed using the compatibility equation.

This is an inverse-designed endpoint drive, not a claim that arbitrary source
motion will satisfy zero cut power. The drive can be determined in advance;
the sideways calculation is a design method, not backward physical causation.
For fixed L and observation interval, smallness and time padding must be
chosen before asserting existence. No explicit endpoint-drive waveform or
full continuum simulation has yet been produced.

The use of sideways hyperbolic problems is standard in constructive boundary
control, but the application above is our model-specific argument, not a
theorem quoted about wormholes. See, for methodological background,
[Li, exact boundary observability](https://www.numdam.org/article/COCV_2008__14_4_759_0.pdf).

## 5. What this establishes, and what it does not

The receiver can be excited at exactly zero mechanical work. In a reduced
finite-speed rotational elastic continuum, zero power at a cut is compatible
with a changed rotational state, and the local sideways construction gives a
route to realizing the cut traces by a source-end drive. Finite propagation
alone therefore does not rule out this mechanical mechanism.

The following are NOT yet established:

1. A self-consistent source body and interaction law producing the endpoint
   drive, rather than a prescribed mechanical control.
2. A finite-thickness relativistic support material with the required stress,
   translational dynamics, and a traversable wormhole background.
3. Zero *total* energy transfer through a physically specified throat cut in
   the coupled Einstein-matter solution. Mechanical zero power alone omits
   metric work and possible gravitational radiation through that cut.
4. A settled final observer state with a different mass. The mechanical
   continuum has not been coupled to a radiation channel or shown to relax.

In particular, radiation emitted by the excited lining can propagate toward
the other mouth. This would violate the intended no-cross-throat-transfer
condition even if the mechanical power above remains exactly zero. One cannot
ignore it or declare it absent because it is higher order.

There is a known radiation mechanism for a precessing elastic body:
[Cutler and Jones, Gravitational Wave Damping of Neutron Star Wobble](https://arxiv.org/abs/gr-qc/0008021).
Their radiation/back-reaction calculation does not supply an exact wormhole
solution. It motivates a channel to investigate, not a completed final-mass
calculation here.

If observer-side outgoing radiation is eventually established with no energy
crossing the throat, its energy would come from the initial observer-side
reservoir. The late mass change would then be a real energy loss, not monopole
radiation or a higher multipole being misidentified as a monopole. Maxwell
charge rigidity would be unaffected: emission of energy need not change net
electric charge.
