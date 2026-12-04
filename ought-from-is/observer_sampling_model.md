# An Observer-Sampling Model for “We Are First”

This appendix makes one narrow point computationally: a physical population model does not
by itself determine the probability of *our* rank in that population. The sampled unit and
the way worlds are weighted are parts of the likelihood.

The model is intentionally small enough to audit. It is not an estimate of the abundance of
extraterrestrial civilizations.

## Model

Normalize the opportunity horizon to `t ∈ [0,1]`. Under a physical hypothesis `H_Λ`,

\[
N\sim\operatorname{Poisson}(\Lambda),\qquad
\tau_i\sim\operatorname{Uniform}(0,1),\qquad
L_i\sim\operatorname{Exponential}(\text{mean }\ell).
\]

`N` is the number of civilizations, `τ_i` is civilization `i`'s origin time, and
`L_i` is its active lifetime. The supplied run uses a present date `t_0=0.2` and
`ℓ=0.2`. A beta distribution can replace the uniform birth distribution from the command
line; the uniform case isolates the sampling question.

Three candidate measures are compared:

1. **Civilization origins:** every civilization that ever originates receives weight one.
   This is the finite version of uniform civilization-rank sampling.
2. **Extant civilizations:** every civilization alive at (t_0) receives weight one.
3. **Current observer-moments:** an extant civilization of age `x` receives weight
   `w(x)=exp(gx)`. The runs use `g=-5,0,+5` to represent declining, flat and growing
   observer-moment production. At `g=0`, this measure must equal extant-civilization
   weighting; the code checks that identity exactly.

For a selected civilization of chronological rank (R_i), the observation model is

\[
P(\text{no detectable predecessor}\mid R_i,d)=(1-d)^{R_i-1}.
\]

The effective probability `d` bundles expansion or other activity, reachability, signature
persistence, survey sensitivity and recognition. At `d=0`, silence contains no rank
information. At `d=1`, silence is equivalent to being first. Intermediate values keep
“no predecessor detected” distinct from “no predecessor existed.”

## Two different sampling experiments

Let `w_i` be the chosen candidate weight, `Z(W)=Σ_i w_i`, and
`ℓ_i=(1-d)^(R_i-1)`.

**World-normalized sampling** first chooses a nonempty world, then chooses a candidate within
that world:

\[
L_0(D\mid H)=
E_H\!\left[\left.\frac{\sum_iw_i\ell_i}{Z(W)}\right|Z(W)>0\right].
\]

For cross-hypothesis comparison this treats the existence of at least one candidate as
background and assigns model weights after conditioning each hypothesis on `Z(W)>0`. It
therefore gives one candidate-bearing world one vote, regardless of how much candidate mass
that world contains. A different rule could assign raw priors before conditioning and count
candidate existence as evidence, using score `P(H)P_H(Z>0)L_0`; that third comparison is not
what the world-normalized table reports.

**Ensemble-pooled sampling** pools candidate mass across all worlds. Write
`X_H=Σ_i w_iℓ_i`. If candidate events are pooled across hypotheses as well as worlds,
the joint self-location-and-data weight for raw physical prior `P(H)` is

\[
S_1(D,H)=P(H)E_H\!\left[\sum_iw_i\ell_i\right].
\]

This is an unnormalized observer-selection-and-data score, not a likelihood of silence from
the original physical prior: its outcomes sum to `E_H[Z(W)]`, not one. It factors into
candidate-mass reweighting by `E_H[Z(W)]` followed by the normalized pooled likelihood below.
Using it across hypotheses assumes candidate weights have a common unit and normalization;
rescaling all weights in only one hypothesis would otherwise change the comparison arbitrarily.

Equivalently, worlds are selected in proportion to `Z(W)`, followed by a candidate in
proportion to `w_i`. This is the finite size-biasing used by SIA- or PSLI-like rules. It is
not the same estimand as averaging one normalized candidate from every world. The CSV also
reports the within-hypothesis pooled likelihood

\[
L_1(D\mid H)=\frac{E_H[\sum_iw_i\ell_i]}{E_H[Z(W)]},
\]

while cross-hypothesis pooled comparisons use the unnormalized score `S_1`.

This distinction is the model's load-bearing variable. It is not selected by the Poisson
dynamics.

## Exact baseline

For uniform sampling over all civilization origins, conditional on `N=n`, every rank is
equally likely. World-normalized silence therefore has likelihood

\[
L_0(D\mid\Lambda,d)=
\frac{e^{-\Lambda}}{1-e^{-\Lambda}}
\sum_{n=1}^{\infty}
\frac{\Lambda^n}{n!}
\frac{1-(1-d)^n}{nd},
\]

with the continuous limit 1 at `d=0`. Event-pooled sampling gives

\[
L_1(D\mid\Lambda,d)=
\frac{1-e^{-\Lambda d}}{\Lambda d}.
\]

At `d=1`, these are the corresponding probabilities of rank one. Event pooling also
size-biases the selected world count to

\[
N_{\text{selected}}\overset{d}=1+\operatorname{Poisson}(\Lambda).
\]

The simulation checks all three identities.

## Sensitivity result

The checked-in run uses 200,000 worlds for each `Λ`, a fixed seed, and a grid
`Λ ∈ {0.3,0.5,1,3,5,10,30}`. The table below isolates an illustrative comparison
between a low-abundance hypothesis `Λ=0.5` and a higher-abundance hypothesis
`Λ=5`. Each framework begins at equal odds at its stated comparison stage: after
nonempty-world conditioning for world normalization, and before candidate-mass weighting for
ensemble pooling. Entries are the resulting
`P(Λ=5 | selected under the framework, no detectable predecessor)`.

| Sampled unit | Framework | (d=0) | (d=0.1) | (d=0.5) | (d=1) |
|---|---|---:|---:|---:|---:|
| Civilization origins | One nonempty world first | 0.5000 | 0.4551 | 0.3198 | 0.2270 |
| Civilization origins | Pool all candidate mass | 0.9088 | 0.8894 | 0.8053 | 0.7156 |
| Extant civilizations | One nonempty world first | 0.5000 | 0.4903 | 0.4528 | 0.4095 |
| Extant civilizations | Pool all candidate mass | 0.9094 | 0.9051 | 0.8867 | 0.8617 |
| Current moments, declining (g=-5) | One nonempty world first | 0.5000 | 0.4896 | 0.4494 | 0.4031 |
| Current moments, declining (g=-5) | Pool all candidate mass | 0.9096 | 0.9048 | 0.8836 | 0.8536 |
| Current moments, growing (g=+5) | One nonempty world first | 0.5000 | 0.4910 | 0.4563 | 0.4159 |
| Current moments, growing (g=+5) | Pool all candidate mass | 0.9090 | 0.9053 | 0.8899 | 0.8697 |

The numerical conclusions are about this model, not the universe:

- With `d=1` and civilization-origin weighting, the final higher-abundance posterior is
  0.227 under world normalization and 0.716 under ensemble pooling, on opposite sides of the
  0.5 comparison-stage odds. This is **not** an opposite silence update. Pooling first raises
  the higher-abundance weight to about 0.909 because it supplies ten times as much candidate
  mass; perfect silence then lowers it to 0.716. Silence favors lower abundance in both
  frameworks.
- At `d=0`, world-normalized silence leaves the prior unchanged. The pooled value near
  0.909 is entirely the ten-to-one candidate-mass weighting; it is not information supplied
  by silence.
- Increasing `d` always makes silence favor lower abundance *within* a fixed sampling
  framework. Number weighting can nevertheless outweigh that update.
- In this grid, the choice between normalizing worlds and pooling candidate mass matters more
  than the chosen demographic growth rate. That ordering is itself model-dependent.
- Extant sampling weakens the rank inference because a civilization alive at an early fixed
  date is selected from a censored subset, not uniformly from all eventual civilization
  origins.

The full 280-row output records likelihoods, Monte Carlo errors, nonempty-world frequency,
candidate mass, mean selected rank, origin time and selected world size for every parameter
combination. `mean_rank_fraction` is rank among all eventual origins, including when the
eligible candidate is extant at the chosen date; specifically it is the midpoint fraction
`(R-0.5)/N`. `mean_selected_world_size` is the world's total eventual civilization count,
not the eligible candidate-set size.

## What this establishes

It establishes a conditional non-equivalence:

\[
\text{same physical point process}
+\text{different observer measure}
\Longrightarrow
\text{different posterior inference}.
\]

It does not establish which observer measure is correct. Nor does it show that every
reasonable model puts the final posterior on opposite sides of the base odds. It shows
exactly where the extra premise enters and makes its consequences testable by sensitivity
analysis.

This is also why **ergodicity is not the missing bridge**. Ergodicity could justify replacing
an ensemble expectation by a large-realization average after a stationary process and its
measure had been specified. It would not choose whether the measure counts volume,
civilizations, extant civilizations or observer-moments. The finite model needs no ergodic
assumption at all.

The closest technical name for the other step is a **Palm**, or observer-centered, change of
measure: view a stationary process from a point sampled in a specified random measure. The
ensemble-pooled rule above is its finite size-biased analogue. In cosmology, a
**xerographic distribution** plays the corresponding self-location role. Neither formalism
proves that we are typical or selects what to count; it makes that additional premise
explicit. For the Palm/mass-stationarity equivalence, see
[Last & Thorisson](https://arxiv.org/abs/0906.2062).

## Limitations

- The values of `Λ,d,ℓ,g` are probes, not empirical estimates.
- Civilization origins are independent; expansion, exclusion, shared causes and spatial
  geometry are omitted.
- Detectability is independent and identical across predecessors.
- The future cutoff at `t=1` is part of the model. Extending it changes “all eventual
  civilizations.”
- “Civilization” has no canonical granularity. Splitting one civilization into ten changes
  civilization weighting while leaving conserved observer-moment mass unchanged.
- The population proxy (e^{gx}) is a sensitivity parameter, not a demographic forecast.
- Empty worlds are conditioned away under world normalization and receive zero mass under
  pooling; the code reports their frequency instead of silently dropping them.

More realistic physical layers can replace the toy process: the hard-step appearance curve
and expanding domains in [Hanson et al.](https://arxiv.org/abs/2102.01522), the cosmic
planet-formation history in [Behroozi & Peeples](https://arxiv.org/abs/1508.01202), or the
stellar-lifetime calculation in [Loeb, Batista & Sloan](https://arxiv.org/abs/1606.08448).
The separation between physical process and self-location measure follows the xerographic
framework of [Srednicki & Hartle](https://arxiv.org/abs/1004.3816) and the explicit likelihood
comparisons in [Azhar](https://arxiv.org/abs/1506.05308).

## Reproduce

Run from this directory:

```powershell
python observer_sampling_model.py --csv observer_sampling_results.csv
```

The run uses only the Python standard library. It exits unsuccessfully if the analytic
Poisson checks, size-bias check, nonempty-world frequency, or `g=0` measure identity fail.
World-normalized errors are standard errors across candidate-bearing worlds; pooled
likelihood errors use the independent-world delta method for a ratio of means. The fixed
seed makes the checked-in CSV reproducible.
