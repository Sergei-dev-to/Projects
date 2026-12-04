# Step 2: fresh records and nontrivial public dynamics

Date: 2026-09-06

Status: analytic unitary collision-model benchmark and finite-size checks
completed. No claim of a new physical mechanism, emergent locality, a sharp
transition, or gravity. The model is a control with a declared environment,
pointer basis, pulse schedule, and population-transfer graph.

## 1. Question carried forward from the review

Step 1 stored prepared records. It did not produce an evolving classical
description. Also, reconstructing a microscopic graph is not our goal:
different quantum substrates may legitimately have the same public dynamics.

Here the diagnostic is instead:

> Can records be produced repeatedly by a unitary system while its readable
> variables evolve nontrivially? Can those effective dynamics be local even
> when some microscopic interactions are dense? Which assumptions make this
> happen, and which changes destroy it?

We test this in a standard repeated-interaction construction. Its use is to
separate obligations, not to infer that arbitrary quantum systems behave so.

## 2. Fully unitary model and resource ledger

System: n qubits with occupations N_i=(1-Z_i)/2. At each round use a fresh
layer of r record qubits per system qubit, initially all |0>. Retain every old
layer; do not measure, reset, discard physically, or postselect it. For any
specified finite number of rounds, all these ancillas can be present in the
initial pure state of one larger system.

One externally scheduled round has three parts:

\[
V=\exp(-i\delta H_{\rm hop}),\qquad
H_{\rm hop}=\sum_{i<j}J_{ij}(X_iX_j+Y_iY_j)/2;
\]

\[
D=\exp(-i\kappa K),\qquad K=\sum_{i<j}g_{ij}Z_iZ_j;
\]

then a writer controlled by each occupation, acting independently on its r
new ancillas. The full system pulse is U=DV. For each ancilla the writer is

\[
W_i=|0\rangle\langle0|_i\otimes I
       +|1\rangle\langle1|_i\otimes R(\theta),\quad
R(\theta)=\begin{pmatrix}\cos\theta&-\sin\theta\\
                              \sin\theta&\cos\theta\end{pmatrix}.
\]

This is a unitary controlled rotation, not a collapse operation. The reduced
channel below follows by tracing ancillas mathematically. Explicit small
purifications are checked against it, including two rounds and unchanged
old-record marginal states.

Supplied resources/assumptions:

- The qubit tensor factors and occupation-sensitive writer select the public
  algebra. We have not selected factors from an abstract Hamiltonian.
- The system-only starting states in the trajectory scan are computational
  basis states, not pre-recorded memories. New records arise each round.
- The fresh ancillas, their low entropy, and their subsequent isolation are
  resources. Record stability follows from isolation, not error correction.
- Each round consumes nr new ancillas: raising r increases the resource cost.
  It also increases total writer interaction strength/time unless parallel
  resources are supplied. We do not compare different r at fixed total cost.
- The hopping and phase couplings are each normalized to maximum incident
  absolute strength 1. This matches per-site budgets within each interaction
  type, not the total duration/cost of all models and writer settings.
- The pulse order and clock are external inputs. This is not a closed,
  time-independent autonomous Hamiltonian implementation.

## 3. Exact reduced dynamics and record accessibility

For computational bitstrings x,y the fresh conditional record states obey

\[
\langle E_y|E_x\rangle=(\cos\theta)^{r d_H(x,y)},
\]

where d_H is Hamming distance. Thus the exact reduced map is

\[
\rho_{t+1}(x,y)=
 (U\rho_tU^\dagger)_{xy}(\cos\theta)^{r d_H(x,y)}.
\]

At theta=0 nothing is recorded. At theta=pi/2 each fresh ancilla perfectly
distinguishes its source occupation. There are r independently readable
records per occupation at that round. Grouping one copy of every occupation
into a fragment gives r copies of the entire classical configuration. Such
a fragment is an algebraic grouping; spatial access to all of it is NOT free
or derived.

For intermediate theta, one ancilla's conditional trace distance for a bit is
sin(theta), with equal-prior optimal readout error (1-sin(theta))/2. Individual
records need not be good just because many of them strongly decohere the
system. Two distinct one-particle positions have pairwise single-fragment
trace distance sqrt(1-cos(theta)^4). That is a binary discrimination quantity,
not a claim about optimal identification among all n positions.

The one-particle trajectories have coherence multiplier
eta=cos(theta)^(2r) after each writer. Other sectors use their actual Hamming
distances. These finite systems exhibit a smooth crossover, not a proven
phase transition or a universal critical size.

There is also a graph-independent finite-time bound in the one-particle
sector. Since every distinct pair of configurations has Hamming distance 2,

\[
\Phi_\eta=\eta\,\operatorname{Ad}_U
             +(1-\eta)\Delta\operatorname{Ad}_U,\qquad
\eta=(\cos\theta)^{2r}.
\]

For any initial density matrix in this sector, contraction of trace distance
and a telescoping comparison give

\[
\tfrac12\|\Phi_\eta^m(\rho)-\Phi_0^m(\rho)\|_1
                 \leq\min(1,m\eta).
\]

The same upper bound holds for population total variation and, by comparing
the two one-round channels, for sensitivity to replacing V by DV. The latter
uses Delta Ad_DV = Delta Ad_V and the same eta in both models. This is a loose
finite-horizon bound, not uniform long-time convergence. It needs no locality
assumption. Outside the one-particle sector the uniform eta mixture formula
does not generally apply because different pairs have different distances.

## 4. Perfect records yield an exact classical process

At perfect recording the post-round state is diagonal. From then on,

\[
p_{t+1}(y)=\sum_x T_{yx}p_t(x),\qquad T_{yx}=|U_{yx}|^2.
\]

The transition matrix is column-stochastic (in fact doubly stochastic). For
an initially diagonal state this holds from the start; an arbitrary coherent
initial state must first pass through a complete recording round.

The probabilities of successive classical readouts are the corresponding
Markov-history probabilities. We verify them directly in the two-round
global pure state, including histories whose occupations change. Perfect
records at a given round concern that round, not occupations at later times.

Stochasticity here is effective. No random trajectory, branch selection, or
fundamental stochastic term was introduced. Quantum information persists in
the larger system and record correlations.

## 5. Public dynamics can ignore dense phase interactions

Because U=DV and D is diagonal,

\[
T_{yx}=|D_{yy}V_{yx}|^2=|V_{yx}|^2.
\]

More strongly, for every input rho, perfect recording gives
Delta(D V rho V^dagger D^dagger)=Delta(V rho V^dagger), where Delta removes
off-diagonal entries. Therefore the system's reduced channel, and pointer
history statistics, are exactly independent of the dense phase pulse.

The same writer that generates public records removes this sensitivity from
the public process. This is a dynamical, restricted form of substrate
independence, not reconstruction of the microscopic graph.

Important limitations:

- This is not equivalence of the global pure states or of coherent access to
  the full environment. Interventions between pulses are also a different
  access protocol.
- With incomplete recording, phases survive to affect later population
  transfer. The trajectory scan measures this sensitivity explicitly.
- Exact cancellation uses separated pulses. Replacing U=DV by
  exp[-i delta(H_hop+0.9 K)] generally changes |U_yx|^2 even with perfect
  records. The control tests this, so exact phase-blindness is not advertised
  as a theorem about generic simultaneous Hamiltonians.

## 6. Nontrivial transport and an independent response diagnostic

For real hopping Hamiltonians, in the weak hopping-pulse limit,

\[
T=I+\delta^2 L+O(\delta^4),\qquad
L_{yx}=|(H_{\rm hop})_{yx}|^2\ (y\ne x),\quad
L_{xx}=-\sum_{y\ne x}L_{yx}.
\]

L describes classical exclusion hopping: an occupied and an empty site
exchange at rate J_ij^2. This statement applies to all occupation sectors,
not just the single-particle visualization. In the rescaled time
s=(number of rounds) delta^2 the limiting mean occupations satisfy

\[
\frac{d\langle N_i\rangle}{ds}
   =\sum_{j\ne i}J_{ij}^2(\langle N_j\rangle-\langle N_i\rangle).
\]

This is an effective transport law. The rescaled clock is essential: holding
physical hopping time fixed while recording arbitrarily often freezes
transport (the Zeno limit). Phase-pulse and writer durations require separate
resource accounting; no physical speed is derived from s.

Instead of reconstructing a graph from equal-time mutual information, we
measure a public occupation response:

\[
A_{ij}=\mathbb E[N_i'\mid\mathrm{prepare}\ N_j=1]
       -\mathbb E[N_i'\mid\mathrm{prepare}\ N_j=0].
\]

Other input bits are uniformly and independently prepared in both cases.
This is an explicit intervention ensemble, not an inference from passive
correlations. A is calculated using the full 2^n-state transition matrix.
Then (A-I)/delta^2 approaches the graph Laplacian with off-diagonal entries
J_ij^2. The same response follows with dense separated phase pulses.

For path hopping this gives one-dimensional local diffusion. For complete
hopping it gives a dense transport law. At finite delta, path transport has
small multistep tails, not an exact nearest-neighbor transition matrix.
Neither diffusive transport nor a finite interaction graph gives Lorentzian
causality or a gravitational horizon.

## 7. Executed results

Using n=5, delta=0.4, two copies per occupation per round, and 12 rounds,
starting with one excitation at the leftmost site:

| theta/pi | Single-bit record trace distance | Max TV from perfect-record Markov model, dressed path | Max bare/dressed path TV |
| ---: | ---: | ---: | ---: |
| 0 | 0 | 0.640499 | 0.533480 |
| 0.125 | 0.382683 | 0.337719 | 0.082543 |
| 0.25 | 0.707107 | 0.103740 | 0.004369 |
| 0.375 | 0.923880 | 0.008382 | 0.000201 |
| 0.5 | 1 | numerical zero | numerical zero |

TV is half the L1 difference of position distributions, maximized over the
12 rounds. It is not trace distance of full quantum states. Deviations from
this population-only Markov model do not exclude every classical model with
hidden variables or memory. The monotonic pattern is observed for this scan,
not asserted universally.

For n=5 path hopping, the fraction of off-diagonal public response outside
the supplied path edges decreases from 0.0075494 at delta=0.4 to 0.0001172
at delta=0.05. The response-generator max error falls from 0.0147818 to
0.0002343, consistent with the derived quadratic convergence.

Negative control: interpolate the hopping itself as
J(epsilon)=(1-epsilon)J_path+epsilon J_complete, retaining the incident
strength bound. Perfect recording remains perfect throughout. Non-path
classical rates are (epsilon/(n-1))^2, not zero. For n=5:

| epsilon | Fraction of generator's off-diagonal rates outside path |
| ---: | ---: |
| 0 | 0 |
| 0.1 | 0.004138 |
| 0.2 | 0.018182 |
| 0.5 | 0.142857 |
| 1 | 0.6 |

Recording suppresses phase-sensitive interference, not arbitrary nonlocal
population transfer. The last row is fully connected classical hopping,
not imperfect classicality.

Verification: 11 new tests plus all 6 Step 1 tests pass. The scan includes
24 size/graph/pulse cases, 45 recording trajectories, and 6 dense-hopping
controls. Independent checks include Pauli-matrix Hamiltonians, actual
controlled-rotation unitaries, two-round global purifications, old-record
persistence, changing history probabilities, and generator convergence.
Raw output is in `dynamic_results.json`.

## 8. Relation to the aspiration and next decision

Obtained: a globally unitary mechanism that generates fresh redundant
classical records, nontrivial effective population dynamics, and hiding of
some dense microscopic phase interactions from that dynamics.

Not obtained: selection of the subsystem decomposition, writer coupling,
low-entropy environment, sparse population-transfer pattern, dimension,
metric, causal spacetime, or gravitational response. In particular, the
classicality mechanism does not prefer path hopping over complete hopping.
The spatial organization of the successful control was supplied in H_hop.

The useful refinement is therefore:

> A local public world need not require every microscopic interaction to
> be local. But some mechanism must constrain the transitions between
> public states, not just make those states readable and remove phases.

Next decision: identify an independently motivated way to select or protect
spatially organized public transitions together with the public algebra.
Do not add a sparsity penalty to the record score and call this emergence.
Do not scale up this collision model as though more rounds or qubits alone
would answer that selection question. An autonomous implementation would
remove a different supplied assumption, but would not by itself solve it.

## 9. Prior art and reproduction

These are standard mechanisms used as an explicit diagnostic, not a new
proposal for quantum gravity. Primary-source abstracts checked 2026-09-06:

- [Ciccarello et al., Quantum collision models](https://arxiv.org/abs/2106.11974):
  repeated unitary system-ancilla interactions as microscopic models of
  reduced open-system dynamics.
- [Campbell et al., Collisional unfolding of quantum Darwinism](https://arxiv.org/abs/1901.03335):
  record objectivity studied with unitary collision models; decoherence
  alone does not guarantee the required environmental information structure.
- [Znidaric, Large-deviation statistics of a diffusive quantum spin chain](https://arxiv.org/abs/1401.7341):
  dephased XX transport and connections to classical exclusion physics.
  Its continuous, boundary-driven setup is not the finite pulse protocol
  calculated here.

From the repository root:

```powershell
python -m unittest discover -s bh-evaporator/classicality-locality -p "test_*.py" -v
python bh-evaporator/classicality-locality/dynamic_records.py --output bh-evaporator/classicality-locality/dynamic_results.json
```
