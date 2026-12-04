# A candidate thermal-response crossover within the Schwarzian regime

Status: checked thermal kernels and a conditional large-N prediction.
The kernel result is not a proof of the full asymptotic expansion, a public
record transition, or a new common origin of classicality and geometry.

## Why this is more than another parameter scan

B2 showed that temperature response can point away from H in the space of
quartic coefficients. Here we identify a definite contribution, calculate
its low-temperature kernel, and compare its scaling with the leading term.
This gives a concrete candidate for testing whether leading gravitational
thermodynamics determines microscopic access to its state.

[Berkooz et al., 2104.03336v2](https://arxiv.org/html/2104.03336), section
7.3, already calculate fixed-realization one-point correlations. Equation
7.13 gives the leading energy-aligned contribution. Sections 5 and 7 also
identify cubic coupling invariants and six-point corrections. These are
direct precedents: neither the leading alignment nor the additional
invariants are new mechanisms. Their normalizations differ from ours.

## Explicit term and combinatorics

Write H=sum_I h_I Gamma_I with normalized Hermitian quartic monomials.
Our q=4 convention gives var(h_I)=v=3 J^2/(8 N^3). Define

    Q_I = coefficient of Gamma_I in P_4(H^2/2).

For each I, Q_I sums products h_A h_B over unordered quartic pairs with
A symmetric-difference B=I. There are 3 choose(N-4,2) such pairs. Exact
Gaussian contraction at fixed N yields

    E Q_I^2 = 3 choose(N-4,2) v^2,
    E sum_I Q_I^2 -> 9 J^4/1024.

At high temperature the coefficient c_I=Tr(rho Gamma_I) expands as

    c_I = -beta h_I + beta^2 Q_I + O(beta^3).

The displayed beta^4 norm of Q is not the full beta^4 coefficient of the
thermal weight; interference with cubic terms also contributes there.

At fixed beta, the dressed leading contribution associated with these
particular contraction patterns is

    c_I = -K2(beta) h_I + K3(beta) Q_I + other terms,
    K2 = integral_0^beta dt g(t)^4,
    K3 = integral_0^beta dt du g(t)^2 g(u)^2 g(t-u)^2,

where g=2 G is the normalized large-N Majorana propagator, g(0+)=1.
The K3 expression factorizes the six distinct-flavor contractions into
two-point functions. This is not yet a uniform remainder estimate when
beta grows with N. Ensemble orthogonality E[h_I Q_I]=0 follows from the
odd Gaussian moment. Projection of Q onto the full energy vector does not
affect its leading large-N norm.

## Kernel calculation

`syk_thermal_kernels.py` solves the standard replica-diagonal equations

    G(iw)=1/[-iw-Sigma(iw)],  Sigma(t)=J^2 G(t)^3.

It uses midpoint anti-periodic Fourier transforms and subtracts the exact
free tail. K3 is evaluated as beta^-1 sum_m f_m^3 for the periodic function
f(t)=g(t)^2. The code checks transform phases, high-temperature limits,
Fourier normalization, convergence, and an independent conformal integral.

The stored 21-row convergence study uses beta J=8 through 512 and up to
131072 time points. For J=1, these two-temperature slopes approach:

| beta pair | (e(T1)-e(T2))/(T1^2-T2^2) | (K3(T2)-K3(T1))/(T1-T2) |
| --- | --- | --- |
| 32, 64 | 0.183435 | 52.435764 |
| 64, 128 | 0.190553 | 54.558234 |
| 128, 256 | 0.194234 | 55.633794 |
| 256, 512 | 0.196109 | 56.175030 |

The energy slope approaches the standard q=4 value a approximately 0.198
in e(T)=e0+a T^2/J. This matches the specific heat normalization in
[Maldacena and Stanford](https://arxiv.org/html/1604.07818).

A two-slope Richardson extrapolation, assuming the leading slope error is
linear in T, gives 0.197984 for the energy coefficient and 56.716265 for
the triangle slope. This is a convergence check, not a rigorous error bound.

For an independent IR calculation take g(t)^2=C pi T/sin(pi T t), with
C=2/(sqrt(pi) J), and exclude every circular time separation below a fixed
time t0. Set x=pi T t0. The triangle integral is exactly

    K3_cut = C^3 pi T [12 cot(x) log(2 cos(x))-4 pi+12 x]
           = constant(t0) - 32 sqrt(pi) T/J^3 + O(T^2).

The coefficient 32 sqrt(pi)=56.718523 agrees with the trend of the full
saddle result. The cutoff-dependent constant drops out of temperature
differences. The fixed physical-time cutoff matters: a different formal
analytic regularization must not be substituted without matching contact
terms. The full-saddle numerical calculation does not use this cutoff.

## Conditional response crossover

The two displayed contributions have different temperature dependences:

    K2(T)=K2(0)-64 a T^2/J^3+...,
    K3(T)=K3(0)-32 sqrt(pi) T/J^3+... .

Consequently their contributions to the squared derivative norm are

    W_energy[d_T rho] ~ 256 a^2 N T^2/J^4,
    W_triangle[d_T rho] ~ 9 pi/J^2.

Their ratio is 9 pi/[256 a^2 N (T/J)^2]. If the omitted terms remain smaller,
there is a crossover near N(T/J)^2=2.82, or T/J approximately 1.68/sqrt(N).
This is a response crossover, not a public/private threshold or Planck scale.

An especially clean diagnostic is a four-Majorana fragment. In the full
canonical parity mixture of q=4 SYK its state has the exact form

    rho_A = [I+c_I Gamma_I]/4,
    F_T(A) = (d_T c_I)^2/(1-c_I^2).

This is checked directly. Under the displayed expansion its ensemble mean
relative-temperature information would be

    T^2 E F_T(A) ~ 6144 a^2 (T/J)^4/N^3
                   + 216 pi (T/J)^2/N^4.

For T/J=N^-alpha with 1/2<alpha<1, the second term would dominate while
N T/J still grows. The gravitational saddle can be semiclassical in that
range, and global thermometry can be accurate, but the leading energy-aligned
approximation would underestimate this fragment's information.

Important distinction: a four-Majorana fragment has only one nontrivial
thermal coefficient, so measuring H_A is itself optimal. What fails here
is approximating that coefficient's response by the global energy direction.
This is not the same claim as the suboptimal H_A measurement for larger
fragments in B1. No substantial single-fragment record is produced by the
tiny information values above.

## What remains before promotion

Update B5: [an exact projection bound](THERMAL_RESPONSE_BOUND.md) avoids a
full remainder estimate if the target is only a LOWER BOUND on excess
response. It still requires control of the projected connected kernel.
The full crossover/equality claimed conditionally above needs more.

1. Establish the uniform large-N remainder for the projected quartic
   response when beta J scales between sqrt(N) and N. Include connected
   correlators, normalization effects, and Schwarzian corrections.
2. Check whether the linear kernel and this response crossover are already
   contained in the fixed-realization/global-fluctuation literature.
3. Extend only with a controlled high-degree bound if claiming anything
   about growing fragments or redundant records. Four-mode thermometry
   alone does not settle the original hypothesis.

The prospective connection is that a contribution negligible for leading
thermodynamics may govern access to temperature. It does not prove that
gravity and classical records arise independently: the same geometry can
affect matter readout channels, and the original common-mechanism question
still requires actual record formation and causal organization.
