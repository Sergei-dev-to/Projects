# Source recoil and the physical probe receiver

2026-09-07. The aggregate source center is no longer clamped. A projected
physical-probe quadrature is specified, and the conditional receiver bound
is transported to that probe. This is not a full BMN channel theorem or an
autonomous public-record construction.

## Exact center separation

The BMN action's global U(1) trace coordinate is a free oscillator. Adding
an identity matrix to an SO(6) coordinate changes neither commutators nor
the SO(3) Myers interaction. The trace and traceless kinetic/mass terms
separate. This is established matrix-model structure, directly visible in
[Shin and Yoshida, section 2](https://arxiv.org/html/hep-th/0409045).

For source mass S and unit-mass probe, define

    R=(S x_s+x_p)/(S+1), r=x_p-x_s, eta=S/(S+1), delta=1/(S+1).

The center/relative Lagrangian is

    (S+1)(Rdot^2-omega^2 R^2)/2 + eta(rdot^2-omega^2 r^2)/2.

For each circular polarization, physical annihilators c (probe), d
(source center) and canonical relative/total-center annihilators a,C obey

    a=sqrt(eta)c-sqrt(delta)d,
    C=sqrt(delta)c+sqrt(eta)d.

An initially coherent probe and vacuum source center become coherent
relative and total-center modes, with amplitudes sqrt(eta)alpha and
sqrt(delta)alpha. The inverse transformation gives the actual probe from
the interacting relative mode and the FREE total-center mode. After
discarding the source center this is a displaced pure-loss channel with
transmissivity eta. Replacing the free center by vacuum would be wrong:
its coherent displacement makes the source stay in vacuum when there is
no interaction.

The global-center decoupling is exact. Identifying the remaining relative
mode with the chosen low-energy orbital normal form still assumes the
matrix-to-effective matching used in the preceding gates.

## Finite mass changes the effective coefficients

If A0=r^2/6 and B0=epsilon^2/6 denote the physical-orbit parameters, the
relative occupations are A=eta A0, B=eta B0. The same cycle action now gives

    chi_eta(K)=-36/eta^2 [c7/(6K/eta)^(7/2)+c9/(6K/eta)^(9/2)].

Equivalently, use the previous chi function with c7 multiplied by eta^(3/2)
and c9 by eta^(5/2). The single- and pair-radial coefficients, expressed
as functions of the canonical relative K, are multiplied by eta^(5/2).
Tests match all three symbols to the original physical-orbit action.

At K=A, chi_eta=chi_infinite_mass/eta^2. The physical probe mean separation
also acquires a factor sqrt(eta) from the output channel. Consequently

    sqrt(eta) * 2 Delta chi_eta B^(3/2) t
       = 2 Delta chi_infinite_mass B0^(3/2) t.

Thus the leading time to a fixed physical-probe signal is unchanged, not
obtained by ignoring recoil. Carrier and source error bounds are
recalculated with the finite-mass coefficients and relative occupations.

For relative quadrature mean mu_s and variance V_s, the physical probe has

    mu_p,s=sqrt(eta)mu_s + delta mu_initial_probe,
    V_p,s=eta V_s+delta/2.

The displacement is common to both source alternatives. The SAME chosen
quadrature/midpoint test uses these physical distributions. Trace distance
contracts through the output channel, so the prior joint-unitary error
bounds can be added without a new recoil penalty in the receiver error.
Explicit Fock-space beam-splitter tests verify moments, displacement,
source occupation and contraction of branch distinguishability.

## Recoil is nevertheless a source disturbance

In the Kerr reference calculation, write

    <a>/sqrt(B)=exp[-i phi+B(exp(-2i phi)-1)], phi=chi_eta t.

The source's counterrotating center occupation after recombination is

    n_center,- = 2 delta B [1-Re(<a>/sqrt(B))].

The code evaluates this with expm1 to avoid cancellation. This includes
the common orbital deflection, not merely the difference between source
branches. The reference carrier also deflects. If ell bounds the derivative
of chi_eta, its source-center occupation is bounded by

    n_center,+ <= delta A [t(B^2+B)ell]^2.

This follows from the exact Poisson finite-difference expression for the
carrier's first moment and 1-cos(x)<=x^2/2; an independent number sum checks
it. It does not assume a coherent carrier remains exactly coherent.

In the reference product evolution, probability of leaving the initial
source-center vacuum is at most the sum of these two occupations. Add the
joint-state trace-distance bound to control the probability in the chosen
interacting normal form. This latter source bound includes its aggregate
center and calculated radial sector; other source modes are still absent.

For distance ratio 10, epsilon/r=.1 and target separation 12:

| Quantity | S=100000 | S=100000000 |
| --- | ---: | ---: |
| Physical-probe receiver error bound | .113578 | .00966457 |
| Reference counter-center occupation A | .755647 | .00075575 |
| Reference counter-center occupation B | .823046 | .00082317 |
| Carrier-center occupation bound A | .0474722 | .0000474722 |
| Carrier-center occupation bound B | .0426671 | .0000426671 |
| Included-source vacuum escape bound A | .939250 | .00448786 |
| Included-source vacuum escape bound B | .942853 | .00271723 |

The small-rank example was not certified by the previous quantum bound
either. The new point is that small RADIAL excitation does not imply an
undisturbed quantum source center. At large S the physical probe's window
survives this check, but the stronger source-vacuum bound is much looser
than the radial-only escape bound. Changing the center state is not itself
a change of the source partition or a general loss of geometric validity.

The large-S readout still takes approximately 5.027e30 mu^-1. Nothing in
the center transformation establishes the accuracy of omitted interaction
terms over that time.

## A gauge-invariant physical probe quadrature

Choose a fixed cutoff Lambda=S^2/1000 and

    M=sum_(i=1)^3 X_i^2, P=1_[0,Lambda](M).

On the large-S classical source configurations (S) and (S/2,S/2), the
point probe has M=0 while source eigenvalues are (n^2-1)/36. The SAME
cutoff selects the one-dimensional probe block in both branches. P is
gauge covariant, so the transverse observables

    Q_a=Tr(P X_a), Pi_a=Tr(P Pi_a_matrix), a=4,5,

are gauge invariant. The source-center observables use I-P, with its
coordinate divided by S and its momentum left as a total momentum.

This is an application of established projected target-space algebras,
not a new definition of locality. See
[Das et al., sections 2.2 and 3](https://arxiv.org/html/2011.13857).
Their discussion also cautions about momentum operators at a projection
boundary. Here the selection depends only on X_1,X_2,X_3, whereas the
readout momenta differentiate X_4,X_5. Thus no derivative of P occurs in
these transverse commutators. On the rank-one sector,

    [Q_a,Pi_b]=i delta_ab Tr(P^2)=i delta_ab,
    [Q_probe,a,Pi_source,b]=0.

These are exact kinematic statements in the coordinate representation,
where the entries of P are functions of commuting configuration variables.
They do not claim P is constant under the full Hamiltonian. Numerical
matrix tests check both source branches, arbitrary gauge rotations and
the canonical completeness identities in a Hermitian matrix basis.

The counterrotating probe annihilator is (a4+i a5)/sqrt(2). Its quadrature
is the explicit physical observable

    Q_theta = sqrt(omega/2)(cos(theta)Q4+sin(theta)Q5)
              +[sin(theta)Pi4-cos(theta)Pi5]/sqrt(2omega).

It acts in the projected probe algebra; it is not an observable requiring
joint access to a source-relative coordinate. Its spectral POVM supplies
the quadrature/midpoint readout used above.

Unresolved matching: the rank-one spectral sector must remain reliable
in the quantum state, and the physical projected operator must be matched
to the dressed slow oscillator after integrating out fast matrix modes.
The kinematic commutator does NOT prove those dynamical statements.
This projector also selects one point probe by its SO(3) extent; it does
not provide independently localized fragments for many point probes.

## What this changes and what to do next

The relative-coordinate readout and clamped source have been replaced by
a physical-probe channel and a recoil estimate. This strengthens the
conditional geometric-source readout calculation, not the claim that
classicality and spacetime are the same transition.

One more assumption is now explicit: the quadrature phase is defined in
an orbital interaction frame. Implementing it requires a phase reference;
the calculation is not yet an autonomous record. At large coherent
occupation a fixed laboratory quadrature can demand a very precise fast
orbital phase. This requirement was not bounded by merely quantizing the
carrier's dynamical fluctuations.

Next bounded readout check: use an energy-conserving, two-polarization
probe observable such as a_+^dagger a_- and its adjoint to ask whether
the same source information is available without imposing the rapid
orbital clock phase. Derive its moments from the same finite-mass normal
form; do not add a clamped reference oscillator. A spatial frame and
initial preparation may still remain supplied and must be named.

Non-radial bosonic/fermionic source channels, projector/slow-operator
matching, higher-order errors and multi-probe dynamics also remain open.
No new physical mechanism or research priority is established by the
known center separation or the projected-algebra construction.

Code: `bmn_recoil_receiver_gate.py`. Ten focused tests:
`python -m unittest test_bmn_recoil_receiver_gate -v`.

Follow-up completed: `BMN_STOKES_RECEIVER_GATE.md` removes the rapid orbital
clock with a physical Stokes observable, including carrier response and
finite-carrier noise. Its conditional error bound is .00943600 at S=1e8,
but it retains an orientation axis. `BMN_PROBE_PAIR_GATE.md` then tests a
native SO(3) occupation channel: its lowest-ellipticity pair amplitude
cancels through r^-9 for all source ranks. Neither result establishes an
autonomous public record or supplies the missing full-model error bounds.
