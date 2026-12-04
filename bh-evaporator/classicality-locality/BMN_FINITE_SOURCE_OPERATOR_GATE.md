# Finite-source operator bound and time-dependent matching control

Date: 2026-09-07. Conditional effective-model result; no full BMN record,
redundant public access, emergent causal structure or priority claim.

Verification complete: full724-test suite/363.938s, all pass. Eleven new
tests in this pass: seven finite-source-bound and four matching controls.

## Completed bound

`bmn_finite_source_bound.py` implements the uniform-Hessian outline in
`BMN_RESUMMED_SOURCE_GATE.md`. The classical finite-source action is the
uncontinued real spectral function of the two relative occupations K,L.
It is finite at K=L and at the boundaries. A positive rectangle around
the initial means is only a device for proving the bound; it does not
modify the Hamiltonian outside that rectangle.

On the rectangle, monotonicity of s and positive derivatives of the
hypergeometric F give explicit absolute Hessian bounds. The centered
second/fourth moments of the evolving coherent comparison state control
the Taylor remainder. Four Poisson Chernoff bounds, evaluated at uniform
mean extrema, cover the complement. The global growth bound

    |H| <= c2*(K+L)^2+c1*(K+L)

and raw moments through order eight control its weighted norm. K+L has
a Poisson distribution on that comparison. The affine-gradient and
constant terms in the complement are also included. Floating underflow
is conservatively floored, not declared exact zero probability.

Different source and point edges do not commute. Their remainders are
combined by a norm triangle on the same coherent reference evolution,
without postulating a common commuting rectangle projector. The scalar
Hessian and probability bounds are analytical; their floating-point
evaluation is not interval-certified arithmetic.

`relational_pair_bounds(...,resummed_cap=.02,finite_source=True)` now
replaces the classical source c7 and c9 terms by this full-size action.
The known branch-common finite-N residual c9 is retained separately,
as is the mutual point edge. No classical size term is counted twice.
The old defaults remain unchanged. `source_box_margin` changes the proof,
not the finite-source Hamiltonian or its affine comparison.

The residual finite-N term, radial channels and mutual point interaction
still have their old truncations/continuations. In particular, the two
rank-one probes do not acquire a fictitious finite source radius. Other
source modes, dressing, higher loops and all-time matrix matching remain
outside the result.

At S=1e8,target16,cap=.02,source_box_margin=.01:

    recalibrated time                6.70470322084e30
    means                           706.36399177, 738.36399171
    conditional decision error      .00794594234
    included-source escape          .00720610, .00486325
    orbital edge bounds A           .00025982145, .00000829784, 3.4230e-12
    orbital edge bounds B           .00027319678, .00000839396, 3.4295e-12
    included radial single A,B      .00504004896, .00252002449

At the previous SAME time7.42347435912e30, the independently computed
affine means782.08905118,817.51957974 are reproduced. They now have a
newly derived conditional error bound.00766970129, with included-source
escape.00820680,.00563293. This is not a transfer of the old bound to a
new Hamiltonian. Proof margins .005,.01,.02 retain the window and leave
the comparison means unchanged.

Seven new tests cover uniform Hessians, exact Poisson probabilities,
direct coherent remainder/tail sums, numerical underflow, same-time
calibration, proof-rectangle variation and unchanged mutual-edge dynamics.
Focused suite38 tests/1.644s passes; full720 tests/359.856s passes before
the four additional matching-audit tests below.

## Executed next matching check: instantaneous artifacts

The mass sum in the preceding note is an instantaneous determinant
approximation, not an all-order answer for an orbit. This distinction
is explicit in [Lee, McLoughlin and Wu, Sections5-6](https://arxiv.org/html/hep-th/0409264).
We tested the proposed shortcut of obtaining finite-N corrections just
by expanding that exact instantaneous spectrum.

`bmn_instantaneous_matching_audit.py` computes exact weighted trace
polynomials and extracts inverse-rank coefficients without fitting.
For r=n*rho,v=n*q the coefficient of n^-4 is

    C4(rho,q) = 45*(36*q^2-rho^2)*
      [4408992*q^4-54432*q^2*rho^2-1512*q^2
       -2106*rho^4+72*rho^2+1] / [8*(36*rho^2+1)^(11/2)].

The circular value q=rho/6 cancels, as does the n^-2 term. However the
next circular term does not cancel:

    W_inst,circle = n^-6 *
       [-21*rho^2*(45*rho^2+2)/(32*(36*rho^2+1)^(11/2))]
       + O(n^-8).

Exact high-precision mass sums at n=20,40 verify this artifact and the
expected relative-error scaling. This is NOT a physical circular force.
The full one-loop circular action is exactly zero for all separation,
as stated in [Shin and Yoshida, Eq5.5](https://arxiv.org/html/hep-th/0409045).

There is already a false elliptical signal at the earlier n^-4 order.
Write the carrier amplitude r_plus=n*rho and counter amplitude
epsilon=n*delta. The orbital average of C4 begins with

    <C4> = delta^2 *
       [1890*rho^2*(117*rho^2+1)/(36*rho^2+1)^(11/2)] + O(delta^4).

The coefficient follows by differentiating the exact trace expression,
then averaging cos^2(theta)=1/2. Independent high-precision derivatives
of the exact mass sum at n=30,60 agree in the large-rank limit. In the
far-field expansion this includes

    +455*n*epsilon^2/(746496*r_plus^7).

This conflicts with the full time-dependent epsilon^2 cancellation
through r^-9 in Shin and Yoshida's Eq5.6/AppendixA. They also report
numerical evidence beyond that expansion, but that evidence is not an
analytic all-separation theorem. The far-field contradiction already
suffices to reject the instantaneous correction as a physical one.

Four new tests verify the exact polynomial extraction, circular artifact,
elliptical coefficient/far-field limit and independent finite-rank mass
sum derivatives. The first numerical derivative attempt used steps below
the mass routine's fixed-precision resolution; explicit finite steps
with80-digit arithmetic correct that verification, without changing the
derived formula.

These controls do NOT invalidate the leading classical finite-source
kernel or its specified-operator bound. They show that the next microscopic
matching correction cannot be supplied by the instantaneous spectrum alone.
They also do not establish that the full omitted error is numerically
small at the readout time.

## Follow-through completed

See `BMN_TIME_DERIVATIVE_AUDIT.md`: the exact two-derivative term cancels
the false quadratic coefficient at formal n^-4 for finite source extent.
The cold prepared-source branch is retained as a compatibility benchmark,
not pursued further as the main common-emergence candidate.

## Historical next calculation: a matrix derivative correction

The next task is to reconstruct the first time-dependent correction,
not add a spurious C4 to the receiver or start another detector model.
A concrete starting point is the two-derivative term for a Gaussian
matrix determinant. In a static eigenbasis with mass eigenvalues
B_i=omega_i^2, the Euclidean bubble integral is

    I_ij(k) = (omega_i+omega_j)/
      [2*omega_i*omega_j*((omega_i+omega_j)^2+k^2)].

Expanding -Tr(G*dB*G*dB)/2 gives the local two-derivative contribution

    sum_ij (dot B)_ij*(dot B)_ji /
      [4*omega_i*omega_j*(omega_i+omega_j)^3].

For one eigenvalue it reduces to (dot B)^2/(32*B^(5/2)) in the weighted
complex-boson mass-sum convention. Lorentzian continuation changes the
time-derivative sign as well as the velocity insertions in B. Verify
the normalization and continuation independently before using this
outline; it is not yet an implemented matrix-matching certificate.

The present fixed-source fluctuation problem admits small blocks even
at large n. In a frame with the instantaneous velocity in direction4,
the boson mixed block is

    [[D-1/36, 2*i*v4, 2*i*v5],
     [2*i*v4, D, 0], [2*i*v5, 0, D]],  D=r^2+n^2/36,

with multiplicity n. The remaining scalar contributions have masses
squared D+/-n/18+1/36 (multiplicities n+/-2), D-1/36 (weight -n),
and D (weight4n). The last weight is4n, not5n, because the mixed3x3
block already contains the fifth unmixed SO(6) eigenvalue.

Fermions reduce to two2x2 Pauli blocks

    B_sigma = (D+sigma*n/36+1/144)*I
               + i*(v4*sigma_x+v5*sigma_y),
    weighted multiplicity -2*(n+sigma).

Reconstruct dot B with the actual orbital acceleration, not just the
derivative of the instantaneous eigenvalues. The changing eigenvectors
matter. For complex continued blocks use left/right spectral factors,
not an unjustified Hermitian conjugate in the eigentransformation.

First verify these reduced blocks against the general matrix operators.
Then determine by power counting whether the two-derivative term exhausts
the n^-4 correction, and test cancellation of the false quadratic
coefficient above at finite source extent. Do not assume that it does:
higher derivative terms may contribute if the expected cancellations fail.
Only after this check should a physical remainder or corrected readout
be proposed. Other source modes and dressed receiver algebras remain
separate requirements.

## Relevance and literature limits

Re-reading [Dasgupta, Sheikh-Jabbari and Van Raamsdonk, Section6](https://arxiv.org/html/hep-th/0205185)
confirms that perturbative couplings depend on the vacuum and its
multiplicity. Small corrections to low source energies do not by themselves
bound a driven readout over the present long time. Their M-theory limit
also differs from increasing rank at fixed R used in this screen.

[Lin, Section2](https://arxiv.org/html/hep-th/0609186) explains why fermionic
zero modes protect isolated supersymmetric vacua against vacuum tunneling.
This was already noted at the start of our BMN candidate. It is not a
new mechanism of public records and must not be promoted to a theorem
that a non-BPS driven probe cannot disturb or mix source sectors.

The bounded calculation makes a prepared geometric-source readout more
consistent. It does not yet connect formation of public records to the
formation of a local or causal geometry. Novelty remains unestablished;
the original common-emergence goal remains active and unmet.

### Direction decision after this preflight

The derivative-cancellation test is one bounded microscopic audit, not
authorization for an indefinite sequence of higher-order coefficient
calculations. After it, explicitly reconsider this candidate against the
original aim. The present cold-source geometry and separation gap are
prepared before the readout begins; demonstrating that they can be sensed
does not show that records and geometry emerge in a common transition.

To justify extending this candidate toward the central goal, identify a
quantitative dependence between native record production and the validity
of the same dynamical geometric/locality description, beyond the fact that
both depend on the source shape. Specify a counterfactual within the same
Hamiltonian and physical access model. Otherwise keep this result as a
compatibility/approximation benchmark and redirect the common-emergence
search, rather than calling additional calibration work the desired result.
