# Audit of the nearest matrix measurement/gravity proposal

2026-09-06. This is a technical assessment of specific derivations, not a
claim to have refuted matrix gravity, entropic gravity in general, or the
possibility of unitary classicality/spacetime co-emergence.

Primary texts inspected:

- V. Sahakian, [Why Emergence of Gravity in Matrix Theories is Entropic](https://arxiv.org/html/2507.21996),
  published as [PRD 112, 126023 (2025)](https://doi.org/10.1103/1d5g-2c3n).
- K. Aldam-Tajima and V. Sahakian,
  [On Entropic Gravity from BFSS Matrix Theory, arXiv:2604.00193v1](https://arxiv.org/html/2604.00193v1).

The 2026 paper posits a coherent-state measurement of the diagonal sector,
thermalizes the off-diagonal sector, and interprets an entropy-force fit as
gravity with a horizon. These ingredients are close to our aspiration, but
they do not provide its missing unitary derivation. The checks below explain
why we should not treat those conclusions as an established starting point.

## 1. The displayed state is a product, not an entangled record state

For the density matrix displayed in 2026 equation 7,

    rho = |alpha><alpha| tensor R_alpha,

at fixed alpha, the slow reduced state is rank one and satisfies Tr(rho_D^2)=1.
Overcompleteness of coherent states cannot change that. The slow-fast mutual
information is zero. Thermal entropy of R_alpha is not entanglement between
these two factors. One could introduce a distribution over alpha or a
purification, but that is additional state structure and must be specified.

In particular, no public record of alternative source branches is established
by a single conditional product state. This issue is independent of whether
its conditional Hamiltonian is useful for other computations.

## 2. Canonical mechanical force is not generally T times entropy gradient

For a canonical fast state at fixed temperature, define A=-T log Z and
U=Tr(rho H). Differentiating gives the exact identities

    F_mech = -<partial_r H> = -partial_r A,
    F_mech = T partial_r S - partial_r U.

The last term cannot in general be dropped. Conservation of total energy
along a trajectory does not imply partial_r U=0 at fixed temperature and
fixed slow momentum. Along a trajectory the slow kinetic energy can change;
at fixed temperature a bath can exchange heat. These are distinct protocols.
The 2025 argument leading through equations 57-60 requires this distinction.
The 2026 numerical quantity in equation 59 is explicitly T partial_r S.

An elementary limit is decisive: if a nondegenerate ground state has
r-dependent energy E0(r), then as T tends to zero, T partial_r S tends to
zero, whereas F_mech tends to -E0'(r), which need not vanish.

The independently implemented transverse matrix sector illustrates this at
r=4, g=1, T=0.1:

    F_mech = -1.99231756,
    T partial_r S = -8.08e-33.

At T=2 the values are -2.13588494 and -0.58190880; their difference is exactly
the internal-energy derivative. Finite differences of free energy and entropy
independently verify the formulas. These numbers are NOT a reproduction of
the six-mode Hamiltonian in the numerical paper.

A further invariant check: adding c(r) times the identity to H changes
F_mech by -c'(r) but leaves every Gibbs probability and S unchanged. Any
physical cancellation, including a supersymmetric one, has to be derived
from the model rather than inferred from the entropy alone.

## 3. A force minimum is not the horizon in the comparison formula

The 2026 equations 21 and 24 compare a fitted function with the form

    f(x,T) = c0 - c2*T^2/x^2 + c3*T^3/x^3.

After subtracting c0 as done in the comparison, elementary differentiation
gives

    x_zero = (c3/c2)*T,
    x_min = (3*c3/(2*c2))*T = (3/2)*x_zero.

In the paper's Schwarzschild-coordinate comparison,

    F(r) = -GM^2/r^2 + 2G^2M^3/r^3,

the zero is at 2GM but the minimum is at 3GM. Calling the minimum the horizon
does not follow from that very force law. A constant coordinate rescaling
preserves the ratio 3/2 and does not repair the discrepancy.

Using the supplied c2=10.56 and c3=14.2, the fitted minimum automatically has
slope 2.01705 versus temperature. The reported minimum slope 1.8 +/- 0.5 is
consistent with this algebraic prediction. The ratio c2*a/c3 would be exactly
1.5 if a came from the fitted minimum; the reported 1.4 +/- 0.4 is therefore
not an independent check that this minimum is a horizon, where their mapping
requires the ratio to be 1. No causal-response calculation is supplied by
this fit alone. This observation does not determine the correct spacetime
interpretation of the original matrix system.

## 4. Fast oscillation and fast scrambling must be checked separately

MATRIX_FAST_TRANSFER.md computes an actual unitary communication process.
At fixed oscillator occupation, its time is proportional to r^2 even though
the oscillator time is proportional to 1/(g*r). Equilibrium entropy curves
alone do not measure a scrambling time. Additional soft modes, temperature,
and matrix size may change the dynamics, so the transverse-sector result
must not be presented as a general no-go theorem.

## Assessment and next action

These are independently derived consistency checks, not proof of publication
priority. No earlier critique establishing these particular points has yet
been located, and the search has not been exhaustive. Before any external
claim, audit the latest versions, possible clarifications, and the numerical
Hamiltonian directly. Do not contact authors or publish this without approval.

The useful positive research question is now more concrete: can the same
matrix interaction support a time window in which geometry remains stable,
records become independently readable, and an actual response develops the
claimed causal structure? The timescale calculation begins to test the first
two; neither a thermal entropy nor a force minimum substitutes for the third.

An optional later reproduction could use a charge-adapted circular-oscillator
basis and variationally adapted soft-mode frequencies to avoid confusing a
poor oscillator basis with a physical transition. Do not start that larger
calculation until the moving-background test is completed.

## Reproduction

    python -m unittest test_matrix_thermal_audit -v
    python matrix_thermal_audit.py --output matrix_thermal_audit_results.json

Five tests check both thermodynamic derivatives, energy-shift sensitivity,
the zero-temperature limit, numerical minimization of the fit, and cutoff
convergence. All paper-specific fit calculations use the coefficients printed
in its text; no numerical dataset or author code has been obtained.
