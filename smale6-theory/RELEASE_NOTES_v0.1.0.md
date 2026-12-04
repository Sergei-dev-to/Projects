# Candidate release v0.1.0

**Release date:** 2026-08-25  
**Status:** local candidate release; not externally posted  
**Review status:** internal AI audits only; no human specialist review

## Primary artifacts

- `square_lift.pdf` is the mathematical note, with `square_lift.tex` and
  `square_lift.bib` as its sources.
- `PUBLIC_STORY.md` is a separate public-facing account for a general science
  reader. It is not part of the mathematical argument.

The frozen archive is
`releases/smale6-square-lift-v0.1.0-2026-08-25.zip`. Its external SHA-256
checksum is stored beside it in a `.sha256` file; the archive also contains a
manifest of its individual files.

## Mathematical scope

For fixed strictly positive Newtonian masses, the note proves a necessary
condition on a collision-free, fixed-inertia central-configuration continuum
whose full labelled squared-distance image has a curve as its projective
Zariski closure. The degree of that curve is divisible by four and is at least
eight. At degree eight, the normalization is rational or elliptic. The note
also gives denominator-sensitive analogues for rational homogeneous
potentials and shows, using Roberts's signed five-body family, that positivity
is essential.

This does not solve Smale's sixth problem, establish a new finiteness theorem,
or prove priority. The literature review is bounded, and the result has not
been checked by a human specialist.

## Changes consolidated in this candidate

- Added the missing signature argument in the degree-eight equality proof:
  the physical real arc makes the restricted quadric indefinite, while the
  ambient Lorentz form limits its negative index to one.
- Made clear that the main span bound already gives `ell <= 8`; Riemann--Roch
  is used for the sharper elliptic bound `ell <= 7`.
- Recast the rational equality branch as a finite factor-incidence problem
  over definite quadratic factors, without implying that its continuous
  parameter problem is finite.
- Preserved the July Phase I stopping decision and separately recorded the
  later user-directed Phase II reopening and closure.
- Reconciled the planar six-body exact-cover audit. In the squarefree rational
  degree-eight stratum, all nine-collision-node incidence covers are excluded,
  so that stratum has at most eight collision nodes. Cases with at most eight
  nodes, nonsquarefree rational cases, and elliptic cases remain open.
- Separated the general-reader story from the theorem-focused public draft and
  removed unsupported claims about exact model versions or autonomy.

## Validation

The release was rebuilt and checked on 2026-08-25 with:

```console
pdflatex square_lift.tex
bibtex square_lift
pdflatex square_lift.tex
pdflatex square_lift.tex
python -B audit_roberts_sharpness.py
python -B audit_degree8_exact_cover.py
```

The final PDF has 14 pages, no unresolved references, bibliography warnings,
or overfull boxes. The Roberts audit reproduced the degree-one signed example
with worst reported force residual below `1.3e-14`. The six-body audit checked
120 three-factor covers and 1,440 four-cycle covers and excluded every
nine-node cover in its stated stratum. Both scripts are corroborative audits;
the main theorem does not depend on numerical computation.

## Provenance

OpenAI Codex assisted with theorem development, drafting, revision,
computation, literature search, and adversarial review. Claude supplied two
separate-model reviews; the supplied record does not identify an exact model
version. The human author chose and later reopened the research scope,
adjudicated model suggestions, and is responsible for any publication.
