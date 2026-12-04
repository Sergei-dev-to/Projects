# Null generators at the cap rim

For the stationary capped bubble of the [short note](../paper/short-note/main.tex), let \(\rho^2=y^2+z^2\). Its shift is \(v=W(x^2+\psi(\rho^2)-1)\), where \(\psi=0\) for \(\rho\le a\) and \(\psi\) increases outside the cap. Near the wall \(W(\phi)=-1-\phi/2\). Use the orthonormal frame \(e_0=\partial_t+v\partial_x,\ e_1=\partial_x,\ e_A=\partial_A\) for \(A=y,z\).

Each rim generator has finite remaining affine length and bounded
curvature in a parallel frame. We show that it has no endpoint in
any \(C^2\) extension.

Consider the front rim at \((x,y,z)=(1,a,0)\). Rotations give the
other front generators, and time reversal gives the rear ones.
On the stationary null orbit, \(\ell=e_0+e_1=\partial_t\) and
\(\nabla_\ell\ell=-\ell\). Thus \(K=e^t\ell\) is an affine tangent
and the remaining affine length is \(e^{-t}\).
All derivatives of \(\psi\) vanish at \(a^2\). The metric and its
derivatives on the orbit thus agree with those of the planar product
metric on the cap. The transverse vectors \(e_y,e_z\) are parallel,
as is \(N=e^{-t}\nu\), where \(\nu=(e_0-e_1)/2\).
Only the curvature component in the two-dimensional factor can be
nonzero. In \(R(K,N,K,N)\) the exponential factors cancel, so this
component is stationary and finite.

Suppose the generator has an endpoint in a \(C^2\) extension.
Its tail lies in a convex normal neighborhood of the endpoint
(Kunzinger, Steinbauer and Stojković, Theorem 4.1). In normal coordinates
based at a point on the tail, the geodesic is a straight radial line
in its affine parameter, so it continues through the endpoint.
The tangent \(K\) and the parallel vector \(e_y\) have finite limits.

From these limiting initial data, continuous dependence in the extension
gives a common positive length for the transverse spacelike geodesics
\((t,1,a+\eta,0)\) launched along \(e_y\) at late \(t\).
The paths are geodesics since \(\nabla_y e_y=0\). Parallel transport
of \(K\) along them gives \(\widehat K=e^{t-(v+1)/2}\ell\).
Curvature continuity in the extension bounds the transported component
at each fixed small \(\eta\). Using \(R(\ell,e_y,\ell,e_y)=v_{yy}-v_y^2\),
\[
 R(\widehat K,e_y,\widehat K,e_y)
   = e^{2t-(v+1)}(v_{yy}-v_y^2),
 \qquad v=v_{\rm cap}(1,a+\eta,0).
\]
If the last factor vanished on a whole interval to the right of
the rim, \(e^{-v}\) would be affine there. Its derivative vanishes
at the rim, so \(v\) would stay at \(-1\). Past the rim,
\(v=W(\psi((a+\eta)^2))<-1\) for \(\eta>0\). Choose a fixed \(\eta\)
within the common launch interval where the last factor is nonzero.
At that \(\eta\) the contraction diverges as \(t\to\infty\),
contradicting curvature continuity at a regular endpoint.

The convex normal neighborhood used above is supplied by [Kunzinger, Steinbauer and Stojković, *The exponential map of a \(C^{1,1}\)-metric* (2014), Theorem 4.1](https://doi.org/10.1016/j.difgeo.2014.03.005). The [symbolic check](../paper/supplement/scripts/flat_cap_partial_extension.py) verifies the transport and curvature identities.
