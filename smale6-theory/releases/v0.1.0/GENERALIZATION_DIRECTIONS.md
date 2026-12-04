# Generalizations toward Smale's sixth problem

**Date:** 2026-08-24  
**Status:** theorem-discovery memo; internally stress-tested, but not
specialist-reviewed

## Bottom line

The square-lift argument opens three worthwhile directions.

1. **Add now:** if the Newtonian lower bound is sharp, so that the
   squared-distance curve has degree $8$, its ordinary-distance lift is a
   quartic with rational or elliptic normalization. This turns the first
   surviving case into a finite low-genus classification problem.
2. **Develop as a follow-up theorem:** a $k$-dimensional exceptional
   component has exponentially stronger degree divisibility. In the
   Newtonian case its degree is divisible by $2^{k+1}$ and is at least
   $2^{k+2}$.
3. **Best route toward actual finiteness:** start from Yoccoz's known affine
   reduction, but now combine the quartic zero budget with the full
   distance-only central-configuration equations. In the squarefree rational
   six-body stratum, two marked infinity nodes and at most eight genuine
   collision nodes must globally account for every distance divisor. This is
   a finite exact-cover/residue problem rather than an unbounded diagram
   search.

The first two are clean structural theorems. The third is a research
program, not yet a proof of a new finiteness case.

## 1. Higher-dimensional power-lift theorem

Let $V\subset\mathbb P^N_{\mathbb R}$ be the geometrically integral,
$k$-dimensional Zariski closure of a $k$-dimensional smooth physical
stratum of collision-free, fixed-inertia central configurations with fixed
positive masses. Use the full labelled squared-distance coordinates. For
the homogeneous potential $r^{-\alpha}$, write

\[
  \frac{\alpha}{2}=\frac pq,
  \qquad \gcd(p,q)=1.
\]

Positive root separation at the real generic point gives

\[
  s_e=\tau_e^q\quad\text{in }\mathbb R(V)
\]

for every edge $e$. If $X\to V$ is the normalization, the generic root map
extends to a morphism $g:X\to\mathbb P^N$. One clean extension argument uses
the finite fiber product

\[
  X\times_{\mathbb P^N,\operatorname{Pow}_q}\mathbb P^N:
\]

the generic lift selects an integral component finite and birational over
normal $X$, hence isomorphic to $X$.

Let $D=g(X)$ be the reduced root image and
$A=g^*\mathcal O_{\mathbb P^N}(1)$. Since the original normalization map is
generically one-to-one, so is $g:X\to D$. Therefore

\[
  \deg V=q^k A^k=q^k\deg D.                         \tag{1}
\]

Constancy of the potential excludes $\deg D=1$: on a linear $D$, the
positive functions $\tau_e$ are affine-linear and

\[
  \nabla^2\!\left(\sum_e w_e\tau_e^{-p}\right)
  =p(p+1)\sum_e w_e\tau_e^{-p-2}b_eb_e^T
\]

cannot vanish unless every slope $b_e$ vanishes.

If $q$ is even, fixed inertia gives

\[
  \sum_e w_e y_e^q=MI_0y_0^q.
\]

Thus $y_0=0$ has no real point on $X$. Intersecting this divisor with
$k-1$ general real members of $|A|$ produces a conjugation-invariant
zero-cycle with no real support, so $A^k=\deg D$ is even. The same
positive-pole argument used for the conic case excludes $\deg D=2$: an
integral degree-two $k$-fold is a quadric, the absence of real zeros of
$y_0$ makes its real locus a connected ellipsoid, and its nonreal
hyperplane divisors are irreducible. Pole-sharing therefore forces positive
real proportionality and cannot cancel.

Consequently

\[
  \deg V\ge 2q^k,
\]

and, when $q$ is even,

\[
  2q^k\mid\deg V,
  \qquad
  \deg V\ge4q^k.                                    \tag{2}
\]

For Newtonian gravity, $q=2$:

| component dimension $k$ | divisibility | lower bound |
|---:|---:|---:|
| 1 | $4\mid\deg V$ | $\deg V\ge8$ |
| 2 | $8\mid\deg V$ | $\deg V\ge16$ |
| 3 | $16\mid\deg V$ | $\deg V\ge32$ |

This is a conditional strengthening: a failure of Smale's conjecture may
have only a curve component, so the universal obstruction remains degree
eight. A generic slice of a higher-dimensional component need not carry a
physical real open set, so (2) is not merely the curve theorem applied to a
slice.

The same proof works for a positive finite mixture of rational inverse-power
laws. If the denominators are $q_1,\ldots,q_r$, replace $q$ by
$Q=\operatorname{lcm}(q_1,\ldots,q_r)$. This extension is mathematically
clean but less directly relevant to the Newtonian finiteness problem.

## 2. Classification of the first surviving Newtonian case

Assume the squared-distance curve $C$ has the smallest allowed degree,
$\deg C=8$. Its ordinary-distance image $D$ is birational to $C$ and

\[
  \deg D=4.
\]

It lies on the inertia quadric

\[
  Q:\quad \sum_e w_eY_e^2=MI_0Y_0^2,
\]

whose real quadratic form has signature $(N,1)$. Let
$L=\langle D\rangle\cong\mathbb P^r$.

The curve cannot span a plane. The restriction $Q|_L$ cannot vanish
identically because a Lorentz form contains no real projective line, while
$L$ is real and contains the physical arc. A nonzero conic cannot contain
an integral plane quartic. Hence $r\ge3$. A nondegenerate degree-four curve
spans at most $\mathbb P^4$, so $r=3$ or $4$.

- If $r=4$, $D$ is a rational normal quartic.
- If $r=3$, $Q|_L$ is nondegenerate. Indeed, a radical vector would be null
  and its Lorentz-orthogonal quotient is positive definite, leaving at most
  one real point rather than a real arc. The physical arc makes the
  nondegenerate restriction indefinite, while the ambient Lorentz form has
  negative index one. Thus $Q|_L$ has signature $(3,1)$.
  Over $\mathbb C$ its two rulings are exchanged by conjugation, so a real
  degree-four divisor has type $(2,2)$. It is a smooth elliptic quartic or a
  singular quartic with rational normalization. Equivalently, it is the
  complete intersection of the inertia quadric with one further quadric in
  $\mathbb P^3$.

Therefore a degree-eight counterexample curve has normalization of genus at
most one:

\[
  \deg C=8
  \quad\Longrightarrow\quad
  \widetilde C\text{ is rational or elliptic}.       \tag{3}
\]

The equality case can now be attacked using binary quartics on
$\mathbb P^1$, or a degree-four polarization on an elliptic curve, instead
of an arbitrary projective curve.

## 3. Convex elimination of the metric and the Grassmannian base

Represent a centered configuration by its positive semidefinite Gram form
$B$. Fix its rank-$k$ image $W$, equivalently its labelled affine class. On
the relative interior of this fixed face, squared distances are injective
linear functions of $B$, and

\[
  U(B)=\sum_{i<j}m_im_j\,s_{ij}(B)^{-1/2}
\]

is strictly convex. More explicitly, for a symmetric variation $H$ in the
fixed face,

\[
  \operatorname{Hess}U_B(H,H)
  =\frac34\sum_{i<j}m_im_j\,s_{ij}^{-5/2}
     \bigl(ds_{ij}(H)\bigr)^2>0
\]

unless $H=0$.

A central configuration is critical for $U$ at fixed inertia. It follows
that:

> For fixed positive masses, inertia, dimension, and labelled affine class,
> there is at most one Euclidean congruence class of Newtonian central
> configurations.

The fiber Hessian is positive definite, so the implicit function theorem
locally solves the metric uniquely as $B=B_*(W)$. Central configurations
near the given one are exactly the critical points of the reduced analytic
function

\[
  F(W)=U(B_*(W))
\]

on the appropriate Grassmannian. Thus every degeneracy belonging to a
continuum occurs in an affine-dependency/Grassmannian direction, never in a
pure anisotropic metric direction.

This dovetails with Dias's 2026 Brehm--Wintner--Conley construction. On the
maximal-rank stratum

\[
  \operatorname{rank}S=n-k-1,
\]

$\ker S$ is exactly the mass-weighted augmented configuration row space.
Hence his Grassmannian kernel map is injective on the real normalized
positive central-configuration locus, even though it has
positive-dimensional fibers on the ambient symmetric determinantal
variety. A hypothetical continuum in this stratum must move nontrivially in
the Grassmannian. On a vertically degenerate stratum, $\ker S$ is larger
than the affine row space, so this conclusion does not follow automatically.

The uniqueness statement and the Grassmannian reduction are prior art, not
new theorems. Yoccoz's 1986 manuscript fixes exactly this affine class,
proves strict convexity and properness on each fiber, and reduces the
remaining critical-point problem to an open dense subset of a Grassmannian.
Albouy's account of Yoccoz's ``minimal configurations'' also states that
there is at most one critical point of $U+\lambda I/M$ in the class, and
Chenciner supplies the later intrinsic-inertia formulation.

What appears to be new is only the narrower 2026 bridge: on Dias's maximal
BWC stratum, $\ker S$ is exactly the same mass-weighted augmented affine
plane used by the older reduction. Hence the old uniqueness result makes
Dias's kernel map injective on the positive physical
central-configuration locus. In Dias's coordinates its fixed-mass target is
the Schubert variety

\[
  \{W:m\in W\}\cong\operatorname{Gr}(k,n-1).
\]

For planar six-body configurations this is $\operatorname{Gr}(2,5)$ of
dimension $6$, rather than the unrestricted $\operatorname{Gr}(3,6)$ of
dimension $9$. The six-dimensional affine reduction is already Yoccoz's;
the candidate new observation is its identification with, and injectivity
consequence for, Dias's BWC map.

### A bounded Pluecker degree in the equality case

There is a quantitative line-bundle version of this comparison. Assume the
generic planar six-body point has maximal BWC rank three, and let

\[
  \mathcal B=\Phi^*\mathcal O_{\operatorname{Gr}(2,5)}(1).
\]

The homogenized centered Gram matrix has entries in $\mathcal A^2$, because
they are linear combinations of the squared sections $y_e^2$. Its
$2\times2$ minors are therefore sections of $\mathcal A^4$. On the rank-two
locus these minors factor as pairwise products of the affine Pluecker
coordinates. If $E_{\rm Gram}$ is their common base divisor on the
normalization, removing that factor gives

\[
  \mathcal B^2
    \cong \mathcal A^4(-E_{\rm Gram}).              \tag{4}
\]

For a degree-eight squared-distance curve, $\deg\mathcal A=4$. Writing
$b=\deg\mathcal B$,

\[
  2b=16-\deg E_{\rm Gram},
  \qquad 1\le b\le8,
\]

and an elliptic normalization has $b\ge2$. Thus the affine-class map itself
has only finitely many possible Pluecker degrees in the equality case. This
does not exclude any of them. Dias's inverse-cube minor factorization adds
no valid divisibility by three: its meromorphic common scalar absorbs the
denominators and their valuations. A stronger result would have to control
$E_{\rm Gram}$ using the full equations.

## 4. Bring in the full equations at degree eight

The present paper uses only constant $U$ and fixed $I$. After global square
splitting, much more becomes rational on the same compact normalization:

\[
  r_{ij}\in\mathbb R(\widetilde C),
  \qquad
  S_{ij}=r_{ij}^{-3}-r_0^{-3}\in\mathbb R(\widetilde C).
\]

Leandro's distance-only identities, including

\[
  \sum_{i<k}m_im_kS_{ij}S_{kl}r_{ik}^2=0
  \quad (j,l=1,\ldots,n),                           \tag{5}
\]

and the Albouy--Chenciner, Cayley--Menger, and BWC rank equations can
therefore be treated as identities of rational functions without another
position or radical cover.

For a degree-eight candidate, write $r_e=y_e/y_0$ with
$y_e\in H^0(\widetilde C,A)$ and $\deg A=4$. At a complex point $P$, let

\[
  h=\max_e\operatorname{ord}_P(r_e)>0,
  \qquad
  E_P=\{e:\operatorname{ord}_P(r_e)=h\},
  \qquad
  r_e=c_et^h+\cdots.
\]

Constant potential gives the leading residue equation

\[
  \sum_{e\in E_P}m_im_jc_e^{-1}=0.                 \tag{6}
\]

The leading $t^{-3h}$ coefficient of the shifted BWC matrix is, up to a
mass congruence and sign, the weighted graph Laplacian on $E_P$ with edge
weights $m_im_jc_e^{-3}$. Its rank is bounded by the BWC rank. The
Cayley--Menger equations independently bound the rank of the limiting
squared-distance matrix.

The new global constraint is simple but severe: every section $y_e$ has a
zero divisor of total degree four. Each labelled edge can therefore appear
in only four zero events, counted with multiplicity. Local collision/order
diagrams at different complex points must share this finite global budget,
and the complete collection is invariant under conjugation. Nonreal events
occur in conjugate pairs. Real zeros on a nonphysical real component are not
excluded a priori, so it would be too strong to say that every event is
paired.

Zeros shared with $y_0$ need separate treatment. Indeed,
$U=\sum_e w_e y_0/y_e=U_0\ne0$ forces every zero of $y_0$
to be a zero of at least one $y_e$; otherwise the left side would tend to
zero. Such a shared zero need not be a collision, because $y_e/y_0$ can
have a finite nonzero limit. It is an "infinity node" of the chosen
projective chart, not an ordinary collision node.

In the squarefree rational case this already gives a small exact-cover
problem. The connected real locus makes every distance quartic root-free
over $\mathbb R$, so each $y_e$ has two conjugate-pair quadratic factors,
for $30$ edge--factor incidences in total. The section $y_0$ has two such
factor nodes. If $d_1,d_2\ge1$ distance factors occur at those two marked
infinity nodes, only $30-d_1-d_2$ incidences remain at genuine collision
nodes. The full planar force equations imply that no vertex at a simple
collision node can have collision-graph degree one: its unique
inverse-cube force term would have an uncancellable leading pole in one of
the two complex coordinate equations. Hence each nonempty collision node
has at least three edges, and

\[
  N_{\mathrm{collision}}
  \le \left\lfloor\frac{30-d_1-d_2}{3}\right\rfloor
  \le 9.
\]

Before the stronger local force test below, the divisor budget reduces the
generic rational equality case to at most two marked infinity diagrams and
nine collision diagrams whose edge multisets cover each edge of $K_6$
exactly twice. Repeated roots, nonsimple orders, and elliptic normalizations
are separate strata. Proportional distance sections are allowed in the
squarefree audit and do not evade its extremal exclusion.

The exact six-body audit in `audit_degree8_exact_cover.py` resolves the case
in which the preliminary upper bound nine is attained. There are only two
incidence branches.

- If the two infinity nodes consume three incidences, all nine collision
  nodes are triangles. There are 120 labelled unordered triangle covers
  (one \(S_6\)-orbit), and Chang--Chen's isolated-triangle mass relation
  eliminates every one for positive masses.
- If the infinity nodes consume two incidences, the collision blocks are
  eight triangle nodes and one four-cycle. There are 1,440 labelled covers
  in five \(S_6\)-orbits. In every cover, both missing incidences are the
  same edge. This concentration also follows directly from vertex-degree
  parity: triangles, a four-cycle, and doubled \(K_6\) all have even vertex
  degrees, so a two-edge deficit must be one doubled edge. Consequently
  that distance section has the same squarefree divisor as \(y_0\), so it
  is proportional to \(y_0\) and the corresponding distance is constant.

A local force argument excludes the four-cycle itself. At a simple
collision node, suppose body \(i\) has exactly two vanishing incident
distances \(r_{ij},r_{ik}\), while \(r_{jk}\) does not vanish. After a local
holomorphic \(z,w\) lift, allow a common ramification and write \(h>0\) for
the order of either simple distance zero. Then
\(z_{ab}w_{ab}=r_{ab}^2\) has order \(2h\). The two limiting null directions
at \(i\) must have opposite \(z,w\) orientations; if they had the same
orientation, the diagonal \(r_{jk}\) would vanish as well. In one coordinate
force equation, one inverse-cube term therefore has order \(-3h\) and the
other order \(-h\). Every other incident term is regular because \(i\) has
exactly two collision edges, so the order-\(-3h\) term cannot cancel. Every
vertex of the bare four-cycle has this forbidden open-wedge pattern.

Consequently both nine-node branches are empty and the entire squarefree
rational six-body stratum satisfies

\[
  N_{\mathrm{collision}}\le 8.
\]

Repeated triangle labels in the formal four-cycle covers are not repeated
roots. For example, two copies of \(136\) represent two distinct quadratic
factor-nodes with the same support, which is compatible with squarefreeness
and forces \(y_{13},y_{16},y_{36}\) to be proportional. The audit counts
factor-nodes with multiplicity: 990 formal covers have eight distinct
triangle supports, 360 have one repeated support, and 90 have two repeated
supports. The four-cycle exclusion applies to all of them before any
borrowed square-diagram mass relation is considered.

This suggests the following complete enumeration:

1. enumerate partitions of each edge's four zeros, marking the support of
   $\operatorname{div}(y_0)$ separately;
2. impose conjugation, potential behavior at the infinity nodes, and the
   residue equations (6) at genuine collision nodes;
3. impose leading force/BWC-Laplacian and Cayley--Menger rank bounds;
4. substitute the surviving rational or elliptic divisor patterns into
   (5) and the remaining full equations.

This is complementary to Chang--Chen's six-body $zw$-diagram program:
their diagrams organize one singular sequence, whereas the quartic model
couples all complex boundary points through a global divisor budget. A
precise translation between the two diagram languages remains to be made.

If the enumeration is empty, the current result improves immediately to
$\deg C\ge12$. If it is not empty, it still gives a short explicit list of
minimal candidate geometries.

## 5. What does not work by itself

- **The two scalar identities stop at degree eight.** For quartic sections,
  two denominators can share one conjugate quadratic factor without being
  proportional, and their complex residues can cancel despite positivity on
  the real locus. Full stress/rank equations are genuinely needed.
- **The BWC Veronese factorization alone is not injective.** It remembers
  the kernel of the shifted force matrix and discards a quadratic-form fiber.
  Injectivity on the physical maximal-rank locus comes from the separate
  fixed-affine-face convexity argument.
- **Positive tropicalization is not a direct solution.** On a positive
  fixed-inertia Puiseux branch, inertia forbids distance poles and potential
  forbids distance zeros, so every physical distance valuation is zero. The
  interesting complex branches at infinity are precisely where positivity
  is lost.
- **MacMillan--Bartky stress definiteness has the wrong convex sign.** In
  that regime Dias's stress matrix is positive semidefinite, while the
  fixed-inertia gradient is its negative. Universal rigidity of a framework
  with fixed cable/strut inequalities does not prohibit a family whose edge
  lengths themselves vary.

## 6. Recommended order of work

1. Add (3), the rational/elliptic equality-case corollary, to the present
   note. It is short, rigorous, and directly sharpens the advertised result.
2. Decide whether the higher-dimensional theorem (1)--(2) belongs in an
   appendix or a separate note. It is clean, but it does not improve the
   universal curve obstruction.
3. State the affine-class and Grassmannian reduction as Yoccoz--Albouy prior
   art, then isolate only its identification with Dias's maximal-rank BWC
   kernel map as the potentially new observation.
4. Prototype the degree-four divisor-diagram enumeration for planar six
   bodies, using Leandro's equations (5) and Dias's economical BWC minors.

## Primary sources for the bridge

- [Chenciner, intrinsic inertia and balanced/central critical
  formulations](https://arxiv.org/abs/1411.6935)
- [Albouy, account of Yoccoz's minimal configurations and uniqueness in a
  fixed affine class](https://perso.imcce.fr/alain-albouy/Albouy_Nankai09_2004.pdf)
- [Yoccoz, 1986 affine reduction and Grassmannian critical-point
  formulation](https://carlos.matheus.perso.math.cnrs.fr/yoccoz/JC-4-corps-final.pdf)
- [Leandro, distance-only equilibrium and central-configuration
  identities](https://arxiv.org/abs/2507.13865)
- [Dias, BWC rank, Grassmannian, and second-Veronese
  factorization](https://arxiv.org/abs/2608.07771)
- [Jensen--Leykin, tropical generic-finiteness method and the unresolved
  six-body computation](https://arxiv.org/abs/2301.02305)
- [Chang--Chen I, six-body diagrams and
  orders](https://doi.org/10.1016/j.jsc.2023.102277)
- [Chang--Chen II, six-body mass
  relations](https://doi.org/10.1137/24M1716070)
