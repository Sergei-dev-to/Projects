# G1: nonlinear quantum fluid, readable harmonics, and moving propagation

Date: 2026-09-06. Status: reproducible model-specific result; priority
unestablished. Frequency readouts are NOT yet independent spatial records.

## What was actually tested

The conserved-momentum cubic Hamiltonian in CHIRAL_FLUID_CANDIDATE.md was
implemented without a prescribed pump. Two independent representations
agree: exact small bosonic Fock blocks, and finite-band chiral fermionic
Slater evolution. The latter allows coherent source amplitudes 100 and 50.
All higher bosonic modes initially have the same vacuum state. The source
depletes and the background continues evolving during record production.

Units are hbar=g=1; the removable linear term is Omega*P. This is a chiral
effective fluid on a supplied ring, not a space-free microscopic theory.
Restoring sufficiently large Omega gives positive slopes over the simulated
fermion band. It does not establish a globally stable unrestricted fluid.

The tested question is whether the SAME cubic interaction both produces
new readable harmonic signals and sets the changing acoustic response.
Neither effect was inserted as an independent background-controlled meter.

## Readout without a Gaussian output assumption

For each mode n measure Q_n=(exp(-i*phi_n)*b_n+h.c.)/sqrt(2),
phi_n=-(n-1)*pi/2, and classify with the midpoint of the two branch means.
For equal priors, means mu_A,mu_B and variances v_A,v_B, Cantelli gives

    e <= [v_A/(v_A+d^2) + v_B/(v_B+d^2)]/2,
    d = |mu_A-mu_B|/2.

This is an achievable measurement error bound, not a fitted Gaussian error
and not an exact Helstrom error. In the finite fermion model all required
moments are exact Slater bilinear identities: mu=Tr(C*q),
v=Tr(C*q*(1-C)*q)=||[C,q]||_F^2/2. The density-current distribution need
not be Gaussian even though the underlying fermion state is a Slater state.

At a_A=100, a_B=50, common time .002 (tau_A=.8, tau_B=.4):

| Mode | Aligned mean b, A | Aligned mean b, B | Error upper bound |
| --- | ---: | ---: | ---: |
| 1, source | 92.21052 | 49.00665 | .00049857 |
| 2 | 22.71292 | 6.70139 | .00378729 |
| 3 | 9.53173 | 1.58165 | .01536893 |
| 4 | 4.99121 | .46859 | .04624051 |
| 5 | 2.95342 | .15740 | .11284730 |

Exclude mode 1 from generated records. Three separately informative higher
mode readouts meet the 5% criterion. This finite example proves neither
a universal state-count threshold nor a logarithmic redundancy law.

## Same interval, same moving propagation

Differentiate the EXACT Slater evolution with respect to a small initial
real displacement in mode m=6. Compare output modes 1 through 20 with the
linearized classical characteristics x=y+tau*cos(y):

    R_nm = sqrt(m/n) * [(-i)^(n-m) J_(n-m)(n*tau)
                       +(-i)^(n+m) J_(n+m)(n*tau)].

At the SAME .002 time, the relative response errors are .002973 and
.001310 for the two branches. The relative difference of the two quantum
responses is 1.5693, normalized by the first response's Euclidean norm.
This measures a changing mode-mixing response, not a metric reconstruction.
At fixed tau=.6, increasing amplitude 20 to 60 reduces the classical-response
error from .03005 to .003391. No frozen background is used in either check.

## Coherence and numerical controls

Small exact bosonic cats preserve branch overlaps and evolve linearly.
For amplitudes 2 and 1, time .1, K=12, Pmax=26, the trace norm

    ||Tr_(n>=2) |Psi_A><Psi_B|||_1 = .92826557

falls from 1. This norm equals the root fidelity of the complementary
branch states; source-only unitaries cannot restore it. Thus some branch
information is genuinely exported, rather than merely changing the source
wavepacket shape. This is not a computed large-amplitude cat density matrix.

P is exactly conserved in the bosonic Hamiltonian. The initial coherent
Poisson tails are 3.53e-14 and 3.50e-29 in this small example. Complete
momentum-sector spectra match the fermionic partition spectrum. Independent
boson and fermion means and variances agree within 2e-10 in a smaller case.

Fermion bands B=340 and 420 give the large-case readout bounds within 3e-12.
A conservative preparation state-vector cutoff bound follows by Duhamel
at the two momentum boundaries, the Bessel bound |J_r(2s)|<=s^r/r!, and
a geometric bound on its squared tail:

    epsilon_B <= min(2, 4*a*(a^B/B!)/sqrt(1-(a/(B+1))^2)), a<B+1.

Subsequent diagonal evolution preserves this norm bound. At a=100,B=340
it is 8.21e-33 or less. This is an ANALYTIC truncation bound, not a certificate
of floating-point accuracy. Numerical boundary defects and current
commutator RMS values are of order 1e-14. Small state commutators alone do
not establish arbitrary spectral-projector compatibility or a physical
receiver tensor decomposition. Those remain access-model qualifications.

## Prior art and remaining gate

The cubic hydrodynamic Hamiltonian and its refermionization are established
in [Price and Lamacraft](https://arxiv.org/html/1509.08332), especially
Appendix A. We read that derivation. Our model is not a new Hamiltonian.

[Bettelheim and Glazman](https://arxiv.org/html/1209.1881) analyze coherent
chiral Fermi-edge waves, their classical characteristics and quantum shock
ripples. We read the main derivation. Nonlinear wave evolution and its
semiclassical limit are not new. A shock/caustic is not a gravitational horizon.

[Bettelheim, Abanov and Wiegmann](https://arxiv.org/html/cond-mat/0607453)
was initially only an abstract-level lead. G2 subsequently read sections
1-11 and the start of its derivation: it is close prior art for local
probes of the same nonlinear quantum wave. See CHIRAL_LOCAL_ACCESS.md.
Keyword searches did not identify this precise readout-and-response
calculation, which is insufficient to establish novelty.

The useful quantitative connection so far is readable generated harmonics
and a controlled changing probe response from one non-prescribed unitary
fluid. It could still amount to familiar nonlinear optics/hydrodynamics
plus standard discrimination. The next gate is physically restricted access:
distinct receivers or disjoint local observables, rejection of the initially
prepared long-wave signal, finite noise and resolution, and retained fluid
dynamics. Do not declare public classicality by merely counting Fourier modes.

Reproduce with:

    python chiral_fluid_records.py --output chiral_fluid_results.json
    python -m unittest test_chiral_fluid_records -v

G2's restricted spatial test did not inherit the three good spectral error
bounds. It is not a no-go, but prevents calling those modes three localized
public records. The fluid branch is paused as a diagnostic, not a novel
mechanism, pending a genuinely new physical dependency.

No GR dynamics, emergent locality, universal G, Planck scale, true horizon,
or established original common-origin mechanism has been obtained.
