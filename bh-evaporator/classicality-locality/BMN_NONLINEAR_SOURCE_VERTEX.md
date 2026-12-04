# Nonlinear source response and a conditional receiver screen

2026-09-07. The nonlinear on-shell source vertex survives. A leading-EFT
receiver calculation suggests a possible low-disturbance readout window,
but it is NOT a controlled full matrix-model record channel. No originality
or common-emergence claim is established.

## Complete vertex, not just an instantaneous potential

Use the fixed-rank source, point probe, operators and conventions of
`BMN_RADIAL_ORBIT_VERTEX.md`: R=mu=M11=1, source q=1/3+b cos(t/3),
x4=(r+epsilon)cos(t/6), x5=(r-epsilon)sin(t/6). Write
C=Tr sum_i Ji^2=n(n^2-1)/4. The complete frequency-shifted determinant gives

    W_average contains -(35 C/288) b epsilon^3/r^8.

Direct boson/fermion/ghost matrix checks give -35/192 for n=2 and -35/48
for n=3, with n=1 zero because that source has no radial sphere mode.
These are numerical finite-rank checks of the indicated Casimir formula,
not initially an all-rank exact theorem. The follow-up
`BMN_SOURCE_PAIR_GATE.md` supplies that proof at this order. Frequency-order
two and four contributions
cancel in the weighted sum at the checked ranks, although they do not
vanish in each sector. This agreement with the instantaneous coefficient
does not undo the previous linear vertex's failure of that approximation.

The epsilon^2 identity insertion in the squared operators is necessary.
At n=2, omitting it gives -0.1974826388888888 instead of
-0.1822916666666667. The enumerator includes all words with either three
linear ellipse insertions or one linear plus one quadratic insertion.

Independent normalization control: removing the radial insertion gives
W_average=-(35 n/384)epsilon^4/r^7 for n=1,2. This reproduces the known
orbital result, with Lorentzian Delta L=-W in these conventions.
[Shin and Yoshida, equations 1.2 and 5.7](https://arxiv.org/html/hep-th/0409045)
provide this quartic interaction and its finite-size correction. They are
prior art, not a result of the present program.

The real resonant force amplitude follows from the cycle average's
cosine normalization, not simply from its coefficient:

    F_res = (35 C/144) epsilon^3/r^8,
    mass_b = C, Omega_b = 1/3,
    |beta_dot| = 35 sqrt(3 C/2) epsilon^3/(288 r^8).

This is a leading coherent-force estimate of source excitation. It is not
yet the dressed quantum transition matrix element of the coupled system.

## What a probe can read under an explicit effective approximation

Compare source partitions A=(S) and B=(S/2,S/2) at the same even total
source rank. C_A=S(S^2-1)/4, C_B=S(S^2/4-1)/4, Delta C=3S^3/16.
Both sources have the same leading orbital coefficient. For a rank-one
probe the known cycle action is epsilon^4(c7/r^7+c9_s/r^9), with

    c7 = 35 S/384,
    c9_s = -385(8 C_s+3 S)/55296.

With the large circular carrier action temporarily treated as fixed,
the small counterrotating oscillator has mean occupation nbar=epsilon^2/6.
First-order secular Hamiltonian perturbation is minus the cycle Lagrangian:

    H_s = chi_s n_hat^2,
    chi_s = -36(c7/r^7+c9_s/r^9),
    Delta chi = 385 Delta C/(192 r^9).

This is an explicitly assumed leading action-quantized receiver. Number
ordering, quantum carrier fluctuations, dressed projected observables and
joint source feedback remain to derive. It must not be described as the
already constructed receiver of the full BMN model.

For this assumed Hamiltonian, the code calculates exact first and central
second moments of exp(-i chi_s t n_hat^2)|sqrt(nbar)>. It chooses ONE
quadrature axis along the difference of the two means and ONE midpoint
threshold, shared by both source alternatives. Cantelli's inequality gives
an error upper bound directly from these distributions' moments; there is
no Gaussian assumption or substitution of action phase for a readout.

Choose r=L S/6, epsilon=e r, and set t=D/(2 Delta chi nbar^(3/2)). The
leading coherent separation to source displacement ratio is

    D/|beta_A| = 11 Delta C/(6 r sqrt(C_A))
              = 33 sqrt(S)/(8 L sqrt(1-1/S^2)).

Thus this particular nonlinear resonance is not automatically fatal at
large S. It does not give a universal information-disturbance bound.

Example S=100000, L=10, e=0.1, D=12:

| Quantity | Conditional value |
| --- | ---: |
| Counterrotating occupation | 4.62963e7 |
| Readout time in mu^-1 | 5.02701e21 |
| Source oscillation cycles | 2.66691e20 |
| Common-axis quadrature means | +8.48529, -8.48527 |
| Common-axis variances | 0.503194, 0.503630 |
| Kerr receiver error upper bound | 0.00694329 |
| Coherent-force source occupations A, B | 0.00846281, 0.00211570 |
| Harmonic-force excitation probabilities A, B | 0.00842710, 0.00211347 |
| Maximal Kerr shear abs(chi t nbar) | 0.0210834 |

The receiver error bound is valid for the specified Kerr model. The
source numbers use a different, classical-force approximation. Combining
them is a SCREEN, not a proved joint-channel performance guarantee.

## Long-time audit changes the source approximation

Small instantaneous interactions do not establish validity over that time.
The known irreducible sphere spectrum has a protected first excitation
but leading shift

    Delta E_n = -(27/C) n(n-1)

in the stated units. This is the result of
[Dasgupta, Sheikh-Jabbari and Van Raamsdonk, section 6.3 and appendix C.2](https://arxiv.org/html/hep-th/0205185),
not a new spectrum calculation. Their result concerns the irreducible
sphere; extending it to the coincident reducible source requires its
interacting gauge-singlet spectrum, not merely replacing C.

At the example readout time the two-excitation phase for source A is
-1.08583e9. Increasing S at fixed L,e,D does not remove it: t grows as S^3
while this energy shift falls as S^-3. A perfectly harmonic source is
therefore not a uniformly valid operator approximation over the readout.

This is NOT yet a no-go. The force's drive/detuning ratio is 8.47e-11,
and the harmonic estimate assigns only 3.56e-5 probability to occupation
two or greater. In the ideal resonant two-level limiting comparison,
excitation probability would be sin^2(beta_A)=0.00843896, close to the
harmonic 0.00842710. Neither comparison solves the coupled matrix model.
It does show why a huge accumulated phase alone is insufficient to reject
a low-occupation process, and why source anharmonicity must be retained.

## Relation to the aspiration and next calculation

This is progress on a necessary self-consistency question: can the SAME
matrix interaction carry readable information about physical source
alternatives before it changes them appreciably? The finite-size signal
and a leading disturbance channel now have independently checked
coefficients. No redundant records, emerging causal boundary or loss of
geometry have been demonstrated.

The broad connection is already represented by
[Gray, Sahakian and Warfield](https://arxiv.org/html/2103.06941), whose
source/probe entanglement and geometric response calculation is direct
prior art. A targeted search of matrix probes, breathing modes and records
does not establish priority for this operational comparison. Even a new
mixed coefficient would not by itself meet the user's research aspiration.

Next bounded gate: derive the secular quantum carrier/counterrotating/
source coupling and physical readout from the computed matrix action,
retaining protected one-excitation dynamics and the known anharmonicity.
First quantify carrier-number noise and source feedback over the proposed
time. Do not insert an arbitrary resonant oscillator Hamiltonian and then
call its dynamics BMN. If operator matching or uniform error control fails,
record the failure before attempting multi-probe redundancy.

Still supplied: microscopic time, matrix field content, BMN deformation,
well-separated semiclassical initial blocks, and coherent probe preparation.
Still absent: full source-partition transition amplitudes, other internal
modes, probe-probe effects, dressed measurement map, and long-time errors.

Reproduce: `python -m unittest test_bmn_nonlinear_source_vertex -v`.
Code: `bmn_nonlinear_source_vertex.py`. Eight focused tests cover linear
regression, published quartic normalization, nonlinear rank checks,
quadratic insertion, independent angular expansion, exact Kerr moments,
the conditional screen and the known secular source correction.

Follow-up: `BMN_QUANTUM_RECEIVER_GATE.md` replaces the separate force and
receiver approximations by a conditional joint-unitary bound for the
specified leading normal form. It includes quantum carrier noise and is
uniform in source anharmonicity for the one radial channel. S=100000 is
not certified; S=100000000 gives a conditional error bound .00966457.
Large-rank coefficient extrapolation, paired excitations, other couplings
and microscopic receiver matching still prevent a full BMN claim.

Subsequent update: `BMN_SOURCE_PAIR_GATE.md` resolves the coefficient's
rank dependence and the uniform radial-pair channel. Other source modes,
full quantum matching and long-time control of the complete matrix model
remain unproved. The public-record/common-emergence goal is still unmet.
