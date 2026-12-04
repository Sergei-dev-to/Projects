# Compact-time point-curvature readout

Status: exact ideal temporal optimization for the pointwise free-field
covariance and a prescribed leading memory wavefront. Finite-aperture
convergence, weighted near-zone errors and an autonomous detector channel
are not established. This is not a physical T=infinity experiment at
fixed source distance.

## Reduction to a known operator

In the canonical normalization of `CURVATURE_APERTURE_ACCESS.md`, a
unit-norm traceless tidal projection at a fixed spatial point has

    K(g,g) = (4 G hbar/5) <g, |D|^5 g>,
    <g, |D|^5 g> = (1/pi) integral_0^infinity omega^5 |ghat(omega)|^2 d omega.

The test g is real and smooth with compact support in I=(-L,T). The
operator is restricted |D|^5, with zero exterior test function, NOT
the spectral fifth power of an ordinary interval derivative.

Let C_D be the difference of the projected Bondi shear in two scattering
alternatives. The leading wavefront at radius r has mean difference

    delta E_D(u) = -C_D h_tau'(u)/(2r),
    h_tau(u)=(1-|u|/tau)_+/tau.

Thus mu(g)=C_D integral h_tau g'/(2r). This uses the same triangular
ordinary-memory profile as the earlier benchmark, not an arbitrary
independent signal amplitude. C_D follows from the specified scattering
momenta. Distances and times are in c=1 units.

The optimal linear squared signal-to-noise ratio is

    Q_point = 5 C_D^2/(16 G hbar r^2) B_tau(L,T),
    B_tau = integral h_tau'(u) G_5(u,v) h_tau'(v) du dv.

The equal-covariance Riesz/measurement argument also gives squared
Uhlmann fidelity exp(-Q_point/4) on this time-smeared field algebra.
Its Helstrom error is only bounded as in the earlier Gaussian analysis.

## Green kernel and checks

The kernel is the one-dimensional s=5/2 instance of the known Boggio
formula. Read the introduction and Theorem 1 of
[Dipierro and Grunau, 1606.03110v2](https://arxiv.org/pdf/1606.03110).
Their theorem supplies the zero-exterior variational solution for all
positive s. The application below is not a new fractional-operator result.

For u,v in I, set delta=u-v and

    zeta = 4(u+L)(T-u)(v+L)(T-v)/[(L+T)^2 delta^2].
    G_5(u,v) = |delta|^4/(18 pi)
          integral_0^zeta t^(3/2)/sqrt(1+t) dt.

The integral is elementary: with q=asinh(sqrt(zeta)), it equals
sinh(4q)/16 - sinh(2q)/2 + 3q/4. The code uses an equivalent algebraic
form and a small-zeta hypergeometric representation to avoid cancellation.
The diagonal is finite. An independent normalization check is

    integral_-1^1 G_5(u,v) dv = (1-u^2)^(5/2)/120.

For tau -> 0 the pulse derivative approaches a derivative of a delta
distribution. Derivative evaluation is continuous on the compact-support
H^(5/2) form domain, so its dual norm is finite and obtained from
partial_u partial_v G_5(0,0). With q=L/T,

    B_0(L,T) = 2 L^2/[9 pi(1+q)^2]
               * [1+8(1-q)^2/(1+q)^2].

In particular,

    B_0(L,L) = L^2/(18 pi),
    B_0(L,infinity) = 2 L^2/pi.

Mixed finite differences of the kernel and shrinking finite-pulse
quadratures check this expression independently. A further admissible
spectral witness g(u)=u(1-u^2)^3 on (-1,1) obtains more than 75% of the
predicted optimum without exceeding it; its covariance is evaluated
directly from its Bessel-function Fourier transform.

## Finite pulse versus impulsive limit

For L=4 and tau=1:

| T | B_tau | B_0 |
| ---: | ---: | ---: |
| 4 | .20476645 | .28294212 |
| 16 | 2.66921416 | 2.81040750 |
| 64 | 7.09782455 | 7.24670056 |
| 1024 | 9.83428862 | 9.96752075 |
| infinity | 10.05436850 | 10.18591636 |

These are temporal dual norms, not detector success probabilities.
The impulsive formula is not substituted for a pulse whose duration
is comparable to its pre-event baseline.

## Interpretation and unresolved limit

The mathematical fixed-start limit is finite even with the bulk point
covariance. In the short-pulse approximation it gives

    Q_point,lim = 5 C_D^2 L^2/(8 pi G hbar r^2).

This is NOT the boundary angular expression: it has an explicit L/r
dependence, and lacks the assumption of independent angular fragments.
With ordinary memory C_D proportional to G m (v/c)^2, the scale involves
(m/m_P)^2 (v/c)^4 (cL/r)^2 as well as the source angular projection.
It cannot be called a universal Planck-mass classicality threshold.

At a practical finite radius, however, the pure 1/r wavefront is only a
leading approximation. Sending T to infinity while keeping that signal
is not a controlled approximation to the full scattering field. The
optimized smearing can put substantial weight at late times, so a
pointwise estimate that near-zone terms are small is not sufficient.
Their contribution must be bounded in the same covariance dual norm.
Neither this bound nor the finite-aperture perturbation bound is done.

The next useful calculation is therefore NOT another error-probability
scan. Derive the full retarded curvature of the conserved scattering
source, or a controlled expansion of it, on the receiver support and
evaluate the discarded terms with the optimized temporal weights. If
those terms dominate before the purported saturation regime, retire
the physical interpretation of this limit while retaining the exact
operator benchmark. Such a failure would not disprove all common-origin
models, but it would prevent a false positive from this example.

Verification: six tests pass in .126s. `python point_curvature_readout.py`
reproduces the table. No apparatus implementation or priority clearance
is claimed by these tests.

### Additional nonuniform-limit warning

The finite pulse is important for more than source energy. At nonzero
aperture a, the ultraviolet spectrum changes to omega^3/a^2. An ideal
delta-prime curvature pulse has signal transform proportional to omega,
so the unrestricted frequency-domain inverse-noise integral then contains
a^2 integral d omega/omega, which is ultraviolet divergent. At the
strict point spectrum omega^5, the same ultraviolet integral converges.
This is a power-counting warning, not yet a proof of the compact-interval
asymptotic with a finite pulse. It identifies a potentially nonuniform
interchange of a->0 and tau->0. Keep tau positive when auditing aperture
corrections; do not claim the impulsive point result is uniform in a.

Final full-suite verification: 506 tests pass in 39.943s. No live sessions.

Follow-up: `RETARDED_QUADRUPOLE_ACCESS.md` now computes all radial powers
of the leading retarded mass quadrupole in this same norm. Persistent
tidal terms invalidate the fixed-radius unlimited-time interpretation;
an intermediate radiation-dominated plateau can still be controlled
parametrically. Full relativistic source and aperture bounds remain open.
