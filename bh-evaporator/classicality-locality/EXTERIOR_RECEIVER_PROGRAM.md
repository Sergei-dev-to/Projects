# C1: physical exterior receivers, with a matched material control

Status: primary-source feasibility review and acceptance criteria. The
retarded bulk receiver calculation has NOT yet been performed.

C2 update: [a unitary response-channel control](RECEIVER_RESPONSE_BOUND.md)
now distinguishes static response from absorption-matched decoherence and
gives an all-linear-protocol meter bound. It includes detector backaction,
but is not yet the required bulk electromagnetic embedding.

## What the literature already decides

[Danielson and Satishchandran, section II.3](https://arxiv.org/html/2512.20754v1)
derive monotonic unrecoverable decoherence for the entire exterior using
nested accessible algebras and recovery optimization. This is not a
monotonicity theorem for a chosen subsystem's unoptimized coherence, nor
a redundant-record theorem. The argument uses a causal-access restriction;
an initially similar material environment need not share it indefinitely.

[Danielson, Satishchandran and Wald, section V.D](https://arxiv.org/html/2407.02567v2)
show how low-frequency material multipole fluctuations can reproduce
source decoherence. This matches a source-local observable. It does not
by itself match all source-to-receiver response functions and all receiver
cross correlations. Conversely, one must not claim a horizon distinction
after matching only a temperature or a single decoherence rate.

The cited HTML pages were inspected on 2026-09-06. The first page presents
an August 2026 manuscript date despite its v1 URL; version labels alone
should not be used to infer that its text is unchanged since December 2025.

## Six acceptance criteria before implementation

1. Hypothesis: the long-holding horizon decoherence mechanism produces
   separately readable, persistent exterior detector records, with a
   quantitative feature not reproduced by a comparable material environment.
   Failure of separate readability or successful material matching counts
   against this horizon-specific claim, not against all common-emergence ideas.
2. Geometry: supplied stationary background and worldtubes. No causal or
   spatial organization is derived in this step; it tests the original
   motivating analogy rather than satisfying the whole program.
3. Public observables: final pointer observables in separate finite
   timelike receiver regions, read after the source branches recombine.
   Pre-recombination Coulomb distinguishability is insufficient.
4. Coupling: gauge-invariant field-strength coupling, equivalently a compact
   conserved test current. Signal comes from the retarded field of a
   specified conserved source history. Pointer noise, switching, aperture,
   bandwidth, coupling strength, and additional source disturbance are explicit.
5. Closest derivations: the two papers above and HORIZON_RECORDS.md. The
   proposed difference is finite bulk receivers with their full joint
   covariance and a resource-matched material control, not arbitrary
   partitions of freely assigned horizon radiation.
6. False-positive control: match all relevant Gaussian response/noise
   kernels over the actual source and receiver supports. If the joint
   detector channel then agrees, no receiver statistic distinguishes them
   within that model. A horizon claim requires an unmatched physical kernel,
   not relabeling the same Gaussian process.

## Minimal operational formulation

For a compact conserved source difference delta j and test currents j_i,
the prescribed-source, weak-receiver limit has signal and covariance

    delta mu_i = integral j_i G_ret delta j,
    V_ij = (1/2) <{A(j_i), A(j_j)}>_connected + pointer noise.

The gauge-invariant smearings are essential. If supports are not mutually
spacelike, raw field smearings need not commute. Do not apply a classical
multivariate Gaussian discrimination formula without an actual detector
channel whose final pointer observables commute. Their correlations and
field-mediated backreaction must then be included.

Matching only V_source,source fixes neither delta mu_i nor V_ij. Matching
the full retarded and noise kernels, receiver initial states, and linear
couplings fixes the Gaussian detector experiment. This follows from the
Gaussian influence functional; it is not claimed as a new equivalence theorem.

## Next executable gate

Read Biggs/Maldacena's explicit material model and determine what it
matches spatially as well as spectrally. Choose between a Schwarzschild
far-zone multipole expansion and the existing Rindler setup based on which
permits a controlled matched model. Do not switch to a scalar source merely
to simplify numerics without auditing its different infrared behavior.

Then derive the minimal two-receiver linear detector channel, including
finite switching and final readout. First test whether the retained
low-frequency multipole data already enforce indistinguishability. If so,
identify the first physically allowed unmatched contribution before any
parameter scan. If no meaningful unmatched contribution is accessible,
record that obstruction and reconsider the mechanism search.
