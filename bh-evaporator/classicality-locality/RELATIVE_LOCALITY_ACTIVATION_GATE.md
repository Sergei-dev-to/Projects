# Hidden-correlation activation: a failed novelty gate

Date: 2026-09-09. The user requested something genuinely surprising,
not another realization of an established idea.

Outcome: the calculations below check out, but neither candidate clears
that standard. The strongest proposed entanglement advantage is implied
by an existing covariance-matrix separability criterion. The particular
Hartree response realization is not priority-cleared and is not, by itself,
a common mechanism for classical records and geometry. Original goal:
ACTIVE/UNMET. Do not promote this branch as a new entanglement criterion.

## 1. Candidate and first rejection

Question: can states with the same complete one-site density matrices,
the same initial second moments, and the same leading Hartree Hamiltonian
develop different receiver responses because of hidden correlations?

Yes, but this alone is not a new quantum effect. A classical example is

    X uniform on {-2,-1,1,2},
    q_A=X, p_B=+/-[X^3-(17/5)X],

with p_A and q_B independent centered symmetric noise. The two signs give
identical complete one-site phase-space marginals and covariance matrices.
Nevertheless,

    E[q_A p_B]=0, E[q_A^3 p_B]=+/-18/5.

For an onsite potential g q_A^4, the corresponding contribution is

    d E[p_A p_B]/dt = -4g E[q_A^3 p_B] = -/+72g/5.

Thus higher correlations can activate a previously zero covariance in a
classical ensemble. This is ordinary nonclosure of lower moments.
Lee's full multilocal hierarchy already provides the relevant context;
Gaussian/bilocal closure is a restricted sector, not a general fact [1].
Local detection of initially hidden quantum correlations with unchanged
marginals is also established [2]. The classical example is our control,
not a claim that the quantum and classical state spaces are equivalent.

## 2. Stronger candidate: a tight fixed-marginal response bound

Use the distinct positive-square model defined in
RELATIVE_LOCALITY_CONTINUUM_GATE.md, at leading fixed-site-count Hartree
order. For two sites, let

    e = U Tr P + lambda sum_i Q_ii^2 + g sum_i <q_i^4>
        + gamma ||Q-sP||_F^2,

    h[rho] = U sum_i p_i^2 + g sum_i q_i^4
             + 2 lambda sum_i Q_ii q_i^2
             + 2 gamma sum_ij (Q-sP)_ij(q_i q_j-s p_i p_j).

Mixed inputs obey rho'=-i[h[rho],rho]. Averaging independently evolved
pure Hartree trajectories is a different preparation/dynamics and is NOT
the mixed-state comparator used here. The microscopic preparation is
rho_AB^tensor N. "All separable" below means all separable ONE-FLAVOR
rho_AB with these marginals, not arbitrary spatially separable finite-N
states with additional flavor correlations.

Fix the COMPLETE local density matrices, with 0<w<1,

    rho_A=(1-w)|0><0|+w|3><3|,
    rho_B=(1-w)|0><0|+w|1><1|.

Positivity then confines the initial joint support to
|00>, |01>, |30>, |31>. All states with these marginals have identical
initial second moments, including zero cross Q, P, and mixed q-p moments.
They also have identical h[rho] and leading Hartree energy. With U=lambda=s=1,

    e = 1.5(1+g)+(8+21g)w+10w^2.

The source is exp(i phi n_A/3), which leaves both marginals unchanged;
the receiver observable is Q_B(t,phi)=<q_B^2>. Define A_3 as the amplitude
of the 2phi Fourier harmonic of the t^3 Taylor coefficient of Q_B.
It is NOT the magnitude of the entire cubic coefficient at a single phase.

The global parity twirl T rho=(rho+Pi_A Pi_B rho Pi_A Pi_B)/2 leaves
this entire receiver experiment unchanged. Indeed h[T rho]=h[rho], h is
globally even, and T commutes with the density evolution, source and
receiver. It preserves separability and the fixed marginals. Consequently
ALL separable comparators can be reduced to X-states without loss:

    diag rho=(1-2w+z, w-z, w-z, z),
    c=rho_00,31, d=rho_01,30.

Here max(0,2w-1)<=z<=w. The source multiplies c and d by exp(-i phi).
The full cubic coefficient, for canonical oscillator algebra, is

    -32 gamma s^2 g^2 Im[(c^2-d^2)exp(-2i phi)]
    +64 gamma s^2 g^2 Im(d c*).

In particular,

    A_3 = 32 gamma s^2 g^2 |c^2-d^2|.

One direct derivation uses S=<q_A^3 p_B> and T_3=<q_A^3 q_B> at t=0:

    S=sqrt(3/2)(Im d-Im c), T_3=sqrt(3/2)(Re c+Re d),
    P_AB'=-4gS, (Q-sP)_AB'=4sgS, <p_A q_B>'=-4gT_3.

The cross contribution to Q_B' is
-8 gamma s (Q-sP)_AB <p_A q_B>. Integrating its quadratic-in-time term
gives the displayed cubic coefficient. An independent density-matrix
Taylor-jet calculation checks the coefficients, including the factor 1/6.

Positivity and positive partial transpose give

    |c|^2, |d|^2 <= min[z(1-2w+z), (w-z)^2].

The maximum of this minimum is [w(1-w)]^2, at z=w^2. Therefore

    A_3(separable) <= 64 gamma s^2 g^2 [w(1-w)]^2.

This is tight: set a=w(1-w), z=w^2, c=a, d=i a. A constructive separable
preparation is the global-parity twirl of the product of

    |a_A>=sqrt(1-w)|0>+exp(-i pi/4)sqrt(w)|3>,
    |a_B>=sqrt(1-w)|0>+exp(+i pi/4)sqrt(w)|1>.

The entangled input sqrt(1-w)|00>+sqrt(w)|31> instead has

    A_3(entangled)=32 gamma s^2 g^2 w(1-w),
    A_3(entangled)/max A_3(separable)=1/[2w(1-w)].

The ratio is 50.505... at w=.01. This is a ratio of SHORT-TIME HARMONIC
COEFFICIENTS. The absolute entangled coefficient vanishes as w -> 0;
there is no finite nonzero signal obtained for free in that limit.

The pure entangled input is also optimal over all joint states with these
marginals: positivity bounds |c^2-d^2| by
z(1-2w+z)+(w-z)^2. This is convex on the admissible interval for z, with
maximum w(1-w) at z=w. This adds no novelty clearance to the comparison.

## 3. Why this does not clear the novelty gate

This is an explicit containment, not merely similar terminology.
Gittsovich, Guhne, Hyllus and Eisert [3], Proposition IV.2, Eq. (42), give
the necessary separability condition

    ||C||_tr^2 <= [1-tr(rho_A^2)][1-tr(rho_B^2)],

where C is the cross-covariance block for orthonormal local operator bases.
Apply it to the two embedded qubits, using Pauli operators divided by
sqrt(2). The transverse x/y subblock has

    ||C_transverse||_tr = 2 max(|c|,|d|).

Projection cannot increase the trace norm, and each marginal purity is
(1-w)^2+w^2. Thus the OLD criterion implies |c|,|d|<=w(1-w), and immediately
implies our harmonic bound. Every violation detected by this response
bound is already detected by that covariance criterion. The operators
are embedded-qubit observables, not the original oscillator q/p alone.

Separability bounds on measured phase harmonics are independently well
established in multiple-quantum-coherence work [4]. Our inference is that
the remaining possible contribution is a particular autonomous response
realization in this self-consistent model, not new separability physics,
new detection power, or a new relation between gravity and classicality.

## 4. A structural correction worth retaining

Zero cross covariance alone is not an invariant disconnected sector in
the non-Gaussian theory. A sufficient condition is stronger. Define

    P_i^-(X)=(X-Pi_i X Pi_i)/2,
    T_ij=(P_i^- tensor P_j^-)(rho_ij).

If every T_ij=0, all cross Q/P coefficients vanish, h is onsite, and the
condition persists under independent even onsite evolution. Each local
marginal evolves autonomously. Full product states are sufficient but
not necessary: entangled states confined to even parity at every site
also satisfy the condition.

For example sqrt(1-w)|0>^tensor L+sqrt(w)|2>^tensor L has shared perfectly
distinguishable branch records in each proper fragment, yet no leading
Hartree hopping. The records remain distinguishable in the locally evolved
bases. This is a prepared record structure, not dynamical Darwinism or a
finite-N disconnected sector. It prevents using record redundancy or
entanglement amount alone as a sufficient connectivity criterion here.

This correction does NOT invalidate the earlier path proof's PRODUCT
cut assumption. It does invalidate extending that assumption to arbitrary
states with merely block-diagonal covariance. No new universal selection
principle or priority claim is attached to this observation.

## 5. Verification and limits

The helper relative_locality_activation_witness.py implements mixed-density
Hartree evolution and exact finite-matrix Taylor derivatives evaluated in
floating point. The associated tests check states, marginals, separability,
the coefficient formula, and an actual receiver response. Results are in
relative_locality_activation_witness_results.json.

Twelve focused tests pass. Combined nearby regression: 85 tests pass in
15.429 seconds. The broad repository suite was not rerun; all command
sessions are terminal.

For gamma=.5, s=1, g=.2, w=.01 the canonical harmonic coefficients are
.006336 (entangled) and .0001254528 (separable extremizer). At cutoff 6,
t=.01 the sampled Fourier amplitudes are approximately 6.32172535e-9
and 1.24471166e-10. Both initial Hartree energies are 1.923.

Limits which matter:

- The finite-time examples do not optimize over all separable states.
- Canonical g=0 quadratic moment closure makes this phase channel zero;
  finite oscillator cutoffs break the CCR and can produce boundary leakage.
- Finite cutoffs with sufficient padding reproduce the canonical cubic
  coefficient, but no cutoff-removal error bound is supplied for dynamics.
- Matching leading Hartree energy does not match all exact finite-N energy
  corrections between entangled and separable preparations.
- The two conjugate entangled source choices do have identical energy
  distributions under the common real regulated microscopic Hamiltonian.
- No finite-N dynamical approximation estimate is supplied. The underlying
  Hamiltonian already has nonlocal interactions; zero initial Hartree
  hopping is not an absence of microscopic interaction or a causal horizon.
- A separable-state bound in a trusted quantum model does not exclude all
  classical phase-space models or demonstrate communication capacity gain.

Decision: retain this as a checked negative novelty gate and diagnostic,
not a flagship result. Do not invest in elaborate witness optimization
unless it resolves an independent propagation/selection question. The
unmet target is selection and robustness of an extended local causal
structure, connected to record formation, not another way to read hidden
correlations through an interaction. No candidate tested here meets it.

## Primary sources inspected

[1] Sung-Sik Lee, State dependent spread of entanglement in relatively
local Hamiltonians, Eqs. (12), (16) and the surrounding closure discussion:
https://arxiv.org/html/1811.07241

[2] Manuel Gessner and Heinz-Peter Breuer, Local witness for bipartite
quantum discord, Sections II-IV, especially Eqs. (3)-(6) and (14):
https://arxiv.org/html/1301.1022

[3] O. Gittsovich, O. Guhne, P. Hyllus and J. Eisert, Unifying several
separability conditions using the covariance matrix criterion, Proposition
IV.2, Eq. (42): https://arxiv.org/html/0803.0757

[4] Martin Garttner, Philipp Hauke and Ana Maria Rey, Relating
Out-of-Time-Order Correlations to Entanglement via Multiple-Quantum
Coherences, Eq. (4) and Supplement Section V:
https://arxiv.org/html/1706.01616
