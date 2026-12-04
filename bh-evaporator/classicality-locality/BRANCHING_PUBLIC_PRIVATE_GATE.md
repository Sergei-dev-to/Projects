# Branching amplification: public event, retained quantum input

Date: 2026-09-07. Goal ACTIVE and unmet.

## Decision

The nonminimal fermion amplifier passes a limited public-record test.
It does not derive its lattice, causal organization, a gravitational
horizon, or a universal size threshold. Stop further size/time sweeps as
the main research direction. Retain the calculation as an operational
benchmark, with research priority unestablished.

The useful distinction is between amplification, reliable event detection,
and local loss of input quantum information. They are different tests.
The general amplification/scrambling connection is already published.

## Model and exact detection effect

Use [Lian, 2208.10509v2](https://arxiv.org/html/2208.10509v2), at zero
disorder, with N fermion modes on each of M supplied lattice sites:

    H = sum J_(m,l)^(ijk) c_(m+1,i)^dag c_(m+1,j)^dag
            c_(m+1,k)^dag c_(m,l) + h.c. + mu sum_m n_m,
    E |J_(m,l)^(ijk)|^2 = J^2 / binom(N,3),  i<j<k.

Samples are independent complex Gaussians; do not renormalize each
realization. Set J=1 and hbar=1. Inject one particle in any normalized
superposition v of the N input modes. Weighted charge

    Q = sum_(m=0)^(M-1) 3^(M-1-m) n_m = 3^(M-1)

is conserved. Evolve the entire injection isometry V(t), not just one
input vector. Compare the active branch with the inert chain vacuum.
A passive spectator carrying the same weighted charge can supply a
fixed-total-charge dual-rail preparation; it is not part of a layer
receiver. No claim that the two chain branches have equal local charge.

For a physical layer F, define E_F(t)=V(t)^dag P_(F empty) V(t).
Positive charge weights imply that its active reduced state has no
vacuum/nonvacuum coherence. Therefore the fixed detector "empty or not"
is Helstrom-optimal for every input v, with equal-prior error

    error_F(v,t) = v^dag E_F(t) v / 2.

Worst-input error is lambda_max(E_F)/2. If observation time is a uniform
draw from a specified discrete grid, average E_F BEFORE maximizing over
v. This is not a continuous-time or persistent-record theorem. Mean
occupation alone only bounds detection probability:

    <n_F>/N <= P(n_F>0) <= min(1,<n_F>).

The joint active-branch failure is the probability that ANY downstream
layer is empty. It is not a product of single-layer failures.

## Finite results

M=4, seed11, mu=.2, late sampled window [30,60]. N=4,5,6 use spacing .5;
N=7 uses spacing 1. Entries are worst-input equal-prior layer errors.

| N | Sector dimension | Layer 1 | Layer 2 | Layer 3 |
|---|---:|---:|---:|---:|
| 4 | 176 | .484824 | .490269 | .493410 |
| 5 | 1165 | .145876 | .217375 | .333875 |
| 6 | 5732 | .064946 | .110647 | .170134 |
| 7 | 24157 | .014339 | .031685 | .060440 |

At N=7 the first two downstream layers each read the event with error
below .05 for EVERY initial mode superposition in this observation
protocol. At t=60 alone the corresponding errors are .013107, .034317,
.059294. The third layer passes for input mode0 (.042687) but not for
the worst input. Thus choosing one favorable input overstates robustness.

The N=7 late joint active failure is .121735 in the worst input and
.095968 for mode0. At t=60 these are .120084 and .086173. These are
conditional active failures, not equal-prior discrimination errors.

Controls: N=5 seeds23 and47 still fail the .05 all-input test. Raising
mu to .8 also fails for all three checked seeds. No monotonicity theorem
is inferred from these finite coherent samples. Halving time spacing
at N=5 changes worst errors from (.145876,.217375,.333875) to
(.145911,.217035,.333628). A later [60,120] window gives
(.145018,.213683,.327509). None establishes infinite-time behavior.

At N=3 the first conversion has two exact dark input directions. For a
two-site singular channel with coupling singular value s, transfer is

    s^2/(s^2+mu^2) sin^2(sqrt(s^2+mu^2) t).

N>=4 generically removes this particular rank obstruction; that does
not establish reliable many-layer detection or a universal transition.

## What stays private?

Entangle the N-dimensional input mode with an external reference R and
calculate the normalized Choi marginal on R and each physical layer.
At t=60, seed11, mu=.2, the quantum mutual informations in bits are:

| N | Source layer | Layer 1 | Layer 2 | Layer 3 |
|---|---:|---:|---:|---:|
| 5 | .632402 | 2.114764 | .858778 | .191043 |
| 7 | .046778 | .314741 | .552640 | .654732 |

The event bit is becoming readable while individual layers retain much
less than the global 2 log2(N) reference information. However, none of
these downstream marginals is exactly decoupled. This calculation is
not a worst-case diamond-norm privacy certificate, quantum-capacity
calculation, or proof that the information is inaccessible to all small
unions of layers. MI is not accessible classical information. Global
preservation follows from isometry and is not an original result.

The private input-mode degree of freedom is also distinct from the
relative phase between active and passive event branches. We have not
silently replaced one privacy question by the other.

## Primary-source comparison

- Lian's Sections II and VI already supply the detector interpretation,
  conserved charge, branching dynamics, and occupation-based analysis.
  The Hamiltonian and its claimed breakdown threshold are prior work.
- [Hu et al., 2206.14029v1](https://arxiv.org/html/2206.14029v1), Sections
  II-III, explicitly engineer unitary cat-state amplification on a
  supplied tree, including a layer-by-layer pulse protocol. This is
  not spontaneous locality generation.
- [Liu et al., 2208.14183v1](https://arxiv.org/html/2208.14183v1), Sections
  II and IV-V, already study unitary photodetector scrambling, recurrence,
  disorder, and a local Holevo-information diagnostic. Their discussion
  acknowledges that the model does not solve collapse. We do not adopt
  OTOC suppression or their interpretive arguments as a record proof.

The above section readings were completed, not inferred solely from
abstracts. All-input full-counting and reference marginals are additional
calculations here, but no exhaustive priority claim has been made.

## Reproduction and verification

    python -m unittest test_branching_record_gate -v
    python branching_record_gate.py --modes 7 --sites 4 --seed 11 --mu .2 --stop 60 --samples 61

For the reference test, call sample_dynamics(7,4,11,.2,60,2), then
reference_fragment_state on states[-1] for each layer, followed by
reference_information(rho,7). The two-point run evaluates the endpoint,
not a time-averaged channel.

Seven independent tests check charge/basis enumeration, Jordan-Wigner
fermion signs, dense evolution, singular channels, reduced-density
Helstrom errors, effect ordering, and Choi normalization/complementary
mutual information. The N=7 endpoint isometry error is 1.78e-14.

## Next question

Leave fixed-lattice amplification here. Audit Lorentzian IKKT claims of
simultaneous classical spacetime emergence, starting with the explicitly
identified regulator-induced classicalization in 2404.14045v3 and its
gauge-fixed continuation 2604.25564v1. These are sources to examine,
not results endorsed by this note. The immediate test is whether the
model gives a physical record/state construction rather than only a
stationary-phase configuration or a Monte Carlo sampling history.
No new IKKT simulation is justified until that distinction is settled.
