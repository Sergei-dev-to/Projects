# I1: can the scattering records be physically read?

2026-09-06. Status: readout obstruction and effective-contact benchmark;
no localized gravitational apparatus or new common-emergence mechanism.

The previous turn was progress: SCATTERING_RECORD_BOUNDS.md gives verified
normalizable states with an abstract charge-preserving POVM and a candidate
rest-mass resource bound. That does NOT supply the dynamics of the POVM.
The current calculation tests that same candidate, not a replacement model
of spacetime emergence. Originality remains unestablished.

## The free-seed model cannot relay its phase record

Let C be the carrier and A a fresh memory, initially uncorrelated with C.
Every allowed follow-up interaction that preserves each carrier momentum
has the form V=integral |p><p|_C tensor V_p. Then

    rho_A,out = integral rho_C(p,p) V_p rho_A,in V_p^dagger.

The two conditional carrier states produced in I0 have identical momentum
probabilities. Hence the memory outputs are identical. This holds for
arbitrary memory dynamics inside each V_p, not merely a diagonal memory
Hamiltonian, and for repeated such interactions. A memory that directly
meets the original source is a different channel and is not covered.

This is a standard controlled-unitary fact, NOT a new no-go for gravity.
The test code verifies it against the full joint density matrix. A
Hadamard positive control shows that a noncommuting carrier operation can
remove this obstruction; that gate is not claimed as a physical detector.

## A bounded physical readout candidate

Ask whether the simplest local three-particle interaction can convert
phase information into momentum populations. This keeps the existing
three-particle observer fragments; it does not install a new record graph.
The readout interaction is matter dynamics and must not be confused with
the gravitational imprinting interaction.

[Daza, Drut, Lin and Ordonez 1808.07011](https://arxiv.org/html/1808.07011),
sections II-IV, derive the exact nonrelativistic three-body contact
amplitude in one spatial dimension. Relative motion maps to a two-
dimensional point interaction. Its on-shell amplitude is independent of
the incoming/outgoing internal angle, and its energy dependence is fixed
by a renormalized bound-state scale. These are prior results.

Thus, on an energy shell, its scattering operator is

    S_c = I + (exp(i chi)-1) |v><v|,   v(phi)=1/sqrt(2*pi).

Only the uniform angular channel scatters. Chi is the known contact phase;
allowing ALL chi below gives an optimistic bound, including resonance.
The remaining angular channels are unchanged.

This is exact for the cited NONRELATIVISTIC contact theory. The existing
JT fragments have small internal kinetic energy (E_COM/m-3=.01), making
this a relevant effective readout benchmark. A crossing-symmetric
relativistic seed with its error-controlled contact limit has NOT been
constructed. Multiplying this NR S-matrix by the JT dressing is not, by
itself, proof of such a relativistic theory.

## A phase-independent readout bound

Let P project onto the union Omega of the two incident angular windows.
Both conditional states are supported in Omega and have the same momentum
diagonal. Set F=<v|P|v>; for windows of half-width w, F=2*w/pi.
For u=exp(i chi)-1 and any pure incident psi,

    S_c psi = psi + u v <v|psi>,
    |<v|psi>| <= sqrt(F),
    sum_{Omega} |v(phi) psi(phi)| <= sqrt(F).

Expanding the outgoing probabilities gives a total-variation change from
the incoming probabilities of at most (|u|+|u|^2/2)*F. Convexity extends
this to mixed states. The triangle inequality then gives

    D_momentum(out,0;out,1) <= (2|u|+|u|^2)*F <= 8*F.

This is an upper bound for ALL incident phase profiles, all chi, and all
coarse grainings of the outgoing momentum measurement. It is loose, but
does not rely on our phase optimization finding a maximum.

At w=.001, D<=.00509296, so equal-prior readout error is at least .497454.
The I0 abstract POVM gave errors below .003. The two statements concern
different permitted readouts and are consistent. Good abstract records do
not automatically imply a good local-contact reader.

For two ideal opposite-phase uniform windows one can calculate exactly,
at chi=pi and zero preparation phase,

    D_momentum = 8*w/pi * (1-2*w/pi).

For general preparation phase beta, set

    a=|u|^2*(w/pi)*(1-2*w/pi)*cos(beta),
    b=2*(w/pi)*sin(chi)*sin(beta).

The exact three-region answer is |a|+max(|a|,|b|). Direct unitary evolution
verifies it. The third region is the complement of the incident windows;
omitting that scattering channel would violate normalization.

## Relation to the full dressing

The known relativistic dressing has form U_out S_seed U_in, not an
arbitrary sequential composition of a full gravitational S and a seed
readout. Its U factors are momentum diagonal. An outgoing momentum
measurement is insensitive to U_out, while U_in preserves support and
momentum probabilities. Therefore the SUPPORT BOUND above applies to
this composition whenever the chosen seed really has the stated active
channel structure. It does not require assigning the two U factors to
separate physical instants. The bound is independent of their phases.

The numerical table in scattering_readout_results.json applies the NR
contact reader to the already computed I0 carrier states, allowing a
source-INDEPENDENT diagonal preparation calibration. It gives population
distances (.0025274,.0025416,.0025436), or errors about .49873.
These are optimistic POST-IMPRINT BENCHMARKS, not numerical predictions
for a fully constructed U_out S_seed U_in apparatus. The uniform-angle
NR contact approximation is also not an error-certified relativistic
measurement. The rigorous general support bound is the main result.

## More interacting modes: a spectral concentration problem

The obstruction is not specific to one contact phase. Suppose a unitary
acts nontrivially only on a mode subspace Q:

    V=I+Q A Q,   ||A||<=2,   eta=||P Q||^2.

For psi=P psi, ||Q psi||<=sqrt(eta),
||P(V-I)psi||<=2*eta and ||(V-I)psi||^2<=4*eta.
The same probability expansion gives

    D_momentum <= min(1,8*eta).

If ||S_physical-V||<=epsilon, data processing and the triangle inequality
give D_momentum<=min(1,8*eta+2*epsilon). No small physical epsilon has yet
been established for a relativistic seed.

For angular modes n=-L,...,L, eta is the largest eigenvalue of the exact
concentration matrix

    C_mn = w/pi * sinc((m-n)*w/pi) * sum_c exp(i*(m-n)*c),

where c runs over the window centers and sinc(x)=sin(pi*x)/(pi*x).
Its trace is (2L+1)*F, hence eta<=min(1,(2L+1)*F). Direct angular
quadrature independently verifies the matrix and its eigenvalue bounds.
This is the familiar support/bandwidth concentration problem, connected
to the [Slepian-Pollak work](https://doi.org/10.1002/j.1538-7305.1961.tb03976.x),
not a new uncertainty principle. The primary abstract and source lead
were checked; a full priority review of this particular application is
still outstanding. No match in a keyword search proves originality.

The dimensionless mode-support product is apparatus- and preparation-
dependent. It must NOT be advertised as a universal number of states at
which spacetime or classicality appears.

## A coherent reference is not automatically outside the dressing

The no-transfer lemma does not prohibit exchange scattering. A partial
SWAP can read phase coherence relative to a prepared coherent reference.
This is established territory: [Popescu et al. 1804.03730](https://arxiv.org/html/1804.03730),
section 3 and 3.1, construct approximate arbitrary unitaries from reference
copies and partial SWAPs while preserving extensive charges. The theorem
is finite-dimensional and does not by itself supply our continuum
scattering apparatus. [Zhang 1111.3940](https://arxiv.org/html/1111.3940),
section 2, gives exchange gates in factorized delta-interaction scattering.
Its spin gates are not a construction of an exchange of our three-particle
internal wavepackets. Both sections were read, not just the abstracts.

There is an additional consistency condition for the present application.
Include the source, carrier AND all quantum reference particles in one
asymptotic scattering experiment. The exact flat-JT construction is

    S_grav = U S_seed U,

with U diagonal in the unordered multiset of on-shell momenta; it is
independent of an assignment of otherwise identical particles to carrier
and reference. This follows from the rapidity ordering in
[1706.06604, section 2.1, equation (2.17)](https://arxiv.org/html/1706.06604).
If the seed preserves that multiset (including its mass/energy labels),
then [S_seed,U]=0. For every incoming density operator, including coherent
references, and every outgoing measurement E commuting with U,

    tr(E S_grav rho S_grav^dagger)
      = tr(E S_seed rho S_seed^dagger).

Thus gravitational dressing produces NO INCREMENTAL outgoing momentum
signal in this fully included, nondiffractive experiment. The seed can
still process existing phases and internal information; integrability
does not forbid computation or phase readout in general. The claim concerns
the gravity-dependent difference at FIXED incoming preparation and fixed
specified asymptotic measurement. It also covers internal measurements
within a momentum block when those commute with the scalar dressing.

The test uses the actual I0 JT phase on source/carrier/reference logical
configurations and verifies invariance under exchange of identical carrier
and reference triples. The partial-SWAP seed in this test is an algebraic
control, NOT a derived physical multi-particle interaction. A separate
logical example gives an apparent population distance .5 if reference
gravity is omitted, and zero when the symmetric source-reference phase is
included. This demonstrates a potential modeling error, not an exact
prediction for a localized detector.

The same argument gives a useful quantitative diagnostic. For any unitary
seed, diagonal U and outgoing momentum measurement,

    D_TV(p_grav(rho), p_seed(rho)) <= min(1, ||[S_seed,U]||).

Indeed compare U S_seed U with U^2 S_seed, which has the same measured
populations as S_seed. Their operator-norm distance is ||[S_seed,U]||;
pure-state trace distance and convexity yield the inequality. If S_seed
is within operator norm delta of a commuting unitary, the bound is 2*delta.
For two conditional inputs the change of their population distinguishability
is at most twice the single-input bound. These are standard norm estimates
applied here, not a novel theorem about gravitational emergence.

Priority check: [1205.6805, section 5](https://arxiv.org/html/1205.6805)
already explains why its diagonal S-matrix has no ordinary collision
probability observables, introduces interferometric access to the phase,
and explicitly compares the external apparatus assumption to the
classical/quantum separation in the Copenhagen interpretation. Its later
Gaussian packet calculation gives delay, broadening and entanglement.
The present reference-inclusive cancellation is a direct extension/control
of that known structure, NOT an original discovery of a Heisenberg-cut
analogy. This section was reread before selecting a position readout.

What is NOT covered: position/arrival-time measurements that fail to commute
with U; a finite-time apparatus not represented by this asymptotic S-matrix;
a non-diffractive assumption violated by the actual seed; or preparations
whose physical definition changes with the gravity coupling. A staged
reader may be possible, but cannot be justified by combining a precomputed
carrier state with an undressed external reference and ignoring how that
reference is introduced. Proving that matching is the remaining task.

## Consequence for the program

The exact free-seed construction has physically meaningful scattering
phases and high-distinguishability asymptotic states, but does not contain
its own reader. The simplest effective local reader is demonstrably
inefficient for the narrow states used to claim good records. This changes
the next task: derive the matter readout's interacting modes and their
coupling to the same gravitational response, rather than refine ideal
Helstrom errors. Arbitrary Hadamards, projectors, phase compensators or
angular-mode cutoffs cannot be inserted as if derived from the Hamiltonian.

The coherent-reference audit adds a second constraint: a fully included
momentum-preserving exchange reader does not provide a gravity-dependent
population signal. The bounded next choice is now between an explicitly
diffractive matter readout and a relational position/time readout, with the
whole apparatus included. Merely adding reference copies to the logical
model is insufficient. Before further numerical sweeps, require a seed
Hamiltonian and an observable that evade the actual cancellation assumptions.

No horizon, common classicality/spacetime transition, emergent G, or
universal classicality rigidity has been established. The residual-kernel
rest-mass bound remains a possible quantitative application requiring
priority review, not evidence that the original aspiration is achieved.

Verification checkpoint: fourteen focused tests pass; complete suite
319 tests in 30.155 seconds. No running verification sessions remain.

Subsequent follow-through: SCATTERING_SHAPE_RECORDS.md defines an intrinsic
relative-trajectory observable; SCATTERING_PARITY_RECORDS.md then uses a
parity-related packet pair to cancel self phases exactly and obtain three
good intrinsic parity records. These observables are not momentum diagonal,
so neither result contradicts the reader bounds here. Localized apparatus
access remains unimplemented. Latest full suite: 332 in 29.641s.
