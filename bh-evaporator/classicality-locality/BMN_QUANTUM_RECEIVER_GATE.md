# Quantum carrier and source-feedback gate

2026-09-07. Conditional leading-normal-form result, NOT a full BMN theorem.
The previously calculated radial channel and quantum carrier admit a joint
receiver-error bound that is uniform in the source's internal evolution.
Additional source channels and microscopic matching remain unbounded.

## Deriving the normal form and identifying its assumptions

Let a_+, a_- be the circular oscillator annihilators, with occupations
K,L and frequency 1/6. Their coherent means are sqrt(A)=r/sqrt(6),
sqrt(B)=epsilon/sqrt(6). Let b annihilate the source radial mode of
frequency 1/3; a real radial displacement b_amp corresponds to coherent
amplitude b_amp sqrt(C/6). The source label is the physical partition,
not an externally switched coefficient, but partition transitions remain
outside this effective restriction.

The known cycle action gives the leading secular symbol

    H_orb = chi(K) L^2,
    chi(K) = -36[c7/(6K)^(7/2) + c9/(6K)^(9/2)].

The cycle action is prior art from
[Shin and Yoshida, equation 1.2](https://arxiv.org/html/hep-th/0409045).
The coefficients c7,c9 and source comparison are in the preceding note.

The new radial vertex supplies a real term -35C b_amp epsilon^3/(288r^8)
in H. Free-frequency resonance and planar angular momentum require a
factor b^dagger a_+ a_-; the cubic ellipticity dependence supplies one
additional L. Thus a normal ordering with the calculated classical symbol is

    H_res = b^dagger F + F^dagger b,
    F = g(K) a_+ a_- L,
    g(K) = -35 sqrt(6C) / [16(6K)^(9/2)].

The ordering displayed evaluates g AFTER a_+ lowers K. Its coherent symbol
reproduces the determinant's cycle coefficient, including the sqrt(6)
oscillator normalization. It also reproduces the previous coherent-force
rate. The conserved charges of the radial oscillator version are
Q=K+L+2N_b and J=K-L. This is a derived leading classical normal form with
an explicit quantum ordering, not a unique microscopic operator matching.
Subleading ordering terms, dressing, other vertices and higher loops are
NOT inferred from this symbol.

At the time of this gate, the nonlinear Casimir coefficient was directly
checked only at small source ranks. `BMN_SOURCE_PAIR_GATE.md` subsequently
proved its all-rank dependence at the specified inverse-distance order,
using a degree bound and exact rational data. The calculations below still
certify the SPECIFIED normal form, not the full matrix channel or the
long-time accuracy of the full effective expansion.

## Inverse-action continuation is kept out of the physical claim

Set k0=(1-delta)A, delta=.05, and continue chi,g using max(K,k0). This gives
a self-adjoint charge-sector normal form without a singular K=0 prescription.
It is not a physical force clipping operation. Since J is conserved and
L>=0, sectors with J>k0+1 never sample this continuation, including after
lowering in F. The initial K,L are independent Poisson variables.

For a=k0+1 below A-B, the Chernoff bound on p_bad=P(K-L<=a) is

    log p_bad <= a log y + A(1/y-1) + B(y-1),
    y = 2A/[a+sqrt(a^2+4AB)] > 1.

Two unitary continuations that agree on the good, conserved sectors differ
on the initial state by at most 2sqrt(p_bad) in norm. Retain this term in
the receiver bound. The code reports the logarithmic tail even when its
exponential underflows. This argument does not cover omitted BMN terms
that change the assumed charge-sector dynamics.

## Carrier noise: an exact bound for this orbital Hamiltonian

Let mu2=E[L^2]=B^2+B. Compare the orbital state with product evolution under

    H_product = [chi(K)-chi(A)]mu2 + chi(A)L^2.

The first term acts only on the carrier. All these operators commute, and
their difference is [chi(K)-chi(A)](L^2-mu2). A global Lipschitz bound is

    ell = 756 c7/(6k0)^(9/2) + 972 abs(c9)/(6k0)^(11/2).

Using E[(K-A)^2]=A and Var(L^2)=4B^3+6B^2+B gives

    d_carrier <= t ell sqrt[A(4B^3+6B^2+B)].

Here d bounds state-vector norm difference and hence the counterrotating
receiver trace distance after discarding the carrier. No Gaussian
approximation or classical carrier dynamics is used in the inequality.
The reference receiver is exactly the Kerr state already used to construct
the common-quadrature readout. The irrelevant carrier evolution may depend
on the source alternative; it disappears under the partial trace.

## Feedback: source anharmonicity need not be small

Compare the joint unitary with H0=H_orb+H_source, starting the source in its
vacuum. H_source need only be self-adjoint with that vacuum an eigenstate;
it need not be harmonic. Duhamel's identity gives

    ||(U-U0)|psi_initial>||
       <= integral_0^t ||H_res U0(s)|psi_initial>|| ds
       = t sqrt(E[F^dagger F]).

The equality follows because F^dagger F is diagonal in K,L, whose
probabilities are unchanged by H_orb. In the stated ordering,

    E[F^dagger F] = E[K |g(K-1)|^2] E[L^3],
    E[L^3] = B^3+3B^2+B.

Consequently a convenient conservative bound is

    d_radial <= t abs(g(k0)) sqrt[A(B^3+3B^2+B)].

The receiver trace-distance change is at most d_radial. The probability
that the source leaves its initial vacuum is at most d_radial^2 for this
interaction, since the reference source remains in that vacuum. This is
a joint-unitary statement, not the combination of two separate force and
receiver approximations. It is uniform in the coefficient of source
anharmonicity and so does not require the enormous two-excitation phase
identified in the previous note to be small.

The input that the first source excitation is protected and higher ones
are shifted remains known spectrum physics:
[Dasgupta, Sheikh-Jabbari and Van Raamsdonk, section 6.3](https://arxiv.org/html/hep-th/0205185).
The new inequality does not recalculate that spectrum or assume its formula
applies to coincident spheres. It bounds only the source coupling actually
included, with a normalized vacuum-to-excitation operator.

## Combined readout and changed status of the earlier example

For each source branch, add d_carrier+d_radial+2sqrt(p_bad). A fixed POVM's
probability changes by at most trace distance. Thus the SAME common-axis
quadrature/midpoint test has

    P_error <= P_error_Kerr + (d_A+d_B)/2.

With L_distance=10, epsilon/r=.1, target coherent separation D=12:

| Quantity | S=100000 | S=100000000 |
| --- | ---: | ---: |
| Readout time in mu^-1 | 5.02701e21 | 5.02701e30 |
| Carrier bounds A, B | .0202524, .0192001 | 2.02524e-5, 1.92001e-5 |
| Radial feedback bounds A, B | .115878, .057939 | .00366438, .00183219 |
| Radial source escape bound A | .0134277 | 1.34277e-5 |
| log bad-sector probability bound | -3.71541e6 | -3.71541e12 |
| Combined receiver error bound | .113578 | .00966457 |

The earlier S=100000 screen is NOT certified by this conservative bound.
This is not evidence that it fails physically; its error could be smaller.
The S=100000000 example is certified only for this specified effective
normal form. No finite-dimensional matrix of that rank was simulated.

At fixed ratios and D, these two bounds fall as S^-1 and S^-1/2. This
explains why there is no unavoidable obstruction from these two mechanisms
alone. It is not a universal classicality threshold, a Planck-mass estimate,
or evidence that redundant records and spacetime emerge together.

## What now determines whether this is useful

The previous long-time worry has been converted into a calculable bound
for the included channel. The decisive unfinished issue is completeness:

1. Prove the nonlinear coefficient's rank dependence before relying on
   its large-S extrapolation, and match the dressed quantum ordering.
2. Check vacuum-to-two-excitation channels. In particular, a radial-pair
   b^2 epsilon^2 resonance may enter at a different orbital order and is
   not bounded above. At second order the source's own nonlinear classical
   correction and interacting-state dressing must be included; inserting
   two free breathing cosines alone is not an on-shell amplitude.
3. Retain the source center-of-mass response and identify other allowed
   source operators using SO(3), SO(6) and gauge constraints.
4. Match the chosen quadrature POVM to a dressed, projected matrix probe
   observable. The source Hamiltonian independence of the bound does not
   supply a measurement apparatus or an intrinsic phase reference.

Do not add public fragments until these gates pass. A large-rank norm bound
for a selected channel is not the user's requested common-emergence result.
The broad record/objectivity question is established prior art, including
[Engineer et al.](https://arxiv.org/abs/2403.18016), whose random-matrix
measurement-equilibration model is not a BMN geometric matrix model.
The present elementary unitary bounds are not claimed novel. A narrow
search has not established priority of this operational BMN comparison.

Reproduce: `python -m unittest test_bmn_quantum_receiver_gate -v` and
`python bmn_quantum_receiver_gate.py`. Seven tests include explicit
two-mode unitary carrier entanglement, finite charge-sector source evolution
with different anharmonicities, charge tails against a Skellam distribution,
normal-form coefficient matching and the conditional scaling bounds.

Follow-up in `BMN_SOURCE_PAIR_GATE.md`: the rank-dependence proof is done.
The radial-pair channel survives at r^-7, with the required nonlinear
source correction; its conditional error bound falls as S^-2 and does not
close the displayed window. Full quantum ordering/dressing and other
source channels remain open. Next restore center recoil and the receiver
in physical probe coordinates, then audit the remaining source spectrum.
