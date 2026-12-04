# A classical invariant mean does not imply vanishing invariant width

Date: 2026-09-07. Verified toy-integral result; priority unestablished.
Not a result for the full IKKT matrix integral or physical decoherence.

## Target and scope

[Asano et al., 2404.14045v3](https://arxiv.org/html/2404.14045v3),
Eqs. (1)-(12), introduce a positive one-vector integral with Lorentz
invariant q=-x0^2+sum_i xi^2 and action S=gamma*(q+1)^2/2. A Gaussian
cutoff exp[-epsilon*(x0^2+sum_i xi^2)] regulates its divergent orbit
volume. Their Eq. (12) gives <q> -> -1 at fixed finite gamma. Their
discussion interprets the cutoff effect as classicalization and contrasts
it with a Lorentz-gauge-fixed definition.

We confirm Eq. (12), but calculate the full invariant distribution at
d=3 spatial dimensions. Its nonzero limiting width prevents reading
that mean-value result as concentration on the classical saddle.
The regulator-dependent difference between definitions is NOT refuted.

## Exact reduction, independent of a saddle approximation

Let r^2=sum_i xi^2 and u=r^2+x0^2. Including both signs of x0 and the
three-dimensional spatial angular integral gives

    d x0 d^3 x = pi sqrt((u+q)/(u-q)) du dq,
    -infinity < q < infinity,  |q| <= u < infinity.

Thus the normalized invariant density is proportional to

    exp[-gamma*(q+1)^2/2] W_epsilon(q),
    W_epsilon(q) = integral_(|q|)^infinity
        exp(-epsilon*u) (u+q)/sqrt(u^2-q^2) du
      = |q| K1(epsilon*|q|) + q K0(epsilon*|q|).

The equality follows from u=|q| cosh(y) and the integral definition of
modified Bessel K. At q=0 use W=1/epsilon by continuity. This integrates
both timelike and spacelike regions; neither is discarded.

For z>0, K1(z)>K0(z)>0, z K1(z)<=1, and z K1(z)->1 as z->0.
Consequently

    0 <= epsilon W_epsilon(q) <= 2,
    epsilon W_epsilon(q) -> 1 for every fixed q.

The Gaussian times any polynomial is integrable. Dominated convergence
therefore controls normalization and every polynomial moment, not only
the location of a formal auxiliary saddle. The limiting distribution is

    p(q) = sqrt(gamma/(2*pi)) exp[-gamma*(q+1)^2/2].

In particular, for every fixed gamma>0,

    <q> -> -1,
    Var(q) -> 1/gamma,
    <(q+1)^4> -> 3/gamma^2,
    <S> -> 1/2.

The action at the classical saddle is zero, whereas its mean in the
regulated limit remains 1/2. Increasing gamma can narrow the invariant
distribution, but removing epsilon at fixed gamma does not do so.

More generally, in this d=3 integral any fixed invariant potential V(q)
with integrable exp[-V(q)] yields limiting density proportional to
exp[-V(q)]. The same bounded-weight argument applies. The cutoff flattens
the leading orbit-volume weight in q; it does not generally select a
delta distribution at the minima of V. Polynomial-moment conclusions
add the corresponding integrability assumption.

## Why the auxiliary variable can still look concentrated

The paper's auxiliary representation contains

    exp[-k^2/(2 gamma) + i k (q+1)].

Integrating k with insertions gives the exact finite-cutoff identities

    <k> = i gamma <q+1>,
    <k^2> = gamma - gamma^2 <(q+1)^2>.

The second includes an essential Gaussian contraction. Therefore
<k^2> -> 0 is consistent with <(q+1)^2> -> 1/gamma, not with its
vanishing. Moreover the auxiliary measure is complex; its second moment
is not the variance of a positive probability distribution. No inference
about physical fluctuations should bypass this insertion identity.

Likewise, shrinking Cartesian displacement around increasingly boosted
configurations need not mean shrinking q: the gradient of q grows with
the boost. Our exact marginal avoids that coordinate ambiguity.

## Numerical checks

Computed using the Bessel weight, checked independently by the substitution
u=|q|+w^2/epsilon in the original radial integral. This quadrature has no
Bessel functions or oscillatory auxiliary measure.

| gamma | epsilon | <q> | Var(q) | <S> |
|---:|---:|---:|---:|---:|
| 2 | .1 | -.87589435 | .51302475 | .52842696 |
| 2 | .001 | -.99684237 | .50025931 | .50026928 |
| 2 | .0001 | -.99957114 | .50002672 | .50002691 |
| 10 | .1 | -.97667193 | .10075206 | .50648129 |
| 10 | .001 | -.99938642 | .10001121 | .50005795 |
| 10 | .0001 | -.99991603 | .10000115 | .50000579 |

Four tests cover independent orbit integration on both signs of q,
weight bounds/limits, moments/normalization, and invalid parameters.
Together with the branching module, eleven focused tests pass in .068 s.

    python -m unittest test_lorentz_invariant_width -v
    python lorentz_invariant_width.py

## Research interpretation

This is a concrete check on an advertised classicalization mechanism,
not merely a request for a different diagnostic. The invariant retains
a finite, explicitly calculable distribution. However a fluctuating
classical ensemble can also have nonzero width: this calculation by
itself establishes neither quantum coherence nor its absence. The toy
integral has no specified preparation, receiver, density matrix, or
record dynamics. It cannot answer the common-origin question as it stands.

Our narrower conclusion is important: "quantum correction to one mean
vanishes" must not be substituted for "physical invariant fluctuations
are eliminated", much less "public classical geometry has formed".
Eq. (12) remains correct. No general criticism of gauge fixing or
noncompact regularization follows. No contact with authors has occurred.

The cited companion reference [6] remains listed as "in preparation" in
the read version. Targeted searches located related talks and subsequent
matrix studies, not a complete priority audit of this marginal result.
Its simplicity is a reason to check prior work, not to declare novelty.

## Geometry-side audit and next action

Read [Anagnostopoulos et al., 2604.25564v1](https://arxiv.org/html/2604.25564v1),
Sections 3-6. The gauge-fixed simulations use finite deformations and
N=32. The large-N and deformation-removal limits remain future work.
Langevin time is explicitly fictitious sampling time. Matrix-eigenvalue
time, geometric expectation values, and sampling convergence are not a
constructed physical unitary record channel. That distinction is our
assessment, not an allegation that the authors identify those times.

Before any matrix simulation, read 2408.04000's matrix regularization
and causality construction alongside 2605.13294's distinction between
noncommutativity and quantum fluctuations. These sources were located,
but their derivations are NOT yet audited. Seek a physical state or
influence-functional construction supporting records in the same model.
Do not stop at covariance suppression, assumed geometry, or stochastic
sampling. If no such construction is available, leave IKKT as a
geometry-side candidate and state precisely what connecting input is
missing. Do not reopen fixed-lattice amplifier sweeps to fill that gap.
