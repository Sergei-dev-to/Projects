# A charged thin-shell handle with an explicit two-ended separation limit

Research calculation, 2026-09-12. This supplies a static geometric family and
mass-normalization test, not a source-induced dynamical no-go theorem. The
manuscript is unchanged. The charged model is a deliberate change from the
neutral Schwarzschild background of D-S.

## 1. Choice of construction

Use a two-center Majumdar-Papapetrou (MP) electrovacuum exterior, remove two
equal coordinate balls, and directly identify their boundary histories at equal
static time. Unlike black-hole puncture data, the retained geometry contains
neither horizons nor puncture infinities. The identification needs an exotic
charged thin shell, whose stress is evaluated below.

The MP solution and charged equilibrium are standard. The boundary
identification and the limit calculation below are our explicit test
construction, not a novelty claim.

References:

- [Gurses, Sources for the Majumdar-Papapetrou space-times](https://arxiv.org/abs/gr-qc/9805002).
- [Visser, Traversable wormholes from surgically modified Schwarzschild spacetimes](https://arxiv.org/abs/0809.0927), for the thin-shell construction method.
- [Aichelburg and Schein, Wormholes and Timetravel](https://www.actaphys.uj.edu.pl/fulltext?page=1025&series=Reg&vol=29), for an earlier use of an MP exterior with two mouths in one asymptotic region. Their RN interior, one-way traversal, and closed timelike curves are NOT used here.

## 2. Exact exterior and identification

Set G=c=1. Fix m>0 and a>0. Let D>2a, with centers

    x_A = -(D/2) e_z,   x_B = +(D/2) e_z,
    r_A = |x-x_A|,      r_B = |x-x_B|.

On the exterior of the two balls r_A<a and r_B<a, define

    U_D = 1 + m/r_A + m/r_B,
    ds^2 = -U_D^(-2) dt^2 + U_D^2 delta_ij dx^i dx^j,
    A_EM = (U_D^(-1)-1) dt.

U_D is harmonic in the retained Euclidean domain. These are exact
Einstein-Maxwell fields there; the spatial metric is gamma=U_D^2 delta and
the static slices have K_ij=0.

The map J:x -> -x exchanges the two excision spheres and leaves U_D
unchanged. Identify (t,x) on the first boundary with (t,Jx) on the second,
only on the boundaries, not throughout the exterior. Their induced metrics
and tangential electromagnetic potentials match exactly. The antipodal map
on local sphere directions is orientation reversing, giving an orientable
handle. Use no time shift in the identification.

For every finite D there is one AF end. The lapse satisfies

    (1+2m/a)^(-1) <= N=U_D^(-1) <= 1.

The retained static geometry has no horizon; causal curves can cross the
timelike identified surface in either direction. The global static time
remains a time function. The shell has zero thickness, as in the basic D-S
cut-and-paste idealization; a smooth finite-thickness matter realization is
not supplied here.

D is an exterior coordinate separation, not distance measured through the
handle. Every exterior path between the balls has length at least D-2a,
since U_D>=1. The straight axis segment has proper length

    D-2a + 2m log((D-a)/a).

Thus the ordinary exterior route diverges as D grows while the shell
identification stays fixed.

## 3. Shell stress and charge

Use local spherical coordinates (r,theta,phi) about A and evaluate at r=a.
Write U=U_D and U_r=partial_r U_D. With the normal pointing from a mouth
into its exterior, the mixed extrinsic curvatures are

    k_t = -U_r/U^2,
    k_theta = k_phi = 1/(a U) + U_r/U^2.

The boundary interchange symmetry makes the junction a reflection-symmetric
one in the normal direction. The Israel equations give

    sigma = -[1/(a U) + U_r/U^2]/(2 pi),
    p = 1/(4 pi a U).

Although the spheres are coordinate-round, U has angular dependence at
finite D, so the intrinsic metric and densities are not spherical. The two
angular principal pressures nevertheless coincide.

Choose the electromagnetic sign such that the charge at the common
infinity is +2m. The Maxwell jump gives

    sigma_e = -U_r/(2 pi U^2).

Here U_r<0 for D>2a, and U+a U_r>0, so sigma_e>0 and sigma<0. In terms of
d=sqrt(D^2+a^2-2Da cos(theta)),

    U+a U_r = 1 + m D(D-a cos(theta))/d^3 > 0.

Integrating over the SINGLE identified shell, with dA=a^2 U^2 dOmega,

    Q_shell = 2m,
    E_shell,proper = -2a(1+m/D).

The latter is proper shell energy, not ADM energy. Its D dependence does
not contradict the constant ADM value below.

The stress has a D-independent algebraic decomposition into charged dust
and a neutral exotic component:

    sigma_d = sigma_e,  p_d = 0,
    sigma_x = -1/(2 pi a U),  p_x = -sigma_x/2.

This observation avoids needing a different algebraic equation of state
at each D. It is NOT a satisfactory dynamical completion by itself: if the
neutral component is treated as a barotropic perfect fluid, dp_x/dsigma_x
= -1/2 gives a problematic sound-speed squared. A causal, well-posed lining
model and its stability have not been established. Do not use this static
decomposition as a proof of dynamical accessibility.

## 4. One end at finite D, two ends in the limit

At the common spatial infinity,

    U_D = 1 + 2m/r + O(r^-2),
    M_ADM,total = 2m.

Center coordinates on A and hold r_A fixed while D -> infinity. Then

    U_D -> 1 + m/r_A

smoothly on every fixed exterior annulus. The same statement holds around
B, and the identified boundary persists. The connected pointed limit is
two extremal Reissner-Nordstrom exterior regions joined at r=a, with

    M_ADM,A = M_ADM,B = m,
    Q_A = Q_B = m.

The RN areal throat radius is a+m, strictly outside the extremal horizon
radius m. The limiting shell stresses are

    sigma -> -a/[2 pi (a+m)^2],
    p -> 1/[4 pi (a+m)].

This is smooth convergence away from the thin shell, together with
convergence of its junction data, not a claim that the distributional shell
curvature is globally smooth. No finite-D member changes topology in time.

## 5. Exact per-mouth ADM surface-integral limit

For a measuring sphere r_A=R with a<R<D-a, define the finite-radius ADM
integral in the specified MP Cartesian chart:

    E_ADMsurf(R,D)
      = (1/16 pi) integral_S (partial_j gamma_ij - partial_i gamma_jj) n^i dS_0
      = -(1/4 pi) integral_S U_D partial_r U_D dS_0.

At finite radius this is coordinate dependent: it is not an additional
invariant ADM charge. Its role is to demonstrate the asymptotic matching
explicitly. The Brown-York check below supplies a geometric surface energy.

Let V=m/r_B, which is harmonic throughout the auxiliary Euclidean ball
B_A(R), including its excised central part. Mean-value and Green identities
give the EXACT expression

    E_ADMsurf(R,D)
      = m + m^2/R + m^2/D - (1/4 pi) integral_B_A(R) |grad V|^2 d^3x.

The auxiliary ball integral is an identity for the harmonic function V;
it does not assert the existence of a compact physical interior of S.
The last term evaluates to

    (m^2/(2D)) [x/(1-x^2) - artanh(x)],   x=R/D.

Alternatively, |grad V| <= m/(D-R)^2 gives the exact error bound

    |E_ADMsurf(R,D)-m|
      <= m^2/R + m^2/D + m^2 R^3/[3(D-R)^4].

Therefore R(D)=sqrt(a D), for example, gives

    R(D) -> infinity,   R(D)/D -> 0,
    E_ADMsurf(R(D),D) -> m.

This is a bound on an exact family, not a truncation in source strength.
For finite D, the true infinity still gives 2m. The distinction between
the common-infinity limit and the per-mouth buffer limit is explicit.

## 6. Brown-York check

On the static slice choose the Euclidean isometric-embedding reference and
the normal pointing away from A:

    E_BY = (1/8 pi) integral_S (H_0-H) dA.

For U=1+m/R (the limiting single-center geometry), the sphere's areal
radius is R+m and the integral gives E_BY=m EXACTLY at every R>a. This is
a special property of the extremal RN slice, not a general finite-radius
identity for arbitrary wormholes.

At finite D the intrinsic sphere is axisymmetric. It can be embedded as a
surface of revolution when it is sufficiently close to round. Numerically
integrating that reference mean curvature gives the following values for
m=0.5, a=1, R=sqrt(a D):

| D | R | E_BY | E_ADMsurf |
|---|---|---|---|
| 4 | 2 | 0.501509161957 | 0.683832483677 |
| 9 | 3 | 0.500171866605 | 0.610716299865 |
| 16 | 4 | 0.500039416771 | 0.578037079259 |
| 25 | 5 | 0.500012797936 | 0.559971996104 |
| 100 | 10 | 0.500000402125 | 0.527499156558 |
| 400 | 20 | 0.500000012744 | 0.513124973880 |

The numerical checks are in `mp_handle_limit_check.py`; they include two
quadrature orders, the exact ADM surface formula, its bound, and integrated
shell charge/energy. The numerical Brown-York diagonal convergence is a
check, not a replacement for a uniform reference-embedding estimate.
At fixed R, smooth convergence to the round limiting sphere establishes
E_BY -> m through the usual continuity of the convex embedding data.

For the general large-sphere relation, see
[Fan, Shi and Tam](https://arxiv.org/abs/0711.2552).

## 7. What to use this for

This family explicitly realizes a localized-exotic-matter, traversable
one-ended handle approaching a traversable two-ended geometry, and the
per-mouth ADM surface integral has a proved double-scale limit. No ordinary
external strut or incoming matter stream is introduced. Its electrovacuum
asymptotics have standard positive-energy Maxwell radiation if radiated;
the shell matter is localized in the static family.

Three limits on its use are essential:

1. It is a charged RN construction, not the neutral D-S Schwarzschild one.
   In the MP class mass and electric charge are tied. Its constant parameter
   m must not be sold as independent evidence for general gravitational
   monopole rigidity.
2. D labels different exact static backgrounds, not a proposed D(t)
   evolution. Source-side motion, fixed initial data, radiation, and causal
   material dynamics have not been solved.
3. ADM matching on spatial slices is not Bondi matching along outgoing null
   surfaces. A finite-separation no-oscillation result requires controlled
   evolution and convergence of the relevant energy balance, not just this
   background mass limit.

This is a useful explicit calibration family. A neutral construction with
Schwarzschild limiting ends would require separate vacuum gluing or another
supported multi-mouth solution; it has not been constructed in this note.
