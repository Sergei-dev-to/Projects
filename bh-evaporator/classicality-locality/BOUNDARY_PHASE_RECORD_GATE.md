# Boundary phases, collective purity and spatial records

Status: exact diagnostic and literature correction, not a new emergence
mechanism or a priority-cleared result. Spatial tensor factors are assumed.

## Literature correction

The short [Nelson/Riedel essay](https://arxiv.org/html/1704.00728) discusses
inflationary mode records. Their subsequent [detailed paper,
1711.05719](https://arxiv.org/html/1711.05719), especially introduction,
V.5 and VI.5, already distinguishes them from spatial records. In its
model, interactions among finite-wavelength modes spoil the simple
inflationary local-reader picture; a post-inflationary decelerating epoch
allows records to propagate into separated regions. Its background and
spatial locality are inputs. We cannot claim the mode/spatial distinction
or that post-inflationary record mechanism as new. Read targeted sections,
not every appendix or all intermediate calculations.

[Sano/Tokuda 2504.10472v3](https://arxiv.org/html/2504.10472v3), sections
3.2, 4.1, appendix C.2 and 6, defines effective states using geodesic and
time-smeared observables. It removes spurious IR/UV contributions while
retaining superhorizon environmental decoherence. Its boundary contribution
to long-mode purity loss remains large. These results do not by themselves
count independently accessible spatial records. In particular, removing
longer environmental modes for an observer of the system is not the same
operation as specifying a short-mode observer who tries to read the system.
This last distinction is our proposed comparison, not a contradiction
established in their calculation. A field-only squeezed correlator cannot
settle whether phase/momentum records are accessible.

[Burgess/Holman/Kaplanek 2509.07769v2](https://arxiv.org/html/2509.07769v2),
introduction and section 7.2, explicitly discusses canonical transformations
that mix system and environment and thereby change purity. Thus this
general objection to boundary-mode purity is already in the literature.
Important version check: v2, July 14, 2026, revises leading growth and
discusses remaining scalar-sector divergences; the older abstract's claim
of established leading UV finiteness must not be silently used for v2.

## Exact onsite invariance

Work on a regulated scalar lattice with Hilbert space tensor product over
sites. Let P_s be field-configuration projectors for specified amplitude
bins, p_s=Tr(P_s rho), and rho_s=P_s rho P_s/p_s. Define the binary
conditional discrimination diagnostic

    D_F = (1/2) || Tr_notF(rho_0-rho_1) ||_1.

Conditional discrimination alone is not a full classical-record criterion:
a hypothetical global projection is not a demonstrated nondisturbing
measurement. The following identity holds more generally for any given
ensemble of states acted on by the same unitary.

For an onsite field phase

    U_b = exp(i sum_x b_x(phi_x)) = tensor_product_x U_x,

P_s commutes with U_b, its probability is unchanged, and the conditioned
states after the phase are U_b rho_s U_b^dagger. Hence

    rho'_(s,F) = U_F rho_(s,F) U_F^dagger,
    D'_F = D_F.

This is just local-unitary invariance of trace norm, applied to the
specified record diagnostic. It holds for arbitrary initial correlations,
phase strength, field-amplitude bins and unions of sites. It also preserves
the best ensemble discrimination probability and Holevo information.
Consequently an ultralocal cubic phase, b(phi)=kappa*phi^3, cannot add
spatial records in this algebra. This does not say a fixed restricted
reader's performance cannot change: its optimal observable may rotate.

The conclusion is relevant to interpreting a cubic boundary phase but is
not a theorem about exact gravitational local algebras. Gauge constraints,
relational dressings, changed time slices and finite detector access need
separate treatment. There is no derivation of GR or Newton's constant here.

## Finite-range extension

Let b=sum_X b_X(phi_X), with all terms diagonal and of support diameter at
most r. All terms commute. For an observable E_F, only terms whose support
intersects F survive in U_b^dagger E_F U_b. The transformed observable is
supported in F expanded by r, denoted F+r. Applying the operational
definition of trace distance to both U_b and its inverse gives

    D_(F-r)(rho_0,rho_1)
      <= D_F(U_b rho_0 U_b^dagger, U_b rho_1 U_b^dagger)
      <= D_(F+r)(rho_0,rho_1).

F-r contains sites whose r-neighborhood lies in F. This is an exact
support argument for commuting finite-range phases, not a new
Lieb-Robinson theorem. A nearest-neighbor phase can create a nearby record;
it cannot make that record accessible beyond its support expansion.
No continuum limit, cutoff-independent redundancy bound, or gravitational
area law has been proved. A nonlocal inverse-Laplacian interaction does
not satisfy this hypothesis merely because the underlying theory is local.

## Continuous two-coordinate illustration

Start with identical independent normalized Gaussian spatial coordinates
x,y of variance sigma^2. The orthogonal coordinates
Q=(x+y)/sqrt(2), R=(x-y)/sqrt(2) are also initially independent. But

    x^3+y^3 = (Q^3+3*Q*R^2)/sqrt(2).

The onsite cubic phase therefore becomes an entangling phase in collective
coordinates. At fixed Q, the R wavefunction has an extra phase
exp(i*c*Q*R^2), c=3*kappa/sqrt(2). For two Q values separated by delta,
the squared conditional overlap and pure-state trace distance are

    |overlap|^2 = (1+18*kappa^2*sigma^4*delta^2)^(-1/2),
    D_R = sqrt(1-|overlap|^2).

Point-conditioned kernels illustrate the collective effect; normalizable
amplitude bins are required for global branch states. The spatial
invariance above applies to those bins exactly.

## Exact finite-dimensional control

The implementation uses two p-dimensional sites, p an odd prime greater
than three, initially in the uniform product state. Apply

    U = exp[2*pi*i*(x^3+y^3)/p].

Use modular collective coordinates Q=x+y, R=x-y. This is an invertible
basis relabeling, NOT a continuum Fourier simulation. The modular identity
x^3+y^3=(Q^3+3*Q*R^2)/4 gives normalized quadratic chirps conditioned
on Q. A nonzero quadratic Gauss sum has magnitude sqrt(p): this follows
by squaring its magnitude and summing first over the difference coordinate.
Thus for any two distinct Q values,

    |overlap_R|^2 = 1/p,
    D_R = sqrt(1-1/p),
    purity_Q = (2*p-1)/p^2.

For any fixed Q, the spatial branch is an equal-weight sum of the p
configurations (x,Q-x). Each single-site reduced state is I/p, before and
after the phase. Its discrimination distance is exactly zero. Meanwhile
the unconditioned global state remains a spatial product state.

| p | Collective purity | Collective binary distance | Spatial distance |
| --- | --- | --- | --- |
| 5 | .36 | .8944271910 | 0 |
| 11 | .1735537190 | .9534625892 | 0 |
| 31 | .0634755463 | .9837387537 | 0 |
| 101 | .0197039506 | .9950371902 | 0 |

The numerical spatial residual is below 3e-16. Six focused tests verify
closed forms, relabeling, all fragments of a random four-site state,
finite-range collar inequalities, and an explicit cross-boundary positive
control. Reproduce with `python boundary_phase_records.py` and
`python -m unittest test_boundary_phase_records -v`.

## Decision

Retain this as a consistency test. It rejects a shortcut from a large
boundary-induced collective purity loss to newly created spatial records.
It does not establish a novel mechanism and does not invalidate the
post-inflationary spatial-record construction. Next examine an actual
mixed scalar-tensor record channel, not another sweep of onsite phases.
