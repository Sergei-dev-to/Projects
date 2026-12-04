# Independent audit — SQUARE_LIFT_NOTE.md

**Date:** 2026-07-23 · **Auditor:** Claude (Opus 4.8), independent of the drafting
and hostile-review passes (which were both Codex — the correlated-searcher gap
flagged at closure). **Verdict: HOLDS.** No gap found that changes the conclusion.
Two expository points below. Sharpness independently verified computationally
(`audit_roberts_sharpness.py`).

## Step-by-step

**Lemma 2 (U constant).** `dU = λ dI` at a constrained critical point; `I ≡ I_0` on
the arc so `dI/dt = 0`, hence `dU/dt = 0`. λ varying along the arc is harmless
since it multiplies zero. **Sound.**

**Lemma 3 (positive square-class separation) — the load-bearing novel step.**
Group the `a_j` by class in `K*/K*²`; in the multiquadratic `F` the monomials
`B_ε` form a `K`-basis, so each class coefficient vanishes independently. Writing
`√a_j = h_j B_{ε(j)}` with all branches taken positive on a shrunken interval
forces `h_j > 0`, so for `ε ≠ 0` the relation `Σ c_j h_j = 0` is a sum of strictly
positive terms — impossible. Hence every class is trivial. **Sound.**
Stress-tested against attempted counterexamples in `K = R(t)`:
`a = (t, t)`, `a = (t, 4t)`, `a = (t, 1/t)` — in each the class coefficient is a sum
of positive terms (e.g. `c₁t + c₂` for the last) and cannot vanish, as required.
The passage from an analytic identity on the arc to an identity in `F` is legitimate:
the arc is Zariski-dense in `C̃`, so an algebraic function vanishing on it is zero.

**§4 (square lift, even degree).** A rational map from a smooth complete curve to
projective space extends to a morphism; `Sq∘g = f` generically hence everywhere;
`Sq*O(1) ≅ O(2)`; and `deg C = deg f*O(1)` because `f` is the normalization,
birational onto `C`. So `deg C = 2·deg g*O(1)`, even. **Sound.** The note correctly
confines the bundle identity to `C̃` and asserts no descent through singularities of
`C`.

**§5 (degree two impossible).** `deg A = 1` and `deg A = k·deg D` force `k = 1` and
`deg D = 1`, so `D` is a real line and `C̃ ≅ P¹_R` (birational morphism of smooth
projective curves is an isomorphism; `C̃(R) ≠ ∅` since a real arc exists). The
partial-fraction argument is correct: at a zero `p ≠ p_0` of some `L_e`, all
denominators vanishing at `p` are positive multiples `c_e ℓ_p`, so their grouped
contribution `(Σ w_e/c_e)·L_0/ℓ_p` has a genuine simple pole with strictly positive
residue while every other term is regular at `p` — nothing can cancel it against a
constant `U_0`. **Sound.**

## Expository points (not errors)

1. **Geometric integrality** is asserted with "equivalently, replace the closure by
   the integral component containing a smaller physical subarc." The justification
   is omitted: a real-irreducible but *geometrically* reducible curve has its real
   points inside the intersection of the conjugate components, hence finite — so a
   curve carrying a real arc is automatically geometrically integral. One sentence
   would close this.
2. **§5 endgame.** "Every `L_e` vanishes at `p_0`, so every `L_e` is proportional to
   `L_0`" skips a beat: if `L_0` and all `L_e` vanish at `p_0` that is a common zero,
   contradicting the no-common-zero normalization directly; equivalently divide out
   the common factor, `deg A` drops to 0 and `g` is constant. Either route works.

## Sharpness (§7) — independently recomputed

`audit_roberts_sharpness.py`, from scratch:

- Roberts is a genuine central-configuration **continuum**: CC residual `≤ 1.07e-14`
  at 9 points around `a²+b²=1`, with `λ = 2` constant throughout.
- The 10 labelled squared distances are exactly affine in `u = a²` — recovered
  coefficients `4u`; `1` (×4); `u` (×2); `4−4u`; `1−u` (×2), matching the note
  exactly; max deviation from affine `1.3e-15`. So the projective image is a **line**
  (degree 1, odd) — precisely what Theorem 1 forbids for positive masses.
- `U = 4 + (1/2 + 2M_c)(1/a + 1/b)` verified to `≤ 3.6e-15` at `M_c ∈
  {−1/4, 0, 1/2, 1}`; `U` is constant **iff** the coefficient `1/2 + 2M_c` vanishes,
  i.e. `M_c = −1/4`. That vanishing coefficient is exactly the signed cancellation
  Lemma 3 forbids once every `w_e > 0`. **Sharpness confirmed.**

## Scope reminder (unchanged)

Necessary condition only; fixed positive masses, fixed inertia, collision-free, full
labelled distances; the bundle square lives on the normalization. Novelty remains
unadjudicated — the audit checks correctness, not priority.
