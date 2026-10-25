# The mass monopole in the separated-mouth limit

An orbiting source cannot produce a nonconstant periodic variation of the
observer-end asymptotic mass monopole when that end is vacuum near future
null infinity. The exact Bondi energy balance establishes this without
spherical symmetry or a stationary throat. A construction below realizes
the same experiment as a limit of one-ended handles with increasingly
distant exterior connections.

## 1. Which monopole?

There are two routes from a source near one mouth to an observer near the
other: through the ordinary shared exterior, and through the wormhole.
The ordinary exterior gravitational field at finite separation is allowed.
We isolate the remaining mouth-centred mass coefficient by increasing the
external separation while retaining the local source and throat model,
including their dynamical response. The measuring radius \(r\) also grows,
but remains small compared with the exterior separation \(D\).

At the resulting observer asymptotic end, choose a fixed Bondi frame. With
\(G=c=1\), signature \((-+++)\), and \(r\) the Bondi areal coordinate, write

\[
g_{uu}=-1+\frac{2m(u,\Omega)}{r}+O(r^{-2}),\qquad
g_{AB}=r^2q_{AB}+rC_{AB}+O(1).
\]

Here \(u\) is retarded time, \(q_{AB}\) is the unit-sphere metric,
\(C_{AB}\) is trace-free, and \(m\) is the Bondi mass aspect. The mass
monopole is the Bondi energy

\[
E_B(u)=\frac{1}{4\pi}\int_{S^2}m(u,\Omega)\,d\Omega.
\]

For a constant reference mass \(M_{\rm ref}\), define

\[
b(u)=E_B(u)-M_{\rm ref},\qquad
(g_{uu})_{\ell=0}=-1+\frac{2[M_{\rm ref}+b(u)]}{r}+O(r^{-2}).
\]

This identifies the coefficient being tested. The other angular components
of m and the radiative field remain unrestricted by this definition. The
large-r expansion defines an asymptotic coefficient of the full metric;
it is not an expansion in source strength.[^frame]

For the Schwarzschild mass mode used by Dai and Stojkovic, the simultaneous
metric variations are

\[
h_{tt}=\frac{2b}{r},\qquad
h_{rr}=\frac{2br}{(r-2M)^2},\qquad
h_{\alpha\beta}=b\,\partial_M g^{\rm Schw}_{\alpha\beta}.
\]

Thus their \(b\) is a mass increment, not the ordinary remote-source potential.
Their proposed time dependence is \(b=\mu a/A(u)\), where \(a\) is the fixed
throat radius and \(A\) is the source's orbital radius [1].

## 2. Exact exclusion of periodic variation

Assume the observer end has regular Bondi asymptotics and is vacuum near
the portion of future null infinity under consideration. Define the news
by \(N_{AB}=\partial_u C_{AB}\), with indices raised using \(q_{AB}\). The exact vacuum
mass-aspect equation and its sphere integral give

\[
\partial_u m
=\frac14 D_AD_BN^{AB}-\frac18N_{AB}N^{AB},\qquad
\dot b=\dot E_B
=-\frac{1}{32\pi}\int_{S^2}N_{AB}N^{AB}\,d\Omega\le0,
\]

where \(D_A\) is the covariant derivative of \(q_{AB}\). The angular divergence
integrates to zero. This is the nonlinear asymptotic energy balance [2].

**Proposition.** The observer-end mass monopole is nonincreasing. If it has
the same value at two retarded times, it is constant between them. In
particular, it cannot have a nonconstant periodic variation.

**Proof.** For \(u_2>u_1\),

\[
b(u_2)-b(u_1)
=-\frac{1}{32\pi}\int_{u_1}^{u_2}\!du
  \int_{S^2}N_{AB}N^{AB}\,d\Omega.
\]

The integrand is nonnegative. Equality of the endpoint values makes this
integral zero; for smooth fields the news vanishes throughout the interval,
and so does the derivative of \(b\). Taking \(u_2=u_1+T\) proves the periodic case.

Only the proposed mass coefficient must return to its initial value; the
source, throat and full spacetime need not be periodic. Source motion and
lining dynamics can generate radiation and mass loss, but cannot reverse
the sign in this balance law.[^vacuum]

For the proposed D-S function, the flux it would require is

\[
\mathcal F_{\rm required}=-\dot b
=\frac{\mu a\,\dot A}{A^2}.
\]

It is negative while \(A\) decreases. A mass coefficient that rises on that
part of the orbit cannot satisfy the vacuum energy balance. This test
treats the proposed function as the full mass increment relative to a
constant reference; it makes no assumption that a real orbit enforces a
periodic response.

## 3. Realization by one-ended handles

The preceding proposition applies at an actual asymptotic end. To give it
a precise one-ended realization, retain the source--throat--observer
experiment and change only its distant exterior completion.

### Assumptions for the construction

Take a smooth globally hyperbolic two-ended solution with a Cauchy surface
Sigma. Assume:

- Its initial data have two vacuum asymptotically Euclidean ends satisfying
  the falloff and regularity conditions of [3, Theorem 1], with future-timelike
  ADM four-momenta. Source and support matter are initially confined to a
  compact region.
- The fixed matter theory has local existence, geometric uniqueness and
  causal propagation. Its local matter constraints permit retention of the
  interior data with a vacuum exterior. The source and traversable throat
  histories being compared are regular.[^lining]
- On a fixed compact retarded-time interval I at the observer end, the vacuum
  Bondi asymptotics of section 2 admit outgoing, asymptotically round cuts
  S(u,r). Their Hawking energies converge uniformly on I to E_B(u).

The last assumption follows from sufficiently regular Bondi asymptotics
uniform on I. For a comparison of two specified cuts, convergence at those
two cuts is enough.

### Gluing and causal agreement

Choose a retained region P with compact closure containing the throat,
source and sufficiently large portions of both ends. Its two outer
boundaries lie in vacuum. The exterior gluing theorem [3] supplies a vacuum
region with one asymptotic end, matching prescribed open collars of those
boundaries and allowing arbitrarily large exterior separation. Attach it
to the same connected interior. Exact collar matching introduces no new
shell; the full constraints hold, and the initial source and lining data
are unchanged.

This use of the end-and-collar theorem is our application: the two retained
ends need not belong to disconnected bodies. Their existing throat
connection remains, and the common exterior supplies a second route. For
the usual throat topology the result is a one-ended handle. D denotes
separation through that exterior, not the short path through the throat.

Let K be a compact spacetime neighborhood of the experiment in the future
of Sigma in the original solution. Choose P to contain J^-(K) intersect Sigma with a margin. This
initial footprint is compact, and it includes paths through either mouth.
Causal geometric uniqueness then gives an isometric copy of K in the
one-ended development, with the same matter fields [4].

### The radiative limit

For a spacelike two-sphere S with mean-curvature vector H^a, its Hawking
energy is

\[
E_H(S)=\sqrt{\frac{|S|}{16\pi}}
\left(1-\frac{1}{16\pi}\int_S H^aH_a\,dA\right).
\]

This depends on the geometry at S, without requiring a compact physical
interior. For the outgoing cuts specified above, E_H(S(u,r)) approaches
the observer-frame Bondi energy [5].

Choose energy tolerances epsilon_n -> 0 and radii r_n -> infinity such that

\[
\sup_{u\in I}|E_H(S(u,r_n))-E_B(u)|<\epsilon_n.
\]

For each n, preserve a region P_n containing the complete initial causal
footprint of a neighborhood of these cuts and of the relevant source and
throat histories. The regions P_n can also exhaust Sigma. Perform the
gluing outside P_n, choosing D_n>n r_n. The corresponding one-ended cuts
S_n(u) have exactly the same local geometry as S(u,r_n), hence

\[
E_n(u):=E_H(S_n(u))=E_H(S(u,r_n)),\qquad
\sup_{u\in I}|E_n(u)-E_B(u)|<\epsilon_n,
\quad \frac{r_n}{D_n}\longrightarrow0.
\]

Thus each admissible two-ended experiment has a sequence of one-ended
realizations with this limiting per-mouth energy. The cuts and their time
labels are inherited through the isometries, not from the finite-n common
null infinity. At fixed u the physical measurement time grows with r_n;
protecting the complete causal footprint before gluing accounts for that
growth. No all-time uniform evolution estimate is required.

For every u_1<u_2 in I, section 2 now gives

\[
E_n(u_2)-E_n(u_1)
\le E_B(u_2)-E_B(u_1)+2\epsilon_n
\le2\epsilon_n.
\]

No upward excursion of finite amplitude survives this limit. This is a
statement about the constructed limiting coefficient; the ordinary
finite-separation exterior interaction is not being excluded. The gluing
does not prescribe a universal correction as a function of D.

## 4. Maxwell comparison

Maxwell theory gives an exact local counterpart. Let S_1 and S_2 be cuts
of an oriented measuring worldtube T, with boundary S_2-S_1. Writing j
for the electric current one-form,

\[
Q[S]=\frac{1}{4\pi}\int_S{}^\star F,\qquad
d{}^\star F=4\pi{}^\star j,
\qquad
Q[S_2]-Q[S_1]=\int_T{}^\star j.
\]

With no current through T, the charge monopole is constant. This remains
true on an evolving metric and requires neither an asymptotic end nor a
compact interior of S. Electromagnetic radiation carries energy, not
electric charge. The separation limit isolates the ordinary exterior
contribution in the same physical sense, but is unnecessary for this
charge-conservation proof.

The distinction is therefore exact: Maxwell charge is constant without
current, whereas the gravitational mass monopole can decrease by radiation
but cannot execute a nonconstant periodic variation under the stated
vacuum asymptotic conditions.

## Notes

[^frame]: The frame and M_ref are fixed. The result concerns the mass
    coefficient itself, not an arbitrary finite-radius mass estimator or a
    difference from a separately evolving reference solution. Definitions
    and Bondi-coordinate conventions are summarized in [6]; our news tensor
    is twice the tensor called N_AB there.

[^vacuum]: Vacuum is required near the relevant null infinity, not at the
    throat. Negative-energy matter escaping to that infinity could defeat
    the sign. No assumption about throat transit is used in this proof;
    the proposition in particular covers a no-transit experiment.

[^lining]: The construction assumes a causal evolution law for the chosen
    lining. A distributional thin-shell implementation requires its own
    evolution and uniqueness justification. The gluing also does not impose
    a globally no-incoming-radiation past on its remote exterior completion.

## References

1. D.-C. Dai and D. Stojkovic, *Observing a Wormhole*, especially equations
   (32)--(36) of [arXiv v3](https://arxiv.org/abs/1910.00429v3).
2. R. M. Wald and A. Zoupas, *A General Definition of "Conserved Quantities"
   in General Relativity and Other Theories of Gravity*,
   [asymptotic charges and flux](https://arxiv.org/abs/gr-qc/9911095).
3. P. T. Chrusciel, J. Corvino and J. Isenberg, *Construction of N-body initial
   data sets in general relativity*,
   [Theorem 1](https://arxiv.org/abs/1004.1355).
4. J. Sbierski, *On the Existence of a Maximal Cauchy Development for the
   Einstein Equations -- a Dezornification*,
   [section 2](https://arxiv.org/abs/1309.7591), including its extension to
   matter theories with local existence and uniqueness.
5. M. Mars and A. Soria, *The asymptotic behaviour of the Hawking energy along
   null asymptotically flat hypersurfaces*,
   [section 7 and Remarks 6, 8](https://arxiv.org/abs/1506.01545).
6. T. Madler and J. Winicour, *Bondi-Sachs Formalism*,
   [metric conventions and mass aspect](https://arxiv.org/abs/1609.01731).
