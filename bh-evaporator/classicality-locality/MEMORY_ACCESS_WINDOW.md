# Memory records depend on both ends of the access window

Date: 2026-09-06. Status: verified boundary-field benchmark and an application
of known Gaussian and fractional-Laplacian mathematics. Priority of the
specific finite-window application is NOT established. This does not derive
spacetime, gravity, or a common emergence transition.

## Physical question and scope

Could a permanent radiative change of geometry also provide independently
readable records of the source alternative that produced it? This would
couple the two observables through the same radiation, unlike the discarded
construction with an independent recording circuit and geometric code.

The present step isolates temporal access to one normalized radiative mode.
It does not yet derive its amplitude from a unitary scattering process or
implement a finite-radius receiver. Spacetime and the radiative algebra are
inputs; a memory waveform is state data. The proposed physical continuation
is gravitational displacement memory, not another claim that dephasing alone
creates geometry.

Acceptance conditions for this benchmark:

1. Compare achievable finite-time readouts with a defined optimum, rather
   than concluding that poor chosen filters imply inaccessible records.
2. Vary the past and future endpoints separately. Infinite observation time
   must not silently include an infinitely long pre-event reference.
3. Use the local radiative Weyl algebra, not an additional exact zero-mode
   charge observable. Its inclusion would change the experiment.
4. Multiple filters on overlapping times are one observer's access, not
   independent environmental fragments. Spatial redundancy remains separate.
5. Preserve the coherent-state unitary description at finite regulators;
   handle nonzero memory as an algebraic limit, not a Fock vector of infinite
   norm. No fundamental stochastic collapse is introduced.
6. Retain the apparatus, angular aperture, source and priority gates below.

## Prior inputs

- [Danielson and Satishchandran, 2512.20754v1](https://arxiv.org/html/2512.20754v1),
  III.1 and IV.4: radiative vacuum covariance and coherent-purification bounds
  are prior. The finite-cut information/decoherence connection is also prior.
  Their enlarged soft algebra must not be equated without checking to the
  local news algebra used here. The page inspected has an August 2026 date.
- [Oertel, 2605.06774v1](https://arxiv.org/html/2605.06774), introduction and
  Appendix A: its time-dependent memory observable still uses asymptotic
  light transforms and linked limits. It is not the compact-support noisy
  receiver below. Its finite-radius discussion requires the observation
  timescale to remain small compared with radius/light speed. Selected
  Sections 2, 4 and 5 were also inspected, not the complete derivation.
- [Kulczycki, Kwasnicki, Malecki and Stos, 0906.3113v2](https://arxiv.org/html/0906.3113),
  Section 2 and 11.1: the inverse of the restricted operator |D| has the
  explicit interval Green function used below. The source attributes the
  formula to M. Riesz. Neither this kernel nor its logarithm is new.
- [Donnelly and Giddings, 1805.11095](https://arxiv.org/html/1805.11095), IV,
  and [Giddings, 1903.06160](https://arxiv.org/html/1903.06160), III.3:
  gravitational exterior charge information need not expose all internal
  information. Their perturbative dressing/splitting constructions are not
  independent-record formation mechanisms. This motivated considering
  physical radiative memory rather than counting Coulomb-field copies.

The calculations below are independently derived applications. A targeted
search did not settle priority for the access-window formulation. In
particular, 2501.04773 and general CCR coherent-state fidelity literature
must be checked before claiming that a new information-theoretic result has
been obtained.

## Normalized radiative model

For real test functions f, define

    fhat(w) = integral exp(i*w*u) f(u) du
    X(f) = (1/sqrt(pi)) integral_0^infinity sqrt(w)
           [fhat(w)* a(w) + fhat(w) a(w)^dagger] dw
    [a(w), a(w')^dagger] = delta(w-w').

The star on the first fhat denotes complex conjugation. In the vacuum,

    K(f,g) = Re <X(f)X(g)> = (1/pi) Re integral_0^infinity
             w fhat(w)* ghat(w) dw.

Two states have this same covariance and mean difference

    mu(f) = integral n(u) f(u) du,
    n(u) = (A/tau) max(1-|u|/tau, 0).

Here A is the integrated, normalized memory difference. The triangular
pulse is a calculational profile, not an exact scattering waveform.
Piecewise linear smearings are limits in the finite-covariance norm of
smooth compact smearings; there is no strict frequency band limit.

The displacement required on the whole line is

    alpha(w) = nhat(w)/(2*sqrt(pi*w)).

For A != 0 its norm diverges at w=0. Nevertheless the shifted characteristic
functional on compact Weyl smearings,

    <exp(i X(f))>_n = exp(i mu(f) - K(f,f)/2),

is well defined. Finite-window calculations do not replace this local state
by a globally normalizable nonzero-memory coherent vector.

## Compact multiscale readout

Use f_s(u)=max(1-|u|/s,0), with s_j=tau*b^j and b>1. Then

    fhat_s(w) = s sinc(w*s/2)^2,  sinc(z)=sin(z)/z
    mu_j = A [1-tau/(3*s_j)].

All filters are real and even, so their commutators vanish. Their outcomes
are jointly Gaussian but strongly correlated. With r=min(s,t)/max(s,t),

    K(s,t) = [(1+r)^2 ln(1+r) + (1-r)^2 ln(1-r)
               - 2*r^2 ln(r)]/(pi*r),
    K(s,s) = 4 ln(2)/pi.

This follows by integrating the explicit Fourier transforms; a separate
numerical spectral integral, with an analytic ultraviolet-tail bound,
checks it. The covariance depends on log(s/t), not absolute scale.

For m filters the squared signal/noise distances are

    Q_average = (sum_j mu_j)^2 / sum_ij K_ij,
    Q_family = mu^T K^(-1) mu.

Equal-prior Gaussian threshold error is Phi(-sqrt(Q)/2).
For b=2, define S_b=K(0)+2 sum_{k>=1} K(k ln b). The summable
log-scale covariance gives, as m grows,

    Q_average = A^2*m/S_b + O(1)
              = 0.317663919263*A^2*ln(T/tau) + O(1),
    T = tau*b^(m-1).

A single stretched tent instead saturates at A^2*pi/(4 ln 2).
Both results include vacuum correlations, not an independent-sample
assumption. In the dense-scale limit, S_b ln b -> pi. One way to derive
the sum rule is to Mellin-integrate the covariance: for an even profile
with f(0)=1 and the required Fourier integrability,

    integral_{-infinity}^infinity K(1, exp(v)) dv = pi.

This coefficient is fixed by the chosen field normalization. It is NOT a
universal state count, Planck threshold, or new constant of classicality.

## Best linear readout in an interval

By Parseval, K(f,f)=<f,|D|f>, where |D| has Fourier symbol |w| and f is
extended by zero outside its allowed interval I. This is the RESTRICTED
fractional Laplacian, not the square root of the ordinary interval
Dirichlet Laplacian. Confusing these operators gives a different answer.

Cauchy-Schwarz in this quadratic form gives the exact linear supremum

    Q_I = sup_{supp f subset I} mu(f)^2/K(f,f)
        = integral_I du dv n(u) G_I(u,v) n(v).

It is approached by f proportional to G_I n. No claim that a homodyne
threshold is the unrestricted quantum minimum-error measurement is made.
For I=(-T,T), the known Green kernel is

    G_T(u,v) = (1/pi) ln[(T^2-u*v
                  + sqrt((T^2-u^2)*(T^2-v^2)))/(T*|u-v|)].

The diagonal logarithm is integrable for our extended pulse. For T >> tau,

    Q_I = (A^2/pi)[ln(T/tau) + 25/12 - ln(2)/3]
          + O(A^2*tau^2/T^2).

For verification, the dimensionless triangular pulse has logarithmic
self-energy E ln|U-V| = -25/12 + (4/3)ln 2. The code integrates this
singularity analytically and computes only the smooth remainder. A separate
nested singular quadrature verifies the result. The kernel normalization
is checked against integral G_T(u,v) dv = sqrt(T^2-u^2).

At A=1 and 64 dyadic scales, ln(T/tau)=43.668272:

| Readout | Squared distance |
| --- | ---: |
| Single widest tent | 1.133090 |
| Equally averaged tents | 14.245822 |
| Optimally weighted tents | 14.443743 |
| All compact linear smearings | 14.489643 |

The associated duration ratio is enormous. These are normalization and
asymptotic checks, not practical detector specifications.

## A fixed pre-event baseline changes the limit

Let I=(-L,T), with L,T greater than the pulse width. Translating and scaling
the same Green function gives, for L,T >> tau,

    Q_{L,T} = (A^2/pi) [ln(4*L*T/((L+T)*tau))
                         + 25/12 - (4/3)ln 2]
              + small finite-pulse corrections.

The exact T->infinity kernel at fixed L is

    G_{L,infinity}(u,v) = (1/pi)
        ln[(sqrt(u+L)+sqrt(v+L))^2/|u-v|].

Thus Q saturates: observing arbitrarily long after the event does NOT
recover the growing-past-and-future logarithm. The accessible algebra has
a fixed lower endpoint. A comparison to the complete line would add
unavailable pre-event correlations, not merely more waiting time.

For A=1, L=4*tau:

| T/tau | Q | All-measurement error lower bound | Linear error |
| --- | ---: | ---: | ---: |
| 4 | 1.0291957 | .2618494 | .3059910 |
| 16 | 1.1793530 | .2473402 | .2935683 |
| 64 | 1.2310009 | .2426573 | .2895320 |
| infinity | 1.2502510 | .2409487 | .2880559 |

The lower bound is explained next. It is not the exact minimum error.

## Coherent-completion bound

One can reproduce the shifted state on I by a zero-memory global coherent
state whose news nu equals n within I but differs outside. Minimize its
number norm

    N(nu) = (1/4)<nu,|D|^(-1)nu>.

The real Hilbert-space projection problem gives inf N=Q_I/4: its variational
solution is nu=|D|f, f=G_I n extended by zero. The weak equation enforces
nu=n on I. Finite covariance is the required norm; the optimizer is not
asserted to have finite total energy. Smooth finite-energy compensating
pulses give nonoptimal completions as well. For example, a negative copy
of the triangular pulse centered at -6*tau is wholly outside u>-4*tau.
Its directly integrated number norm is larger than Q_I/4, as required.

Monotonicity of fidelity under restriction therefore gives squared
Uhlmann fidelity F_I >= exp(-Q_I/4). Consequently,

    (1-sqrt(1-exp(-Q_I/4)))/2 <= p_error(I)
                                   <= Phi(-sqrt(Q_I)/2).

This is enough for a nonzero lower error at fixed L, even for arbitrary
quantum measurements of the stated algebra. The computation does not need
an assumed exact finite-cut Helstrom formula or a tensor factorization
across time. Equal-covariance Gaussian fidelity and optimal quadrature
measurements suggest a stronger fidelity identity; that identification,
including algebraic domain issues, is a separate priority/source audit.

No actual source operation outside I is proposed here. The completion is
a mathematical representative for bounding distinguishability, not a
claim that the source can manipulate the observer's inaccessible past.

## Relation to the aspiration and next gate

This produces a concrete access-dependent distinction between global
soft-sector orthogonality and public readable records. It replaces a poor
chosen-filter diagnosis with an exact linear benchmark and quantum error
bounds. It does NOT yet tie a dynamical geometric phase to record formation.

The original spacetime/classicality aspiration remains unmet. In particular:

- No number of states alone controls the result. Amplitude, waveform,
  observation start, observation end and field state all matter.
- A single observer's multiscale data are not redundant public fragments.
- The temporal algebra is an ideal radiation-boundary algebra. Fixed-radius
  worldtubes, finite apertures, pointer noise and backreaction are missing.
- A branch-dependent mean geometry is not a proof of its classicality.
  These commuting readout statistics alone have a classical Gaussian model.
- Gravity's G and hbar have not been derived or eliminated. The normalization
  must be restored through the gravitational radiative symplectic form.

Next: audit the coherent-completion and fixed-start limit against
2501.04773 and the relevant Gaussian fidelity results. Then derive the
memory amplitude and angular profile of a conserved two-alternative
scattering source, with the same physical radiation carrying the record.
Only after that assess finite-radius access. Do not restart an arbitrary
source/receiver simulator or call the normalized coefficient a Planck mass.

Verification: `python -m unittest test_memory_scale_readout -v` passes
11 tests in 1.108s. `python memory_scale_readout.py` reproduces the tables.
An initial dense-scale test used too coarse a log mesh for its tolerance;
the replacement checks convergence explicitly. No failed result is reported
as exact. Full-suite verification is pending at the time of this entry.

### Source follow-through and final verification

Read the introduction and Section II, plus relevant Section III passages,
of [Danielson et al., 2501.04773](https://arxiv.org/html/2501.04773).
Its half-line coherent-extension minimization is the same variational
principle in different coordinates. It explicitly discusses application
at null infinity. Do not claim the optimization principle or the move
from a horizon to null infinity as new.

Read the equal-covariance discussion in Section II of
[Oh et al., 1901.02994v2](https://arxiv.org/html/1901.02994).
Quadrature optimality for Gaussian fidelity is explicit prior, distinct
from optimality for minimum-error discrimination. The finite-window Green
kernel application and fixed-start interpretation still require a focused
priority comparison; the Gaussian theorem does not supply that clearance.

Read [Yamagami, 1006.0115](https://arxiv.org/html/1006.0115), including
Sections 3 and 4. Its amplitude is the natural-cone square-root inner
product, not the maximized purification overlap defining root Uhlmann
fidelity. This distinction persists for displaced equal-covariance states.

Full suite: 483 tests pass in 40.653s. No live execution sessions remain.

## Exact fidelity for the stated algebra

The earlier completion lower bound can be matched without using a
square-root-state affinity formula. Let H_I be the real Hilbert closure
of the one-particle vectors k(f), f real and compactly supported in I,
with Re<k(f),k(g)>=K(f,g). Define

    Q = sup_f mu(f)^2/K(f,f).

For finite Q, the Riesz representative h in H_I obeys
mu(f)=Re<k(f),h> and ||h||^2=Q. The global coherent vector with
displacement h/2 has this mean on the local Weyl algebra and exactly the
vacuum covariance. Its squared vacuum overlap is exp(-Q/4). Restricting
these two vector states therefore gives F_I >= exp(-Q/4).

Conversely, measuring X(f) gives two normal distributions with the same
variance K(f,f). Their squared Bhattacharyya coefficient is
exp[-mu(f)^2/(4K(f,f))]. Measurement increases fidelity, hence
F_I <= exp[-mu(f)^2/(4K(f,f))]. Taking a maximizing sequence establishes

    F_I = exp(-Q/4).

Here F is squared Uhlmann fidelity. Spectral measurements are taken in
the regular vacuum von Neumann representation of the local Weyl algebra;
the finite-Q shifted state is normal there by the coherent construction.
One needs neither a tensor factorization across time nor an optimal
smearing that is smooth at the endpoints. The coherent completion needs
finite one-particle norm, not finite energy. The unbounded-Q case has
F=0 by the measurement upper bounds alone.

This is an elementary application of equal-covariance Gaussian fidelity,
consistent with the prior result of Oh et al. cited above. It is not a new
general theorem. In particular it does NOT assert the same result for an
infrared-enlarged algebra with extra exact soft-charge observables, and
does not diagnose any error in 2512.20754 without matching its algebra.
Fidelity-optimal quadrature readout is not necessarily Helstrom-optimal.
The earlier error bracket is unchanged.

A sourced angular application, including the restored dimensional
normalization, is developed in `GRAVITATIONAL_MEMORY_RECORD_BUDGET.md`.
