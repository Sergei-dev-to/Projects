# Review of the rewritten separated-mouth argument

Reviewed against [the rewritten note](one_ended_bondi_limit.md). This is a
second-pass author review, not an independent referee report. The complete
previous version and its audit remain in
[the archive](one_ended_bondi_limit_archive_2026-09-12.md).

## Assessment

The new order makes the physical claim explicit before introducing the
construction. The mass coefficient is defined, the exact no-periodic-variation
proposition is proved, and the one-ended realization follows as a supporting
argument. No algebraic or logical defect was found in those steps under
the stated assumptions.

## Checks

1. **Observable and normalization.** In a fixed Bondi frame the spherical
   component of the mass aspect is the Bondi energy; subtracting a constant
   reference defines b. The asymptotic beta and angular-shift terms enter
   g_uu only at order r^-2 or smaller and do not alter the displayed 2m/r
   coefficient. The Schwarzschild derivatives reproduce both D-S metric
   components, including their factors of two.
2. **News convention.** The note defines N_AB=partial_u C_AB. With this
   convention the mass-aspect equation has coefficients 1/4 and -1/8,
   and the integrated energy loss is -1/(32 pi) times the news norm squared.
   Madler--Winicour use half this news tensor; the footnote records that
   convention difference explicitly.
3. **Periodicity.** Equality at two times plus nonincreasing energy implies
   constancy between them. Periodicity is imposed only on the candidate mass
   coefficient, not on the entire spacetime or on the actual response to
   every orbit. Radiation-induced mass loss remains allowed.
4. **D-S sign test.** For b=mu a/A and fixed positive mu,a, the required
   outward flux is mu a A_dot/A^2. It is negative on an approaching leg.
   The test is of that proposed mass function relative to a constant
   reference, not of an arbitrary residual after a time-dependent subtraction.
5. **Gluing.** The cited theorem concerns vacuum ends and collars. Attaching
   its output to two boundaries of the same connected interior is compatible
   with its statement; it does not require a second copy of the interior.
   The theorem's regularity, vacuum-end and timelike-momentum assumptions
   remain explicit. The construction has an existence quantifier, not a
   claim about every one-ended geometry.
6. **Causality and the null limit.** Full initial causal footprints on both
   sides of the throat are protected before gluing. The rewrite explicitly
   places the experiment to the future of the chosen Cauchy surface. Growing
   measurement times are included in this choice. Uniform convergence is an
   assumption on the fixed seed's null asymptotics; it is not inferred from
   pointwise convergence alone. The energy comparison uses an isometry of
   spacetime neighborhoods, sufficient to preserve the extrinsic surface data.
7. **Maxwell.** Stokes' theorem is applied to the measuring worldtube, not to
   a supposed compact interior of its cuts. No-current charge conservation
   is kept distinct from gravitational energy monotonicity. The Maxwell
   paragraph does not claim that the vacuum gravitational gluing theorem
   also glues general charged Einstein--Maxwell initial data.

## Verification performed

Symbolic checks passed for the leading Bondi g_uu coefficient, the two
Schwarzschild mass-mode components, the required D-S flux, and the Hawking
energy normalization on round Reissner--Nordstrom spheres. These check
normalizations and algebra, not existence of a dynamical wormhole solution.
The gluing, asymptotic surface-energy and Cauchy-uniqueness statements were
checked against the sources cited in the note.

## What remains model-dependent

The proposition applies to a regular vacuum portion of observer null infinity.
The one-ended realization additionally assumes an admissible two-ended seed
and a causal, well-posed matter evolution. Those hypotheses have not been
proved here for the paper's particular distributional lining. They are stated
once in the construction and its footnote, rather than repeated as objections
throughout the argument.

## Scope of this rewrite

Only research-note files changed. The English manuscript, its title and
abstract, the figures, and the Russian translation were not edited. The old
discussion was archived rather than discarded. The next manuscript decision
is where to place this asymptotic nonlinear extension alongside the existing
local first-order gravitational argument; that integration is not part of
this rewrite.
