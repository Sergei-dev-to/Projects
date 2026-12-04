# Shared paired-mode backreaction: a spectral window, not a publicness transition

Status: checked finite-model dependency and countercontrol. No established
originality or common-emergence mechanism. The sign variable below labels
chirality, not two different instantaneous metric magnitudes.

Files: `shared_pair_backreaction.py`, `test_shared_pair_backreaction.py`.
Preceding gate and acceptance conditions: `DYNAMICAL_PAIR_FRAME.md`.

## Question and model

Can the same paired matter modes both record a dynamical pairing sign and
slow it enough to recover the static physical fermion spectrum? For one
homogeneous finite-mode model, yes. Is that recovery controlled by redundant
public records rather than ordinary bath dressing? The control below says no.

The source is a sign spin Q with noncommuting self-Hamiltonian Omega Q_x.
Each matter block consists of two physical fermion modes with pairing
a_k - i d_k Q_z and normal energy xi_k. Its even-parity Hamiltonian is

    h_k = xi_k Z_k + a_k X_k + d_k Q_z Y_k.

Its odd sectors have zero pairing contribution. Select N background blocks
with equal E=sqrt(xi_k^2+a_k^2) and |d_k|=g, and one additional probe block
with parameters xi,a,d. The probe is the same kind of physical fermion
pair, not an independently coupled classical measuring bath.

Local changes of paired coordinates bring all background blocks to
E Z_k+g Q_z X_k. The maximally symmetric even-parity sector is therefore
represented exactly by J=N/2:

    H_env = Omega Q_x + 2 E J_z + 2 g Q_z J_x,
    H_even = H_env + xi Z_probe + a X_probe + d Q_z Y_probe.

Probe-odd sectors retain H_env. Physical addition/removal poles are computed
between the full even ground state and ALL eigenstates of H_env. No fitted
tunneling parameter is substituted into the Hamiltonian or spectral weights.
The sum of addition/removal weights is one. For exact ground degeneracy,
the stated symmetric ground-space mixture is used, as in the previous gate.

The symmetric sector is a controlled finite benchmark, not the whole
continuum bath. Repeated identical blocks may be interpreted as degenerate
flavor copies. N is not derived from a laboratory volume. No spatial
fragment, local causal commutator, field-formation dynamics or unitary
preparation of this equilibrium state has been calculated. Mean-field
pairing still supplies the background and does not conserve physical number.

## Physical, number-conserving record access

Choose equal numbers of positive and negative p_y background blocks:
their physical pairing coefficients are a +/- i g Q_z. Define a fragment
containing L blocks of each sign, hence 4L physical fermion modes. Its
observables must commute with its total physical particle number.

To implement that restriction, first obtain the conditional background
density matrices for Q_z=+/-1 by tracing the probe. Reduce them in the
symmetric Dicke basis, rotate each selected block back to its PHYSICAL
pair coordinates, then remove matrix elements between distinct total
particle-number sectors. Helstrom discrimination of the resulting states
uses only allowed number-conserving observables. This is not a
single-quasiparticle-partner partition or an anomalous pair readout using
an external phase reference.

For example, within a two-block fragment the imaginary coherence between
|occupied,empty> and |empty,occupied> is accessible through a pair-transfer
current i(P_1^dagger P_2 - P_2^dagger P_1), which conserves particle number.
An individual block's occupation cannot read the static sign, but relative
pairing phase within a multiblock fragment can. The code includes an
independent static product-state check of this distinction.

These fragments are momentum/flavor collections, not bounded spatial
observers. The readout restriction is a declared physical algebra; allowing
a receiver an additional phase reference would be a different experiment.
Low error in disjoint fragments does not by itself certify exact spectrum
broadcast structure, conditional independence, or record durability after
finite-time physical readout.

## Numerical result

Set E=g=1, Omega=.2 and a transverse probe xi=a=0, d=.01. Physical
background rotations use xi_k=0, a_k=1. The exact results are:

| N | Source doublet gap | Lowest pole / abs(d) | Error in L=2 fragment |
| --- | --- | --- | --- |
| 0 | .4 | .0249844 | not applicable |
| 4 | .0997959 | .0985063 | .0812168 |
| 8 | .0250261 | .3497977 | .0749972 |
| 16 | .00156477 | .924616 | .0733175 |
| 32 | 6.10969e-6 | .999651 | .0732420 |
| 64 | 9.31948e-11 | .999989735 | .0732277 |

At N=64, a fragment with L=4 has error .00553630. There are eight
disjoint fragments of that size, and each has the same conditional error.
More than .999999 of the probe spectral weight lies below energy .1.
The static-cone value d=.01 is recovered to relative error 1.027e-5 at
this probe momentum. This is a finite spectral window, not proof of a
true infrared cone at finite N.

The common initial ground state determines both records and the Lehmann
spectrum. The source doublet gap quoted in the table is that of H_env,
the operator governing the final probe-odd sector; it is not an independently
chosen source state or an extra environment.

## What the overlap estimate misses

A static conditional product-ground-state approximation gives

    D_N = [E/sqrt(E^2+g^2)]^N,
    Omega_eff approximately Omega D_N.

This is established tunneling-dressing physics. Even here it is not enough
for quantitative spectroscopy. At N=64 it predicts a relative pole
correction of only about 4.66e-9, whereas the exact correction is 1.027e-5.
Virtual excitations also renormalize the matrix elements of Q_z in the low
source doublet. Thus ground-state overlap alone misses an observable
correction, despite giving a close estimate of the small doublet splitting.
The tests compare against the complete spectrum instead of asserting an
asymptotic result from an exponentially small splitting at machine precision.

## Concentration control

Hold the STATIC conditional bath ground energy scale B=N sqrt(E^2+g^2)
and product overlap D_N fixed. For the N=64 example, B=64 sqrt(2) and
D_N=2^-32. Replace the background by just M=2 blocks with

    R=B/M,
    E'=R D_N^(1/M),
    g'=R sqrt(1-D_N^(2/M)).

Numerically E'=.000690533966 and g'=45.25483399. Their exact source
doublet gap is 9.31379e-11, close to the 64-mode value, and their lowest
probe pole divided by |d| is .999997554. Yet the optimal discrimination
error using ALL number-conserving observables of both background blocks
is .499992371: almost no accessible sign information.

This control preserves B and D_N, not every microscopic resource or the
bandwidth distribution. It is not a uniform weak-coupling counterexample.
It is nevertheless sufficient to disqualify the proposed inference from
small source splitting or restored cone to public record redundancy.
The full conditional states can be nearly orthogonal while the specified
number-conserving access does not read their difference. With only two
blocks the original eight-fragment redundancy is also plainly absent.

## Literature and verdict

[Levine and Muthukumar](https://arxiv.org/html/cond-mat/0103121), sections
I-III, already analyze the Mermin central-spin model, environmental imprints,
suppressed tunneling, and redistribution of source spectral weight. Their
large-N scaling divides bath terms by N; our fixed per-mode E,g does not.
Their critical coupling must not be copied into this finite-mode benchmark.
The source Hamiltonian and overlap-suppression principle are prior art.

[Lampo et al.](https://arxiv.org/html/1702.08427), section II, explicitly
use pure dephasing with a conserved pointer. It does not replace the
noncommuting-source calculation, but is relevant prior work on fragment
distinguishability. The earlier virtual-transport audit in this program
already warned against discarding excited-state dressing channels.

Seven focused tests verify the zero-bath limit, explicit tensor partial
traces, physical-coordinate rotations and number-conserving readout,
an independent full 128-dimensional physical Fock-space calculation with
two background blocks, the shared spectral/record example, the virtual
correction, and the concentrated-record countercontrol.
Full-suite verification: 570 tests pass in 38.509 s.

Classification: a reproducible shared-Hamiltonian analogue calculation and
an adverse control. Exact technical priority remains unestablished. This
does not establish a common transition of public classicality and geometry:
ordinary dressing suffices to stabilize the spectral window without the
specified public records. Moreover, Q_z changes chirality while its
instantaneous metric magnitude stays fixed. Do not describe that bit as a
record of two distinct metrics.

Retire further homogeneous sign-bath size sweeps as the main route. A next
candidate must change an actual geometric magnitude and measure its
record-conditioned propagation, while retaining the source force and
noncommuting dynamics. Before any such simulation, check whether existing
Born-Oppenheimer/polaron conditional-spectroscopy results already supply
the proposed dependency. The source's own microscopic collective-field
dynamics and spatial access remain unsolved, not silently waived.

An immediate source-force control for that next step is already decisive.
For b=b0+delta_b Q_z, a background block with normal energy E0 has
conditional ground energy -sqrt(E0^2+(b0+/-delta_b)^2), taking its p_y
factor as one. At N=64, E0=b0=1 and delta_b=.1, the difference of the
conditional bath ground energies has magnitude 9.039646, much larger than
Omega=.2. Ground-state polarization here could be ordinary energetic
selection, not public classicality. The field's own microscopic potential
must account for this force; an arbitrary compensating Q_z counterterm
would not establish the proposed mechanism.
