# Folded pulses and a nonuniform target-map approximation

Date: 2026-09-07. Formal classical regime check, not a quantum record result.

Follow-up: `C1_INCOMING_STATE_RESULT.md` gives a pure incoming-channel
quantum preparation with this semiclassical contour. Its exact energy
statistics do not resolve the target contact prescription below.

## Result and its limit

A number-conserving weak pulse can have an interior four-edge region even
though its asymptotic scattering map is monotone. The leading published
target-kernel contribution stays smooth and admits an accurately bounded
amplitude expansion. However, inserting the same classical distribution
in the displayed quadratic CONTACT kernel produces a contribution larger
than that leading signal for sufficiently narrow pulses. The displayed
regular terms cannot cancel it in the checked examples.

Crucially, a no-fold control has the same enhancement. This is NOT evidence
for a fold-triggered transition of classicality or target geometry. It
prevents interpreting a leading-kernel calculation as a controlled full
target-field calculation. Higher kernels and quantum contact ordering
remain unresolved. No originality claim is made for the physical map or
for the familiar general phenomenon of nonuniform asymptotic expansions.

## Source and scope

[Dhar, Mandal and Wadia, hep-th/9503172v2](https://arxiv.org/html/hep-th/9503172),
Section 5 now read, gives G1 and G2, including a delta-function term in
G2, to the stated asymptotic and fluctuation orders. Its commutator check
keeps a lower-limit logarithm needed for cancellation. It is not an
all-orders quantum dictionary for arbitrary folds. Our calculation below
inserts classical phase-space distributions into these displayed kernels;
it does not establish their validity in this joint narrowing limit.

## A finite-area pulse, not the old finite ring

Write mu>0 for the magnitude of the reference Fermi energy -mu. Define
Q=q/sqrt(2*mu), P=p/sqrt(2*mu), and an incoming boundary label y. The exact
inverted-oscillator boundary is

    Q= -[(1-a(y))*exp(t-y)+exp(y-t)]/2,
    P= -[(1-a(y))*exp(t-y)-exp(y-t)]/2.

It obeys Qdot=P, Pdot=Q and P^2-Q^2=-(1-a). At fixed t the absolute
Jacobian of (q,p) with respect to (y,a) is mu. Use

    a(y)=epsilon*h(y/sigma),
    h(z)=(z^2-1)*exp(-z^2/2), sigma^2=kappa*epsilon.

The integral of a vanishes exactly. Positive and negative strip areas
are equal, so this is a number-conserving classical Fermi-surface
deformation, not a nonnormalizable draining background. The number of
semiclassical cells moved on either side is

    N_moved = mu*epsilon*sigma*exp(-1/2)/(pi*hbar).

That is a pulse-dependent phase-space count, not a universal classicality
threshold. Many occupied cells require mu*epsilon^(3/2)/hbar large for
fixed kappa. This is only a necessary resolution consideration; no exact
finite-hbar Slater preparation or quantum error estimate is supplied here.

## Interior versus asymptotic folds

Let D=1-a+a'. The asymptotic retarded-time map has derivative D/(1-a).
If D>0, it is monotone. But Q_y vanishes when

    t_turn(y)=y-log(D)/2.

Additional interior extrema are possible when this turning-time map
ceases to be monotone:

    t_turn'=(1-a+3*a'/2-a''/2)/D.

Thus outgoing monotonicity does not suffice to exclude temporary interior
folds. For the pulse above at y=0 the numerator is
1+epsilon-3/(2*kappa). With kappa=.5 it is negative at small epsilon,
while D remains positive. At epsilon=.01,t=0 there are three Q extrema.
At Q=-1.0035 there are four momenta:

    -.10559124354, -.04849561684, .03904506600, .10414649203.

These are divided by sqrt(2*mu). The full contour at this time stays
Q<-1 in the checked family. The algorithm rejects profiles for which
that support condition fails instead of silently omitting the region.

For kappa=2 and small epsilon the control has one turning point and two
edges, yet exhibits the same map enhancement below. A useful sufficient
condition excluding extra extrema is

    1 - ||a||inf - 3*||a'||inf/2 - ||a''||inf/2 > 0.

For this Gaussian derivative profile, ||h''||inf=3 and ||h'||inf is
obtained at z^2=3+/-sqrt(6). The condition holds for the small-epsilon
control values used here. No claim of a universal fold number follows.

## Leading target kernel: an apparently successful first check

Set cB=(2/pi)^(1/4), f(alpha)=J0(2*sqrt(cB*alpha))/(2*sqrt(pi)),
x=log(mu/2)/2+xi, r=exp(-xi). The leading kernel contribution divided
by mu is the signed strip integral

    L = integral dy integral_0^a(y) db f(A-B*b),
    A=2*r*cosh(y-t), B=r*exp(t-y).

Its amplitude approximation is a*f(A)-B*a^2*f'(A)/2 under the y integral.
The absolute integrated remainder is bounded by

    cB^2/(24*sqrt(pi)) * integral dy B^2*|a|^3,

using |f''|<=cB^2/(4*sqrt(pi)). The numerical quadrature truncates the
Gaussian coordinate at |z|=12; that quadrature and tail control is distinct
from the analytic amplitude bound. It is not an interval-certified run.

At t=0, with sigma^2=kappa*epsilon, the scaled limit is

    L/(epsilon^2*sigma)
      -> r*f'(2*r)*(2*kappa*sqrt(2*pi)-3*sqrt(pi)/8).

The linear and quadratic contributions are both of this order because
the pulse has zero total area. For kappa=.5,xi=3 the limit is
-.0220954137772. Values at epsilon=.02,.01,.005 are
-.02218157626,-.02213849224,-.02211695227. The bound passes independent
checks. This controls ONLY the amplitude expansion of the leading kernel.

## The contact term changes the assessment

Define local deviations delta_mj(q)=integral dp p^j delta_u(p,q). The
delta(alpha-alpha') part of G2 gives the following formal classical term:

    T_contact = exp(-x)/8 * integral dq f'(-q*exp(-x))
                               *[delta_m0^2+delta_m1^2/q^2].

The factor exp(x) from the delta-function Jacobian is essential. In our
dimensionless variables, delta_nj=integral dP P^j delta_u, this becomes

    T_contact/mu = r/2 * integral dQ f'(-2*r*Q)
                               *[delta_n0^2+delta_n1^2/Q^2].

We obtain these moments from ALL boundary intersections. A separate
phase-strip integration matches the sliced leading-kernel result and
verifies zero net area, checking normalization independently.

In the narrowing family Q+1=O(epsilon), P=O(sqrt(epsilon)), the contact
term is O(epsilon^2). The leading signal is O(epsilon^(5/2)). Thus their
ratio can grow like epsilon^(-1/2), despite decreasing pulse amplitude.

For kappa=.5,xi=3, all entries below are divided by mu:

| epsilon | Leading kernel | Contact | Displayed G1 correction | Regular G2 absolute bound |
| --- | --- | --- | --- | --- |
| .02 | -8.87263e-7 | -9.19609e-7 | -5.57089e-9 | 1.43582e-8 |
| .01 | -1.56543e-7 | -2.30685e-7 | -9.82752e-10 | 1.79381e-9 |
| .005 | -2.76462e-8 | -5.77707e-8 | -1.73546e-10 | 2.24167e-10 |

The regular G2 bound follows from (alpha*f')'=-cB*f, |P/Q|<1, and
bounded f and f'. Its divided-difference kernel has a removable diagonal
singularity. With f0=1/(2*sqrt(pi)), I0=integral|a|dy and
Ialpha=integral|a|*max_b(A-B*b)dy, the bound is

    2*r^2*f0^2 * [(I0^2+cB*I0*Ialpha)/sqrt(2)
                                  +sqrt(pi)*cB^2*I0^2/2].

Code uses exact I0 and full-line Gaussian upper bounds for Ialpha, not
a truncated numerical kernel norm. This is O(epsilon^3), so these
displayed regular terms cannot cancel the O(epsilon^2) contact term.
The G1 correction is evaluated with the cancelling combination 2*x+c+1;
one must not invent a spurious log(mu) enhancement by separating it.

No-fold control, kappa=2,xi=3: contact/leading magnitude ratio is .6660,
.9451,1.3389 at epsilon=.005,.0025,.00125. It grows without an interior
fold. Therefore the enhancement is not a candidate common transition.

## What remains unproven

The contact insertion above is classical. A coincident product of
fermionic densities is not automatically the square of its mean.
Ordering, contractions, background subtraction and the microscopic
regulator must be matched to the physical target operator. Unknown
higher kernels may require resummation in this regime. These calculations
do not prove a failure of the exact string dictionary, nonclassicality,
loss of target access, or a new mechanism. We cannot yet carry the native
record result across this map.

[Mukhopadhyay, hep-th/0406029v2](https://arxiv.org/html/hep-th/0406029),
Sections 5.1-5.3 now read, fixes collective stress-tensor subtraction by
matching the underlying collective Hamiltonian counterterm in its stated
static/draining-background regime. The finite Schwarzian term survives
the cancellation of the singular part. This is not a prescription already
verified for the target G2 composite here; its metric approximation and
background must not be silently transferred to our folded pulse.
Search matches alone do not establish novelty or the absence of a known
resolution. The matched contact prescription is the next gate; stop more
classical receiver or width sweeps until it is identified.

## Reproduction

`python c1_map_regime.py` prints both families and the map-term table.
Eight tests cover classical flow, derivatives, number balance/Jacobian,
folds versus scattering, Bessel identities, amplitude remainders, an
independent slice/strip comparison, and the no-fold control. Combined
focused suite:50 tests/7.557s. The eight new tests also pass after the
final outside-reference-support guard (4.772s). Last full suite remains739/366.453s,
not rerun after standalone additions. No command is still running.
