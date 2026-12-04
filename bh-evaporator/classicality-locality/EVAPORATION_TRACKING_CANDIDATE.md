# H0 candidate: records which also change the recorded mass

Date: 2026-09-06. Status: starting specification, now partially tested.
See EVAPORATION_TRACKING_CONTROLS.md for unitary, filtering and thermal-count
checks and the next physical gate. This is not a validated black-hole model
or a novelty claim. The original proposed tests below are retained.

## Physical question and major warning

Can many observers, each seeing a disjoint fraction of the emitted
radiation, track a common evolving mass despite the backreaction of the
unobserved radiation? Distinguish tracking a changing trajectory from
estimating a frozen temperature or the initial mass.

The candidate geometric observable is at most an asymptotic mass parameter
(Bondi mass in an eventual gravitational application), NOT an instantaneous
horizon radius inferred from an outgoing photon count. A crucial warning
comes from [Hu and Roura](https://arxiv.org/html/0708.3046), sections I-III,
read at this stage: their simple near-horizon fluctuation equation initially
uses a flux-correlation assumption that the paper subsequently rejects.
Equality of mean horizon and outgoing fluxes does not imply equality of
their fluctuations. Section IV and its noise-kernel derivation must be read
before any actual horizon interpretation. A point-emitter model does not
repair this gravitational identification by itself.

## Microscopic gate before using a stochastic equation

On a finite mass/energy grid use the one-step isometry

    |m>|vac> -> sqrt(1-dt*Gamma_m)|m>|vac>
                + sum_q sqrt(dt*gamma_(m,q)) |m-q>|q>.

Choose dt*Gamma_m<=1 and disallow q>m. Different input columns have
different total energy, so they are orthogonal; explicitly check V^dagger V
and total energy. The isometry admits a unitary extension. A coherent
superposition of input masses must evolve with this same linear map.

Route each emitted quantum to disjoint output ports with probabilities
f_j, sum_j f_j<=1, using a unitary path split with unused vacuum ports.
For one observer, an observed energy q has Kraus operator sqrt(f)*K_q;
no observed quantum has the completely positive map

    rho -> K_0*rho*K_0^dagger + (1-f)*sum_q K_q*rho*K_q^dagger.

Mass diagonals then obey an exact classical jump filter even for coherent
input states. This fact does NOT prove that mass off-diagonals have vanished.
Quantum coherence, record discrimination and conditional variance must be
reported separately. A repeated fresh-ancilla dilation is unitary but is
not automatically a finite-entropy black-hole evaporation model.

## Preliminary dilute-count calculation

This section is a candidate check to validate against the discrete channel,
not a substitute for that check. Suppose the point emitter produces marked
Poisson counts with rate density r_M(omega). Define

    L(M) = integral omega*r_M(omega) d omega,
    k = -dL/dM, Q = integral omega^2*r_M(omega) d omega,
    J = integral (d_M r_M)^2/r_M d omega.

For a negative-heat-capacity law L=alpha/M^2, k=2*alpha/M^3>0. Linearizing
mass fluctuations x around the evolving mean gives drift k*x. Every emitted
omega changes x by -omega, including those counted by an observer. Therefore
the process/observation cross covariance is NOT zero.

In the Gaussian linear-noise limit, with full energy-resolved counting of
a fraction f, the proposed conditional variance equation is

    dV/dt = 2*k*V + Q
            - f*integral (V*d_M r_M - omega*r_M)^2/r_M d omega
          = 2*(1-f)*k*V + (1-f)*Q - f*J*V^2.

The last identity uses integral omega*d_M r_M = dL/dM = -k. Checks:
f=0 recovers unobserved amplification; f=1 and known initial mass V=0
remain exactly known from complete energy accounting. Artificially
independent measurement and recoil noise would fail the latter check.

Energy-flux-only detection would replace J by k^2/Q. Cauchy-Schwarz gives
J>=k^2/Q, so treating flux alone as the optimal available measurement
would lose useful spectral information. This distinction must be retained.

If k,Q,J all scale as M^-3, the Riccati fixed point is

    V_+(f) = [(1-f)*k + sqrt((1-f)^2*k^2+f*(1-f)*J*Q)]/(f*J).

For small f, V_+ ~ 2*k/(f*J). The variance need not have reached this
fixed point during a physically allowed evaporation interval. In particular,
small f can require a substantial mass change. Check the full time-dependent
solution and its validity, not just the stationary root.

## A number, but not a universal transition scale

As a purely illustrative spectrum, set z=kappa*M*omega and
r_M(omega)=C*h(z). Then

    alpha = C*A/kappa^2, Q = C*B/(kappa^3*M^3),
    J = C*D/(kappa*M^3),
    A=integral z*h(z), B=integral z^2*h(z),
    D=integral z^2*h'(z)^2/h(z).

Thus V_+*f -> 4*A/(kappa*D). C cancels; the shape does not.
Independent numerical quadrature gives:

| Poisson rate shape h(z) | A | B | D | 4*A/(8*pi*D) |
| --- | ---: | ---: | ---: | ---: |
| z^2 exp(-z) | 6 | 24 | 8 | .1193662073 |
| z^2/(exp(z)-1) | 6.4939394 | 24.8862661 | 8.1796512 | .1263553337 |

For the second row D=12*zeta(4)-4*zeta(3), checked independently.
Using kappa=8*pi imports the Hawking temperature and hence G and hbar;
these numbers would multiply m_P^2 after restoring units. They are not
a derived G, a universal classicality threshold, or a predicted Planck-mass
object. The second row is a PLANCK-SHAPED POISSON PROCESS, not the actual
counting statistics of thermal bosonic radiation.

For equal fractions f=1/R, the tentative stationary rms precision scales
as m_P*sqrt(R) times a spectrum-dependent coefficient. An area-proportional
observer count at fixed relative rms precision would then be a conditional
resource scaling, not a Bekenstein bound or horizon derivation. Simultaneous
agreement probabilities are stronger than per-observer mean-square error
and can change the scaling by logarithmic factors. No bound on all possible
measurements or all prior states has been proved.

## Tests and rejection conditions

1. Verify the finite isometry, energy conservation, coherent input evolution,
   exact observed/no-observation maps and their f-independent average.
2. Derive the correlated-noise limit independently and compare its variance
   evolution against an exact discrete Bayesian filter or an independently
   constructed Gaussian observation update. Treat this as a filter check,
   not yet a black-hole result.
3. Replace Poisson counts by the appropriate bosonic/fermionic channel
   statistics and greybody spectrum. Loss ports share thermal bunching
   noise; thinning does not generically make them independent Poisson streams.
4. Check conditional coherence and a genuine record measurement for a
   source superposition. Do not equate posterior variance with classicality.
5. Check time resolution, the finite interval before EFT/Markov failure,
   field energy stored between source and observer, and the difference
   between Bondi mass and a horizon mass. Do not import invalid flux identities.
6. Audit previous mass-fluctuation, radiation-monitoring, thermometry and
   black-hole decoherence work using the actual tracking quantity. Search
   results alone have not established priority. If this is only standard
   filtering with a known spectrum, classify it as a control and stop.

The strongest possible result from this gate is a new, physically validated
constraint on public tracking of dynamical geometry. It would still be a
test of the aspiration, not a complete theory of common emergence.
