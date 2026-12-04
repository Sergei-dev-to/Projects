# Dynamical source: exact record-export control

Status: checked control; Gaussian-valley mechanism branch retired.

The leading effective pulse is H=p^2/(2M)+(kappa/T) r N, where
N=sum_j n_j and R meters start in |+> states. The source starts in a
minimum-uncertainty Gaussian with Var(r)=sigma^2, zero position-momentum
covariance, and equal covariance under the two source hypotheses.
This assumes the fast sector has already been eliminated. It does not
justify arbitrarily short pulses in the original valley model.

## Exact result

In the interaction picture of source free motion,

    U_I = exp[-i N (kappa r + beta p) + i gamma N^2],
    beta = kappa T/(2M),   gamma = kappa^2 T/(12M).

The Magnus series terminates because the relevant commutator is central
within each N sector. Writing n_a for a meter bit string's Hamming weight,

    rho_ab = 2^-R exp[-i(n_a-n_b) mu -(n_a-n_b)^2 v/2
                      +i gamma(n_a^2-n_b^2)],
    mu = kappa <r> + beta <p>,
    v = kappa^2 sigma^2 + beta^2/(4 sigma^2).

For equal priors and initial source means separated by Delta r, each
individual meter's optimal error is

    P_error = [1 - exp(-v/2) |cos(gamma)|^(R-1)
                   |sin(kappa Delta r/2)|]/2.

This resolves the initial free quadrature r+T p/(2M), not the final source
position. At fixed T the uncorrelated Gaussian minimizing v has
sigma^2=T/(4M), giving v_min=kappa^2 T/(2M). This is not a universal limit:
correlated preparations and other pulse shapes are outside the optimization.

The source receives mean impulse -kappa R/2 and extra momentum variance
kappa^2 R/4. Its mean displacement is -kappa R T/(4M). These are physical
disturbances omitted by a clamped-source treatment.

## What changes with multiple records

Source motion induces a collective N^2 phase. It can remove single-meter
readability while leaving joint meter distinguishability intact. At
gamma=pi/2 and R>1 each single meter has zero distinguishing power. A
collective inverse twisting operation restores the lost local visibility,
but that is not independent fragment access.

The distinction between global information and accessible records matters.
The mechanism, however, is standard: source-mediated interactions and
collective twisting. Relevant prior work includes
[Kitagawa and Ueda, squeezed spin states](https://ir.library.osaka-u.ac.jp/repo/ouka/all/77656/PhysRevA_47_06_005138.pdf)
and [Barrera et al., moving Born-Oppenheimer approximation](https://arxiv.org/html/2502.17557v1).
The original clamped export also overlaps protective measurement, as
documented in VALLEY_RECORD_EXPORT.md. No mechanism novelty is claimed.

## Verification and decision

`test_dynamical_record_export.py` checks the analytic density matrix against
direct source-plus-meter unitary evolution in an oscillator basis, the
one-meter Helstrom error, collective recovery, width optimization, and recoil.

These results do not select spatial relations or explain gravitational
dynamics. They meet the stopping condition recorded under Next A11 in
RESEARCH_PROGRAM.md. Retire this Gaussian-valley branch as a candidate new
common mechanism. Preserve the calculations as controls, not as progress
that satisfies the original aspiration.
