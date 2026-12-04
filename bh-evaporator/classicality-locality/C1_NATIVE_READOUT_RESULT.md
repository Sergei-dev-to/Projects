# Native readout and preparation audit

Date: 2026-09-07. Status: completed diagnostic; hard-box route closed as a
candidate common-origin mechanism. No originality established. Code:
`c1_native_harmonic.py`; six tests in `test_c1_native_harmonic.py`.

## Findings

The gap-field records in `C1_GAP_EXACT_RESPONSE_RESULT.md` remain valid
statements in their specified algebra. They do not establish native
physical locality, or its emergence from public classicality:

1. A native fermion density harmonic has a bounded branch signal, unlike
   the growing gap-field quadrature signal. Its computed noise grows in
   the strong-pulse family. This does NOT prove all native readouts fail.
2. More decisively, the gap-local preparation already changes a native
   current in a disjoint compact region at t=0, to first order in the
   pulse amplitude. The initially identical gap exterior is NOT an
   initially identical native exterior.

The second observation is an explicit operator/state check, not a generic
factorization argument. But its mechanism is familiar nonlocal bosonization,
not the sought common physical transition. No more amplitude sweeps are
warranted as a route to that aspiration.

## Exact native harmonic

In 1-based native energy levels, let

    T=sum_(m>=1) psi_(m+1)^dagger psi_m.

The exact gap identity is

    T=sigma_1^dagger+sum_(j=2)^N sigma_j^dagger sigma_(j-1),

where sigma lowers a gap with unit coefficient and kills its vacuum.
The identity is checked for every gap0,1,2 at N1..4. An adjacent native
hop crosses no occupied level, so its fermion sign is positive.

This identity is DIRECT PRIOR ART: sum the one-step bilinear formula in
[Dhar, Mandal and Suryanarayana,hep-th/0509164v2](https://arxiv.org/html/hep-th/0509164),
Section2.1.2, displayed Eq23. The occupation projector summed over the
native level becomes the identity, and sigma already enforces the
nonzero-gap condition. Introduction and the pertinent operator formulas
were read. It is not a new map discovered by our test.

For hard-box wavefunctions chi_m=sqrt(2/pi)sin(mx), direct integration
gives <m|cos(x)|n>=(delta_(m,n+1)+delta_(m,n-1))/2. Consequently

    C=sum_(a=1)^N cos(x_a)=(T+T^dagger)/2

is a native spatial density harmonic. It is global, not yet a local
receiver. The gap source at pi/2 populates only odd gap modes. Even modes
stay exactly in vacuum because the full Hamiltonian conserves occupations.
All adjacent-gap terms in <T> vanish, leaving <sigma_1^dagger>. In particular
|<C>|<=1 at ALL amplitudes, N and times in this family.

## Full variance without a Gaussian assumption

For any normally ordered product of unit shifts, let p_i,q_i be its
raising and lowering counts. The exact expectation is

    E[S_p^dagger S_q](t)
      = exp[it(b.(p-q)+(p^T B p-q^T B q)/2)]
        product_i {exp[i arg(beta_i)(q_i-p_i)]
          sum_(n>=0) sqrt[P_mi(n+p_i)P_mi(n+q_i)] exp(i theta_i n)},

where theta_i=t[B(p-q)]_i, B_ij=min(i,j)/N, b_i=i-i(i-1)/(2N),
and P_m denotes a Poisson distribution with mean m=|beta|^2. For unaffected
modes the factor is the exact Poisson generating function. This evaluates
the same FULL unitary as the gap-field calculation, not an effective
single-particle model. In the code, constant-phase suffixes are summed
analytically, so high native N does not require a many-body truncation.

For even N and empty even gap modes, write

    D=sum_(i odd) P(n_i>0),
    <T^dagger T>=1+D, <T T^dagger>=D,
    <T^2>=<(sigma_1^dagger)^2>
           +sum_(j even, j<N)<sigma_(j+1)^dagger sigma_(j-1)>.

For odd N the first norm loses P(n_N>0). These relations include final
states outside the initially occupied gap support. Omitting those states
would give a wrong variance. Then

    Var C=[1+2D+2 Re<T^2>]/4-(Re<T>)^2

for even N. The code bounds omitted pair terms by
sum sqrt[P(n_i>0)P(n_(i+2)>0)], and bounds Poisson-sum tails using
Cauchy-Schwarz. Numerical roundoff is NOT included in those tail bounds;
the printed ~1e-34 Poisson tail is not a claim of 34-digit accuracy.

Independent N4 native fermion-state evolution, with all possible outgoing
adjacent hops retained, checks the mean, <T^2>, and variance at three times.
Parity, vacuum variance1/4, and pair-cutoff convergence are also checked.

## Values

A=sqrt(N); paired-shift cutoff256:

| N | <C> at t=.2 | Var C at t=.2 | <C> at t=1.3 | Var C at t=1.3 |
| --- | --- | --- | --- | --- |
| 4096 | .305625 | .748969 | .901005 | 11.27524 |
| 16384 | .305648 | 1.129838 | .901148 | 14.78837 |
| 65536 | .305653 | 1.643715 | .901183 | 19.03256 |
| 262144 | .305655 | 2.115992 | .901192 | 23.79409 |
| 1048576 | .305655 | 2.808015 | .901195 | 29.58172 |

At the largest N the variance truncation error is below .000220. Raising
the cutoff to512 at t=.2 gives variance2.807814107 with tail bound1.507e-7.
These results show failure of amplitude amplification in this particular
native mean. A large variance alone is NOT an error lower bound or a
privacy proof, and the table establishes no impossibility of other native
measurements or higher-order correlations.

## Initial native exterior current

Use the native current j(x)=(hbar/2i)[psi^dagger d_x psi
-(d_x psi^dagger)psi], with hbar=1/N. At small pulse amplitude A,

    |psi_A>=|F>+iA sum_k u_k |one gap quantum in k>+O(A^2),
    u_k=sqrt(dx/(2 omega_k)) f_hat_k.

One gap quantum is a particle-hole state with particle p=N+1 and hole
h=N-k+1, with the fermion-bilinear sign(-1)^(k-1). Thus

    (d/dA)<j(x)> at A=0
      =1/(pi N) sum_k (-1)^(k-1) u_k
         [k sin((2N-k+2)x)-(2N-k+2)sin(kx)].

The formula follows from the exact sine-wave Wronskian. The same
first-order position-density correction is zero, since beta is imaginary;
checking only density would miss the nonlocal preparation.

Smear j with the positive normalized bump centered at pi/2-.65, radius.15,
whose support is [.770796327,1.070796327]. This is disjoint from the
gap-source support [pi/2-.2,pi/2+.2]. At N4096:

    d<j_w>/dA at A=0 = -.124398804674,
    absolute source-mode tail <= .000004492,
    quadrature error estimate < 9.90e-11.

The mode-tail bound uses |int w sin(nx)|<=1 and the exact finite-N
coefficients. Weighted oscillatory quadrature evaluates both low and
high harmonics. Direct Wronskian integration and cutoff refinement check
the calculation. It is not an uncontrolled pointwise high-frequency limit.

A source unitary genuinely supported inside the native source region
would leave every exterior observable unchanged for every A, so this
nonzero derivative excludes that locality claim. It proves the preparation
generator is not native-local; it does not extrapolate the linear response
value to A1024 or quantify the strong-pulse native exterior trace distance.

## Program decision

Retain the exact gap dynamics and its record/local-wave compatibility
window as a reproducible diagnostic. Do not describe the early gap
signals as physical signaling between native source/receiver regions.
The pulse, readout, and causal approximation do not furnish a common
physical selection of classical variables and spacetime geometry.

The original target remains open. This closes the current hard-box pulse
construction as a candidate mechanism, not the entire c=1 model or every
possible state-dependent observer map. Another attempt in this model
would need a materially new, physically justified operator/preparation
map, not another representation of the same pulse.
