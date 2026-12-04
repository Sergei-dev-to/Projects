# Cosmological branch access: scope and canonical-variable check

Status: source comparison and finite-mode diagnostic. Not an original
common-emergence mechanism. Do not reopen the paused fixed-background
inflation detector program under this title.

## Why this comparison

The algebraic-net lead has been closed in RESOURCE_RECORD_TRADEOFF.md:
agreement can invalidate a separating-state assumption without conveying
any source information. Its informative phase-access relation is ordinary
complementarity, not a new constraint selecting regions.

Quantum cosmology offers a more direct, but restricted, common-mechanism
precedent. A wavefunction includes geometry and matter; a semiclassical
branch supports an approximate time, while matter correlations can suppress
interference between branches. It starts with gravitational variables and
G, not a space-free substrate. It cannot settle the no-quantum-counterpart
aspiration or derive locality from arbitrary quantum dynamics.

Before any substantial implementation, the bounded hypothesis is this:
can a proposed cosmological branch-decoherence scale be interpreted as
public geometry without specifying environmental canonical variables and
physical detector access? The organization variable being compared is
the expanding/contracting semiclassical branch, not a derived metric.
Locality, mode decomposition, vacuum, and branch solutions are inputs.
An invariant detector-level distinction would favor an operational link;
a representation-sensitive reduced overlap would rule out using that
overlap alone as its evidence. It would not rule out physical decoherence.

## Sources actually read

- [Kiefer and Wichmann 1802.01422v2](https://arxiv.org/html/1802.01422):
  read introduction and molecular Born-Oppenheimer setup. Their expansion
  assumes the Wheeler-DeWitt equation; matter unitarity involves a choice
  of factorization and gravitational backreaction. Higher-order derivation
  not yet read. A timeless constraint is not itself a proved global
  unitary evolution law.
- [Nayeri 2602.21263v3](https://arxiv.org/html/2602.21263): read I-II,
  the opening spectator action, and IV.3 through the single-mode overlap.
  It compares conjugate Gaussian branch states and reports the massless
  overlap [z^2/(1+z^2)]^(1/4), z=k/(aH). Its band-integrated overlap and
  interaction-dependent decoherence are distinct quantities. The full
  influence-kernel derivation and claimed observational connections have
  not been verified here.
- [Barvinsky et al. gr-qc/9812043](https://arxiv.org/html/gr-qc/9812043):
  read introduction, wavefunction setup, Section 6. Environmental field
  redefinitions can change the reduced system state and its momentum.
  Their conformal parametrization removes real ultraviolet divergences
  in the examples studied. This dependence and the need to specify the
  system/environment split are explicit prior art, not our discovery.

## Calculation contract

Use a single real massless minimally coupled scalar oscillator on a flat
de Sitter WKB branch, with hbar=1. This is not the conformally coupled
massless field. Let q=a sigma and h=a'/a. Two familiar actions differ by
a boundary term:

    L0 = [(q'-h q)^2-k^2 q^2]/2,
    L1 = [q'^2-(k^2-a''/a)q^2]/2,
    L0 = L1 - (h q^2/2)'.

Their canonical momenta are p0=q'-h q and p1=q'. In the ordinary
Schrodinger convention the corresponding wavefunctions obey

    psi1 = exp(i h q^2/2) psi0.

At equal a, choose the expanding branch with h=k/z. For normalized
psi0(q) proportional to exp[-(R+i I0)q^2/2], the Bunch-Davies solution
gives

    R = k z^2/(1+z^2), I0 = k z/(1+z^2),
    I1 = I0-h = -k/[z(1+z^2)].

The other branch has the conjugate kernels. Reversing branch-label or
mode-conjugation conventions reverses both imaginary signs and does not
change the overlap moduli. The planned checks use the same pair of
states in each convention, not a claim that one is the preferred vacuum.

Hence the two naive reduced branch-overlap moduli are

    D0 = (1+z^(-2))^(-1/4),
    D1 = (1+z^(-6))^(-1/4).

These are different reduced quantities. A branch-independent unitary
could not change an overlap. Here h has opposite signs on the two
branches: the transformation is branch-controlled. At this approximation
level it is a unitary on branch plus oscillator, not an oscillator-only
unitary. A complete transformation of the gravitational constraint,
momenta, and backreaction is not proved by these branchwise formulas.

The covariance check must keep observables fixed: p0 in representation 1
is p1-hq. Gaussian characteristic functions of the same physical
quadrature then agree. Equal-time q-only measurements cannot distinguish
the conjugate states in either representation. This is not a ban on
other detectors; their physical coupling must be specified.

For the dimensionless continuum phase-space integrals, without assigning
a physical mode-count prefactor,

    J0(Z)=integral_0^Z dz z^2 log(1+z^(-2))/4
         = Z^3 log(1+Z^(-2))/12 + (Z-atan Z)/6,
    J0(Z)=Z/4-pi/12+O(1/Z),
    J1(infinity)=integral_0^infinity dz z^2 log(1+z^(-6))/4=pi/12.

The last identity follows on substituting y=z^3 and differentiating
integral_0^infinity log(1+b^2/y^2)dy with respect to b. The small-z
integrals converge. These elementary integrals are independent checks,
not priority-cleared new cosmology. A cutoff-sensitive leading term in
one reduced convention disappears in the other. This forbids interpreting
it as a universal physical publicness threshold without further work.

Next action after verification: specify an actual branch-independent
physical receiver and transform its observables consistently. First read
the relevant detector and canonical-variable literature. Do not merely
turn either overlap into another Helstrom bound and call it publicness.

## Executed access test

For this test use a *positive-mass*, minimally coupled free scalar in the
invariant Bunch-Davies state, 0<nu<3/2. Do not silently extend the result
to the unregulated massless minimally coupled field. Let s=+1 or -1 label
the two flat-patch descriptions, matched at a(0)=1:

    a_s(tau)=exp(s H tau), eta_s(tau)=-s exp(-s H tau)/H.

An independently prepared pointlike probe follows x=0, with its own
proper-time control and identical initial state, internal Hamiltonian,
switching, and field coupling on either branch. It has no supplied
measurement of a global comoving congruence or of the branch label.
The de Sitter interval variable along that line is exactly

    y_s(tau,tau') = H^2 a_s(tau)a_s(tau')[-(eta_s(tau)-eta_s(tau'))^2]
                  = -4 sinh^2[H(tau-tau')/2].

The Wightman function is a function of y with the same future-proper-time
prescription in both cases. Hence the two pullbacks coincide. A linear
coupling to this Gaussian field has the same influence functional on
either branch. Wherever the regulated probe model is defined, this gives
identical conditional reduced dynamics, including finite switching and
memory effects. It is not only equality of an asymptotic thermal rate.
At minimum, the usual finite-switching perturbative response integrals
are identical term by term. Such a receiver provides zero information
about s under this access contract.

In contrast, the prescribed comoving oscillator overlap can be tiny:
for nu=1.4 (m/H=sqrt(2.25-1.4^2)) and z=.001, its modulus is
0.00021359554315. Thus small branch overlap and the absence of a record
in this receiver class coexist. This is an application of established
de Sitter invariance, not an original no-records theorem. It does not
ban collective receivers, spatially extended apparatus, other states,
non-de Sitter backgrounds, or direct measurements of an assigned matter
congruence. The branchwise detector comparison is not a completed
construction of a detector in a full Wheeler-DeWitt physical Hilbert space.

An explicit control prevents mistaking the one-line equality for universal
blindness. For two comoving lines with separation L at tau=0,

    y_s = H^2 L^2 exp[s H(tau+tau')]
          -4 sinh^2[H(tau-tau')/2].

The first term differs between branches. At H=1, L=.5, tau=.4, tau'=.6,
the s=-1,+1 values are .05183634905 and .63943694588. For nu=1.4 the
standard spacelike scalar Wightman values are respectively .6374674716
and .1617783729. These are field correlations, not yet a calculated
two-detector record probability. The additional congruence carries
relational structure; it has not been dynamically derived.

[Garbrecht and Prokopec gr-qc/0404058](https://arxiv.org/html/gr-qc/0404058),
read Sections II and IV.1-IV.3, supplies the invariant interval and the
scalar-state distinction. Its massless discussion explicitly retains an
infrared/state issue and distinguishes finite-time effects. We do not
infer finite-time blindness of that massless case from its nonzero-gap
stationary response. The hypergeometric normalization used in the code
is fixed independently by the conformal special case H^2/(4 pi^2 y).

Seven focused tests check mode-function kernels, direct Gaussian overlap
integrals, fixed-observable characteristic functions, phase-space integrals,
the one-worldline invariant interval, and the two-worldline control.
They do not test a quantum gravitational constraint or material receiver.

## Additional priority check and next decision

[Rotondo and Nambu 1805.02346](https://arxiv.org/html/1805.02346), main
text read through Section IV and conclusion, already gives the massless
Gaussian kernel and mode-pair overlap explicitly in Eqs. (29),(33).
With z=k/(aH), the pair modulus is (1+z^(-2))^(-1/2), equal to D0^2
for two real oscillators. Thus the single-real-mode massless overlap is
not a new physical law to attribute to the 2026 source or to this work.
Their observation calculation projects onto a superposition of geometry
branches; it is not an independently prepared local material detector.
Their sub-/super-Hubble Fourier split likewise is not a proof of spatial
receiver access. These distinctions matter for the proposed comparison.

The source comparison includes
[Foo et al., Relativity and decoherence of spacetime superpositions](https://www.nature.com/articles/s41534-026-01234-x).
Read the preliminary assumptions, black-hole decoherence and coherence
sections, discussion, and Methods through the Unruh-DeWitt calculation.
The setup explicitly supplies a comparison map, reference systems and
controlled interactions. Its visibility concerns the joint field/probe
branch overlap, not the information in a detector alone. Reference-system
dependence is prior art. The broad gravitational-entanglement conclusions
and its many-particle amplification claim have not been independently
validated here and are not needed for our calculation.

## Disposition: the extra structure is physical, but supplied

An independent coordinate calculation makes the limited conclusion precise.
Inside r<1/H set r=a_s(t)x, f=1-H^2 r^2. Then

    ds^2=-f dt^2-2 s H r dt dr+dr^2+r^2 dOmega^2,
    T=t-s log(f)/(2H),
    ds^2=-f dT^2+dr^2/f+r^2 dOmega^2.

The observer at r=0 has T=t on both branches. Both descriptions give its
same oriented static-region metric and horizon. This is not a statement
that the two entire flat patches have identical global domains, nor that
expanding/contracting WKB branches are gauge-equivalent in every quantum
cosmological model with specified boundaries and matter clocks.

The supplied comoving congruence does distinguish the experiments. In
these static coordinates its unit tangent has components

    u_s^T=1/f, u_s^r=s H r, g(u_s,u_s)=-1,
    div(u_s)=r^(-2) d_r[r^2 u_s^r]=3 s H.

Expansion here is a scalar of (g,u), not of the metric alone. Holding
coordinate separation fixed across the comoving descriptions supplies
different relative motions of the apparatus. Its distinguishable two-line
correlations therefore do not establish that a spacetime metric, causal
structure, or congruence emerged through record formation.

There is also an important distinction between two access questions.
Equal conditional detector channels do not determine the cross-branch
field/probe overlap: a joint environment can retain a difference absent
from the detector marginal. No visibility-one claim follows from our
one-line test. For a common regulated Hilbert-space comparison, write
e_s=U_s^(1)|psi> and assume <psi|e_s>=0. Unitarity gives directly

    |<psi|U_-^dagger U_+|psi>|
      =1-||e_+-e_-||^2/2+O(lambda^3).

This uses the real part of the cross inner product; a phase can shift the
fringe. The norm involves the entire first-order outgoing state, not a
detector-only discrimination probability. This elementary perturbative
identity is a consistency check, not a new mechanism.

Decision: retire this constant-|H|, single-line branch-sign setup as the
active common-emergence candidate. The useful result is a checked warning
against promoting a mode-overlap threshold to public geometry. It neither
disproves cosmological branch decoherence nor proves the original thesis.
Before any further cosmological calculation, require physically inequivalent
geometry alternatives, a material cross-branch reference prescription, and
a dynamical dependency between record formation and the organization being
claimed. Changing only H in a controlled fixed-background detector model
would give another thermometry benchmark, not meet this requirement.

Verification: the full suite passes 540 tests in 38.385 s. These tests
check the implemented Gaussian and interval calculations, not a complete
gravitational constraint, the static-coordinate derivation above, or the
unverified claims of the cited sources.
