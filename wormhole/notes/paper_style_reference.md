# Paper style reference

Use Leutheusser and Van Raamsdonk (LVR), *Tensor Network Models of Unitary
Black Hole Evaporation* (arXiv:1611.08613), as the reference for the abstract
and introduction. The general principles below are adapted from the existing
Alcubierre project's style note. For this manuscript, also apply them to
section openings and transitions.

The target is contribution-led precision: explain the physical problem,
state what the paper establishes, and introduce the mathematics when the
reader understands its purpose. Keep the technical content and the limits
of the result precise.

## General principles

1. Open with the physical or conceptual problem before surveying literature.
2. State the model and scope before introducing proof machinery.
3. Use declarative result sentences: "We compute," "We prove," and "We
   construct," when those verbs accurately describe the contribution.
4. Make assumptions and qualifications visible where they limit the claim.
5. Present the strongest concrete result first, then any converse or
   sharpness statement, then the conceptual interpretation.
6. Keep equations and proof vocabulary out of the abstract unless essential
   to state the result.
7. Move detailed comparison with earlier work after the paper's own
   contributions are clear.
8. Prefer concrete physical language, retaining standard technical terms
   when a paraphrase would lose information.

## Section openings and transitions

Give the reader a reason for each calculation before presenting it. Start a
section by stating the physical question or claim being tested and explain
its connection to the argument so far. Then introduce the background,
notation, and equations needed to answer it.

Use the physics to make the transition; a sentence that merely announces
the next topic is usually insufficient. Keep this motivation brief and
avoid repeating the introduction or adding a formulaic preamble to every
subsection.

For example, Section 3 previously opened with:

> Take the observer-side background to be Schwarzschild.

Its current opening states the result and its scope:

> At first order about Schwarzschild, the observer-side mass monopole is constant
> even for nonspherical source motion: higher multipoles do not enter its vacuum
> equations.

The background metric and calculation then follow.

## Application to the wormhole manuscript

The opening argument should establish this sequence:

1. Source motion near the far mouth has been proposed to produce a periodic
   mass signal near the observer's mouth.
2. Static solutions at different source positions must be checked against
   the equations governing an actual evolution.
3. Maxwell flux balance supplies the exact charge constraint, while the
   first-order vacuum Einstein equations constrain the mass monopole about
   Schwarzschild.
4. The nonlinear result concerns observer-end Bondi energy under the stated
   asymptotic assumptions. The one-ended extension uses a gluing construction
   and causal uniqueness to recover the two-ended spacetime in a
   large-separation limit, assuming well-posed causal evolution. Keep the
   scope tied to that construction.
5. Higher multipoles and other field responses remain possible.

Preserve these distinctions when shortening the prose. In particular, keep
the first-order local result distinct from the nonlinear asymptotic result.
Describe the quadrupole number as a quasistatic order-of-magnitude estimate
based on comparable field strengths at the mouth scale and their different
radial falloffs. Keep that assumption explicit in the main text.

For example, "estimated quadrupolar acceleration ... of order 10^-8" is
appropriate for the conclusion. Do not strengthen it into a general upper
bound on signals from an orbiting source.

The current abstract's exclusion of the specific DS signal is acceptable
with the first-order and asymptotic scopes explicit in the main text. These
guidelines should preserve clear qualifications without mechanically
repeating every assumption in every paragraph.
