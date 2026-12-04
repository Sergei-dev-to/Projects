# Quantum source benchmark and its failed full-theory admission

Date: 2026-09-07. Status: verified local approximation and omission diagnostic;
no original common-emergence mechanism established.

## What was calculated

`fuzzy_sphere_joint_radius.py` evolves a quantum radial wavepacket and all
nonradial physical quadratic multiplets under one time-independent Hamiltonian.
The radial mass is the native M=N^2(N^2-1)/4. Both input preparations have the
same bath vacuum, but different, nonorthogonal radial Gaussian states. There
are no prescribed classical radius histories or independent meter oscillators.
The preparation center uses the leading large-N vacuum branch; it is not
claimed to be the exact finite-N equilibrium.

For a multiplet of degeneracy d and reference frequency w0, use

    K0 |n> = (n+d/4)|n>
    K+ |n> = sqrt((n+1)(n+d/2)) |n+1>
    H_d(k) = 2*w0*K0 + (lambda_d(k)-w0^2)/(2*w0)*(K+ + K- + 2*K0).

This is the exact O(d)-invariant pair sector of the quadratic multiplet,
checked against its Cartesian Fock representation. It is not an invariant
subspace of the full matrix Hamiltonian. The source kinetic operator uses
a sixth-order finite-difference grid with finite numerical boundaries.

## Numerical result

N=3, scaled alpha=3, source centers k0*(1 +/- .06), ground-oscillator-width
packets, scaled time .15 (physical time N^(1/3)*.15). Equal-prior optimal
whole-bath discrimination errors:

| Grid points | Total pair cutoff | Radial domain / k0 | Error |
|---:|---:|---|---:|
|96|2|[.65,1.35]|.3927040192|
|96|3|[.65,1.35]|.3927053343|
|96|4|[.65,1.35]|.3927040203|
|144|4|[.65,1.35]|.3927040206|
|144|5|[.65,1.35]|.3927040061|
|177|5|[.57,1.43]|.3927039917|

The extended domain stays in the nonradial stable region. Final top-pair-sector
probability is below 7.7e-8; outer-four-grid-point probability below 1.8e-10.
Norm and input-overlap errors are below 3e-13; energy drift below 6e-12.
These are numerical diagnostics of the stated truncated Hamiltonian only.

Input-source Helstrom error is .07301831. Individual multiplet optimal errors
are .47405662 (l=1,+), .43969720 (l=2,+), .41267801 (l=2,-).
Their pair-number-only errors are .49996303, .49983256, .49991048.
Thus almost all of this modest discrimination advantage requires coherent
readout. It is not evidence for robust particle-counting records, redundancy,
or classicality. Multiplet partial traces are perturbative normal-mode-algebra
reductions, not a construction of physically localized observers.

## Native-operator omission audit

`fuzzy_sphere_initial_residual.py` uses the independently verified native
singlet chart from `FUZZY_SPHERE_QUANTUM_CHART_RESULT.md`. In its flat-measure
representation,

    H_native = -partial_a(h^ab partial_b)/(2N) + Q_mu + N*V(X).

For an initial flat Gaussian phi with log gradient g and precision P,

    (Delta H phi)/phi =
      -[(h_inverse-I):(g g^T-P) + div(h_inverse).g]/(2N)
      + Q_mu + N*[V(kL+A)-V(kL)-A.K(k).A/2].

This differential expression agrees with a direct finite-difference evaluation
of the native weighted divergence, before the flat-measure conjugation.
The potential remainder is independently checked to be cubic plus quartic.

Gaussian samples are admitted only inside the certified regular core
||F(mean)^(-1)[F(q)-F(mean)]||_2 < .5. Reported statistics are conditional
on that core. At seed7103, 1024 samples for each preparation, none were excluded;
this does not prove zero tail mass or supply a globally valid chart state.

| Component | Lower-source RMS | Upper-source RMS |
|---|---:|---:|
|Kinetic metric|.03424|.02657|
|Measure scalar|.06754|.05264|
|Nonlinear potential|1.25965|1.36118|
|Total|1.25389|1.35659|

Total centered RMS values are 1.24426 and 1.34591. Nonlinear-potential means
are .21095 +/- .03883 and .21356 +/- .04203 (Monte Carlo standard error of
the mean, not of the RMS). No full-time Duhamel bound has been evaluated.
Multiplying an initial RMS by the evolution time is not such a bound.
The omitted terms have not been shown small enough to protect the signal.

## A structural omission, not a pair-cutoff problem

Every retained pair state is even under total nonradial inversion A -> -A.
The cubic potential V3(k,A) is odd. Therefore V3 acting on the initial even
vacuum lies entirely outside the pair sector, for every pair cutoff. This
is a polynomial selection-rule statement, not a claim that the full native
kinetic operator conserves this parity.

Write V3=T_ijk A_i A_j A_k/6 and C=<A A^T>. Wick contraction gives

    <V3^2> = T_ijk T_abc C_ia C_jb C_kc / 6
             + (T_ijk C_ij) C_kc (T_abc C_ab) / 4.

T is affine in the quantum radius, so radial averaging adds its variance
times the corresponding slope-tensor contraction. This exact uncut
flat-Gaussian polynomial norm, independently checked by Gaussian quadrature,
gives ||N V3 phi|| = 1.18859401 and 1.29035977 for the two preparations.
For the polynomial Hamiltonian with this cubic term added, the initial
outside-pair probability has t^2 coefficients 1.41275573 and 1.66502834.
These are NOT full-native-H leakage coefficients: kinetic/measure terms,
global chart admissibility and a smooth localization cutoff still matter.

One must also avoid the opposite overclaim. Under the even quadratic
Hamiltonian, first-order perturbation by V3 is odd. Its interference with
the unperturbed even state vanishes for every fixed parity-even observable.
Such readout errors start at second order in the cubic coupling, even though
the state-vector correction starts at first order. This does not establish
a finite-time bound, and does not apply without qualification to arbitrary
optimal readout or to the other omitted terms. A large initial state residual
does not, by itself, prove that a particular receiver signal is wrong.

## Interpretation and next decision

Numerically converged quantum-source sensing was obtained. Controlled native
matrix-theory record production was not. More pair states do not repair
the leading missing cubic channels. This is useful admission information,
not a new origin of classicality or geometry.

The next bounded task is a full-symmetry-admitted nonlinear benchmark, not
another oscillator signal scan. For N=2, a three-variable rotational-singlet
description is available in prior work: Pavel's symmetric gauge separates
rotational and scalar coordinates, gives the eigenvalue measure and ordered
Hamiltonian, and develops a spin-zero invariant-polynomial basis.
Read Sections2.1-2.4 and3.1-3.2:
[hep-th/0701283v1](https://arxiv.org/html/hep-th/0701283).
That paper treats flux-free Yang-Mills mechanics and chooses an even-parity
sector. Our cubic flux term changes parity and requires both determinant
sign sectors; its positive-domain boundary conditions cannot simply be copied.
This is established reduction technology, not a proposed original connection.

A small-N nonlinear benchmark would still not establish operational locality.
Before extending it, specify a physical receiver algebra and the observable
comparison that could distinguish common emergence from ordinary sensing.
If that comparison cannot be posed, do not build a large solver merely to
reproduce known spectral or squeezing physics.

## Reproduction

    python fuzzy_sphere_joint_radius.py --n 3 --points 144 --cutoff 5 --time .15
    python fuzzy_sphere_initial_residual.py --samples 1024
    python -m unittest test_fuzzy_sphere_joint_radius test_fuzzy_sphere_initial_residual

Ten new tests cover pair compression, reductions, evolution and convergence,
native residual, potential polynomial, chart-core disclosure and Wick moments.
