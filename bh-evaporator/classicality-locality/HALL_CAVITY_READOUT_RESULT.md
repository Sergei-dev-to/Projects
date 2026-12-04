# Physical readout of the Hall geometric polariton

Date: 2026-09-07. Controlled effective-model calculation, not a new
common-emergence mechanism or an established originality claim.

## Source and operational question

[Bacciconi et al.,2405.12292v3](https://arxiv.org/html/2405.12292v3)
derive a lowest-Landau-level cavity coupling and a quadratic collective-mode
approximation. Read II.3, IV.3, Appendix B/C and targeted gauge discussion.
The source explicitly notes that its cavity density of states is not a
complete transmission calculation: physical electric fields and anomalous
correlations are needed. It also identifies gauge dependence of its
entanglement gap. Vacuum-induced geometric deformation is a ground-state
effect; its zero-temperature discussion allows no photon loss from that
ground state. None of these distinctions is a criticism newly discovered here.

Our calculation supplies the electric-field pole weights within its
single-matter-mode reduction, then tests what they do and do not imply for
records. It does not provide the full experimental cavity scattering matrix.

## Exact effective-model calculation

Set hbar=1 and [q_j,p_j]=i. Use the source reduction with G=g*gamma_0:

    H = wc/2 [q_c^2 + (p_c-2G q_m)^2]
        + Delta/2 [p_m^2 + q_m^2].

The physical cavity electric field is proportional to

    e = p_c-2G q_m = dot(q_c)/wc.

The proportionality constant (-sqrt(2)*E_c) is absorbed into a declared
port spectral density below. The bare dipole-gauge creation operator
a^dagger=(q_c-i p_c)/sqrt(2) is a different observable.

Let Omega_- < Omega_+ be the positive normal frequencies. They satisfy

    Omega_+^2 + Omega_-^2 = wc^2+Delta^2+4G^2 wc Delta,
    Omega_+ Omega_- = wc Delta.

Both remain positive for finite G in this stable quadratic model. Dropping
the self-polarization square term would create an artificial instability.
Integrating out the cavity yields a Euclidean contribution proportional to
wc*g^2*nu^2/(nu^2+wc^2)*|P(nu)|^2, with P the unscaled matter polarization.
It has no static term. This does not forbid quantum fluctuation changes of
the ground state or nonlinear instabilities of the full microscopic model.

For sigma in {-,+}, with tau the other sign, define pole weights

    Wq_sigma = wc*(Omega_sigma^2-Delta^2)
               / [2 Omega_sigma*(Omega_sigma^2-Omega_tau^2)],
    We_sigma = (Omega_sigma/wc)^2 Wq_sigma,
    Wa_sigma = .5*(1+wc/Omega_sigma)^2 Wq_sigma,
    Wm_sigma = 4G^2 Delta^2 Omega_sigma^2
               / (Delta^2-Omega_sigma^2)^2 * Wq_sigma.

These are respectively squared matrix elements of q_c, e, a^dagger, q_m
between the ground state and the one-polariton state. In particular,

    We_sigma/Wa_sigma = 2 r^4/(1+r)^2, r=Omega_sigma/wc.

This follows directly from dot(q_c)=wc*e and dot(p_c)=-wc*q_c, so it
includes the anomalous-quadrature contribution that a bare occupation
interpretation misses. Independent symplectic eigenvectors reproduce it.

For wc=1, Delta=1.5:

| G | Omega_- | Bare creation weight | Electric weight |
|---|---|---|---|
| 0.1 | 0.977597 | 0.968448 | 0.452346 |
| 0.5 | 0.730503 | 0.895072 | 0.170228 |
| 1 | 0.5 | 1.028571 | 0.057143 |
| 2 | 0.287786 | 1.391863 | 0.011514 |
| 5 | 0.121175 | 2.576754 | 0.000884 |

The two operators have different normalizations: their uncoupled cavity
weights are 1 and 1/2, respectively. At G=1 the electric pole strength,
normalized to its uncoupled weight, is nine times smaller than the
similarly normalized bare-creation weight.

In the formal G>>1 limit of the quadratic model,

    Omega_- ~ sqrt(wc Delta)/(2G),
    We_- ~ (Delta/wc)^(3/2)/(16G^3),
    Wa_- ~ (G/2)*sqrt(wc/Delta),
    Wm_- ~ sqrt(wc/Delta)/(4G).

This limit alone is not a prediction for arbitrarily large microscopic
Hall systems: other magnetorotons, Stark shifts, phase separation, mode
volume changes and Landau-level mixing require independent control.

## Two outgoing records and the normalization control

Specify weak external ports coupled to the PHYSICAL electric field. Keep
the lower polariton isolated and use the secular approximation. Let J_j
be the port spectral factor at Omega_-, including field normalization.
Then its decay rates are kappa_j=J_j*We_-. These J_j are physical inputs,
not fixed by G or Hall topology. Other port designs can have different
frequency dependence; no universal experimental linewidth is claimed.

Prepare opposite coherent amplitudes +/-beta in this mode. This is a
preparation of two alternatives, not a claim that their origin was derived.
The rotating-wave system-plus-ports evolution has a unitary beamsplitter
dilation. At time t the outgoing coherent branches in port j have separation

    d_j^2=4|beta|^2 (kappa_j/kappa) (1-exp(-kappa*t)),
    kappa=sum_j kappa_j.

Their optimal equal-prior error is

    p_err,j = [1-sqrt(1-exp(-d_j^2))]/2.

The remaining mode has separation 4|beta|^2 exp(-kappa*t). Adding it to
all d_j^2 gives 4|beta|^2 exactly, as required by preserved branch overlap.
For beta=0 there are no records in this channel. These are disjoint
outgoing port modes of ONE collective mode, not probes of separated
microscopic patches and not derived spatial locality.

There is an important countercheck on the apparent G^-3 obstruction:

- Fixed beta: initial output separation rate falls as G^-3.
- Fixed separation delta q_m of the collective matter quadrature requires
  |beta|^2=(delta q_m)^2/(16 Wm_-). The rate then falls only as G^-2.
- If an intensive geometric proxy is q_m/sqrt(N), fixing its separation
  requires |beta|^2=N*(delta q)^2/(16 Wm_-). With the FORMAL scaling
  G=gbar*sqrt(N), the initial rate tends to

      J_j*(delta q)^2*Delta^2/(16*gbar^2*wc^2),

  not zero. The required excitation energy is extensive in this limit.

The intensive-proxy dictionary is a declared normalization control, not a
verified nonlinear map to the microscopic intrinsic metric. The coherent
occupation must remain small relative to the matter system size. The
large-N scaling additionally assumes a mode profile and volume behavior
that must be physically checked. The report uses small proxy separation
.02 rather than extrapolating a unit intensive deformation.

Thus the soft pole becoming dark is real in this model, but DOES NOT by
itself imply that a macroscopic geometric signal becomes inaccessible.
There is no resulting universal state-count threshold or horizon.

## Prior art and next decision

[De Liberato,1308.2812](https://arxiv.org/abs/1308.2812) already establishes
deep-strong-coupling suppression of emission and light-matter decoupling.
We located its primary abstract and manuscript; the full multimode
derivation has not yet been audited. Do not claim the suppression itself
as new. The coherent-output formula is standard passive linear optics.
[Stokes et al.,2311.10495](https://arxiv.org/abs/2311.10495) and
[Stokes/Nazir,2009.10662](https://arxiv.org/abs/2009.10662) explicitly address
physical subsystem definitions and gauge-relative information. Only their
abstracts were used to establish this prior-art boundary.

Verification: `python -m unittest test_hall_cavity_readout -v` passes
9 tests/0.016s, including independent symplectic diagonalization, spectral
sum rules, overlap-preserving output dilation, and both normalization
controls. `python hall_cavity_readout.py` reproduces the table and controls.
Full repository suite not rerun.

NEXT: before further Hall simulations, audit the actual spatial and
collective normalization of the cavity mode, and determine whether a
gauge-correct MULTIMODE output can connect separated matter regions.
The nearby primary source on causal restoration is
[Sanchez Munoz et al., Nature Communications 2018](https://www.nature.com/articles/s41467-018-04339-w).
It was located, not yet read. If its mechanism just restores the Maxwell
causality already supplied by the cavity, retain this as a readout control
and close Hall geometry as a common-origin route. No more two-oscillator
or bare-DOS parameter sweeps are needed.

FOLLOW-UP COMPLETED: read the Hall source's Section VI and the actual
multimode predecessor1709.09872v2 through its analytic overlap result.
The Hall source already includes confinement-dependent collective
coupling; indefinite fixed-g growth is not an experimental limit. The
multimode model supplies Maxwell dispersion and repairs an approximation,
not spacetime itself. It explicitly discusses unitary collapse as well as
wavefronts, motivating the resource check now stated in
`MULTIMODE_CAUSAL_CLASSICAL_GATE.md`. Hall remains a readout benchmark;
do not continue it as a proposed common-origin mechanism.

Combined Hall verification after the report update:
`python -m unittest test_hall_cavity_readout test_hall_nematic_parameter -v`:
18 tests pass in2.742s.
