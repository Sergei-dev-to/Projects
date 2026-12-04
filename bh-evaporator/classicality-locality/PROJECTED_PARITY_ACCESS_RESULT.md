# Physical parity records are not replica-wormhole branches

Date: 2026-09-07. Status: same-protocol access diagnostic; no original
common-origin mechanism. Predecessor: `PROJECTED_ENSEMBLE_ACCESS_GATE.md`.

## Source audit completed

Read the reduced-state verification and no-postselection construction in
the supplement of [2607.04864v1](https://arxiv.org/pdf/2607.04864).
Its finite-subsystem saddle is a product Gaussian state before parity
projection; the parameter is fixed by the thermal Wightman function.
Dropping parity postselection gives a mixture of the two parity-sector
ensembles, not one unrestricted Scrooge ensemble. These are prior results.

Read the introduction, statistical-moment setup, gravity subsection4.5,
and outlook of [2602.12339v1](https://arxiv.org/html/2602.12339v1), then
verified the relevant gravity interpretation against
[v2](https://arxiv.org/html/2602.12339v2), dated1 June2026. The wormhole
is Euclidean and computes inter-replica statistics of thermal operator
expectation values. It is not a constructed real-time communication channel.
The bulk comparison fits parameters and does not provide a complete
microscopic bulk dictionary. No physical detector/record interaction is
derived there.

## Two candidate labels are different

Write Z_j=2i chi_j eta_j with eigenvalues +/-1, and define the physical
parity label P_A=product_(j in A) Z_j. The initial EPR pair state has
product_all Z_j=+1. The quartic Hamiltonian acts on chi only and preserves
this total parity. Hence after measuring its complement B,

    P_A = product_(j in B) measured_Z_j

in every Born branch. This is a genuine, potentially nontrivial classical
label, exactly readable from the COMPLETE raw record. It survives a
coherent unitary measurement implementation; collapse is not needed.

By contrast, the source's two saddle contributions have the operator
structure rho_1 and rho_1*P_A. With finite polarization |g|<1, rho_1 is
full rank but rho_1*P_A has negative eigenvalues. It cannot be regarded as
another Born-conditioned density operator. The positive parity sectors
arise from rho_1*(1 +/- P_A), not from separately interpreting the two
saddle signs as classical worlds. This is an interpretation check, not
an objection to the source's replica calculation.

## Fixed-fragment consequence of the source saddle

For any fixed finite set S of pair modes the stated leading saddle is

    rho_S = tensor_(j in S) (I+g Z_j)/2,
    g = <Z_j> = 2 G_W(t).

Taking S=A union F, then measuring F, leaves P_A statistically independent
of F at this order. If A has a modes,

    E[P_A]=g^a,
    I(P_A : raw_record_F)=0,
    optimal error_F = prior error = (1-|g|^a)/2.

The full transcript nevertheless gives zero error. The limits are distinct:
the source approximation holds for FIXED |A|+|F| as N grows, not for F
containing almost all modes. At early times a small error can simply mean
P_A was already almost fixed, rather than that the fragment carries a record.

The source uses a disorder-averaged ensemble. This argument alone does NOT
prove a uniform statement for every known Hamiltonian, for growing
fragments, or for observers given additional information about disorder.
Those distinctions are explicitly retained in the finite calculation.

## Exact finite unitary implementation

`syk_projected_parity.py` represents N physical Majoranas and N auxiliary
Majoranas on N pair qubits. It reuses `majorana_product` and the exact
quartic coupling list from `syk_thermal_records.py`, with variance6/N^3.
The pair-basis Hamiltonian is sparse; scipy's exponential action prepares
the normalized state exp[-(beta/2+it)H]|EPR>. The imaginary-time operation
specifies the initial TFD, not the subsequent physical evolution. Records
are the Born marginals of a diagonal coherent-record isometry.

Controls verify the Clifford algebra, paired Z convention, Hermiticity,
direct dense evolution, and the identity

    ||exp(-beta H/2)|EPR>||^2 = Z_physical(beta)/dim(H_physical).

For A={0,1}, the two separate fragments are F1={2,3}, F2={4,5}.
At beta=2,t=5, averaging four KNOWN-Hamiltonian results gives:

| Physical N | Prior error | F1 error | F2 error | Full error | I(P_A:F1), bits |
| --- | --- | --- | --- | --- | --- |
| 8 | .389936 | .316680 | .309121 | 0 | .126477 |
| 10 | .452818 | .422653 | .418534 | 0 | .017415 |
| 12 | .469320 | .461771 | .466912 | 0 | .002870 |

At N12 the full transcript carries .997032 bits on average; F2 carries
.001557 bits. Pooling the four samples BEFORE inference gives different
F1/F2 errors .466545/.468519. Neither the four-sample pool nor the known-
sample average is a theorem about the full disorder ensemble.
These small sizes do not prove a limiting exponent or a phase transition.
They do verify that global classical information and redundant small-
fragment records can be very different in the actual source protocol.

## Physical response check

Before the cross-party measurement interaction, an even auxiliary operator
O_eta commutes with H_chi and every even physical operator O_chi(t).
Consequently the cross-party retarded response is zero, as an operator
identity, irrespective of the TFD correlations. The code checks a pair of
bilinears after exact evolution. This does NOT exclude a nontraversable
bulk spacetime; it excludes substituting these correlations for a newly
formed transmission channel. The measured Z_j operators themselves span
the physical/auxiliary split, and their implementation is supplied.

## Decision and verification

Do not promote the physical parity bit or a signed replica contribution
to a redundantly public geometric variable. Close this particular
projected-ensemble/replica-sign route as a positive common-origin candidate.
No general no-go for geometry or other classical labels follows.

Seven new tests and seventeen existing related tests pass in2.374s:

    python -m unittest test_syk_projected_parity test_syk_thermal_records test_holographic_charge_weights test_syk_thermal_kernels -v
    python syk_projected_parity.py

108 known-sample rows plus27 pooled rows are saved in
`syk_projected_parity_results.json`. Session71913 finished with exit0.
No live sessions. Full repository suite was not rerun.

Next: `OBSERVER_CLONE_DYNAMICS_GATE.md`. This follows a newly located
direct discussion of decoherence and gravitational Hilbert-space access,
not another parity/size sweep. The original objective remains unmet.
