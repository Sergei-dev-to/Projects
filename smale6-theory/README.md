# A degree-eight barrier for positive central-configuration curves

This repository is a small, AI-assisted theoretical research capsule about
Smale's sixth problem. Its main result is a necessary condition, not a
finiteness theorem.

**Candidate release:** v0.1.0, dated 2026-08-25. The manuscript and audits have
not been reviewed by a human specialist.

For fixed strictly positive Newtonian masses, suppose a nonconstant,
collision-free, fixed-inertia family of central configurations has a curve as
the projective Zariski closure of its full labelled squared-distance image.
The note proves that every squared distance is already a square in the
function field of the curve's normalization. Consequently the normalized
distance map factors through coordinatewise squaring. Fixed inertia adds a
second parity constraint, and a real-conic pole argument excludes the smallest
remaining case. The squared-distance curve therefore has projective degree
divisible by four and at least eight.

The first surviving case is also classified: if the degree is exactly eight,
the ordinary-distance image is a quartic in its linear span and the curve's
normalization is rational or elliptic. Thus the sharp case has genus at most
one.

For a rational homogeneous potential (r^{-\alpha}), writing
\(\alpha/2=p/q\) in lowest terms gives an analogous coordinatewise
\(q\)-th-power factorization. The note obtains degree at least \(2q\), and at
least \(4q\) when \(q\) is even.

The positive-mass hypothesis is essential: Roberts's signed five-body
continuum has a degree-one squared-distance image.

## Start here

- [square_lift.pdf](square_lift.pdf) is the rendered paper; its editable
  sources are [square_lift.tex](square_lift.tex) and
  [square_lift.bib](square_lift.bib).
- [PUBLIC_STORY.md](PUBLIC_STORY.md) is the separate public-facing account for
  a general science reader. [PUBLIC_POST.md](PUBLIC_POST.md) is an earlier,
  theorem-focused explainer retained as development history.
- [RELEASE_NOTES_v0.1.0.md](RELEASE_NOTES_v0.1.0.md) defines the frozen
  candidate-release contents and validation status.
- [SQUARE_LIFT_NOTE.md](SQUARE_LIFT_NOTE.md) is the earlier degree-four
  development note; the TeX manuscript supersedes it.
- [PRIOR_ART_MATRIX.md](PRIOR_ART_MATRIX.md) records the bounded novelty
  review, including close radical-independence, coordinatewise-power, and
  2026 central-configuration precedents.
- [HOSTILE_REVIEW.md](HOSTILE_REVIEW.md) records the first adversarial proof
  review and the corrections it required.
- [AUDIT.md](AUDIT.md) is a later internal AI proof audit.
- [CLAUDE_REVIEW_2026-08-24.md](CLAUDE_REVIEW_2026-08-24.md) records the
  first Claude review, the changes it prompted, and two corrections made
  while reconciling it with primary metadata and the strengthened theorem.
- [CLAUDE_REVIEW_ROUND2_2026-08-24.md](CLAUDE_REVIEW_ROUND2_2026-08-24.md)
  records the review of the equality corollary and the omitted quadric-signature
  justification found there.
- [GENERALIZATION_DIRECTIONS.md](GENERALIZATION_DIRECTIONS.md) separates the
  proved degree-eight equality geometry from possible higher-dimensional and
  six-body follow-up directions.
- [audit_degree8_exact_cover.py](audit_degree8_exact_cover.py) exactly audits
  the extremal nine-collision-node case in the squarefree rational planar
  six-body (n = 6) equality stratum. The triangle-mass obstruction and a
  conservative simple-open-wedge force test exclude both incidence branches,
  so that stratum has at most eight collision nodes. Repeated triangle labels
  in the formal covers denote distinct squarefree factor-nodes with the same
  support, not repeated roots.
- [GATE_DECISION.md](GATE_DECISION.md) records the original Phase I stopping
  rule. [PHASE_II_DECISION_2026-08-24.md](PHASE_II_DECISION_2026-08-24.md)
  records the later user-directed reopening and retrospective closure. Its July
  novelty assessment is superseded by the August supplement in
  `PRIOR_ART_MATRIX.md`.

## Claim boundaries

The note does **not** solve Smale's sixth problem, prove finiteness for any
new mass vector, or claim that radical independence or coordinatewise-power
geometry is new. The candidate contribution is their use in one specific
rigidity chain:

\[
\text{positive fixed-mass continuum}
\Longrightarrow
\text{the full distance cover splits over the curve}
\Longrightarrow
\deg C\equiv0\pmod4\text{ and }\deg C\ge 8.
\]

No equivalent central-configuration degree-eight obstruction was found in
the reviewed literature. The closest new comparison is Nagy's 2026
scope-audited reduction, which obtains local single-valued roots from
monodromy but does not state the global function-field splitting or degree
bound. This remains a bounded negative search result, not a priority proof.
The note has not been peer-reviewed by a human specialist.

## Optional numerical sharpness check

The proof is theoretical and does not depend on computation. A NumPy script
independently recomputes the Roberts signed example used to show that
positivity is sharp:

```console
python audit_roberts_sharpness.py
```

This floating-point check is corroborative only; it is not a rigorous
certificate and is not used in the theorem.

## AI and human roles

OpenAI Codex was used for theorem development, proof drafting and revision,
adversarial review, computation, and literature search. Claude was used for
separate-model proof audits; the supplied audit record does not document an
exact model version. The human author chose the research direction, set
stopping and publication goals, adjudicated model recommendations, and is
responsible for what is released. No AI audit is a substitute for expert
review.
