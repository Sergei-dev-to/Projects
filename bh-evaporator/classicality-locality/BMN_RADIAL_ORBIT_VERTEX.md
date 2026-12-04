# Fixed-rank radial/orbit vertex

2026-09-07. A new calculation in this workspace, not an established novel
physics result. The proposed linear internal-source resonance cancels
through the tested orders. No receiver record or common-emergence mechanism
has been demonstrated.

## Question and scope

The previous preflight found omega_b=mu/3 for a stable fuzzy sphere's radial
mode, equal to the modulation frequency of an almost circular SO(6) orbit.
Does this cause a moving probe to resonantly excite the source?

Fix R=M_11=mu=1, source rank n and point-probe rank one. Set

    X_source^i = q(t) J_i,  q(t)=1/3+b cos(2 omega t+phi),
    x_probe^4 = (r+epsilon) cos(omega t),
    x_probe^5 = (r-epsilon) sin(omega t),  omega=1/6.

The source center remains at the origin at tree level. Both perturbations
satisfy their linearized tree equations, with fixed matrix ranks; the Gauss
constraint sum[X^I,Xdot^I]=0 holds for this background. This is a vertex in
one fixed Hamiltonian, not an imposed change in the source representation.

The calculation extracts the coefficient of b*epsilon in the one-loop
effective action, through r^-8. It does not solve source recoil, prepare a
quantum superposition of source vacua, or compute a receiver density matrix.
Large separation and weak loop corrections remain required.

## Inputs and construction

The background-gauge boson, squared-fermion and ghost operators are those in
[Gray, Sahakian and Warfield, section 2.2, equation 41](https://arxiv.org/html/2103.06941).
We use their operators, not their truncated potential. For a point probe,
sum K_I^2=(x^2+C_2 q^2)1, C_2=(n^2-1)/4. All other source matrices are
ordinary finite-dimensional SU(2) generators. Euclidean velocities are
continued as v_E=i v and qdot_E=i qdot.

The weighted functional determinant is

    W = Tr log D_b - (1/2)Tr log D_f - 2 Tr log D_g,
    D_s = -d_tau^2 + r^2 + V_s(t).

The code reports coefficients in W per unit time. An overall conversion
sign to the Lorentzian Lagrangian is irrelevant to the zero established
here and is not silently assigned to the nonzero controls.

Each V_s has a constant part, circular-velocity Fourier modes at +/-omega,
a radial insertion at +/-2omega, and ellipticity insertions at +/-2omega
(position squared) and +/-omega (velocity). In

    Tr log(1+G V) = sum_l (-1)^(l+1) Tr[(G V)^l]/l,

we retain exactly one radial and one ellipticity insertion. Cyclically
fixing the unique radial insertion first cancels 1/l. All orderings of the
remaining insertions are retained. This keeps noncommuting matrix order.

For a closed Fourier word with external harmonics k_j, sum k_j=0, the loop
factor is

    I_l = integral dp/(2pi) product_j [(p+i omega s_j)^2+r^2]^-1,

where s_j are cumulative harmonics. Expand in omega/r, not by setting the
external frequencies to zero. After p=r u, the required integrals reduce to

    J(p,k) = integral du/(2pi) u^(2k)/(1+u^2)^p.

These are evaluated as exact rational numbers. If a word contains r^d,
its contribution to r^-P needs frequency order m=P+1-2l+d. For P<=8 all
relevant m are 0,2,4,6, and l<=8. Thus the included terms cover these
inverse-distance orders, not just a selected number of determinant terms.

The fermion check separately constructs

    H_F = q J_i gamma_i + x4 gamma4 + x5 gamma5 - i gamma123/4.

Its square agrees with the static squared operator. Also {gamma6,H_F}=0
for this restricted background. The paired first-order operator therefore
has no continuously varying determinant phase in the connected, gapped
expansion used here. This check does not extend to general matrix backgrounds.

## Results

For n=1,2,3,4 at phase zero, the coefficient of b*epsilon vanishes through
r^-8 within numerical precision. The orthogonal phase is also checked at
n=2. The n=2 r^-8 phase-zero result is additionally
an exact rational cancellation:

| Weighted sector | Coefficient of b*epsilon/r^8 |
|---|---:|
| Boson | 43789/1492992 |
| Fermion | -43322/1492992 |
| Ghost | -467/1492992 |
| Total | 0 |

The exact implementation scales the rank-two Gaussian-rational matrices to
integer matrices, checks that products stay within exact floating-integer
range, and accumulates their loop coefficients as Fractions. This verifies
arithmetic, not the physical operator derivation by itself.

Crucially, setting all external frequency shifts in the propagators to zero
instead gives

    W_instantaneous[b*epsilon/r^8] = 245/373248.

The omitted frequency-dependent terms cancel that number. A static
square-root potential would therefore create a false linear resonance at
this order. This is why matching frequencies or differentiating a potential
is not sufficient for the proposed source-disturbance estimate.

At order r^-6, an independent instantaneous-polynomial check gives

    partial_q W_static = (C/r^5) f(v^2/r^2),  C=n(n^2-1)/4,
    f(s) = -1/20736 - 25s/288 + 35s^2/16.

This derivative is not zero on the circular orbit. But its mixed radial/
ellipticity cycle coefficient is

    -(5C/41472)(36 omega^2-1)(3276 omega^2+1),

which vanishes at omega=1/6. The determinant computation agrees with this
expression also at deliberately off-shell frequencies. Those nonzero
off-shell controls are diagnostics, not physically stable probe solutions.

## Independent checks and limits

Seven tests cover:

- Clifford algebra and the known Lorentzian point-probe polynomial from
  [Lee and Wu, section 5](https://arxiv.org/html/hep-th/0301246).
- Squaring the first-order fermion operator and its chiral pairing.
- Exact two-propagator loop integrals, cyclic invariance and independent
  numerical quadrature for multi-propagator frequency integrals.
- The ghost coefficient against the independently resummed scalar bubble
  with m^2=r^2+C_2 q^2 and external frequency 2omega.
- Several finite source ranks, an orthogonal radial phase and off-shell
  controls; the rank-one source has no radial degree of freedom.
- The static radial polynomial and exact next-order cancellation above.

The full phi=pi/2 check is currently rank two; phase zero spans n=1..4.
There is no all-rank theorem or all-order Ward identity proved here. Source
deformations other than the radial mode, higher loops, finite-time endpoint
dressing and nonlinear ellipticity terms remain outside this result.

The vanishing cycle vertex rules out the proposed resonant term at these
orders. It does not imply no transient motion or entanglement, and says
nothing by itself about independently accessible classical records.

## Prior art and what follows

[Shin and Yoshida](https://arxiv.org/html/hep-th/0409045) already establish
the circular cancellation and the quartic leading ellipticity interaction
with fixed internal source radii. Their work is a direct benchmark, not
novelty for this program. The isolated-source protected spectrum is treated
in [Dasgupta et al.](https://arxiv.org/html/hep-th/0207050). We have not found
an explicit radial/ellipticity mixed-vertex result in the sections read,
but the search is not sufficient to establish priority or a new selection
rule. The cancellation may be a routine consequence of that established
supersymmetric structure.

The next physical question is nonlinear disturbance, not another scan of
the zero linear vertex. Expanding the instantaneous polynomial above one
step further gives a candidate b*epsilon^3/r^8 term, -35C/288 in W. This is
ONLY an instantaneous candidate: the current determinant code does not yet
include three ellipticity insertions or the epsilon^2 seagull. The r^-8
linear example demonstrates exactly why the candidate must not be used as
an excitation rate before that full calculation.

Next: compute that nonlinear on-shell vertex with all velocity/frequency
terms and seagulls. If nonzero, compare source excitation with the physical
finite-size record channel; if zero, identify the protection mechanism.

Follow-up completed in `BMN_NONLINEAR_SOURCE_VERTEX.md`: the nonlinear
coefficient survives the complete determinant at the checked ranks, and
the epsilon^2 insertion matters. A conditional receiver/force comparison
is possible, but known source anharmonicity is secularly large over its
readout time. Full quantum feedback and physical operator matching remain
open. No public record or original common-emergence claim follows yet.
Then construct receiver distributions in the projected gauge-invariant
algebra. No redundancy simulation or originality claim is justified yet.

## Reproduction

    python -m unittest test_bmn_radial_orbit_vertex -v
    python bmn_radial_orbit_vertex.py

Full suite: 628 tests in 43.788 s. Seven focused tests pass.
