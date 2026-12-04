# Energy Resolution, Records and the TFD Code

Status: reproduction audit and elementary controls, not a new gravity model.
Five focused tests in test_degenerate_tfd_access.py. The result changes which
literature example can be used as evidence for the proposed common mechanism.

## Source Boundary

[Anegawa, Iizuka, Tamaoka and Ugajin, 2012.03514v2](https://arxiv.org/html/2012.03514)
study holographic decoherence and TFD/TMD distinguishability. Read introduction,
the stated snapshot prescription in 3.1, and 4.1-4.3 plus conclusions. Their
four-boundary evolution is a prescribed family of geometric snapshots, not
an explicit microscopic recording Hamiltonian. Section 4.3's spin toy model
uses a selected vector to represent a degenerate energy level in its quoted
Gibbs state (4.21). Taken literally, that is not the canonical density matrix.
The distinction below matters before using the example. It does not refute
their earlier holographic calculations or all restricted-observer claims.

## Independent Reconstruction

Use a system with a d-fold ground space and one excited state of gap Delta.
In an orthonormal energy basis the canonical state is

    rho_beta = [sum_(a=1)^d |a><a| + exp(-beta Delta)|e><e|]/Z,
    Z = d + exp(-beta Delta).

Replacing the ground projector by d |g><g| for one normalized ground vector
preserves the partition-function trace but not the state. Its conditional
ground state is pure; the true one is I_d/d. Their trace distance is 1-1/d.
The test also constructs H=-N^2 J_AB^2 directly from two spin-1/2 matrices:
the triplet is the d=3 ground space and the singlet has gap 2N^2, after an
irrelevant common energy shift. Ground projection yields P_triplet/3.

Purify the TRUE Gibbs state with a second copy. Condition both copies onto
their ground spaces, using the local product projector P_L tensor P_R.
The normalized conditional TFD is

    |Phi_d> = (1/sqrt(d)) sum_a |a,a>.

Two different dephasing operations now give different answers:

1. Energy-SECTOR dephasing distinguishes ground from excited only. It
   leaves |Phi_d><Phi_d| unchanged after this conditioning.
2. MICROSTATE dephasing distinguishes every a. It yields
   rho_fine = (1/d) sum_a |a,a><a,a|, which is separable between copies.

The exact conditional distance is

    (1/2)|| |Phi_d><Phi_d| - rho_fine ||_1 = 1-1/d.

For the triplet, this is 2/3, independent of the gap. Increasing N does
not remove it. Logarithmic negativity between the copies is log_2(d) for
the sector-dephased conditional state and zero for the fine-dephased one.
Entanglement within the original two-spin system is a different bipartition.

This distinction need not require an entangling readout across the copies.
Each side can measure a Fourier basis inside the degenerate ground space,
using complex-conjugate bases on opposite sides, then compare their labels.
Agreement probability is 1 for |Phi_d> and 1/d for rho_fine. These local
measurements stay entirely in the ground space. A restriction to diagonal
observables could exclude them, but an energy cutoff alone does not.

## Record Multiplication Control

For orthogonal energy sectors P_z, the map

    |psi>|0>_1 ... |0>_R
       -> sum_z P_z|psi>|z>_1 ... |z>_R

is an isometry extendible to a unitary. For every R>=1, its channel on the
system is the SAME pinching sum_z P_z rho P_z. Every memory separately
reads z perfectly; within-sector coherence is unchanged. Conditional on z,
the memory states are products, so imposing conditional independence does
not remove this control. Copies can also be made from the first record.

Consequently, record COUNT cannot by itself impose increasing disturbance
of the horizon-supporting system. A proposed bound must specify additional
physical acquisition, storage, locality, energy or communication constraints.
Repeated weak direct measurements may accumulate disturbance, but that is a
property of the chosen apparatus, not a universal cost per redundant copy.
The test uses balanced sector probabilities to exclude prior-guessing artifacts;
this control state is not asserted to be the low-temperature Gibbs state.

## What This Changes in the Program

There is no justified inference from "low energy" to "blind to quantum
coherence." Coarse labels can be public while intra-sector states remain
quantum, but specifying the sectors and their recording coupling supplies
that structure. It has not derived causal relations or a gravitational field.

Do not implement an energy-meter redundancy-versus-area scaling sweep:
the copy-count control already defeats its interpretation as a universal
mechanism. Nor should the selected-vector spin example be used as a thermal
demonstration that a fine-dephased TMD and a TFD have the same ground code.

The next physical audit must identify which algebra a microscopic interaction
actually selects, and test quantum propagation inside its surviving sectors.
An imposed diagonal readout algebra and an imposed geometric code would
again assume the two ingredients we are trying to connect.

## Priority and Reuse

[del Campo and Takayanagi, 1911.07861v2](https://arxiv.org/html/1911.07861v2)
already distinguish degenerate energy dephasing and construct unitary
channel dilations and multi-copy GHZ purifications. The controls here
are elementary applications, not new dephasing physics. The source-specific
point is the literal Gibbs-state reconstruction in the later spin example.
Our earlier RECORD_GEOMETRY_GATE.md also already tests the stronger fact
that identical reduced channels can have public or private dilations.
The copy-count example here is a compact check, not new program progress
independent of that earlier result.
