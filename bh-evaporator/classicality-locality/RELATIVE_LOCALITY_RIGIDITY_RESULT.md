# Conditional response rigidity beyond Gaussian closure

Date: 2026-09-09. A positive order-selection result and a counterperturbation.
This is not a stable-local-phase theorem, an emergent-gravity result, or a
priority-cleared original theorem. The original program remains unmet.

Follow-up: `RELATIVE_LOCALITY_UNIFORM_BOUND.md` now derives an L-independent
finite-window exponential response bound for a weak UNITARY circuit
preparation. It does not yet cover this note's imaginary-time preparation
or uniformly bound the squared-path quotient. The historical limits and
next question below refer to the original order-selection result.

## 1. Question and prior boundary

Does the short-distance hierarchy of actual source-to-receiver response
depend on Lee's Gaussian/bilocal closure, or does it survive microscopic
deformations that invalidate that closure?

Primary sources read: [Lee 1811.07241](https://arxiv.org/html/1811.07241),
Eqs. 5-6, 10, 16-17 and 40, and the locality/melting discussion; and
[Ji and Hung 2112.07541](https://arxiv.org/html/2112.07541), Appendix A.
The correlation-controlled hopping, connected-path generation of bilocal
amplitudes and eventual resonant growth of longer-range connections are
already there. Changing R,U,lambda or reproducing Gaussian cone plots is
not the new test. The relevant extension here is a physical response under
leading-order non-Gaussian dynamics, with its assumptions stated explicitly.

## 2. Perturbation and mean-field dynamics

To the SAME native Lee Hamiltonian add

    delta H = g sum_(i,a) q_(i,a)^4.

Here i labels L microscopic factors and a labels N flavors. This term is
extensive in N, has no preferred neighbor graph, and preserves site and flavor
permutations and both kinds of sign symmetry. It breaks O(N) invariance and
therefore removes the original closed Gaussian evolution at leading order.
For the numerical runs g >= 0; R=U=lambda=1 and hbar=1.

At fixed L and a per-site oscillator cutoff d, use a flavor-product state
|psi>^tensor N and define Q_ij=<q_i q_j>, P_ij=<p_i p_j>. The limiting
energy per flavor is

    e[psi] = U Tr P - R sum_ij Q_ij P_ij
             + lambda sum_i Q_ii^2 + g sum_i <q_i^4>.

Its variational derivative, omitting an irrelevant scalar phase, gives

    i dot psi = h[psi] psi,
    h[psi] = sum_ij [(U delta_ij-R Q_ij) p_i p_j - R P_ij q_i q_j]
             + 2 lambda sum_i Q_ii q_i^2 + g sum_i q_i^4.

We evolve the full one-flavor wavefunction, NOT a Gaussian closure. Q and P
are recomputed from it. Both norm and the nonlinear energy are conserved.
The finite-N expectation on a flavor product differs from N e[psi] by the
native onsite self-contraction: per flavor the correction is

    (lambda/N) sum_i (<q_i^4>-Q_ii^2).

This identification is independently tested against the native finite-N
Cartesian Hamiltonian. After the tensor-product cutoff, the inter-flavor
interactions are bounded two-body mean-field operators. Qualitative
convergence of fixed-flavor marginals follows from the bounded BBGKY
hierarchy: the k-marginal error has a k^2/N source plus an integral involving
the (k+1)-marginal error. Iterating on a sufficiently short time interval
and then concatenating intervals gives convergence at fixed L,d and time.
No convergence RATE or uniform-in-L/d estimate is supplied here. The
bounded-interaction mean-field methodology is established, for example in
[Erdos and Schlein](https://arxiv.org/abs/0804.3774); its continuum potential
theorem is not being asserted directly for the unbounded native model.

## 3. Source, receiver, and initial geometry

Let E be a TREE on the L labels. Prepare the normalized one-flavor state

    psi(epsilon) = Z(epsilon)^(-1/2)
                   exp(sum_(ij in E) epsilon_ij q_i q_j) |0>^tensor L.

The tree and its weak bonds are INITIAL STATE data, not selected dynamically.
At a finite tensor-product cutoff this is a well-defined analytic family.
The corresponding untruncated Gaussian is normalizable for sufficiently
small bonds. Our claims below use the finite regulator.

Act at source a with V_theta=exp(i theta q_a^2/2), then evolve both source
choices with the SAME Hartree equation. At receiver b compare

    S_b(epsilon,t,theta) = <q_b^2>_(theta,t) - <q_b^2>_(0,t).

In the native model this represents a chirp on ALL N source flavors and the
normalized receiver observable (1/N) sum_c q_(b,c)^2. The source budget is
macroscopic in N. It is not a fixed-flavor microscopic source experiment.
The observable is a physical response, not mutual information interpreted
as distance. Its initial difference is zero because source and receiver
operators commute.

## 4. Protected response-order rule

At fixed L,d and any fixed compact time interval, locally around zero bonds,

    S_b = [product_(e in path(a,b)) epsilon_e^2] F_b(epsilon,t,theta,g),

with F_b real analytic in the initial bond parameters. In particular,

    epsilon_e=epsilon  =>  S_b = O(epsilon^(2 distance_E(a,b))).

Proof for every edge e on the unique source-receiver path:

1. Set epsilon_e=0. Initial normalization and state factorize across the cut.
   Each component has even total parity, also after the even source chirp.
   Its one-point q and p expectations vanish. Consequently cross-component
   Q_ij and P_ij vanish and h[psi] splits into INDEPENDENT component generators.
   The source cannot change the receiver dynamics; S_b=0.
2. Apply parity to every site on one side of that cut. All internal bonds
   stay unchanged and only epsilon_e changes sign. The Hartree vector field
   is covariant, while source operation and receiver observable are invariant.
   Hence S_b is even in epsilon_e.
3. The finite-dimensional norm-preserving Hartree flow and normalized initial
   state are real analytic. Vanishing at epsilon_e=0 and evenness require a
   factor epsilon_e^2. Apply this argument to each path edge.

This proof does not require small g or Gaussian evolution. More generally it
survives arbitrary parity-even onsite Hamiltonians at a fixed finite cutoff.
The protected exponent is independent of their detailed parameters; the
coefficient F_b is NOT. The reasoning is a standard parity/connected-cluster
argument applied to this nonlinear evolution, not a novel universal theorem.

Essential hypothesis: disconnected components must evolve autonomously.
Merely preserving product states is insufficient, as the control below shows.
Also use a PER-SITE cutoff. A global total-excitation projection can spoil
the tensor factorization on which the proof relies.

For graphs with cycles, single bridge edges have the same property, but an
arbitrary edge cannot be treated as an independent cut. Do not extend the
simple tree product formula to all graphs without another argument.

## 5. Numerical checks

Three sites in a chain, d=10, t=.3, theta=.3, g=.2:

| epsilon | receiver at distance 1 | receiver at distance 2 |
| --- | --- | --- |
| .02 | -2.2279810076e-5 | -1.6231375688e-8 |
| .04 | -8.9784021019e-5 | -2.6159607647e-7 |
| .08 | -3.7006970428e-4 | -4.3102180581e-6 |

Doubling epsilon at the smaller values multiplies these responses by about
4.03 and 16.12, consistent with orders two and four. These are finite-time
differences, not just a Taylor coefficient in time. Baseline and source
fourth cumulants are of order .06-.08: the state is genuinely non-Gaussian.
At g=0 with the same cutoff, the largest fourth cumulant is around 1e-6.
The saved scan also includes g=0 and .5. It establishes examples, not a
uniform bound on the permitted coefficient.

An additional four-site, d=5 check at g=.2,t=.3,epsilon=.08 gives responses
-3.6236468e-4, -4.1383851e-6, -3.8560069e-8 at distances one, two, three.
This is only a low-cutoff check, not a large-system test.

Cutoff comparison at g=.2,epsilon=.08,t=.3:

| d | distance-2 response |
| --- | --- |
| 6 | -4.1469001456e-6 |
| 8 | -4.2274781494e-6 |
| 10 | -4.3102180581e-6 |
| 12 | -4.3161863022e-6 |
| 14 | -4.3185495244e-6 |
| 16 | -4.3232637593e-6 |

The exponent proof holds for each regulator. This numerical sequence is NOT
a certified regulator-removal bound; in particular the low-cutoff coefficients
shift visibly. No continuum convergence of F_b is claimed.

## 6. A symmetry-preserving failure of the protection

Add instead, or also,

    delta H_density = kappa/[N(L-1)]
                      sum_(i<j,a,b) q_(i,a)^2 q_(j,b)^2.

This preserves the same site/flavor symmetries, is positive for kappa>=0,
and has Kac normalization in L. Its leading Hartree addition is

    delta h = kappa/(L-1) sum_i [sum_(j!=i) Q_jj] q_i^2.

Product states can remain products, but their factors are no longer
autonomous: the frequency at b depends on the source's Q_aa. No cross-block
pair correlation is required. Thus site-sign symmetry and large N alone
do not protect the response-order rule.

For epsilon=0, the oscillator vacuum, and U=R=lambda=1, canonical oscillator
algebra gives for b!=a

    S_b(t) = -kappa theta/[3(L-1)] t^3 + O(t^4).

The onsite g does not enter this leading coefficient. A short derivation:
the vacuum kinetic coefficient U-RQ_ii is 1/2; the chirp changes dot Q_aa(0)
by theta. Hence the extra receiver potential has derivative difference
kappa theta/(L-1). With C_b=<{q_b,p_b}>/2, this gives delta C_b''(0)
=-kappa theta/(L-1) and delta Q_bb'''(0)=-2 kappa theta/(L-1).

At L=3,kappa=.1,theta=.3,g=.2,d=8,t=.01 the measured receiver response is
-4.9992068e-9, against the cubic prediction -5e-9. The exact displayed
coefficient uses continuum canonical identities; finite oscillator
truncations approximate those identities, rather than satisfy them globally.

This effect survives N->infinity at fixed L for the macroscopic source.
It scales as 1/(L-1) per receiver and therefore does NOT establish a nonzero
pointwise thermodynamic signal, or an operational global signal with fixed
readout resources. It does establish failure of the bond-order rule at each
fixed L for arbitrarily weak nonzero kappa.

## 7. What has and has not become more plausible

The positive result removes Gaussian closure as a necessary ingredient for
this particular spatial response hierarchy. It identifies a structural
condition, autonomous block dynamics, preserved by a nontrivial family of
microscopic deformations. The negative control shows that exact symmetries
alone do not enforce that condition. This is conditional perturbative
rigidity, explicitly defined as the order rule above.

It does NOT establish:
- A stable local phase or a Lieb-Robinson bound uniform in L.
- A useful bound at times growing as inverse powers of epsilon.
- Suppression of every quantum probe or collective finite-N channel.
- Uniform oscillator-cutoff removal, or self-adjointness/stability of the
  unbounded native Hamiltonian.
- Selection of the initial geometric state, classical record generation,
  gravitational dynamics, or priority over existing literature.

The existing finite-N parity channels at zero initial bonds are compatible
with this result: the theorem concerns leading Hartree response and a
specified normalized observable. They must not be silently discarded when
claiming a finite-N causal boundary.

The next substantive question is quantitative: can the coefficient F_b be
controlled over a useful interval as L and the oscillator cutoff grow?
Only that could turn the order rule into evidence for a robust local regime.
Do not replace that requirement with more small-chain exponent fits.

## Reproduce

    python relative_locality_rigidity.py --output relative_locality_rigidity_results.json
    python -m unittest test_relative_locality_rigidity

Nine focused tests pass in 3.281 s. Checks include the variational derivative,
native finite-N product energy, conservation, non-Gaussian cumulants, cut
independence, block purity, separate bond-sign invariance, measured exponents,
initial receiver invariance, and the density counterperturbation. No broad
repository suite was rerun. The combined nearby regression is recorded in
the research-program checkpoint.
