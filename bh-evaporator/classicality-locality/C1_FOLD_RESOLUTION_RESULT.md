# Folding does not erase fixed-resolution distinguishability

Date: 2026-09-07. Status: independently checked application of known
coherent-pulse physics; research priority unestablished. Not a common-origin
mechanism, a gravitational horizon, or a redundant-record construction.

## Source and independent calibration

[Das and Mathur, hep-th/9507141](https://arxiv.org/html/hep-th/9507141)
already derive coherent-pulse folding and its Bessel connected correlator.
The full main text has now been read. We use their free-fermion calibration
model, not an inverted-oscillator simulation or the full string target map.
Set L=2*pi, pulse coefficient C real, harmonic n, and h=hbar. Fold time is
t_f=1/(2|C|n^2) in these conventions. C=.5,n=1 gives t_f=1.

The independent construction uses modes -K,...,K, initially filled through
zero, and the ONE-BODY unitary

    U = exp[(C/h)(S_n - S_n^dagger)],
    V(t) = diag(exp(-i h m^2 t/2)) U V_filled,
    P(t) = V(t) V(t)^dagger.

S_n raises by n and is not cyclic. The lower cutoff stays occupied; the
upper edge is separated from both boundaries. This approximates the
bottomless coherent state, not a physical two-edge gas after a uniform
phase kick. Convergence of the measured observables must be checked.
The finite system evolves exactly unitarily; approximation enters in the
cutoff and its identification with the chiral model.

For bilinears dGamma(A), dGamma(B), connected covariance is
Tr[P A (1-P) B]. An independent two-particle Fock-space calculation checks
signs and ordering. Lowering by p gives the published G(p,t), reproduced
for n=1,2, several times/modes and cutoffs40,55. This is prior-art
reproduction, not a discovery. Off-diagonal quadrature covariances are
nonzero and must not be discarded.

## A bound that includes intermode correlations

The exact Bessel sum and argument are

    G(p,t) = sum_(s>p/n) (ns-p) J_s(z)^2,
    z = (4|C|/h) sin(h p n t/2).

Using sum_(s>=1) s^2 J_s(z)^2 = z^2/4 and Cauchy-Schwarz gives

    0 <= G <= n|z|/2 <= |C| n^2 p |t|.

For Q_p=(alpha_p+alpha_-p)/sqrt(2) and
P_p=(alpha_p-alpha_-p)/(i sqrt(2)),

    Var(h Q_p)+Var(h P_p) = h^2(2G+p).

Consequently the FULL symmetrized covariance Sigma of any fixed finite
set of these quadratures obeys

    lambda_max(Sigma) <= Tr Sigma
        <= h^2(1+2|C|n^2|t|) sum_p p.

No independence assumption is used. This proves concentration for every
fixed linear combination at any fixed time, including after t_f. It is
not uniform at times diverging with 1/h, nor for an increasing mode set.
Concentration is not redundancy, decoherence, or geometric closure.

## Resolution-dependent noise

Let beta_ell(x) be the scaled current beta=2*pi*h*alpha convolved on the
circle with Fourier weights exp(-ell^2 p^2/2). Averaging its variance over
x cancels intermode terms by Fourier orthogonality, EXACTLY, even though
those terms affect every individual detector location:

    V_ell = h^2 sum_(p>0) exp(-ell^2 p^2) (2G(p,t)+p).

The vacuum part is h^2 sum p exp(-ell^2 p^2); call the remaining part E_ell.
For fixed ell>0, the bound above proves V_ell=O(h^2), before AND after
folding. For ell=kappa*h the vacuum variance instead tends to1/(2kappa^2)
even before folding. It must not be mistaken for fold-produced noise.

There is a useful explicit limit for the excess. Define

    a(q) = 4|C| n |sin(n q t/2)|,
    B(q) = sqrt(a(q)^2-q^2)-q arccos(q/a(q)) if a(q)>q, else0.

Then, for kappa>0,

    lim_(h->0) E_(kappa*h) = (2/pi) integral_0^infinity dq
                              exp(-kappa^2 q^2) B(q).

The integrand is supported in q<4|C|n. A derivation uses the Bessel
probability identity

    sum_s J_s(z)^2 exp(i s u) = J_0(2z sin(u/2)).

At p=q/h this gives weak convergence of nh*s to the arcsine distribution
on [-a(q),a(q)]. The bounded second moment gives uniform integrability
for the positive-part payoff (nh*s-q)_+. Its expectation is B(q)/pi.
Convergence is locally uniform in q: any convergent sequence q_h has the
same characteristic-function and moment limits. This justifies compact
Riemann sums. The earlier G bound controls Gaussian-weighted tails.
Thus this is not a pointwise asymptotic inserted into an uncontrolled sum.

For |t|<=t_f, a(q)<=q and this excess limit vanishes. For |t|>t_f a
positive interval near q=0 contributes. Its onset is the KNOWN fold time.
The limit value depends on C,n,t,kappa; it is not a universal number.

At C=.5,n=1,t=1.5,kappa=1 the integral is0.05993568305. Exact sums give:

| h | E at ell=.3 | E at ell=h |
|---|---:|---:|
| .1 | .0075874276 | .0558181937 |
| .05 | .0019765798 | .0589828210 |
| .025 | .0004992118 | .0596227168 |
| .0125 | .0001251208 | .0598510036 |

At t=.5, ell=h, the excess instead decreases from3.03e-5 to4.91e-7 over
these h. These results coexist with the already known finite coincident
normal-ordered dispersion. They do not refute that result.

## Surviving readout, not record formation

As a minimal operational check, compare preparations C=+.5 and C=-.5,
using the SAME observable h Q_1 and zero threshold. At h=.025,t=1.5,
cutoff150, the means are +/-0.52595435 and both variances .00031448881.
The equal-prior error is at most .00113687 by Chebyshev's inequality.
Both classical profiles have already folded. This readout distinguishes
their sign despite failure of the simple unfolded collective description.

Important limitations: the sign was already distinguishable initially;
Q_1 is a global Fourier readout; two separated observers were not built;
the calculation is not an emergence or persistence-in-time theorem for
records. It refutes only the inference that folding by itself eliminates
all low-noise classical distinguishability. It says nothing by itself
about horizon access, GR dynamics or a universal quantum/classical cut.

## Verification and decision

`c1_fold_covariance.py` and eight tests check projector purity, the exact
Bessel sum, finite-cutoff convergence, a separate Fock-space Wick test,
full covariance positivity/bounds, spatial averaging with cross terms,
the continuum integral against decreasing-h exact sums, and the common
readout at two cutoffs150,180. The Bessel
tail bound uses the absolute series, not heuristic term truncation.
Spatial Fourier truncation is separate: the displayed Gaussian sums use
p_max=ceil(8/h)+40; omitted tails are bounded using G<=|C|n^2 p|t| and
the Gaussian tail integral once p_max exceeds its maximum.

Nearby prior work includes [Bettelheim and Glazman,1209.1881](https://arxiv.org/abs/1209.1881)
and [Urilyon et al.,2403.08875v2](https://arxiv.org/html/2403.08875v2).
The former's abstract and the latter's introduction were read. Their
quantum-shock/fluctuating-hydrodynamics results make broad novelty claims
inappropriate. The rest needs reading before further interpretation.

Next: use actual spatially separated observables to test whether the
additional phase-space moments needed after folding are independently
readable classical data or inaccessible quantum content. First audit
the physical finite-sea/state preparation and multi-edge field algebra.
Do not simply increase the numerical mode cutoff or call this diagnostic
the original common-emergence target. Full goal remains active and unmet.
