# Resummed orbital comparison and finite-source symbol

Date: 2026-09-07. Conditional effective-model progress, not a full BMN
record, a horizon, or a priority-cleared common-emergence mechanism.

Verification: full suite713 tests/359.744s, all pass. Seventeen new tests
in this pass: eight leading-resummed and nine finite-source tests.

Subsequent status: `BMN_FINITE_SOURCE_OPERATOR_GATE.md` implements the
finite-source nonlinear bound outlined below. It also finds explicit
instantaneous finite-N artifacts and specifies the next time-dependent
matching calculation. The older next-step statements here are historical.

## Completed leading-shape operator bound

`bmn_resummed_orbit_bound.py` implements the outline in
`BMN_ORBITAL_CALIBRATION_GATE.md`. With F(x)=2F1(7/2,11/2;3;x),

    H(K,L) = -36*c7/(6*K)^(7/2) * L^2 * F(L/K).

The actual spectral continuation is K -> max(K,f), and
L/max(K,f) -> min(L/max(K,f),cap), leaving L^2 unbounded. This specifies
a conditional Hamiltonian. It does NOT derive that continuation or the
operator ordering from the matrix determinant.

Direct derivatives and Hessians are checked against 45-digit mpmath
differentiation. Positive shape-series derivatives bound the absolute
Hessian uniformly on the convex sector K>=f,L<=cap*K. The affine Taylor
remainder there is bounded in coherent-state norm by

    .5*M_KK*sqrt(m4_K) + M_KL*sqrt(m2_K*m2_L)
    + .5*M_LL*sqrt(m4_L).

Here the moments are centered on the initial reference means, not the
evolving means. The existing three-center coherent comparison supplies
uniform evolving-mean shifts and hence the required moment bounds.

For the complement, the Poisson K-floor tail and ratio-event tail are
union bounded. If a is the minimum carrier mean and b the maximum counter
mean, the ratio Chernoff exponent is

    b*expm1(t)+a*expm1(-cap*t),
    t=log(cap*a/b)/(1+cap), when cap*a>b>0.

For b=0 that ratio event has probability zero. Raw positive Poisson
moments through order eight and Cauchy-Schwarz control the polynomially
weighted complement. Finite log tails are floored conservatively on
exponentiation; floating underflow is not called exact zero probability.
These are analytic bounds evaluated numerically, not interval-certified
floating-point arithmetic.

Different edge actions do not commute. Each edge remainder is bounded
on the same coherent comparison state and then combined by the triangle
inequality. There is no assumed common good-sector projector and no
claim that individual edge actions are conserved by the full evolution.

`bmn_relational_pair_gate.py` accepts optional `resummed_cap`. Its old
defaults are unchanged. This option replaces the leading c7 shape and
its tangent/remainder; it cannot be combined with `include_ellipse6`,
which would double count. The c9 term and radial channels are still the
previous truncated terms.

At S=1e8,target16,cap=.02, at the SAME interval 7.4234743591e30:

    comparison means                 787.07829347, 819.07829340
    comparison variances             1, 1
    comparison decision error        .00389105060
    branch norm distances            .00578495, .00299176
    conditional decision error       .00827940890
    included-source escape           .00813890, .00552753

Caps .015,.02,.03 leave the affine comparison unchanged and retain
decision/source-escape bounds below .01. This does not prove the exact
continued Hamiltonians coincide. Higher radial vertices, other source
modes, higher loops and dressed observable matching remain unbounded.

Eight new tests cover derivatives, uniform Hessians, raw moments,
Chernoff probabilities, weighted-tail norms against direct Poisson sums,
reduced-mass normalization, cap variation and underflow handling.

## Finite-size source: a separate completed scalar result

`bmn_finite_source_symbol.py` reconstructs the exact instantaneous
boson/fermion/ghost weighted mass sum for a rank-n spherical source and
a point probe. It agrees with the general matrix mass operators at
n=1,2,3. This instantaneous sum is NOT the time-dependent determinant.

In units R=mu=M11=1 set D=r^2+n^2/36 and
s=sqrt(1/5184-4*v^2). The boson plus ghost sum is

    (n+2)*sqrt(D+n/18+1/36) + (n-2)*sqrt(D-n/18+1/36)
    - n*sqrt(D-1/36) + 5*n*sqrt(D)
    + n*[sqrt(D-1/72+s)+sqrt(D-1/72-s)].

The fermion sum is

    -2*sum_{sigma=+/-1} (n+sigma)*
       [sqrt(D+sigma*n/36+1/144+i*v)
        +sqrt(D+sigma*n/36+1/144-i*v)].

High precision is essential because the separate terms nearly cancel.
For n=1 the formal negative SO(3) multiplicity cancels an identical
spurious mode; it is not an extra physical negative-norm degree of freedom.

Expanding the roots around D at fixed r/n,v/n, the weighted correction
traces have leading parts

    T1 = 0,
    T2 = n/96,
    T3 = 7*n*(n^2+1296*v^2)/7776 + lower degree,
    T4 = n*(n^2+1296*v^2)^2/69984 + lower degree.

Only root-expansion orders 2,3,4 contribute at the leading n^-2 scale.
They give, with classical source radius a=n/6,

    W_grav(r,v) = -n*(36*v^2-r^2)*(20*v^2-r^2-4*a^2/9)
                  /[768*(r^2+a^2)^(7/2)].

The instantaneous spectral sum at n=1000,2000 approaches this expression
with the expected relative-error ratio .25 under rank doubling. The
classical finite-size dependence is retained; finite-rank and derivative
corrections are not thereby resummed.

For the two circular orbit amplitudes let u=r_plus^2,w=r_minus^2,b=a^2:

    s = [u+w+b+sqrt((u-w)^2+2*b*(u+w)+b^2)]/2,
    z = u*w/s^2,
    <W_grav> = -35*n/384 * u^2*w^2/s^(11/2) * F(z).

Direct angular quadrature independently checks this formula, including
equal amplitudes and counter amplitude larger than carrier. It is
symmetric under exchanging the amplitudes and vanishes when either is
zero. At positive a it stays finite at equal amplitudes: z<1.
For a thin ellipse it gives

    -35*n*epsilon^4/(384*r^7)*(1+a^2/r^2)^(-11/2).

This reproduces the leading finite-size quartic correction. Four new
tests cover the spectrum, large-rank limit, exact angular average and
these limiting identities. Extreme floating-point inputs that round z
to one are explicitly rejected, not declared globally resolved.

An analytic route to the average uses q=sqrt(u*w)/s and
u+w+b=s*(1+q^2). With c=cos(theta), set
J_p=<[1+2*q*c+q^2]^(-p)>=2F1(p,p;1;q^2), obtained by expanding the two
conjugate binomials in Fourier modes. The dimensionless numerator average
reduces to

    7*J_(3/2)/4 - 3*(1+q^2)*J_(5/2)
    + 5*(1+q^2)^2*J_(7/2)/4
    = 315*q^4/8 * 2F1(7/2,11/2;3;q^2).

The last identity follows coefficient by coefficient from the
hypergeometric series. Multiplying by -n/(432*s^(3/2)) gives the stated
closed average. Thus the result is not a fit to the quadrature samples.

## What the regularity means, and does not mean

The source lives in SO(3), while this probe trajectory is in SO(6).
Passing through the transverse origin does not intersect the source
sphere. Its finite extent is genuine separation, not a gravitational
horizon or a quantum-to-classical transition. In particular, substituting
a=n/6 for the rank-one mutual point-probe edge would be wrong: the
large-rank approximation does not supply that edge a physical radius.

There is also a global polynomial bound available for the scalar source
symbol. With c=cos(theta), its instantaneous orbital integrand is

    -n*sqrt(u*w)*c*(u+w+b+7*sqrt(u*w)*c)
       /[432*(u+w+b+2*sqrt(u*w)*c)^(7/2)].

The denominator is at least b^(7/2). Taking absolute values and using
sqrt(u*w)<=(u+w)/2 gives

    |<W_grav>| <= n/[432*a^7] *
                 [9*(u+w)^2/4 + a^2*(u+w)/2].

This polynomial bound is now implemented and tested, but has not yet
been used to bound the receiver. The mutual point edge still requires
separate treatment.

## Follow-through: action derivatives and physical signal change

The finite-source module also implements the exact scalar gradient and
Hessian in the actions K,L, with physical u=6*K/eta,w=6*L/eta, where eta
is the finite reduced mass. Multiplicity counts identical source blocks,
each of its specified rank. These derivatives, including the equal-action
case, agree with independent 45-digit differentiation. The one-action-zero
limits are implemented analytically rather than dividing by zero.

For a dimensionless derivation scale u,w by a^2 and put b=1. Then

    d = sqrt((u-w)^2+2*(u+w)+1), s=(u+w+1+d)/2,
    s_u=(1+(u-w+1)/d)/2, s_w=(1+(w-u+1)/d)/2,
    s_uu=2*w/d^3, s_ww=2*u/d^3, s_uw=-(u+w+1)/d^3.

Let P=u^2*w^2*s^(-11/2), z=u*w/s^2 and A_i=partial_i log(P).
Differentiating C*P*F(z) gives

    H_i = C*P*(A_i*F + F'*z_i),
    H_ij = C*P*[(A_i*A_j+A_ij)*F
               +(A_i*z_j+A_j*z_i+z_ij)*F' + z_i*z_j*F''].

The code differentiates s,z and log(P) analytically and applies the
action conversion factors. This supplies a tangent and a pointwise
Hessian, NOT a uniform Hessian bound over evolving quantum fluctuations.

`finite_source_affine_audit` in `bmn_orbital_calibration_gate.py` replaces
the two source-edge tangents while retaining the mutual point-edge
tangent. Branch A has one rank-S block, B has two rank-S/2 blocks. For a
block rank n and total source rank S the previously included classical
size coefficient is

    c9_classical = -385*S*n^2/27648 * eta^(5/2).

It is SUBTRACTED when the full-size kernel is inserted. The remaining
old coefficient is the branch-common finite-N term

    c9_residual = -385*S/55296 * eta^(5/2).

This residual is retained at its old truncated order; the full finite-N
orbital correction is not known from the present calculation. Tests
check the decomposition and that both corrected generators still
annihilate the exact free total-center vector.

At S=1e8 and the previous readout time:

    old leading-resummed means       787.07829347, 819.07829340
    finite-source affine means       782.08905118, 817.51957974
    affine variances                 1, 1
    affine mean changes              -4.98924229, -1.55871366
    new / old affine separation      1.10720402004

The mean changes persist at S=1e10. Unlike the common leading-ellipticity
shift, this correction changes the branch contrast by about 10.7%.
The old nonlinear trace-distance and decision-error bounds MUST NOT be
transferred to this new affine comparison. Its module outputs therefore
make no finite-source decision-error certification.

Five follow-through tests add high-precision action derivatives, boundary
and reduced-mass checks, the global polynomial bound, the free-center and
c9 decomposition, and persistence of the affine signal correction.

## Literature and next decision

The interaction is derived from established fluctuation spectra and the
finite-size supergravity/matrix comparison of
[Lee, McLoughlin and Wu](https://arxiv.org/html/hep-th/0409264).
Their Sections 5-6 distinguish curvature from finite-N corrections.
Do not relabel our closed special-case average as a new interaction;
priority for its explicit algebra or the conditional bound is unestablished.

Gap-based matrix geometry and proposed horizons also have direct prior
art: [Berenstein and Dzienkowski](https://arxiv.org/html/1311.1168)
study thermal BFSS fermion gaps and the failure of integrating out probe
connections. Their horizon interpretation is a proposal, not an
established identification with classical records. Our cold transverse
sphere setup does not realize their gapless region.
[Berenstein and Trancanelli](https://arxiv.org/html/1011.2749) instead
derive intersection tachyons for displaced fuzzy spheres; SO(3)
intersection must not be confused with our SO(6) passage through zero.

Next: derive a uniform comparison remainder using the finite-source
extent and the now-tested derivatives. A convex action rectangle around
the evolving coherent means is a possible good sector; the global
polynomial growth bound can control its complement with Poisson moments.
That rectangle would be a proof device, not a Hamiltonian cutoff.
The scalar branch contrast is now calculated. Keep the mutual point edge
and finite-N residual terms separately identified.
Then decide whether the long-time effective model can be matched tightly
enough to say anything about physical records. Prepared geometry, joint
access without redundancy, and the missing common-emergence mechanism
remain the central limits. More scalar coefficients alone do not meet
the user's goal.

### Concrete next-bound outline, not yet a certificate

For a good rectangle 0<u0<=u<=u1,0<w0<=w<=w1, the functions s(u,w)
above are increasing in both arguments. Let s0=s(u0,w0), and let

    d0^2 = distance([u0,u1],[w0,w1])^2 + 2*(u0+w0)+1,
    z1 = u1*w1/s0^2 < 1.

The latter inequality is a condition on this sufficient bounding method,
not a singularity of the physical finite-source function. Shrink the
rectangle or sharpen z's bound if this loose z1 exceeds one.
Since 0<=s_i<=1, absolute second derivatives are bounded componentwise by

    B_s = [[2*w1, u1+w1+1], [u1+w1+1, 2*u1]] / d0^3.

Set v=(w1,u1) and let e=(1,1). Then conservative bounds are

    |z_i| <= v_i/s0^2 + 2*z1/s0,
    |z_ij| <= offdiag(1)/s0^2
                + 2*(v_i+v_j)/s0^3 + 6*z1/s0^2
                + 2*z1*B_s,ij/s0,
    |A_i| <= 2/(u0,w0)_i + 11/(2*s0),
    |A_ij| <= diag(2/u0^2,2/w0^2)_ij
                  + (11/2)*(B_s,ij/s0+1/s0^2).

Combining these with the exact derivative identity, P<=u1^2*w1^2/s0^(11/2)
and F^(j)(z)<=F^(j)(z1) gives a uniform absolute Hessian. It is deliberately
loose; test it against independent differentiation and determine whether
it actually closes the window rather than presuming so.

The good-rectangle remainder uses centered second/fourth Poisson moments.
For the complement use four Chernoff tails with the uniform evolving
minimum/maximum means. The global source growth bound is c2*(K+L)^2
+ c1*(K+L), and K+L is Poisson on the coherent comparison. Raw moments
through eight thus bound its weighted complement without changing H
outside the rectangle. Apply a triangle across noncommuting edges.

Any old floor on the separate truncated finite-N or radial terms remains
part of that specified model; removing the classical source-size cutoff
does not silently remove or validate these other continuations. Numerical
evaluation of an analytic bound is still not interval-certified rounding.
