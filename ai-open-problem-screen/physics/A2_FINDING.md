# A2 — common obstruction object in the 2008 and 2026 results

Date: 2026-08-02. Sources read in full: `alcubierre-penrose/paper/main.tex`
(current tracked draft) and arXiv:0808.0956 (fetched; not in repo).

**Status: hypothesis, not a theorem, and novelty unverified.** See the last two
sections before treating any of this as a result.

## The candidate unifier

Both results are the same obstruction evaluated on two different degeneracies
of a distinguished Killing field.

In each case there is a Killing field \(\xi\) whose norm vanishes on a locus
\(\Sigma\); a construction that succeeds on a space which retains only the
*longitudinal* data at \(\Sigma\); and an obstruction to lifting that
construction which is carried entirely by the *transverse* derivatives of the
Killing norm at \(\Sigma\).

| | 2008 unwrapping | 2026 Alcubierre |
|---|---|---|
| Killing field \(\xi\) | axial \(\partial_\phi\) | stationary \(\partial_t\) |
| degeneracy of \(\xi\) on \(\Sigma\) | fixed points, \(\xi^c\xi_c\to0\) (rotation axis) | becomes null, \(v^2=1\) |
| retained (longitudinal) data | the identification period | the \(1{+}1\) reduced metric |
| regularity condition on \(\Sigma\) | elementary flatness, Eq. (6): \(\dfrac{\nabla_a(\xi^c\xi_c)\nabla^a(\xi^c\xi_c)}{4\xi^c\xi_c}\to1\) | \(\partial_t\) geodesic on all of \(\Sigma\), giving \(B_{AB}=0\) and hence \(R_{KAKB}=0\) by Sachs |
| obstruction datum | deficit angle \(m\) | \(B_A=-\partial_A\kappa\) at \(O(q)\); \(H_{AB}=v_{AB}\) at \(O(q^2)\) |
| resulting singularity | quasi-regular | non-scalar PP curvature |

The tight part of the match is that **both regularity conditions are conditions
on the surface gravity of \(\xi\) at its own degeneracy locus.** Elementary
flatness fixes the value of \(\kappa\) on the axis to match the \(2\pi\)
periodicity; the Killing-horizon condition invoked via Rácz–Wald requires
\(\kappa\) constant on \(\Sigma\). The 2026 draft makes this explicit and does
not remark on it: it identifies \(B_A=-\partial_A\kappa\) as "the transverse
gradient of the non-affinity," which is exactly non-constancy of surface
gravity in the suppressed directions, and it is precisely the \(O(q)\)
divergent component \(R_{KNKA}=-B_Aq\). The stronger \(O(q^2)\) component
\(R_{KAKB}=H_{AB}q^2\) is the next transverse derivative of the same norm.

So the obstruction hierarchy in both papers is: *first transverse derivative of
the Killing norm at \(\Sigma\)* → weaker obstruction; *second* → stronger. The
deficit angle sits at first order. \(H_{AB}\) sits at second.

## Why the reduction cannot see it, in one statement

The retained data at \(\Sigma\) is longitudinal, and the regularity condition is
automatically satisfied by longitudinal data alone. The obstruction lives in
derivatives the reduction discarded.

This also explains, uniformly, the invisibility that both papers report
separately:

- Alcubierre: scalar polynomial invariants have total boost weight zero, so the
  \(q\)-factors cancel between \(K\) and \(N\) legs. Invariant under the
  retained symmetry ⟹ blind.
- Unwrapping: the covering map is a local isometry away from \(\Sigma\), so
  every local curvature invariant agrees between cover and quotient. Invariant
  under the retained symmetry ⟹ blind.

Prediction implied by the frame: any diagnostic that is invariant under the
symmetry the reduction retains is necessarily blind to this class of
obstruction, and the detecting object must be non-invariant — a
parallel-propagated frame component, or a holonomy. Which is what "non-scalar"
has been naming all along, without the reason being stated.

## What does not fit

**Gödel.** The 2008 paper is explicit (p. 5, via Carter's distinction) that
Gödel's CTCs are *non-trivial* — contractible, not arising from an
identification — so unwrapping does not remove them at all and needs the
separate multiple-unwrapping construction. Gödel is a different failure mode
and should not be forced into the table. The clean instance on the 2008 side is
Gott, whose local charts are the conical spinning-string metric Eq. (8)–(9).

**The two regularity conditions are not literally the same condition.**
Elementary flatness fixes \(\kappa\) to a particular value set by the
periodicity; the horizon condition only requires constancy, with no preferred
value. Both are "the transverse structure of \(\kappa\) on \(\Sigma\) is
trivial," but a unification has to handle the fact that one has a periodicity
to match and the other does not. This is the first thing a referee will press.

**The Alcubierre failure is one step earlier than non-constant \(\kappa\).**
The \(v^2=1\) surface is not a Killing horizon at all — \(\partial_t\) is
geodesic only at two isolated axial points — so strictly the Rácz–Wald premise
fails before constancy of \(\kappa\) is even in question. The \(B_A\) and
\(H_{AB}\) components are still the quantitative obstruction, but "non-constant
surface gravity" is a loose description of what goes wrong.

## What would make it a theorem

1. A definition of "reduction retaining a symmetry \(\mathcal S\)" general
   enough to cover both a dimensional suppression and a quotient by a discrete
   isometry group.
2. An obstruction object defined from the transverse jets of \(\xi^c\xi_c\) at
   \(\Sigma\), specializing to the deficit angle and to \((B_A,H_{AB})\).
3. The theorem: nonvanishing obstruction ⟹ no \(C^2\) lift, with the
   quasi-regular case recovered as the flat-curvature degenerate branch.
4. The invisibility lemma: no \(\mathcal S\)-invariant diagnostic detects it.
   This is the part most likely to be provable quickly and cleanly, since both
   instances already have their own one-line arguments (boost weight; local
   isometry).

The honest reading is that (4) is a short paper on its own and (1)–(3) are a
research program of unknown length.

## VERDICT 2026-08-02 — CLOSED, prior art

The novelty check below was run. The unification is not new. Two decisive
facts, both standard independently of the searches:

**1. Elementary flatness and surface gravity are already the same condition —
this is the Gibbons–Hawking derivation of Hawking temperature.** Wick rotate a
Killing horizon; the horizon becomes the fixed-point locus of the Euclidean
time-translation Killing field; demanding no conical singularity there —
elementary flatness — fixes \(\beta=2\pi/\kappa\). The deficit-angle condition
at a Killing field's degeneracy locus *being* a surface-gravity condition is
how every textbook computes black hole temperature. The "tight part" of the
table above is that correspondence in Lorentzian clothing.

**2. Boost-weight blindness of scalar invariants is the foundation of the
VSI/CSI program** (Coley, Hervik, Pelavas, Milson; e.g. gr-qc/0410070,
gr-qc/0611019). Scalar polynomial invariants are boost-weight zero, and there
is an explicit literature on features of VSI spacetimes undetected by vanishing
invariants. The Alcubierre half of the invisibility lemma is standard
machinery, and the unwrapping half — curvature invariants agree across a local
isometry — is a definition. The lemma is the conjunction of a known fact and a
triviality, not a result.

The common object is real. It is the Gibbons–Hawking correspondence plus
boost-weight decomposition. A2 is closed; do not spend more on it.

## Salvage — one actionable citation gap

**Cropp, Liberati & Visser, "Surface gravities for non-Killing horizons," CQG
30 (2013) 125001, [arXiv:1302.2383](https://arxiv.org/abs/1302.2383).** They
establish that the many characterizations of surface gravity which coincide for
Killing horizons become inequivalent once a horizon is non-Killing.

The Alcubierre draft's central object is exactly a non-Killing horizon — the
\(v^2=1\) surface, where \(\partial_t\) is null but geodesic only at the two
axial points, per Eq. (16) of `main.tex`. The draft discusses Rácz–Wald and
correctly identifies why its premise fails, but cites nothing from the
non-Killing-horizon surface gravity literature, and it uses \(\kappa\)
throughout as though the notion were unambiguous there. A referee in this area
will know this paper. Cheap fix, real liability.

Secondary and softer: citing the VSI/CSI boost-weight literature alongside the
Sec. 4.2 boost-weight argument would ground an argument the draft currently
makes from scratch.

## Novelty check — as run

Nothing here is verified against the literature. Both ingredients are
textbook — elementary flatness and conical singularities on one side, constant
surface gravity and Rácz–Wald on the other — so the unification is the only
thing that could be new, and prior art is plausible. Specifically to check
before any further work:

- Schmidt's b-boundary / frame-bundle construction and Ellis–Schmidt 1977:
  quasi-regular and PP-curvature singularities are both b-boundary points, so a
  common treatment may already exist there in the language this note is
  groping toward.
- Whether "elementary flatness as a surface-gravity condition" is stated
  anywhere as such.
- The symmetry-reduction literature (Geroch reduction, quotient spacetimes) for
  an existing general lifting obstruction.

Per Gate 0 this check comes before scoring, not after.
