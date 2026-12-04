# C2: absorption matching does not fix record export

Status: exact linear-bath receiver channel, analytic readout bound, six
tests, and 16 numerical controls. This is NOT yet a bulk Maxwell receiver
calculation or an established original common-emergence mechanism.

## Physical motivation and priority

[Biggs and Maldacena](https://arxiv.org/html/2405.02227), equations 25-26
and section 7.1, distinguish the static coefficient A from the absorptive
coefficient B in chi(omega)=A+i B omega+.... Schwarzschild has A=0;
their conductor has A nonzero. Matching B and temperature matches the
leading source decoherence, not A. These facts and the fluctuation-dissipation
relation are prior results, not discoveries of this calculation.

The proposed quantitative connection is to FINAL RECEIVER RECORDS: does
the absence of a static response prevent the holding interval from
accumulating readable records in the body's exterior response channel?
Source decoherence and body-induced readout are different observables.

The familiar thermal coth/tanh contrast is also prior work:
[Lampo et al., equations 23 and 26](https://arxiv.org/html/1702.08427).
Their environment-fragment fidelity is not our finite receiver channel,
but the mechanism of strong thermal decoherence without good records must
not be presented as new. A limited search did not locate the specific
static-response/readout comparison; that is not a novelty clearance.

## A unitary control with physical meter degrees of freedom

Let the source label be sigma=+/-1, and each receiver have canonical
coordinates (x_i,p_i). Define a time-dependent force

    F(t)=sigma f(t)+sum_i g_i(t) p_i,
    H=H_bath - F Q + (kappa/2) F^2 + H_free,meters,
    H_bath=sum_n [P_n^2+omega_n^2 X_n^2]/2,
    Q=sum_n c_n X_n.

All evolution is unitary. The initial bath is thermal and uncorrelated
with the source and meters; it can be purified without altering the
reduced calculation. No fundamental stochastic collapse is assumed.
The p_i commute with H and are conserved. Sufficient positive free p_i^2
terms stabilize the Hamiltonian where needed. Their known local drift
is undone at readout; they do not change the bath/force response.

For kappa=sum c_n^2/omega_n^2 the bath and interaction complete a positive
square. Crucially, the response conjugate to the force is Q-kappa F,
NOT bare Q. Omitting this contact term gives a spurious static signal.
This is the standard oscillator-bath counterterm construction. Its use
as an EFT control does not establish a realizable electric material with
Schwarzschild's complete response at all frequencies.

Choose the Drude retarded kernel and its thermal symmetrized noise:

    chi_osc(omega)=B Lambda^2/(Lambda-i omega),
    chi(omega)=chi_osc(omega)-kappa,
    S(omega)=B Lambda^2 omega coth(beta omega/2)/(Lambda^2+omega^2).

Both kappa=0 and kappa=B Lambda have identical S and absorptive response.
Their static responses are respectively A=B Lambda and A=0. Only the
low-frequency A=0 form is matched to the black-hole motivation; the full
Drude function is a supplied unitary regulator, not a computed BH response.

## Exact final meter channel and backaction

Put f_0=f and f_i=g_i and define

    R_ab = integral dt ds f_a(t) chi_ret(t-s) f_b(s),
    N_ab = integral dt ds f_a(t) N_sym(t-s) f_b(s).

The retarded matrix R is generally NOT symmetric. With initial independent
meters of variances v_x,v_p and zero symmetrized x,p covariance,

    x_i,out = x_i,in - K_i - sum_j R_ij p_j,in - sigma R_i0,
    K_i = integral g_i(t) Q_free(t) dt,
    Cov(K_i,K_j)=N_ij.

The commutator of K_i cancels the antisymmetric part of R so distinct
final pointer coordinates commute. This is not an assumption that the
intermediate field smearings commute. The output covariance is

    V_xx = v_x I + N_receivers + v_p R_receivers R_receivers^T.

A known local shear can remove each diagonal R_ii; cross terms are retained.
After tracing the bath and the meters, the source visibility is exp(-D),

    D = 2 N_00 + 2 v_p sum_i R_0i^2.                    (1)

The added disturbance involves R_0i, whereas the receiver signal involves
R_i0. An independent sequential-oscillator test checks this causal
distinction: a later receiver can learn the earlier source label without
changing the decoherence already accumulated before that receiver coupled.

## A bound for every predetermined linear receiver protocol in this model

For any finite collection of these Gaussian meters the two conditional
states have equal covariance. Their root fidelity is exp(-Xi/8), where

    Xi = 4 R_r0^T (v_x I + N_receivers)^(-1) R_r0.

This follows either by the covariance Schur complement or the standard
[Gaussian fidelity formula](https://arxiv.org/html/1507.01941). The full
meter covariance, including backaction, is used in taking that complement.
Cauchy-Schwarz in the stationary noise inner product gives

    Xi <= 4 integral d omega/(2 pi) |chi(omega) f_hat(omega)|^2/S(omega). (2)

For kappa=B Lambda, an exact cancellation in this particular Drude control
gives

    |chi(omega)|^2/S(omega) = B omega tanh(beta omega/2)
                          <= (B beta/2) omega^2.

Thus, for a source rising from 0 to 1 by a half-cosine ramp of duration tau,
held for arbitrary time L, and returned by an identical ramp,

    Xi <= 2 B beta integral |f_dot|^2 dt
       = B beta pi^2/(2 tau) =: Xi_max.                 (3)

The bound is independent of L, the number of meters, and their predetermined
linear coupling functions. A source amplitude f0 multiplies Xi_max by f0^2.
It is not a statement about all nonlinear couplings, feedback protocols,
all bulk field observables, or access to a purifier of the initial bath.

Equation (3) bounds arbitrary final measurements on these meters, not just
the particular filters in the numerical scan. The fidelity/trace-distance
inequality gives their optimal binary-discrimination error bound

    P_error >= [1-sqrt(1-exp(-Xi_max/4))]/2.             (4)

For a Gaussian linear readout the stronger bound is
P_error >= erfc(sqrt(Xi_max/8))/2. These are standard conversions from
fidelity and Gaussian signal-to-noise, not new discrimination theorems.

Meanwhile source decoherence grows as

    D_baseline = 2 N_00 = (4 B/beta) L + O(1),          (5)

at fixed ramps and positive temperature. There is no inconsistency: the
thermal bath and its purification can remove source coherence without
exporting an increasingly readable displacement through this response port.

For kappa=0, |chi|^2/S tends to B Lambda^2 beta/2 at zero frequency, so the
same upper-bound functional allows linear growth with L. Actual meter
protocols below demonstrate such growth with their extra disturbance included.
Matching absorption alone therefore does not fix the record-export channel.

## Numerical control, not physical black-hole parameters

Units in this scan: B=Lambda=beta=1, tau=4, f0=1. Two sequential meter
windows fit inside the holding plateau; each has integral g_i^2 dt=.02,
v_x=v_p=.5. Local shears are undone after disconnection. The meters retain
their readouts after the source is recombined. These are fixed integrated
coupling budgets, not a claim that all laboratory resource costs are fixed.

| holding L | A=1 individual errors | A=0 individual errors | baseline D |
| --- | --- | --- | ---: |
| 32 | .24350, .24281 | .49913, .50000 | 138.3281 |
| 64 | .15005, .14972 | .49944, .50000 | 266.3281 |
| 128 | .06645, .06633 | .49962, .50000 | 522.3281 |
| 256 | .01572, .01570 | .49974, .50000 | 1034.3281 |

At L=256, both A=1 meters individually pass a 5% error threshold. Their
added D is 4.99880, or about .483% of the baseline. The A=0 added D is
2.32e-7. The two experiments match BASELINE decoherence, not exactly total
decoherence once receivers are installed. The small discrepancy is reported,
not ignored. At these parameters (3) gives Xi_max=1.23370, so even an
arbitrary collective final measurement on any allowed A=0 meter array has
error at least .24242; its Gaussian-readout lower bound is .28932.

These numbers cannot be read as Schwarzschild predictions: actual Hawking
temperature, radius, source-field strength, spatial propagation, and
available time before evaporation have not been inserted. The physical
far-zone hierarchy requires tau >> propagation distances >> body radius.

## What is still missing for the intended physical test

C3 update: [the retarded geometric gate](RECEIVER_GEOMETRY_GATE.md) finds
an ideal source-blind point polarization, but also a direct switching
signal and DC leakage from alignment errors. A general exterior privacy
interpretation is not justified; long-time bounds depend on channel isolation.

1. Embed f and g_i as conserved electromagnetic sources and finite receiver
   worldtubes. The present model has real final meters but not their bulk
   propagation or vacuum noise. It is a feasibility control, not completion
   of HORIZON_RECORDS.md section 8.
2. Separate direct source-field records from the body-induced response.
   A receiver can read the source's Coulomb field even if the body's A=0.
   An actual nulling geometry or a justified body-channel decomposition is
   required. Without it, (4) is NOT a bound on exterior information.
3. Match the true low-frequency response, including contact conventions
   and material realizability. The Drude all-frequency bound does not
   automatically extend to the complete black-hole response.
4. Audit whether the static-Love/record-export connection is already an
   application of known thermal record bounds. Its relevance is concrete,
   but originality remains unestablished and geometry is supplied.

The next physical calculation should determine whether a source-blind
receiver can retain sensitivity to the induced multipole in a controlled
retarded expansion. If that gate fails, do not call this a horizon privacy
result. No emergence of spacetime or Newton's constant has been derived.

## Reproduction

    python -m unittest test_receiver_response_channel -v
    python receiver_response_channel.py

Six tests check independent symplectic unitary evolution, delayed-receiver
causality, counterterm matching, quantum covariance and disturbance bounds,
step convergence, and the filter-independent bound. Time steps .1,.05,.025
show second-order convergence of baseline D. The 16 stored scan rows use
.1 and .05. Source code: receiver_response_channel.py. Data:
receiver_response_results.json.
