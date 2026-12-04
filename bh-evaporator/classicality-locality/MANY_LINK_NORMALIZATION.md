# E1a: many-link normalization, and what small receivers miss

Date: 2026-09-06

## Status

This is a verified normalization and access control, not a new co-emergence
mechanism. The permutation-symmetric matching sector is exactly the known
two-mode atom-molecule conversion Hamiltonian. Its large-size normalization
and classical mean-field dynamics must not be presented as new physics.
An elementary block-norm bound extends the normalization conclusion to the
full fixed-charge hard-core graph model. Priority of that graph-specific
bound has not been established.

The result closes one loophole in the interpretation of
[E0](VIRTUAL_GRAPH_SHORTCUT.md): holding each conversion amplitude fixed is
not a neutral thermodynamic convention. The remaining many-link virtual
transport problem is NOT solved by the empty-graph matching sector.

## Model and invariant component

There are N vertex hard-core modes b_i and one edge qubit for every
unordered pair. With hbar=1,

```
H = Delta sum_e n_e
    - J sum_(ij) n_ij (b_i^dagger b_j + h.c.)
    + k_N sum_(ij) (sigma_ij^+ b_i b_j + h.c.),
Q = sum_i n_i + 2 sum_e n_e.
```

Take Q=n<=N, initially n occupied vertices and all edges off. Under pair
conversion, each q_i=n_i+sum_j n_ij is conserved. Initially q_i is either
zero or one. Thus every reachable edge configuration is a matching on the
initially occupied vertices: its dimers have empty endpoints and its
unmatched vertices contain one particle. Conditional matter hopping
annihilates EVERY such configuration. Although hopping does not commute
with q_i in the full Hilbert space, it cannot take this invariant component
out of itself because it vanishes there.

This is an initial-component statement, not a no-go for initially dense
graphs or soft-core matter. It also explains why growing this particular
empty-graph system cannot build a connected spatial substrate: its graph
components have size at most two. Conversion can affect another vertex
without transporting an existing particle along an occupied edge; those
are different processes.

The number of r-dimer configurations is

```
D_(n,r) = n! / [2^r r! (n-2r)!].
```

Let |r> be their normalized uniform superposition. There are
binom(n-2r,2) creation choices from each r-state and r+1 deletion choices
from each (r+1)-state. Double counting gives the exact radial Hamiltonian

```
H_rr = Delta r,
t_r = H_(r+1,r) = k_N sqrt[(r+1) (n-2r)(n-2r-1)/2],
r = 0,...,floor(n/2).
```

Starting from all monomers, this O(n)-dimensional reduction is exact at
every time. After a (-1)^r sign change, the matching configuration graph
has nonpositive off-diagonal entries and is connected. Perron-Frobenius
then makes its ground state unique and permutation invariant, so its
ground energy is also the radial ground energy. This does not assert that
the full Q=n ground state lies in the matching component.

## Exact relation to known physics

In a two-boson Fock space, identify |r> with |n-2r>_a |r>_c. Then

```
H_rad = Delta c^dagger c
        + (k_N/sqrt(2)) (c^dagger a^2 + (a^dagger)^2 c),
a^dagger a + 2 c^dagger c = n.
```

This is the standard atom-molecule conversion problem, not merely an
analogy. Equation (1) of
[Vardi, Yurovsky and Anglin (2001)](https://arxiv.org/html/cond-mat/0105439)
has this operator structure after a detuning convention and an additive
fixed-charge constant. Their mean-field analysis also cautions against
uniform-in-time classical approximations near unstable solutions.

[Baena et al. (2022), sections II.1-II.2](https://arxiv.org/html/2201.04571)
explicitly use the 1/sqrt(2M) normalization and a tridiagonal Fock reduction.
Their emphasized phase transition uses the opposite sign of detuning
from the positive-edge-cost regime below. We calculate our matrix elements
independently; the displayed index conventions in their equations (5)-(6)
are not used as implementation instructions.

[Jin, Kim and Nahm (2005), equations (1)-(6)](https://arxiv.org/html/cond-mat/0504381)
give the two-field mean-field dynamics, including interactions not present
here. The plain two-mode conversion dynamics, its collective scaling and
its classical limit are therefore direct prior art. Searches for a
graphity/atom-molecule matching identification did not establish priority
either way. Absence of a search hit is not evidence of novelty.

## Nonperturbative energy normalization

First set n=N and k_N=kappa/sqrt(n), with kappa>0 and Delta>=0. For
nu=r/n, the ground energy per initially occupied vertex tends to

```
e(kappa,Delta) = min_(0<=nu<=1/2)
                [Delta nu - sqrt(2) kappa (1-2nu) sqrt(nu)].
```

A direct proof needs no global perturbation expansion. For any radial
state, bound its off-diagonal energy below by
-sum_r |t_r| (|psi_r|^2+|psi_(r+1)|^2). The resulting lower bound is
min_r[Delta r-|t_r|-|t_(r-1)|]. Dividing by n converges uniformly to the
minimum displayed above. Conversely, an alternating-sign normalized
packet centered at nu*n, with width tending to infinity but width/n
tending to zero, attains that value in the limit. For kappa>0, Delta>=0
the minimizing nu is interior and unique; the same lower-bound argument
forces the ground-state distribution to concentrate there.

Writing x=sqrt(2nu), the solution is

```
3 kappa x^2 + Delta x - kappa = 0,
x = 2 kappa / [Delta + sqrt(Delta^2+12 kappa^2)],
nu = x^2/2.
```

At weak kappa/Delta, nu~kappa^2/(2Delta^2) and
e~-kappa^2/(2Delta). At strong kappa/Delta, nu->1/6.
These are densities controlled by a coupling ratio, not a universal number
of states or a public/private threshold. For positive Delta there is no
nonzero critical kappa in this expression.

At n=rho*N with fixed nonzero rho, replace kappa by kappa*sqrt(rho)
in the per-particle expressions and multiply energies/dimer counts per
particle by rho for per-vertex densities. Available edges scale as N^2;
occupied edges scale as N. The two counts must not be conflated.

### Bound for the FULL fixed-charge model

Decompose the full Q=n Hilbert space by its r occupied edges, without
restricting graph shapes or q_i. In the conversion block B_r from r to
r+1, a column has at most binom(n-2r,2) nonzero entries, and a row has at
most r+1. Every entry has magnitude |k_N|. Thus

```
||B_r|| <= sqrt(||B_r||_1 ||B_r||_infinity) <= |t_r|.
```

Within a fixed graph with r edges, each conditional hopping term has norm
at most |J|, so ||H_hop||<=|J|r. For a normalized full state with block
norms alpha_r, its energy is bounded below by the radial Rayleigh
quotient with diagonal (Delta-|J|)r and off-diagonal -|t_r|. A matching
ground state supplies an upper variational bound. Consequently, exactly
at every finite n,

```
E_matching(n, Delta-|J|, k_N)
 <= E_full(Q=n;N) <= E_matching(n, Delta, k_N),   N>=n.
```

For fixed Delta and J this establishes that k_N=O(n^-1/2) prevents
superextensive conversion energy. A nonzero limiting k_N*sqrt(n) retains
a nontrivial extensive conversion contribution. If k_N*sqrt(n) diverges,
an interior matching trial packet gives E_full/n tending to -infinity.
If it tends to zero and Delta>|J|, the energy density tends to zero.
The estimate concerns this Hamiltonian and Q=n<=N, not an unconstrained
all-edge grand canonical ensemble or arbitrary added graph energetics.

In particular, the bare all-off perturbative parameter
|k_N| sqrt[binom(n,2)]/Delta grows like sqrt(n) at fixed kappa. Global
all-off perturbation theory is not justified by the extensive limit.

At Delta=5, kappa=1, the limiting values are
e=-0.09316864464 and nu=0.01628298190. Exact finite-size results:

| N | E/N | dimers/N | single-edge probability | all-off probability |
|---|---:|---:|---:|---:|
| 100 | -0.09232264419 | 0.01616191689 | 3.26503e-4 | 0.188683 |
| 400 | -0.09295727026 | 0.01625276655 | 8.14675e-5 | 0.00121862 |
| 1600 | -0.09311580889 | 0.01627543124 | 2.03570e-5 | 2.12051e-12 |

Weak occupation of a specified edge does not imply that the full state
is close to the all-off sector. This is ordinary extensive dressing, not
by itself record formation or a horizon.

## Exact finite-fragment access control

Use an actual unitary quench from all edges off and n occupied vertices,
not a comparison of differently prepared global ground states. Let p_r(t)
be the exact radial dimer-count distribution. Tracing the edges makes
the matter state diagonal: each edge configuration fixes a unique matter
occupation pattern. Conditional on r, the occupied matter subset of size
n-2r is uniform. For a receiver containing s initially occupied sites,

```
P_receiver(l;t) = sum_r p_r(t) Hypergeom(l; n, n-2r, s).
```

This retains correlations. The full reduced-state trace distance between
two permutation-symmetric preparations on the same receiver is exactly
the total variation distance of their count distributions. No independent
record approximation or multiplication of single-site success rates is used.

Encode a sender bit by retaining or removing m particles outside the
receiver before the quench; a local reservoir can make removal a unitary
swap conserving the enlarged-system charge. Both preparations have the
same initial receiver state, all edges off, and the SAME k_N=kappa/sqrt(N).
Their active component sizes are N and N-m. 'Outside' here means disjoint
tensor factors, not an emergently defined spatial separation.

For s=1, the exact short-time curvature gives

```
D_receiver(t) = m k_N^2 t^2 + O(t^4)  (fixed finite N).
```

The remainder is not claimed uniform in N from this Taylor calculation.
At fixed time t=1, Delta=5, kappa=1, exact unitary results are:

| N | m=1, s=1 | m=N/2, s=1 | m=N/2, s=20 |
|---|---:|---:|---:|
| 100 | 1.18101e-4 | 0.00249445 | 0.0279628 |
| 400 | 2.98940e-5 | 0.00263000 | 0.0359133 |
| 1600 | 7.49568e-6 | 0.00266339 | 0.0407223 |

The known two-mode mean-field equations, with c=k_N*sqrt(n),

```
i da/dt = sqrt(2) c b conjugate(a),
i db/dt = Delta b + c a^2/sqrt(2),
a(0)=1, b(0)=0,
```

give |a(1)|^2=0.98906311246 at n=N and 0.98638863437 at n=N/2.
Their difference 0.00267447809 matches the finite-size trend. This is a
finite-time check, not a proof of convergence at arbitrary growing times.
The reversal of the depletion ordering at this chosen time is allowed
by coherent oscillations; no monotone density-response claim is made.

These signals are small, not high-fidelity public records. Diagonality
alone does not establish redundancy, persistence or autonomous accessible
observers. Nor does a vanishing one-site sender response establish spatial
locality: the model has permutation symmetry and no spatial distance.

## What changes for E0 and what remains open

The fixed-k_N E0 virtual-kernel lower bound becomes proportional to 1/N
under this normalization. It therefore does not supply a size-independent
single-shortcut lower bound. Summing O(N^2) potential links can still
leave a collective response; neither that fact nor the matching readout
above computes the finite-density virtual transport channel.

The matching sector cannot do so: conditional matter hopping is exactly
zero there. In particular, do not import E0's one-virtual-edge resolvent
into a finite-density many-link state while ignoring the extensive
dressing just demonstrated. A valid next calculation must retain a
supplied propagating background or another transporting sector, specify
sender and receiver support sizes and times, and control the order of
size, weak-coupling and time limits.

The useful outcome is a corrected acceptance test, not evidence that the
original common-origin aspiration is established or ruled out. No new
independent atom-molecule phase scan is warranted.

## Verification

`python matching_graph_limit.py` reproduces the finite-size tables.
Seven tests in `test_matching_graph_limit.py` check full-Hamiltonian
component invariance, vanishing hopping, exact radial reduction, a
separately built two-mode Fock Hamiltonian, full-charge block norms and
energy bounds, ground-density scaling, explicit edge traces, short-time
sender response and fixed-time access. The full suite is run separately.
