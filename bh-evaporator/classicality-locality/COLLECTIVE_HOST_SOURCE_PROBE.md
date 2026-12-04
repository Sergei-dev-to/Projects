# Collective host, energy coupling, and the record requirement

Date: 2026-09-10. Bounded constructive audit. No common-emergence candidate
admitted and no novelty claim. This is not a reopened condensate phase-source
or thermal no-record program.

## Question and existing boundary

Can the same organizing variable of a unitary collective host both couple
universally to probe energy and become redundantly recorded, without a
separately imposed classicality-dependent source switch?

Read PHONON_RECORD_GATE.md, BEC_PHASE_SOURCE_GATE.md and
NEUTRAL_CONDENSATE_GATE.md before drawing conclusions. They already establish
that acoustic propagation, phonon backreaction and recordability are different
requirements. The first gate also rejects extrapolating a thermal isolated-pair
null to a coherent frequency ladder. None of those decisions is reversed here.

## 1. A real native coupling, not an attached measurement term

Set hbar=1. In a weakly interacting Bose host with mass m, density n, and
repulsive contact coupling g, the Bogoliubov dispersion is

```
epsilon_k = k^2/(2m)
omega_k(n) = sqrt[epsilon_k (epsilon_k + 2g n)]
n * partial_n log(omega_k) = g n/(epsilon_k + 2g n).
```

Here n labels homogeneous stationary number sectors of the SAME microscopic
Hamiltonian at fixed volume, using a number-conserving Bogoliubov expansion
or tracking the condensate chemical phase. It is not an arbitrary variation
at fixed external chemical potential: in that latter calculation the atomic
diagonal coefficient is epsilon_k-mu+2g n, and its derivative is different.
Promoting this family derivative to an independently evolving local quantum
density mode requires the phase/number constraints and derivative terms too.

Consequently, for a slow small density variation and low-momentum probes,

```
epsilon_k << 2g n:
delta omega_k/omega_k = delta n/(2n)
                     * [1 - epsilon_k/(2g n) + O(epsilon_k^2/(g n)^2)]
delta H_probe,adiabatic = (delta n/(2n)) H_phonon,excitation
                         + dispersive corrections.
```

The same native density dependence gives a probe phase shift and, by
Hellmann-Feynman, the generalized force of a populated probe on the slow
background coordinate. For a single phonon in a volume V, n=N/V,

```
partial_N omega_k = g epsilon_k/(V omega_k)
                 = omega_k/(2N) + acoustic corrections.
```

This derivative is nonzero. Its 1/N behavior is the ordinary response to a
change of an extensive background coordinate; it is not absence of
single-excitation backreaction. A physical density response additionally
requires the host susceptibility and number/boundary constraints. No static
localized solution or Newtonian far field is inferred from this derivative.

This is a positive common-vertex statement: coupling to the host variable and
probe backreaction are not independently adjustable within this branch.
It is also standard acoustic/adiabatic physics, not a discovered equivalence
principle. Different species or branches can have different dispersions and
couplings; a single Goldstone branch is not spin-2 gravity. Laboratory space,
a stable condensate regime, scale separation and a time reference are inputs.

## 2. The eigenfrequency derivative is not the whole interaction

Within that number-conserving stationary-background family, use one pair of
fluctuation modes +k,-k and keep the quasiparticle basis fixed at n=n0. Write

```
H_k(n) = A(n) [a_k^dag a_k + a_-k^dag a_-k]
         + B(n) [a_k a_-k + a_k^dag a_-k^dag] + scalar,
A = epsilon_k + g n,  B = g n.
```

For a_k=u b_k+v b_-k^dag with real u,v,

```
u^2-v^2=1,  u^2+v^2=A/omega,  2uv=-B/omega,
(u+v)^2=epsilon_k/omega.
```

Direct substitution therefore gives, at n0,

```
partial_n H_k = (g epsilon_k/omega_k)
 [b_k^dag b_k + b_-k^dag b_-k + b_k b_-k + b_k^dag b_-k^dag]
 + scalar.
```

The family derivative has anomalous pair terms at the same vertex order as its
diagonal energy coupling. Dropping them requires an adiabatic or rotating-wave
estimate, not merely large occupation. Instantaneous diagonalization also
changes the physical source/probe identification and observables.

Thus a claim that thermal modes never record a changing density, based only on
the diagonal frequency shift, would be unjustified for the full Bose theory.
Endpoint dressing, mode conversion, pair creation and recoil are not optional
when they contribute at the claimed record-error order.

## 3. What universal phase coupling does and does not record

A clean conditional control can be stated in a COMMON incoming/outgoing probe
algebra. Suppose an adiabatic cycle, or a specified pure phase-delay sector,
returns to the same asymptotic probe Hamiltonian and gives

```
U_x = exp[-i t (1+a x) H_E].
```

For any energy-stationary input [rho_E,H_E]=0,

```
rho_E|x = U_x rho_E U_x^dag = rho_E
```

for every x. No fragment of that bath can distinguish the alternatives. Yet
source coherence can be multiplied by

```
L(x,y) = Tr[rho_E exp(-i a(x-y)t H_E)],
```

whose magnitude can be small. Purifying the bath changes joint access, not
this marginal statement. The result is elementary controlled-unitary physics,
and is limited to the declared phase-delay sector.

Conversely, a coherent probe (|E0>+|E1>)/sqrt(2) acquires a relative phase. Two
host alternatives separated by delta x have overlap modulus

```
abs(cos[a delta x t (E1-E0)/2]).
```

For m initially independent such probes, the overlap is its m-th power and
the equal-prior Helstrom error is

```
[1-sqrt(1-abs(cos[a delta x t (E1-E0)/2])^(2m))]/2.
```

This demonstrates record capacity, not its spontaneous production. It supplies
the probes' clock coherence, preparation and discrimination measurement. It
does not establish disjoint spatial receivers, a full quantum background
superposition, or accumulated backreaction bounds. Calling these probes
classical records in advance would beg the question under investigation.

## 4. Primary-source comparison

- [Keser and Galitski, 1612.08980v3](https://arxiv.org/pdf/1612.08980): checked
  the opening microscopic/hydrodynamic equations and dispersion, and the
  stated geometric backreaction construction. Phonon stress sources the
  background equations, and response/noise follow from the same fluid theory.
  This directly precedes the common-vertex idea; it is not a fragment-record
  theorem. The geometric description and its dispersive limitation are prior.
- [Sindoni, 1011.4411](https://arxiv.org/html/1011.4411), introduction and
  section II: multicomponent monometricity and analogue universal coupling
  need stronger conditions than one Goldstone mode. The source-specific
  phase problem remains as documented in BEC_PHASE_SOURCE_GATE.md; it is not
  re-audited or generalized here.
- [Lee and Korbicz, 2304.12222](https://arxiv.org/html/2304.12222), sections
  II-III: independently readable environmental information differs from
  decohering power. Their conditional/environmental treatment states a
  recoil-less approximation. The distinction and metrological ingredients
  used above are established, not new horizon physics.

## Decision

The constructive calculation finds restricted universal energy coupling and
single-excitation backreaction in an actual collective host. It finds no
additional implication that forces that host variable to become public.
Stationary phase-delay probes and coherent probes separate those requirements,
while the full fixed-basis vertex prevents a false fluid-wide no-record claim.

No simulator or parameter campaign is admitted. Reconsider only with a
specified native state and dynamics that GENERATE outgoing distinguishable
fragments, with a controlled quantum background and retained recoil, rather
than supplied coherent meters. Even that would establish a common acoustic
mechanism in supplied laboratory space, not emergent GR or general sourcing
universality. No universal state-count or Planck-scale transition follows.

Verification: analytic differentiation and Bogoliubov substitution; no new
numerical tests. This file is the only artifact changed in this bounded audit.
