# Step 1: public records do not determine an interaction graph

Date: 2026-09-06

Status: exact diagnostic counterexample, with numerical verification. Standard
copied-bit states and commuting Ising dynamics; not a novelty claim.

Review clarification (2026-09-06): the graph distinguished here is microscopic.
An emergent public geometry need not reproduce it. Because this example has
frozen public variables, it tests record-based graph identification, not an
evolving public geometry. [Step 2](STEP2.md) moves to nontrivial public dynamics.

## 1. What is being tested

Weak candidate implication:

```text
many independently readable, persistent classical records
    => a preferred spatial interaction structure
```

This implication fails under the definitions below. This does not refute the
stronger hypothesis that autonomous, robust formation of a sufficiently rich
classical world might select locality under additional physical conditions.

## 2. State and records

Take m logical bits, each represented in r >= 3 physical qubits. The total
number of qubits is n = m r, with factors labelled (a,k). The factorization,
copy groups, and Z pointer basis are supplied, not emergent.

Prepare unitarily

\[
|\Psi_0\rangle = 2^{-m/2}\sum_{x\in\{0,1\}^m}
                   \bigotimes_{a=1}^m |x_a\rangle^{\otimes r}.
\]

For example, put the first qubit of each group in |+>, all others in |0>,
then apply controlled-NOT gates along either a path or a star in each group.
These are externally scheduled preparation circuits, not the subsequent
storage Hamiltonian and not an autonomous emergence mechanism.

Regard the first qubit of group a as the source and its r-1 partners as records
of the hypothetical Z measurement outcome X_a. No measurement is performed
in the global dynamics. Each label has entropy H(X_a)=1 bit. In any partner:

\[
\rho_k^{X_a=0}=|0\rangle\langle0|,\qquad
\rho_k^{X_a=1}=|1\rangle\langle1|.
\]

The trace distance is 1, so a local Z readout recovers the bit without error.
The Holevo information is 1 bit and is attained by this readout. For any
0 <= delta < 1, the singleton-record redundancy of each source is r-1.
Readouts agree and do not change pointer populations; this is not a claim
that measurement leaves the global coherent state undisturbed.

There are m independent classical labels, not just one copied bit. Letting
m grow at fixed r gives an extensive number of labels; letting r grow raises
redundancy. Both can grow, but this control does not provide large redundancy
at a fixed nonzero logical-bit density automatically.

## 3. Arbitrary diagonal storage interactions

For any real symmetric coupling matrix with zero diagonal, set (hbar = 1)

\[
H_J=\sum_{i<j}J_{ij}Z_iZ_j.
\]

Every physical Z_i commutes with H_J. On copied codewords, evolution only
changes phases:

\[
|\Psi(t)\rangle=2^{-m/2}\sum_x e^{-itE_J(x)}
                           \bigotimes_a|x_a\rangle^{\otimes r}.
\]

Consequently all Z-record distributions, their distinguishability, and their
persistence are independent of J for every time. Multi-time Z readouts are
also unchanged, in the absence of other interventions. For m=1 even the
entire state is unchanged up to a global phase for every J. For m>1 the full
state can change, but those phases are absent from the public Z records.

Empty, path, star, and complete interaction graphs therefore support the
same record diagnostics. This is a statement about storage after preparation;
an empty Hamiltonian cannot generate these records from a product input.

The exact preservation holds under arbitrary changes of diagonal couplings,
including diagonal local fields. Robustness to noncommuting perturbations
or to preparation error is NOT established.

## 4. Mutual information does not repair the inference

Since r >= 3, tracing to any pair removes all off-diagonal codeword terms.
For distinct qubits i,j:

\[
I(i:j)=\begin{cases}1\ \mathrm{bit},&\text{same copy group},\\
                    0,&\text{different groups}.
       \end{cases}
\]

Thus pair mutual information reveals copy-group membership, not J. Within
a group every pair has identical correlation, whether the storage graph is
a path, star, or dense graph. A distance defined solely as a function of this
mutual information cannot reconstruct their different interaction structure.

This is redundancy from a shared cause, not evidence of direct communication
between every pair. The calculation does not exclude using additional
intervention or temporal data to learn a graph.

## 5. The dynamics are nevertheless distinguishable

Allow quantum X probes outside the public pointer algebra and define

\[
C_{ij}(t)=\frac{1}{4\,2^n}\operatorname{Tr}
  \left([X_i(t),X_j]^\dagger[X_i(t),X_j]\right),\quad i\ne j.
\]

For these commuting ZZ Hamiltonians, directly evaluating the phases gives

\[
C_{ij}(t)=\sin^2(2J_{ij}t)
         =4J_{ij}^2t^2+O(t^4).
\]

Only the i-j term contributes to this commutator; the remaining phase factors
cancel in its squared norm. The short-time response therefore identifies
the nonzero coupling edges even while the public records remain identical.
The absence of multi-edge spreading in this formula is special to commuting
ZZ dynamics: this is NOT a demonstration of generic propagation or a causal
cone, nor is the trace average a state-specific observer capability.

In the checks, each nonempty unweighted graph uses J_ij=A_ij/d_max, so
max_i sum_j |J_ij|=1. The complete graph is not given a growing local
interaction budget. Its individual edges are correspondingly weaker.
No claim about equal operational signaling times follows from edge counts.

## 6. Verification and limits

`record_graph_null.py` computes conditional states, trace distances, Holevo
information, pair mutual information, and exact diagonal-unitary response.
It compares the response to the analytic formula. The tests also compare
against independent dense matrix exponentiation and verify two unitary
preparation circuits.

The scan covers (m,r)=(1,6),(2,3),(2,4), four storage graphs, and five times
from 0 to 9.7 in the declared units. Thus it includes multiple independent
labels and differing system sizes. This checks the implementation, not a
thermodynamic limit; the analytic statements apply for all m >= 1, r >= 3.

At n=8 the graphs have respectively 0,7,7,28 edges. Both nonempty sparse
and dense cases preserve one readable bit in each singleton record, with
three records per logical source. The saved JSON contains all raw summaries
and numerical residuals. `test_record_graph_null.py` is the regression suite.

Executed verification: all 6 regression tests and all 60 scan cases passed.
The largest absolute residual across normalization, record distinguishability,
Holevo information, pair mutual information, and the response formula was
7.8e-16 (NumPy 2.5.1; dense cross-check using SciPy 1.18.0).

| Storage graph (n=8) | Edges | Readable bits per record | Records per source |
| --- | ---: | ---: | ---: |
| Empty | 0 | 1 | 3 |
| Path | 7 | 1 | 3 |
| Star | 7 | 1 | 3 |
| Complete | 28 | 1 | 3 |

Limits that must remain attached to the result:

- Prepared memories are weaker than an autonomously formed classical world.
- The fixed factorization and pointer basis are inputs; no factorization
  search or uniqueness claim has been attempted.
- A complete graph is not an absence of every possible geometry. The result
  concerns failure to select spatial organization in the supplied factors.
- A single finite graph cannot establish low-dimensional scaling.
- Quantum response outside the record algebra can distinguish the models;
  the example is not full operational equivalence for all observers.
- No horizon, metric, Lorentz symmetry, or gravity has been derived.

## 7. Decision

Retire persistence-plus-redundancy, and pair mutual information alone, as
sufficient locality-selection criteria. Retain them as classical-record
diagnostics. Before model building, Step 2 must specify a stronger dynamical
condition and explain why it should distinguish geometric organization from
nongeometric computation. Failure to find such a condition is a legitimate
stopping point, not a reason to add a locality penalty and relabel the result.
