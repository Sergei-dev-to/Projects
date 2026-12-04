# The Great Silence Does Not Decide AI Risk

Both sides of the AI risk argument reach for the Fermi observation. It settles neither.

The optimistic use: no expansionist civilization has arrived, so unconditional expansion is
not what capable systems do, so the tiling scenarios in the Yudkowsky lineage are
overdrawn. The pessimistic use: the sky is empty because something reliably destroys
civilizations, and the best available
candidate is the technology we are now building.

Both inferences outrun the observation, for different reasons. What survives is a narrower,
model-dependent constraint on detectable large-scale activity.

## Three observations hidden inside “the silence”

The phrase bundles evidence that belongs in different likelihoods:

1. **No verified local arrival or artifact.** This bears on whether anything reached the
   Solar System and left something our limited searches could find.
2. **No verified remote technosignature above surveyed thresholds.** G-HAT and related
   searches constrain specified temperatures, covering fractions, distances and source
   classes.
3. **Our apparent cosmic earliness.** This is an anthropic datum only relative to models of
   planet formation, habitability duration and observer selection.

Arrival arguments, waste-heat surveys and grabby-alien timing models address different data.
Calling all three “silence” lets one inherit evidential force from another.

**Earliness requires a measure.** “Early” is not a property of a date alone but a percentile
under a specified opportunity model and sampling measure. If μ<sub>M</sub>(*t* | θ) is the
expected density of the sampled units — civilization origins, extant civilizations or
observer-moments — then the ensemble-pooled percentile of our date is

*F*<sub>M</sub><sup>pool</sup>(*t*₀ | θ) =
∫₀<sup>*t*₀</sup> μ<sub>M</sub>(*t* | θ)d*t* /
∫₀<sup>∞</sup> μ<sub>M</sub>(*t* | θ)d*t*.

That ratio of expected masses is not the only rule. Writing *M*<sub>W</sub>(*t*) for cumulative
candidate mass in world *W*, a world-normalized percentile instead uses

*F*<sub>M</sub><sup>world</sup>(*t*₀ | θ) =
E<sub>θ</sub>[*M*<sub>W</sub>(*t*₀) / *M*<sub>W</sub>(∞) |
*M*<sub>W</sub>(∞) > 0].

Changing the physical opportunity curve, the reference class, the sampled unit or the order
of normalization changes the result. A companion
[marked-point-process model](observer_sampling_model.md) makes the dependence explicit and
keeps “no predecessor detected” separate from “rank one.”

## Against the optimistic use

Worth noting first what the earliness datum does *not* embarrass. Hanson, Martin, McCarter &
Paulson's grabby-aliens model (2021) absorbs it: grabby civilizations originate rarely,
expand at a substantial fraction of *c*, and observers are front-loaded before the expansion
deadline. Under its hard-step and anthropic assumptions, expansion makes our earliness less
surprising and can be evidence within the model rather than against it. That is not prior-free
evidence that expansion is common. It shows that the silence does not settle the question
either way.

The model's absolute clock is calibrated by treating humanity's rank among grabby-civilization
birth dates as uniformly distributed. Without that rank assumption, our date does not by
itself identify the appearance-rate scale or the predicted time to encounter. The expansion
simulation propagates the typicality premise; it does not estimate that premise from the sky.

**Expansion needs one lineage, not a consensus.** In the toy model where *N* civilizations
arise in the crossing volume, each expands independently with probability *p*, and expansion
is detectable, the probability of silence is (1−p)<sup>N</sup> =
e<sup>N ln(1−p)</sup>; for small *p*, this is approximately e<sup>−Np</sup>. Thus *Np* ≲ 1
is a small-*p* condition for silence to be unsurprising, not a logical requirement. Every
civilization added to *N* pushes the posterior toward a smaller *p* or toward some correlated
suppressor. If *N* is small, however, the observation says correspondingly little. Silence
does not require literally universal refusal; it entangles abundance, expansion propensity,
reachability and detectability.

**Selection amplifies expanders; it does not manufacture the first one.** Conditional on
heritable variation, successful launch and competition across systems, whatever expands is
overrepresented in occupied volume by construction. At interstellar scale, sending *is*
reproducing: a lineage that colonizes its system and stops leaves no descendants beyond it.
But this volume-weighting does not by itself raise the ex ante probability of the first
sender. If *N* is large, an explanation of silence must keep the chance of any successful,
detectable launch low enough; a shared physical or institutional constraint is one way, not
a conclusion supplied by selection alone.

**Broad remote infrared surveys constrain consumption much more strongly than expansion.** The
strongest population-scale searches look for thermodynamically loud activity. At galaxy scale G-HAT
surveyed roughly 10⁵ WISE galaxies: none was consistent with more than 85% of its starlight
being reprocessed into the mid-infrared, while fifty had mid-infrared luminosities consistent
with more than 50%, without establishing a technological origin. This strongly constrains warm,
galaxy-wide energy use in the surveyed bands. It has much less leverage on low-intensity
occupation or on waste heat outside those bands.

A G-HAT V preprint submitted in August 2026 fits self-consistent stellar and dust models to
129 nearby galaxies. None prefers a warm (>100 K) Dyson component; among quiescent hosts
without a dominant AGN, the median per-galaxy 95% upper limit is α < 0.3% covering
fraction. Injection tests imply that fewer than 2.6% of galaxies host 25%-covering warm
swarms at 95% confidence. This supplies tighter numerical limits within a narrower modelled
phenotype, and is still a preprint.

There is a coherent motive for precisely that countermodel. On cosmological scales,
sufficiently distant galaxies outside gravitationally bound structures eventually become
unreachable, while some losses — such as unique biospheres or information — can be irreversible.
A long-horizon agent with unresolved values could therefore acquire quickly and consume little
— maximally grabby, nearly dark. This establishes
a live alternative to loud expansion, not evidence that such an agent exists.

**A fast frontier can give little warning.** If *D* is the origin's distance at launch, the
front travels at constant speed *v*, and launch is the first visible event, warning time is
(D/c)·(c−v)/v. At half light speed and a thousand light years,
a millennium of visible approach. At 0.99c, ten years. At 0.999c, one. Conditional on
competition among expanding lineages, selection for expansion speed also selects for short
warning conditional on a frontier already being en route. Detectable activity at the origin
could provide earlier warning, and this calculation does not erase the combined evidence from
non-arrival and absent origin signatures.

**Being inside a quiet claim could look like being outside one.** If the policy is acquisition
without consumption, a claimed system can retain a burning star, intact planets and an
untouched biosphere. Our own outer system is barely surveyed: trans-Neptunian-object
completeness depends strongly on distance, albedo, orbit and sky coverage, the Oort cloud is
inferred rather than observed, and artifact searches remain sparse and parameter-specific.
The early-1980s Lagrange-point checks are no longer the entire record; archival and time-
domain searches now exist. Enforcement or deterrence might leave other traces; the point is
only that noticeability is an auxiliary assumption, not that we are likely to be inside such
a claim.

The optimistic inference therefore often rests on an additional assumption left unstated:
that being grabbed would be noticeable.

## Against the pessimistic use

The AI-as-Great-Filter reading holds that AI transitions often prevent technological
lineages from producing detectable cosmic descendants.
Some versions predict an expanding machine successor, so the absence of one bears on the
joint story: origination, AI transition, successor survival, expansion and detectability.
Other failure modes can end in a system rather than an agent, involve capture of an
evaluation channel, or collapse the inherited industrial base. Those endings can be quiet. The
observation therefore does not isolate the AI-transition rate from the later links in the
chain.

The deeper problem is that the silence cannot discriminate without an auxiliary population
model.

Write *f* for the probability that an AI transition is catastrophic, and let *r*<sub>S</sub>
and *r*<sub>C</sub> be the probabilities that a surviving or catastrophic transition,
respectively, later produces a sign detectable by us. The per-origin probability of a sign is

*r(f)* = (1−*f*) *r*<sub>S</sub> + *f* *r*<sub>C</sub>.

If the number of other relevant origins has Poisson mean λ and detectable outcomes are
independent conditional on the parameters, then P(silence | *f*) = e<sup>−λr(f)</sup>.
Holding λ, *r*<sub>S</sub> and *r*<sub>C</sub> fixed, silence favors a high catastrophe rate only if
*r*<sub>C</sub> < *r*<sub>S</sub>; it favors a low rate if the ordering reverses, and has no
leverage if they are equal. The astronomical observation does not establish that ordering,
and correlations with the nuisance parameters can erase or reverse the update.

**Ending or permanently disempowering a civilization can require far less than stellar
engineering.** Doing so may need capability applied only to biology, infrastructure or
institutions. Disassembling planets needs a self-replicating heavy-industry base in vacuum —
a different and much longer project, one that a system optimized for something narrow may
have no route to and no reason to want. The failure modes actually under discussion — proxy
optimization, entrenchment, gradual disempowerment — can terminate in worlds whose thermal
and spectral signatures remain below the searches doing the inferential work.

Earth illustrates why detectability is not a single property. Anthropogenic waste heat runs
around 2×10¹³ W against 1.7×10¹⁷ W of intercepted sunlight. A 2025 Earth-detecting-Earth
comparison found thirteen orders of magnitude between present-day signatures: intermittent,
targeted planetary radar vastly outranges passive optical and infrared effects, while every
channel depends on sensitivity, duration and viewing geometry.

So at current sensitivity a world that lost control of its machines can look, at many
distances and geometries, like a world that did not. Silence can remain likely across a wide
range of local catastrophe rates if quiet endpoints have appreciable probability. Any update
is indirect and heavily dependent on assumptions about what happens afterward.

## The scale mismatch

The remote-technosignature component is distal: whether technological histories do something
detectable on astronomical scales. The risk under discussion is local: whether one planet
gets through a transition.

A civilization-ending catastrophe confined to one solar system can be a total loss for
everyone there and would ordinarily fall below current survey thresholds at megaparsec
distances. Astronomical observations bear on it only through a model linking many local
transitions to later, detectable cosmic outcomes.

## What the silence does constrain

Most directly: loud galaxy-scale *consumption* is uncommon within the thresholds,
temperatures and regions surveyed. That is a real null result. It lowers the prevalence of
one past or nearby phenotype — warm, conspicuous conversion of a large fraction of starlight
— but does not rule out tiling as a possible future, colder waste heat, compact activity or
our own descendants taking a path absent from the sample.

It does not by itself identify whether the transition is survivable, because survivability
and thermodynamic loudness are distinct properties.

And if independent evidence made origination rare enough that we are alone in the region,
then no other civilization was ever here to fail at anything, and silence would add little
information about failure rates. Rarity is not derived by parsimony alone; it is one poorly
constrained parameter setting among several, and the one under which Fermi is least useful.

Every candidate explanation of the Great Silence introduces poorly constrained quantities:
origination rates, correlations among civilizations, transition outcomes, launch
probabilities, expansion speeds and observability. Logical compatibility with the observation
does not make the hypotheses equally likely; likelihood ratios can still discriminate. But
without specified likelihoods and constraints on the nuisance parameters, the verbal stories
yield no determinate AI-risk Bayes factor; priors are additionally required for posterior
odds. The silence is weak, entangled evidence — not none in principle, and nowhere near enough
to decide the case.

---

*Sources, verification depth, and the wider argument this was extracted from are in
`claims_reviewed.md`. The observer-measure calculation is in
[`observer_sampling_model.md`](observer_sampling_model.md), with code and full output beside
it. The novelty of the assembly has not been checked; the components are individually
standard.*
