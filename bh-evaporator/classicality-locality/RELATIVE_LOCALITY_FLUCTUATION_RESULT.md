# Relative locality: controlled vacuum fluctuations at finite time

Date: 2026-09-08. Status: derived regulated large-N limit and executable
finite-N residual bound. This is NOT yet the source-dependent finite-time
channel and NOT a common-emergence mechanism or priority-cleared result.

## Change from the previous checkpoint

`RELATIVE_LOCALITY_PARITY_RESULT.md` provided a short-time source/receiver
channel and two matrix elements suggesting a fluctuation oscillator. Those
matrix elements alone did not justify finite-time evolution. This note
derives the other fluctuation modes, retains their native couplings in an
independent calculation, and bounds the comparison with every larger finite
excitation regulator. The certified calculation starts from vacuum with NO
source bit. It must not be advertised as certified signalling.

## Exact symmetry reduction and regulator

Keep Lee's original finite-N flavor-excluded Hamiltonian and set
R=U=lambda=1, hbar=1, two microscopic sites A,B. It is written explicitly in
the parent note. Each flavor is one two-oscillator Hilbert space. The global
sign-flip invariant sector has even n_A+n_B for every flavor; imposing
flavor permutation invariance gives the symmetric N-fold tensor power of
that even sector. This is an exact restriction preserved by the Hamiltonian,
not Gaussian closure or mean-field evolution.

Label one-flavor basis states by alpha=(n_A,n_B). Alpha=0=(0,0) denotes the
vacuum. A symmetric state is specified by populations n_alpha summing to N.
The usual normalized occupation basis gives, for r!=s,

```
dGamma(O): n -> n-e_s+e_r
matrix element = O_rs sqrt[n_s(n_r+1)].
```

The diagonal contribution is sum_r O_rr n_r. For one-flavor operators Q,P,

```
sum_(a!=b) Q(a) P(b) = dGamma(Q) dGamma(P) - dGamma(QP).
```

Use Q_i=q_i^2, P_i=p_i^2 for onsite terms and Q_c=q_A q_B,
P_c=p_A p_B for the cross term, whose multiplicity is two. The onsite
potential is dGamma(Q_i)^2/N. These identities implement the exact native
Hamiltonian, including same-flavor subtraction and all local terms.

Let P_M project onto total oscillator excitation degree
sum_alpha(n_A+n_B)n_alpha <= M. Define the finite Hermitian generator
H_N^(M)=P_M H_N P_M on its projected Hilbert space. This family has exact
unitary evolution, independent of questions about continuum self-adjointness.
Do not confuse M with the number of flavors N.

The implementation forms quartic products with enough intermediate ladder
levels. For input degree <=K, `native_rectangle` returns EVERY output through
degree K+4; no quartic escape is discarded. This differs from multiplying
small truncated q,p matrices and calling the result an exact projection.
Independent Cartesian-oscillator checks agree on the projected matrix.

## Deriving the fluctuation generator

Let J_N embed the Fock space of nonvacuum flavor excitations into the N-flavor
symmetric space, replacing its vacuum population by N-n_exc. On any fixed
excitation-degree subspace, expanding sqrt(N-n_exc) is a finite-dimensional
operator expansion with uniform remainder O_K(N^(-1/2)) after the native
Hamiltonian's mean-field cancellations.

Here is the cancellation explicitly. Write

```
J_N^* dGamma(O) J_N
  = N O_00 + sqrt(N) L_O + K_O + depletion corrections,
K_O = sum_(alpha,beta!=0) [O_alpha,beta-O_00 delta_alpha,beta]
      b_alpha^dagger b_beta.
```

The leading creation/annihilation operator L_O is fixed by O_alpha,0.
For each site i, only alpha=20 or 02 contributes:

```
L_Qi = (a_i+a_i^dagger)/sqrt(2),
L_Pi = -L_Qi,
K_Qi+K_Pi = 2 sum_alpha n_i(alpha) b_alpha^dagger b_alpha.
```

The O(sqrt(N)) terms cancel at U=lambda=1. Their depletion corrections
cancel at the same order. The remaining quadratic onsite contribution is

```
(K_Qi+K_Pi)/2 + 2 a_i^dagger a_i + a_i^dagger^2+a_i^2.
```

Constants are removed by subtracting the EXACT vacuum expectation
E_0,N=N+1. For the cross-site mode alpha=11, denoted b,

```
L_Qc = (b+b^dagger)/2,
L_Pc = -L_Qc,
cross contribution = b^dagger b + (b^dagger^2+b^2)/2.
```

All other one-flavor excitation modes have only their free diagonal degree
at this order. Consequently, starting from vacuum the limiting evolution
is confined to three independent modes:

```
H_2 = 4 a_A^dagger a_A + (a_A^dagger^2+a_A^2)
    + 4 a_B^dagger a_B + (a_B^dagger^2+a_B^2)
    + 3 b^dagger b + (b^dagger^2+b^2)/2.
```

The two local modes have frequency sqrt(12); the cross mode has frequency
sqrt(8). The local modes cannot be dropped in a norm comparison even though
they do not contribute to odd parity at B. These frequencies are consistent
with the known linearized saddle frequencies, not a novelty claim.

For fixed K, subtracting H_2 from the complete native action on the
three-mode degree<=K space gives

```
D_N,K = (H_N-E_0,N) J_N P_K - J_N H_2 P_K,
||D_N,K|| = O_K(N^(-1/2)).
```

The equation includes output states OUTSIDE the three-mode subspace. It
follows by the number-conserving expansion above: the canceled linear
terms are the only potential positive powers of N; cubic fluctuation and
same-flavor corrections are O(N^(-1/2)), quartic terms O(N^(-1)). Every
coefficient is bounded on fixed K, and there are finitely many reachable
states. No bound uniform in K is asserted here.

As an independent whole-matrix check, at K=4 the Frobenius norm of D_N,K is:

| N | Norm | sqrt(N) times norm |
|---|---:|---:|
| 32 | 7.367153792 | 41.67491523 |
| 128 | 3.625183579 | 41.01427027 |
| 512 | 1.805233833 | 40.84777873 |
| 2048 | .901695225 | 40.80606772 |

The proof uses the operator expansion, not a fit to this table.

## Regulator-uniform finite-time comparison

Let phi(t)=exp(-it H_2)|0>, and use the generally unnormalized trial vector
psi_K(t)=J_N P_K phi(t). For N>=(K+4)/2 and any outer regulator M>=K+4,
the exact residual is

```
(H_N^(M)-E_0,N) psi_K - i partial_t psi_K
  = D_N,K phi + J_N [H_2,P_K] phi.
```

Every term has degree <=K+4, so the identity and its norm are independent
of M. Duhamel's identity then bounds the distance from exact regulated
evolution by the time integral of this residual, since the trial starts
at the exact vacuum. There is no appeal to conservation of energy as a
substitute for existence of unitary evolution.

For one squeezed mode with H=A n+B(b^dagger^2+b^2)/2,

```
omega=sqrt(A^2-B^2),
nbar(t)=(B/omega)^2 sin(omega*t)^2,
|z(t)|^2=nbar(t)/(1+nbar(t)),
|c_(2m)(t)| <= sqrt((2m)!)/(2^m m!) |z(t)|^m.
```

All odd coefficients vanish. Since |z|<=B/A, it is at most1/2 for the local
modes and1/3 for the cross mode. Their three-mode product therefore has
uniform exponential excitation tails, including polynomially weighted
tails. In particular, ||[H_2,P_K]phi(t)|| ->0 uniformly on every bounded
time interval as K->infinity. Combining this fact with the fixed-K native
operator estimate proves convergence of the regulated evolution, in this
fluctuation comparison, for any sequence N->infinity, M->infinity.

This is a JOINT regulated large-N limit. It does not prove that the
unregulated continuum Hamiltonian at each fixed N is essentially
self-adjoint, or that a fixed-N regulator limit exists. Those questions are
not silently assumed away.

## The receiver observable and its limit

The receiver's projector onto any odd flavor parity acts diagonally in the
native population basis. On the three-mode trial space it is precisely the
projector onto n_b>0: local modes20 and02 are even at both sites, while11 is
odd at both. Thus no state-dependent redefinition of the measurement is
needed. The limiting probability is

```
p_odd(t) = 1 - [1 + sin(sqrt(8)*t)^2/8]^(-1/2).
```

It is nonzero at generic fixed times despite deterministic ultralocal
mean-field evolution. It represents native quantum fluctuations, not a
classical signal, let alone a redundant classical record.

### A computable finite-N bound

`uniform_regulator_bound` bounds coefficients by a positive envelope u valid
throughout 0<=t<=T. It uses exact finite matrices, including all escape rows:

```
d = || abs(D_N,K) u_(<=K) ||_2,
g = || abs([H_2,P_K]) u_(<=K+4) ||_2,
state error <= T(d+g),
|p_N,M(T)-p_odd(T)| <= 2T(d+g) + 1-||P_K phi(T)||^2.
```

Absolute values are entrywise. The last term accounts for the unnormalized
trial's missing probability. The bound is analytic; its reported numerical
values use floating-point arithmetic, not interval-certified rounding.

For N=1,000,000, K=16, T=.1 and EVERY outer M>=20:

```
d = .006409843458,
g = .015026731485,
missing norm squared = 8.02842517e-8,
probability error bound = .004287395273,
p_odd(T) = .004832819451.
```

Thus the computed conservative lower bound is .000545424178, strictly
positive. At T=.05 the error bound is .000513564364 against a prediction
.001239380946, also positive after subtraction. N here is an illustrative
certificate parameter, NOT a universal classicality scale or a Planck-mass
estimate. The bound is deliberately conservative.

## Numerical evolution checks

These are actual finite projected native evolutions from vacuum, not a
Gaussian or classical closure. At t=.2:

| N | Outer excitation cap | Dimension | Measured parity probability |
|---|---:|---:|---:|
| 8 | 8 | 137 | .021361621382 |
| 32 | 8 | 137 | .018238656977 |
| 128 | 8 | 137 | .017611818937 |
| 128 | 12 | 944 | .017691878328 |
| 10000 | 12 | 944 | .017482148458 |
| 10000 | 16 | 5448 | .017488133279 |

The limiting prediction is .017486062234. Apparent agreement at a low cap
does not establish regulator convergence: at N10000, cap12 the escape
tangent norm is .35677, decreasing to .15420 at cap16. The separate
regulator-uniform bound above, not this table alone, supports the finite-
time conclusion.

`test_relative_locality_fluctuation.py` has nine tests: independent Cartesian
Hamiltonian comparison; padding/escape consistency; squeezed-state unitary
check; trial derivative; square-root phase continuity; selected-column
equivalence; complete native defect scaling; envelope/residual bound; and
comparison with a larger outer projection. Two initial accuracy tests
needed larger cutoffs (oscillator32->48 and trial degree8->12); no target or
tolerance was relaxed. Combined regression:41 tests pass in3.003s, including
the earlier parity/recoil/kernel tests. Broad suite not rerun.

## Prior, scope and next action

The distinction between mean-field convergence of few-particle observables
and norm convergence including quantum fluctuations is established physics.
[Mitrouskas, Petrat and Pickl, 1609.06264v1](https://arxiv.org/html/1609.06264),
introduction and beginning Section2 including AssumptionsA.1, was read.
Its theorem concerns a different class of interaction potentials; it is NOT
invoked as a black-box theorem for Lee's momentum-dependent unbounded
interaction. The present derivation uses exact finite projections and a
residual argument instead. No novelty is claimed for Bogoliubov theory,
number-conserving fluctuation maps, or Duhamel estimates.

The candidate technical addition is the explicit native parity observable,
its three-mode limit, and a regulator-uniform error comparison in this
relative-locality model. Priority remains unestablished. The starting
Hamiltonian and redundant-geometry idea are Lee's, as documented in the
parent note. Nothing here establishes emergent GR, locality selection,
classical record amplification or a common horizon mechanism.

NEXT: carry the physical source operation into the finite-time comparison.
First distinguish a fixed-resource source pulse from an extensive pulse;
the former need not affect the cross mode at leading order. A chirped source
changes the mean-field Gaussian background, so it cannot be represented by
changing only the initial b-oscillator state or by freezing that background.
Derive the moving-background fluctuation equations from the SAME native H,
then compare both receiver outputs with the same physical parity readout.
Only after this channel is controlled should weak spatial entanglement and
multiple physical receivers be added. Do not spend further turns fitting
the already derived unperturbed curve as if that advanced record formation.
