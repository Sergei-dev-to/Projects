# Archive: a one-ended realization of the two-ended Bondi limit

Preserved before the from-scratch rewrite. The original text and audit below
are a research record, not the current presentation. See
[the rewritten note](one_ended_bondi_limit.md) and
[its review](one_ended_bondi_limit_review.md).

Research note, 2026-09-12. This is a conditional construction and limiting
argument, not a new finite-radius conservation law. It replaces the charged
static calibration family as the proposed route to a dynamical comparison.
The manuscript is unchanged.

## 1. Statement of the problem

A two-ended wormhole has an ADM energy and, where null infinity is regular,
a Bondi energy at each end. A handle with both mouths in one asymptotically
flat exterior has only one actual asymptotic end. The question is whether
one-ended geometries can approximate the two-ended source--throat--observer
experiment, including its radiative energy measurement, as the ordinary
exterior connection is moved farther away.

The construction below preserves the experiment rather than prescribing a
static two-mouth metric. Its conclusion is existential: it produces suitable
one-ended realizations of a given two-ended experiment. It does not describe
every one-ended wormhole with a large mouth separation.

Use G=c=1 and signature (-+++). Energy always refers to a specified asymptotic
frame; it is not the Lorentz-invariant norm of the energy-momentum vector.

## 2. Hypotheses

Let (M_infinity, g_infinity, Psi_infinity) be a smooth globally hyperbolic solution of
a fixed Einstein--matter theory, with Cauchy data (Sigma, h, K, Psi_0).
Here Psi denotes all source and lining variables and their required initial
data. Assume:

1. Sigma is connected and has exactly two asymptotically Euclidean ends A
   and B. Their exterior neighborhoods are vacuum and satisfy the falloff
   assumptions of the gluing theorem below. In particular, in end charts,
   h_ij-delta_ij=O(r^-1), K_ij=O(r^-2), with the required derivative decay.
   Both ADM four-momenta are future timelike.
2. The source and exotic support lie in a compact initial region. The theory
   has local existence, geometric uniqueness, and a causal domain-of-dependence
   property. Its matter constraints remain satisfied when identical matter
   data are retained and the distant vacuum gravitational data are changed.
3. The source, throat and measuring regions used below are regular in the
   given solution. The wormhole is traversable during the experiment. Global
   future stability or eternal traversability is not assumed.
4. The observer end A has a regular portion of future null infinity, with a
   fixed Bondi frame and retarded-time interval I=[u_-,u_+]. It is vacuum near
   that portion of null infinity. Initial vacuum falloff alone is NOT a
   substitute for this spacetime assumption.
5. There are smooth, asymptotically round outgoing cuts S_infinity(u,R)
   approaching that portion of null infinity, with Hawking energies converging
   uniformly on I to the corresponding Bondi energy. Sufficiently regular
   Bondi asymptotics, uniform on this compact interval, supply this condition.

Hypothesis 2 is explicit: arbitrary exotic stress tensors do not define a
causal evolution law. For a distributional thin shell, an appropriate shell
evolution and uniqueness result would be needed in place of the smooth-matter
hypothesis. The vacuum gluing construction does not establish that result.

Hypothesis 4 can be replaced by a suitable nonnegative outgoing matter-flux
condition, together with the corresponding asymptotics. The vacuum version
is used here to keep the proposition precise. No energy condition is imposed
on the compact wormhole lining.

## 3. The external gluing input

Theorem 1 of Chrusciel--Corvino--Isenberg [1] takes finitely many vacuum
asymptotically Euclidean ends with timelike ADM four-momenta and constructs
a vacuum exterior with one end and matching prescribed boundary collars.
The collars can have arbitrarily large external separation. The new exterior
is Kerr near spatial infinity and its ADM four-momentum approaches the sum
of the input four-momenta in the chosen frames. The input data need not be
time symmetric.

Use the end-and-collar theorem, not a literal interpretation of separate
complete 'bodies': our two collars belong to the same connected interior.

### Application to a connected wormhole interior

Choose an open retained region P with compact closure, containing the throat,
the source, and all desired initial data. Extend it outward in both ends so
its two outer boundary spheres lie in vacuum and have matching collars.
Apply [1] to the exterior ends beyond those spheres. Attach the resulting
common exterior to the two boundary components of the retained interior,
using the exact collar isometries.

The resulting initial manifold Sigma_P has one end. The old throat remains,
and the new exterior supplies a second, remote route between its sides.
For the usual throat topology this is a one-ended handle. Since the data
agree on open collars, there is no new junction layer there. The source and
lining data are unchanged, and the constraints hold exactly everywhere.

The separation supplied by the construction is measured through the common
exterior, not by the shortest path through the wormhole. Enlarging P and then
increasing the exterior separation gives a sequence whose retained initial
regions exhaust Sigma. No canonical coordinate separation or explicit
separation-versus-error rate is asserted.

This application does not require electrically charged ends, a symmetry
exchanging the mouths, or a static lining. The proof of the gluing theorem
uses small deformations in remote weak-field regions, but the output solves
the full constraints. There is no truncation in source strength or in the
source-induced throat response.

## 4. Exact causal comparison

Let C be a compact spacetime region in the future of Sigma in the given
two-ended solution. Include a neighborhood of the measuring surfaces, and
the source and throat histories relevant to the experiment. Choose P large
enough that

    J^-(C) intersect Sigma is contained in P,

with a margin. The required initial footprint is compact in the globally
hyperbolic seed spacetime. Both ends must be included when taking this causal
past; a signal entering the other mouth can use the throat shortcut.

After exterior gluing, hypothesis 2 identifies the developments on the
domain of dependence of P. Thus an open neighborhood of C has an isometric
copy in the one-ended development, carrying the same matter fields. This
is an application of causal geometric uniqueness [2], not an assertion that
coordinate lapse and shift must agree everywhere.

Only this common domain is required. The glued spacetime need not have a
complete future null infinity or remain regular forever. An event horizon
defined using its remote future is not a local observable whose equality
follows from this argument; actual traversal during the protected experiment
does follow.

Solving the constraints before evolving is essential: finite propagation
does not justify an arbitrary cut-and-paste modification of Cauchy data.

## 5. Surface energy and the null limit

For a spacelike two-sphere S, define Hawking energy by

    E_H(S) = sqrt(|S|/(16 pi))
             [1 - (1/(16 pi)) integral_S H^a H_a dA],

where H^a is its spacetime mean-curvature vector. This is an energy determined
by surface geometry; S need not bound a compact physical interior. It is zero
for round spheres in Minkowski spacetime and equals M for round spheres in
Schwarzschild spacetime.

With appropriate asymptotically round cuts and a fixed asymptotic frame, its
null limit is Bondi energy [3, section 7, especially Remarks 6 and 8 for future
null infinity]. Define the seed's large-radius error

    eta_I(R) = sup_{u in I} |E_H(S_infinity(u,R)) - E_B,A(u)|.

By hypothesis 5, eta_I(R) -> 0. No monotonicity of E_H at finite radius is
assumed. If only convergence at two specified cuts is available, replace the
supremum by the maximum of the two errors; the endpoint conclusion below
still follows.

### Proposition: a controlled one-ended radiative limit

Under hypotheses 1--5, there are one-ended initial data and developments
indexed by n, and measuring spheres S_n(u) for u in I, such that:

    R_n -> infinity,
    E_n(u) := E_H(S_n(u)),
    sup_{u in I} |E_n(u) - E_B,A(u)| -> 0.

The source and lining dynamics in each retained causal region agree exactly
with the given two-ended solution. Exterior separations D_n can be chosen
with R_n/D_n -> 0. This defines a limiting per-mouth energy along the
constructed sequence, not a second ADM or Bondi charge at finite n.

### Proof

Choose an energy tolerance epsilon_n -> 0 and R_n -> infinity such that
eta_I(R_n) < epsilon_n. For each finite R_n the family of surfaces over I
has a compact spacetime neighborhood C_n. Include the relevant source and
throat histories, and enlarge the retained initial region P_n to contain its
full causal footprint. P_n may also be chosen to contain the first n members
of a fixed compact exhaustion of Sigma.

Glue the distant ends outside P_n as in section 3. Increase the exterior
separation, if necessary, so that D_n > n R_n. By section 4, a neighborhood
of every S_infinity(u,R_n), u in I, is isometric to its image S_n(u).
Consequently,

    E_n(u) = E_H(S_infinity(u,R_n)),
    sup_{u in I} |E_n(u) - E_B,A(u)| < epsilon_n.

This proves the proposition. The labels u and the sphere prescriptions are
inherited through the comparison isometry. They are not defined by the
common null infinity of the finite-n spacetime.

The order of choices matters: first choose a finite measuring radius and
time interval, then protect its complete causal past, then glue farther
away. At fixed retarded time, the measurement time grows roughly as R
(with the usual asymptotic corrections). Accordingly P_n must grow too.
The argument does not exchange a fixed-time spatial limit with a null limit,
or infer control at times growing with R from convergence on fixed compact
spacetime sets alone.

## 6. Consequence of Bondi energy loss

In the vacuum observer-end region, write the angular metric in Bondi gauge
as g_AB = R^2 q_AB + R C_AB + O(1), with q_AB the unit-sphere metric and
C_AB its trace-free shear coefficient. With N_AB = partial_u C_AB the Bondi
news (indices raised using q_AB),

    dE_B,A/du = -(1/(32 pi)) integral_{S^2} N_AB N^AB dOmega <= 0.

This is the nonlinear asymptotic energy balance [4]. For u_1<u_2 in I,
the proposition gives

    E_n(u_2)-E_n(u_1)
      <= E_B,A(u_2)-E_B,A(u_1) + 2 epsilon_n
      <= 2 epsilon_n.

The bound holds for every ordered pair on I when uniform convergence is
assumed. Hence no positive energy excursion of amplitude bounded away from
zero survives along these measuring surfaces in the constructed limit.
An exactly periodic limiting Bondi energy must be constant over each period.

The sign uses vacuum at the relevant null infinity, not a positive-mass
theorem or an energy condition at the throat. Negative-energy matter reaching
that null infinity could invalidate it. Conversely, a no-transit condition
at the throat is not used in this proof and should not be advertised as its
load-bearing hypothesis.

## 7. Interpretation and boundaries of the result

This is an exact local-in-spacetime realization plus an asymptotic energy
limit. It is stronger than a static mass-normalization check, but weaker
than exact monopole rigidity at finite separation.

- It starts with an existing two-ended experiment and constructs suitable
  one-ended realizations. It neither proves existence of that seed solution
  nor shows that arbitrary one-ended data belong to the constructed class.
- The measuring radii grow. At a fixed observational radius the Hawking
  energy need not be monotone, even in the two-ended seed. Converting a
  finite-radius orbital or acceleration signal into the asymptotic monopole
  is a separate observable-identification problem.
- The limiting energy can decrease, and its loss rate can depend on source
  motion. The result excludes genuine upward excursions of this energy,
  not every source-induced change.
- A source-induced difference between two energy histories is not itself
  constrained to be monotone. Two decreasing energies can have an oscillating
  difference; see the audit below.
- No uniform all-time statement for a fixed finite separation follows.
  Effects returning through the remote exterior, or observation times that
  increase with that separation, need separate control.
- The gluing can alter remote gravitational radiation. Being Kerr near
  spatial infinity on the initial slice does not establish an eternally
  no-incoming-radiation past. No such alteration can affect the protected
  experiment, but a stronger global scattering condition is not proved.

## 8. Proof audit

This is a second-pass audit of the argument, not an independent review.

### A. Does the cited gluing result require disconnected interiors?

No. Theorem 1 is a statement about exterior ends and their collars. Apply
it to the two disjoint vacuum ends and attach its output to the original
connected interior. All matching occurs in open vacuum neighborhoods.
The connected-interior application is our deduction, not a wormhole theorem
stated by the cited authors. No new throat junction or symmetry is required.

### B. Does causality bypass the gravitational constraints?

No. The constraints are first solved by the gluing theorem. Exact initial
agreement then gives causal agreement under hypothesis 2. This order avoids
assuming that arbitrary remote metric changes are admissible initial data.

### C. Is the null limit still hidden in a spatial limit?

No. Each finite-radius measurement and its growing causal footprint are
protected before the exterior is replaced. This produces a diagonal sequence
of spacetime comparisons. It gives neither a preferred R(D) nor a quantitative
error estimate as a function of mouth separation alone.

The uniform-in-u assertion uses uniform asymptotic control of the FIXED
seed solution. It is not obtained from pointwise convergence by compactness
alone. For just one proposed rise between two cuts, the weaker endpoint
version suffices and avoids this uniformity requirement.

### D. Have an existence statement and a universal rigidity statement been confused?

They would be if the conclusion were stated for all widely separated
one-ended handles. The actual quantifiers are:

    for each admissible two-ended seed and fixed interval I,
    there exists a sequence of one-ended realizations
    with the stated surface-energy limit.

They are NOT:

    for every one-ended handle with sufficiently large mouth separation,
    every per-mouth energy is nonincreasing.

Even within the constructed sequence, the inequality concerns the selected
large spheres, not every finite-radius mass estimator.

### E. Does monotonicity exclude all source-modulated monopole signals?

No. On a finite interval consider the illustrative functions

    E_0(u) = M - alpha u,
    E_1(u) = M - alpha u + beta sin(omega u),
    alpha >= |beta omega|.

Both are nonincreasing, whereas E_1-E_0 oscillates. M can be chosen so both
remain positive on the interval, although positivity is not used in the
proposition. Their loss rates are nonnegative. This is an algebraic test of
the inference, NOT a constructed Einstein--matter or wormhole counterexample.

Thus the result rules out an actual recurring increase of the limiting
energy, not a periodic residual over a secular loss, a periodic loss rate,
or a periodic difference relative to a reference solution. It is not the
Maxwell statement that the charge is independent of source motion whenever
current through the measuring worldtube vanishes.

### F. Which physical inputs remain unproved for the paper's particular model?

The existence of the required two-ended dynamical seed, a causal uniqueness
theory for its lining, and the specified observer-end null asymptotics.
The gluing theorem does not supply these. In particular, an exotic field
that is initially confined but later radiates negative energy to observer
null infinity need not satisfy hypothesis 4.

If the setup requires a globally no-incoming past for every finite-separation
realization, that is another requirement, not a consequence of initial Kerr
asymptotics. For a protected finite experiment the remote past completion is
irrelevant to the local comparison, but the two statements should not be
identified.

### Assessment

The initial-data construction and causal diagonal argument support a
conditional nonlinear realization theorem. The strongest resulting claim
is the exclusion of an upward excursion that survives the prescribed
per-mouth radiative limit. The proof neither establishes full source-motion
independence without throat transfer nor supplies a counterexample to it.
Its specific advance is to remove a topological and limiting obstruction
to comparing one-ended and two-ended experiments.

## References

1. P. T. Chrusciel, J. Corvino and J. Isenberg, *Construction of N-body initial
   data sets in general relativity*, Commun. Math. Phys. 304, 637--647 (2011).
   [Paper and Theorem 1](https://arxiv.org/abs/1004.1355).
2. J. Sbierski, *On the Existence of a Maximal Cauchy Development for the
   Einstein Equations -- a Dezornification*.
   [Geometric Cauchy uniqueness](https://arxiv.org/abs/1309.7591).
   Section 2 explicitly allows the same construction with matter when local
   existence and uniqueness hold. That property for the chosen exotic lining
   remains a hypothesis here.
3. M. Mars and A. Soria, *The asymptotic behaviour of the Hawking energy along
   null asymptotically flat hypersurfaces*.
   [Null surface-energy limits](https://arxiv.org/abs/1506.01545).
4. R. M. Wald and A. Zoupas, *A General Definition of "Conserved Quantities"
   in General Relativity and Other Theories of Gravity*.
   [Asymptotic charges and flux](https://arxiv.org/abs/gr-qc/9911095).
