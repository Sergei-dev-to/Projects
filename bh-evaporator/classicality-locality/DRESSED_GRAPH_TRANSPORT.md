# E1b: virtual transport after extensive conversion dressing

Date: 2026-09-06

## Result and scope

There is a nonperturbative-in-conversion calculation of the cubic matter
transport coefficient. It includes the extensive matching cloud that
invalidates a bare all-edges-off expansion. A finite-sector sum rule and
gap estimate prove that the coefficient is Theta(1/n) at k_n=kappa/sqrt(n),
0<kappa<Delta. For a supplied ring, the distant coefficients combine into
a finite-strength rank-one term in the cubic effective operator.

This is NOT a finite-time thermodynamic communication theorem. It proves
that conversion dressing does not erase this particular nonlocal
coefficient. It neither derives a spatial background nor supplies public
records. The graph-specific calculation is a candidate technical
contribution; its priority is unestablished. Its virtual-transition and
collective-mode principles have direct prior art.

## The model variant is explicit

Use the complete candidate-edge conversion Hamiltonian of
[E1a](MANY_LINK_NORMALIZATION.md), with hopping initially zero:

```
H0 = Delta sum_(ij) n_ij + k_n sum_(ij) (sigma_ij^+ b_i b_j + h.c.).
```

Now perturb by two types of matter hopping:

```
V_B = -J_B sum_(ij in supplied B) (b_i^dagger b_j + h.c.),
V_C = -J_C sum_(ij) n_ij (b_i^dagger b_j + h.c.).
```

B is a supplied bounded-degree interaction graph. It is NOT derived from
the matching state. Unlike E0's fixed occupied background edges, B here
is an independent bare matter hopping, and conversion remains allowed
on ALL pairs, including pairs in B. This modification keeps exact
permutation symmetry in H0; it must not be silently identified with the
original constrained graphity Hamiltonian.

The size n is conserved total charge, not occupied matter number. There
can be N>=n+1 vertices, with n/N at any fixed positive density below one.
For k_N=kappa_N/sqrt(N), the particle-scaled coupling used below is
kappa=kappa_N*sqrt(n/N).

## Exactly dressed retained states

For each n-element vertex subset S, let |Omega_S> be the normalized
matching-component ground state with q_i=n_i+sum_j n_ij equal to one on
S and zero elsewhere. Let E_n and f_r be its energy and radial amplitudes.
Different S give orthogonal states. All have the same energy, and the
E1a full-charge bracket at J=0 places this energy at the full H0 ground
energy. No all-off overlap approximation is made.

Candidate hopping annihilates EVERY matching configuration, hence
V_C |Omega_S>=0. Bare hopping between a monomer j in S and a vertex b
outside S gives a retained matrix element

```
<Omega_(S-j+b)| b_b^dagger b_j |Omega_S>
    = m_n = 1 - 2 <r>/n.
```

Thus the first-order retained hopping is on the supplied B only, with a
finite dressing factor m_n. This is not an emergent-locality theorem:
higher-order terms need checking.

## One charge defect is exactly reducible

Choose distinct j,i,ell in S and b outside S. The oriented sequence is

```
j -> i  (bare B hop),
i -> ell  (conditional candidate-edge hop),
ell -> b  (bare B hop).
```

The first hop can act when j is a monomer and i is matched. It creates
q_i=2 and q_j=0. Pair conversion preserves all q's. The intermediate
component has one q=2 centre, n-2 ordinary q=1 vertices and all other
q=0 vertices. Its permutation-symmetric subspace has two families:

- A_s: centre has one edge and one matter particle; s other dimers.
- B_s: centre has two edges and no matter particle; s other dimers.

Their configuration counts are

```
count(A_s) = (n-2) D_(n-3,s),
count(B_s) = binom(n-2,2) D_(n-4,s),
D_(m,s) = m!/[2^s s! (m-2s)!].
```

The exact Hamiltonian H_D in this O(n)-dimensional basis has

```
H_(A_s,A_s) = Delta(s+1),
H_(B_s,B_s) = Delta(s+2),
H_(A_(s+1),A_s) = k_n sqrt[(s+1) binom(n-3-2s,2)],
H_(B_(s+1),B_s) = k_n sqrt[(s+1) binom(n-4-2s,2)],
H_(B_s,A_s) = k_n sqrt[2(n-3-2s)].
```

The source vector alpha=b_i^dagger b_j|Omega_S> has only A components:

```
alpha_(A_s) = f_(s+1) sqrt[2(s+1)(n-2s-2)/(n(n-1))].
```

The middle conditional hop changes the q=2 centre from i to ell while
retaining their common edge. Between the two symmetric defect bases its
matrix is diag(1/(n-2) on A, 0 on B). This is an exact overlap count,
not a replacement of an edge operator by its expectation value.

Define z=(H_D-E_n)^(-1) alpha. The oriented cubic elastic contribution is

```
K_(S-j+b,S) = -J_L J_C J_R C_n,
C_n = ||z_A||^2/(n-2).
```

The third-order expansion is in the tagged matter hops. Conversion is
already solved exactly. Terms with the candidate hop first or last
vanish because it annihilates the retained matching subspace. The mixed
cubic folded terms of the usual degenerate expansion vanish for the
same reason. The coefficient can in any case be defined directly by the
displayed two gapped defect resolvents; no convergence claim for an
all-orders thermodynamic effective Hamiltonian is needed to define it.

## Uniform defect gap

The gap bound applies to the entire one-centre q=2 component, not only
its symmetric radial block. With the centre's incident edges fixed,
the A diagonal block contains copies of the (n-3)-vertex matching
Hamiltonian plus Delta, and B contains copies of the (n-4)-vertex one
plus 2Delta. Adding idle monomers variationally shows E_n<=E_(n-a).
The A/B conversion block has norm at most
|k_n|sqrt[2(n-3)] by its row and column sums. Therefore

```
H_defect-E_n >= gamma_n I,
gamma_n = 3Delta/2 - sqrt[Delta^2/4 + 2 k_n^2(n-3)].
```

For k_n=kappa/sqrt(n), 0<kappa<Delta, this is uniformly positive, with
gamma_n >= gamma = 3Delta/2-sqrt(Delta^2/4+2kappa^2)>0.
This does not prove the gap to every higher-defect component of the
fully perturbed theory.

## Exact sum rule and size bounds

Let s_n=||alpha||^2 and a_n=<alpha|(H_D-E_n)|alpha>. Then

```
s_n = 2 <r(n-2r)>/[n(n-1)],
a_n = (n-2)/[n(n-1)] * [Delta <r> - E_n].
```

For the second identity choose f_r=(-1)^r g_r, g_r>=0, when k_n>0.
The A-source weight is c_r=sqrt[2r(n-2r)/(n(n-1))]. Using the matching
ground-state recurrence in the diagonal term gives, for every matching
bond r,r+1, the coefficient

```
c_r^2+c_(r+1)^2 - 2(t_r^A/t_r)c_r c_(r+1)
       = 2(n-2)/[n(n-1)].
```

The conversion energy identity
2 sum_r t_r g_r g_(r+1)=Delta<r>-E_n finishes the proof. Boundary source
weights are zero; the identity includes those boundaries. Negative k_n
is removed by the edge-number sign unitary.

The A Schur complement is positive and no larger than its diagonal block
A. Hence its inverse is at least A^(-1). Cauchy-Schwarz applied twice,
together with the full defect gap, gives exact finite-size bounds

```
s_n^3 / [(n-2) a_n^2] <= C_n <= s_n / [(n-2) gamma_n^2].
```

The E1a energy and concentration result has x=sqrt(2nu)>0 satisfying
3kappa x^2+Delta x-kappa=0. Therefore

```
s_n -> x^2(1-x^2),
a_n -> kappa x(1-x^2),

0 < x^4(1-x^2)/kappa^2 <= liminf n C_n
     <= limsup n C_n <= x^2(1-x^2)/gamma^2 < infinity.
```

This proves C_n=Theta(1/n). It is not a fit and does not depend on the
vanishing all-off overlap. At weak conversion and fixed n it recovers
C_n=k_n^2/Delta^4+O(k_n^4), as required by E0's three-hop process.

For Delta=5,kappa=1 the rigorous asymptotic bracket is

```
0.00102600443 <= liminf n C_n <= limsup n C_n <= 0.00147113117.
```

Exact values of n*C_n are .00112523819, .00110191699, .00109765522 and
.00109659509 at n=20,100,400,1600 respectively.

## A useful approximation, separately certified

Replacing the bulk radial profiles by their concentrated matching packet
gives the effective two-channel inverse matrix

```
M = [[kappa/x, -kappa sqrt(2(1-x^2))],
     [-kappa sqrt(2(1-x^2)), 2kappa(1-x^2)/x]].
```

Its source is (x sqrt(1-x^2),0). It predicts
n*C_n -> x^4/[kappa^2(1-x^2)] = .00109624218 for the benchmark.
At the time of this calculation the limiting equality was a prediction.
The subsequent [cutoff proof](CUTOFF_TRANSPORT_LIMIT.md) establishes it
for 0<abs(kappa)<Delta, using concentration, local shift continuity and
the uniform defect gap. This still does not establish finite-time transport.

For any finite n, form the corresponding trial inverse vector z_trial
using the exact shifted ground amplitudes f_(s+1),f_(s+2). Its error is
certified directly by

```
||z-z_trial|| <= ||alpha-(H_D-E_n)z_trial||/gamma_n.
```

At n=25600 the resulting certified interval for n*C_n is
[.00097671087,.00122285261], containing the exact .00109626423.
The finite-size certificate is valid without asserting an asymptotic
rate for the residual. A small-n rate test was too optimistic because
the typical dimer count was not yet large; the certificate itself did
not fail.

## Summing the ring contribution

Take n=N-1, label retained states by their missing q=1 vertex (one hole),
and let B be a ring of N>=6 vertices. For distinct initial/final hole
positions b,j, count the allowed neighbours i of j and ell of b. The
coefficient of -J_B^2 J_C is

```
C_n [ (2-A_(bj))^2 - (A^2)_(bj) ],
```

with A the ring adjacency. Its weights are 1,3,4 at ring separations
1,2,>=3. Thus, apart from a constant diagonal and finite-range terms,
the cubic operator contains

```
-4 C_n J_B^2 J_C * 1 1^T.
```

Since ||1 1^T||=N, this collective part has finite nonzero strength in
the normalized large-size limit. A full six-vertex Hamiltonian and its
excited-space inverse independently reproduce the all-link cubic matrix,
not just a sum of separately assumed one-edge kernels.

This collective operator is standard mean-field/rank-one physics once
derived. Its small matrix elements and finite collective norm distinguish
bounded probes from coherent extended preparations. They do not by
themselves define an operational horizon or demonstrate public records.

## Literature and the remaining physics gate

[Bravyi, DiVincenzo and Loss (2011), sections 3.4 and 4](https://arxiv.org/html/1105.0675)
explicitly distinguish finite-order coefficients from a convergent
many-body transformation. Their bounded-degree, local-product-ground
assumptions do not supply a uniform dynamical error bound for this
conversion-dressed complete-edge problem. In the bare representation,
the sum of incident conversion norms grows as sqrt(N); in the dressed
representation H0 is not their sum of independent on-site terms.

[Guo et al. (2019/2020)](https://arxiv.org/html/1906.02662)
already separate single-site and many-site signalling in strongly
long-range systems and explain why extensive normalization is not
locality. That general distinction is not a new contribution here.
E0 and E1a document graphity, virtual-transition and atom-molecule prior
art. Targeted searches did not settle priority of the present defect
reduction or sum rule; no originality clearance is claimed.

To use the cubic operator for an order-one transfer at times of order
J^(-3) requires a uniform remainder and controlled preparation/readout in
the full Hamiltonian. That has not been proved. Conversely, the present
calculation is sufficient to reject replacing the entire matching cloud
by its all-off probability as a suppression factor.

There is a potential connection to actual records: monitoring may destroy
the collective phase needed to exploit the rank-one term. But the rate
law itself is old: [Catalano et al. (2023)](https://arxiv.org/abs/2212.07744)
derive long-range classical jump rates under strong dephasing, and our
own [Bridge 1](BRIDGE1_ZENO.md) already derives record/Zeno kinetics from
unitary collisions. Merely appending that calculation is not new progress.

The discriminating test is whether actual public records change causal
access beyond what follows from restricting the input to localized or
diagonal states. A small localized preparation can have vanishing
overlap with a collective mode even WITHOUT any records. This no-record
control must be tested before assigning a common-mechanism interpretation.

## Verification

`python dressed_graph_transport.py` reproduces coefficient data.
Six tests check full-component invariance, source vectors, the middle-hop
overlap, independent full-component resolvents, all-link ring coefficients,
weak-conversion recovery, exact sum rules, finite-size residual certificates
and normalized scaling. The full suite has 201 passing tests.
