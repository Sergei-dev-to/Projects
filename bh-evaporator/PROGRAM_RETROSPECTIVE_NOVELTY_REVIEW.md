# Retrospective: surprise, originality, and the rejected branches

Date: 2026-09-09. Requested review, not a new mechanism claim.

Current disposition (2026-09-11): exploratory program CLOSED; original goal
UNMET. Section 8 supersedes the earlier recommendations for further work.
The September 9 assessment below is retained as a historical review.

## Bottom line

The program contains more than rediscoveries, but less than an established
new account of classicality or spacetime. Several branches were correctly
stopped as routes to the original aspiration without exhausting their value
as standalone results. The most defensible shortlist is:

1. Public records before rank-one measurement effects: best conceptual
   separation connected to the original quantum/classical-boundary question.
2. Size-uniform non-Gaussian response locality: best positive technical
   theorem candidate connected to the locality/rigidity question.
3. Recoil entropy and coherence-kernel normalization: clearest candidates
   for specific corrections to published calculations.
4. Collective fluctuations, continuum stability, and tensor saddles:
   useful model-specific analytical results, but weaker originality claims.

None is priority-cleared. "No exact match found" is evidence of an unfinished
literature check, not evidence that a result is first. Conversely, familiar
ingredients do not by themselves make every quantitative combination old.

## How this review differs from the old gates

Four questions must remain separate:

- Is the calculation correct under its stated assumptions?
- Does it overturn a reasonable expectation, after those assumptions are known?
- What exact statement is not already a result or immediate corollary of prior work?
- Does it advance common emergence, rather than a side question?

Surprise is a useful search heuristic, not a test of originality. A correction
can be original without a new physical mechanism. A surprising effect can be
known. A theorem can be new but only incrementally useful. Failure to derive
gravity does not answer any of these other questions.

Review scope: program indexes and endpoint records spanning the original
evaporator, access-latency and observer projects, plus selected result/proof
notes across the classicality-locality restart. Three independent branch
reviews and targeted primary-source rereads supplemented the local audit.
This was not an exhaustive rereading of every archived file or citation.

## 1. Public records well before the rank-one boundary

Local result: [PUBLIC_RECORDS_BEFORE_BOUNDARY.md](classicality-locality/PUBLIC_RECORDS_BEFORE_BOUNDARY.md).

In one unitary spin-monitoring dilation, choose tau=j^(-1-beta) and
R approximately j^alpha, with 0<beta<1 and 0<alpha<1-beta. Then:

    number of independently accessible record fragments R -> infinity;
    probability of any record error -> 0;
    normalized fine-record effect effective rank approximately j^beta/2 -> infinity.

The effect's distance from every rank-one projector tends to one. The last
comparison uses isotropic monitoring. Record accuracy itself tolerates fixed
positive anisotropy. The coherent-superposition control retains global
unitarity and shows actual branch records, not just sensing a classical mixture.

Why it remains interesting: the same physical instrument has parametrically
separated public-record and rank-one-effect regimes. This is substantially
more informative than showing that a density matrix can be approximately
diagonal. It tests a specific proposed proxy for a Heisenberg boundary.

What it does NOT show: the measurement effect is not the conditional source
state; fixed macroscopic resolution is not resolution at the coherent-state
width; the model does not contain a gravitational horizon. It challenges an
identification of two criteria, not every possible common cause of classicality
and geometry. Fixed coupling to normalized spin also changes the physical
time scaling, as the original note explains.

Prior boundary: [Jackson and Caves](https://arxiv.org/html/2107.12396v3)
study state-independent instrument convergence to spin-coherent effects.
[Kofler and Brukner](https://arxiv.org/abs/quant-ph/0609079) establish the
importance of coarse resolution for macroscopic classical behavior, while
[Sacchi](https://arxiv.org/abs/quant-ph/0610246) studies spin-coherent-state
information/disturbance tradeoffs. These are close conceptual and technical
priors, but the inspected statements do not give the joint many-record,
vanishing-error, diverging-effect-rank limit above.

Retrospective verdict: plausible modest new quantitative separation, not a
new theory of classicality. It deserved preservation as a standalone candidate
instead of being filed only as "not an emergence mechanism."

## 2. Locality persistence beyond Gaussian closure

Local results: [uniform bound](classicality-locality/RELATIVE_LOCALITY_UNIFORM_BOUND.md)
and [rigidity result](classicality-locality/RELATIVE_LOCALITY_RIGIDITY_RESULT.md).

The non-Gaussian Hartree model has state-controlled pair couplings. For the
specified weak finite-depth circuit preparation, bounded local Hilbert space,
even sources and finite comparison window, the source-induced one-site
response decays exponentially in graph distance, with constants independent
of the number of sites. The proof controls both evolving couplings and their
change caused by the source. It is not just a commutator bound with a frozen
background Hamiltonian.

Why it remains interesting: exact Gaussian closure is not required for this
restricted locality-persistence result. At the same time, a symmetry-allowed
density perturbation can produce a response across a zero-bond cut. This
separates a genuine robustness class from the stronger, unsupported claim that
the listed symmetries or increasing system size force locality.

Prior boundary: [Lee](https://arxiv.org/html/1811.07241) already supplies
relative locality, a multilocal hierarchy, and state-dependent propagation.
[Bru and de Siqueira Pedra](https://arxiv.org/pdf/2009.05315), Section 6.1,
Eq. (87), assumes a short-range interaction norm uniformly over all states.
Our covariance-dependent interaction fails that uniform hypothesis; the
saved argument instead closes a bound along a restricted trajectory family.
This avoids one direct subsumption, not all possible prior results.

The autonomy concept itself is not new. [Czachor](https://arxiv.org/html/quant-ph/9708052),
Eq. (1), already distinguishes autonomous reduced dynamics from merely
preserving product states. Likewise, the squared-path perturbative exponent
uses standard parity and analyticity. The strongest candidate novelty is the
size-uniform self-consistent response estimate, not those general principles.

Retrospective verdict: best positive technical contribution candidate. Its
limits are substantial: initial graph structure is supplied, the regulator is
fixed, the certified window is very conservative, and no joint finite-flavor /
growing-site limit or record-formation theorem follows. Persistence is not
selection. It remains the strongest goal-facing analytical direction.

## 3. Specific corrections worth separating from the emergence program

### Recoil entropy

Local result: [RECOIL_SECTOR_ENTROPY_AUDIT.md](classicality-locality/RECOIL_SECTOR_ENTROPY_AUDIT.md).

In [Choudhury and Laurenzano](https://arxiv.org/html/2407.13336v3), the
emission-state ansatz retains recoil correlations, but the step preceding
Eq. (14) drops the conditional source-packet overlaps needed by the partial
trace. Fixed emitted-number sectors therefore need not be pure. Generally,

    S(rho_rad)=H(p_m)+sum_m p_m S(rho_rad|m).

The support counterexample remains valid with finite wavepackets and exact
conservation of total-charge distributions. A certain emitted count can have
nonzero radiation entropy. The source's Eqs. (16)-(17) require additional
assumptions not supplied by its stated finite preparation windows.

Retrospective verdict: plausible original correction to a specific published
calculation, potentially useful independently of our program. Recoil
entanglement and the block-entropy identity are standard. This is not a new
decoherence mechanism, a BFSS calculation, or a challenge to global unitarity.

### Coherence normalization

Local results: [normalization audit](classicality-locality/COHERENCE_KERNEL_NORMALIZATION_AUDIT.md)
and [realization/signature audit](classicality-locality/KERNEL_REALIZATION_AND_SIGNATURE.md).

The factorization used by [Patrascu](https://link.springer.com/article/10.1140/epjc/s10052-026-15724-x)
gives C_M(x,y)=S_M K(x,y). The scalar S_M cancels from the normalized
mixed-derivative metric in Eq. (47). Under those same assumptions,
nonzero differentiated off-diagonal coherence therefore does not imply
the metric change claimed in Theorem 2. The published equations, rather
than only an analogy or an abstract, were rechecked.

Retrospective verdict: strong specific correction candidate; elementary
normalization mathematics, not a new no-go against emergent geometry.
The accompanying regular-Hermitian-kernel signature restriction is Gram
positivity, and does not extend to all singular propagator constructions.

For both corrections, priority and wider scholarly significance remain
unsettled. Independent expert review should precede publication or an assertion
that the problem has not already been reported. Neither has been communicated
externally by this review.

## 4. Second-tier results that still have content

- [Collective relative-locality fluctuations](classicality-locality/RELATIVE_LOCALITY_FLUCTUATION_RESULT.md):
  a nonzero large-flavor collective parity fluctuation survives an ultralocal
  saddle, with an explicit regulated comparison. This is counterintuitive
  only if reduced-state mean-field convergence is mistaken for full-state
  convergence; the distinction is established Bogoliubov physics. The
  model-specific generator and error bound may still be useful. The proved
  large-flavor finite-time result is source-free, not a signalling theorem.
  Separate moving-source code certifies a tiny fixed-flavor source channel;
  it does not complete the large-flavor signalling claim.
- [Continuum stability](classicality-locality/RELATIVE_LOCALITY_CONTINUUM_GATE.md):
  an explicit finite-time Gaussian Hartree collapse, a protected low-total-
  excess-energy component, and an O(1)-cost collective soft mode are useful
  analytical diagnostics. Lee already acknowledges the unbounded spectrum;
  that fact itself is not our discovery. Conservation alone does not ensure
  regular continuum Hartree motion. No failure of full quantum unitarity is
  implied. The positive-square model is a different Hamiltonian and selects
  a product vacuum in its simplest case, not extended space.
- [CTM saddle freedom](classicality-locality/CTM_SADDLE_SELECTION_RESULT.md):
  the same circle-shaped Q admits a flat family of conjugate tensors,
  including a nonlocal deformation structure. Exact cutoff-2 nullity and
  the singular fluctuation comparison are useful applications. But canonical
  configuration data alone need not fix momenta, and CTM already has relevant
  nonlocality caveats. Gauge generators are not detector signals. Selection
  weights, physical clock and records were not constructed.
- [Induced-lattice](classicality-locality/INDUCED_LATTICE_MASS.md) and
  [balanced-spectrum](classicality-locality/BALANCED_LATTICE_RESPONSE.md) audits:
  the raw determinant has a shear restoring term; two spectral cancellations
  do not remove its refinement limit, and a further cancellation still
  leaves finite-regulator stability questions. Retain as a concrete
  subtraction/stability audit, not a new induced-gravity mechanism. The
  written target is [Xu, Theorem 27.1, Eqs. (143)-(147)](https://arxiv.org/html/2607.26672#S27.SS2),
  which moves from a subtracted derivative kernel to a no-mass-term claim.
- [Dressed graph transport](classicality-locality/DRESSED_GRAPH_TRANSPORT.md)
  and its [pulse-kernel limit](classicality-locality/CUTOFF_TRANSPORT_LIMIT.md):
  the exact defect reduction gives n*C_n -> x^4/[kappa^2(1-x^2)]>0,
  despite extensive conversion dressing. There is also a fixed-time
  one-defect pulse-kernel limit, not a full all-orders matter-channel
  theorem. The graph-specific sum rules and asymptotic may be technically
  distinct; survival of virtual transport is known. The interpretation as
  record-induced locality failed because a no-record model already gives
  the restricted-preparation suppression.
- [Frozen routing](paper_frozen_routing_witness/README.md): retain record
  contacts while changing routing, then test recovery with a residual
  propagation certificate. A possibly distinct experimental intervention,
  not new no-signalling or scrambling physics. It would be more useful on
  partially unknown dynamics than as a predictable test of a designed circuit.

## 5. Why the other major ends remain closed or secondary

| Branch | What survives | Why it is not presently a strong novelty candidate |
| --- | --- | --- |
| Original unified evaporator | Thermodynamic and information diagnostics in one finite unitary/isometric process | State count and emission architecture supplied; thermal/Page/reconstruction bridges have direct prior |
| Access latency and composable diary bounds | Clear necessary conditions and matched blind-process controls | Generic proof is LR/no-signalling or hybrid-channel continuity; application-level synthesis |
| Boundary/source participation certificate | Counterexamples to static exterior identification | Original raw source-Gram quantity is not invariant under compensating source/bath refactorization; not merely an unsolved proof |
| Strict memory-burden prototype | Capacity, radiation coupling and diary export are different properties | Bright/dark reduction is explicit prior; selected-channel audit is narrower than a verdict on the theory family |
| DSSYK clocks and observer access | Same one-read filter admits different sequential access processes | Instrument nonuniqueness and collective dephasing are known; a clock state does not select its instrument |
| Basic public-record graph controls and Zeno feedback | Perfect records do not select a sparse graph; monitoring changes rates | Measurement-induced kinetics is established; uniform monitoring supplies no geometric preference |
| Matrix Born-Oppenheimer valley | Record, backaction and response calculations with a common microscopic sector | Familiar adiabatic sensing/recoil; chosen background and receiver architecture remain input |
| Cold BMN source/probes | Detailed orbital, finite-size and derivative matching | Restores known cancellations and calibrates prepared geometry; physical record/geometry formation not shown |
| Fuzzy-sphere direct records | Native geometry-sensitive vertices and tested records in conditional regimes | Strongest leading record example maps to a harmonic chain; later phase signals have classical moment-matched controls |
| c=1 folds and exact gap bosons | Exact record bounds outside the vacuum cone in the chosen algebra | Exact bosonized Hamiltonian is already known to be nonlocal; later native audit finds the source nonlocal from the start |
| SYK thermometry | Candidate conditional response crossover | Connected-kernel/remainder and access gates unresolved; an unfinished asymptotic is not an established novel result |
| Horizon receivers, scattering and memory | Operational distinctions between decoherence, conditional correlations and detached readable records | Mostly prescribed geometry and known scattering/measurement mechanisms; selected readout blindness is not all-exterior privacy |
| Recent hidden-correlation activation | Exact Hartree harmonic-transfer calculation and fixed-marginal optimum | Its separable witness is implied by an existing covariance criterion; no new detection power |

Two further specific correction candidates should not be erased by the
general "known code theory" label. The
[central-record audit](classicality-locality/CENTRAL_RECORD_RECOVERY_GATE.md)
tests a missing complementary-recovery assumption in
[Girard, Cheng and Cao](https://arxiv.org/html/2606.06588v2), immediately
after Definition 2. The
[causal-record identity audit](classicality-locality/CAUSAL_RECORD_IDENTITY_GATE.md)
tests the literal positive-congruence identification in
[Anastopoulos and Savvidou, Eq. (43)](https://arxiv.org/html/2608.16694v1)
using an indefinite history representative. These are possible corrections
to precise claims, not discoveries of complementarity or noncausal classical
processes. They were not elevated above the main shortlist in this review.

Relevant primary checks include the effective thermal/Page/reconstruction
bridge of [Gyongyosi et al.](https://arxiv.org/html/2301.08362), the explicit
bright-mode reduction in [Dvali and Panchenko, Section 4.3](https://arxiv.org/html/1601.01329),
and exact-versus-low-energy lattice locality in
[Mandal and Mohan, Section 3.1](https://arxiv.org/html/2406.07629v2).
The activation containment is recorded explicitly in its
[gate note](classicality-locality/RELATIVE_LOCALITY_ACTIVATION_GATE.md).

## 6. Rejections to qualify, not silently inherit

The [generic-locality tombstone](notes/generic_locality_tombstone.md) calls
structured ensembles "rigged" too categorically. A physically justified
symmetry class or microscopic architecture is legitimate. What needs testing
is whether its assumptions already encode the spatial structure it purports
to explain. [Cotler, Penington and Ranard](https://arxiv.org/html/1702.06142)
distinguish generic-Hamiltonian spectral counting from restricted locality
classes, and explicitly leave approximate-locality questions open. Their
results are not a no-go against all state-sector or structured-family emergence.

Likewise, shared prepared geometry is enough for a conditional model but not
for a formation claim. It was reasonable to stop repeated sensing calculations;
it was not reasonable to translate "does not meet the main goal" into
"has no original standalone content." Conversely, noticing that record
quality and geometry can vary independently is not automatically a new law.

The strongest synthesis is a research constraint, not a priority claim:
public agreement, geometric reconstruction and causal response must be tested
separately under the same operational assumptions. Our most interesting
results show separations between these diagnostics; none yet explains why
physical dynamics would lock them together.

## 7. September 9 disposition (superseded)

For the original aspiration, prioritize an independent novelty/proof review of
the spin separation and the non-Gaussian uniform bound. The first bears directly
on what a classicality boundary means; the second establishes a limited form
of dynamical rigidity. Neither warrants an immediate broad simulator campaign.

For a useful standalone contribution, prioritize the recoil entropy correction,
then the coherence-normalization correction. Their claims can be stated and
checked without first solving the entire emergence problem.

Do not revive the activation witness, generic state-count threshold, or plain
Zeno selection as novel mechanisms. Do not rerun every closed model to produce
more examples. A new main-program step still needs a physically motivated
selection/protection question with a result that would change the assessment.

Verification during this review: 51 focused archival tests passed, covering
spin records/radial measure, recoil, coherence normalization and CTM saddles.
The separate tiny fixed-flavor source certificate was also reevaluated. These
checks support reproducibility, not novelty or every continuum claim. No broad
repository test run, code changes, or external dissemination was performed.

## 8. Close-out: 2026-09-11

The classicality-locality exploratory program is closed with its original
goal unmet. Subsequent work did not identify a new physical mechanism jointly
producing redundant classical records and spatial organization. The reason
to stop is the absence of a credible next lead, not a proof that the underlying
hypothesis is false. Earlier follow-up recommendations are no longer active.

### Subsequent results and qualifications

- The [bounded audit](classicality-locality/BOUNDED_AUDIT_ROUND_1_2026_09_10.md)
  retained four standalone candidates without establishing priority. The spin
  effect-rank separation concerns the full spin space, not the cat state's
  two-dimensional promised support; its compressed effect can approach rank
  one. The locality candidate is the size-uniform self-consistent response
  bound, not non-Gaussian locality generally. It proves neither appreciable
  transport nor universal near-freezing. The recoil correction survived a
  charitable reread. The normalization correction challenges a strict metric
  inequality, not the bare big-O bound, which also permits zero correction.
- The [positive-square gates](classicality-locality/PARALLEL_SELECTION_RIGIDITY_RESULT.md)
  stopped the tested homogeneous pair-onset route and established a limited
  finite-system virtual correction. A nonproduct low-band projection can
  falsely suggest interactions even for independent systems. These checks
  neither select spatial organization nor decide general rigidity.
- The [four constructive probes](classicality-locality/FRAMEWORK_PROBES_RESULT_2026_09_10.md)
  produced explicit same-interaction constraints but no new emergence
  mechanism. An exact classical posterior repairs the QND mean-field failure;
  thermal recording costs do not control all coherent interactions; collective
  host response does not itself select records or geometry; exact finite
  all-state public closure is too strong. None contains an emergent
  gravitational horizon or establishes a universal transition scale.

### Scope of the conclusion

Several negative tests address stronger claims than the original aspiration:
records alone forcing locality, or exact public closure for every state.
They do not refute a shared physical cause, emergent gravity, or conditional
emergence within motivated Hamiltonian families. A common cause need not
produce identical onset thresholds. Conversely, two effects occurring in
one Hamiltonian do not by themselves establish an explanatory dependency.

### Disposition and process lesson

Preserve the standalone results with their stated assumptions and unresolved
novelty and significance. They are parked candidates, not established
discoveries or instructions for another campaign. Bounded internal checks
are not external peer review. Prior test counts remain historical; this
close-out adds no calculation, fresh test run, or external dissemination.

The [June postmortem](paper_access_latency_classification/notes/postmortem_2026_06_20.md)
already warned against restarting synthesis under new terminology. Part of
that pattern recurred. Literature-first screening was not sufficient to
prevent technically tractable side questions from replacing progress toward
the goal. This is an allocation failure to record, not a newly discovered
physical obstruction or a reason to dismiss the surviving results.

There is no active next research task. Reopening would require a genuinely
different physical lead with a consequential test; finding such a lead is
not an outstanding assignment. The June postmortem remains unchanged, and
its old successor suggestions are historical, not revived by this closure.
