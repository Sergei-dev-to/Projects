# F2: spectral balance does not automatically repair geometric response

## Outcome

On the SAME fixed-coordinate scalar lattice as F1, the two-moment balanced
spectrum has a finite positive derivative coefficient after cutoff removal,
but also a finite nonzero shear restoring term. Three moment cancellations
remove the latter in the limit; at sufficiently fine but finite cutoff its
sign is negative. The formal repair therefore has an infrared stability and
order-of-limits obligation, not merely a coefficient-matching obligation.

This is a model-specific calculation. It does not rule out a covariant
regulator, counterterms, or a different microscopic realization. It does
not establish redundant records, a unitary geometric theory, or novelty.

## Audited proposal and known ingredients

[Xu, 2607.26672v1](https://arxiv.org/html/2607.26672), sections 28.3-29.4,
was read. The linear gauge law is supplied. A signed mass spectrum cancels
two moments of a declared curvature-response regulator class. An exterior
algebra supplies binomial weights, and a separate positive Fock Hamiltonian
supplies a transfer-form positivity statement. These are distinct claims;
neither identifies the raw lattice shear Hessian with a massless kernel.
The comparison below tests that identification and the functional generated
by the displayed Fock Hamiltonian, not every proposed completion.

Additional mass-moment conditions are not new physics. In particular,
[Visser, gr-qc/0204062, section 6](https://arxiv.org/html/gr-qc/0204062)
reviews Pauli/Frolov-Fursaev conditions involving the supertraces of 1,
m^2 and m^4, alongside curvature-weighted conditions. Our possible useful
extension is the explicit shear response, residual instability and
functional-identification audit in this particular record-lattice model.
Priority for that extension remains unestablished.

## Definitions and a stable integral representation

Let a be the coordinate lattice spacing. Use squared physical masses

    x_n = x+n*Delta,   w_n = (-1)^n binomial(k,n),  x,Delta>0.

For k=2, sum w_n=sum w_n*x_n=0. For k=3 the squared-mass second moment
sum w_n*x_n^2 also vanishes. In the notation of F1, the dimensionless mass
entering the lattice operator is m_n=a*sqrt(x_n). Define physical response
coefficients

    B_phys(a) = a^-4 sum_n w_n B(a^2*x_n),
    C_phys(a) = a^-2 sum_n w_n c(a^2*x_n).

Here B(z),c(z) use squared mass z as argument. The expansion is
K_phys(p)=B_phys+C_phys*p^2+..., not a new definition of Newton's constant.
Common overall real/complex-species factors multiply both coefficients.

Direct subtraction of three nearly equal four-dimensional integrals is a
poor numerical method at small a. Introduce the one-direction heat trace

    Z(t) = <exp[-4t sin^2(theta/2)]> = exp(-2t) I_0(2t),
    u_1=-Z', u_2=Z'', v=<sin^2(theta) exp(-t*l)>=exp(-2t)I_1(2t)/(2t).

Factorization over four directions gives the exact Laplace kernels

    B(z) = integral_0^infinity exp(-z*t) H(t) dt,
    H(t) = 2 Z^2 [u_1 Z-t(u_2 Z-u_1^2)],

    c(z) = integral_0^infinity exp(-z*t) C(t) dt,
    C(t) = (2/3)t^3 (u_2 Z-u_1^2) Z v.

The spectral sum is performed before integration:

    F_a(t) = exp(-a^2*x*t) [1-exp(-a^2*Delta*t)]^k.

Thus B_phys=a^-4 integral H F_a, C_phys=a^-2 integral C F_a.
Scaled Bessel functions, expm1, and a large-t derivative expansion avoid
overflow and cancellation. Integration is divided into multiplicative
intervals and the final tail is rescaled. The earlier unscaled huge tail
produced a quadrature warning; the revised integration is tested with
warnings treated as errors. Reported numerical errors are quadrature
estimates, not rigorous interval certificates.

## The two-moment result

The large-time expansion is

    H(t) = -1/(128*pi^2*t^4) + O(t^-5),
    C(t) =  1/(96*pi^2*t^2) + O(t^-3).

In particular integral t^2 |H(t)| dt is finite. Dominated convergence,
using 1-exp(-a^2*Delta*t)<=a^2*Delta*t, gives for k=2

    lim B_phys = Delta^2 beta_lattice,
    beta_lattice = integral_0^infinity t^2 H(t) dt
                 = .00753641495 (numerical).

This integral is an exact expression for the limit; its displayed positive
value is numerically evaluated, not an analytic positivity theorem. It is
independent of x but specific to this regulator.

For stiffness use s=a^2*t. Since t^2 C(t) is bounded, dominated convergence
gives for every k>=2

    lim C_phys = F_k(x,Delta)/(96*pi^2),
    F_k = sum_n w_n x_n log(x_n)
        = integral_0^infinity exp(-x*s)[1-exp(-Delta*s)]^k/s^2 ds >0.

This recovers the familiar finite induced coefficient. It does NOT cancel
the separate B_phys. For x=Delta=1:

| a | B_phys, k=2 | C_phys, k=2 |
|---|---|---|
| .5 | .0072678345 | .0005191176 |
| .125 | .0075942202 | .0005620632 |
| .015625 | .0075389561 | .0005526776 |
| 0, limiting integrals | .0075364150 | .0005522513 |

The dimensionless ratio B_phys/(C_phys*p^2) remains nonzero for fixed
physical momentum and diverges as p->0. Finite Newton normalization is
therefore insufficient for the claimed massless response in this regulator.

## The three-moment repair and its limitation

For k=3, split the restoring integral at t=1 and t=a^-2. The bound on H
and 1-exp(-y)<=min(y,1) gives B_phys=O(a^2 log(1/a)). Keeping the leading
large-t term gives the more precise asymptotic

    B_phys(a) = -[Delta^3/(128*pi^2)] a^2 log(1/a^2) + O(a^2).

Consequently it tends to zero but is negative at sufficiently small a.
For x=Delta=1, C_phys tends to .0001936185234>0. Examples:

| a | B_phys, k=3 | C_phys, k=3 |
|---|---|---|
| .25 | 2.44395e-5 | .0002010500 |
| .125 | -1.33209e-5 | .0001954497 |
| .015625 | -1.04178e-6 | .0001936455 |
| 0 | 0 | .0001936185 |

The difference quotient of B_phys/a^2 between a=.001 and .0001 agrees
with the predicted logarithmic slope -1/(128*pi^2). The response at any
fixed nonzero physical p can approach a positive massless kernel, while
at fixed small a the kernel is negative sufficiently close to p=0 by
continuity. These limits are not interchangeable in a claim of a stable
Gaussian measure. The uniform mode itself is already unstable if included.
Excluding it does not eliminate all sufficiently low nonzero momenta in
infinite volume. A finite-band or fixed-volume prescription must say what
stabilizes or excludes those modes before declaring a physical vacuum.

This is a necessary stability check, not a proof that no repaired model
exists. A nonlinear phase, different regulator, or added counterterms may
change the outcome and must be assessed as additional physics.

## Positive Fock space does not identify the determinant functional

Take literally a normal-ordered Hamiltonian H=sum dGamma_+/- (h_n) with
h_n=K+x_n>0. Its positive Hilbert space and unitary evolution are not in
dispute. But its ordinary thermal partition function is

    Z_Fock = product_even det(1-exp(-beta*h_n))^(-d_n)
             product_odd det(1+exp(-beta*h_n))^(d_n),
    d_n=binomial(k,n).

This is not exp[-sum_n w_n Tr log(h_n)]. For a one-mode K=1, x=Delta=1,
k=2, the formal static determinant derivative with respect to K is

    1/2-2/3+1/4 = 1/12.

The derivative of -log Z_Fock is instead beta times the sum of Bose and
Fermi mean occupations with POSITIVE multiplicities. It tends to zero
as beta->infinity; at beta=20 it is below 1e-15. A direct truncated
occupation trace verifies this independently of the analytic formula.

Thus positivity of a transfer Gram matrix does not establish that this
Hamiltonian induces the asserted geometry weight. This is not a claim
that fermionic loops require negative-norm states. A suitable dynamical
path integral, temporal kinetic operator, vacuum prescription and physical
fermionic field content can produce determinant signs, but the equality
of the physical generating functional and the proposed geometry functional
must be demonstrated. Appending a geometry-dependent c-number energy to
force equality would be an extra interaction, not a consequence of Fock
positivity.

## Verification and decision

Seven tests cover independent angular heat moments, four-dimensional
single-species quadrature, direct signed sums, continuum coefficient
identities, mass-step dependence, finite-cutoff instability and the Fock
trace. None is a record-redundancy test.

    python -m unittest test_balanced_lattice_response -v
    python balanced_lattice_response.py

Retain F1/F2 as a reproducible obstruction/repair audit. Do not promote this
record-lattice construction to a common-unitary-origin example. There are
two distinct missing links: a stable physical geometric response and a
unitary model that actually generates its claimed influence functional.
Before any next record calculation, the SAME microscopic model must supply
that functional, its retarded/noise kernels and physical fragment readout.
Further spectral-ladder sweeps alone would not advance the common-origin
objective. A candidate original technical note is possible only after a
separate priority and independent derivation audit.
