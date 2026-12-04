# Matrix vacuum records versus dynamical response

2026-09-06. Status: verified conditional-sector calculation, not an established
novel result or a derivation of spacetime/classicality co-emergence.

## Why calculate this

The previous controls supplied the record channel and geometric structure
independently. Here one interaction supplies both the conditional fast states
and their force response. The hypothesis under test is that the geometry of
record distinguishability also controls the induced slow dynamics. It need
not, even when the microscopic origin is shared.

The starting Hamiltonian is the Gaussian radial sector of two-matrix quantum
mechanics. Diagonalizing X gives relational variables x_i and complex Y links
with omega_ij = sqrt(m^2 + g^2 (x_i-x_j)^2). These frequencies follow from the
commutator interaction, not a selected nearest-neighbor graph. We use the
oscillator convention H = (p^2 + omega^2 y^2)/2 and hbar = 1 below. This differs
by overall factors from some matrix-paper conventions.

The eigenvalues remain variables in the effective Hamiltonian, but no stable
large-N configuration is solved here. Gauge-angular terms, eigenvalue measure,
and interactions beyond this conditional sector are not discarded from a
purported full solution: they are explicitly outside this calculation.

## Primary-source audit

- [Han, Hartnoll, Kruthoff (2020), supplement S4-S14](https://journals.aps.org/prl/supplemental/10.1103/PhysRevLett.125.041601/supp.pdf):
  conditional Gaussian ansatz, gauge constraints, and variational feedback.
  The triple sum has apparent 0/0 entries at equal first two indices. Its
  continuous divided-difference extension reproduces the diagonal
  conditional-state derivative cost. There is no basis here to claim a
  missing Born-Huang term. This convention should be checked if reproducing
  their finite-N upper bound; the present code does not use the triple sum.
- [Hampapura, Harper, Lawrence (2021), sections 3.2 and appendix B](https://arxiv.org/html/2012.15683):
  link-vacuum entanglement and gauge-aware target-space partitions already
  exist. The authors explicitly identify bosonic linear confinement as an
  obstacle to well-separated low-energy states. They drop the vacuum energy
  in a later estimate motivated by supersymmetric cancellation. We cannot
  do that in a bosonic dynamical model without changing its physics.
- [D'Alessio and Polkovnikov (2014)](https://arxiv.org/html/1309.6354):
  spectral expressions for induced inertia and its relation to the quantum
  metric are prior work. Neither that relationship nor emergent inertia is
  our novelty claim.
- [Le, Mironowicz, Horodecki (2020)](https://arxiv.org/abs/2006.06364):
  reference-frame dependence of objectivity is also prior work.

Targeted searches did not locate this particular comparison of radial matrix
record and response kernels. That is a lead for further audit, not evidence
of priority. All ingredients are elementary consequences of known results.

## Derivation

One complex oscillator has squared vacuum overlap

    F(omega0, omega1) = 4 omega0 omega1 / (omega0 + omega1)^2.

The Fubini-Study metric, induced inertia, and vacuum-energy curvature for a
relative separation r are respectively

    W_Q(r) = (omega'/omega)^2 / 4 = g^4 r^2 / (4 omega^4),
    W_M(r) = W_Q(r)/omega = g^4 r^2 / (4 omega^5),
    W_K(r) = omega'' = g^2 m^2 / omega^3.

QFI is 4 W_Q. W_M multiplies relative velocity squared in the induced kinetic
term, with the usual factor 1/2. W_K is only the Hessian of the fast vacuum
energy, not the total force Hessian or a spacetime curvature.

For A = partial_r H_fast, the excited-state spectral sums give

    W_Q = sum_n |A_n0|^2 / gap_n^2,
    W_M = 2 sum_n |A_n0|^2 / gap_n^3,
    K(nu) = <partial_r^2 H> - sum_n 2 gap_n |A_n0|^2/(gap_n^2 - nu^2).

Only two-quantum excitations contribute here. The exact radial response is

    K(nu) = g^2/omega - 4 omega (omega')^2/(4 omega^2 - (nu+i0)^2)
          = W_K - nu^2 W_M + O(nu^4).

Thus a shared spectral origin does not make the three quantities identical.
For configurations, each becomes a weighted Laplacian with edge weight W.
In particular -log F(x,x+dx) = dx^T L_Q dx + higher orders. This Laplacian is
on the eigenvalue configuration variables; it is NOT the spacetime Laplacian.

At large |r|, W_Q ~ 1/(4r^2), W_M ~ 1/(4g|r|^3), and
W_K ~ m^2/(g|r|^3). In the massless radial sector away from collisions,
W_K is exactly zero while W_Q and W_M remain nonzero. A linear potential
still exerts forces; zero Hessian does not mean a force-free model.

## Long-distance check, with an explicit limitation

At an evenly spaced configuration x_j = a*j, the infinite-line symbol is
L(k) = 2 sum_{n>=1} W(an)(1-cos(nk)), with dimensionless k. This configuration
is a diagnostic background, NOT a demonstrated equilibrium or emergent lattice.

For m=0:

    L_Q(k) = (pi |k|/4 - k^2/8)/a^2,           |k| <= 2 pi,
    L_M(k) = k^2[-log|k| + 3/2]/(4 g a^3) + O(k^4),
    L_K(k) = 0.

For fixed m>0 the same leading |k| and k^2 log|k| powers survive in L_Q and
L_M. L_K has a k^2 log|k| tail too. There is no common local k^2 kernel in
this sector. This does NOT establish a propagation law: bare inertia,
equilibrium forces, gauge terms, and eigenvalue pressure are still needed.

At a=g=1, m=0, k=0.01, the numerical cutoff-200000 results are
L_Q=0.00783898 and L_M=0.000152629. The exact L_Q is 0.00784148; its slower
1/cutoff convergence is recorded, not mistaken for a physical correction.

## Records and access

For k identical complex links with frequency ratio two, an ideal joint
Helstrom measurement and a squared-radius readout give respectively:

| k | Helstrom error | Radius-readout error |
|---|---:|---:|
| 1 | 0.333333 | 0.375000 |
| 4 | 0.193526 | 0.249301 |
| 16 | 0.039538 | 0.084634 |
| 64 | 0.000133 | 0.002892 |

These are conditional product-state benchmarks, not a matrix redundancy
count. A gauge-invariant link-radius observable can be written using X's
spectral projectors, Tr[P_i(X) Y P_j(X) Y], but it involves the supposed
source/reference X. It is not automatically an independently accessible
environment-only fragment. Ordinary gauge fixing cannot settle that issue.

Also, conditional vacuum dressing is reversible under adiabatic recombination.
It can make branches distinguishable while separated without establishing
durable outgoing records. No spontaneous collapse has been introduced.

## What changed in the program

The equality 'information geometry = induced dynamical geometry' fails in a
concrete common-coupling calculation. That is a mechanism-specific result,
not a general disproof of co-emergence, and its novelty is unestablished.

Do not scale up a bosonic ground-state simulation merely to rediscover this
kernel mismatch. The next gate is constructive: can an environment-only
gauge-invariant observable retain this record information? A promising
small test uses Tr(P_Y^2), rather than X-labelled link positions, in SU(2).
If it succeeds, compare accessible information with the same radial response;
if it fails, determine whether another allowed observable fixes the failure.

## Reproduction

    python -m unittest test_matrix_record_response -v
    python matrix_record_response.py --output matrix_record_response_results.json

Eleven tests independently check radial Gaussian integrals, overlap curvature,
Fock-space spectral sums, the retarded response, energy Hessians, permutation
covariance, analytic series, and an explicitly restricted readout.
