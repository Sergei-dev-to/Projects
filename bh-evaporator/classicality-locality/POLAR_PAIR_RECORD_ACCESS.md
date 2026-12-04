# Paired excitations: source decoherence is not a public record

Status: checked access diagnostic, not an original common-emergence result.
Important update: the ideal one-partner algebra below is a QUASIPARTICLE
algebra. A physical particle receiver need not be restricted to it. The
fixed-number control below invalidates a general material-receiver reading
of its error bound, without invalidating the bound on that specified algebra.
Companion files: `polar_pair_records.py`, `test_polar_pair_records.py`,
`POLAR_WEYL_RESPONSE_GATE.md`.

## Question and supplied structure

The previous response calculation weighted transitions induced by the same
pairing parameter that sets an effective quasiparticle tetrad. It did not
calculate records of that parameter. Here the two source labels produce
b(1 +/- epsilon), with b positive and 0 < epsilon < 1. They change the
magnitude of the effective transverse speed, not just chirality.

The BdG Hamiltonian, laboratory locality, initial condensate, source pointer
basis and prescribed pulse are supplied. Neither the quantum dynamics of the
collective pairing field nor gravitational backreaction is derived. A mode
partition into partners is not yet a spatial receiver partition.

Hypothesis tested: does source decoherence from paired excitations imply
comparable distinguishability at a receiver fed only one partner? No.
Control: can allowing both partners undo the separation? Yes, already with
arbitrarily small fixed coherent capture of the other channel.

## Exact quench

Use h_b(p) = xi_p tau_z + c p_x tau_x + b p_y tau_y, with
xi_p = (p^2-p_F^2)/(2m), and vertex V = b p_y tau_y. In a single
paired sector, start in the negative-energy eigenstate of h0 = h_b and
evolve with h_s = h0 + s epsilon V for duration T, then remove the pulse.
The two conditional states in the initial eigenbasis are

    |psi_s> = a_s |00>_RL + c_s |11>_RL,       s = -1,+1.

Writing the initial eigenvalues as +/- E, define

    alpha = |V_eg|^2,     beta = (V_ee - V_gg)/2,
    F(E) = sin^2(ET)/E^2,
    A = alpha F(E),       B = alpha beta F'(E),
    F'(E) = T sin(2ET)/E^2 - 2 sin^2(ET)/E^3.

For traceless V = v dot tau, the exact pair probability is

    P_s = epsilon^2 alpha sin^2(E_s T)/E_s^2,
    E_s^2 = E^2 + 2 s epsilon E beta + epsilon^2 |v|^2,
    P_s = A epsilon^2 + s B epsilon^3 + O(epsilon^4).

The global branch overlap instead gives

    gamma_all = -ln |<psi_-|psi_+>| = 2 A epsilon^2 + O(epsilon^4).

Tracing out L removes the vacuum/pair coherence exactly:

    rho_R,s = diag(1-P_s, P_s).

Its root fidelity C_R and associated exponent obey, generically for A > 0,

    C_R = sqrt(P_- P_+) + sqrt((1-P_-)(1-P_+)),
    gamma_R = -ln C_R = B^2/(2A) epsilon^4 + O(epsilon^6).

Special zeros of A or B require their own expansion. This is a root-fidelity
exponent, not a computed mutual information or a redundancy measure.

For N independent copies, visibility is exp(-N gamma_all), while the entire
R stream has root fidelity exp(-N gamma_R). With equal source priors, any
receiver supplied only that stream has optimal error bounded below by

    P_error >= [1 - sqrt(1 - exp(-2 N gamma_R))]/2.

For these diagonal states, the bound follows directly from Cauchy-Schwarz:
TV = (1/2) sum |sqrt(p)-sqrt(q)|(sqrt(p)+sqrt(q)) <= sqrt(1-C^2).
Root fidelity multiplies across copies and further receiver processing
cannot improve discrimination. Consequently the formal window

    epsilon^-2 << N << epsilon^-4

allows nearly complete source decoherence but nearly unreadable one-partner
streams. N counts independent copies, not a physical volume or a universal
number of microscopic states. No Planck scale is inferred.

## Checked number and quasiparticle coupling

Take h0=(tau_y+tau_z)/sqrt(2), V=tau_y/sqrt(2), T=1. Then

    A = 0.1770183545683927,
    B = -0.06335617621518254,
    gamma_all/epsilon^2 -> 0.3540367091367854,
    gamma_R/epsilon^4   -> 0.011337821646789776.

At epsilon=.01 and N=1,000,000, direct matrix exponentials give

    visibility = 4.2144424119286564e-16,
    any one-partner receiver: P_error >= .4924711810292825.

This block embeds in the earlier full band at b=.005, E=.005, p_x=0,
p_y=1/sqrt(2), p_z=sqrt(100-p_y^2+2E/sqrt(2)), m=1, p_F=10.
The physical duration is 200; the alternatives are b=.00495 and .00505.
This is one mode, not a new integrated spectrum or a localized pulse.

A three-mode Jordan-Wigner calculation checks an initially empty dot
coupled by d^dagger c_R + c_R^dagger d. After tunneling angle theta,
its occupation is sin^2(theta) P_s. The interaction is parity even, but
R here denotes a QUASIPARTICLE operator. Calling this a material coupling
without identifying it with the physical detector was too strong. Spatial
contact, spectral matching and the particle/quasiparticle map were not
implemented in that test.

## Fragility under joint capture

Allow a single receiver to retain R and L through independent vacuum loss
channels with fixed probabilities r and l. These channels admit unitary
dilations with empty ancillary modes; the loss is restricted access, not
fundamental nonunitarity. In receiver basis 00,01,10,11 the density matrix is

    rho_00,00 = |a|^2 + (1-r)(1-l) P,
    rho_01,01 = (1-r)l P,
    rho_10,10 = r(1-l) P,
    rho_11,11 = rl P,
    rho_00,11 = sqrt(rl) a c*, with its Hermitian conjugate.

The root fidelity is the sum of the even-block fidelity and two scalar odd
blocks. For positive 2x2 blocks X,Y, its even contribution is
sqrt(tr(XY)+2 sqrt(det X det Y)). Here det X = rl(1-r)(1-l)P_-^2,
and similarly for Y. Expansion yields

    -ln C_capture = 2 A r l epsilon^2 + O(epsilon^4).

Every fixed r*l > 0 restores a quadratic distinguishability exponent.
The readout must retain vacuum/pair phase information. Its observable is
parity even, so fermion parity alone does not forbid it; implementability
with particle-number conservation, a condensate reference and a bounded
material receiver is still a separate question. Number detection alone
does not implement the optimal measurement.

In the numerical example, r=1, l=.1 gives N gamma_capture=3.54033006.
The standard fidelity bound permits an optimal joint-receiver error no
larger than exp(-3.54033006)/2 = .0145019. This is an existence bound for
unrestricted measurements on retained modes, not a demonstrated apparatus.

There are two distinct scaling conditions. To remain effectively blind
at N copies requires N*r*l*epsilon^2 << 1. To preserve the quartic
scaling of the ideal one-partner case as epsilon tends to zero requires
r*l of order epsilon^2 or smaller (or an exact access restriction).
For N=epsilon^-3, blindness requires r*l << epsilon. A small fixed
leakage is not enough in that joint limit.

## Literature and decision

The fidelity/error inequalities are established results, not a contribution
of this project: [Fuchs and van de Graaf](https://arxiv.org/html/quant-ph/9712042).
The diagonal bound above is independently derived; the general inequalities
also give the joint-receiver upper bound. Pair-phase hiding and lossy quantum
metrology are established subjects. No priority clearance is claimed for
these applications of two-level quench algebra.

[Schneeweiss et al.](https://arxiv.org/html/2608.11319), sections II-III,
explicitly distinguish particle-based and site-based environmental access
in a unitary hopping model. Their sites and impurity pointer states are
supplied. Their number-conserving site-sector decomposition cannot simply
be substituted for a BdG quasiparticle pair partition. We have not adopted
their broader priority or particle-statistics claims without independent
verification.

Nine focused tests cover exact populations, asymptotic orders, band
embedding, receiver discrimination, tunneling, phase-blind/no-pulse controls,
capture density positivity, independent fidelity evaluation and parity.
Full-suite verification: 557 tests pass in 41.327 s.

Decision: transition counts, response weights and arrival speeds cannot
establish records of opposite geometric perturbations. Conversely, the
one-partner quartic obstruction is not a universal classicality horizon.
A spatial claim now needs an actual finite-source pair kernel and receiver
algebra, including joint capture and phase references. A homogeneous speed
sweep would not answer it. This diagnostic does not yet justify a larger
analogue-gravity simulation; collective-field dynamics remain the central
missing dependency for the original aspiration.

## Completed interpretation control

[Lin and Leggett, sections 3.2-3.3](https://link.springer.com/article/10.1007/s44214-022-00006-w)
describe number-conserving quasiparticles by supplementing the hole term
with a pair-creation operator. They warn against mixing fixed-number states
with unmodified broken-symmetry quasiparticle operators. This is existing
formalism, not a proposed new mechanism. Read through Eq. (57) and Appendix A;
the latter explains the interference lost by a hybrid fixed-number-state,
broken-symmetry-operator treatment. We have not independently reproduced
their finite-temperature scattering formula. Their Majorana-braiding
conjectures are not being adopted. The linked 2023 correction adds funding
information, without modifying this calculation.

An independent exact check now settles the necessary interpretation issue.
In the physical ordered pair basis (occupied, empty), let
h0=xi tau_z+Delta tau_y and V=Delta tau_y, E=sqrt(xi^2+Delta^2).
The physical occupation of either partner is n=(1+tau_z)/2. This is not
the occupation of one energy-diagonal quasiparticle mode. If U diagonalizes
h0, the physical paired state is U|psi_s>; its n probability is

    n_s = n0 + s epsilon k + O(epsilon^2),
    n0 = (1-xi/E)/2,
    k = xi Delta^2 sin^2(ET)/E^3.

Consequently, for 0<n0<1 and k nonzero, the root-fidelity exponent of
the physical one-mode reduced states is

    gamma_particle = k^2/[2 n0(1-n0)] epsilon^2 + O(epsilon^4).

The basis change does not alter the global branch overlap, but it changes
which subsystem has been traced. A physical number observable contains
vacuum/pair off-diagonal matrix elements in the quasiparticle basis.
This is not a data-processing violation: the physical particle algebra
is not contained in the ideal single-quasiparticle-partner algebra.

At the earlier parameters, the physical occupation probabilities are
.14395939 and .14896598. For one million independent copies the exponent
is 25.06556534, and number measurements followed by classical likelihood
testing have error bounded above by 6.5033e-12. No collective quantum
measurement across copies is required for these diagonal marginals.

To check that this is not an artifact of indefinite physical particle
number, use four physical fermion modes R,L,A,B and an empty dot d. Set

    Q = c_R^dagger c_L^dagger c_B c_A,
    H_s = (xi/2)(n_R+n_L-n_A-n_B)
          + i Delta(1+s epsilon)(Q^dagger-Q).

In the invariant two-particle subspace spanned by |1100>,|0011>, H_s is
exactly h0+s epsilon V above. Prepare its initial ground state; A,B are
a finite one-pair reservoir, not a classical phase reference. The source
perturbation commutes with total particle number. Afterwards couple only
R to the empty dot with d^dagger c_R+c_R^dagger d. This interaction also
conserves total particle number, and its final occupation is

    n_d,s = sin^2(theta) n_s.

An independent 32-dimensional five-mode Jordan-Wigner calculation checks
the invariant block, both commutators, exact conditional time evolutions,
fixed total particle number of two, and dot probabilities. At theta=.7,
the dot probabilities in the million-copy example give exponent 9.45364
and a number-readout error upper bound 3.9202e-5. The reservoir need not
be measured by this detector.

This finite model is an exact realization of the quench block, NOT a
number-conserving derivation of the full polar/Weyl band or a spatial
detector construction. Its initial entangled ground state, source control
and switching protocol remain supplied. Twelve focused tests now pass.

Decision: close the claimed need for an additional classical phase
reference as a general obstruction; the fixed-number example defeats it.
Do not extend the ideal quasiparticle bound to material receivers. The
remaining spatial problem requires actual physical-field detector
couplings, but solving it on a prescribed condensate would still be an
operational analogue benchmark, not the requested common emergence.
The next common-mechanism gate must involve the dynamics generating the
pairing order itself, instead of adding another receiver to fixed b.
