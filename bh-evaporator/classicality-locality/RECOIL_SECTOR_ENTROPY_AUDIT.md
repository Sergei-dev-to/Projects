# Recoil information is not particle-number entropy

2026-09-08 UTC. Independent partial-trace audit and finite quantum checks.
Not a BFSS evolution, a new decoherence mechanism, or a resolution of the
black-hole information problem. The common-origin goal remains unmet.

## Source and decision

Choudhury and Laurenzano, *Entanglement entropy for the black 0-brane*,
Phys. Rev. D110,126018 (18 December2024), arXiv:2407.13336v3:
https://arxiv.org/html/2407.13336
Published PDF, pp4-6, independently checked:
https://scoap3-prod-backend.s3.cern.ch/media/files/90675/10.1103/PhysRevD.110.126018.pdf

Sections3-4 introduce a recoiling source and an effective emission-state
ansatz, explicitly not an evaluated action of the BFSS Hamiltonian. Their
Eq9 retains momentum/energy correlations. The simplification of the partial
trace before Eq14 removes them; Eqs16-17 then assign a pure state to every
particle-number sector. That simplification does not follow from Eq9 with
the stated finite preparation windows. The PDF contains the same step.

This is why the paper does not admit the proposed quantum block-separation
route as a completed joint record/geometry calculation. An effective state
ansatz and an entropy of particle counts do not supply such a calculation.
The following support argument is independent of BFSS approximations.

## Exact support obstruction

Let q denote a full radiation configuration at fixed emitted number m,
and Q(q) its TOTAL momentum. The initial total momentum is supported in
the compact set K. Momentum conservation requires the residual source
momentum k to obey

    k + Q(q) in K.

A radiation density-matrix element between q and q' traces over a COMMON
source momentum k. It can therefore be nonzero only if

    (K-Q(q)) intersect (K-Q(q')) is nonempty.

If K has radius delta_p, configurations with
|Q(q)-Q(q')|>2 delta_p have zero cross matrix element. The pure sector
projector of Eq16 instead retains cross elements across its emission
support. Choose nonzero emission wavepackets with separated total-momentum
supports to state this without generalized delta-normalized vectors.

Energy conservation and a finite energy window can impose additional
restrictions. They cannot restore overlap between disjoint momentum supports.
The support objection does not rely on neglecting recoil kinetic energy,
choosing a particular formula for its mass dependence, or a continuum
entropy regularization. It also survives particle symmetrization because
total momentum is permutation invariant.

## Wavepacket form and corrected entropy structure

For a normalized conditional source packet B_q and emission amplitude a(q),
write one normalized sector as

    |Psi_m> = integral dq a(q) |B_q> |q>.
    rho_m(q,q') = a(q) a(q')* <B_q'|B_q>.

Deleting the overlap replaces generally different source states with the
same state. No change of basis on radiation alone can do this: a basis
change preserves its spectrum and purity.

In the momentum-only translation model B_q(k)=F(k+Q(q)), a uniform packet
F=1_K/sqrt(Vol K) gives the exact autocorrelation

    Gamma(Q-Q') = Vol[(K-Q) intersect (K-Q')]/Vol K.

This explicit factor assumes translated copies with common amplitudes.
The full energy-dependent emission ansatz can give a more complicated
Gram kernel; we do not assert that it always factorizes into independent
energy and momentum overlaps. For independent rectangular charge packets
and charge translations it does, as the finite test below verifies.

Orthogonal source number sectors imply the exact general relations

    rho_rad = direct_sum_m p_m rho_m,
    S(rho_rad) = H(p) + sum_m p_m S(rho_m),
    Tr rho_rad^2 = sum_m p_m^2 Tr rho_m^2.

Thus particle-count entropy H(p) is a lower bound, not generally the full
radiation entropy. Equality requires pure rho_m for each occupied sector.
In the displayed Gram representation this requires conditional source
packets to be proportional almost everywhere on the emission support.

If probability ends in a single number sector, H(p)->0 but its internal
entropy need not vanish. Under a tracing prescription that still traces
out one recoiling particle, residual entanglement is not information loss:
the global state remains pure. Counting that final particle as radiation
changes the subsystem being discussed and must be stated explicitly.

## Finite exact checks

`recoil_sector_audit.py` constructs

    |P>|vac> -> sum_q a_q |P-q>|q>

on a finite input packet. Distinct P images are orthogonal. It extends
to a unitary within total-momentum sectors; it is not claimed to be the
BFSS S matrix or an autonomous black-hole emission Hamiltonian.
The joint array is explicitly partially traced and compared with the
analytic packet autocorrelation, including complex radiation amplitudes.

For equal amplitudes of momentum modes 0 and2 and a uniform L-site
initial packet, overlap=max(1-2/L,0). The radiation eigenvalues are
(1+overlap)/2 and (1-overlap)/2, while the emitted count is certain.

| L | Overlap | Radiation entropy, nats | Purity | Count entropy |
| ---: | ---: | ---: | ---: | ---: |
| 2 | 0 | 0.69314718 | 0.5 | 0 |
| 4 | 0.5 | 0.56233514 | 0.625 | 0 |
| 8 | 0.75 | 0.37677016 | 0.78125 | 0 |
| 32 | 0.9375 | 0.13906080 | 0.93945313 | 0 |

A separate finite construction retains both total energy and momentum:
initial energies20,21,22; initial momenta0,...,4; radiation transfers
(energy,momentum)=(1,0),(2,2). Its recoil overlap is (2/3)*(3/5)=0.4,
so its reduced eigenvalues are0.3,0.7, not0,1. Direct enumeration verifies
the whole initial total-energy/momentum distribution is conserved, not
just its mean. This is a discrete charge-sector control with no claim of
BFSS dispersion or transition-rate matching.

## A quantitative continuum control

For K a d-ball of radius delta_p, the normalized momentum-packet overlap
at separation r is

    Gamma_d(r)=I_[1-r^2/(4 delta_p^2)]((d+1)/2,1/2), r<=2 delta_p,
    Gamma_d(r)=0 otherwise.

Here I is the regularized incomplete beta function. Tests recover the
elementary interval and three-ball intersection formulas.

Take the momentum-only model with uniform radiation amplitude on a d-ball
of radius Lambda. Since |Gamma|<=1 and its support requires separation
at most2 delta_p,

    Tr rho_m^2 = (1/Vol(B_Lambda)^2) integral dq dq' |Gamma(q-q')|^2
               <= min[1,(2 delta_p/Lambda)^d],
    S(rho_m) >= -ln Tr rho_m^2
             >= max[0,d ln(Lambda/(2 delta_p))].

At d=9 and Lambda/delta_p=10, purity is at most5.12e-7 and entropy at
least14.48494121 nats. This is an analytic bound for the stated uniform
momentum model, NOT a numerical BFSS entropy prediction or a nine-dimensional
full-energy-ansatz calculation. The one-dimensional integral was also
checked by midpoint quadrature. The bound illustrates that omitted
within-sector information can be parametrically large, not merely a
small correction to a count curve. A narrower preparation packet makes
recoil alternatives more distinguishable, not more nearly identical.

## Prior and limits

Recoil effects in Hawking radiation are established. Flanagan2102.04930,
body through the beginning of its derivation, was read:
https://arxiv.org/html/2102.04930
It studies center-of-mass fluctuations and changes in radiation angular
structure. We are not claiming discovery of recoil-induced correlations.
The packet Gram matrix and sector-entropy decomposition are standard
quantum mechanics. Searches for corrections to2407.13336 returned its
publication and copies, not a verified response; that is not priority
clearance. No external contact or publication has been made.

Other sources checked in this gate:

- Lin2508.20970, Sec3.1 and selected4.1-4.2:
  https://arxiv.org/html/2508.20970
  Asymptotic block states and protected scattering do not by themselves
  supply an evolution of public records through finite-time separation.
- Plefka/Waldron hep-th/9710104, Sec1-1.1 and beginning2:
  https://arxiv.org/html/hep-th/9710104
  Their transverse superoscillator basis depends on the relative coordinate;
  the displayed product is explicitly not a direct dynamical product.
  This is relevant prior, not a newly derived finite-time record channel.

## Program consequence

The count curve cannot be used as evidence that a gravity-related boundary
has disposed of all quantum content except a few public labels. It has
omitted a specified quantum correlation. Nor does recoil entanglement alone
establish redundant accessible records, emergent locality, or a horizon.
In a classical-record comparison one must specify source alternatives,
independently readable fragments and their channels, not just S(rho_rad).

Eight new recoil tests and twelve preceding kernel tests pass together:
20 tests in0.131s. No broad suite rerun. No large simulator was added.
This is a reproducible correction candidate and a useful admission failure,
not a common-origin success. Do not spend the next turn merely fitting
modified count curves. The missing physical task remains joint selection
of accessible subalgebras and propagation organization in unitary dynamics;
the prior target-space and record-export controls must not be repackaged.
