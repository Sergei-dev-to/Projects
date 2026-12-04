# Fracton recoil: density is not a complete bath state

Status: closure diagnostic verified; main common-emergence route retired
after the all-sector access audit below. Not a refutation of fracton gravity.

## Primary literature gate

[Pretko, Emergent gravity of fractons (2017)](https://arxiv.org/html/1702.07613),
Sections II-III, uses dipole-conserving correlated motion to motivate a
matter-dependent effective inertia and geometric description. Equations
13-14 replace surrounding matter by a density contribution to hopping.
The model supplies laboratory space and a rank-two gauge constraint; the
Newtonian scaling argument in III.3.2 is explicitly heuristic. III.3.3
also includes a repulsive gauge potential in the minimal gapless model.
This is a quantum model, not evidence that gravity lacks a quantum
counterpart. The main text through IV was read; the appendices were not.

[Oh, Han and Lee, Fractonic Quantum Quench (2023)](https://arxiv.org/html/2311.13156),
main text, already studies density-dependent dipole correlation fronts in
the dipolar Bose-Hubbard model. One-body off-diagonal correlations vanish
by the dipole constraint while dipole correlations propagate. The observed
front and effective group velocity must not be silently promoted to a
state-independent rigorous signal bound. This is prior art for the tempting
"more matter, faster emergent cone" calculation; reproducing it is not our
new contribution. Its spatial locality is supplied too.

## Independently specified diagnostic

The following finite model is a check of a density-only closure, NOT a
microscopic derivation of either cited Hamiltonian or Eq. 13 in Pretko.
Use N distinguishable bath coordinates and one probe on odd-length open
chains of L sites. T raises position by one and annihilates the upper-edge
state. All elementary couplings have unit strength and hbar=1:

    B = sum_j T_j^dagger,
    H = -(T_S B + T_S^dagger B^dagger),
    P = X_S + sum_j X_j,       [H,P]=0.

This conserves the real finite-chain dipole, not a quantity modulo a
periodic circumference. The pair coupling is a supplied effective
interaction within a cluster. No range-dependent propagator, gauge modes,
bath self-Hamiltonian or emergent causal structure is derived here.

Put the probe at its central site. Compare two bath states:

    rho_diag = (I/L)^(tensor N),
    rho_corr = twirl_P[ (|u><u|)^(tensor N) ],
    |u> = sum_x |x>/sqrt(L).

Twirl means deletion of matrix elements between different total bath
dipoles. Both states have exactly the SAME complete joint position
distribution, L^-N, not merely equal mean density. They have the same
total-dipole probabilities, commute with that dipole, and need no external
dipole phase reference. The second retains coherences inside its dipole
sectors. This does not assert equal resources in every other respect.

For centered probe and early time t,

    <X_S^2(t)> = C t^2 + O(t^4),
    C = <B^dagger B + B B^dagger>.

Writing q=(L-1)/L, direct matrix elements give

    C_diag = 2 N q,
    C_corr = 2 [N q + N(N-1) q^2].

The cross terms T_j T_k^dagger commute with total bath dipole and therefore
survive the twirl. Their expectation is q^2 for j != k in rho_corr and
zero in rho_diag. Meanwhile <B>=0 in BOTH states. Thus replacing B by
its expectation incorrectly suppresses both motions, and replacing it
by a scalar inferred only from position density cannot distinguish them.

For L=3, N=1,2,3,4, the coefficients (correlated, diagonal) are

    (4/3, 4/3), (40/9, 8/3), (28/3, 4), (16, 16/3).

At N=64 the analytic ratio is 43. This is a short-time coefficient, not
a measured speed ratio, an asymptotic dispersion, or a universal number.
The time window must shrink when the Hamiltonian norm grows with N.

## What the gate changes

Finite density does not alone close this probe dynamics, even if every
classical position statistic of the recoil bath is specified. The omitted
quantity is inter-bath coherence inside a conserved sector, not an absent
external phase reference. This is ordinary coherent versus incoherent
addition of recoil channels, made explicit here; no priority is claimed.

Conversely, <B>=0 does not mean particles cannot move or that relational
coherence is absent. Those would be false negative conclusions from a
one-body mean-field description. A valid geometric response test must
retain the relational probe/recoil algebra, not trace the recoil and call
the resulting diagonal probe state a classical spacetime.

No classical records were generated or measured in this calculation. The
fact that rho_diag is diagonal in position is not public redundancy. Its
different dynamics cannot be presented as a common classicality/locality
transition. Dipole conservation itself is still an input.

## Decision and next bounded question

Do not start density-only cone sweeps. The relevant unresolved calculation
would retain the SAME dipole-conserving matter as both recoil medium and
physical local receivers, and compare actual controllable signal response
with fragment record errors during unitary evolution. Before implementing
that, check whether symmetry-allowed neutral local operations can encode,
carry, and read the proposed branch at all. A source operation that changes
the conserved dipole requires including its compensating apparatus.

Use the established dipolar Bose-Hubbard model only if that access test
defines a nontrivial shared question. Do not call its supplied lattice a
derived locality, its correlation front a horizon, or known constrained
transport an original result. If the shared question reduces to ordinary
which-path decoherence on a fixed graph, reject this as a main route too.

## Verification

`python -m unittest test_fracton_recoil_gate -v`: four tests pass. They check
Hermiticity and exact dipole conservation, equal position probabilities
and positive twirled states, analytic early-time coefficients against a
double commutator, and independent matrix-exponential time evolution.
`python fracton_recoil_gate.py` prints the finite examples above.

## Subsequent all-sector access audit

For a chain with Q=sum n_x and D=sum x n_x, the density n_x commutes
with both charges. A single transfer b_x^dagger b_y has dipole change x-y;
the quadrupole q_x=b_(x-1)^dagger b_x^2 b_(x+1)^dagger commutes with both.
Consequently a neutral q_x pulse and density readout are possible; the
constraint does not prohibit local preparation or communication in general.
A density-phase pulse alone acts trivially on an exact occupation product
state, so it is not a useful signal preparation for that state.

The missing link is more fundamental: the scalar-charge gauge Hamiltonian
in Pretko's Section II already has propagating gauge modes in its
charge-free sector. The infinite-distance interpretation of an isolated
fracton's inverse mobility cannot describe all those observables too.
Different particle group speeds alone would not be a contradiction; a
claimed disconnected space with available neutral propagation is the issue.

Thus adding quadrupole encoders and local receivers would test information
transport on a supplied background, not derive a common causal geometry.
Retire that simulation as the main route. This does not exclude emergent
gravity in a more complete constrained model. It prevents treating a
species-dependent inverse mass as the disappearance of spacetime itself.
