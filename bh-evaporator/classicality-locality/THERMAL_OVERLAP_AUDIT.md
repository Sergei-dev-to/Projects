# Mixed-temperature overlap: exact formulation and prior-art boundary

Status: exact formulation checked; the standard weak-twist solution does not
control the small-fragment bound. Five tests in `test_thermal_overlap.py`.

## Exact normalization

For density matrices rho_a=exp(-a H)/Z(a), define

    C_ab(z) = d Tr[rho_a D_z(rho_b)],  D_z(Gamma_S)=z^|S| Gamma_S.

The thermal-difference weight polynomial is C_aa+C_bb-2 C_ab. Necessarily

    C_ab(0)=1,   C_ab(1)=d Z(a+b)/[Z(a)Z(b)].

In doubled operator Hilbert space, with unnormalized |I> of norm sqrt(d),

    C_ab(exp(-mu)) = d/[Z(a)Z(b)]
        <I| exp[-a(H_L+H_R)/2] exp(-mu n)
             exp[-b(H_L+H_R)/2] |I>.

The Euclidean contour has total length a+b, with the two twist locations
at b/2 and a+b/2. They divide it into arcs of lengths a and b. Unequal
temperatures remove the symmetric equal-arc simplification.

For equal temperatures only, the normalized Qi-Streicher thermal generating
function Q_beta(mu) for |sqrt(rho_beta)> obeys

    C_aa(exp(-mu)) = d Z(2a)/Z(a)^2 * Q_(2a)(mu).

Thus replacing rho by sqrt(rho) without doubling the inverse temperature
and restoring the purity factor gives the wrong object.

## Exact noise representation

For parity-even operators, apply independently for every normalized Majorana
psi_j=sqrt(2) chi_j the channel

    M_j(X) = (1-p) X + p psi_j X psi_j,  p=(1-z)/2.

On an even monomial this multiplies by z precisely when j is present, so
the product channel equals D_z on the whole even algebra. On odd operators
the degree rule is different; the code rejects those inputs.

Equivalently, average over flavor sign flips of the couplings. Each flipped
Hamiltonian is unitarily equivalent to H, and therefore has exactly the same
spectrum and partition function. Replacing this by two independently sampled
Gaussian Hamiltonians of a chosen covariance is not an exact operation.

The coefficient implementation agrees with this independent channel
calculation, including both endpoint normalizations and the thermal-difference
cancellation. The sign-flipped Hamiltonian is checked term by term.

## Literature audit

[Qi and Streicher, 1810.11958v3](https://arxiv.org/html/1810.11958), sections
2.3, 3.3, 4.2 and 5.1, provide the operator generating function and twist.
Their explicit large-q approximation keeps q mu finite (with a subsequent
thermal rescaling). Our small-fragment bound evaluates z=n/N tending to
zero, hence mu=log(N/n) becomes large. That approximation does not justify
this limit. A narrow distribution near its mean also does not bound the
low-degree tail after the large purity prefactor is restored.

The noise channel above is already equation 5a of
[Kim, Altman and Lee, 2410.24225](https://arxiv.org/html/2410.24225).
They study coherent information and noise thresholds of SYK codes. No
novelty is claimed for the channel or its relationship to holographic codes.
Our two-temperature overlap is a different observable, not yet an established
new physical result.

The next calculation therefore treats specific low-degree contributions
directly, with known fixed-realization corrections retained. Its result and
remaining limitations are in SYK_ANGULAR_THERMOMETRY.md.
