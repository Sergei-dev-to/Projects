# Occupation hierarchy and the limits of averaged phase privacy

2026-09-08 UTC. Status: reproducible conditional effective-model progress and
a native short-time countercheck. No original common-emergence mechanism.

## What was changed

The single-source-quantum, two-probe result was impaired by the probes'
native mutual interaction. Instead of deleting that term, compare source
vacuum with k radial quanta, keeping the same two product probes and every
native leading low/low, low/high and high/high quartic vertex.

`fuzzy_sphere_collective_record.py` uses sparse Fock-sector lifting and
matrix-exponential action. The full low-band occupation sector is included:
radial quanta may convert into the five shape modes. The largest occupied
sector has dimensions330,1155,3080 for k=1,2,3. There is no additional
excitation cutoff within these resonant sectors. Closure is a property of
the leading effective operator, not of the full native Hamiltonian.

The same trace-normalized interaction previously matched the independent
classical Floquet response. At N3, ell2, the minus polarization has
chi=-1.863266777839. Use s_k=pi/(k*abs(chi)), not a fitted readout time.
The two orthogonal modes are prepared from projected Tr(X_axis^3)/3 gradients.

## Effective results

| k | slow time | each probe label error | joint error | source D from free evolution | relative radial occupation loss |
|---|---:|---:|---:|---:|---:|
| 1 | 1.6860670 | .17313897 | .00533261 | .01348527 | .00164851 |
| 2 | .8430335 | .04564662 | .00186731 | .01387952 | .00091029 |
| 3 | .5620223 | .02091200 | .00096032 | .02366578 | .00126686 |

Source distance from the initial Fock state is .01348527,.01381119,.02262875.
It is not interchangeable with relative radial occupation loss. Initial
source harmonic energy is k*sqrt(2); the probes' total mean occupation stays1
and harmonic energy stays sqrt(6). Thus resources change with k. Three points
do not establish an asymptotic scaling law, universality or a critical number.
The equal-prior source-phase advantage is zero in the resonant effective model.

A 21-point timing diagnostic for k2, s/s_k=.8,.82,...,1.2, gives individual
error below.05 at every sampled point from.82 through1.02. Best sampled error
is.04234578 at.92; source distance from free evolution there is.01569551.
This is a sampled window, not an interval certificate, optimality theorem or
irreversible record. The .05 threshold is a chosen accuracy, not a constant
of nature. Reproduce with evaluate(quanta=2,time=f*.8430335073201577).

The occupation hierarchy is therefore useful in this effective benchmark:
it can speed recording relative to probe mixing without deleting interactions.
It neither makes a two-quantum state classical nor explains why the source,
probe modes and spherical background were selected.

## Initial native dressing cost

The native expansion is H=H2+sqrt(h)H3+hH4+..., with
h=1/(N*kappa^3), tau=kappa*t and s=h*tau/C0, C0=Tr(L_i^2)=2 at N3.
`fuzzy_sphere_record_dressing.py` enumerates the complete first cubic generator

    (S3)_mn=(H3)_mn/(E_n-E_m).

All physical virtual modes are retained. For the same two-probe input, the
coefficients ||S3 psi_k|| are3.196284,5.774157,7.943273,10.009802 for k0..3.
The first displacement is sqrt(h) times this coefficient. Setting ONLY that
leading term to.01 gives h=1.58e-6 for k2 and9.98e-7 for k3. These are not
finite-h bounds. At the k2 value, the nominal recording time is tau about
1.06e6, so short-time perturbation theory is not a long-time admission.

Initial dressing, final observable dressing and evolution remainders are
different requirements. Small h*k by itself does not control all three.
No exact native initial state, regional receiver or slow-time error certificate
has been admitted by this calculation.

## A substantive correction: averaged privacy is not native privacy

For fixed fast time tau, the first native interaction-picture Dyson term is

    A_mn(tau)=(H3)_mn*(exp(i*(E_m-E_n)*tau)-1)/(E_n-E_m).

Apply it to source cats (|0> +/- |k>)/sqrt(2), with the SAME probe product
state. Trace the complete low band. The first variation of the difference
of high-mode densities has the rank-two form |c><p|+|p><c|. Its trace norm
and the explicitly reduced individual-mode variations are computed directly.
No normal-form averaging is used for this fast-time coefficient.

For k1 at tau1:

    D_phase,whole = 1.2593369903*sqrt(h) + O(h),
    D_phase,each  =  .8011344381*sqrt(h) + O(h).

Phase guessing advantage is D/2. The first-order trace error is1.03e-15.
The whole-mode coefficients at tau.5 and2 are1.27159507 and.42340302.
For k2 the sqrt(h) coefficient vanishes to roundoff (about1e-16) at all three
tested times. This does NOT prove higher-order phase privacy. Rotational
selection forbids a cubic two-radial/one-high term; higher-order processes
are not excluded.

The effective zero phase access was therefore partly an averaging property.
For k1 the +/- cats already differ in their radial quadrature expectation;
calling their relative phase inherently inaccessible quantum content would
be misleading. Finite-bandwidth or time-averaged sensing can hide it, but that
is not a causal horizon. The short-time expansion must not be extrapolated
to the long recording time s=O(1).

## Prior and original aspiration

Riedel, Zurek and Zwolak, *The rise and fall of redundancy in decoherence and
quantum Darwinism* (2012), explicitly compare source/environment coupling
with intra-environment mixing. Body Sec1,4,5 and Eq4 were read:
https://mike.zwolak.org/wp-content/uploads/2015/01/2012NJP14.pdf
Our recording/mixing hierarchy is not new general physics. What is specific
here is the calculation with the same native geometry-sensitive vertex and
unremoved backaction, not an independently adjustable measurement Hamiltonian.

Nam and Napiorkowski's review, *Norm approximation for many-body quantum
dynamics and Bogoliubov theory*, distinguishes many-body norm approximation
from reduced-density condensation criteria (Theorem1.1 and Eqs7,10,11):
https://arxiv.org/html/1611.03961
Its assumptions concern a continuum bosonic gas, not this finite matrix
model; it supplies context, not a transferred theorem or a bound here.

There is no reason from these results to identify a threshold in record
accuracy with the emergence of geometry. Geometry is already the chosen
background, its response varies with occupation, and record quality depends
on preparation, access bandwidth, resources and timing. This constrains what
would count as success for the original aspiration; it does not rule out
a common mechanism in a different dynamical regime.

NEXT: RECORD_BANDWIDTH_NATIVE_GATE.md. Test native phase access beyond the
averaged model and account for slow-time error before increasing system size.
Do not rebrand conditional measurement compatibility as common emergence.

## Verification

Five collective tests include independent k1 dense/sparse agreement and a
four-quantum direct virtual-sum check. Six dressing tests check normalization,
the homological equation, antisymmetry, the short-time Dyson derivative,
phase selection and mode-product normalization. Final focused154/75.121s
pass, session71430 exit0. No broad full-suite rerun or live command sessions.
