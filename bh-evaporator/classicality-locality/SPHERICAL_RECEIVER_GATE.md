# C4: a closed-surface receiver is a channel filter, not a horizon

Date: 2026-09-06. Status: observable-level control; physical apparatus and
black-hole scattering completion not obtained. No novelty claim.

## Decision

The point-receiver alignment problem in C3 can be replaced by a spherical
multipole projection. This does not establish a bound on all exterior
information. It selects a body-sensitive channel while rejecting some direct
source information that remains available in other field observables.

Interior/exterior spherical-wave separation is established antenna theory.
Hill's [NISTIR 5072](https://nvlpubs.nist.gov/nistpubs/Legacy/IR/nistir5072.pdf),
section 3.2, separates outgoing interior-source fields from regular
exterior-source fields, including low-frequency dipole gradiometry.
Its [NIST overview](https://www.nist.gov/publications/spherical-wave-characterization-interior-and-exterior-sources)
also identifies full-sphere field measurements as a source-separation method.
The projection below is a control using that known distinction.

The fixed-background receiver branch is paused as a mechanism search.
Completing its electromagnetic apparatus may be worthwhile for a separate
measurement question, but no result so far requires spacetime and public
classical records to emerge together. Keep its controls; do not promote
ordinary channel filtering into a common-emergence claim.

## Exact field projection

Use c=hbar=epsilon0=1, a body at the origin, and a conserved external dipole
source outside the measurement sphere. For a sphere of radius r define

    M_r(t) = (r^3/2) integral dOmega (3 n n^T - I) E(r n,t).

This is a vector, gauge-invariant field-strength observable. For a centered
outgoing electric dipole p(omega), with retarded phases exp(i omega r),

    M_r(omega) = h_r(omega) p(omega),
    h_r = exp(i x) (1 - i x - x^2/3),  x = omega r.

For any regular source-free Maxwell solution inside the ball,

    M_r(omega) = F_r(omega) E_reg(0,omega),
    F_r = 2 pi r^3 j_2(omega r).

One derivation expands in regular electric vector spherical waves. An
independent check integrates a transverse plane wave over the sphere.
Only the electric dipole sector survives. Thus the projection rejects
external static fields without tuning to one source orientation, while
M_r(0)=p for the centered interior dipole. At low frequency,

    F_r = (2 pi/15) r^5 omega^2 + O(omega^4),
    h_r = 1 + (omega r)^2/6 + O((omega r)^4).

This is exact for the stated flat-space point-dipole/regular-field problem,
not a calculation of Schwarzschild mode functions or a finite material body.

## Cross noise matters

For one Cartesian component the free Maxwell vacuum has symmetrized
electric-field spectrum S_E(omega)=|omega|^3/(6 pi). The projected matrix is

    S_rs^vac(omega) = |omega|^3 F_r F_s/(6 pi)
                    = (2 pi/3) |omega|^3 r^3 s^3 j_2(omega r)j_2(omega s).

Its low-frequency behavior is (2 pi/675) r^5 s^5 |omega|^7. At each
frequency this matrix is rank one: different radii sample the same regular
electric dipole mode, not independent bath copies.

For w(t)=cos^4(pi t/(2 tau)) on |t|<tau, zero otherwise, integrate
S_rs^vac |w_hat|^2 d omega/(2 pi). Numerical covariance for radii (1,1.7):

| tau | V_11 | V_12 | V_22 | Correlation |
| --- | --- | --- | --- | --- |
| 2 | 0.28173164 | 1.24604144 | 8.29787393 | 0.81495055 |
| 4 | 0.01096064 | 0.11502494 | 1.23310209 | 0.98940595 |
| 8 | 0.00021829 | 0.00286653 | 0.03772558 | 0.99889133 |

The common window is centered at the same coordinate time. These numbers
use a frequency cutoff of 40; the test compares cutoffs 20 and 40 at tau=4.
Compact temporal smearing is essential for ultraviolet control. Conditional
correlation alone does not rule out individually readable records, but it
does rule out treating these field observables as independent noise samples.

## What two radii can and cannot do

The frequency-dependent combination

    A = F_s M_r - F_r M_s

cancels the regular direct-source field AND its free-vacuum fluctuations.
Its outgoing-source gain is F_s h_r - F_r h_s, with leading behavior
(2 pi/15) omega^2 (s^5-r^5). This is not a noise-free body measurement:
body fluctuations, scattering correlations, and meter imprecision/backaction
have not been included. Nor does division by this vanishing gain supply a
free static readout; inverse filtering needs a causal resource audit.

A complementary combination that cancels h also cancels the body signal
and its associated noise, while generally retaining direct-source access.
Consequently the scalar C2 bound cannot be applied to arbitrary spatial
receiver arrays merely by substituting a geometric prefactor.

## Unfinished physical gates

1. A distributed aperture must communicate to a stored output in finite
   time. A Hamiltonian coupling one pointer to the whole sphere is an
   effective collective-mode assumption, not a local apparatus derivation.
2. Measuring every surface pixel and then subtracting their readouts does
   not prevent direct-source records from forming in the pixel meters.
   A genuinely selected channel needs coherent filtering before irreversible
   amplification, or an explicit accounting of those extra records.
3. The body scatters incident vacuum fluctuations. Adding independent body
   noise to an unchanged free-field covariance generally misses correlations
   and radiation reaction. A physical passive polarizability and a consistent
   input-output/noise model are required before evaluating receiver fidelity.
4. An aperture counts as one receiver. Distinct final meter systems and their
   full joint covariance are required for a claim of redundant records.
5. The zero-static counterterm model in C2 is not, by itself, a realizable
   all-frequency Maxwell polarizability or a Schwarzschild exterior.

## Reproducibility

`spherical_receiver.py` implements angular projection, the regular/outgoing
gains, and compact-window vacuum covariance. Four tests in
`test_spherical_receiver.py` compare independent angular integration with
the transfer formulas, test the Fourier transform and low-frequency power,
and check cross-noise rank, finite-window positivity, and cutoff convergence.

    python -m unittest test_spherical_receiver -v

These tests verify the stated field-observable calculation only. They do
not complete the five physical gates above.
