# Screening method, v2 — physics scope

Date: 2026-08-02. Supersedes [../METHODOLOGY.md](../METHODOLOGY.md) for this scope.

## Why v2

The v1 six-factor screen was calibrated against a discovery model that the
evidence does not support. Scoring the ten OpenAI results of 2026-08-01
against v1 passes three of ten and ranks the two most consequential entries —
the explicit non-sofic group and the disproof of Connes's rigidity conjecture
— dead last. A screen that inverts on the tail of a confirmed success set is
mis-specified, not merely noisy.

Four corrections follow, plus one learned from killing the Killing-tensor
target on 2026-08-02.

### 1. Verification exactness (V) is dropped

v1 used V to select for problems with a *native* exact checker: SAT, exhaustive
enumeration, exact arithmetic. All ten OpenAI results shipped Lean 4
certificates regardless of native shape, including operator-algebra results
whose native V is near zero. Formalization manufactures exact verification for
anything provable, so V no longer distinguishes between targets. It survives
only as a cost estimate, not a score.

### 2. R is promoted; A and S are made conditional

Eight of the ten have no compact witness and no bounded search class.
Representation leverage is the only factor scoring high across all ten. It
carries the largest weight here. Artifact compactness (A) and search
compressibility (S) are scored **only in SEARCH mode** (below), because they
are proxies for an enumerative attack that was not the winning mode.

### 3. Low saturation (L) is replaced by representation monoculture (M)

v1 penalized heavily-worked problems. OpenAI selected *for* saturation,
requiring no progress on the main result for at least a decade. Both are
defensible under different attack modes: prior exhaustive computation is fatal
to a search (the space is swept) and *favorable* to a representation transfer,
since a long stall is field-certified evidence that the standard representation
is exhausted. M asks: **has this been attacked from essentially one angle?**
High M is good. Saturation alone is not a penalty.

### 4. The outcome prior applies to SEARCH mode only

v1 called the outcome prior decisive. It is decisive for counterexample hunts,
where being on the wrong side leaves an unbounded fruitless search. It is
actively harmful for obstruction attacks: the two highest-value OpenAI results
both went against specialist expectation, and downgrading long shots discards
exactly those. An obstruction program returns a result whichever way the parent
conjecture falls.

### 5. New factor — well-posedness of the target object (W)

Learned from the dCS Killing-tensor kill. "No Killing tensor of any rank"
is not a well-posed statement about a metric that exists only as a truncated
series in spin and coupling; one can only ever prove it for truncations. Before
scoring anything else, ask whether the object the theorem quantifies over
actually exists as a mathematical object, or only as an approximation scheme.
A target can be important, unsaturated, and in-domain, and still be unprovable
because its subject is not defined.

## Mode declaration

Every candidate declares one:

- **OBSTRUCTION** — prove no object of a given class exists, or characterize
  why a mechanism cannot fire. Default. Both closed campaigns (Smale 6,
  LR-positivity) failed as searches and deposited obstruction theorems as
  salvage; framing the obstruction as the target from day one removes the
  dependence on the conjecture falling a particular way.
- **SEARCH** — exhibit an object. Requires the outcome prior and the A/S
  factors.

## Factors and weights

Each scored 0–5.

| Factor | Weight | Modes | Question |
|---|---|---|---|
| **R** representation leverage | ×3 | both | Is there a plausible transfer, duality, or reformulation from an adjacent field that the incumbent literature has not applied? |
| **M** representation monoculture | ×2 | both | Has the problem been attacked from essentially one angle, for long enough that the angle is demonstrably exhausted? |
| **W** target well-posedness | ×2 | both | Does the object the theorem quantifies over exist exactly, or only as an approximation? |
| **D** domain-expert coverage | ×2 | both | Can Sergei adjudicate the primary sources himself and catch a mis-stated target? |
| **T** trajectory fit | ×1 | both | Can a model load the literature, run the tools, and produce a certificate in a bounded trajectory? |
| **A** artifact compactness | ×1 | SEARCH | Is success a finite, compact object? |
| **S** search compressibility | ×1 | SEARCH | Is there a bounded, symmetry-reduced search class? |

OBSTRUCTION max 50; SEARCH max 60. Do not compare raw totals across modes.

**D is not a tiebreak.** It is weighted at ×2 and scoped the whole screen. The
LR-positivity campaign was voided by a mistranslated problem statement that
three rounds of adversarial model review reinforced rather than caught; only a
domain expert reading the primary source detects that class of error. This is
why the screen is physics-scoped rather than general with a physics preference.

## Hard gates

Gate 0 is new and is the reason this file exists.

0. **Status verified against a primary source, with citation and access date,
   before any score is entered.** No candidate is scored from recollection,
   from a survey's framing, or from a model's summary. A candidate whose status
   is unverified carries `STATUS: UNVERIFIED` and is ordered by verification
   priority, not by score.
1. The statement and acceptance test are unambiguous.
2. A claimed result could in principle be checked independently.
3. Not benchmark-exposed (FrontierMath, Epoch, and similar).
4. Not merely an empirical prediction or an invitation to improve an
   unspecified bound.

## Selection protocol

1. Assemble the candidate pool with all entries `STATUS: UNVERIFIED`.
2. Order by verification priority — expected information per hour of source
   reading, not by guessed score.
3. Verify top entries against primary literature. Record what was checked, the
   citation, and the date. Expect most to die here; that is the gate working.
4. Score only survivors.
5. For each finalist, specify a bounded first experiment, a control case that
   must reproduce a known result before any null result is trusted, and a
   falsifiable stop condition.

The control-case requirement is carried over from the Alcubierre work, where a
Painlevé–Gullstrand Schwarzschild control validated the pipeline before the
main computation was trusted.
