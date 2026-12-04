# BMN orbit and physical-source preflight

2026-09-07. Five focused checks pass. Known physics reproduced; no original
record mechanism, quantum channel, or common-emergence result established.

## What the microscopic action rules out

Use M_11=1 and the light-cone compactification radius R. Substitution of
X_i=q J_i into the SO(3) bosonic matrix action gives, by direct matrix traces,

    C = Tr(sum_i J_i^2) = N(N^2-1)/4,
    L_rad = C qdot^2/(2R) - C R q^2(q-a)^2/2,
    a = mu/(3R).

Consequently q=0,a are radial minima, while q=a/2 has

    omega_rad^2 = V''/(C/R) = -mu^2/18.

This is a saddle, not a metastable local minimum. Its classical linear
growth rate is gamma=mu/sqrt(18), independent of N and R. A wavepacket
lifetime also depends on its initial width; no universal lifetime is claimed.

The half-radius non-BPS sphere therefore cannot be used as an indefinitely
stationary massive source without another stabilization mechanism. Stable
supersymmetric spheres are not excluded. This instability is already known:
[Axenides, Floratos and Linardopoulos, section 4](https://arxiv.org/html/1707.02878).
[Sugiyama and Yoshida, sections 3 and 5](https://arxiv.org/html/hep-th/0207190)
also identify the non-BPS instability and one-loop BPS cancellation; their
explicit fluctuation example uses N=2. Our matrix-trace check covers several N.

## A complete orbital kernel is essential

Let A=N_p N_s/(M_11^9 R^3). The leading Lorentzian SO(6) correction is

    Delta L/A = 15 v^4/(16 r^7) - 7 mu^2 v^2/(96 r^5)
                + mu^4/(768 r^3)
              = (20v^2-mu^2 r^2)(36v^2-mu^2 r^2)/(768r^7).

[Lee and Wu, section 5, equations 13-16](https://arxiv.org/html/hep-th/0301246)
explicitly rotate the Euclidean velocity before matching supergravity. Their
V_eff is a Lagrangian correction, not V in L=L_0-V. On a circular orbit
v=mu r/6 the displayed polynomial vanishes. All three terms scale as
mu^4/r^3 on these trajectories: the v^4/r^7 term is not negligible there.

Independent checks in `bmn_orbit_source_gate.py`:

- Matrix SU(2) action agrees with the radial polynomial.
- The full interaction factors and cancels on the circular orbit.
- At fixed velocity its radial Hessian need not vanish on that orbit.
- For x=(r+epsilon)cos(mu t/6), y=(r-epsilon)sin(mu t/6), averaging the
  full kernel over a cycle gives

      <Delta L> = A mu^4 (35/384) epsilon^4/r^7 + O(epsilon^6/r^9).

  Terms of orders zero through three vanish. Exact symbolic angular
  averaging and numerical quadrature agree; this reproduces known physics.

[Lee, McLoughlin and Wu, sections 6.1-6.2](https://arxiv.org/html/hep-th/0409264)
give the full equal-radius membrane interpolation, its BPS zero and its
cycle-averaged comparison with the original orbital calculation. Read these
sections, the action/conventions, and selected section 5; not a complete
independent derivation of their determinants or supergravity solution.

### Consequence for the entanglement starting paper

[Gray, Sahakian and Warfield, sections 2.1-2.2](https://arxiv.org/html/2103.06941)
are now read, including their Dyson expansion and displayed potentials.
PDF equation 51 and footnote 8 were checked as text. That footnote explicitly
acknowledges mixing of nominal inverse-distance orders; this is not a newly
discovered omission. Their displayed first-line SO(6) V also has a velocity
sign different from -Delta L above. Further convention checking is needed
before attributing an error to the paper.

For our proposed application the complete Lorentzian orbital action is the
required input regardless. Dropping v^4 gives V/(A mu^4/r^3)=5/6912 on a
circular orbit even with the corrected velocity sign; the displayed negative
v^2 convention instead gives -23/6912. Neither can replace the full zero.
This does not invalidate the paper's restricted adiabatic entropy calculation.

Zero orbit action does NOT imply zero instantaneous tidal Hessian, no
entanglement, or zero finite-time distinguishability. Conversely an
instantaneous entangled ground state is not a durable receiver record.

## A fixed-Hamiltonian source comparison survives

Keep the source rank S fixed and compare SU(2) representation partitions
(S) and (S/2,S/2), with S even. They are inequivalent configurations of the
same matrix Hamiltonian, not different couplings. Their classical internal
energy and angular momenta vanish and p^+=S/R agrees. The partitions have
different gauge-invariant quadratic Casimirs.

[Dasgupta, Sheikh-Jabbari and Van Raamsdonk, section 8](https://arxiv.org/html/hep-th/0205185)
discuss the weak-coupling vacua and their different perturbative control.
The later treatment [Lin, section 2](https://arxiv.org/html/hep-th/0609186)
explains fermion-zero-mode suppression of vacuum tunneling and protected
energies. Read that section's instanton/protection argument, not its full
strong-coupling geometry calculation. Protection of an isolated vacuum is
not proof that it remains unchanged under a non-BPS measuring probe.

In rescaled mu=alpha=1 units, define M3=sum_b n_b^3 for source partition
{n_b}, and let p be the probe rank. At one loop quadratic block-pair sectors
add. The known near-circular cycle action then has the coefficients

    <Delta L> = epsilon^4 [c7/r^7 + c9/r^9 + ...] + O(epsilon^6),
    c7 = (35/384) p S,
    c9 = -(385/55296) p [2 M3 + (2p^2-1) S].

The two-body coefficients come from
[Shin and Yoshida, equations 1.2 and 5.7](https://arxiv.org/html/hep-th/0409045).
Their zero quadratic and leading quartic ellipticity terms are direct prior
art. Read the setup and section 5 summary; their determinant evaluation has
not been independently reproduced. Summing over source irreps is our simple
one-loop application, not a claim of a new interaction.

At fixed S and p the leading term cancels from the source contrast:

    Delta c9/c7 = -(11/72) Delta M3/S
                = -(11/2) Delta <r_source^2>,
    <r_source^2> = (M3-S)/(36S).

For (12) versus (6,6), Delta c9/c7=-16.5, to be divided by r^2 in the
relative interaction contrast. Restoring units multiplies Delta M3/S by
(alpha mu)^2. The source size comparison must remain within r much larger
than both source radii. Finite-size information is not absent, but the
leading universal field cannot distinguish these fixed-charge preparations.

This is multipole physics, not novelty. A nonzero conditional action phase
does not establish record distinguishability: a phase common to the entire
receiver state is unobservable. Need an actual receiver state and observable.

## Access gate and next calculation

A gauge-invariant receiver algebra is not categorically unavailable.
[Das et al., sections 2.2 and 3](https://arxiv.org/html/2011.13857) construct
projected matrix subalgebras and relate probe effective actions to them.
[Gautam et al., section 3.3 and discussion](https://arxiv.org/html/2204.06472)
distinguish this construction from gauge-fixed matrix entanglement and discuss
its limitations. These are prior art; read selected sections only.

For separated SO(6) centers, a candidate is P_I=1_I(n_a X^a) and traces of
products P_I X^a P_I, with an interval selecting the receiving block but
not the source. On the separated classical configuration this is a probe
observable, unlike directly reading the source Casimir. The axis/interval,
initial separation, clock and BMN deformation are supplied conditions.

Before a receiver map, test a possible internal-source resonance. The radial
calculation above gives omega_b=mu/3 at the stable minimum, while the probe
radius squared contains 2r epsilon cos(mu t/3). These frequencies match.
This is only kinematics: a nonzero physical coupling has NOT been derived.
Differentiating a BPS radius with respect to matrix rank would change the
state/charge and cannot substitute for a radial fluctuation at fixed rank.
Velocity-dependent radial vertices could cancel an apparent static force.

Further read: sections 5.2, 6.3 and selected appendix C.2 of 0205185 give
the breathing oscillator and its occupation-dependent energy shift. The
single-quantum shift vanishes at the displayed order, so a generic detuning
cannot simply be assumed. In
[the follow-up protected-multiplet analysis, sections 5.1 and selected 6.2-7](https://arxiv.org/html/hep-th/0207050),
the lowest radial oscillator belongs to a protected single-particle multiplet
in the stated single-membrane perturbative setting. Protection of that
isolated level does not establish decoupling after adding moving probes.

Next calculation: the full fixed-rank, gauge-constrained radial/probe
interaction vertex near a circular orbit, including velocity vertices and
allowed intermediate states. Test whether a resonant term survives. If it
does, compare excitation of the source with accumulation of information in
the projected receiver algebra. If it cancels, identify the selection rule
before deriving the next nonzero receiver channel. Then test whether a
source-dependent observable distribution survives a full orbit, including
preparation/readout dressing and recoil. A multiple-receiver extension must
retain same-order probe-probe terms. No record simulation is yet justified.

## Reproduction

    python -m unittest test_bmn_orbit_source_gate -v
    python bmn_orbit_source_gate.py

Five focused tests pass; full suite: 621 tests in 40.752 s. These checks qualify the candidate and prevent
known cancellations from being mistaken for a classicality mechanism.
