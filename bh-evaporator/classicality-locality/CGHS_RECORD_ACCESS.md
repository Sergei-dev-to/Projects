# H1a: which geometric information is present in outgoing records?

Date: 2026-09-06. Status: physical-observable audit and verified diagnostic.
Not a backreacting evaporation model or an originality claim.

## Physical gate

The H0 emitter identifies observed energy loss with source recoil. That
identification has not been derived for a horizon. In a fixed-background
two-dimensional conformal field, outgoing and ingoing chiral fluctuations
can be independent in a product incoming state. Outgoing measurements then
do not condition the other chirality. This does NOT survive automatically
when geometric response couples their subsequent evolution.

## Closest primary work

[Eyheralde, Gambini and Skirzewski](https://arxiv.org/html/1806.07796),
sections II-IV, were read, including their measurement and backreaction
discussion. Their asymptotic radiation depends on one shell combination,
p=-M exp(-lambda V), rather than independently on mass and arrival time.
Finite-position expressions introduce another combination. Backreaction
and recovery of complementary information remain a proposal, not a solved
conditional dynamics. Their identification of a flux measurement with a
shell spectral projection is not a finite-detector quantum instrument.

Consequently, H0 cannot be relabeled as a verification of that proposal.
The no-backreaction asymptotic channel cannot distinguish classical shell
branches with the same p. Treating a known arrival time as supplied would
hide this degeneracy. None of these observations is new to the literature.

## Bounded next calculation

Question: does a formed horizon keep supplying NEW distinguishable records
of its formation parameters to arbitrarily late observers?

Use the collapse ray map, in dimensionless boundary time t=lambda*u,

    q_s(t) = -log(1 + exp(-t)/s),  s>0.

An irrelevant branch-dependent incoming affine translation has set the
limiting q coordinate to zero. The outgoing boundary clock is common to
both branches. This is a fixed-geometry, no-backreaction diagnostic.
Geometry and locality are supplied, not emergent; G is not derived.

Compare two pullbacks of the chiral CFT vacuum, s=A and s=B, on the complete
future radiation algebra t>T. In B's vacuum coordinate this is the bounded
interval (a,0), a=q_B(T), and A is represented by

    F(x) = -log(1 + (B/A)*(exp(-x)-1)).

[Panebianco](https://arxiv.org/pdf/1911.10136), section 5 and Theorem 8,
provides the bounded-interval relative entropy for conformal vacuum states.
Its finite endpoint terms are essential. The intended calculation uses
that established formula, not a new entropy definition or a Poisson model.

    D(A||B) = -c/12 * integral_a^b w(x)*{F,x} dx
              -c/12 * log[(F(b)-F(a))^2/((b-a)^2 F'(a)F'(b))],
    w(x) = (x-a)*(b-x)/(b-a).

Initially this was claimed only for the conformal stress-tensor observable
net covered by the theorem. The full local conformal-net extension is now
justified below. Restriction alone would NOT justify that extension.

Acceptance test: evaluate the full-tail entropy, its late-time scaling,
positivity, interval monotonicity, affine/Moebius invariance, and agreement
with a separate calculation in the physical outgoing coordinate. A small
D bounds discrimination for EVERY measurement within the specified net,
including correlated measurements of several late fragments. A large D
alone proves no useful record. Early records, early-late joint access,
backreaction, and mass-dependent temperature are outside this test.

The result can reject a particular horizon-implies-continuing-records
inference. It cannot reject the original common-origin aspiration, and
will not be promoted to a common-origin mechanism if the test passes.

## Result of the test

For fixed positive A and B, the complete future-tail relative entropy is

    D_T(A||B) = c/17280 * (A^-2 - B^-2)^2 * exp(-4*T)
               + O(exp(-5*T)).

The late limit requires exp(-T) much smaller than BOTH collapse parameters.
It is not uniform as one branch tends to no collapse. The leading term is
symmetric; the finite-time relative entropy generally is not.

Derivation: the B-coordinate interval has length
L=log(1+exp(-T)/B). The comparison map has

    F'(x) = (B/A)*exp(-x)/(1+(B/A)*(exp(-x)-1)),
    {F,x} = (F'(x)^2-1)/2.

Expanding the displayed interval formula about its late endpoint gives
D=c*{F,0}^2*L^4/4320+O(L^5). Lower orders cancel between modular energy
and the endpoint entropy term. Inserting {F,0}=((B/A)^2-1)/2 yields the
coefficient above. This is a direct application of known conformal relative
entropy, not an independent microscopic mechanism or new universal number.

For c=1, A=1, B=2:

| T | D_T(A||B) | Equal-prior error lower bound |
| --- | ---: | ---: |
| 0 | 5.70524e-6 | .4991555 |
| 2 | 8.08646e-9 | .4999682 |
| 4 | 3.51105e-12 | .49999934 |
| 8 | 4.11922e-19 | .49999999977 |

The lower bound is max(0,(1-sqrt(D/2))/2), with natural logarithms.
It constrains every equal-prior binary discrimination measurement on the
specified stress-tensor net. A joint measurement of multiple disjoint late
intervals cannot evade it, because their algebra is contained in the tail.
It is a lower bound, not an achieved detector error or a redundancy count.

The computation uses high precision to resolve cancellation: at T=8 the
relative entropy is about 4e-19. Forty- and eighty-digit calculations agree.
Independent tests include a physical-outgoing-coordinate modular integral,
the exact thermal-versus-vacuum interval formula, Moebius vacuum invariance,
interval monotonicity, derivative checks, an unrelated cubic map's small-
interval coefficient, both branch orderings, and common clock relabeling.
All thirteen focused tests pass. Results are in cghs_record_access_results.json.

## Complete outgoing history

The increasing limit T -> -infinity is also finite. With r=B/A,

    D_all(A||B) = c/24 * [log(r) - Li_2(1-1/r)].

One check independent of the closed form is the manifestly positive integral

    D_all = c/24 * integral_0^1 [-log(v)]*h^2*v/(1-h*v)^2 dv,
    h = 1-1/r.

It follows by integration by parts in the half-line limit of the interval
formula. Here F''/F'=F'-1; the endpoint logarithm cancels the integrated
first derivative term of the Schwarzian. The resulting integral reduces
to the dilogarithm above. The quadrature and closed form agree for both
branch orderings and several ratios. Finite tails lie below this ceiling.
For log(r)=epsilon near zero, D_all=c*epsilon^2/96+O(epsilon^3).

For the same c=1, A=1, B=2 example, D_all(A||B)=.0046211106 and
D_all(B||A)=.0053883272. Thus even complete outgoing radiation has binary
error at least .4759659 in the stated comparison. This does not apply to
direct measurement of the shell, gravity, or the other incoming chirality.
The bound scales with central charge and with branch separation. It is not
a universal restriction on all collapse histories or all field contents.

## Extension from stress to the local matter net

[Bischoff, Del Vecchio and Giorgetti](https://arxiv.org/html/2204.14105),
section 2, supply the standard vacuum-preserving conditional expectation
E_I from a local conformal net A(I) to its Virasoro subnet V(I). Its
implementing projection e onto the Virasoro vacuum Hilbert subspace is
interval independent and satisfies e X e=E_I(X)e. No finite-index
assumption is needed for these statements.

Apply this established structure as follows. On any finite reference
interval, smoothly extend F to an orientation-preserving diffeomorphism.
Both compared vectors (the vacuum and its diffeomorphism transform) belong
to the Virasoro vacuum subspace, since diffeomorphisms are generated there.
For either vector psi and X in A(I),

    <psi|X|psi> = <psi|e X e|psi> = <psi|E_I(X)|psi>.

E_I therefore maps every full-net POVM to a Virasoro POVM with identical
outcome probabilities for BOTH hypotheses. Conversely, Virasoro POVMs are
already allowed in the full net. Their optimal discrimination errors are
equal. Data processing in both directions also gives equality of relative
entropy. Thus the displayed bounds DO cover the full local conformal matter
net for these vacuum-pullback states, not just stress readouts. Taking
increasing time regions preserves the complete-history upper bound.

This argument is an application of known subnet sufficiency, not a claim
that the stress tensor is sufficient for arbitrary matter states. It needs
a local diffeomorphism-covariant vacuum conformal net (for the massless
scalar, the local derivative-field net avoids the scalar zero-mode issue).
Charged global/zero-mode observables, branch-dependent prepared probes,
nonconformal matter, dynamical detector-gravity coupling, and backreaction
are not included. Within this net, an ancilla initially independent of the
branch and an arbitrary measurement channel cannot increase distinguishability.

## Implication and remaining gate

This is not evidence that early records disappear or that black-hole mass
never becomes public. The all-history bound restricts their total quality
in this specified example; it does not assert that there are no records.
It establishes a counterexample within a specified radiation algebra to
the inference that continuing horizon radiation necessarily means continuing
records of the formation parameter. Waiting longer does not compensate for
the late-time loss of distinguishability in this no-backreaction model.

The original program needs BOTH geometry-dependent outgoing distinguishability
and the actual coupled dynamics of the geometric observable. The closest
shell paper gives neither a full detector instrument nor that backreaction
solution. H0's tracking coefficients therefore remain point-emitter results.
The quantitative tail application has not been priority-cleared; its broader
physics is the known loss of collapse dependence at late times.

Next: audit Bondi mass/relative-entropy work and actual geometric response.
Do not build a new parameter sweep on this fixed-background test. Actual
retarded geometric feedback, quantum-source coherence, and new independent
records remain the deciding requirements for the H branch.

The first Bondi-mass audit has now been made:
[Rignon-Bret](https://arxiv.org/pdf/2406.15843), introduction, equation
(3.21), surrounding derivation, and outlook. Its mass balance uses the
expectation value of stress energy in semiclassical Einstein equations.
Evaporation backreaction is explicitly left for further work. This is not
an operator-valued Bondi-mass instrument or a joint horizon/radiation noise
derivation, so it does not close H0's physical gap. The paper's distinction
between asymptotic charges and horizon cuts supports keeping them separate.

Priority status: searches for collapse-relative-entropy, CGHS/dilogarithms,
and moving-mirror distinguishability found no exact formula match. That is
not proof of originality. Closest mathematical formulas are the established
conformal interval and half-line results already used here. Casini 0712.0403
and moving-mirror modular-Hamiltonian work are additional leads; their full
texts have NOT yet been audited against this particular application.

Reproduce:

    python cghs_record_access.py --output cghs_record_access_results.json
    python -m unittest test_cghs_record_access -v
