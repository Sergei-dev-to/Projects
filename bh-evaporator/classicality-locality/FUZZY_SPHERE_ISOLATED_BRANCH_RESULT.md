# An isolated radial branch, with its limits

2026-09-07. Derived and numerically checked within the leading-large-N,
harmonic sphere approximation. No full microcanonical matrix phase diagram,
unitary classicality transition, public record or originality claim.

## What is now established

The sphere approximation has a local fixed-energy entropy maximum even
on part of its canonically unstable branch. The two radial boundaries
differ at nonzero temperature. The intervening segment has negative heat
capacity. This is ensemble inequivalence, not evidence for a gravitational
horizon. The result is useful because our program requires isolated
unitary dynamics, not an implicit fixed-temperature reservoir.

## Normalize from the physical oscillator trace

All variables below are scaled as in the two preceding fuzzy-sphere results.
Original energy E_original=N^(8/3)*E, entropy S_original=N^2*S,
temperature T_original=N^(2/3)*T, and kappa_original=N^(-1/3)*kappa.
The leading physical mode density per N^2 is 4*u du, 0<u<1, with
omega_original=N^(2/3)*kappa*u. Write y=T/kappa and

    n(u;y) = 1/(exp(u/y)-1),
    e(y) = 4 integral_0^1 u^2*(n+1/2) du,
    s(y) = 4 integral_0^1 u*[(n+1)*log(n+1)-n*log(n)] du.

Then e(0)=2/3, s(0)=0, and e'(y)=y*s'(y)>0. In particular,

    V(kappa)=kappa^4/8-alpha*kappa^3/6,
    E(kappa,y)=V(kappa)+kappa*e(y),
    S(kappa,y)=s(y),
    F(kappa,T)=V(kappa)+kappa*e(y)-T*s(y).

This physical F equals V+T*[Phi(kappa/T)+2*log(2)] for the preceding
integral definition of Phi. The kappa-independent constant does not affect
radial forces, but must not be discarded when assigning absolute entropy.
This normalization fixes the harmonic vacuum entropy to zero; it does not
claim the complete matrix partition function's normalization.

Direct finite physical-mode sums at N=64,128,256 approach these energy and
entropy integrals, with the collective radial mode excluded. This is a
convergence check of the mode approximation, not of the interacting theory.

## Fixed-energy stability

At fixed energy E, solve (E-V)/kappa=e(y) and evaluate S(E,kappa)=s(y).
Using the first law gives

    partial_kappa S|E = -(V'+e)/T.

At a stationary sphere, e=kappa^2*(alpha-kappa)/2. Since partial_kappa e|E
then vanishes, the entropy curvature is particularly simple:

    partial_kappa^2 S|E = -V''/T,
    V''=3*kappa^2/2-alpha*kappa.

Thus a local entropy maximum requires kappa>2*alpha/3. Its endpoint is

    kappa_iso=2*alpha/3,
    e(y_iso)=2*alpha^3/27,
    E_iso=2*alpha^4/81.

It exists at positive temperature for alpha>9^(1/3). At that threshold
it meets the zero-temperature fold. This endpoint is the local radial
one in the specified approximation, not a proof of global phase selection.

On the stationary branch, elimination of e gives

    E_branch=alpha*kappa^3/3-3*kappa^4/8,
    dE_branch/dkappa=-kappa*V'',
    dT_branch/dkappa=y-kappa*V''/e'(y),
    C_branch=(-kappa*V'')/[y-kappa*V''/e'(y)].

The canonical curvature vanishes when V''=y*e'(y)/kappa. Between this
point and kappa_iso, the entropy maximum persists while C_branch<0.
Independent finite differences check both the fixed-energy entropy
curvature and C_branch; the canonical endpoint also matches the preceding
thermal-spinodal solver.

| alpha | T_can | E_can | T_iso | E_iso |
| ---: | ---: | ---: | ---: | ---: |
| 2.2 | 0.37918271 | 0.56807645 | 0.36896247 | 0.57840988 |
| 3 | 2.03422535 | 1.81225408 | 1.91395670 | 2 |
| 10 | 263.66298594 | 219.72952543 | 246.90608008 | 246.91358025 |

At high temperature e(y) approaches 2*y, giving

    T_iso/T_can -> 2048/2187,
    E_iso/E_can -> 4096/3645.

These dimensionless ratios are model-specific algebraic consequences of
this potential and harmonic mode density. They are NOT a universal number
of states, a Planck-mass prediction, or a quantum-to-classical threshold.

## Fluctuation validity is nonuniform at the endpoint

For physical nonradial modes, the relative trace-size correction is

    sum_a (n_a+1/2)/(N*omega_a)
      / [kappa_original^2*N*(N^2-1)/4].

At alpha=3 and the isolated endpoint it equals approximately
0.01984, 0.006244, 0.001884, 0.0005519 for N=16,32,64,128. This supports
small nonradial trace fluctuations at large N. It is only a necessary
check; higher interactions and other geometric diagnostics remain relevant.

The radial coordinate itself becomes soft. On the entropy-stable branch,
the local Gaussian width inferred from exp(N^2*S(E,kappa)) is

    sigma_kappa^2 = T/(N^2*V'').

It must be small relative to distance d=kappa-2*alpha/3 before a localized
branch treatment is reliable. Since V''~alpha*d, this requires

    d >> [T/(N^2*alpha)]^(1/3).

At alpha=3,N=64, the width/distance ratios are 0.393,1.115,3.156 at
kappa=2.1,2.05,2.025. The latter values signal failure of the local Gaussian
description, not enormous reliably calculable fluctuations. No exact
finite-N endpoint or lifetime is assigned. This width is an equilibrium
entropy diagnostic, not a proof of decoherence of a radial wavefunction.

## Moving-radius Gauss check

Let X=kappa*L+A and velocity=dot(kappa)*L+dot(A), with both A and dot(A)
orthogonal to gauge directions and to L in the local linear slice. For
gauge tangent vectors G_a(X)=i[T_a,X], define

    I_ab=<G_a,G_b>, b_a=<G_a,velocity>.

Eliminating the temporal gauge connection gives the exact classical
kinetic energy at an irreducible point (common N omitted):

    T_reduced=(||velocity||^2-b^T I^(-1)b)/2.

The term proportional to dot(kappa) in b vanishes by transversality.
The remaining b is quadratic in A,dot(A). Hence the gauge kinetic
correction begins at fourth order in their joint amplitude. Direct
matrix tests check the Gauss residual, the projected kinetic identity,
absence of pure-radial correction and fourth-order scaling.

This admits the leading moving-radius plus quadratic-physical-mode
Hamiltonian at the CLASSICAL constraint level. It does not complete quantum
operator ordering, reduced measure, or error control for long histories.
Those must be addressed before replacing radius by a quantum source.

## Prior audit and program decision

[Morita and Yoshida, 2001.02109v4](https://arxiv.org/html/2001.02109),
Introduction, SectionII.4 and Discussion read, already studies a
microcanonically stable negative-heat-capacity branch in bosonic matrix
quantum mechanics. Its model has no flux term and uses Polyakov-loop
variables, so it is not the same sphere calculation. Nevertheless,
ensemble-dependent stability and the negative-heat connection to black
holes are direct prior ideas. The authors also qualify their perturbative
method. No novelty follows from our limited exact-title searches.

[Iizuka et al., 1306.3256v2](https://arxiv.org/html/1306.3256), Sections1-5
and the initial size/fluctuation discussion of Section6 read, already
connects collapsing BFSS spheres, nonadiabatic mode production, backreaction
and a weak/strong-coupling correspondence. Its weak-coupling analysis uses
a classical collapsing radius and estimates produced strings; it is not a
calculation of redundant records of quantum radius alternatives. It has
no stabilizing flux, so we must not import its trajectory into our model.
Its distinction between transverse and in-sphere fluctuations, including
the moving-background caveat, is relevant to any continuation.

The geometrically structured branch is now a better-specified TEST BED,
not evidence that records and geometry share an origin. Negative heat
capacity and small relative fluctuations do not certify classicality.

The local MATRIX_QUANTUM_RADIUS.md and MATRIX_COLLECTIVE_INERTIA.md were
reread. The former uses a declared flat-measure radial completion and
explicitly rejects novelty for motion-mediated fast-mode interactions;
it identifies2502.17557 as direct prior. The latter already shows that
more conditional Gaussian information does not automatically supply a
self-consistent slow geometry. Neither calculation should be duplicated
under fuzzy-sphere terminology. The present distinguishing input is an
actual geometrically structured matrix branch and its derived collective
mass, not a newly discovered oscillator-information mechanism.

NEXT: use the admitted moving-radius quadratic Hamiltonian to formulate
a physical conditional channel for radius histories, with energy exchange
and finite-N validity explicitly tracked. First check whether the proposed
comparison can be realized by a quantum radial state in that reduced theory,
rather than by two externally prescribed histories. Separate static
different-endpoint dressing from occupation-phase dephasing and real mode
production. The existing PHONON_RECORD_GATE and quantum-radius work are
mandatory controls against repeating known conditional-overlap results.
No added meters, thermal reservoir, or hand-set dissipative linewidth.
An original claim still requires a connection to operational locality or
causal organization, not merely another global radius readout.

## Reproduction

    python fuzzy_sphere_isolated_branch.py
    python -m unittest test_fuzzy_sphere_physical_modes test_fuzzy_sphere_force_kernel test_fuzzy_sphere_isolated_branch test_matrix_source_response test_matrix_joint_singlet test_matrix_invariant_readout -q

43 tests passed in9.765s. Seven new branch tests and one new moving-Gauss
test this turn. Full historical suite not rerun. All command sessions
completed. Goal active/unmet; no original common-origin mechanism.
