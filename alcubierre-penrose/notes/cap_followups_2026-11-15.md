# Time-dependent rounding and transverse shifts at a cap

2026-11-15

These calculations change assumptions of the stationary scalar-shift criterion
in the [short note](../paper/short-note/main.tex). They give two smooth
continuations and a restriction on one proposed stretching mechanism. The
metrics are prescribed. There is no coupled evolution law for the matter
supporting the bubble.

The [cap and radiation check](../sim/time_dependent_cap_check.py) and
[transverse shift check](../sim/transverse_shift_check.py) use SymPy. Run from
the repository root:

    python sim/time_dependent_cap_check.py
    python sim/transverse_shift_check.py

## 1. A rounded front that becomes planar asymptotically

Write \(s=x-x_H\) and
\(v_0=-1-\kappa s+s^2d(s,y,z)\) near the stationary cap, with
\(\kappa>0\). At late times change the shift to
\[
 v=v_0+\epsilon e^{-\gamma t}h(s,y,z).
\]
The correction can be switched on smoothly at finite time and localized
spatially. Use \(U=e^{-\kappa t}\), \(s=UV\), and \(p=\gamma/\kappa\).
The exact metric in the chart is
\[
 ds^2=U^2(dV+B\,dU)^2-\frac{2}{\kappa}dU(dV+B\,dU)+dy^2+dz^2,
 \qquad
 B=\frac{V^2d(UV,y,z)+\epsilon U^{p-2}h(UV,y,z)}{\kappa}.
\]
The longitudinal determinant is \(-1/\kappa^2\). The leading new term in
\(g_{UU}\) is \(-2\epsilon h U^{p-2}/\kappa^2\), and \(g_{UV}\) also changes.

For \(p=2\) choose \(h=y^2+z^2\) on the crossing patch. At every
sufficiently late finite \(t\), the nearby surface \(v=-1\) depends
nontrivially on \(y^2+z^2\), since \(v_{0,x}\ne0\). The perturbation and its
transverse gradient vanish on the axis. The axial metric and the crossing
geodesic are unchanged. At \(U=0\) the new coefficient is smooth, and
the chart attaches to the entire original spacetime by the closed-graph
argument of Appendix A.3. In particular \(U\to0\) takes \(t\) out of every
bounded interval in the original spacetime.

For a smooth \(h\) generically nonzero at the cap, positive integer
\(p\ge2\) gives smoothness, and noninteger \(p>4\) gives at least \(C^2\)
by extending the power through zero. The integer \(p=4\) is already
included. Noninteger exponents in \(2<p<4\) give less than \(C^2\) in
this chart. These are statements about a particular chart and prescribed
decay. They do not establish an optimal or necessary decay rate for
general time-dependent shifts. Cardoso et al. also compare a decay
rate to surface gravity, but there the rate is derived from field
evolution. [Cardoso et al., Eq. (9)](https://arxiv.org/pdf/1711.10502#page=2)

## 2. Lateral stretching of the geometry

Add the transverse shift \(w(y,z)\), meaning components \(wy,wz\)
with constant \(w\), to an otherwise transversely uniform cap. Setting
\(Y=e^{-wt}y\) and \(Z=e^{-wt}z\) makes the transverse factor
\(e^{2wt}(dY^2+dZ^2)\). Its scale is \(a=e^{wt}\). Along an axial
timelike geodesic, a parallel unit transverse vector measures the
mixed curvature \(-a''/a\), with primes here denoting proper-time
derivatives. Since \(U\) vanishes linearly in the remaining proper
time \(\Delta\tau\), setting \(q=w/\kappa\) gives
\[
 \lim_{\Delta\tau\to0}(\Delta\tau)^2 R(u,e_A,u,e_A)=-q(q+1).
\]
Equivalently, the limiting null curvature at the front before the
boost is \(-w(w+\kappa)\). Every constant outward rate \(w>0\) gives a
divergent transverse tidal component, including the local zero-expansion
choice \(w=\kappa/2\). The more general stationary vector-shift expansion
is recorded in [the Natário curvature audit](natario_endpoint_curvature_audit.md).
[Natário, Cor. 1.5](https://arxiv.org/pdf/gr-qc/0110086#page=3)

The scale-factor argument extends to a time-varying \(a\) in this same
warped-product ansatz. If \(|a''/a|\) stays bounded, the linear equation
\(a''=(a''/a)a\) with bounded coefficient bounds both \(a\) and \(a'\)
on a finite proper-time interval. Unlimited local stretching at such a
crossing cannot preserve bounded tides. This leaves open dispersion of
radiation before it reaches the crossing, as well as geometries outside
the ansatz.

## 3. A spherical horizon with inward flow

The zero of the transverse tidal coefficient at \(w=-\kappa\) is realized
by the exact radial shift \(v_r=-\kappa r\), with the origin displaced one
horizon radius behind the chosen front point. The metric
\(-dt^2+(dr+\kappa r\,dt)^2+r^2d\Omega^2\) is contracting de Sitter:
\(R=e^{\kappa t}r\) gives the spatially flat slicing with scale
\(e^{-\kappa t}\). Now set \(U=e^{-\kappa t}\) and \(r=\kappa^{-1}+UV\).
Then
\[
 ds^2=U^2dV^2-\frac{2}{\kappa}dU\,dV+(\kappa^{-1}+UV)^2d\Omega^2.
\]
The join is smooth and nondegenerate with spherical cross-section. This
follows from the full metric; a vanished leading curvature component
alone would not show it. [Volovik, Sec. 4.1](https://acris.aalto.fi/ws/portalfiles/portal/98450442/Painlev_Gullstrand_coordinates_for_Schwarzschild_de_Sitter_spacetime.pdf#page=5)

To fit the annulus into a larger stationary geometry, take
\(v_r=-\kappa r\chi(r)\), with \(\chi=1\) on a collar of
\(r=\kappa^{-1}\) and zero near the origin and far away. The core and
exterior are then flat, and the collar attaches through the same chart
without a surface layer. A radial geodesic launched outward from the
core with Killing energy \(E>1\) reaches the join in finite proper time:
on the outgoing branch \((dr/d\tau)^2=E^2-1+v_r^2\), and the linear
front profile gives the usual \(U\to0\) asymptotic. A separate transition
farther out to a constant vector shift gives a flat drifting exterior.

The Einstein tensor defines a smooth effective source for the taper.
For the radial portion and zero cosmological constant in the field
equation, the energy density measured by the slice normals is
\[
 \rho_{\rm E}=\frac{(r v_r^2)'}{8\pi G r^2}.
\]
The radial mass \(r v_r^2/(2G)\) falls from a positive value near the
collar to zero in the flat exterior, so this construction requires
negative energy density somewhere in the taper. No matter model or
stability of this source is established.

## 4. Radiation and the relevant stress component

In the planar cap chart \(\partial_U=-(\kappa U)^{-1}\partial_t+
V\partial_x\), so the exact transformation is
\[
 T_{UU}=\frac{T_{tt}-2\kappa UV\,T_{tx}+\kappa^2U^2V^2T_{xx}}
               {\kappa^2U^2}.
\]
The simpler formula using \(T_{tt}\) alone applies on \(V=0\). At a
general crossing, \(O(U^2)\) is the condition on the full numerator
for bounded \(T_{UU}\). It says nothing by itself about other components.

For example, in the affine-profile planar cap (\(B=0\)), \(\phi=V\)
is a null massless scalar solution with \(T=dV\otimes dV\). It is
smooth at the join, with \(T_{UU}=0\) and \(T_{tt}=\kappa^2V^2\).
Thus even smooth radiation can have nonzero \(T_{tt}\) at a crossing
with \(V\ne0\). This example gives no decay law for actual incoming
radiation or for its backreaction. The finite-region blueshift in the
stationary flat-front model is discussed by
[Barceló et al., Sec. 3.3](https://doi.org/10.1007/JHEP08%282022%29288).

The earlier [scalar transmission calculations](cap_scalar_transmission.md)
treat reduced wave propagation. The
[matter crossing note](flat_cap_matter_crossing.md) gives an open set
of test-body trajectories and an exact local self-gravitating null pulse
for a specially chosen cap. Those examples have different hypotheses
from a globally coupled, compact bubble carrying a finite warm payload.

