# Exact records and the failure of the low-energy cone

Date: 2026-09-07. Status: a checked operational separation in one exact
bosonization, not a common-origin result or a general locality no-go.
Code: `c1_gap_exact_moments.py`. Predecessor: `C1_GAP_RECORD_RESULT.md`.

Native audit completed: `C1_NATIVE_READOUT_RESULT.md` shows that the
preparation is not native-local even at first order. Its exterior current
changes at t=0. The results here remain algebra-specific and this pulse
route is closed as a common-origin candidate.

## Result

The predecessor's global perturbation bound is not a transition criterion.
Computing exact first and second receiver moments establishes two things:

1. Records persist when the waveform differs substantially from its local
   vacuum approximation. At A=sqrt(N), t=1.3, their means differ by about
   10.4%, while the exact joint sign-error bound decreases as1/N.
2. Both receivers acquire readable records BEFORE the low-energy continuum
   cone can reach them. At N=1048576,A=1024,t=.2, the exact joint error is
   below .001570; the continuum arrival time is at least .3.

This is no longer an inference from a loose norm bound. It uses moments
of the FULL unitary and a one-sided variance inequality, with an explicit
bound on omitted receiver modes. It does not show superluminal signaling
in a relativistic theory: this microscopic Hamiltonian is not required to
respect the low-energy effective cone. The coordinates and receivers are
still the gap-boson lattice, not an established string-target algebra.

## Exact coherent-state formulas

Use the predecessor's generator K=b.n+n^T B n/2, where

    b_i=i-i(i-1)/(2N), B_ij=min(i,j)/N.

For initial coherent amplitudes beta_i and m_i=|beta_i|^2, let
f_i=b_i+B_ii/2 and e_ij=exp(-it B_ij)-1. Then

    z_i(t)=<a_i(t)>=beta_i exp[-it f_i + sum_j m_j e_ij],
    <a_i a_j>_c=z_i z_j expm1[-it B_ij + sum_l m_l e_il e_jl],
    <a_i^dagger a_j>_c=z_i^* z_j expm1[sum_l m_l e_il^* e_jl].

These follow from the coherent state's Poisson number distribution and
the exact energy differences, NOT a mean-field factorization. An independent
three-mode Fock evolution checks all moments at three times. Stable connected
formulas avoid subtracting large squared means to obtain a small variance.

The min kernel permits O(N+K^2) evaluation for K measured modes. For i<=j,
split the l sum into l<=i, i<l<=j and l>j. Prefix sums of
m_l[exp(-itl/N)-1], its square, and its squared modulus, plus a suffix of
m_l, give every required expression. A dense all-mode calculation checks
the prefix implementation. NO dynamical mode or occupation cutoff is used.

For the actual receiver Q=sum_i c_i(a_i+a_i^dagger), c_i real,

    M=2 Re sum_i c_i z_i,
    V=sum_i c_i^2+2 Re sum_ij c_i c_j
      [<a_i a_j>_c+<a_i^dagger a_j>_c].

If only its first K modes are evaluated, its omitted part T obeys

    ||T psi(t)|| <= L=sum_(i>K)|c_i|[sqrt(m_i)+sqrt(m_i+1)].

This is uniform in time because all occupations are conserved. Consequently
M_full>=M_K-L and sd_full<=sqrt(V_K)+L. Cantelli's inequality gives

    P_wrong <= V_upper/(V_upper+M_lower^2),

when M_lower>0, with no Gaussian assumption. Parity ensures equal errors
in the two branches; reflection ensures identical receiver statistics.
The joint sign-error bound is twice this single-error bound, capped at1.
No independence of receiver noises is assumed.

## Numerical checks

`python c1_gap_exact_moments.py` reproduces these cases.
For A=sqrt(N),t=1.3,K=256:

| N | Exact mean | Local mean | Exact variance | Joint error bound |
| --- | --- | --- | --- | --- |
| 1024 | 14.32781 | 16 | .468252 | .00456153 |
| 4096 | 28.67533 | 32 | .467932 | .00113988 |
| 16384 | 57.36048 | 64 | .467853 | .000284938 |

Before the local continuum cone, t=.2,K=512:

| N | Exact mean lower | Exact sd upper | Joint error bound |
| --- | --- | --- | --- |
| 4096 | 1.68980368 | .75683821 | .3341680 |
| 16384 | 3.37648871 | .75683700 | .09567851 |
| 65536 | 6.75143367 | .75683679 | .02482099 |
| 262144 | 13.50211133 | .75683674 | .00626425 |
| 1048576 | 27.00386055 | .75683673 | .001569791 |

The omitted quadrature norm is below .000032 in these pre-cone cases.
The finite local-lattice mean is numerically below1e-8; we do not mistake
roundoff for an exactly vanishing lattice response. The corresponding
continuum local wave has zero response by domain of dependence. A nearest-
neighbor harmonic lattice itself has small tails rather than strict support.

These are analytic error inequalities evaluated in double precision, not
interval-arithmetic certifications of each decimal. Unlike the predecessor,
the present tables are fixed-time results; no interval-persistence bound
has yet been derived for this nonlinear regime.

## Why the response survives the large-N limit

Let F_i and W_i be continuum orthonormal sine coefficients of the fixed
source and receiver bumps. For A=sqrt(lambda*N),

    m_i/N -> lambda c_i, c_i=F_i^2/(2i),
    z_i/A -> i F_i/sqrt(2i) exp[-it(i+lambda d_i)],
    d_i=sum_j min(i,j)c_j.

Indeed the exact phase has an O(1) mean-field shift, whereas its dephasing
exponent is O(1/N) for fixed modes and time. Connected quadrature covariances
remain O(1); they do not vanish, but relative readout fluctuations do.
Smooth profiles control the large-mode tails.

The normalized initial response outside the source is therefore

    lim M'(0)/A = lambda sum_i (F_i W_i/i) d_i.

The free contribution sum_i F_i W_i vanishes for disjoint supports.
For the chosen profiles the interaction sum evaluates to .1076884,
with lattice refinement agreement. At N65536,lambda1, the exact normalized
slope is .1076941; the vacuum correction contributes only .000005725.
The slope also agrees with a direct small-time derivative of exact moments.

Thus the strong-pulse limit has an immediate remote response in this fixed
spatial algebra, not just a small adjustment to the vacuum signal speed.
A fully rigorous numerical enclosure of the continuum series is not yet
written; finite-N record bounds above do not rely on that extrapolation.
At any fixed sufficiently early time with nonzero limiting mean, the
Cantelli record error tends to zero as1/N. This is classical access with
a nonlocal effective equation, not a loss of classicality at the cone.

## Native fermion check

The gap amplitudes are not a smooth fermion droplet by definition. In the
native energy basis, the kth fermion counted down from the top occupies
level N-k+1+R_k. It lies above the original Fermi sea exactly when R_k>=k.
Since R_k is Poisson with mean M_k=sum_(i>=k)m_i, the expected number of
excited fermions is exactly

    E J=sum_k P(Poisson(M_k)>=k).

Both signs have the same gap probabilities, so all these diagonal native
observables are identical between branches and conserved. This does not
prove that position-space fermion observables cannot distinguish them.
The physical excitation energy with hbar=1/N is

    E DeltaH=[sum_k(M_k^2+M_k+2(N-k+1)M_k)]/(2N^2).

Full gap-state enumeration checks the count and energy formulas. For
A=sqrt(N), expected J is15.9439,19.0776,28.1610,35.7001,44.7097 as N runs
through4096,16384,65536,262144,1048576. At the largest N the excited fraction
is .0000426385 and excitation energy1.925878 in these units; the expected
highest occupied level is1.553133*N.

Every number state obeys J^2<=Q=sum_k k r_k: when J fermions are above
the sea, R_k>=J for the first J values of k. Hence E J<=sqrt(E Q).
For E Q=O(N), the excited fraction tends to zero at least as N^(-1/2).
This state family can have very classical gap-field amplitudes while
involving a sparse set of high native fermion levels. It is not evidence
that a macroscopic smooth spacetime geometry has formed.

## Prior art and interpretation

[Mandal and Mohan,2406.07629v2](https://arxiv.org/html/2406.07629v2)
already distinguish exact bosonization from low-energy Hamiltonian locality.
Their Section2 discussion and the beginning of AppendixF, read here,
relate gap occupations to fermion levels and Schur-state constructions.
The latter's gravitational interpretation involves additional specific
models; it must not be imported into this hard-box calculation merely
because the same gap combinatorics occurs.

The present contribution to our program is an exact operational comparison,
not a claim to discover nonlocality of the correction or classical coherent
states. Targeted searches did not locate this pulse/readout calculation,
but a broad citation audit is incomplete. No originality claim is licensed
by the missing search hit. An ICTS institutional research report also notes
ongoing work on the relation of the lattice bosons to Wigner variables;
that is a lead to check, not a completed dictionary we can assume.

What this rules out HERE: high-quality redundant records alone force the
same gap-lattice vacuum cone to remain the physical causal structure.
What remains open: a state-dependent, physically justified observer map
could select another local description. To advance that possibility, we
need native operator/state information, not an arbitrary refactorization.

Next: check the actual gap-to-fermion operator map for this coherent pulse.
Can native finite-resolution density/current receivers recover its sign,
and what nonlocal native preparation implements its supposedly local gap
source? The exact diagonal count above supplies a regime check, not the
answer. If the only result is known basis dependence, close this model as
a diagnostic instead of continuing parameter sweeps.

Concrete next operator and checks are specified in
`C1_NATIVE_READOUT_GATE.md`; this supersedes generic observer-map searching.
