# Numerical check of the dimension-balance premise

Code: `balance_vs_peak.py` (numpy 2.3.4 / scipy 1.16.2). Reference data only —
not paper text.

## What was tested

Theorem 1 and Proposition 1 are exact substitutions into the balance condition
`S_A(E*) = S_B(E0-E*)`; both were verified by hand and need no numerics. The
untested premise is that the typical-state entanglement entropy actually **peaks**
at `E*`. Using the exact Page/Lubkin mean entropy
`<S> = psi(mn+1) - psi(n+1) - (m-1)/(2n)`, in overflow-free log form
`<S>(x) = min(f,g) - (1/2)exp(-|f-g|)` with `f(x)=S_A(x)`, `g(x)=S_B(E0-x)`.

Log form validated against the exact digamma formula: error `1.4e-1` at `m=n=2`,
`5.8e-5` at `m=n=100`, `5.0e-7` at `m=200,n=5000` — accurate in the extensive
regime the paper uses.

## Main finding (analytic, confirmed numerically)

Approaching the crossing from either side, the derivative of `<S>` has the same
limit:

    d<S>/dx  ->  (f'(x*) + g'(x*)) / 2 .

So **the balance point is the entropy peak if and only if the slopes match at the
crossing**, `S_A'(E*) = |S_B'|(E0-E*)`. Otherwise the true turnover is displaced,
with the sign of the displacement set by `sign(f'+g')`.

| case | `f'+g'` at `x*` | peak − balance |
|---|---:|---:|
| Thm 1, common slope β (3 variants) | 0 | 0 (≤ 6e-7, tolerance) |
| linear βA=1, βB=2 | −1 | −0.1352 |
| linear βA=1, βB=4 | −3 | −0.1833 |
| linear βA=3, βB=1 | +2 | +0.1733 |
| Prop 1, αA=αB, γ=0.5 and γ=2 | 0 | 0 |
| Prop 1, αA=1, αB=8, γ=3 | −1.3e4 | −1.03e-5 |
| Prop 1, αA=2, αB=1, γ=2 | +48.5 | +6.66e-4 |

Sign agreement is exact in all six mismatched cases.

## Closed form for the displacement (derived, then verified)

With `a = S_A'(E*)`, `b = S_B'(E0-E*)` (both positive) and `D = a+b`, setting
`d<S>/dx = 0` on the appropriate branch gives

    a <= b :   delta = ln(2a/D) / D     (<= 0)
    a >= b :   delta = ln(D/(2b)) / D   (>= 0)

Both branches vanish at `a = b`, recovering the slope-matched case. Verified:

| case | predicted | measured | rel. err |
|---|---:|---:|---:|
| linear βA=1, βB=2 | −1.351550e-1 | −1.351545e-1 | 3.6e-6 |
| linear βA=1, βB=4 | −1.832581e-1 | −1.832582e-1 | 4.2e-7 |
| linear βA=3, βB=1 | +1.732868e-1 | +1.732868e-1 | 2.4e-7 |
| power αA=2, αB=1, γ=2 | +6.654808e-4 | +6.657925e-4 | 4.7e-4 |
| power αA=1, αB=8, γ=3 | −1.013663e-5 | −1.034991e-5 | 2.1e-2 |

Exact for linear entropies; the residual in the power-law rows is the
linearization of `D(x)` about `x*`. Since `delta ~ ln(...)/D` and `D` is the total
slope, `delta` is O(1) for linear entropies and shrinks for `γ > 1` — subextensive
in every case tested. Not currently in the paper; available if wanted.

## Consequences for the paper

1. **Theorem 1's premise holds exactly.** Common slope ⇒ `f'+g' = 0` identically,
   so the peak sits at the balance point. The constant offset `(cB-cA)/(2β)` is
   reproduced to machine precision (predicted 10, measured 10.000000 at every `E0`).
2. **Proposition 1 is only a peak statement when `αA = αB`.** In the symmetric case
   the slopes match at `E0/2` by symmetry and the peak is exact for any `γ`. For
   `αA ≠ αB` the quoted `E* = E0/(1+(αA/αB)^(1/γ))` is the *balance point*, not the
   entropy turnover. Recommend stating it that way.
3. **The displacement is subextensive**, so leading-order conclusions survive:
   `peak − balance` is O(1) and independent of `E0` (βA=1, βB=2: −0.1352 at every
   `E0`; the fraction falls as `1/E0`: −2.70e-3, −6.76e-4, −1.69e-4 at `E0` =
   50, 200, 800 — exact 4× reduction per 4× `E0`).
4. **The `o(E0)` claim is confirmed with the right rate.** Common slope, `cB-cA=20`,
   `β=1`: `(peak - E0/2)/E0` = 2.00e-1, 1.00e-1, 5.00e-2, 2.50e-2, 1.25e-2,
   6.25e-3 for `E0` = 50 → 1600, i.e. exactly `10/E0`.

## Suggested minimal amendment

Add the slope-matching condition as the hypothesis under which balance locates the
turnover, and relabel Prop 1's result as the balance point. Both are one-line
changes; neither weakens the abstract's claims, since Theorem 1 satisfies the
condition identically.

## Not covered

Finite energy-window / sector-mixing effects (a real shell has width, so several
splits contribute and `<S>` is not a single Page pair); dynamical reachability
(the paper's own "destination vs dynamics" caveat); `O(1)`-entropy systems, where
the paper already disclaims dynamical content.
