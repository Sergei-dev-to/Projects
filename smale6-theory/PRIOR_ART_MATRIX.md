# Prior-art audit: square-lift rigidity for central-configuration curves

**Original audit date:** 2026-07-22

**Supplementary reviews:** 2026-08-23 and 2026-08-24

**Status:** bounded literature audit. The original pass records the corpus
and search concepts fixed before its final searches were run. The dated
supplement adds close general algebraic and projective-geometric precedents
and 2026 papers that the original pass missed or could not have included. A
negative search
result is not a priority proof; it supports only the wording "no equivalent
result was found in this review."

## Question being audited

For fixed strictly positive Newtonian masses, suppose a nonconstant
collision-free fixed-inertia family of central configurations has an
irreducible algebraic curve as its full labelled projective squared-distance
image.  Is it already known that the distance radicals split in the curve's
function field, that the normalized squared-distance map factors through
coordinatewise squaring, or that the curve has even projective degree and
degree at least four?

The 2026-08-24 supplement asks the strengthened question: is it known that
fixed inertia makes the degree divisible by four, that the quartic case is
impossible (hence \(\deg C\ge8\)), or that rational homogeneous exponents
give the denominator-sensitive bounds recorded below?

## Fixed primary corpus

1. Albouy--Chenciner (1997), mutual-distance equations.
2. Roberts (1999), signed five-body continuum.
3. Albouy--Kaloshin (2012), five-body finiteness and constant critical
   values on continua.
4. Hachmeister--Little--McGhee--Pelayo--Sasarita (2013), negative-mass
   continua and neutral configurations.
5. Dias (2017), algebraic/mutual-distance finiteness methods.
6. Gasull--Lazaro--Torregrosa (2019), rational parametrization of radical
   equations in celestial mechanics.
7. Jensen--Leykin (2023/2025), tropical generic finiteness.
8. Chang--Chen (2024, 2025), symbolic six-body finiteness program.
9. Moczurad--Zgliczynski (2026), certified exceptional five-body fibers.
10. References and forward citations reached directly from items 1--9 when
    their titles or abstracts use one of the fixed concepts below.

## Fixed search concepts

The searches combine `central configurations` with each of:

- `square class`, `multiquadratic`, `Kummer`, `radical extension`;
- `coordinatewise square`, `distance cover`, `rational distances`;
- `projective degree`, `even degree`, `degree parity`;
- `conic`, `rational curve`, `algebraic curve`, together with mutual or
  squared distances.

No additional mechanism will be added to the audit in response to the search
results.  Adjacent results are recorded, but only an explicit theorem or
proof implication counts as overlap.

This rule describes the pre-registered 2026-07-22 pass. The supplementary
review below is separately labelled and broadens the search to the abstract
radical and coordinatewise-power literature.

## Source matrix

| Source | Result relevant to this note | Overlap with proposed theorem | Evidence | Audit verdict |
|---|---|---|---|---|
| [Albouy--Chenciner (1997)](https://doi.org/10.1007/s002220050200) | Intrinsic and mutual-distance formulations of balanced and central configurations; the foundational squared-distance equations. | Supplies the ambient algebraic language. No theorem about positive radical splitting, square lifts of curve normalizations, or parity of curve degree was located. | Full paper inspected, especially the mutual-distance formulation. | **Adjacent framework; not equivalent.** |
| [Roberts (1999)](https://doi.org/10.1016/S0167-2789(98)00315-7) | Constructs the fixed-mass signed \(1+\)rhombus continuum; on \(I=1\), \(U=4\). It also extends the family to homogeneous and logarithmic potentials. | Supplies the sharp signed counterexample. Its linear squared-distance image demonstrates why positivity is essential, but it does not state a positive-mass splitting or degree theorem. | Full source inspected; theorem and concluding remarks. | **Sharpness example; not overlap.** |
| [Albouy--Kaloshin (2012)](https://doi.org/10.4007/annals.2012.176.1.10) | Proves generic planar five-body finiteness. Lemma 2 proves that \(U\) has finitely many values on their algebraic solution set, hence is constant on each continuum; the paper then studies singular sequences and \(zw\)-diagrams. | This is the closest antecedent to the first proof step. The paper does not group the positive terms of \(U=\sum w_e/r_e\) by square class, split the distance cover, or infer a projective-degree restriction. | Full paper inspected; pp. 541--544 and the continuum arguments. | **One key ingredient; proposed implication not found.** |
| [Hachmeister--Little--McGhee--Pelayo--Sasarita (2013)](https://doi.org/10.1007/s10569-013-9471-1) | Reinterprets Roberts and constructs higher even-dimensional continua, each with one negative mass. | Shows that signed cancellation is structural and generalizable. It does not give the claimed positive-mass obstruction or a degree classification of distance curves. | Abstract and author presentation inspected. | **Signed-continuum prior art; not overlap.** |
| [Dias (2017)](https://doi.org/10.1090/proc/13427) | Gives trilinear homogeneous central-configuration equations and places mutual-distance vectors of fixed-dimensional configurations in determinantal algebraic sets; proves a generic finiteness result. | Treats algebraic sets in mutual-distance variables, but not the function field of a positive physical curve and not square classes, a coordinatewise square lift, or degree parity. | Full arXiv text inspected, especially Theorem 2.2 and Proposition 3.5. | **Adjacent algebraic framework; not equivalent.** |
| [Gasull--Lazaro--Torregrosa (2019)](https://doi.org/10.1007/s12346-018-0300-5) | Uses rational parametrizations to turn selected systems involving square roots into polynomial problems, including symmetric celestial-mechanics examples. | This is the closest methodological neighbor to "make radicands squares." It introduces auxiliary covers or genus-zero parametrizations for particular systems; it does not prove that positivity and constant \(U\) force every distance radical to lie in the original curve function field. | Full paper inspected, especially Sections 1, 3, and 4. | **Close technique; logically different.** |
| [Jensen--Leykin (2023)](https://arxiv.org/abs/2301.02305) | Uses tropical geometry and computation to prove generic finiteness through \(n=5\). | Addresses generic fibers and tropical solvability, not fixed exceptional continua or their distance-curve square classes and projective degrees. | Full arXiv text and stated main result inspected. | **Different finiteness method; not overlap.** |
| [Chang--Chen I (2024)](https://doi.org/10.1016/j.jsc.2023.102277); [II (2025)](https://doi.org/10.1137/24M1716070) | Automates \(zw\)-diagram, asymptotic-order, elimination, and mass-relation analysis for the planar six-body problem. | Studies possible singular sequences at infinity. No square-lift or low-degree distance-curve theorem appears in the stated results or searchable full text. | Part I abstract/full preprint and Part II article page inspected. | **Different obstruction program; not overlap.** |
| [Moczurad--Zgliczynski (2026)](https://arxiv.org/abs/2601.01165) | Gives computer-assisted exact counts for several exceptional five-body mass tuples left outside earlier generic finiteness theorems. | Certifies particular zero-dimensional fibers; it does not constrain a hypothetical algebraic continuum by radical splitting or projective degree. | Full local TeX source and arXiv abstract inspected in the original pass; current arXiv v2 (2026-07-23) rechecked in the supplement. | **Complementary certification; not overlap.** |
| [Ferrario (2017)](https://arxiv.org/abs/1608.00480) (item 10 search hit) | Reformulates central configurations using mutual differences and cochains. | An invariant mutual-difference formulation, but no function-field radical or curve-degree result. | Abstract and full arXiv text searched through the fixed concepts. | **Adjacent reformulation; not equivalent.** |

### Supplementary sources added 2026-08-23

| Source | Result relevant to this note | Overlap with proposed theorem | Evidence | Audit verdict |
|---|---|---|---|---|
| [Carr--O'Sullivan (2009)](https://doi.org/10.1142/S1793042109002018) ([preprint](https://arxiv.org/abs/math/0703522)) | Develops linear-independence results for roots over the rationals and more general fields. Proposition 4.4 gives a constant-number positive-radical analogue: a positive rational combination of positive radicals that is rational forces each radical to be rational. | Their general-field result supplies the multiquadratic independence step in Lemma 3; the ordering supplied by a physical real germ separately gives positive non-cancellation within each square class. Together these essentially supply the lemma's algebraic mechanism. The source has no central-configuration application, distance-cover lift, or degree barrier. | Full paper inspected, especially Theorems 1.1--1.3 and Propositions 4.2 and 4.4. | **Essentially supplies the radical lemma; no overlap with the central-configuration main theorem.** |
| [Dey--Görlach--Kaihnsa (2020)](https://doi.org/10.1007/s13366-019-00481-8) ([preprint](https://arxiv.org/abs/1807.03295)) | Defines coordinatewise power maps on projective varieties, proves a general degree formula (Theorem 2.3), and shows that the coordinatewise square of a line is a line or a smooth conic (Theorem 4.6). | Supplies the general projective geometry behind the square map and its low-degree images. It does not show that positive Newtonian potential makes every distance root rational over the original curve, nor does it exclude the conic case. | Full arXiv text inspected, especially Theorems 2.3 and 4.6. | **Closest projective-geometric prior; the positive pole obstruction remains distinct.** |
| [Dias (January 2026)](https://arxiv.org/abs/2601.07962) | Identifies Dziobek rank-one equations with a second Veronese/determinantal variety and derives generic finiteness and Bézout bounds. | Its Veronese coordinates are normalized shifted force variables of the form \((r_{ij}/r_0)^{2a}-1\), not a coordinatewise square lift of the full labelled squared-distance curve. It states no function-field splitting or degree-four obstruction. | Abstract and full HTML inspected, especially Sections 3--5. | **Close central-configuration geometry; not equivalent.** |
| [Dias (August 2026)](https://arxiv.org/abs/2608.07771) | Maps fixed dimension/Brehm--Wintner--Conley-rank strata into second Veronese varieties through Plücker and shifted BWC coordinates. As an immediate line-bundle inference, restricting such a factorization to a curve gives an analogous even-pullback mechanism. | The coordinates involve minors and shifted force variables, rather than \([1:r_{ij}^2]\). The paper contains no splitting of the squared-distance curve's function field and no degree restriction for that curve. | Full arXiv text inspected, including the Veronese factorization and searches for function-field, continuum, and projective-degree statements. | **Important near-language and parity analogue; not the same map or conclusion.** |

### Degree-eight and rational-exponent supplement added 2026-08-24

This pass audited the strengthened Newtonian conclusion
\(\deg C\equiv0\pmod4\), \(\deg C\ge8\), and the rational homogeneous
extension. If \(\alpha/2=p/q\) in lowest terms, that extension says
\[
q\mid\deg C,\quad \deg C\ge2q,
\qquad\text{and, if \(q\) is even,}\qquad
2q\mid\deg C,\quad \deg C\ge4q.
\]

| Source | Result relevant to the strengthened note | Difference from the proposed theorem | Audit verdict |
|---|---|---|---|
| [Nagy (2026), v1.4](https://doi.org/10.5281/zenodo.21294720) ([record](https://zenodo.org/records/21294720)) | Complexifies a hypothetical positive-mass central-configuration family. Positive-branch monodromy excludes odd-order distance zeros on a continuation domain, and even-order zeros allow single-valued roots on simply connected domains. The paper explicitly warns that shared even-order complex poles can cancel. | It does not state that every squared distance is a square in the function field of the complete normalization, so it does not remove unramified square classes. It gives no line-bundle parity, projective-degree divisibility, or conic exclusion. Its finiteness route is expressly conditional on named analytic bridges. | **A close conceptual predecessor and mandatory citation; no equivalent global or degree theorem found.** |
| [Nie--Parrilo--Sturmfels (2008)](https://doi.org/10.1007/978-0-387-75155-9_7) ([preprint](https://arxiv.org/abs/math/0702005)) | Studies weighted \(k\)-ellipses, another positive constant sum of distance radicals, by taking the Galois product over sign choices. It computes their algebraic degrees; a generic 3-ellipse has degree eight. | Its curve is a locus in the moving point's coordinate plane, not the full squared-distance image of a central-configuration continuum. It has no fixed-inertia identity, no degree-divisibility theorem for that image, and no lower bound of the present kind. The shared number eight is therefore not an overlap of theorems. | **Important radical-locus and degree precedent; not the central-configuration result.** |
| [Deng--Hampton (2023)](https://doi.org/10.1007/s00332-022-09864-z) ([preprint](https://arxiv.org/abs/2112.06755)) | Algebraizes rational force exponents with auxiliary power relations and proves computer-assisted finiteness for equilateral-chain five-body configurations over a range of rational homogeneous potentials. | Auxiliary roots enlarge the algebraic system; the paper does not prove that the distances are \(q\)-th powers in the original normalized curve function field, nor does it constrain the projective degree of a continuum. | **Closest central-configuration algebraization for rational exponents; not global splitting.** |
| [Natrup--Wang--Wang (2025)](https://arxiv.org/abs/2502.20228) | Gives mass- and exponent-independent upper and lower bounds for the number of nondegenerate planar central configurations for homogeneous potentials. | A positive-dimensional critical family is necessarily degenerate in its tangent direction. The paper does not address such a continuum through function fields or give denominator-sensitive degree restrictions. | **Major recent homogeneous-potential result; complementary scope.** |
| [Leandro (2025), v4 revised 2026](https://arxiv.org/abs/2507.13865v4) | Develops a current moment-based framework for equilibrium equations and mutual distances, including new central-configuration equations in arbitrary dimension. | It contains no distance radicals, curve normalizations, function-field splitting, or projective-degree theorem. | **Current mutual-distance reference; no overlap.** |

The second pass also searched combinations of central configuration,
projective degree, degree divisible by four, coordinatewise square, conic,
function field, monodromy, rational exponent, and q-th power. It checked the
rational-exponent conventions carefully: \(q\) here is the denominator of
\(\alpha/2\) because the paper's algebraic coordinates are squared distances.
No source found in this pass states the same Newtonian or rational-exponent
degree restrictions.

### Generalization audit added 2026-08-24

The follow-up review separated three possible extensions of the note.

| Candidate extension | Closest prior art | Audit verdict |
|---|---|---|
| If the Newtonian bound is sharp, the ordinary-distance image is a degree-four nonplane curve, hence a rational normal quartic or a quartic on a quadric surface; its normalization has genus at most one. | This uses classical degree-four curve geometry. No reviewed central-configuration source imposes a genus restriction on a hypothetical continuum. | **The algebraic geometry is standard; its application as an equality-case theorem appears new in this corpus.** |
| For a \(k\)-dimensional physical component, the power lift gives \(\deg V=q^k\deg D\); for even \(q\), real parity gives \(2q^k\mid\deg V\), and exclusion of \(\deg D=2\) gives \(\deg V\ge4q^k\). | [Dey--Görlach--Kaihnsa](https://arxiv.org/abs/1807.03295) gives general coordinatewise-power degree geometry. | **A natural higher-dimensional extension whose positive-real parity and central-configuration application were not found, but it does not improve the universal Smale-6 obstruction because a counterexample may be only a curve.** |
| Fixed-affine-class uniqueness identifies Dias's maximal-rank BWC kernel with the affine-class coordinate and makes Dias's map injective on the positive physical locus. | [Yoccoz (1986)](https://carlos.matheus.perso.math.cnrs.fr/yoccoz/JC-4-corps-final.pdf) already proves strict convexity/properness on affine fibers and reduces the remaining problem to an open dense subset of \(\operatorname{Gr}(k,n-1)\); [Albouy](https://perso.imcce.fr/alain-albouy/Albouy_Nankai09_2004.pdf) records the minimal-configuration result. [Dias (2026)](https://arxiv.org/abs/2608.07771) supplies the new BWC kernel map. | **Both uniqueness and the Grassmannian reduction are prior art. Only the identification with, and physical-locus injectivity of, Dias's BWC map appears potentially new.** |

The most Smale-specific next step is therefore not another scalar parity
argument. It is to combine the degree-four zero-divisor budget with the full
distance-only equations of [Leandro (2025), v4 revised 2026](https://arxiv.org/abs/2507.13865v4),
Cayley--Menger rank, and Dias's BWC minors. That is a proposed finite audit,
not a proved degree-twelve bound.

### Same-day targeted update

[Drory, "Pair-space analysis of some four-body central configurations"](https://doi.org/10.1007/s10569-026-10325-y)
was published on 2026-08-24 while this review was being updated. It gives
vectorial pair-space equations, mass-independent geometric relations for
four bodies, and a classification of the noncollinear cases having at least
two equal pair-distances. It does not discuss positive-dimensional
fixed-mass fibers, curve normalizations, coordinatewise root lifts,
projective degree, or genus. It is useful adjacent distance-equation work,
but does not overlap the degree-eight or equality-case conclusions.

## Original fixed-concept search log (2026-07-22)

| Query family | Relevant primary hits | Equivalent theorem found? |
|---|---|---|
| Square classes / multiquadratic / Kummer / radical extension | No fixed-corpus source using these concepts for a central-configuration continuum was returned. Albouy--Kaloshin was the relevant result reached through "continuum," but stops at constancy of \(U\). | **No.** |
| Coordinatewise squaring / distance cover / rational distances | Gasull--Lazaro--Torregrosa rationalize selected radical equations; Ferrario reformulates mutual differences. | **No.** Neither asserts that the full distance cover splits over the normalization of a positive continuum. |
| Projective degree / even degree / degree parity | Searches returned central-configuration papers using polynomial degree, not a theorem about the projective degree of a physical distance curve. | **No.** |
| Conics / rational or algebraic curves in mutual distances | Dias's determinantal distance varieties and Albouy--Kaloshin's algebraic-continuum arguments were relevant; specialized symmetric classifications also appeared. | **No.** No exclusion by degree \(1,2,3\), or coordinatewise-square factorization, was found. |

## Final novelty wording

The review found the ingredients separately but not their central-
configuration combination. Constancy of \(U\) on a continuum is explicit in
Albouy--Kaloshin; mutual-distance algebraic geometry is standard from
Albouy--Chenciner onward; Carr--O'Sullivan supplies close radical-
independence precedent; and Dey--Görlach--Kaihnsa supplies the general
coordinatewise-power geometry. Dias's 2026 second-Veronese factorizations
are an important parallel inside central configurations, but use shifted
force and Plücker/BWC coordinates rather than the full squared-distance
image. What still appears original in this program is the implication

\[
\text{positive fixed-mass continuum}
\Longrightarrow
\text{all normalized }s_{ij}\text{ are squares in }\mathbb R(\widetilde C)
\Longrightarrow
\text{coordinatewise square lift and }\deg C\ge4.
\]

Carr--O'Sullivan prevents treating the positive-radical idea itself as new,
and Dey--Görlach--Kaihnsa prevents treating coordinatewise-square geometry
itself as new. Gasull--Lazaro--Torregrosa is the closest constructive
technique-level neighbor: it passes to rational auxiliary parametrizations
for selected radical equations. The present candidate contribution is the
rigidity chain specific to Newtonian central configurations: positivity
forces an already existing physical curve's entire distance cover to split
over its own function field, and the positive pole argument then excludes a
conic image.

The defensible novelty claim is therefore:

> Combining classical radical-independence, established coordinatewise-power
> geometry, and constancy of \(U\) on a continuum, we obtain an apparently
> new necessary condition for a positive-mass Newtonian algebraic continuum:
> the normalization map of its full labelled squared-distance curve lifts to
> the distance cover, and that curve's projective degree is at least four. We
> found no equivalent central-configuration degree-four obstruction in the
> reviewed literature.

This is not a priority claim.  Before submission it should receive an expert
bibliographic check, especially from researchers working on
mutual-distance equations and algebraic finiteness.  Mathematically, the
result is a self-contained structural theorem; it does not solve Smale's
sixth problem or prove finiteness for a new mass family.

## Updated conclusion after the degree-eight review

The strengthened claim is narrower and stronger:
\[
\text{positive fixed-mass continuum}
\Longrightarrow
\text{global square splitting}
\Longrightarrow
\deg C\equiv0\pmod4
\Longrightarrow
\deg C\ge8.
\]
The first implication is best described as a new global application of known
radical independence and of the positivity mechanism also visible in Nagy's
local monodromy argument. The conjugate-divisor parity step is standard real
algebraic geometry. The most distinctive step found in this review is the
exclusion of the quartic case: a degree-two ordinary-distance lift is a real
conic, and its divisor geometry turns every group of shared complex poles
into a sum with a positive real coefficient.

No reviewed source states this combined theorem. Likewise, no reviewed source
states the full-distance \(q\)-power splitting or the bounds
\(q\mid\deg C,\ \deg C\ge2q\), strengthened for even \(q\) to
\(2q\mid\deg C,\ \deg C\ge4q\). The appropriate public wording is therefore:

> We combine known radical-independence and coordinatewise-power geometry
> with fixed potential, fixed inertia, and a real-conic pole obstruction.
> In the literature reviewed through 2026-08-24, we found no previous
> statement that a positive-mass Newtonian continuum's full labelled
> squared-distance curve must have degree divisible by four and at least
> eight, nor the corresponding denominator-sensitive bounds for rational
> homogeneous potentials.

This remains a bounded search conclusion rather than proof of priority. The
close Nagy and \(k\)-ellipse precedents should be visible wherever novelty is
discussed, and a human specialist bibliographic check is still warranted.
