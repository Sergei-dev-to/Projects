# G1 candidate: a quantum wave, its harmonics, and its propagation kernel

Date: 2026-09-06. Status: initial specification, now tested in G1.
Read CHIRAL_FLUID_RESULTS.md for results and remaining qualifications.
The original specification below is retained to separate proposed tests
from their outcomes. Do not restart a thermal pair sweep.

## Primary identification

Price and Lamacraft, [1509.08332](https://arxiv.org/html/1509.08332), sections
I.A-I.C and Appendix A, derive the nonlinear chiral phonon Hamiltonian and
its free-fermion representation. In one dimension the linear-dispersion
three-phonon resonances cannot be treated as ordinary weak decay channels.
Quadratic fermionic band curvature provides an alternative unitary treatment.
This mapping, nonlinear hydrodynamics, and harmonic production are established
physics. They are not our novelty claim. Their appendix also shows that a
physical finite-fermion realization has measure/state-space conditions that
must be checked before identifying it with unlimited independent bosons.

The Giovanazzi papers physics/0411064 and cond-mat/0604541 were opened but
their full scattering derivations have not yet been read. Their stated
fixed-barrier analogue-Hawking result is prior art, not this candidate.

## Hypothesis worth testing

Can an initially quantum superposition of two amplitudes of ONE long fluid
mode generate several readable, initially absent records in higher modes,
while its self-consistent mean profile also determines short-wave acoustic
propagation? Here both effects must follow from one cubic interaction.

This tests a limited common-mechanism analogue. The laboratory line/ring,
microscopic locality and base sound speed remain inputs. It does not derive
GR, gravitational horizons or the existence of locality from quantum theory.
An acoustic characteristic crossing/gradient catastrophe is not a horizon.

## Fully unitary mode model to check first

Let n=1,...,K be right-moving modes on a ring. In units hbar=1 define

    P = sum_n n*b_n^dagger*b_n,
    H = Omega*P + g*sum_(r,s>=1; r+s<=K) sqrt(r*s*(r+s))
        * (b_(r+s)^dagger*b_r*b_s + b_r^dagger*b_s^dagger*b_(r+s)).

The r,s sum is ORDERED. Total P is conserved. A cutoff P<=Pmax yields a
finite, Hermitian, exactly unitary model without a fixed pump. The cutoff
must be converged, not treated as a physical classicality threshold. This
regulated effective Hamiltonian does not by itself prove stability of an
unrestricted microscopic fluid; its fermionic/physical embedding is a
separate gate.

Initial branch states:

    |A> = |a>_1 tensor vacuum_(n>=2),
    |B> = |r*a>_1 tensor vacuum_(n>=2), 0<r<1.

Also evolve the normalized cat |A>+|B>. Distinct AMPLITUDES, rather than
opposite signs alone, avoid relying solely on a translated copy of the same
profile. Mode 1 is the source; n>=2 are initially branch-independent by
construction. Their physical algebra after a fermionic mapping still needs
verification. Spatial density readings that already contain the prepared
long-mode signal do not count as production of fresh records.

Candidate observables: exact reduced states of several higher modes and
an explicitly specified readout; source-mode interference after those modes
are discarded; conserved P; generated second harmonic and source depletion;
the linearized propagation operator of the evolving mean density.

## Analytic benchmark, not a quantum record result

The classical Hamiltonian equations give, initially,

    beta_1 = a - 2*g^2*a^3*t^2 + ...,
    beta_2 = -i*sqrt(2)*g*a^2*t + ...,
    beta_3 = -2*sqrt(3)*g^2*a^3*t^2 + ....

Thus the second harmonic and source feedback occur at the same order that
the prescribed-pump treatment would discard. At common physical t, put
tau=4*g*a*t. Before the nondispersive classical gradient catastrophe tau=1,
the sinusoidal-wave/Burgers benchmark has

    beta_n(a,t) = a*(-i)^(n-1) * 2*J_n(n*tau)/(n^(3/2)*tau).

The lower branch uses a -> r*a AND tau -> r*tau. At tau=0 the expression
is understood by its limit. Linearizing the same classical conservation
law around this evolving wave gives the state-dependent characteristic
velocity. No independent meter coupling is introduced.

For fixed 0<tau<1, standard Bessel asymptotics give

    |beta_n| proportional to a*n^-2*exp[-n*f(tau)],
    f(tau) = acosh(1/tau)-sqrt(1-tau^2).

If the relevant output modes retained bounded quadrature noise uniformly,
this WOULD suggest readable mode indices up to approximately

    n_max = log(a)/f(tau) - 2*log(log(a))/f(tau) + O(1).

That is a conjectural record scaling, not a proven redundancy result. A
coherent mean does not establish a coherent reduced state. A fixed-n
semiclassical limit is insufficient for n growing with log(a). The effect
of dispersion and nonlinear quantum fluctuations must be retained or bounded.
No threshold near tau=1 should be claimed from this pre-catastrophe formula.

## Cheap decisive controls

1. Implement conserved-P blocks, compare exact small coherent branches with
   the classical equations, and verify P-cutoff and mode-cutoff errors.
2. Compute individual higher-mode states, not just their mean occupations.
   A photon/phonon count may miss phase records; specify the measurement.
3. Verify that source interference loss is due to exported information,
   not source wavepacket distortion alone. Cat evolution must be the same
   unitary as both branches, with its initial overlap properly normalized.
4. Derive the fluctuation dynamics around the MOVING classical wave. A
   semiclassical Gaussian reference is allowable only with an error check.
5. Audit the candidate scaling against quantum shock, harmonic generation,
   and objectivity literature using the result actually obtained. Keyword
   searches have not established priority. Reject a mere relabeling of a
   classical harmonic spectrum as a quantum record census.

Only after these pass should the frequency-mode records be related to finite
physical receiver regions, or their effect on acoustic propagation be called
a tested common-mechanism result. Neither has been demonstrated yet.
