# Mechanism gate: can recording preferentially stabilize locality?

Date: 2026-09-09. User requested the first mechanism gate, not a broad new
simulation program. Verdict: the plain monitoring/Zeno candidate does NOT
pass. The original common-origin aspiration remains unestablished, not ruled
out. No claim of an original theorem or priority clearance is made.

## 1. Correction to the recent framing

The recent discussion suggested feedback between record production and
geometric stability as a possible way forward. Its basic recording-to-kinetics
link was already derived and tested here in [BRIDGE1_ZENO.md](BRIDGE1_ZENO.md)
and [PUBLIC_LOCALITY_STABILITY.md](PUBLIC_LOCALITY_STABILITY.md). It is not
a new mechanism uncovered by this review. Those notes already show why
stronger recording alone does not derive locality.

The remaining question is preferential stabilization of geometric rather
than nongeometric configurations. This gate reuses the existing rate code;
the seven added checks concern that selection question and its controls.
Initial text searches missed ignored files; the archive audit was repeated
with `rg --no-ignore` before adding the checks. No earlier work was replaced.

## 2. Supplied unitary mechanism and its effective limit

Let |g> label microscopic configurations, not points in an emergent space.
Write H = diag(E_g) + V, with V Hermitian and zero diagonal. Record carriers
couple to commuting Hermitian observables A_r with values a_r(g). Use the
same fresh-ancilla collisions as Bridge 1:

    U_r(dt) = exp[-i sqrt(2 gamma dt) A_r tensor Y_r].

Retaining all carriers gives a unitary enlarged evolution. Tracing them in
the weak-collision limit gives

    dot rho = -i[H,rho] - gamma sum_r [A_r,[A_r,rho]],
    Gamma_gh = gamma sum_r (a_r(g)-a_r(h))^2.

Thus no fundamental stochastic collapse is assumed. Fresh blank carriers,
the clock, the observables, and the singular collision scaling ARE supplied.
This is not a finite-resource autonomous origin of those structures.

For a fixed pair, environmental overlap decays as exp(-Gamma_gh t).
If coherences relax fast compared with populations, their leading
adiabatic elimination gives, with Delta_gh=E_g-E_h,

    rho_gh ~= -i V_gh (p_h-p_g)/(Gamma_gh+i Delta_gh),
    k(h <- g) = 2 |V_gh|^2 Gamma_gh/(Gamma_gh^2+Delta_gh^2).

This is an asymptotic effective rate, not exact at arbitrary finite gamma.
The approximation requires the appropriate separation of coherence and
population timescales. In particular, inverse-linewidth suppression applies
when Gamma dominates detuning and coherent mixing. At fixed nonzero Delta,
increasing Gamma below |Delta| can instead increase the rate.

The mechanism is established prior art:
[Bauer, Bernard and Tilloy](https://arxiv.org/html/1410.7231v2), Sections II
and III.1, distinguish the population and conditioned-trajectory limits and
the required time scaling. The unitary strong-coupling formulation is also
explicit in [Facchi and Pascazio](https://arxiv.org/html/quant-ph/0201115),
especially Eqs. 9 and 19-22: measurement-defined sector weights are preserved
in the ideal Zeno limit. Neither result dynamically identifies spatial sectors.

## 3. What this mechanism cannot supply on its own

The pairwise rate obeys

    k(h <- g) = k(g <- h).

There is no directional preference for the member called geometric. For
the full reduced generator, L(I)=0 exactly. For a connected, nondegenerately
monitored system with a unique stationary state, that state is I/dim(H).
Stationary probabilities of sectors then reflect their dimensions, not a
preference inferred from their public readability. Detuned diagonal energies
do not turn this pure-dephasing bath into a low-temperature bath.

IMPORTANT LIMIT: symmetric rates do not forbid kinetic bottlenecks or
different lifetimes in general. A state-dependent pattern of rates can
produce metastability while the stationary measure remains uniform.
The missing claim is why the bottlenecks should protect geometric sectors.
That dependency must be derived, not inferred from unitality or assumed away.

## 4. Explicit graph control

Use n labeled vertices, M=n(n-1)/2 possible edges, and one qubit per edge.
This supplies graph kinematics but no preferred distance, degree, or graph.
Monitor every edge occupation with the same strength and take

    A_e = n_e,   H_flip = J sum_e X_e.

For any two graphs, Gamma_gh = gamma d_H(g,h), where d_H is edge Hamming
distance, NOT distance between physical vertices. Every single-edge change
therefore has

    Gamma = gamma,   k = 2 J^2/gamma.

A shortcut addition and an ordinary edge change of the same amplitude are
equally monitored. Every individual graph has M allowed flips and the same
effective departure rate M k. Increasing gamma slows all of them equally.
The exact Lindblad model has the unique stationary state I/2^M: commuting
with every monitored occupation forces a stationary state to be diagonal,
and the connected flip Hamiltonian then forces all its populations equal.
Under that stationary distribution each edge is present with probability 1/2.
This does not preferentially produce bounded-degree spatial graphs.

An exact finite-period control, without adiabatic elimination, gives the same
absence of an initial-graph preference. Evolve with H_flip for dt and then
write perfect edge records. Each edge flips with probability sin^2(J dt),
and the probability of returning to ANY initial graph is

    P(g -> g) = cos(J dt)^(2M).

This control is not Lee's native Hamiltonian and is not a proposed new
emergent-gravity model. Its purpose is to expose the information the bare
recording mechanism lacks. In particular, identifying a preferred graph
projector in the recording coupling would insert the answer into the input.

## 5. Public accessibility is a separate condition

The magnitude of an environmental overlap does not determine its distribution
among record fragments. An explicit two-record control starts with conditional
environmental states |00> and |11>, each independently readable on either bit.
An environment-only unitary maps them to the orthogonal Bell states Phi+ and
Phi-. Each one-bit reduced state then equals I/2 for both alternatives.

The source's reduced state is unchanged because the conditional Gram matrix
is unchanged. Fragment redundancy has disappeared. This is ordinary quantum
encoding, not a new discovery. It prevents attributing the source's subsequent
autonomous dynamics to how public the departed record happens to remain.
Actual continuing interactions/backreaction would be a different setup.

## 6. Does adding matter backreaction rescue the sign?

A possible repair is to derive both record production and real backreaction
from graph-dependent quantum matter, rather than keep only pure dephasing.
For prescribed graph histories its influence functional has the form

    F[g_+,g_-] = Tr_m(U[g_+] rho_m U[g_-]^dagger).

Its full phase and magnitude contain more information than a single
distinguishability rate. A derived induced energy, dissipation, or kinetic
constraint could change the selection problem. That possibility alone is
not a mechanism-gate pass.

One inexpensive static sign control uses permutation-invariant harmonic matter:

    H_m(g) = (p^T p + q^T(m^2 I + kappa L_g)q)/2,
    E_0(g) = Tr sqrt(m^2 I + kappa L_g)/2,   m>0, kappa>0.

At fixed n and regular degree d, expansion for kappa ||L|| / m^2 << 1 gives

    E_0 = nm/2 + kappa nd/(4m)
          - kappa^2 n(d^2+d)/(16m^3)
          + kappa^3 [n(d^3+3d^2)-6 T(g)]/(32m^5)
          + O(kappa^4 Tr L^4/m^7),

where T counts triangles. The leading topology-sensitive term favors
triangles, not necessarily an extended connected geometry.

Exact example at m=kappa=1: compare the eight-vertex cube with two disjoint
complete four-vertex graphs. Both have eight vertices, degree three, and
twelve edges. Their Laplacian spectra are respectively

    cube:        0,2,2,2,4,4,4,6
    two cliques: 0,0,4,4,4,4,4,4.

The induced ground energies are 7.775053833135296 and 7.708203932499369.
The disconnected arrangement is LOWER by 0.06684990063592622. This is a
finite static control, not a proof about thermodynamic geometry or actual
unitary population selection. It neither derives a record channel nor rules
out other matter models. It shows why adding backreaction is not enough
without calculating its sign against genuine competitors.

The familiar graphity construction explicitly supplies preferred-valence
and loop-energy terms; see [Konopka, Markopoulou and Severini](https://arxiv.org/html/0801.0861),
Sections II.3.1-II.3.3. Such terms are legitimate model ingredients, but
their geometric preference must not be credited to record formation.

## 7. Gate decision and verification

The simple recording/Zeno mechanism fails the geometry-preference gate.
Do not advance it to a large discrimination simulation or stronger-monitoring
parameter sweep. This outcome is an application of known physics, not an
original common-emergence result or a no-go for all unitary models.

A repaired proposal may reenter only with a specified microscopic coupling
and a derived preference or protection mechanism for geometric organization.
Population bias and finite-time protection are both admissible routes; neither
may be replaced by mere coherence suppression. Degree-matched connected
nongeometric competitors, including expander-like structures, must ultimately
be considered, not only empty and complete graphs. No such repaired proposal
has passed in this work.

Reproduce from this directory:

    python -m unittest test_record_stabilization_gate test_record_zeno_geometry test_public_locality_stability

Seven new checks plus the twenty-one existing focused tests: 28 tests pass
in 0.213 s. The oscillator energies were also printed independently from
their finite Laplacian spectra. No broad suite rerun or new dynamics engine.
