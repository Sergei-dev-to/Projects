# H0: unitary emission, correlated noise, and conditional mass tracking

Date: 2026-09-06. Classification: verified emitter/filter controls and a
candidate scaling connection. NOT a validated black-hole result or an
established original common-origin mechanism.

## Unitarity and what the measurement does

The candidate's finite emission isometry is implemented, together with an
explicit energy-sector Householder UNITARY completion. Tests verify full
unitarity, the vacuum-input isometry and conservation of total source plus
radiation energy. No classical noise or stochastic collapse is postulated.

Partial photon observation is an instrument obtained by routing radiation
to observed and unobserved ports. Summing its conditional maps gives the
same source channel for all efficiencies f. Source mass diagonals exactly
obey the separately implemented classical jump filter, including for a
coherent initial mass superposition. An observed photon energy can leave
the conditional source state pure and coherent across different masses.

Thus an accurate mass posterior is not proof of lost quantum coherence.
Likewise, a narrow posterior inherited from an initially known mass is not
evidence that new public records were produced. These are separate gates.

The source has one state per mass-grid value. This is an energy-conserving
point emitter, not a model of black-hole microstate degeneracy or finite
Bekenstein-Hawking entropy. Its fresh-ancilla construction is unitary but
does not validate a Markov approximation throughout black-hole evaporation.

## Poisson filter verified independently

For the notation and proposed spectrum see EVAPORATION_TRACKING_CANDIDATE.md.
The linear-noise equation

    Vdot = 2*(1-f)*k*V + (1-f)*Q - f*J*V^2

agrees with a separately constructed Gaussian joint-covariance update.
That update includes recoil/count cross covariance -omega*f*r*dt.
For an arbitrary prior an independent exact infinitesimal Bayesian formula
uses the actual rate averages and the mass loss in every observed event.
It converges to this equation in the narrow-relative-width mass limit.

For a Boltzmann-shaped example with kappa=1, alpha=6, beta=24, J*M^3=8,
initial V=0, mass declining to .2 of its initial value:

| Observed fraction f | Conditional variance | Stationary root |
| --- | ---: | ---: |
| 0 | 624 | none |
| .01 | 199.8261 | 297.9967 |
| .1 | 26.3718 | 27.9655 |
| 1 | 0 | 0 |

These are solutions of the verified linear-noise equation, not full
nonlinear quantum trajectories. The zero at f=1 requires known initial
mass and complete energy accounting. Starting from V=100 instead yields
V=.46384 at the same mass ratio even when f=1. Stationary roots must not
be substituted for finite-time variances or claimed as bounds for all priors.

## Thermal counting changes the equation

[Page's review](https://arxiv.org/pdf/hep-th/0409024), equation (7), gives
the bosonic geometric occupation distribution for stationary free-field
Hawking modes, with their greybody-modified mean n. The stationary/no-
backreaction assumption is explicit. Applying it packet by packet to a
changing emitter is a further approximation, not a result of that paper.

For a bosonic mode and a vacuum output split, direct geometric/binomial
enumeration gives

    Var(N) = n*(1+n),
    Var(K_observed) = f*n*(1+f*n),
    Cov(N,K_observed) = f*n*(1+n).

In particular, unobserved emission and the observed counts are not
independent noise. The exact mean residual count variance is

    E Var(N | K_observed) = (1-f)*n*(1+n)/(1+f*n).

Let nu_i count independent wavepacket modes per unit time, omega_i their
energies, and n'_i=d n_i/dM at FIXED physical mode. Retaining the same
recoil/count covariance yields the thermal linear-noise equation

    Vdot = -a_f*V^2 + 2*b_f*V + c_f,
    a_f = sum_i nu_i*f*n'_i^2/[n_i*(1+f*n_i)],
    b_f = -sum_i nu_i*(1-f)*omega_i*n'_i/(1+f*n_i),
    c_f = sum_i nu_i*(1-f)*omega_i^2*n_i*(1+n_i)/(1+f*n_i).

a_f equals the Fisher information rate of the actual lossy geometric
counts, not a Poisson substitution. At f=1, b_f=c_f=0 as required by
complete energy accounting. The dilute limit reproduces the Poisson
equation. Independent checks cover the unsimplified covariance formula,
the count likelihood and an exact thermal Bayesian mass update.

The last check initially used too strict a finite-mass tolerance. Its
scaled correction is .000605 at M=80. Extending to M=160 and 320 shows
the expected decreasing correction; all five successive masses are checked,
not just a relaxed tolerance. This verifies a local asymptotic update,
NOT long-time Gaussian closure for every record history.

## A shape-independent scaling, with explicit conditions

Suppose each mode family depends on mass only through z=kappa*M*omega,
with mode density d omega/(2*pi), and f is frequency independent. Then
a_f,b_f,c_f all scale as M^-3. Their positive Riccati fixed point

    V_+ = (b_f+sqrt(b_f^2+a_f*c_f))/a_f

is independent of M. For 0<f<1, integration by parts also gives

    M^3*b_f = (1-f)/(pi*kappa^2*f)
               * sum_i integral_0^infinity z*log(1+f*n_i(z)) dz > 0,

provided the boundary term vanishes. This remains true when individual
n'_i change sign across the spectrum. Both the identity and mass scaling
are independently tested with a bounded transmission profile; that profile
is explicitly NOT a computed Schwarzschild greybody factor.

The scale-free property is conditional on massless species, supplied
temperature scaling, no additional spectral scale and the specified loss
measurement. The coefficient depends on mode occupations and greybody
structure. Fixed detector bandwidth, massive species and non-Markov effects
can change the scaling. Small-f asymptotics additionally require infrared
integrability; an unfiltered n~1/z mode can violate the assumed finite
Poisson Fisher limit. No universal observer-count law follows here.

## Physical and novelty gates

[Hu and Roura](https://arxiv.org/html/0708.3046), section IV and Appendix A,
have now been read. Radially integrated fluctuating field energy prevents
identifying outgoing and horizon flux fluctuations. Their two-dimensional
conformal example has separately conserved chiral flux fluctuations, unlike
the simple mean-flux balance. A point emitter necessarily imposes a stronger
energy/noise identification than that gravitational problem permits.

Therefore the next physical question is not merely which numerical
greybody coefficient to insert. It is WHICH mass observable is tracked,
and how its fluctuations and response correlate with actual exterior
measurement outcomes. Bondi mass accounting, a finite-radius mass and
horizon-area fluctuations are not interchangeable. The possible application
is to public tracking of a changing geometric variable, not geometry's origin.

The nearest established ingredients are quantum emission instruments,
correlated-noise filtering, thermal counting and evaporation fluctuations.
Targeted searches found nearby static BTZ mass-sensing and spacetime-
superposition work, not a completed priority match; these are leads, not
priority clearance. The robust conditional-variance scaling is a candidate
connection to audit, not an originality claim.

Reproduce:

    python evaporation_record_filter.py --output evaporation_filter_results.json
    python -m unittest test_evaporation_record_filter -v

Thirteen focused tests pass. The complete suite passes 261 tests in 26.566s.
The original research objective remains unmet.
