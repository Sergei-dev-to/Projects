# Gauge-invariant records of a matrix separation

2026-09-06. Status: analytic conditional-sector bound with independent numerical
checks. Potentially useful matrix-record construction; novelty not established.

## Question and answer

Does the apparent record in a fast matrix require reading the slow matrix X
to label its off-diagonal elements? Not always. For traceless SU(2) matrices,
the environment-only invariant Tr(P_Y^2) retains a calculable fraction of the
fixed-eigenframe quantum Fisher information about the separation.

This passes a concrete access gate that the X-labelled link observables did
not pass. It is NOT evidence that a single measurement gives an accurate
classical record, that many independent observers have access, or that spatial
locality or gravity has emerged.

## Setup and physical observable

Write X and Y as three-component vectors in an orthonormal Pauli basis. Gauge
SU(2) acts as simultaneous SO(3) rotations. Conditional on X having fixed
radial separation r and orientation n, the Y Gaussian vacuum has one oscillator
of frequency m parallel to n and two of frequency

    omega = sqrt(m^2 + g^2 r^2)

perpendicular to it. Here m>0 so all three vacua are normalizable. The full
singlet ansatz integrates over the unphysical orientation with the appropriate
slow radial wavefunction. Any Y-only invariant measurement has the same
statistics in each orientation, hence also after tracing over X's orientation.

Use S = Tr(P_Y^2) = |p_Y|^2, up to a fixed convention-dependent normalization.
It commutes with the Gauss generators and involves no X operators. In the
conditional vacuum, with hbar=1,

    S = Z + T,
    Z ~ Gamma(shape=1/2, scale=m),
    T ~ Gamma(shape=1, scale=omega),

with independent Z and T. This is a statement about the outcome distribution
of an invariant measurement, not an assertion that the physical Hilbert space
factorizes into charged link oscillators.

## Information bound

Let theta=log(omega), keeping m fixed. The full fixed-frame pure-state QFI is
one: each of the two transverse real oscillators contributes 1/2. For S,

    E[S] = m/2 + omega,
    Var(S) = m^2/2 + omega^2,
    partial_theta E[S] = omega.

Cauchy-Schwarz applied to the classical score gives the lower bound; data
processing from the fully resolved momenta gives the upper bound:

    1 / [1 + (m/omega)^2/2] <= I_theta(S) <= 1.

Consequently this particular invariant observable retains at least 2/3 of
the fixed-frame information and becomes asymptotically sufficient as
omega/m grows. At omega=m the value is exactly 2/3. At r=0, the QFI for r
itself is zero because partial_r omega=0; the finite statement at that endpoint
is for the auxiliary frequency parameter, not finite sensitivity to r.

For r>0, multiply all information quantities by (partial_r log omega)^2.
Combining with MATRIX_RECORD_RESPONSE.md gives, in the radial conditional sector,

    4 W_Q / [1 + (m/omega)^2/2] <= I_r(S) <= 4 W_Q,
    W_M = W_Q / omega.

Thus the difference between accessible information and dynamical response
is not merely an artifact of reading gauge-dependent link components.

## Independent numerical calculation

The exact probability density for omega>m is

    p(s) = exp(-s/omega) erf(sqrt[s(1/m-1/omega)])
           / [omega sqrt(1-m/omega)],   s>=0.

At omega=m it is Gamma(3/2, scale=m). Direct score integration gives:

| omega/m | Lower bound | Actual I_theta(S) |
|---|---:|---:|
| 1 | 0.666667 | 0.666667 |
| 2 | 0.888889 | 0.892026 |
| 4 | 0.969697 | 0.970664 |
| 10 | 0.995025 | 0.995115 |
| 100 | 0.999950 | 0.999950 |

Numerical tests also check the convolution directly, moments, analytic score
against finite differences, rotational invariance, and sampled distributions.

For a binary frequency ratio two, a single S readout still has error about
0.375 at large omega/m. Nearly complete Fisher information is not the same
as a nearly perfect single-shot record. Macrofragments or larger matrices
would need an actual error calculation.

## Scope, priority, and next test

This uses the conditional Gaussian matrix states already studied in
[Hampapura, Harper, Lawrence](https://arxiv.org/html/2012.15683), and ordinary
Fisher-information inequalities. Reference-frame dependence of records is
already studied by [Le, Mironowicz, Horodecki](https://arxiv.org/abs/2006.06364).
Our particular invariant readout and explicit fraction bound have not yet
been matched to an earlier derivation, but the calculation is too elementary
to justify a discovery claim on that basis. No comprehensive citation audit
or full interacting-state calculation is complete.

With several fast matrix species, their separate invariant algebras commute,
and their S outcomes are conditionally independent in a product BO vacuum,
even after common orientation averaging. This supplies a possible redundancy
construction but also supplies the species count by hand. It does not explain
the emergence of many local observers.

A more relevant next test is large-N spectral rigidity: can disjoint momentum
eigenvalue readouts in ONE fast matrix carry repeated records of the slow
matrix's scale? Those observables are gauge invariant without consulting X.
The distinction between commuting algebraic readouts and cheaply accessible
spatial fragments must remain explicit. This is a candidate connection to
test, not a conclusion from the present SU(2) result.

## Reproduction

    python -m unittest test_matrix_invariant_readout -v
    python matrix_invariant_readout.py --output matrix_invariant_readout_results.json
