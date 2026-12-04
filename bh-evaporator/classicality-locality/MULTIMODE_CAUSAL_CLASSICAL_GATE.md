# Multimode wavefronts and unitary classicality: physical-resource gate

Date: 2026-09-07. Closed as a common-origin candidate; retained as a control.

## Latest disposition

`FULL_RABI_RESOURCE_RESULT.md` now proves the fixed-resource finite-time
bound without dropping the spin Hamiltonian, and extends it to smooth
pulses with decoupled endpoints in the specified effective model. Eleven
tests pass/0.354s. Gauge-consistent experimental realization remains a
separate question, not assumed by that pulse calculation. The spatial
field/supplement and Stokes/Nazir Section IV have now been read.

Standard polaron prior and physical high-frequency coupling corrections
have also been read. Do not commission more cavity sweeps or imply this
geometry is emergent. The fixed-S sqrt(n) family is NOT every finite-energy
field theory. The next live program gate is `PUBLIC_RECORD_CUT_GATE.md`.
The plan below records the earlier exploration and is superseded here.

## Actual close predecessor

[Sanchez Munoz, Nori and De Liberato,1709.09872v2](https://arxiv.org/pdf/1709.09872v2)
was read through the model, numerical dynamics and analytic approximation
(pages1-5, particularly Eqs4-11). The paper explicitly connects a multimode
description to both finite-speed wavefronts and effective unitary collapse.
Its model is a prescribed one-dimensional cavity with a supplied light
speed and mode dispersion. More modes repair a single-mode approximation;
they do not generate the underlying spacetime. Its conditional coherent
solutions contain both bound and propagating contributions. Further
spatial-profile details and supplement still require reading.

This is closer to the original analogy than adding unrelated records to
a geometric equilibrium state. But its claimed effects already belong to
the authors. Our question is whether a resource-controlled common onset
survives, with detached physical records rather than only source coherence.

## Preliminary resource calculation (our derivation; not yet simulated)

Take the exactly conserved sigma_x control, corresponding to dropping the
omega_x*sigma_z/2 term in the paper. Index modes n=1,...,N. The two
conditional Hamiltonians are

    H_+/- = sum_n [n*wc*a_n^dagger*a_n
                  -/+ i*sqrt(n)*g*(a_n-a_n^dagger)].

Completing each square lowers its conditional ground energy by g^2/wc.
Thus the source's factorized initial field vacuum has excess energy

    E_exc = N*g^2/wc

above that conditional ground state. This is preparation energy, not bare
photon number reinterpreted as outgoing radiation. Adding the same
source-independent self-energy constant does not change this energy gap.

The exact conditional field overlap is

    -log O_N(t) = 4*(g/wc)^2 * sum_(n=1)^N [1-cos(n*wc*t)]/n.

Consequently, at fixed E_exc and wc,

    0 <= -log O_N(t) <= 8*E_exc*H_N/(N*wc) -> 0

uniformly in time, where H_N is a harmonic number. Increasing the UV
cutoff alone does not enforce classicality in this fixed-energy family.
At fixed g instead, the available excitation energy grows linearly with N.

IMPORTANT: this is an exact QND control, not a uniform approximation to
the full Rabi model. In the fixed-energy limit g shrinks with N and the
source's approximation condition involving small overlap fails. Do not
extend the formula to finite omega_x without a separate argument. Nor
does vanishing branch signal prove an operationally observable light
front survives at fixed resources. Front shape, signal amplitude and
record quality are separate quantities.

## Execute next

1. Read the remaining spatial-field formulas and the finite-cutoff
   supplement. Identify actual local field observables; do not substitute
   frequency bands for spatial records or bound photons for exported ones.
2. Verify the square completion and fixed-energy bound independently in
   the exact conserved-source model. A passing harmonic-sum test alone is
   not the desired progress; pair it with the physical field and preparation.
3. Replace sudden switching by a specified physical finite-bandwidth
   control, preserving its self-energy and gauge transformation. The
   time-dependent-coupling ambiguity already has direct prior in
   [Stokes/Nazir,1902.05160](https://arxiv.org/abs/1902.05160).
   That source's abstract has been read, not its controlled derivation.
4. Compute finite-support receiver outputs and source coherence in the
   same protocol. Determine whether their scales lock to wavefront
   resolution or can be independently varied by physical resources.
5. Compare with orthogonality-catastrophe and multimode QED prior art.
   Do not claim a new mechanism from the familiar logarithmic overlap.
   If only approximation restoration and standard radiation records
   remain, stop this route and preserve the null result.

## Program relation

The Hall route is retained as a physical readout benchmark, not a
common-origin candidate. Its controlled output calculation does not
derive spatial locality. The cavity paper itself discusses the dependence
of collective coupling on mode confinement, so fixed-g scaling with
arbitrarily many electrons is not a justified universal classicality limit.
No original mechanism, Planck-scale number, or emergent G is established.
