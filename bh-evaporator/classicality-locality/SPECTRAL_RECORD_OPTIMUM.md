# Exact Balanced Binary-Record Optimum

Status: exact application of established spectral rearrangement
and equilibration methods. The static construction has a close prior
counterpart in multi-target dynamic cooling, including Fourier equalization.
Do not present it as an original construction. Priority of the specific
fixed-evolution application remains unestablished.
This does not establish emergent geometry or a classical world.

## Physical Question

The original genericity aspiration asks whether a sufficiently large
quantum system inevitably admits public classical variables. An optimizer
could seemingly rescue this by choosing a favorable subsystem decomposition.
The entropy bound restricted that possibility but was not generally tight.
Here the balanced binary, qubit-reader version can be solved exactly.

Fix a density operator Omega with eigenvalues p_1 >= ... >= p_D. Allow all
identifications H = S tensor F_1 tensor ... tensor F_R tensor B, with S and
each F_j qubits, and spectator dimension m = D/2^(R+1). Also optimize the
binary projective source observable, requiring its two outcomes to have
probability 1/2 in Omega. Each reader uses its optimal binary POVM.

Let e_j be the probability that reader j guesses the source outcome
incorrectly. Define

    e_*(p,R) = inf_over_balanced_identifications max_j e_j.

This is a minimal information requirement for public records, not full
Darwinist objectivity, repeated-readout stability, or a fixed pointer.
The initial state need not be a source/environment product state.

## Exact Result

Form the descending list w_1,...,w_D by repeating k exactly

    g_k = 2 m binomial(R,k)

times, for k = R,R-1,...,0. Then

    e_*(p,R) = 1 - (1/R) sum_i p_i w_i.            (1)

The formula depends on the full spectrum, not merely its entropy.
Perfect records exist in this optimization iff rank(Omega) <= D/2^R.
For example, a pure state can be represented as a GHZ state, but this says
nothing about maintaining those records under a fixed physical evolution.

### Upper Bound on Achievable Success

For balanced priors the Helstrom difference on a qubit is traceless.
Its optimal readout can always be chosen as two rank-one projectors,
including the zero-difference case. Denote them Q_0j,Q_1j and the source
projectors P_0,P_1. The sum of success probabilities is Tr(Omega W), where

    W = sum_j (P_0 tensor Q_0j + P_1 tensor Q_1j),

with identities on unmentioned factors. All terms commute. W counts the
number of readers whose computational bit agrees with the source, and
has the multiplicities g_k above, independent of the individual bases.
Spectral rearrangement gives Tr(Omega W) <= sum_i p_i w_i. Since the worst
reader's success cannot exceed the average, this proves the lower bound
on e_* in (1). Arbitrary qubit POVMs do not evade the Helstrom argument.

### Attainment for Every Reader, Not Just on Average

Assign descending p_i to descending W eigenspaces. Within each degenerate
score-k eigenspace, use a complex Fourier basis as Omega's eigenvectors.
Every computational-basis diagonal entry in that layer is then the mean
of its assigned eigenvalues, while the spectrum remains exactly p.

Each layer is invariant under simultaneous source/reader bit flip and
under reader permutations. Its uniform diagonal therefore gives balanced
source outcomes and equal success k/R for every reader. Flipping just one
reader at fixed source changes the score, so no conditional single-reader
off-diagonal entries survive. Computational readout is consequently
Helstrom-optimal. Every reader attains (1) simultaneously.

This is one unitary frame, not a random mixture of frames. Replacing the
state by a classical averaged diagonal would generally change its spectrum
and would not prove attainment on the specified unitary orbit.

## Application to a Fixed Unitary Evolution

Now fix a nondegenerate Hamiltonian and one initial pure state with energy
probabilities p. Its diagonal ensemble has spectrum p. A global frame for
Omega is interpreted as a subsystem identification for the SAME H/state,
not as a physical operation that changes p or the Hamiltonian.

Assume distinct global nonzero ordered gaps. Let P = sum_i p_i^2. Define
e_dyn as the infimum, over fixed identifications and source measurements
balanced in Omega, of max_j mean_t e_j(t). Decoding measurements may depend
on time; source measurement and factors may not. Then

    max(0, e_*(p,R) - 2 sqrt(P)) <= e_dyn <= e_*(p,R). (2)

For the lower bound, source plus any qubit reader has dimension four, so
the standard mean trace-distance equilibration bound is 2 sqrt(P).
Source pinching contracts distance and optimal guessing is Lipschitz.
Thus e_j(Omega) <= mean_t e_j(t)+2 sqrt(P), uniformly over frames.

For the upper bound, use the attaining frame above and its FIXED
computational readout. Success is linear in the instantaneous density
operator, so its infinite-time mean is exactly its value in Omega.
Time-dependent optimal decoding can only improve on this fixed readout.
This works for arbitrary initial energy phases.

Equation (2) uses infinite-time means, not a finite relaxation time or
uniform-in-time statement. Near-resonant spectra can postpone equilibration
arbitrarily. The qubit restriction is essential in this derivation; do
not extend the dynamical conclusion to arbitrarily large fragments.

## Dimensionless Haar Benchmark

For a Haar initial state, p is a normalized vector of independent
exponential variables. Define the binomial tail fractions

    tau_j = 2^(-R) sum_(k=j)^R binomial(R,k),  j=1,...,R.

The large-D top-tau spectral weight tends to f(tau)=tau(1-ln tau): integrate
x exp(-x) from -ln tau to infinity and normalize by the exponential mean.
The empirical distribution and its first moment converge, yielding
convergence in probability of the ordered spectral sums. Hence for fixed R,

    e_*(p,R) --> 1 - (1/R) sum_j tau_j(1-ln tau_j). (3)

Also P is of order 2/D, so the optimized dynamical quantity in (2) has the
same limit for any sequence of NRC Hamiltonians, taking the long-time
average at each D before the large-D limit.

| Number of qubit readers R | Limiting optimized error |
| --- | --- |
| 1 | 0.153426410 |
| 2 | 0.218832428 |
| 3 | 0.258885416 |
| 4 | 0.286280492 |
| 8 | 0.344227612 |
| 16 | 0.388434776 |

For one reader the answer is (1-ln 2)/2. For two it is
1/2 + [ (1/4)ln(1/4)+(3/4)ln(3/4) ]/2.
These are exact ensemble benchmarks, NOT Planck-scale constants or
thresholds at which a classical world appears. Growing D alone does not
make even these optimized records arbitrarily reliable.

An exact finite-D mean follows from the known ordered-simplex expectation
E[p_i]=(H_D-H_(i-1))/D. With K_j=D tau_j,

    E[e_*] = 1 - (1/R) sum_j (K_j/D)(1+H_D-H_(K_j)). (4)

For R=2 the mean is 0.219806235 at D=256, 0.218893452 at D=4096, and
0.218836242 at D=65536. The result JSON also includes explicit finite
attaining states, their spectra, balanced priors and individual errors.

## Novelty Boundary

[Jevtic, Jennings and Rudolph, 1110.2371v4](https://arxiv.org/html/1110.2371)
already optimize correlations on unitary orbits. Their main-text objective
is bipartite mutual information, not the worst binary decoding error
across R readers. The full main text was read for this comparison. Our
spectral optimization viewpoint itself is therefore not original.

[Allahverdyan, Balian and Nieuwenhuizen, cond-mat/0401574](https://arxiv.org/html/cond-mat/0401574)
provide the established work-extraction/passive-rearrangement context.
Optimizing a linear witness over a unitary orbit is standard. W here is a
record-success witness, not the physical Hamiltonian, so (1) should not be
advertised as physical work extraction or a new majorization theorem.

The ordered-simplex harmonic formula is also standard; an explicit
statement appears in [the authors' simplex/voting poster](https://chaos.if.uj.edu.pl/~karol/pdf2/poster_simplex19b.pdf).
No novelty is assigned to (4). The exponential-tail derivation of (3)
is elementary order statistics.

### Audit Outcome: The Cooling Connection Is Much Closer

[Reda, Sacchi, Macchiavello and Guarnieri, 2607.23641v1](https://arxiv.org/html/2607.23641v1)
already give passive sorting followed by fixed-Hamming-weight Fourier
equalization to attain identical optimal qubit populations. Sections II-III,
including Theorem 1 and its proof, were read. Their initial spectrum is
thermal-product, but the equalization proof does not need that restriction.
The later arithmetic and work-cost results were not audited here.

Independent comparison: let C be source-controlled X on every reader.
It sends bits (s,f_1,...,f_R) to (s,f_1 XOR s,...,f_R XOR s), so

    C (R I-W) C^dagger = sum_j |1><1|_(F_j) = K_R.

The disagreement witness is therefore exactly a target excitation operator
in another global frame. The source is part of the cooling spectator.
Our extra balanced-source condition can be attained by coherent averaging
over the source as well as the reader score degeneracies. It does not
introduce a different optimization principle. Allowing arbitrary spectra
is useful here but not a persuasive claim of a new static mechanism.

Consequently, withdraw symmetric attainment as an originality candidate.
The dynamical sandwich and Haar benchmarks remain useful derived applications;
their precise appearance elsewhere is unestablished. Combining familiar
results for our question is not evidence of a new common-emergence mechanism.
The cooling equivalence is a mathematical change of frame: K_R is NOT the
physical Hamiltonian of the fixed-evolution problem, and no cooling stroke
was performed in that problem.

## Verification and Next Decision

Nine tests check the attaining frame, unitarity and spectrum preservation,
balanced priors, simultaneous Helstrom saturation, random balanced-frame
controls, independent witness multiplicities, limiting/rank cases, known
one/two-reader constants, finite-D Monte Carlo means and a directly
integrated fixed-readout unitary period. An explicit controlled-bit-flip
test verifies the cooling equivalence, including non-power-of-two spectators.
The integer power-of-two energy
fixture is an exact quadrature control, not a physical large-D model.

Next audit the exact objective against nearest prior art and then ask
which additional physically justified constraints change its applicability.
Do not interpret attainment as formation, stable histories or locality.
The modular-horizon route remains at the literature stage; this result
does not substitute for the common-emergence objective.
