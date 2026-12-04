# A fast oscillator is not a fast information channel

2026-09-06. Status: verified unitary fast-sector calculation. Its use as a
test of a matrix-emergence timescale assumption is potentially useful; no
priority claim or full thermalization result is established.

## Physical test

The working program needs records that reach independently readable degrees
of freedom, not only distinguishability in a conditional vacuum. Before adding
an external receiver interaction, test the intrinsic quartic interaction of
the fast matrix sector. Does its communication time become short just because
the oscillator gap becomes large?

The parent setting has SU(2) color, a diagonal background of separation r in
one target direction, and two transverse target directions. Keep the four real
transverse off-diagonal coordinates q_11,q_12,q_21,q_22. Their conditional
Hamiltonian is

    H = (p^2 + omega^2 q^2)/2 + (g^2/2)(q_11 q_22 - q_12 q_21)^2,
    omega = g*r.

Only the residual color SO(2) singlet sector is retained. Its Gauss generator
rotates both target doublets together. This is a frozen-background fast fiber,
not a simulation of all nine BFSS matrices, longitudinal slow motion, or the
full gauge-reduced slow Hamiltonian. In particular, the target components
below are not spatially separated D-brane observers.

Acceptance gates: the hypothesis concerns an intrinsic communication rate;
the parent separation is dynamical but is held fixed in this rate test; the
receiver observable is the residual-gauge-invariant occupation of the second
target doublet; the coupling is the parent quartic interaction; the closest
matrix-timescale proposal is audited below; setting the quartic term to zero
must eliminate communication despite arbitrarily rapid free oscillations.

## Calculation

With Q=sqrt(omega)*q, write

    H = omega*(N+2) + lambda*V,
    V = (Q_11 Q_22 - Q_12 Q_21)^2,
    lambda = g^2/(2 omega^2) = 1/(2r^2),
    epsilon = lambda/omega = 1/(2g r^3).

The leading resonant Hamiltonian is block diagonal in N. The two normalized
singlets |A>=(|2000>+|0200>)/sqrt(2) and
|B>=(|0020>+|0002>)/sqrt(2) form an invariant resonant subspace with

    V_res = [[3/2, 1/2], [1/2, 3/2]].

Prepare a classical input bit as vacuum versus |A>. The second doublet begins
in its vacuum in both cases. Measure its total occupation, which commutes
with the residual Gauss constraint. For equal input probabilities, the
resonant receiver's error is exactly

    error(t) = (1/2) cos^2[t/(4r^2)].

Complete transfer first occurs at t=2*pi*r^2. The information returns later:
this is coherent transfer, not irreversible thermalization or redundancy.
At fixed scaled time u=t/(2r^2), the full quartic evolution approaches this
curve as g*r^3 grows. At t=1/omega, the receiver's advantage over guessing
instead vanishes. A period can be defined with an additional 2*pi factor;
that convention does not alter the separation of scales.

The dimensionless oscillator occupation of the prepared states is fixed in
this comparison. Their physical energy grows with omega. This is not a
fixed-temperature high-occupation limit or a theorem for all matrix states.

## Verification

The implementation uses a total-occupation cutoff, retains extra intermediate
shells when building the quartic polynomial, and projects exactly onto zero
Gauss charge within each occupation shell. At cutoff 8 the singlet space has
55 states. Comparisons with cutoff 10 check truncation independently of the
resonant approximation.

| r, g=1 | Error at 1/omega | Error at 2*pi*r^2 | Maximum cutoff-8/10 difference over sampled times |
|---|---:|---:|---:|
| 2 | 0.495208 | 0.043473 | 2.83e-4 |
| 4 | 0.499899 | 0.001128 | 3.52e-7 |
| 8 | 0.499998 | 1.89e-5 | 2.53e-9 |
| 16 | 0.499999974 | 2.97e-7 | 1.02e-11 |

Eight tests check Gauss invariance of the Hamiltonian and receiver, singlet
normalization, the exact two-state matrix, analytic transfer, no-interaction
control, cutoff convergence, and separation/coupling scaling.

    python -m unittest test_matrix_fast_transfer -v
    python matrix_fast_transfer.py --output matrix_fast_transfer_results.json

## Literature context and consequence

[Sahakian, arXiv:2507.21996](https://arxiv.org/html/2507.21996) proposes a
connection between matrix timescale separation, measurement, and entropic
gravity. Equations 74-76 identify an oscillator scale with scrambling in a
proposed estimate. The [2026 follow-up](https://arxiv.org/html/2604.00193v1)
uses thermal spectral data in discussing fast scrambling, rather than
computing real-time information spreading. See MATRIX_ENTROPIC_AUDIT.md.

Our calculation demonstrates that the inference from a large oscillator gap
to fast communication is insufficient in a specific sector of the same type
of matrix interaction. It does not exclude faster spreading at high occupation,
large N, or with additional soft modes. Nor does transfer of one prepared bit
prove a scrambling time. The usual weak-interaction/resonant explanation is
established physics; its application here needs further priority auditing.

For the scale tau_D~r^2 used in those papers, intrinsic fixed-occupation transfer
is not parametrically faster than tau_D as r increases. A defensible common
mechanism needs at least three separately checked times: fast oscillation,
record transport/equilibration, and evolution of the proposed geometry.

## Next nontrivial test: release the background

The bosonic vacuum energy itself confines the diagonal coordinates, a known
problem emphasized in [Hampapura/Harper/Lawrence](https://arxiv.org/html/2012.15683).
For the N=2 occupation shell here, leading BO energy is 4*g*r. A radial
coordinate of mass M initially at rest therefore follows, to leading order,

    r(t) = r0 - 2*g*t^2/M.

Before it contracts to c*r0, resonant pair-transfer amplitude has angle

    theta = integral_0^tc dt / [4*r(t)^2],
    tc = sqrt[(1-c)*M*r0/(2*g)].

Consequently the resonant transfer probability is of order M/(g*r0^3), not
order one, for a fixed fractional contraction and large initial separation.
This is a provisional BO scaling argument, not a verified full prediction.
Nonadiabatic squeezing also produces excitations and must be included: its
probability can be of the same order. The next calculation should integrate
the moving-basis quantum dynamics, compare with a no-quartic control along
the same trajectory, and distinguish transfer within N=2 from leakage out
of that shell. Do not report the provisional coefficient as a full result.
