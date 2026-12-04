# C3: source-blind polarization, retarded leakage, and its fragility

Status: analytic electromagnetic transfer factors and four tests. The
finite-aperture quantum covariance and full detector channel remain open.
This is a known Maxwell construction applied as a feasibility gate, not
a new derivation of causality or an established horizon information bound.

## Conserved source and retarded field

Use a neutral point dipole at x_A with moment p(t) z_hat:

    rho(t,x)=-p(t) z_hat dot grad delta(x-x_A),
    j(t,x)=p_dot(t) z_hat delta(x-x_A).

The distributional continuity equation holds exactly. This is the leading
multipole of a finite neutral source, not a variable nonconserved charge.
Finite source size corrections must be controlled in a physical embedding.

In flat spacetime, with c=epsilon0=1 and the exp(i omega t) transform,

    G_E(r,omega)=exp(i omega r)/(4 pi) *
       [(3 nn-I)(1-i omega r)/r^3 - (nn-I) omega^2/r].

This follows from the retarded Lorenz-gauge potentials
phi=[n dot p/r^2+n dot p_dot/r]/(4 pi), A=p_dot/(4 pi r),
evaluated at retarded time. It retains static, induction, and radiation
terms. The prior worldline treatment in Biggs/Maldacena integrated out
these propagation details at leading low frequency; see the C2 note.

Place the body at the origin, source at (0,0,b), and a receiver at
(r,0,0), with r,b much larger than the body radius. Let ell=sqrt(r^2+b^2).
The source's static and induction fields point along the same vector
(3 nn-I) z_hat. A receiver polarization proportional to

    u=(2 b^2-r^2, 0, 3 r b)

is orthogonal to that vector. Normalize u to unit length. It uses the
known source geometry but NOT the unknown sign of its branch label.
The receiver remains sensitive to a body dipole along z since u_z!=0.
At (-r,0,0), change the z component's sign, or use the equivalent overall
sign convention in the code.

This cancels the entire direct static AND induction signals at an ideal
point, at every time. It does not cancel the radiative signal:

    u dot (nn-I) z_hat = -2 u_z/3.

Thus direct leakage is proportional to p_double_dot(t-ell)/ell. It
occurs during switching, not throughout a strictly stationary plateau.

## Body response and the first propagation correction

For an isotropic body susceptibility chi(omega), the transfer to a receiver is

    G_direct = u^T G_E(x_r-x_A,omega) z_hat,
    G_body = u^T G_E(x_r,omega) chi(omega) G_E(-x_A,omega) z_hat.

These are explicitly retarded flat-space kernels. They are not the exact
Schwarzschild Green function. The source-to-body electric field is axial,
so its radiative term vanishes; the body-to-receiver path is transverse.

For zero static response, chi=i B omega+O(omega^2),

    G_body=O(omega),  G_direct=O(omega^2).

However, the coefficient of the direct term can be large compared with
the weak body response. At low frequency,

    |G_direct/G_body|
       = [4 pi b^3 r^3/(3 B ell)] |omega| + O(omega^2).

Suppressing direct switching radiation relative to the induced signal
requires tau >> 4 pi b^3 r^3/(3 B ell), not merely tau >> b,r.
If B scales as the fourth power of body size while b and r are comparable
and much larger, this is a demanding hierarchy. The C2 illustrative
dimensionless numbers did NOT satisfy a specified physical hierarchy.

The switching leakage still has no DC component. Under stationary noise
with a nonzero low-frequency floor, fixed switching profiles alone need
not acquire information proportional to the holding time. But the
numerical C2 bound does not survive unchanged: the physical direct term,
all body dipole components, and full field covariance must be included.

## A small alignment error changes the long-time conclusion

Tilt the ideal polarization by delta toward the source static-field
direction. The direct DC transfer becomes

    G_direct(0)=sin(delta) |G_E(x_r-x_A,0) z_hat|.

For a source held in either of two opposite stationary dipoles, this is
a persistent signal of order delta. With a stationary finite noise floor,
its integrated discrimination metric can grow as delta^2 L, where L is
the holding time. Keeping that contribution bounded requires alignment
accuracy scaling at least as L^(-1/2), with geometry/noise prefactors.

Consequently a strict holding-time-independent information bound is not
robust for arbitrary exterior receivers. Direct Coulomb information was
always available. The C2 bound concerns a specified body-response channel;
it is not evidence that exterior observers generally cannot read the source.
Finite source size, finite aperture with uniform polarization, and omitted
curvature corrections can likewise reintroduce a DC term. One must take
the approximation and long-time limits in the right order.

## What this changes in the program

The useful physical framing is a comparison between ABSORPTIVE LOSS and
CONSERVATIVE RECORD EXPORT, not a claim that all exterior information is
hidden by a horizon. The first is sensitive to B; the second may use A or
the direct source field. This is a quantitative qualification of the
motivating analogy, but not a universal co-emergence mechanism.

The next worthwhile gate is a gauge-invariant, finite-aperture multipole
receiver, rather than a perfectly oriented point. For example, a closed
surface enclosing the body but not the source can separate regular
external static harmonics from induced decaying harmonics. That is a
possible operational channel definition, not yet an implemented detector
or a proof that several localized observers have independent records.
Its quantum noise, communication time across the aperture, meter
backaction, and imperfections must be calculated explicitly.

Code: dipole_receiver_geometry.py. Four tests verify transfer conventions,
the exact polarization cancellation and nonzero body sensitivity,
low-frequency orders and coefficients, and alignment-induced DC leakage.

    python -m unittest test_dipole_receiver_geometry -v
