# Fixed-charge record bounds in flat-JT scattering

2026-09-06. Classification: candidate quantitative extension of a known
S-matrix, analytically derived and numerically checked; priority unresolved.
Not an established common origin of classicality and spacetime.

## Starting point and assumptions

Use the elastic free-matter gravitational dressing in
[1305.6939, sections 2-3](https://arxiv.org/html/1305.6939) and its flat-JT
derivation in [1706.06604, section 2.1](https://arxiv.org/html/1706.06604).
For incoming, positive-mass, distinguishable particles, with all incoming
pair crossings included, the known phase is

    Phi = ell^2/2 * sum_{i<j} m_i m_j |sinh(y_i-y_j)|.

Each logical fragment has the SAME constituent masses and total energy and
momentum in both alternatives. Incoming logical fragments are uncorrelated.
Readouts act inside their equal-charge sectors. No external time/position
reference is required for that algebraic readout, but its localized physical
implementation has not been supplied. See GRAVITATIONAL_SCATTERING_RECORDS.md.

## Removing the charge-only part

The elementary identity |sinh y|=cosh y-exp(-|y|) gives, EXACTLY,

    Phi = ell^2/4 * [H_total^2 - P_total^2 - sum_i m_i^2]
          - ell^2/2 * sum_{i<j} m_i m_j exp(-|y_i-y_j|).

The first term is constant throughout the logical sector. It can make a
large boundary-referenced scattering delay without generating an internal
record in this sector. This subtraction is an equality on the specified
sector, not a declaration that physical boundary translations are gauge.

For signed alternative measures mu_A and mu_B, define

    g_AB = ell^2/2 * integral mu_A(dy) mu_B(dz) exp(-|y-z|).

The logical controlled phase is theta_AB=-g_AB. Equivalence to direct
subtraction of four sinh phases has been checked independently. The
exponential form avoids catastrophic cancellation at large boosts.

The kernel is positive definite: its Fourier transform is 2/(1+k^2).
Hence g is a positive-semidefinite Gram matrix. This is standard kernel
mathematics, not a newly derived information principle.

## Rest-mass resource bound

Let M_A=sum_{i in A}m_i, a sum of CONSTITUENT REST MASSES, not the COM
energy, ADM mass, or invariant mass of an internally excited composite.
Write mu_A=nu_A^1-nu_A^0, with both positive measures of mass M_A. Since
0<K<=1,

    0 <= g_AA <= ell^2 M_A^2,
    |theta_AB| = |g_AB| <= sqrt(g_AA g_BB) <= ell^2 M_A M_B.

For a binary source and ideal logical |+> observer, the equal-prior
conditional trace distance obeys

    D_B <= sin(min(ell^2 M_A M_B / 2, pi/2)).

Other initially product logical observers only reduce that distance by the
previously derived cosine factors. Thus a perfect record in this restricted
channel requires ell^2 M_A M_B >= pi. This is NECESSARY, not sufficient;
the bound is generally loose. Pi comes from binary phase discrimination,
not a universal dimensionless classicality constant.

This controls arbitrary rapidities: raising kinetic energy alone cannot
overcome small ell^2 M_A M_B in these fixed-charge sectors. In the
fixed-finite-particle-number massless limit, record strength tends to zero
uniformly in boosts. For example, at fixed COM energies 5 and 7 and
relative boost .4, constituent mass .003 gives D=1.50218e-6; the bound is
4.05000e-5. The gravitational boundary phase need not be small.

This does not forbid massless radiation from recording information in
ordinary gravity, across different total-charge branches, using external
clocks, with extra interactions, or in models with transverse scattering.
Nor does it imply that microscopic objects fail to gravitate.

## Restricted redundancy constraint

For observers with kinematically separated rapidity bands, g_jk=0 for
j!=k because each signed measure has vanishing exp(+/-y) moments. Bessel's
inequality then gives

    sum_j theta_Sj^2/g_jj <= g_SS.

Terms with g_jj=0 necessarily have theta_Sj=0 and are omitted. If every
observer has D_j>=d>0, then

    sum_j [2 arcsin(d)]^2/g_jj <= g_SS.

The earlier source-atom counting bound is another consequence of these
separated supports. Neither result is a universal redundancy law.

IMPORTANT LOOPHOLE: interaction phases are physically periodic. Overlapping
observers can have theta_jk=2*pi*n without crosstalk at an exactly tuned
point, although their Gram vectors are not orthogonal. Bessel's diagonal
form does NOT apply to them. Preparation bandwidth and robustness of such
resonances are a next test, not a reason to suppress the loophole.

Follow-through: SCATTERING_RESONANT_RECORDS.md constructs an overlapping
parity-shaped resonance and derives its normalizable-packet coherence.
It separates fixed-readout rotation from calibrated paired-readout loss.
These are labelled asymptotic receiver records, not spatial apparatuses.

## Numerical result and failed robustness assumption

Three observer fragments, each of three massive species, have pairwise
disjoint rapidity bands. Their source phases are (-pi,+pi,-pi); mutual
controlled phases vanish. Direct evolution of all 16 logical amplitudes
and partial traces give D=(1,1,1), agreeing with the phase formula.

The source COM energy is 5. Observer energies in that frame are
(610.502,427.351,1221.003). These are expensive prepared receivers, not
evidence for inevitable classicality on scaling an arbitrary system.

Internal wavepackets use a smooth three-body energy-shell coordinate:
p_i/m=a cos(phi+2*pi*i/3), with a solved from total COM energy. Both branch
packets retain identical charges. Coherent angular quadrature gives:

| Angular half-width | Observer 1 error | Observer 2 error | Observer 3 error |
| --- | ---: | ---: | ---: |
| .001 | .0027580 | .00039180 | .00017202 |
| .01 | .1452394 | .03764715 | .01628748 |

For width .01, 33 versus 65 nodes per branch change D by at most 4.6e-6.
The first 5-versus-9-node test failed: it was unconverged, and the assumed
D>.9 for all observers was false. The actual weaker record was retained,
not hidden by relaxing a claimed precision. Width .05 in the JSON is an
exploratory point without a convergence claim. It also illustrates that
record quality need not be monotone in bandwidth for coherent phases.

The separated-band reduction to source/one-observer density matrices is
EXACT at fixed charges and was checked against the full four-fragment
state. It is not omission of observer-observer gravity: that phase is
constant throughout their internal packet supports.

## Normalizable charge packets and an achieved POVM

The next check also gives every fragment finite COM-energy and boost
widths. The coordinates (r=E_COM/m, boost, internal angle) locally cover
the three massive particle momenta. They stay above threshold, so their
mass-shell Jacobian can be absorbed into the wavefunction. Compact packets
in all three coordinates are normalizable in the scattering Hilbert space.
Our uniform windows have tails in position space; no compact spatial
support or finite position variance is being asserted.

The readout is a two-outcome internal POVM, defined fiberwise in the
fragment's total charges, after compensating its known self-scattering
phase. The same internal-coordinate POVM is used in every charge fiber.
It therefore commutes with total energy and momentum but does NOT require
measuring either charge with infinite precision. Optimizing the average
internal density matrices yields an ACHIEVED error for this readout, not
the optimum over all possible fragment instruments.

Source charges and angles are traced from the coherent unitary state.
Observer charges are integrated because this readout is block diagonal in
them, not because an initial classical charge mixture was postulated.
The inter-observer phase depends on their charges but not on internal
coordinates, and cancels in these probabilities. The full four-fragment
calculation, with 16 quadrature states per fragment and all pair phases,
agrees with this reduction within 2e-10 in the focused test.

With angle half-width .001 and half-widths .0001 in both r and boost,
the achieved errors are

    (.00278316, .000409553, .000197853).

Changing (angle nodes, charge nodes per coordinate) from (17,3) to (33,5)
changes the three distances by less than 1.4e-6. All full observer supports
are certified separated using |y-boost|<=acosh(r-2), not merely sampled
node separation. These results close the normalization objection for an
abstract scattering POVM. They do not build a finite spacetime apparatus.

## What remains before stronger interpretation

Update from I1: SCATTERING_READOUT_AUDIT.md now proves the diagonal-memory
obstruction below, finds a nearly blind effective three-body contact reader,
and checks cancellation of the gravitational momentum signal for fully
included nondiffractive exchange readers. The good errors above remain
abstract POVM results, not demonstrated autonomous public records.

- A finite spacetime realization of the normalizable packet readout just
  constructed. In particular, include its recombination, phase reference,
  finite duration and persistent memory in physical dynamics.
- In particular, audit a potential obstruction: a fresh ancilla coupled
  only by a momentum-diagonal scattering phase sees only the carrier's
  momentum probabilities. These are identical for our two conditional
  carrier states. Purely diagonal follow-up interactions therefore cannot
  read the phase record into that ancilla. A physical noncommuting readout
  interaction must be included, not assumed to come from gravity alone.
- Priority check of the precise residual-kernel/resource bound, including
  massive multiparticle scattering literature. No matching formula in the
  targeted passages read is NOT adequate novelty clearance.
- Test whether changing the dynamics beyond an elastic free seed preserves
  a useful incremental gravitational-record bound. Seed-generated records
  must not be misattributed to gravity.

The physical connection being tested is whether the SAME gravitational
coordinate response supports internally accessible records. This is not
yet the original, stronger claim that classical records and spacetime
structure emerge together from a nongeometric substrate.

Artifacts: gravitational_scattering_records.py,
test_gravitational_scattering_records.py, gravitational_scattering_results.json.
Thirty-one focused tests pass. Final full suite: 305 tests passed in
29.362 seconds. No running verification sessions remain.
Subsequent I1 readout verification: full suite 319 tests in 30.155 seconds.
