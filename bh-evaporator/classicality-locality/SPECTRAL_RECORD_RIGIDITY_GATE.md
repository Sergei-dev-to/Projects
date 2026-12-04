# Fixed-State Records Versus Subsystem Ambiguity

Date: 2026-09-06. Status: verified diagnostic using known equilibration and
entropy tools. No priority-cleared originality or common-emergence result.

## Question and Decision

Can redundant records select subsystems when stable pointer states alone do
not? Keep the physical Hamiltonian and initial state fixed, vary the
subsystem algebras, and require operationally readable information. Do not
assume a spatial interaction graph or optimize the initial state as well.

The answer obtained here is a restriction, not a selection mechanism:

- For a flat spectral state and nonresonant spectrum, small fragments cannot
  sustain much outcome information at late times in ANY fixed admissible
  factorization. Source decoherence still occurs.
- The conclusion is not stable as a statement about finite observation
  times: arbitrarily weak spectral perturbations can change the infinite
  average without appreciably changing a long finite record interval.
- Minimum scrambling and maximum record distinguishability are different
  criteria, with different optimizers in the explicit fixed-state class.
- Dropping flatness gives an entropy budget for equilibrium records,
  uniform over subsystem choices. This is an application of elementary
  entropy accounting, not a claimed new law of record capacity.

None of these implications produces locality, a causal metric, a horizon,
gravity, G, or a universal state-count transition.

## Literature Boundary

[Adil et al., v4](https://arxiv.org/html/2403.10895v4) distinguish fixed-state
and state-optimized searches; their block-diagonal construction supports
stationary pointer states. Their scope is bipartite and their stated future
directions include multipartite redundancy. Merely adding a Darwinism cost
to that search is therefore not a novel proposal.

[Cotler, Penington and Ranard](https://arxiv.org/html/1702.06142v2) investigate
local factorizations when such descriptions exist, with conditional
uniqueness results and numerical examples. They do not establish that a
generic unrestricted Hamiltonian has spatial locality. This is a different
requirement from admitting stationary pointer sectors.

[Short and Farrelly](https://arxiv.org/html/1110.5759) supply the equilibration
bounds and finite-time energy-gap Gram-matrix method used below. The
method, including its sensitivity to gap clusters, is established work.

[Andreadakis, Dallas and Zanardi](https://arxiv.org/html/2312.13386),
Proposition 2, give product eigenstates as minimizers of nonresonant
long-time algebraic scrambling. Our record criterion below is not their
criterion. Comparing the two is not a refutation of their theorem.

[Engineer et al.](https://arxiv.org/html/2403.18016) study outcome decoding in
equilibrating measurement models, with a conditional, fragment-factorized
broadcasting Hamiltonian. Conditional equilibrium states there need not
be maximally mixed. Their setup is not the flat-state unrestricted-spectrum
class tested here.

[Zwolak, Quan and Zurek](https://arxiv.org/html/0911.4307) already connect
fragment record capacity to entropy increase in nonideal environments.
Thus neither purity as a resource nor entropy-limited redundancy is a new
idea. The specific fixed-state, variable-factorization implications below
have not yet passed a sufficient priority audit.

## 1. What Is Fixed and What Is Varied?

Let the total Hilbert dimension be 2M. Fix a nondegenerate Hamiltonian and
a pure initial state. First impose flat energy probabilities 1/(2M), with
arbitrary fixed phases. Assume all nonzero ordered energy gaps are distinct
(NRC). Set hbar = 1; this is a units convention, not its emergence.

A candidate stationary binary pointer is a pair of spectral projectors
P_0,P_1 of rank M. A candidate factorization identifies their ranges with
|s> tensor H_E. The environment may then be factorized arbitrarily into
F tensor R, of dimensions d and m, with M = dm. All these identifications
are fixed in time; the supremum cannot be moved inside a time average.

In the candidate coordinates the normalized conditional environment states
are

    |psi_s(t)> = M^(-1/2) sum_k exp(-i E_sk t) |v_sk>.

Each V_s, with columns v_sk, is unitary. Changing coordinates changes the
represented Hamiltonian and state together, not the physical pair. An
arbitrary V_s need not make the initial state a source/environment product.
The bound covers this larger class, and its saturation examples below
also obey a common product ready-state condition.

Define the optimal, equal-prior fragment distinguishability

    D_F(t) = (1/2) ||rho_F,0(t) - rho_F,1(t)||_1.

An optimal observer's success is (1+D_F)/2. This is outcome information,
not merely a diagonal reduced source density matrix. Allowing an optimal
measurement at each time makes the obstruction stronger, but presumes a
time reference when interpreting positive values as readable records.

## 2. Exact Long-Time Formula

Write X_s,kl = Tr_R |v_sk><v_sl| and
Q_s,k = Tr[(Tr_R |v_sk><v_sk|)^2]. Completeness gives

    average rho_F,s = I_F/d,
    sum_kl ||X_s,kl||_2^2 = d M.

Distinct nonzero gaps eliminate all unmatched oscillatory products. Hence

    average Tr(rho_F,s^2) = 1/d + d/M - sum_k Q_s,k/M^2,
    average Tr(rho_F,0 rho_F,1) = 1/d,

and therefore

    average ||rho_F,0-rho_F,1||_2^2
      = 2d/M - (sum_k Q_0,k + sum_k Q_1,k)/M^2.

Using ||X||_1^2 <= d ||X||_2^2 and Q_s,k >= 1/min(d,m) yields

    average D_F^2 <= d [d - 1/min(d,m)]/(2M).

For a qubit F, the trace-norm inequality is an equality because the
Hermitian difference is traceless and two-dimensional. For M >= 4:

    average D_F^2 = 2/M - (sum Q_0 + sum Q_1)/(2M^2)
                 <= 3/(2M).

This holds uniformly over spectral partitions and environment
factorizations. The fraction of times at which D_F >= D_star is at most
3/(2 M D_star^2). It is not a bound on the duration of an exceptional
interval or on the average of an adaptively redefined fragment.

Meanwhile L(t) = <psi_1(t)|psi_0(t)> obeys

    average |L|^2 = 1/M,
    average source purity = (1+1/M)/2.

Thus strong source decoherence and almost no small-fragment outcome
information can coexist, even after optimizing the factorization.

## 3. Attainability and Competing Criteria

For M = 2^n, choose V_0 = V_1 = H_tensor, the n-qubit Hadamard matrix.
The eigenvectors are product states, giving average D_j^2 = 1/M.

Alternatively choose V_0 = V_1 = CZ_graph H_tensor, where the graph has no
isolated vertices. Every eigenvector has maximally mixed one-qubit
reductions. Every fragment simultaneously attains average D_j^2 = 3/(2M).
Both bases map the uniform coefficient vector to |0...0>, so both have the
same common product ready state. The graph here only constructs a basis;
generic eigenvalues in that basis imply a generally many-body Hamiltonian,
not interactions along the graph.

For a two-qubit conditional environment, direct calculation gives:

| Eigenbasis | Mean record D_F^2 | Mean bipartite OTOC |
| --- | ---: | ---: |
| Product | 1/4 | 1/4 |
| Graph | 3/8 | 9/16 |

The OTOC is the Haar-averaged squared commutator divided by twice the
environment dimension, equivalently the unitary's operator linear entropy.
The product basis minimizes this scrambling quantity; it does not maximize
the outcome distinguishability. Here the compared scrambling is within
each conditional environment, not a source-inclusive unconditional OTOC.

These are different objective functions. Neither row is a robust public
classical realm: the optimized record quantity still vanishes with M.
Maximizing a small residual signal should not be mistaken for selecting a
classical world.

## 4. Finite-Time Countercontrol

Expand delta_F(t) = sum_gamma C_gamma exp(-i G_gamma t), using within-sector
nonzero gaps and coefficients C_(s,k,l) = (-1)^s X_s,kl/M. The zero-frequency
term vanishes. Define

    K_gamma,delta(T) = exp(i (G_gamma-G_delta) T/2)
                       sinc((G_gamma-G_delta) T/2).

Here sinc(x) = sin(x)/x. The exact finite-time squared Hilbert-Schmidt norm
is the coefficient quadratic form with K. Its upper bound is ||K|| times
the sum of coefficient norms. A full-global-gap Gram matrix bounds every
spectral partition because each within-sector Gram matrix is a principal
submatrix. Its maximum absolute row sum is an upper bound on ||K||.
Floating-point evaluations are numerical checks, not interval certificates.

An explicit repeated-gap control is

    H_s = c_s I + sum_j a_sj X_j,   ready = |0...0>,
    D_j(t)^2 = sin^2((a_0j-a_1j)t).

All energies can be distinct while spectator gaps repeat. This has mean
D_j^2 = 1/2 when the corresponding coupling difference is nonzero,
independently of environment size. NRC does not apply.

Perturb the eigenvalues generically by an operator of norm epsilon. NRC
then holds, but Duhamel's bound gives

    |D_j,perturbed(t)-D_j,original(t)| <= 2 epsilon |t|.

For the implemented M=4 example, T=100 and epsilon=1e-5:

    original finite mean D^2  = 0.5021832432,
    perturbed finite mean D^2 = 0.5021828635,
    perturbed infinite mean   = 0.25.

The uniform finite-time bound is correctly vacuous (1) in this example.
There is no claim of a universal equilibration timescale. The powers-of-two
integer spectrum used for exact periodic numerical integration is a test
fixture with rapidly growing bandwidth, not a physical scaling family.

## 5. Removing the Flat-State Assumption

Let p_n be arbitrary fixed energy probabilities, Omega the diagonal
ensemble, and q_s the weights of a chosen equal-rank stationary pointer.
In that factorization

    Omega = sum_s q_s |s><s| tensor omega_s,
    H(p) = H(q) + sum_s q_s S(omega_s).

Use base-two entropies. For disjoint environment fragments F_j, their
outcome Holevo informations chi_j satisfy

    sum_j chi_j
      <= log2 M - sum_s q_s S(omega_s)
       = [log2(2M)-H(p)] - [1-H(q)]
      <= Delta_global := log2(2M)-H(p).

Proof: chi_j = S(omega_Fj)-sum_s q_s S(omega_s,Fj). Bound the first entropy
by log2 dim(F_j), then use conditional-state entropy subadditivity. Any
unobserved remainder is bounded by its log dimension. No spatial layout,
conditional independence, or orthogonal conditional supports are assumed.
The right-hand side depends only on the fixed spectral probabilities and,
for the stronger middle expression, the pointer outcome weights.

If R fragments decode the binary source with equilibrium error <= e,
Holevo and binary Fano bounds give

    R [H(q)-h2(e)] <= Delta_global,

whenever the bracket is positive. For balanced outcomes and one-percent
error, each record consumes at least 1-h2(.01) = 0.9192 bits of this budget.
Bias must not be hidden by counting successful constant guesses as records.

A static ensemble of R conditionally independent binary symmetric-channel
records saturates the stronger conditional budget. This only proves
sharpness of the entropy inequality for cq states. It does NOT construct
measurement dynamics from a common ready state; exact disjoint equilibrium
supports would in fact conflict with such a ready state in stationary
conditional unitary evolution.

For a Haar-random initial pure state relative to a fixed nondegenerate H,
p is Dirichlet(1,...,1). Integrating the beta marginal of one p_n gives

    E H(p) = (H_D-1)/ln 2,   D=2M,
    E Delta_global = log2 D - (H_D-1)/ln 2
                  -> (1-EulerGamma)/ln 2 = 0.60995... bits.

This is an ensemble mean, not a deterministic bound on every draw, and the
Haar ensemble is a substantial physical assumption. The number is not a
classicality threshold or a Planck-scale prediction. What it shows is why
extensive equilibrium redundancy requires special spectral weights, not
merely large Hilbert dimension, in this restricted stationary-pointer task.

### Dynamical Use of the Budget

The equilibrium budget must not be applied directly to the instantaneous
globally pure state. For a fixed fragment of dimension d_j, the standard
subsystem equilibration bound on S tensor F_j instead gives

    average D(rho_SFj(t), Omega_SFj) <= d_j/sqrt(d_eff),
    d_eff = 1/sum_n p_n^2,

under NRC. Pinching S in its pointer basis cannot increase this distance.
Optimal outcome-guessing probabilities differ by at most the distance.
Thus a time-averaged instantaneous decoding error <= e implies equilibrium
optimal error <= e + d_j/sqrt(d_eff). For equally bounded fragment sizes
replace e by that upper bound in the Fano expression, only while it is
<= 1/2 and gives a positive information lower bound. This also allows
time-dependent decoding measurements but not time-dependent subsystems.

For finite T, the same argument uses d_j sqrt(kappa_global(T)/d_eff), with
kappa_global the full gap-Gram norm. Near resonance this may be vacuous.
This extension combines known inequalities; it is not a novel equilibration
theorem, and a physical observation window is still missing.

## Verification and Next Gate

`spectral_record_rigidity.py` generates the JSON. Eleven focused tests check
independent direct dynamics, Fourier reconstruction, exact periodic time
averages, all-fragment saturation, complex bases, source coherence, OTOC
normalization by Pauli twirling, finite-time continuity, entropy-budget
saturation, and every equal-rank binary spectral partition for an 8-level
nonflat-state control (with sampled bases in each partition).

The logical argument, not sampled bases, supplies the all-factorizations
claim. Numerical NRC checks are tolerance-sensitive near coincident gaps.

Do not start a large factorization optimizer on the flat-state class. It
would select fluctuations that vanish with size. A useful next audit is
whether a structured, nonflat state and finite record interval restrict
subsystem ambiguity beyond what locality-from-spectrum already assumes.
Any candidate must retain the SAME Hamiltonian and initial state, compare
genuinely inequivalent subsystem algebras, and test both records and
intervention propagation. Absence of records in a broad class is not yet
evidence that records in the surviving class enforce geometry.
