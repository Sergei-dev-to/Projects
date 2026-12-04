# Horizon decoherence versus separate records: first calculation

Date: 2026-09-06

Status: literature audit and a conditional, fragment-resolved horizon-field
calculation completed. **The exterior-detector question remains open.**
This is not a derivation of spacetime or a claim of research novelty.

## 1. What the literature already supplies

- Danielson and Satishchandran, [Horizons and Soft Quantum Information,
  arXiv:2512.20754v1](https://arxiv.org/html/2512.20754v1), Sec. II.1,
  explicitly allow Bob and assistants to perform joint measurements. Sec.
  II.2 proves an information/decoherence relation for complementary channels;
  that result is not a redundancy theorem. Sec. III.1, Eqs. (42)-(49), supplies
  the smeared radiative field algebra and vacuum covariance used below.
  Sec. IV.4 qualifies the proposed finite-cut fidelity formula: optimality
  among coherent purifications is not proved to be unrestricted optimality.
  We do not use that formula as an exact finite-time Helstrom error.
- Danielson, Satishchandran and Wald, [Killing Horizons Decohere Quantum
  Superpositions, arXiv:2301.00026v2](https://arxiv.org/html/2301.00026v2),
  Sec. III.A.1, gives the accelerated-charge field, Maxwell memory constraint,
  radiation norm and long-holding decoherence scaling. Use **v2**: v1's
  Eq. (3.18) was corrected. The calculation below independently integrates
  the constraint, including its normalization.
- Their [Local Description, arXiv:2407.02567v2](https://arxiv.org/html/2407.02567v2),
  Sec. V.D, discusses material systems mimicking black-hole decoherence.
  Matching a decoherence rate alone does not specify our multi-region records.
- Batista et al., [arXiv:2605.00956v1](https://arxiv.org/html/2605.00956v1),
  studies a finite-time gapless detector **as the superposed source**, coupled
  to a scalar field. It is not a calculation of multiple receiver detectors
  each reading a copy of that source's branch label.

Targeted searches for the 2025 title with redundancy, and horizon/decoherence
with independent observers or quantum Darwinism, did not locate this precise
finite-receiver calculation. That is a limited search result, not a priority
claim. State discrimination, Gaussian readouts, and fragment redundancy are
established ingredients. The 2025 paper does not itself report a redundant
record count; absence of the word "Darwinism" alone would not establish this.

## 2. Precise target and access limitation

We want to distinguish:

1. Loss of interference in the source after recombination.
2. Distinguishability using an entire field region collectively.
3. Several disjoint regions each yielding a reliable record on its own.

The eventual target is (3) for receivers in specified **exterior timelike
worldtubes**, with finite time and bandwidth. Here we calculate a preliminary
version using finite-support field smearings on a Rindler horizon. It is a
boundary-algebra readout, not yet a realized bulk detector. Horizon data do
not automatically belong to the laboratory's causally accessible algebra.

The background is Minkowski spacetime with a supplied uniformly accelerated
observer. Rindler horizons are observer-dependent. No curvature, Einstein
equation, Newton constant, or emergent geometry is being derived. Electromagnetic
radiation is quantized; no fundamental collapse law is added.

## 3. Spatial information profile from Maxwell's constraint

Use the source normalization of the 2023 paper and set c = hbar = 1. A charge
at Rindler distance D has horizon longitudinal field

    E_U(r; D) = 2 q D^2 / [pi (D^2 + r^2)^2].

For two positions D and D+d, solve

    (1/r) d(r h_r)/dr = -[E_U(r; D+d) - E_U(r; D)]

with regularity at r=0. Direct integration gives

    h_r(r) = q r [(D+d)^2 - D^2]
             / [pi ((D+d)^2+r^2)(D^2+r^2)].

For |d| << D,

    h_r(r) = 2 q D d r / [pi (D^2+r^2)^2] + O(d^2),
    S = integral d^2x |h|^2 = 2 q^2 d^2 / (3 pi D^2) + O(d^3).

The fraction of S in a disk r < u D is

    F(u) = 1 - 3/(1+u^2)^2 + 2/(1+u^2)^3
         = z^2 (3-2z),  z = u^2/(1+u^2).

An annular sector with r/D in [u_0,u_1] and angle theta contains fraction

    w = theta/(2 pi) [F(u_1)-F(u_0)].

Thus the finite annulus D/2 < r < 2D contains **0.792** of the squared
displacement norm in this small-d limit. Eight equal sectors each contain
0.099. These numbers characterize this profile and aperture, not universal
constants of classicality. Finite d changes them.

The scalar radial amplitude is accompanied by its radial vector direction.
Readouts below match that direction; summing a fixed Cartesian component
over the annulus would be a different detector.

## 4. A declared switching approximation

Prescribe the difference of the two radiative horizon data sets as

    delta A_A(V,x) = h_A(x) f(V).

The function f rises from zero to one, has a plateau, and returns to zero.
Its derivative is u_on - u_off, where

    u(V;s,tau) = pi/(2 tau) sin[pi(V-s)/tau],  s < V < s+tau,
                0 otherwise.

Both ramps have integral one. The resulting f is continuously differentiable,
compactly supported, and has zero net memory. The spectra have integrable
UV tails; smooth approximations to the endpoints give the same limit.

**This separable profile is free radiative horizon data using the charge's
memory shape. It has not been derived as the exact retarded field of a
particular accelerated charge with this finite switching protocol.** In
particular, transverse propagation delays during switching are omitted.
Long-holding memory shapes motivate the ansatz, but that does not make its
finite-time details exact for DSW's source.

For Fourier convention g_hat(omega) = integral exp(i omega V) g(V) dV, define

    J = (1/pi) integral_0^infinity d omega |u_hat_on-u_hat_off|^2 / omega,
    N = S J,    N_P = w_P N.

N is the squared coherent displacement **between alternatives**, not generally
the photon number of either branch separately. For the pure final radiation
states, a completed recombination without subsequent field-assisted recovery
has visibility

    C = exp(-N/2).

This is not the optimum recovery achievable with all exterior operations at
an intermediate time. We avoid tracing constrained Coulomb fields as if they
were independent radiative degrees of freedom.

## 5. Ideal spatial-patch benchmark

For complete temporal access to a transverse patch P in the radiative Fock
model, the coherent states have squared overlap exp(-N_P). With equal priors,

    p_ideal(P) = [1 - sqrt(1-exp(-N_P))]/2.

An error at most epsilon requires

    N_P >= log[1/(4 epsilon (1-epsilon))].

This bounds what a more restricted patch readout can accomplish. It is not
the Helstrom formula for finite-time, generally mixed local field states.
The spatial decomposition uses the transverse-local one-particle inner
product, not an asserted tensor factorization across a finite temporal cut.
We work with zero-net-memory radiative states, not all charge/edge sectors.

For disjoint patches, their N_P add. Consequently the number satisfying this
ideal criterion is at most N_collected / log[1/(4 epsilon (1-epsilon))].
This is an elementary information budget for this coherent-state model,
not an area law or a new general theorem.

## 6. Explicit finite-duration readout

For a patch P, take two real smearings

    s_j,A(V,x) = 1_P(x) h_A(x) u_j(V),  j = on, off.

They measure the smeared radiative field E(s) = 2 integral E_A s^A, rather
than a static gauge potential. Each spatial aperture is finite. Sharp aperture
edges stand for limits of smooth tapers; the transverse-local covariance
contains no transverse derivatives, so these limits exist in this model.

Conditional on either branch, the two readouts have Gaussian distributions
with the same covariance. Their mean difference and covariance are

    delta mu = S_P b,
    b = (-pi^2/(4 tau_on), +pi^2/(4 tau_off)),
    Sigma = S_P K,
    K_ij = (1/pi) Re integral_0^infinity omega u_hat_i* u_hat_j d omega.

The temporal supports do not overlap, so these two smeared observables
commute, although their vacuum fluctuations are correlated. Distinct
transverse patches have zero cross covariance in this radiative vacuum.
Gaussianity then implies independent outcomes **conditional on the branch**;
unconditionally they are correlated by the common branch label.

The optimal linear combination within this two-filter family is proportional
to K^{-1} b. Its squared signal-to-noise distance is

    d_P^2 = S_P b^T K^{-1} b = 4 eta N_P,
    eta = b^T K^{-1} b / (4 J),
    p_filter(P) = 0.5 erfc[sqrt(d_P^2/8)].

Here eta is a *calculated readout efficiency relative to the full coherent
signal*, not a fitted coupling or universal number. A failed filter readout
does not prove the patch contains no readable record: other measurements
can outperform it. These are discrimination statistics, not a full spectrum
broadcast structure or a proof of persistent macroscopic detector memory.

The support is explicitly finite in affine time. The filters have spectral
roll-off, **not a strict band limit**; exact compact time support and exact
band limitation cannot both hold. The integration cutoff in the code is
numerical and is checked by refinement. Actual receiver bandwidth, noise,
coupling strength, and the timelike-worldtube implementation remain missing.

## 7. Results and controls

The scan uses tau_on=1, on_start=1, off_start=2+4L, tau_off=L, with
L=1,4,16,64. These are specified affine-time profiles, not an exact sweep of
fixed-duration ramps in the charge's proper time. It also compares fixed N
by adjusting S; this latter comparison is not fixed source strength.

At L=1, J=2.15571, b^T K^{-1}b=4.04318, and eta=0.468892.
For S=16 and eight sectors of the above annulus:

| Quantity | Value |
| --- | ---: |
| Full N | 34.4914 |
| Source visibility C | 3.24e-8 |
| Ideal per-patch error, complete temporal access | 0.00829 |
| Finite-filter per-patch error | 0.10287 |
| Error after pooling the eight classical readouts | 0.0001725 |
| Patches meeting 5% error with the chosen filter | 0 of 8 |

Thus an excellent pooled inference does not imply eight individually good
records. The **ideal benchmark says all eight patches could pass** with
unrestricted temporal measurements. There is no claim that redundancy is
absent from this state.

At fixed S=16, increasing L from 1 to 64 reduces C from 3.24e-8 to 1.38e-12,
while the selected per-patch filter error changes only from 10.287% to
10.240%. This illustrates limited soft-mode sensitivity of the chosen
two-ramp readout, not a universal failure of finite detectors.

A separate equal-visibility control holds N=64 and the collected fraction
0.792 fixed. Distributing the signal equally across eight sectors gives
eight filter-readable patches (4.24% error each); concentrating it in one
sector gives one. Both have C=1.27e-14 and the same pooled-filter error.
The concentrated case changes the free radiation profile; it is **not** a
second solution for the same charge trajectory or a matched material bath.

There are 80 patch cases, four fixed-strength cases, and two concentrated/
distributed controls. Doubling the frequency cutoff and spectral sampling
changes J by less than 3e-7 relatively and the readout information by less
than 3e-5. This is numerical convergence, not accuracy of the source ansatz.

## 8. Interpretation and the remaining gate

What survives: the same unitary source-field entanglement can suppress
interference and distribute independently distinguishable signals across
spatially separated horizon patches. Readability depends on aperture and
temporal measurement, not merely the total decoherence exponent.

What does not follow: that observers remaining outside the horizon obtain
these records, that a horizon is required to produce this access profile,
or that a quantum-to-classical boundary is a gravitational horizon. A
horizon in Minkowski spacetime cannot itself establish emergent gravity.

The next physical calculation, if pursued, must replace the boundary
smearings with specified, mutually separated timelike receiver regions.
For electromagnetic probes these can be described by compact conserved
test currents j_i^a coupled to A_a, or equivalently gauge-invariant field
smearings. Their mean signals must come from the retarded difference field
of a specified source history, and their covariance from the vacuum
two-point function on those regions. It is important to compute their cross
covariance rather than assume independent bulk vacuum fluctuations.

Only after that mapping is done can we count exterior records and compare
with horizon-free receivers at matched source visibility and receiver
resources. We have **not** performed that calculation, optimized exterior
recovery, or simulated a matched material bath. The current calculation is
a checked boundary benchmark and exposes exactly why those steps matter.

## Reproduce

From the Projects workspace:

```powershell
python -m unittest discover -s bh-evaporator/classicality-locality -p "test_*.py" -v
python bh-evaporator/classicality-locality/horizon_patch_records.py --output bh-evaporator/classicality-locality/horizon_results.json
```

Implementation: [horizon_patch_records.py](horizon_patch_records.py).
Checks: [test_horizon_patch_records.py](test_horizon_patch_records.py).
Raw scan: [horizon_results.json](horizon_results.json).
