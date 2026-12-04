# Orbital truncation, calibration, and a known resummation

## Outcome

The first omitted orbital term shifts the proposed two-probe readout by
about72.37 comparison standard deviations, almost equally in both source
branches. In the ENLARGED restricted normal form, retaining the old
threshold has error at least .4970. Recalibrating with the computed term
retains a conditional error upper bound .00817678.

Thus the previous small-error result was not robust to its orbital
truncation. This does not prove that the full matrix theory destroys the
signal: the leading branch separation survives this correction. It also
does not establish full-matrix validity after one more term is added.

The coefficient independently matches an expansion of an already
published gravitational potential. It is not a new physical interaction
or evidence for a new classicality mechanism.

## Exact sixth-order determinant

For the same q_source=1/3, SO(6) elliptic orbit and one-loop conventions,

    W_epsilon6 = -2695*n/4608 * epsilon^6/r^9 + higher inverse powers.

The epsilon^6 coefficients at lower odd inverse powers throughr^-7 vanish.
The sign is that of W, the negative of the quoted Lorentzian action.

`bmn_orbital_ellipse_vertex.py` uses epsilon*dW/depsilon to fix one
ellipticity insertion cyclically. A linear insertion has weight1 and an
epsilon^2 seagull weight2. Dividing by the total ellipticity degree gives
the correct coefficient, including all positions of the remaining
insertions. Frequency-shift orders0,2,4,6 are retained as required; an
explicit guard rejects any word requiring unimplemented higher orders.
This is not an instantaneous eigenvalue calculation.

Each vertex has source-generator degree at most2 minus its ellipticity
degree and radius degree. A word at epsilon^e/r^p therefore has generator
degree at mostp+1-e. SO(3)-invariant normalized traces are polynomials in
C2=(n^2-1)/4 of degree at most floor((p+1-e)/2). At e=6,p=9 that bound is2.

Exact Gaussian-rational ranks1,2,3 give, respectively,

    -2695/4608, -2695/2304, -2695/1536.

Consequently W/n has no C2 or C2^2 contribution at this order. This
establishes the stated fixed-order all-rank coefficient, not an all-order
rank identity. Reducible source blocks add in the one-loop probe-source
determinant. The coefficient is therefore identical for the two prepared
source partitions at equal totalS.

Independent controls include the published quartic leading and subleading
coefficients and the earlier unrooted determinant enumerator. The ghost
sector is also computed by a separate scalar resummation: absorb
epsilon^2+C2/9 into the propagator mass, enumerate only balanced +/-2
linear harmonics, and expand the resulting loop integrals. Its no-linear-
insertion square-root term is essential. It agrees with the word sums.

## Literature connection: do not claim coefficient novelty

[Lee, McLoughlin and Wu, hep-th/0409264](https://arxiv.org/html/hep-th/0409264),
Eq141 and Section6.2, give a graviton-limit potential and compare its
orbital average with the quartic result of
[Shin and Yoshida, hep-th/0409045](https://arxiv.org/html/hep-th/0409045).
Their potential supplies an independent check AND a way to avoid a long
sequence of separate leading-homogeneity ellipticity calculations.

Writing q=epsilon/r and c=cos(theta), substitution of the orbit gives
the following dimensionless averaged Lorentzian action per mass product,
with r^-3 outside:

    A(q)=<(q*c*(1+q^2)+7*q^2*c^2)
           /[432*(1+q^2+2*q*c)^(7/2)]>_theta.

Its q^4,q^6,q^8 coefficients are

    35/384, 2695/4608, 35035/16384.

This identifies the computed sixth-order term as an expansion of known
gravitational response. Narrow searches for the coefficient did not find
it written separately; that is irrelevant to this substantive prior art.

## Closed leading shape, and its scope

Let x=q^2. The average can be written

    A(q)=(35/384)q^4 F(x),
    F(x) = 2F1(7/2,11/2;3;x),  0<=x<1.

One derivation uses D=1+q^2+2q*c. The numerator becomes
[7D^2-12(1+q^2)D+5(1+q^2)^2]/4, and
<D^-nu>=2F1(nu,nu;1;x). Combining those series yields the expression above.
Equivalently the coefficient of q^(2n),n>=2, in A is

    [(1/2)_n/n!]^2
      * n(n-1)(2n+1)^2(2n+3)(2n+5)/4860.

`bmn_leading_orbit_shape.py` checks the closed form against direct angular
quadrature of the published potential. Its positive series coefficient
ratio for F is

    f_(j+1)/f_j = (2j+7)(2j+11)/[4(j+3)(j+1)].

This ratio decreases toward1. A geometric majorant gives explicit scalar
tail bounds, also for the first two derivatives. At x=.01,

    F(.01)=1.06657879405,
    F+x*F'/2=1.10110804531.

The second number is the leading counter-frequency multiplier. Keeping
only epsilon^6 would instead give1.09625, so adding that term does not
exhaust even the known leading-shape response.

This is a resummation of the PUBLISHED GRAVITON-LIMIT potential, not the
entire finite-rank matrix determinant, finite-source-size response, or
all-loop action. The exact matrix calculation agrees through the orders
checked. A scalar series tail bound is not yet a quantum-channel norm
bound for the inverse-action operator near rare K,L sectors.

## Enlarged conditional receiver calculation

For relative mass eta, the added Hamiltonian term is h(K)L^3, where

    h(K)=-216*d9/(6K)^(9/2),
    d9=(2695*N_product/4608)*eta^(3/2).

The eta power is3/2, not the5/2 of the old quartic r^-9 term. Direct
substitution K=eta*r^2/6,L=eta*epsilon^2/6 verifies the physical amplitude.
The three-edge network tangent gains h'(A)B^3 on its carrier generators
and3h(A)B^2 on its counter generators.

The additional nonlinear norm bound uses

    R=h(A)[3B(L-B)^2+(L-B)^3]
      +h'(A)(K-A)(L^3-B^3)+r_h(K)L^3.

Sixth Poisson moments and the same explicit clipped-floor correction
bound this remainder uniformly along the coherent comparison. Direct
Poisson sums test the bound independently. The existing radial source
channels are retained, NOT extended: their next ellipticity orders
remain unknown and outside the reported bound.

The original defaults remain available to reproduce the old restricted
model; `include_ellipse6=True` selects the enlarged one. A readout-time
override compares both models at EXACTLY the same time.

For S=1e8,r=10S/6,rho=2,q=.1,target half-gap16:

    time                         7.42347436e30 mu^-1
    old threshold                727.06208801
    shifts of the two means      72.36814588, 72.36814587
    error LOWER bound, old rule   .4970032170
    error UPPER bound, new rule   .0081767765
    included-source escape       .00801127, .00540585.

The lower bound uses Cantelli in the wrong-side direction and subtracts
the enlarged model's branch trace-distance bound. It is not inferred
from separated means alone. At S=1e10 the shift remains72.36814712 and
the old-rule lower bound becomes .49956319. IncreasingS does not cure
this calibration error at fixed fractional ellipticity and fixed signal.

## Consequence for the program

Do not conflate preservation of distinguishability with validity of a
specified readout. The record comparison had implicitly required a
much more accurate dynamical calibration than the action truncation
provided. This operational failure is now explicit and reproducible.

The next calculation should use the known resummed leading shape and
derive a uniform operator/comparison bound, with a stated continuation
for rare L/K approaching1. Do not proceed by blindly calculating more
individual leading ellipticity coefficients. Finite-size shape terms,
the next radial vertices, other source modes and higher-loop long-time
errors still require separate treatment. A calibrated two-probe joint
readout remains short of redundant public records and emergent causality.

Ten new tests: four determinant/certificate tests and six
shape/calibration/operator-normalization tests. Research priority for the
operational comparison is unestablished; the physical interaction is
already in the primary literature.

### Bound outline, subsequently implemented conditionally

Follow-up: `BMN_RESUMMED_SOURCE_GATE.md` implements and tests the outline
below for the explicitly continued leading-shape operator. Its conditional
error bound is .00827941 at S=1e8,target16,cap=.02. Full matrix matching is
still not proved. The same note derives a separate finite-source scalar
kernel; that kernel has not yet been included in the operator bound.

For H=C*K^(-7/2)*L^2*F(x),x=L/K, direct differentiation gives

    H_KK=C*K^(-11/2)*L^2*[63F/4+9xF'+x^2F''],
    H_KL=-C*K^(-9/2)*L*[7F+13xF'/2+x^2F''],
    H_LL=C*K^(-7/2)*[2F+4xF'+x^2F''].

On the convex sector K>=f,L<=x_cap*K, positivity of the shape series
bounds these Hessians by their absolute coefficient bounds at f,x_cap.
The joint coherent comparison supplies centered Poisson moments for the
second-order Taylor remainder. Verify these formulas independently before
using them in code.

Outside that sector choose and state a bounded-shape continuation,
for example floor K and cap x. For independent Poisson means a,b the
Chernoff exponent for L>x_cap*K is

    b*(exp(t)-1)+a*(exp(-x_cap*t)-1),
    t=log(x_cap*a/b)/(1+x_cap)>0.

Use uniform extrema of the evolving means, and include the K-floor tail.
Polynomially weighted bad-sector norms can be bounded by Cauchy-Schwarz
and Poisson raw moments through order8. This explicitly addresses the
otherwise singular hypergeometric operator when rare L/K approaches1.
These formulas were not included in this note's epsilon^6 receiver bound.
The follow-up implements and verifies them; matrix matching remains open.
