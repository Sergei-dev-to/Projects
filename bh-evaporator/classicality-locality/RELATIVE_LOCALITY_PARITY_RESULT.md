# Relative locality: a native parity-access channel

Date: 2026-09-08. Status: checked short-time candidate extension; priority
unestablished. Not an achieved common origin of records and geometry.

FOLLOW-UP: `RELATIVE_LOCALITY_FLUCTUATION_RESULT.md` now derives and bounds
the unperturbed three-mode finite-time fluctuation limit. Its certified
vacuum parity probability is NOT yet the source-dependent channel below.
The original seed/next-step discussion at the end of this note is historical.

## Why this branch was admitted

The reassessment did NOT find that our old gates universally required
records to cause geometry, or forbade relational receiver algebras. They
already allowed a common cause and suitable relational access. Rewriting
those requirements would not constitute progress.

A source search instead located a relevant model not found by identifiers
or author/title phrases in the saved bh-evaporator Markdown/TeX/Python
audits. Absence from that search is not proof that no earlier chat mentioned it.

[Lee, 1811.07241v4](https://arxiv.org/html/1811.07241), Sections II-VI,
explicitly relates redundant geometric encoding to approximately classical
hopping operators. Its permutation-invariant microscopic Hamiltonian acts
locally on appropriate large-N states. Local initial structure is selected,
not explained; the leading evolution can later destroy it. The paper also
flags the distinct L >> N regime. This is direct prior for the common-
mechanism aspiration, not merely an analogy based on entropy.

[Ji and Hung, 2112.07541v3](https://arxiv.org/html/2112.07541), Sections 2-5,
studies collective-variable propagation and effective light cones in this
framework. Its finite-N operator prescription must not be interchanged
with Lee's flavor-excluded prescription below: they agree at leading order,
not as exact operators. We use Lee's original prescription throughout.

[Jian and Swingle, 2109.03825v1](https://arxiv.org/html/2109.03825),
introduction, detailed overview and beginning Section 2 read, already
distinguishes locality for simple signals from fast propagation of more
complex information. Our general access-dependent-locality framing is
therefore NOT new. The model below does not require chaos for its t=0 result.

Lee's earlier [1803.00556v4](https://arxiv.org/html/1803.00556), introduction,
Section II and beginning III.1 read, engineers induced gravitational dynamics
on a selected subspace. The 2020 follow-up 1912.12291 was located/opened,
but its technical body was not audited in this checkpoint.

## Exact operator and admissible access

Use hbar=1, sites i=1,...,L, flavors a=1,...,N, N>=2:

```
H = -R/(N-1) sum_(i,j) sum_(a!=b) p_i^b p_j^b q_i^a q_j^a
    + U sum_(i,a) (p_i^a)^2
    + lambda/N sum_i [sum_a (q_i^a)^2]^2.
```

The different-flavor operators commute. This is the formally Hermitian
Hamiltonian of Lee's Eq. (5)-(6), not a state-dependent replacement of it.
The oscillator cutoff implementation is a finite Hermitian regulator.
We have not established essential self-adjointness or a cutoff-uniform
long-time continuum limit for this unbounded polynomial Hamiltonian.

At every site prepare N oscillator vacua, with q variance=p variance=1/2.
The oscillator basis defines preparation/readout, not an extra Hamiltonian.
At a source site A encode a bit by choosing identity or

```
V_theta = exp[i theta/2 sum_a (q_A^a)^2].
```

Every other site's initial restriction is EXACTLY unchanged. Source and
receiver are genuine disjoint site factors in the microscopic Hilbert space.
The operation preserves the global flavor permutation/sign-flip symmetry.

At receiver B measure the projector onto at least one flavor having odd
oscillator parity. This is a bounded, site-local, flavor-permutation-invariant
observable, commuting with global flavor sign flips. It preserves the
invariant subspace W used by the finite-N model. No flavor label needs to be
reported. It is not restricted to the O(N)-invariant algebra: exact finite-N
H itself has only the smaller internal symmetry in this construction.

Measuring a subset of k named flavors additionally assumes flavor access.
We use that variant only to expose the resource scaling, not to claim
gauge-invariant distinguishability under a larger symmetry.

## Derivation of the signal

For two sites define K_ab=q^a p^b. The native cross term is

```
H_AB = -2R/(N-1) sum_(a!=b) K_ab(A) K_ab(B).
```

With |ab> denoting one excitation in each of distinct flavors a,b at a site,

```
H_AB |0_A 0_B>
  = R/(N-1) sum_(a<b) |ab>_A |ab>_B.
```

These terms are orthogonal. Onsite terms preserve each individual flavor's
parity and cannot contribute to the receiver's odd-parity tangent. Since
the initial state lies in the kernel of the measured projector P,

```
<P>(t) = t^2 ||P H psi(0)||^2 + O(t^3).
```

For the chirped Gaussian, p psi_theta=(theta+i)q psi_theta, while q's
probability distribution is unchanged. Combining the two flavor orderings
gives the exact two-site coefficient

```
c_N(theta) = R^2 N/[2(N-1)] * (1+theta^2),
Delta p_B(t) = R^2 N/[2(N-1)] * theta^2 * t^2 + O(t^3).
```

This is signalling: it compares two locally prepared inputs under the SAME
H, with identical initial receiver states and one fixed receiver measurement.
It is not an inference from correlations or mutual information alone.
Trace distance of receiver outputs is at least |Delta p_B|. A nonzero
advantage is not a reliable classical record or redundant objectivity.

For L>2 initially independent vacuum sites, unperturbed receiver events
receive orthogonal contributions from each other site. The background rate
is (L-1)c_N(0), while the change caused by one source is still the expression
above. Extra sites do not automatically give clean independent copies.

For a receiver accessing k flavors, count pairs touching its flavor set:

```
c_(N,k)(theta) = R^2 (1+theta^2) k(2N-k-1)/[2(N-1)^2].
```

At fixed theta and k, the signal coefficient is O(k/N). At k=fN it tends
to R^2 theta^2 (f-f^2/2). All-flavor access gives R^2 theta^2/2.
These are limits of Taylor coefficients. Interchanging N->infinity with a
fixed nonzero time requires a separate bound and has NOT been justified.

Full-flavor access here need not be a coherent many-body decoding operation:
one can measure each flavor's parity and classically combine the outcomes.
Moreover, the source-dependent t^2 coefficient of the receiver's TOTAL
oscillator occupation is twice Delta c. The receiver starts in the number
operator's kernel; each cross-site event creates two receiver quanta, and
the onsite contribution is source-independent. This is also numerically
checked. Thus the distinction is not simply "low-degree versus high-degree
observable": an extensive quadratic sum can see the signal with O(1)
absolute resolution, whereas its density divided by N suppresses it.

As a further check on what the saddle omits, at theta=0 the linear entropy
across a cut containing m of L sites has initial coefficient

```
1-Tr(rho_A^2) = R^2 N/(N-1) m(L-m) t^2 + O(t^3).
```

This follows by double-projecting H psi orthogonally to each side's initial
product vector. It is an O(N^0) contribution at fixed L and hence invisible
in an entropy divided by N. It is NOT a contradiction of a leading O(N)
calculation. This cut formula is analytic here, not separately numerically
tested for arbitrary L.

## Resource accounting and a failed shortcut

For the chirp family, the native total-energy change is

```
Delta E = N theta^2 (2U-R)/4.
```

For 2U>R, fixed positive Delta E makes the all-flavor signal coefficient
2R^2 Delta E/[(N-1)(2U-R)], which vanishes as 1/N. A collective receiver
does not by itself establish a fixed-resource counterexample to locality.
This statement is FAMILY-SPECIFIC. Net energy is not a universal control
resource in a Hamiltonian whose spectrum is unbounded below.

To verify that qualification rather than just state it, take a more general
source-only phase exp[i f(s)], s=sum_a q_a^2. In the unchanged Gaussian
position distribution, s has Gamma(shape=N/2, scale=1) law. For a real f,
the same parity calculation and angular averaging give

```
Delta c = 8R^2/[(N-1)(N+2)] E[s^2 f'(s)^2],
Delta kinetic = 4U E[s f'(s)^2],
Delta onsite hopping = -4R/(N+2) E[s^2 f'(s)^2],
Delta potential = 0.
```

For N=4, R=U=1 and f'(s)=b(s-2), these become

```
Delta kinetic = 32 b^2,
Delta onsite hopping = -32 b^2,
Delta E = 0,
Delta c = (64/3) b^2 > 0.
```

This is a source unitary with unchanged mean total energy and unchanged
position distribution but nonzero parity signal. It does not preserve the
full energy distribution, nor does it have zero implementation cost. It
does not establish an all-N finite-resource effect. It prevents us from
promoting the simple chirp scaling into a universal energy-constrained bound.

## Verification

`relative_locality_parity.py` constructs the two-site finite-N Hamiltonian
without collective factorization. `test_relative_locality_parity.py` initially
had ten passing focused tests (0.532 s), then an eleventh total-number test:
Hermiticity; exact vacuum tangent at N=2,3,4;
receiver independence at t=0; chirp cutoff convergence; onsite-term control;
energy accounting; actual unitary short-time response; fragment/resource
scaling; radial/chirp agreement; independent radial quadrature of the
zero-net-energy example.

The two initial test failures were numerical accuracy checks, retained in
the execution history: the energy test needed cutoff12 instead of10; the
short-time test needed t=.00025 instead of stopping at .0005. No analytic
target or error tolerance was relaxed.

Report for theta=.3, R=U=1 (coefficients of t^2, NOT probabilities):

| N | All-flavor signal | One-flavor signal | Delta E |
|---|---:|---:|---:|
| 2 | .090000000 | .090000000 | .045 |
| 4 | .060000000 | .030000000 | .090 |
| 16 | .048000000 | .006000000 | .360 |
| 64 | .045714286 | .001428571 | 1.440 |
| 256 | .045176471 | .000352941 | 5.760 |

At N=2, cutoff10, the unitary measured Delta p/t^2 is .087703477,
.088852815, .089426647 at t=.002,.001,.0005, approaching .09.
The high-N entries above are analytic, not high-N time-evolution simulations.

Final focused regression, including the additional total-number and
fluctuation-seed tests: 12 new tests plus 20 recoil/kernel tests, all 32
pass in 1.436 s. Broad suite not rerun. No live command sessions remain.

## Interpretation, novelty and next test

The positive change in the program is the admission of a native model that
already connects redundant geometric encoding with propagation. The checked
extension asks which physical receiver algebras actually inherit its locality.
It is not another supplied-background metric sensor. But the preparation is
an ultralocal product state, not a formed finite-dimensional space, and no
classical records have yet been dynamically amplified.

Targeted searches found the Ji/Hung follow-up and explicit simple/complex
access prior. The exact finite-N parity coefficient was not located in the
read bodies. That is only a candidate distinction, NOT priority clearance.
No author contact, external publication, new gravity theory, universal
dimensionless transition number or horizon identification is claimed.

### Follow-through: fluctuation seed, not yet a limit theorem

At R=U=lambda=1, let |1_c> be the normalized symmetric sum of states with
one flavor excited once at BOTH sites, and |2_c> the corresponding sum with
two distinct flavors excited at both sites. Direct native matrix elements are

```
<1_c|H|1_c> - <0|H|0> = 3 + 4/N,
<2_c|H|0> = sqrt[N/(2(N-1))].
```

Both are independently tested at N=2,3,4 with cutoff4. They suggest a
large-N cross-site fluctuation oscillator

```
H_fluct = 3 b^dagger b + (b^dagger^2 + b^2)/2,
omega = sqrt(8).
```

The frequency agrees with the known linearized saddle frequency; that part
is not new. IF this oscillator were the controlled fluctuation limit AND
the receiver parity projector converged to its nonvacuum projector, the
unperturbed parity probability would approach

```
1 - [1 + sin(sqrt(8)*t)^2/8]^(-1/2).
```

Neither implication follows from the two tested matrix elements. Couplings
to other excitation sectors, finite-N errors, regulator removal, source
chirp dynamics and observable convergence remain to be controlled. This is
a specific hypothesis for the next calculation, not a reported time curve.

NEXT: establish or refute a controlled finite-time flavor-fluctuation limit
for this SAME Hamiltonian and receiver. The pair-excitation tangent suggests
a collective fluctuation calculation, but that is not yet a derivation.
Track source kinetic/control resources as well as net energy. Only after
that test should we add weak spatial entanglement and compare a real record
channel against the existing saddle propagation cone. Do not relabel the
Taylor coefficient as a finite-time violation, and do not restart a leading-
order cone simulation already done by Lee and Ji/Hung.
