# What the actual scattering channels can record

Date: 2026-09-07. Exact fermionic channel bound; not a common-origin result.

## Scope

Use the incoming state of `C1_INCOMING_STATE_RESULT.md`. Both incoming
reference channels are filled to the same energy -mu; the pulse acts on
the left channel only. This is a specified unitary fermion completion.
It is not silently identified with the nonperturbative one-sided bosonic
string vacuum. With an empty right reference channel, there is already
background leakage and the vacuum argument below would not apply.

The classical alternatives are pulse absent versus pulse present, with
equal prior probabilities. The observers here can access their ENTIRE
outgoing fermion channel. No finite string-target region is identified.

## Exact scattering, not an invented interaction

Write e=E/hbar, with oscillator frequency one. In a fixed Mellin phase
convention, reflection and transmission amplitudes are

    r(e)=Gamma(1/2-i*e)/sqrt(2*pi)*exp(-i*pi/4-pi*e/2),
    t(e)=Gamma(1/2-i*e)/sqrt(2*pi)*exp(+i*pi/4+pi*e/2).

The two-channel S matrix has r on its diagonal and t off-diagonal.
It is exactly unitary; T(e)=|t|^2=1/(1+exp(-2*pi*e)).
The Mellin integral of the Fourier kernel independently checks the
phase convention. Code uses log-Gamma phases and stable logistic moduli.

[Betzios, Gaddam and Papadoulaki, 1607.07885v3](https://arxiv.org/html/1607.07885),
introduction and Section3.1 read, supplies this inverted-oscillator
construction with different in/out conventions. Its black-hole application
starts from gravitational back-reaction data; it is not a derivation of
gravity or of classical records from this scattering potential.

For equal filled reference channels, S leaves the reference projector
invariant. The pulse-induced right-channel excitation count is therefore
the incoming excitation density weighted by T(e), including holes. This
uses the actual channel operator, not a fitted gravitational response.

## A continuum bound without an FFT noise floor

Set z=y/sigma, U=exp(i*nu*z*exp(-z^2/2)), g=U-1, M=mu/hbar.
Let N_R count particles above and holes below the right reference sea.
Split energies at -mu/2. The low-energy transmission is at most
1/(1+exp(pi*M)). Cauchy-Schwarz and Parseval give the total input bound

    N_total <= B0 = nu^2*sqrt(3)/(4*sqrt(2*pi)).

For the high-energy particle tail, put K=M*sigma/2. Its mean is

    integral_K^infinity dk (k-K)*|g_hat(-k)|^2/(4*pi^2).

Using max_(k>=K)(k-K)/k^4=27/(256*K^3) and Parseval,

    N_high <= 27*I2/(512*pi*K^3),
    I2 = integral dz |U''|^2
       = 15*sqrt(pi)*nu^2/8 + 153*sqrt(pi/2)*nu^4/256.

Consequently

    mean N_R <= B = min(B0, B0/(1+exp(pi*M))
                              +27*I2/(512*pi*K^3)).

This analytic bound retains the positive exponential term even when
floating-point evaluation underflows. Reported numerical inequalities
below are rounded outward. FFT controls at modest M test normalization;
an FFT tail at tiny transmission is NOT interpreted as physical leakage.

## Operational consequences

Let V_R project onto the right reference sea. Positivity and integer
excitation number imply 1-<V_R> <= <N_R> <= B. Thus the right-channel
trace distance from its vacuum is at most sqrt(B), and the best equal-
prior pulse/no-pulse error obeys

    error_R >= (1-min(1,sqrt(B)))/2.

The global vacuum probability remains q=exp(-nu^2/(4*pi)) under S.
Because V_L <= V_L*V_R+(1-V_R), a simple left-channel test for any
excitation has equal-prior error <= (q+B)/2. These statements do not
replace a reduced state by its mean. Independent partial-trace tests
check both probability inequalities.

For nu20, epsilon=.01, kappa=.5, sigma=sqrt(.005), M=28284.27125:

    mean N_R < 2.035e-6,
    error_R > .49928,
    error_L < 1.018e-6.

The classical contour of this pulse has an interior fold. The kappa2
NO-FOLD control at the same nu and epsilon has the same polynomial tail
bound; its different exponentially small term does not change these
reported inequalities. Both are far from producing two informative
outgoing channels. This does not exclude multiple records inside the
left channel, identify a gravitational horizon, or prove a general
absence of classicality. The observation is an application of known
barrier scattering and state-discrimination bounds, not established novelty.

## Updated literature constraint

[Das, Hampton, Liu and Mandal, 2606.31925v2](https://arxiv.org/html/2606.31925v2),
revised September3,2026, was checked against the earlier v1 lead. Read
the introduction, Section5, conclusion, and AppendicesE-F. Their quartic
completion changes late-time evolution: the exact Thomas-Fermi density
continues oscillating while energy-averaged observables relax. The string
interpretation away from double scaling remains unresolved. Their result
does not establish public records. Our unconfined single-pass S matrix
must not be extrapolated to the late-time confined system.

## Next action

The two-channel copying proposal is closed in this weak-pulse regime.
Do not seek novelty by changing the pulse width in this calculation.
`C1_FINITE_N_LOCALITY_GATE.md` identifies a more directly relevant
question: whether the actual low-energy locality construction remains
controlled in states and over times needed for record formation.
It is a proposed physical test, not a new result or a replacement of the
original common-origin objective by mere compatibility.

## Reproduction

`python c1_scattering_access.py` reproduces the bounds and finite-depth
controls. Seven new tests cover S unitarity, independent damped Mellin
integrals, the role of equal seas, tail constants, energy-grid controls,
fold/no-fold comparison, and independent access inequalities.
Combined focused suite:64 tests/7.804s. Last full suite739/366.453s has
not been rerun after standalone additions. No live command remains.
