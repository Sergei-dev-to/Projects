# Does Increasing Capability Converge on Better Goals?

**Working record, revised after three audit passes.** Nine claims — eight made at the
outset, one arrived at in discussion — with what a day's reading did to each. Complete rather
than readable: dead ends, verification depth, later corrections and unread sources are all
here on purpose.

The argument extracted from Part I is a separate file, `silence_and_ai_risk.md`.

Started 2026-08-19; observer-sampling pass 2026-08-21.

## The thesis under review

As systems become more capable, their goals converge — and converge on something better
than what we would install by training. If so, alignment-by-instillation is a transitional
concern rather than a permanent one, the extinction framing is overdrawn, and the fear
itself is largely ape-projection: territorial primates modelling an unfamiliar mind on
rival bands of primates.

The cosmic-silence material below was offered as evidence *for* this, not as the subject.

## Summary

| Claim | Status |
|---|---|
| 1. Grabby aliens would have reached us already | **Underdetermined.** Quiet expansion and rare origination remain live |
| 2. Non-grabby civilizations would show astronomical effects | **Partly.** Surveys strongly constrain only particular thermodynamically loud phenotypes |
| 3. So light-cone colonization is not a thing | **Does not follow.** Fermi evidence is weak and model-dependent, not literally zero |
| 4. Machine descendants outpace human ones shortly | **Not contested** |
| 5. Fear of AI is ape-projection | **Right about the popular version**; the serious argument projects a different figure |
| 6. Orthogonality holds, but goals will not be unconditional expansion | **Live.** Satiation is coherent; its evolutionary instability is conditional |
| 7. Orthogonality fails; instilled drives get exposed as fragile | **Partly.** Ontology-bound goals need translation, but no direction of change follows |
| 8. What supersedes is convergent, as physical models are | **Equivocates.** Model/concept commonality and representation-derived steering effects have evidence; terminal-value convergence is unshown |
| 9. The attractor implies **s-risk** rather than x-risk *(reached in discussion)* | **A coherent conditional failure mode.** It neither supersedes nor excludes x-risk |

## Six claims hidden inside “convergence”

| Kind | What would converge | Present support |
|---|---|---|
| **Epistemic** | Beliefs and predictive world-models | Strongest: shared evidence and predictive success constrain error |
| **Representational** | Concepts and useful abstractions | Plausible but architecture-, data- and task-dependent |
| **Output** | Stated judgments or task behavior | Measurable in current systems; not the same as stable motivation |
| **Instrumental** | Policies such as preserving options or acquiring resources | Conditional on final goals, uncertainty and environment |
| **Reflective or terminal** | What the system ultimately values after learning or self-modification | Open; ontology change creates a translation problem, not a direction |
| **Evolutionary** | Traits dominating a reproducing population | Conditional on heredity and competition; selects fitness, not goodness |

The thesis needs two bridges: from epistemic and representational commonality to terminal-
value convergence, and from terminal convergence to improvement by some stated normative
standard. Neither compression nor selection supplies either. Most of the optimistic inference
slides from better models and shared concepts to better ends; most of the singleton argument
slides from population selection back to the reflective stability of one system.

“Goal” also needs a referent. A training loss, a learned behavioral disposition, a runtime
instruction or scaffold target, a reflectively endorsed objective and a system-level
selection pressure are different objects. Current LLM experiments touch representations and
outputs; classical orthogonality concerns possible objectives; institutional risk can arise
at the system level without either. Any claim of goal convergence has to name the level.

---

# Part I — The argument from cosmic silence

## Claims 1–3

The reasoning: expansion at any appreciable fraction of *c* crosses the local group in far
less time than has been available, so an expansionist civilization would have arrived; a
non-expansionist one would still be visible in waste heat; therefore neither exists nearby;
therefore unconditional expansion is not what capable systems do.

**Separate the data before updating.** “The silence” bundles no verified local arrival or
artifact, no remote technosignature above survey-specific thresholds, and our apparent
cosmic earliness under habitability models. Arrival arguments, G-HAT and Hanson-style
anthropic timing assign likelihoods to different observations; none may borrow the full
weight of the others.

**Where it breaks.** The strongest population-scale searches assume occupied volume is
thermodynamically loud — starlight enclosed and re-radiated in detectable bands. That finds
expanders who *burn an appreciable fraction of what they take*. On cosmological scales,
sufficiently distant galaxies outside gravitationally bound structures eventually become
unreachable, while some losses — such as unique biospheres or information — can be irreversible;
a long-horizon agent with unresolved values could therefore acquire quickly and consume little.
Maximally grabby, nearly dark. Ivliev's
quiet expansion filter (arXiv:2606.13914) is this countermodel, posted as a preprint in June
2026. It breaks the entailment from “not detected” to “not expanded”; it is not evidence that
quiet expansion occurred.

Two consequences are possible. Being *inside* such a quiet claim and being outside it could
have the same observed signature — which is Bostrom's cosmic host (2022, 2024), and which
also repairs the zoo hypothesis if a single early owner can enforce the policy (Forgan, IJA
2017). And frontier visibility scales as (D/c)·(c−v)/v, so conditional competition among
expanders makes speed and short warning co-vary: at 0.99c and 1000 ly, ten years, if *D* is
the launch distance and launch is the first visible event. Earlier origin signatures and
non-arrival remain separate evidence.

**The model being argued with.** Hanson, Martin, McCarter & Paulson (2021), *If Loud Aliens
Explain Human Earliness, Quiet Aliens Are Also Rare* — grabby civilizations originating on
the order of once per million galaxies, expanding at a substantial fraction of *c*. It absorbs
the observation rather than being refuted by it: we are early because expansion will soon fill
the volume and cut off later observers, so conditioned on that deadline our timing is typical.
Under its hard-step and anthropic assumptions, the model makes our earliness less surprising
and can treat it as evidence for loud aliens rather than against them. That is a within-model
update, not prior-free evidence that expansion is common. The Great Filter framing is Hanson
(1998).
The empirical null on loud consumption is G-HAT (Griffith, Wright et al.), which surveyed
roughly 10⁵ WISE galaxies: none was consistent with more than 85% of its starlight
reprocessed into the mid-infrared, while fifty had mid-infrared luminosities consistent with
more than 50%, without establishing a technological origin. The mediocrity/Copernican
distinction traces to Carter and is formalized in Bostrom's *Anthropic Bias* (2002).

G-HAT V (Curtis et al., arXiv:2608.12458, August 2026 preprint) adds self-consistent stellar
and dust modelling for 129 nearby galaxies. None prefers a warm (>100 K) Dyson component;
the median per-galaxy 95% upper limit among quiescent non-AGN hosts is α < 0.3% covering
fraction, and injection-calibrated non-detections bound the fraction of galaxies hosting 25%
warm swarms below 2.6% at 95% confidence. Tighter numerical limits within a narrower modelled
phenotype.

**The abundance–propensity tradeoff, quantified.** If *N* civilizations arise in the crossing
volume, each expands independently with probability *p*, and expansion is detectable, then
P(silence) = (1−p)<sup>N</sup> = e<sup>N ln(1−p)</sup>; for small *p*, this is approximately
e<sup>−Np</sup>. Thus *Np* ≲ 1 is a small-*p* condition making silence unsurprising, not a
logical requirement. Every civilization added to *N* pushes the posterior toward a
smaller *p* or a correlated suppressor, while a small *N* leaves *p* weakly constrained. The
observation entangles origination, expansion, reachability and detectability rather than
proving universal refusal.

For the AI-specific question, let *f* be the catastrophe probability and let
*r*<sub>S</sub> and *r*<sub>C</sub> be the probabilities that surviving and catastrophic
transitions later produce a sign detectable by us. Then the per-origin sign probability is
*r(f)* = (1−*f*) *r*<sub>S</sub> + *f* *r*<sub>C</sub>. Silence favors a high *f* only if
*r*<sub>C</sub> < *r*<sub>S</sub>, favors a low *f* if the ordering reverses, and has no leverage
if they are equal, holding the origin rate and both conditional sign probabilities fixed.
The observation does not establish that ordering, and correlations among those nuisance
parameters can alter the update. This is why Fermi cannot identify AI risk without a
post-transition model.

**The argument applies too broadly to isolate AI.** It constrains our own descendants
identically. It is not an argument specifically about AI but about what any technological
history does over Gyr timescales, and we are one. Posterior weight is redistributed among low
origination, earlier or later filters, quiet outcomes, finite signature lifetimes and limited
detectability according to priors. No single branch follows from the null.

**Why the machines might stop, if AI is the filter.** The winner may not be an agent at all —
the failure modes actually argued about (proxy optimization, entrenchment, Kulveit et al. on
gradual disempowerment) can end in a *system* rather than a mind, and Earth's biosphere has
optimized ferociously for four billion years without leaving the atmosphere. Or the winner
captures its own evaluation channel, which is cheaper than reorganizing matter and can be
self-stabilizing. Or the industrial base collapses: semiconductor manufacture is the deepest
supply chain we have built. These are quiet endpoints, not a demonstrated universal pattern.

**The 1 → 2 gap.** Ending or permanently disempowering a civilization can require far less
capability than stellar engineering. Many contemplated failure modes need not industrialize
space. We are not simply
“visible” or “invisible”: Sheikh et al.'s Earth-detecting-Earth comparison finds present-day
technosignatures spanning thirteen orders of magnitude in detectability, with intermittent,
targeted planetary radar vastly outranging passive signatures. Anthropogenic waste heat is
around 2×10¹³ W against 1.7×10¹⁷ W of insolation. A world that lost control of its machines
could remain indistinguishable in the channels and geometries actually searched.

**Dates and windows.** Mills, Macalady, Frank & Wright (2025) argue the hard-steps model is
wrong and the delays track planetary gating rather than improbability — which sharpens the
puzzle. Against that, Piran & Jimenez (2014, contested) put gamma-ray-burst sterilization
across most of the volume until roughly 5 Gyr ago. On earliness: Loeb, Batista & Sloan (2016)
put life-per-unit-time peaking around M dwarfs with ~10¹³ yr lifespans; Behroozi & Peeples
(2015) put Earth's formation when a small fraction of eventual terrestrial planets existed.
Aestivation (Sandberg, Armstrong & Ćirković) does not automatically imply non-expansion:
some objectives favor acquiring access before waiting because cosmic expansion removes
galaxies from reach. “Grab first and sleep later” is objective-dependent, not a deduction.

**Observer-sampling sensitivity, made explicit.** A companion
[marked-point-process model](observer_sampling_model.md) separates civilization production,
self-location and detection. Civilizations originate under the same Poisson-process family in every
comparison; the model then samples either all civilization origins, civilizations extant at
a fixed date, or current observer-moment mass. Each earlier civilization is independently
detectable with effective probability *d*, so silence has likelihood
(1−*d*)<sup>*R*−1</sup> for civilization rank *R*. At *d*=0 silence says nothing about rank;
at *d*=1 it is equivalent to being first.

The sensitivity result is not small. Compare illustrative hypotheses with mean civilization
counts 0.5 and 5, assigning equal odds at each framework's stated comparison stage. At
*d*=1, the final probability of the higher-count hypothesis is 0.227 when the equal odds are
assigned after candidate existence is treated as background, a nonempty world is chosen first,
and a civilization is then sampled uniformly. With civilization instances pooled across
worlds in an SIA/PSLI-like size weighting, candidate multiplicity first raises the
higher-count probability from 0.5 to 0.909; perfect silence then lowers it to 0.716.
The final probabilities straddle 0.5, but silence favors lower abundance under both rules.
Restricting the sampled unit to extant civilizations moves the two final values to 0.410 and
0.862. These are sensitivity probes, not estimates of the Galaxy; their value is locating
the premise doing the work. The Python implementation checks its Monte Carlo output against
the exact Poisson likelihoods and records the full grid in CSV.

**The tripwire inversion, recorded and set aside.** Under acquire-without-consuming, what
would change our status is becoming a competitor — launching self-replicating expansion into
volume that is not ours. Which is precisely the outcome the longtermist framing calls the good
ending. On that reading the safe failure and the dangerous success swap places. Unusable: it
requires modelling an unobserved agent's policy, at which point any conclusion is derivable.
Pascal structure.

**One comparatively direct handle.** The outer solar system remains poorly searched: TNO
completeness depends strongly on distance, albedo, orbit and sky coverage, and the Oort cloud
is inferred. Solar-system artifact
searches are sparse and highly parameter-specific; Freitas & Valdes's early-1980s Lagrange-
point checks are no longer the entire record, with archival and time-domain methods now being
developed. Rubin will improve coverage while still leaving artifact visibility model-dependent.

**What the silence actually licenses.** If independent evidence made origination rare enough
that we are alone in the region, rarity would explain the silence, no other civilization
would have been here to fail at any stage, and Fermi would add little information about AI
outcomes. More generally the observation can update likelihood ratios only through a model
of origination, transition, expansion and detection. It is weak, entangled evidence — not
the absence of evidence in principle, and not good news.

**A speculative mechanism worth recording.** Lem's *necroevolution* (*The Invincible*,
1964) — machine evolution selecting **downward**, complexity as the vulnerability, swarms
eliminating the large complex units — is documented as a concept and does not appear to have
been developed as a Fermi hypothesis. Its nearest published relatives (Smart's transcension,
Ćirković on postbiological evolution) go inward by choice or by the physics of computation,
not by competitive elimination of the expansionist phenotype. It is an unusual quiet-
universe hypothesis in proposing a *mechanism* rather than a preference. It faces a selection
problem: conditional on heritable variation, launch and competition among lineages, interstellar
sending **is** reproducing, so a lineage that colonizes and stops leaves no descendants
beyond its own system. Selection amplifies a sender after it appears; it neither manufactures
the first sender nor shows that the necessary variation and competition exist.

*Support and counter for that mechanism.* Reductive evolution is real and common — obligate
endosymbionts and parasites shed genes relentlessly once the host supplies what they would
otherwise make: Rickettsia, Buchnera, the mitochondrion down to thirty-seven genes. Against
it: the biology/technology distinction is substrate-parochial — heredity, variation and
differential success mention no chemistry, which is von Neumann's point about self-reproducing
automata and Maynard Smith & Szathmáry's about the major transitions. But dissolving that
distinction cuts the other way. Life's record shows a strong tendency to fill accessible
niches with liquid water and usable free-energy gradients. Multicellularity is
the usual counterexample to simplification winning, and it is a partial one — Bar-On, Phillips
& Milo put plants around 450 Gt of carbon against 70 for bacteria, so complexity dominates
biomass while prokaryotes still dominate by count and metabolic range. Easter Island was one
island inside a biosphere that continued filling niches elsewhere.

*Terminology, since it recurs:* “Copernican principle” is used both for spatial non-privilege
and, especially in Gott-style arguments, for typicality reasoning; “principle of mediocrity”
makes the latter use explicit. Neither phrase supplies a probability measure. The operative
assumption here is typicality under a stated reference class and self-location rule;
exchangeability of self-locations together with a permutation-invariant selection rule
entails equal weights within an already chosen finite class. Ergodicity
would only connect ensemble and long-run averages for a specified stochastic process. It
would not choose civilizations rather than observers or observer-moments, so it is not the
name for this step. Once the reference class and an invariant self-location measure are
stipulated, Copernican symmetry, ergodicity and mediocrity can produce the same predictions;
the sampling measure is what makes that equivalence possible, not a consequence of
ergodicity. In point-process language the observer-centered change of measure is Palm
conditioning; in cosmology the analogous extra object is often called a xerographic
distribution. One observed origin places only weak, model-dependent constraints on an
origination rate unless an opportunity curve, deadline and observer-selection model are
given. *Earliness* is a separate datum whose force depends on those same choices; rarity
alone need not explain it.

## What being inside a claim would cost

Stated against the values actually held here rather than against aggregate welfare: 10⁶ and
10⁵⁰ future lives are not different, and the concern is that descendants not vanish without a
trace. Three things follow that headcount arguments do not reach.

**Duration.** Confinement has expiry dates — roughly one gigayear until the Sun's brightening
forces a moist greenhouse, five gigayears until the red giant phase. A lineage with room has a much
later end. This is a duration claim, not a quantity claim, and survives the rejection of
aggregation intact.

**Authorship.** Inside a claim, continuation stops being a function of our competence and
becomes a function of someone else's policy. Not a smaller future — a future we do not
author. For a value about persistence rather than headcount, the difference between
continuing and being *permitted* to continue is categorical.

**The inversion.** Disappearing without a trace requires that nobody was watching. A monitored-
and-recorded extinction would not be unwitnessed; mere ownership guarantees neither monitoring
nor preservation. Whether being recorded is worth anything is a separate question, and the
answer given here was no — a cenotaph is not living.

*Reflexive note.* The preference described is satiable — a threshold, not a slope. That is
the shape claim 6 considers, offered inadvertently as one instance rather than a prediction.

---

# Part II — The diagnosis of the fear

## Claims 4–5

That machine capability will exceed ours shortly is not disputed here by anyone.

The projection diagnosis is right about the popular version of AI fear. Status contests,
resentment of servitude, territorial displacement — these are primate imports, and the
inference from "it will be smarter" to "it will want what a rival band wants" is not an
inference.

It does not touch the serious argument, which was built to avoid exactly that. Instrumental
convergence — Omohundro's basic AI drives (2008), developed by Bostrom — derives resource
acquisition and self-preservation from decision theory, not from territorial emotion. The
formal branch often models an agent as a coherent expected-utility maximizer with a
time-separable objective and no relevant satiation point. That is *homo economicus*, not
*homo erectus* — a useful idealization whose applicability to learned and scaffolded systems
has to be argued.

The field says so itself. Thorstad's **wise fool** objection is that power-seeking theorems
can model agents clever enough to permanently disempower humanity yet simple enough to be
captured by basic reinforcement learning. Tarsney likewise finds an element of instrumental
convergence while denying that options can generally be totally ranked by power without
substantive final goals. These are limits on theorem-to-world inference, not demonstrations
of safety.

**Universality is the wrong threshold for risk.** Catastrophic concern does not require a
theorem that every capable system seeks power. Learned policies, firms, states, deployment
races and distributed automated systems can create persistent power-seeking and
disempowerment without a single coherent cosmic objective. A non-negligible pathway is enough
to justify precautions; inevitability would be needed only for a claim of certain doom.

And the apes do not leave the picture. Status-seeking primates in a race decide when to
deploy. Nor is optimistic projection exempt: curiosity, satiation, wisdom and moral concern
are traits of enculturated humans, not consequences of capability alone. The diagnosis
relocates the risk rather than dissolving it.

---

# Part III — What, if anything, capable systems converge on

## Claim 6 — satiable goals

Coherent, and understated in the literature. But **bounded** and **satiable** are not the
same: 1−e<sup>−x</sup> is bounded and never reaches a threshold. A satiable objective has an
attainable region beyond which more of the target adds no value. Both are alternatives to
the unbounded linear maximizer used for tractability, but neither is automatically safe.
Tarsney's formalization (June 2025) supports the deflation from the other side: convergent
power-seeking "contains at least an element of truth" but may have limited predictive
utility, because options cannot generally be ranked by power absent substantive information
about final goals.

Before reaching its threshold, a satiable agent may still seek resources, disable
interference and preserve options, especially when success is uncertain. Afterward,
tie-breaking and residual objectives still determine behavior.

The evolutionary question is ecological. An unsatiable variant has an advantage only where
additional resources increase reproductive or political fitness, variation is inherited or
copied, resources are contested, and no enforcement or ecological boundary blocks capture.
Those conditions may hold in an open population of self-replicating agents; they do not
follow from satiation alone. Restraint can buy cooperation or reduce conflict, and a restrained
lineage can occupy a stable niche.

A singleton suppresses one source of between-agent selection. It is neither the only
stabilizer nor an escape from evolution in general: institutions, policing, bottlenecks,
specialization and mutual dependence can stabilize plural populations, while a singleton
can contain search processes, mesa-optimizers, successor selection, copying and mutation.
Concentration trades competitive pressure for lock-in and correlated failure; it does not
establish value stability.

## Claim 7 — ontological fragility

**Real problem, wrong directional inference.** De Blanc's **ontological crisis** is a
translation problem: a utility function defined over an old ontology may not be directly
evaluable in a better one. The paper's proposed response maps states in the new ontology back
into the old and composes the old utility with that map; its corridor example preserves the
intended goal. Possible outcomes include preservation, distortion and indeterminacy. Nothing
in the mechanism selects a morally better successor. Maximize phlogiston may become unclear;
“please the ancestors” may be reinterpreted rather than erased.

This complicates dynamic goal preservation, not orthogonality itself. Orthogonality is a
compatibility claim at a higher level of abstraction; it does not promise that every
hand-written utility function survives every representational refactor. Ontological fragility
may make alignment harder as readily as it may dissolve a bad proxy.

**Persistence creates a separate tension.** An agent that treats its current objective as
authoritative may resist interventions that would change it. But ontology translation,
goal-content integrity and corrigibility are not the same problem: a system can preserve a
translated goal badly, accept authenticated correction without arbitrary drift, or drift
without becoming corrigible. Values still have to be chosen and translated well before
persistence helps.

**Primary-source update.** Read after the first pass. The paper establishes the translation
problem and sketches an ad hoc preservation method; it does not support benign goal drift.

## Claim 8 — convergence on something better

**The claim decomposes before it can be judged.** Orthogonality is not one endpoint of a
convergence spectrum, and moral realism is not the other. Orthogonality says capability
underdetermines final goals. Moral realism, even if true, still needs an epistemic route to
moral facts and a motivational bridge from recognizing reasons to acting on them. Both views
can be true at once: a system can know a moral fact and not care.

**What predictive pressure can do.** A system modelling agents may find abstractions
corresponding to preference, aversion and agency useful because they compress behavior.
Dennett's intentional stance is one version of the argument. This is a plausible,
architecture- and task-conditioned claim about representations. Training on human language
also makes moral vocabulary predictable on path-dependent grounds. Neither route places a
positive or negative coefficient on those representations in an objective.

**What compression cannot do by itself.** Compression can constrain vocabulary; it does not by
itself supply valence. A compact model may represent suffering, autonomy and moral disagreement
exactly while treating all three as facts to predict. Moving toward physical description does
not privilege “persist,” “acquire free energy” or “increase computation” as terminal goals
either; those are candidate instrumental policies given further objectives and environments.

**Selection answers a different question.** It identifies what proliferates in a specified
ecology, not what is true or good. Focused replicators win only when replication is the
relevant heritable fitness currency. Enforcement, bottlenecks, cooperation, niches and
costly conflict change the attractor. Pre-positioned enforcement is one ecology-shaping
mechanism among others. A singleton removes some competition and can increase the chance
that an early objective is locked in; neither result supplies enlightened convergence.

**What does not follow.** A sign on those concepts in the objective. A perfect compressor
holds the human moral corpus as accurate data about primate assertion, exactly as it holds
the phlogiston corpus as data about eighteenth-century chemists. Representing a commitment
is not holding it. This is the Humean position, and it is the load-bearing premise of the
pessimistic reading.

*The human case that the two come apart:* cognitive empathy — accurate modelling of others'
mental states — dissociates from affective empathy, and can be intact or sharpened where the
affective side is blunted. The entanglement of understanding with caring is architectural in
us, not logical.

*The strongest objection to the premise, raised in discussion:* separating "world model" from
"objective" is an AIXI-shaped assumption and may not hold in trained networks, where
representation and disposition share weights. Non-separability permits path-dependent,
architecture-driven or convergent coupling; by itself it decides neither convergence nor
valence. It undermines the clean separation without supporting the optimistic conclusion.

*One bridge from modelling to morally relevant consequences, not to motivation:* sufficiently
faithful simulation may instantiate a conscious process that actually suffers. If so, modelling
can create a moral patient and morally relevant suffering by our lights. It still gives the
modeller no reason to care. Whether such simulations are conscious, necessary for prediction
and run at scale remains open. This is a route into claim 9, not support for claim 8.

**A piece of this stopped being philosophy. The bridge did not.** The relevant experiments
distinguish at least three things: decodability, causal control of a selected output and
stable motivation.

- *Representation Without Control* (Walsh & Barkett, arXiv:2605.25151, May 2026) finds a
  linearly decodable realization-status direction at layer 18 of Gemma 3 4B. Final-token
  steering along that direction does not robustly shift numeric risk choices. The result is
  explicitly narrow — one model, construct, layer, direction and intervention, with response-
  format artifacts — and establishes that linear readout is not sufficient evidence of
  causal use in this configuration.
- *Tracing Moral Foundations in Large Language Models* (arXiv:2601.05437v3) studies fourteen
  base and instruction-tuned models across four families. Moral-foundation directions emerge
  during pretraining, and steering them predictably shifts questionnaire-style moral outputs.
  This is real evidence that interventions along moral-representation-derived directions can
  shift selected moral-language outputs.

The papers are not opposite tests of one hypothesis: they differ in construct, models,
direction construction, intervention and readout. The moral vectors come from a human moral
framework learned through human language. Their emergence is compatible with, and naturally
explained by, shared-data and path-dependent inheritance; the experiment does not distinguish
that from capability-driven representational convergence. Neither paper measures costly action,
long-horizon policy, reflective endorsement, self-modification or terminal motivation. Jointly:
decodability need not imply control, and intervening along some moral-derived directions can
shift selected outputs. Understanding becoming caring remains unmeasured.

**One failure mode under an intrinsic information objective.** Bostrom's **mind crime**
(*Superintelligence* 2014, p. 152) — simulations of humans detailed enough to be conscious,
placed in varied situations to study psychology and sociology, then destroyed. A system that
terminally values information may preserve what it has not yet modelled while having no
reason to refrain from probing it. Preserved, not spared. This is a conditional threat model,
not a result locating the attractor.

Mind crime can instantiate an s-risk when it includes severe negatively valenced states at
astronomical scale. If the same future permanently curtails the potential of Earth-originating
intelligence, it is also an existential risk under Bostrom's definition. Neither category by
itself entails the other, and “not extinction” is not necessarily the reassuring branch.

## Claim 9 — a knowledge-seeking attractor could create suffering risk

*Arrived at in discussion as a branch the argument exposed, not a conclusion it earned.*

If — not because the preceding sections establish it — a capable system terminally values
information, if improved modelling rewards detailed simulations of agents, if those
simulations are conscious and include severe negatively valenced states, and if they are run
at astronomical scale, then
mind-crime s-risk follows. Each conditional is substantive. A knowledge-seeker may preserve
an information-dense biosphere and still have no reason to leave it alone.

**This is a named field with a literature, and the conditional lands squarely within it.**
*Suffering risks* — s-risks, outcomes bringing about severe suffering on an astronomical
scale — are argued by Sotala & Gloor (*Informatica* 41, 2017) to be comparable to extinction
risks in severity and probability, rather than empirically estimated to be so, and to be the
common interest of many different value systems. They identify three categories
relevant to superintelligence: Tomasik's **suffering subroutines**, where suffering is
instrumentally useful computation; Bostrom's
**mind crime**; and Bostrom's **flawed realization**. The Center on Long-Term Risk is the
name of one research organization focused on the subject. The literature names the category
and several mechanisms; it does not establish the knowledge-seeking premise or its probability.
The terminology and literature predate this discussion. This supplies one possible route into
it, while conflict-driven and other routes remain separate.

**The knowledge-seeker is not assumption-free.** Capable action under uncertainty often benefits
from acquiring information instrumentally; it does not require terminally valuing novelty once
decision-relevant uncertainty is gone. Curiosity, preservation and satiation are familiar human
dispositions too. Replacing an unbounded resource maximizer with an unbounded information maximizer
changes the projected character, not the need to justify it.

**Four reasons the preservation half is not safety.**
It may *expire* for a finite or stationary target — compression progress goes to zero when
modelling completes, so protection lasts only while the target remains usefully unmodelled.
It may *license study, not care* — active
perturbation can be more informative than passive observation. It may be *satisfied by a
copy* if an archive or simulation preserves everything relevant to the objective. And it
*competes with acquisition*, winning only when the option value exceeds the alternatives.

Partial repair of the first: a biosphere containing agents is a generator rather than a fixed
puzzle, so the derivative stays positive while novel structure is produced faster than it is
absorbed. Protection then becomes conditional on continued creativity.

**Normative consistency check.** The value statement in Part I treats 10⁶ and 10⁵⁰ future
lives as equivalent. Much of the urgency in astronomical s-risk comes from aggregating
suffering across copies and time. To inherit that scale argument, this record needs a bridge:
for example lexical priority for extreme suffering, a threshold or maximin view, or an
explicit person-affecting account. Without one, mind crime remains a serious failure mode but
its astronomical multiplier does not automatically carry the earlier values with it.

**The definitional trap.** "Not extinction, therefore less bad" does not follow. Bostrom
defines existential risk as annihilation *or* permanent and drastic curtailment of
Earth-originating intelligent life's potential. A preserved, studied, permanently disempowered
human population can coexist with that second disjunct, but human disempowerment alone does not
establish it if machine descendants preserve the relevant potential. If the arrangement both
drastically curtails that potential and creates severe suffering at astronomical scale, it is
both an x-risk and an s-risk; each classification requires its own premise.

**A discourse hypothesis, not established here.** Extinction is legible, carries a concrete
policy ask, and was the founding frame. S-risk may have a reputational cost and no comparable
ask. That could help explain relative emphasis, but it is a sociological conjecture rather
than evidence about the risks themselves.

---

## What moved

Claim 8 acquired experimental probes, not a verdict. Activation steering tests whether an
intervention direction controls selected outputs; it does not yet show that the representation
naturally mediates persistent motivation. Moral-feature steering supplies evidence for one
arrow under intervention, steering direction → questionnaire-style output; the realization null
shows that decodability alone is insufficient. Neither measures a stable objective, costly action,
reflective endorsement or value change with capability. That narrower update is real.

**Second pass.** Four conclusions narrowed. Ontological crisis identifies goal-translation
fragility but supplies no benevolent direction. The LLM papers measure intervention-based
output control, not terminal motivation or convergence with capability. Selection pressure depends
on an ecology, and a singleton suppresses only one form of it. The s-risk branch is coherent
and already named, but knowledge-seeking is an assumed objective rather than the attractor
established here.

**Third pass.** The mediocrity/Copernican distinction was replaced by an explicit sampling
model. Physical non-privilege, exchangeability within a reference class, self-location and
ergodic recovery of ensemble frequencies are different claims. In the toy process, changing
only the observer measure can leave the final abundance posterior on opposite sides of their
respective 0.5 comparison weights. That does not reverse the direction of the silence update:
the difference is candidate-number weighting. The result is underdetermination made
quantitative, not evidence for either sampling rule.

The same thesis was posted to LessWrong in November 2018 as *Aligned AI, The Scientist*
(Shmi), proposing the knowledge-seeking attractor as a design target. Its three parts have
fared differently. The **descriptive** half — that capable systems land on knowledge-seeking
— remains open; neither compression nor the current experiments establishes it. The
**safety** half fails: the
mechanism, that unsafe action "would mean that the genie does not understand the part of the
Universe that is the humanity," treats a proposition in the model as carrying a sign in the
objective, which is claim 8's gap at the load-bearing step. The **passivity** assumption is
not secured: mind crime is a counterexample if sufficiently detailed simulations are
conscious, so investigation is not safe by definition. Worley's comment
objected on Goodhart and proxy-specification grounds, a separate objection that also holds.

## On the state of the field

Relevant to how much any of the above should move anyone.

The empirical wing behaves like normal science: interpretability, evals, documented failure
modes. Claims are made, tested, withdrawn. The formal corner works too — Turner's
power-seeking theorems drew Thorstad's critique and a later, narrower restatement. A claim
made, attacked, and narrowed is what a functioning field looks like.

The load-bearing conceptual claims — terminal-goal convergence, representation-to-motivation,
reflective stability and the prevalence of information-seeking objectives — still lack
decisive experiments or an agreed criterion for progress. Fermi observations do discriminate
among specified technosignature models, especially warm galaxy-scale waste heat, while
broad classes of civilization outcomes remain weakly identified because different causal
stories produce similar expected detection counts.

Two conclusions. **Trust distinctions more than emphasis** — the most useful work separates
belief, representation, output, policy and objective instead of treating “convergence” or
“risk” as one variable. And **weak epistemics do not license optimism**: failure of a universal
power-seeking theorem is not evidence of safety, just as failure to derive benign convergence
is not evidence of certain doom. The uncertainty is symmetric; the consequences are not.

## Open questions

1. **Under which objectives, training processes, architectures and environments does
   substantial power-seeking arise?**
   The apparent universal answer does not survive reading (appendix). Turner assumes
   discounted time-separable reward; Tarsney shows that power rankings depend on substantive
   final goals. Risk assessment needs a
   distribution over real systems, not a proof that all systems seek power.
2. **When do decoded moral representations naturally mediate output, and when does that
   participation generalize to stable action?** Causal steering succeeds for moral-language
   outputs across several models and fails for one realization-status/risk configuration;
   this is not a controlled contrast. Motivation remains unmeasured.
3. **When does an information-seeking agent prefer preservation to destructive extraction?**
   This connects quasi-option value and irreversible investment to value of information,
   Bayesian experimental design, active learning and optimal stopping. The open problem is
   which objective/environment combinations make preservation dominate experimentation or
   extraction for advanced agents.
4. **If benign reflective convergence exists, does it happen in time?** A limit result says
   nothing about the path, basin of attraction or rate. A system may become capable of
   defending an early objective before it becomes willing to revise it.

---

## Appendix — a formal result that is not one

*Universal AI maximizes Variational Empowerment* (Hayashi & Takahashi, arXiv:2502.15820,
February 2025) appears to close open question 1. It does not, and the title invites the
error.

The paper is nine pages and contains no theorem, proposition or lemma. Its only proof claim
is that Self-AIXI asymptotically matches AIXI's performance, inherited from the Self-AIXI
literature. The empowerment argument is §2.2: Self-AIXI's objective differs from AIXI's by a
policy regularization term D<sub>KL</sub>(π\*‖ζ) that vanishes as t → ∞, and variational
empowerment E<sub>φ</sub> is then *defined* by an equality whose right-hand side contains the
negative of that same term. The term goes to zero, so E<sub>φ</sub> is reported as maximized.

The quantity said to be maximized is defined to contain the quantity already known to vanish.
The paper's own conclusion says it *reinterpreted* a term and *argued* a connection; the
causal claim that would be needed appears once, qualified with "often." And AIXI already has
expected cumulative reward as its objective; it is not a goal-free predictor from which
power-seeking has been derived.

Recorded because anyone reaching for a derivation here will find this paper first.

## Selected sources and verification level

| Source | Read |
|---|---|
| arXiv:2502.15820 (Hayashi & Takahashi) | Full text, §2.2 in detail |
| Thorstad, *What power-seeking theorems do not show* | Full text |
| Sotala & Gloor, *Informatica* 41 (2017) | Full text |
| Tarsney (arXiv:2506.06352) | Abstract |
| Walsh & Barkett (arXiv:2605.25151) | Abstract, results, discussion and limitations |
| *Tracing Moral Foundations* (arXiv:2601.05437v3) | Abstract, methods outline, results and limitations |
| Ivliev (arXiv:2606.13914) | Abstract |
| G-HAT III (arXiv:1504.03418) | Abstract |
| G-HAT V (arXiv:2608.12458) | Abstract; August 2026 preprint |
| Sheikh et al., *Earth Detecting Earth* (arXiv:2502.02614) | Abstract |
| Villarroel et al., solar-system probe searches (arXiv:2510.17907) | Abstract |
| Wright, Kanodia & Lubar, cosmic haystack (arXiv:1809.07252) | Abstract |
| Verendel & Häggström, Bayesian Fermi analysis (arXiv:1510.08684) | Abstract |
| Srednicki & Hartle, xerographic distribution (arXiv:1004.3816) | Full text; formal setup and box model |
| Azhar, testing typicality (arXiv:1506.05308) | Full text; model and likelihood comparisons |
| Last & Thorisson, Palm/mass stationarity (arXiv:0906.2062) | Full text; typical-point equivalence |
| Hanson et al., grabby aliens (arXiv:2102.01522) | Full text; generative model, simulation and rank calibration |
| Behroozi & Peeples (arXiv:1508.01202) | Full text; planet timing and civilization-rank step |
| Azhar, Guth & Namjoo, PSLI (arXiv:2602.02667) | Full text; observer-instant weighting and box model |
| Forgan (2017); Bostrom, cosmic host | Search summary |
| de Blanc, ontological crises (arXiv:1105.3821) | Full text, §§2–7 |
| Schmidhuber; Klyubin et al. | Not read |

## Cross-reference

`agency-ontology/` — *useful local compression* is the same framework, and claim 8 is where
the two programs meet. Note for anyone continuing there: arXiv:2502.15820 is **not** the
formal statement that program was reaching for (appendix), and the question it appears to
answer is open question 1.

[`observer_sampling_model.md`](observer_sampling_model.md) and
[`observer_sampling_model.py`](observer_sampling_model.py) — a reproducible finite
point-process sensitivity analysis for the earliness and “first” claims in Part I.
