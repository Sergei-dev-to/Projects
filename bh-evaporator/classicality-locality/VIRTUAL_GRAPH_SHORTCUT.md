# Virtual graph shortcuts and finite-energy dressing

Date: 2026-09-06. E0: a graph-specific stability obstruction under stated
assumptions. Novelty of the application is unestablished; the underlying
cotunnelling principle is known. No public-record or emergent-spacetime
theorem follows from this calculation.

## Question

Can matter-induced orthogonality of different link configurations replace
an imposed rule forbidding distant graph changes? A necessary check is
whether suppressing real link changes also removes virtual link-mediated
transport. It does not in the bounded model below.

The microscopic starting point is the pair/edge conversion in
[Hamma et al., 0911.5075](https://arxiv.org/html/0911.5075), sections II-III.
Their final model multiplies this conversion by a short-path operator. We
remove that factor on candidate links to test whether dressing could do its
job. We retain hard-core matter and the conserved matter-plus-edge charge;
replacing conversion by an independent edge sigma_x would change the model.

The background neighbourhoods used here are supplied. This tests stability
of a proposed local phase, not its emergence from a nongeometric state.

## Exact finite sector

Take background bonds 0--1 and 2--3 and a candidate edge e=(1,2):

```
H = Delta*n_e
    - J*(b0^dagger*b1 + b2^dagger*b3 + h.c.)
    - J*n_e*(b1^dagger*b2 + h.c.)
    + k*(sigma_e^+*b1*b2 + h.c.).

Q = sum_i n_i + 2*n_e;  [H,Q]=0.
```

Delta is the net pair-to-edge energy cost, including the matter chemical
potential. It is specified directly to avoid the different spin/Pauli
normalizations in the original paper. All operators above are ordinary
unitary Hamiltonian couplings. No measurement or stochastic rule is added.

Two preliminary controls matter:

1. In Q=2, the edge-on sector has zero matter particles. The conditional
   hopping annihilates it. The second-order correction is a density term,
   not an immediate hopping shortcut.
2. With uniform costs, the sum over all absent links of n_i*n_j is
   N_b*(N_b-1)/2 minus the sum over background bonds. In a fixed-N_b sector,
   the first term is a constant. It would be incorrect to identify that
   uniform term alone as nonlocal signalling. This is a sector identity,
   not a claim that every higher-order correction cancels.

In Q=3, an allowed process exists:

```
off; particles {0,1,2}
 -> create edge 1--2, consume particles 1 and 2
 -> on; particle 0
 -> hop 0 -> 1 -> 2 -> 3
 -> destroy edge, create particles 1 and 2
 -> off; particles {1,2,3}.
```

The edge returns to its original state but matter has crossed between the
two background components. The process uses two conversions and three
hops. Direct powers of the independently constructed full Hamiltonian give
zero matrix elements through H^4 and -k^2*J^3 for H^5 between these states.

Let P retain all edge-off states and Qv the edge-on sector. The exact
energy-dependent Feshbach self-energy is

```
Sigma(E) = P H Qv (E-Qv H Qv)^(-1) Qv H P.
```

In Q=3 the virtual sector is a one-particle four-site chain. Thus the
off-diagonal kernel for the process above is exactly

```
K(E) = -k^2*J^3 / [z^4-3*J^2*z^2+J^4],  z=Delta-E,
z > ((1+sqrt(5))/2)*J.
```

In particular K(0) = -k^2*J^3/Delta^4 + O(k^2*J^5/Delta^6).
This is an elastic self-energy matrix element, not a probability or rate.
Its energy dependence must be retained in spectral/dynamical predictions.
For small k the lower off-sector doublet splitting is |K(-J)|+O(k^4),
independently checked by full diagonalization.

Adding all four candidate bridges between the two dimers does not cancel
the term: the cross-component self-energy block has four equal negative
entries. Its symmetric-channel matrix element survives. Antisymmetric
channels can be dark; this is not a claim about every input state.

## A physical readout, not only a matrix element

Prepare the same edge-off state with particles {0,1,2}. A sender chooses
whether to retain the background hopping on 0--1. A receiver measures
whether both sites 2 and 3 are occupied. This readout concerns matter only;
it does not require observing the candidate edge.

For Delta=5, J=1, k=.1 and T=pi/|K(-J)|, exact unitary evolution gives
receiver probability greater than .4 when the sender bond is on, and zero
when it is off. The latter is protected by the disconnected invariant
subspace, not an approximate small number. Tests check the numerical zero.

The candidate edge is only weakly occupied throughout this experiment.
The retained spectrum lies below J, the virtual spectrum above
Delta-phi*J, where phi=(1+sqrt(5))/2, and the coupling norm is k.
The Sylvester equation for the low spectral subspace bounds its angle to P
by k/d, with d=Delta-(phi+1)*J. Unitary evolution of any initial state in P
therefore obeys

```
P(edge on at t) <= 4*k^2/d^2 < .0071, for every t.
```

The calculation thus distinguishes small edge occupancy from small
accumulated communication. This is a supplied two-neighbourhood model,
not a claim of superluminal transport in an independently derived metric.

## Connected backgrounds and separation

The kernel result is not confined to disconnected dimers. Take any
bounded-degree nonnegative background adjacency A, with background bonds
a--i and j--b, and add the candidate i--j. Let A_+ include that edge.
Keep three particles: the retained states contain i,j and respectively a
or b. The virtual sector again contains one particle. For z>J*||A_+||,

```
K_ba(E) = -k^2 * [(z*I-J*A_+)^(-1)]_ba.
(z*I-J*A_+)^(-1) = sum_{m>=0} J^m*A_+^m/z^(m+1).
```

All terms in this walk expansion are nonnegative. The three-step walk
a--i--j--b consequently proves

```
|K_ba(E)| >= k^2*J^3/z^4,
```

independent of the original background distance from a to b. The bound
uses unfrustrated hopping signs; destructive interference is a possible
loophole outside these assumptions.

Tests on connected chains of 8,16,32,64 vertices confirm this floor. The
control retains pair conversion but disables the candidate's conditional
hopping: the corresponding resolvent entry then decays with chain length.
A separate full charge-sector calculation checks the reduced one-particle
formula. The chain calculation is a kernel/low-energy test, not a full
many-link Lieb-Robinson theorem or a derivation of a finite signalling time
uniform in arbitrary graph size.

## Why ground-state orthogonality is insufficient

Add a conditional matter bath: H_B,0 on an off link and H_B,1 on an on link.
Initially it is in a ground state |g0> of H_B,0 with energy E_B,0. During
the virtual excursion it interacts with the link, but not directly with
the travelling hard-core particle. This factorization is an assumption.
Spectator species with conditional hopping are one realization; a general
interacting finite-density bath need not factorize this way.

Let mu be the positive normalized spectral measure of H_B,1-E_B,0 in
|g0>. For the four-site chain the EXACT elastic bath matrix element is

```
K_B(E) = -k^2*J^3 * integral dmu(epsilon)
          / [(Delta_bare+epsilon-E)^4
             -3*J^2*(Delta_bare+epsilon-E)^2+J^4].
```

Assume the whole virtual spectrum remains above the energy of interest.
Write E_B,1 for the bottom of the on-bath spectrum,
Delta=Delta_bare+E_B,1-E_B,0, and
lambda=<g0|H_B,1|g0>-E_B,1 >= 0. For E=0 and Delta>phi*J,
positivity and Jensen's inequality give

```
|K_B(0)| >= k^2*J^3 * integral dmu(epsilon)/(Delta_bare+epsilon)^4
         >= k^2*J^3/(Delta+lambda)^4.
```

Discarding all excited on-bath states and multiplying the bare kernel by
|<g1|g0>|^2 is therefore wrong. That single overlap may vanish while the
normalized spectral weight remains at finite excitation energy. The same
positive-walk bound applies on the connected backgrounds above, with the
stronger degree-based gap condition.

For H_B,1=H_B,0+V and ||V||<=v, one has

```
Delta+lambda = Delta_bare+<g0|V|g0> <= Delta_bare+v,
|K_B(0)| >= k^2*J^3/(Delta_bare+v)^4.
```

This is uniform in bath size and candidate separation when v is uniform
and Delta_bare-v stays above the virtual hopping band. For M species of
fermions with conditional perturbation

```
V = -t_B*sum_flavours (c_i^dagger*c_j + h.c.),
||V|| <= M*|t_B|,
```

the required bound holds without assuming a free bath internally. A finite
free-fermion test uses Jordan-Wigner operators and checks the spectral
measure and this bound for several endpoint separations. Increasing the
number of coupled species without bound changes the resource assumption.

## Solvable infrared example

An independent-boson bath with spectral density eta*omega*exp(-omega/omega_c)
has vanishing conditional ground-state overlap as the infrared cutoff goes
to zero, but finite reorganization energy lambda=eta*omega_c. Ground-state
overlaps are understood at finite cutoff followed by the limit; a normalizable
on-bath ground vector need not exist in the off-bath Fock representation at
zero cutoff. With the usual energy shift making the on-bath spectral
threshold zero, its vacuum
quench measure is Gamma(eta, scale=omega_c). Hence

```
<0|exp(-s*H_B,1)|0> = (1+omega_c*s)^(-eta),
E[(Delta+epsilon)^(-4)]
 = (1/6)*integral_0^infinity ds s^3*exp(-Delta*s)*(1+omega_c*s)^(-eta).
```

This integral stays positive for every finite eta. It is bounded below by
(Delta+eta*omega_c)^(-4). For Delta=5, J=1, k=.1, omega_c=1:

| eta | exact kernel magnitude | finite-energy lower bound | ground overlap squared at IR cutoff 1e-12 |
|---:|---:|---:|---:|
| 0 | 1.8148820e-5 | 1.6000000e-5 | 1 |
| .5 | 1.3591201e-5 | 1.0928215e-5 | 1.3345683e-6 |
| 2 | 6.1221189e-6 | 4.1649313e-6 | 3.1722190e-24 |
| 10 | 3.1000473e-7 | 1.9753086e-7 | 3.2122977e-118 |

The kernel column uses the continuum IR limit; the overlap column uses the
stated finite cutoff to illustrate its approach to zero. This is not a
claim of a measured record count in that bath.

## Prior art and what remains

- [Koch/von Oppen/Andreev, cond-mat/0606512](https://arxiv.org/html/cond-mat/0606512),
  section IV.1 and appendix C: direct prior for cotunnelling through excited
  intermediate states surviving a much stronger suppression of sequential
  transitions. The general physical principle here is not new.
- [Caravelli/Markopoulou, 1201.3206](https://arxiv.org/html/1201.3206), sections
  III-IV: direct graphity prior on nonlocal quantum links. Their propagation
  calculation uses a fixed graph state, a Born factorization, and an inserted
  length distribution. We have not identified the finite-energy kernel
  bound there; this is not a full priority clearance.
- [Konopka/Markopoulou/Severini, 0801.0861](https://arxiv.org/html/0801.0861)
  and [Wilkinson/Greentree, 1506.07588](https://arxiv.org/pdf/1506.07588):
  local geometry requires nontrivial graph energetics; the latter finds
  disconnected competitors and adds hypervalence. These papers do not make
  public records the demonstrated source of their locality restrictions.

The result disqualifies one proposed shortcut: finite-energy orthogonality
alone cannot delete this virtual transport kernel. It does NOT establish
that records and geometry cannot co-emerge. We have not computed redundant
records in the dynamical graph, a stable many-link phase, or a continuum
causal metric. The physically relevant many-link normalization also remains
open: if k depends on system size, so does this lower bound. Kac scaling can
make an individual long-range amplitude vanish without making the sum of
many such channels irrelevant. Both limits and allowed receiver sizes must
be checked before asserting an obstruction to operational locality.

The next calculation must address that many-link/finite-access issue, not
start another independent-oscillator sweep. A zero-overlap plot is no longer
an acceptable locality diagnostic.

## Reproduction

```
python -m unittest test_virtual_graph_shortcut -v
python virtual_graph_shortcut.py
```

Ten tests check an independently built full spin Hamiltonian, conserved
charge, the blocked two-particle control, exact virtual paths and kernels,
low-energy spectral splitting, a matter-only causal readout, connected
backgrounds, a finite bath resolvent, fermionic conditional hopping, and
the infrared spectral integral. All are controls under the assumptions
above, not substitutes for the outstanding common-emergence requirements.
