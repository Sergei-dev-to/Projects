# An eight-degree barrier for a hypothetical continuum in Smale's sixth problem

*An AI-assisted candidate theorem, with an explicit novelty audit and no
human specialist peer review.*

Smale's sixth problem asks whether one fixed set of positive masses can form
infinitely many genuinely different central configurations: arrangements
whose Newtonian motion preserves its shape. This note does not prove that the
answer is no. It proves that any counterexample would have to be
algebraically more complicated than one might first expect.

Record all labelled squared distances along a hypothetical fixed-size
family. They trace an algebraic curve \(C\) in projective distance space.

> **Candidate theorem.** For fixed strictly positive Newtonian masses, the
> full labelled squared-distance curve of any nonconstant, collision-free,
> fixed-inertia family of central configurations has degree divisible by four
> and at least eight.

More strongly, the proof establishes that, after resolving the curve's
singularities, every squared
distance is already the square of a rational function. The ordinary
distances live on the same normalized curve; no hidden double cover is
needed.

## Why the argument works

The proof has three rigidity steps.

1. **Positive roots cannot hide.** Along a fixed-inertia family of central
   configurations, the Newtonian potential
   \[
   U=\sum_{i<j}\frac{m_i m_j}{r_{ij}}
   \]
   is constant. Grouping its distance radicals by square class separates the
   different algebraic branches. Every coefficient on the physical branch
   is positive, so no nontrivial group can cancel. Each squared distance must
   therefore be a square in the curve's own function field.

2. **Fixed inertia supplies another factor of two.** The ordinary-distance
   map squares coordinate by coordinate to give the original curve. Its
   coordinate sections also satisfy the fixed-inertia identity, a positive
   weighted sum of squares. The section representing the affine chart cannot
   vanish at a real point. Its complex zeros consequently occur in conjugate
   pairs, making the lifted degree even. Thus \(\deg C\) is divisible by
   four.

3. **A quartic would lift to a conic, and the conic fails.** If
   \(\deg C=4\), the ordinary-distance curve is a real quadratic curve. Its
   real locus is connected, so positivity propagates from the physical arc
   all the way around it. At a complex pole, every distance term capable of
   sharing that pole is then a positive real multiple of the others. Their
   residues add rather than cancel, contradicting constant potential.

This rules out degree four. Divisibility by four then makes eight the first
remaining possibility.

The equality case is already highly constrained. If \(\deg C=8\), the
ordinary-distance image is a quartic in its own linear span. It is either a
rational normal quartic, or a \((2,2)\) curve on a smooth quadric surface.
Consequently the resolved squared-distance curve has genus zero or one: it is
rational or elliptic. This does not eliminate degree eight, but turns it into
a concrete low-genus classification problem.

There is also a semialgebraic bridge from an arbitrary infinite fixed-mass
fiber to the theorem. Any such fiber contains a physical analytic arc whose
full squared-distance image has a one-dimensional algebraic closure. The
theorem therefore constrains every genuine counterexample, not only a family
presented in advance.

## A rational-exponent extension

For the homogeneous potential \(r^{-\alpha}\), write
\(\alpha/2=p/q\) in lowest terms. The same positivity argument makes every
squared distance a \(q\)-th power on the normalized curve. It follows that
\[
q\mid\deg C,\qquad \deg C\ge2q.
\]
When \(q\) is even, fixed-inertia parity and the conic obstruction strengthen
this to
\[
2q\mid\deg C,\qquad \deg C\ge4q.
\]
The denominator is that of \(\alpha/2\), rather than \(\alpha\), because the
algebraic coordinates are squared distances.

## What appears new, and what does not

The broader literature review narrowed the novelty claim substantially.

- Carr and O'Sullivan already provide the root-independence theorem behind
  the positive-radical step.
- Dey, Görlach, and Kaihnsa develop the general geometry and degree theory of
  coordinatewise power maps.
- Nagy's unrefereed, conditional 2026 Zenodo working paper uses
  positive-branch monodromy to exclude odd-order zeros and constructs square
  roots on simply connected continuation domains. It does not state global
  splitting in the complete curve's function field or a projective-degree
  restriction.
- Nie, Parrilo, and Sturmfels study another positive constant sum of distance
  radicals: the \(k\)-ellipse. An ordinary 3-ellipse, and generically a
  weighted one, also has algebraic degree eight, for a different reason and
  in a different space.
- Deng and Hampton algebraize rational force exponents with auxiliary power
  variables in a special five-body problem; Natrup, Qun Wang, and Yuchen Wang
  obtain exponent-independent bounds for nondegenerate homogeneous-potential
  configurations.

Accordingly, neither radical independence, coordinatewise powers, nor the
number eight in a radical curve is claimed as new. What appears unrecorded is
their particular central-configuration combination:
\[
\text{global full-distance splitting}
\;+\;
\text{fixed-inertia real parity}
\;+\;
\text{conic pole obstruction}.
\]
In the bounded review through 2026-08-24, I found no equivalent statement
that the full labelled squared-distance curve must have degree divisible by
four and at least eight, or the analogous denominator-sensitive homogeneous
bounds. That is evidence for novelty, not proof of priority.
The genus-at-most-one equality statement uses classical quartic-curve
geometry; its application to a hypothetical central-configuration continuum
was not found in the targeted follow-up search.

## Boundaries and audit trail

The theorem assumes fixed strictly positive masses, fixed inertia, no
collisions, and the complete labelled distance vector. It does not prove
finiteness for any new mass vector. Positivity is essential: Roberts's
five-body continuum with one negative mass has a degree-one squared-distance
image.

The complete proof and bibliography are in
[square_lift.pdf](square_lift.pdf), and the dated search record is in
[PRIOR_ART_MATRIX.md](PRIOR_ART_MATRIX.md). OpenAI Codex assisted with theorem
development, drafting, adversarial review, computation, and literature
search; Claude supplied separate-model audits of successive drafts, including
the equality corollary. The supplied record does not document an exact model
version. The author chose the claims and scope and is responsible for release.
No AI audit substitutes for review by a human specialist.
