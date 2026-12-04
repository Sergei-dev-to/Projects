# Radius lag is not fixed geometry

Date: 2026-09-07. Status: bounded continuation completed. Five new tests.
No original common mechanism established. Stop matched-moment parameter
scans as a route to that claim; retain the joint solver as a benchmark.

## The comparison actually tested

Continue `MATRIX_JOINT_SINGLET_RESULT.md` with its equal-energy and
equal-initial-quadratic-moment source pair. Put

    D = <(x^2)^2>_B - <(x^2)^2>_A = 6 + sqrt(15/2),
    C = |x cross y|^2,
    Delta O = <O>_B - <O>_A.

The previous receiver-momentum signal is real, but a small source-radius
change is not evidence that the geometry has stayed fixed. The relevant
short-time results in the same joint unitary model are

    Delta p_y^2 = 4 g^4 D t^2 + O(t^4),
    Delta C     = -2 g^2 D t^2 + O(t^4),
    Delta x^2   = (2/3) g^4 D t^4 + O(t^6),
    Delta y^2   = (4/3) g^4 D t^4 + O(t^6).

Real initial wavefunctions, a real Hamiltonian and these time-reversal-even
observables make their expectations even in time. These are moment
expectations, NOT retarded susceptibilities or a derived metric.

## Independent derivation

Writing R_x=<x^2> and P_x=<p_x^2>, the exact moment equation is

    R_x'' = 2 P_x - 2 R_x - 4 g^2 <C>.

Initially the matched pair has Delta R_x=Delta P_x=Delta C=0,
and Delta P_x''=0. In C'', the first differing term comes from
accelerating y with its x-dependent force. It gives

    Delta C''(0) = -4 g^2 D.

Consequently Delta R_x''''(0)=16 g^4 D. For the receiver,
Delta P_y''(0)=8 g^4 D, hence Delta R_y''''(0)=32 g^4 D.
The displayed t^4 coefficients follow by dividing by 4!.

This explains the two-power lag in radius response. The noncommutativity
invariant changes at the SAME order as the receiver-momentum signal;
indeed Delta p_y^2 = -2 g^2 Delta C + O(t^4). Calling only the slowly
changing radius 'geometry' would manufacture the claimed separation.
Conversely, C itself is not a complete geometric or causal observable.
The calculation neither proves nor disproves a common origin in other
regimes or models.

## Numerical verification

`matrix_source_response.py` evaluates Taylor coefficients using independent
Krylov powers of the projected polynomial Hamiltonian. At g=0.3:

| Quantity | Coefficient order | Analytic coefficient | Numerical, cutoff12 |
| --- | --- | --- | --- |
| Delta p_y^2 | t^2 | 0.283131054316 | 0.283131054316 |
| Delta C | t^2 | -1.572950301755 | -1.572950301755 |
| Delta x^2 | t^4 | 0.047188509053 | 0.047188509059 |
| Delta y^2 | t^4 | 0.094377018105 | 0.094377018106 |

Cutoff14 agrees within the tested numerical tolerance. Direct unitary
evolution at t=0.025 gives all four scaled leading coefficients within
one percent of their limits. Higher-order truncation errors must still be
controlled before using longer-time expansions. No derivative extraction
from an unstable polynomial fit was used.

## Which moments does the receiver couple to?

There is a second important qualification to the earlier interpretation.
The interaction can be written

    H_int = g^2 sum_ij A_ij(x) y_i y_j,
    A_ij = x^2 delta_ij - x_i x_j.

Although the two source states agree in quadratic moments of x and p_x,
they do NOT agree in the second moments of the actual coupling operators A.
Isotropy gives

    <A_ij> = (2/3) <x^2> delta_ij,
    Delta Cov(A_ij,A_kl)
      = D [(2/5) delta_ij delta_kl
           + (1/15)(delta_ik delta_jl + delta_il delta_jk)].

Independent three-oscillator matrix-element tests check diagonal variance,
cross-diagonal covariance and off-diagonal variance. Thus a second-order
noise treatment retaining the correct coupling-operator covariance already
has the data needed for the leading signal. We have NOT demonstrated a
signal beyond matched coupling noise spectra, let alone a failure of every
Gaussian effective-environment description. A closure in fundamental x
moments and a cumulant expansion in A are different approximations.

## Literature and promotion decision

[Norris, Paz-Silva, Viola, 1512.01575v1](https://arxiv.org/html/1512.01575)
has been read through its main-text conclusion; supplementary derivations
have not been audited. It develops probe-based access to coupling-operator
cumulants, with examples of nonlinear coupling to Gaussian sources and
non-Gaussian quantum environments. That supplies direct conceptual prior
for the noise-sensing interpretation. It is not the same matrix calculation,
and does not establish priority for our numerical diagnostic.

Our result is more elementary than a higher-polyspectrum reconstruction:
the coupled-operator variance already differs. Do not present this as an
original connection between inaccessible quantum content and spacetime.
Keep the solver and exact checks; stop this matched-moment scan.

## Return to a geometric regime

The next candidate must contain a separately identifiable geometric regime,
not acquire that name from a radius observable. The initial primary read of
[Kawahara, Nishimura, Takeuchi, 0704.3183v2](https://arxiv.org/html/0704.3183)
covers Introduction, Section2 and Section3.1. Their three-matrix quantum
mechanics has a flux-dependent fuzzy-sphere branch, an adjoint harmonic
fluctuation operator and a large-N stability boundary. These are equilibrium
results; they are not yet a unitary record-production calculation. The
background flux is an input. Gauge-fixing and ghost determinants cannot be
relabelled physical receiver modes, and the branch instability is not
automatically a globally determined phase transition.

NEXT: finish the relevant stability/phase discussion in0704.3183 and derive
the actual physical fluctuation Hamiltonian around the sphere, with Gauss
reduction and the collective radial mode separated. Ask whether the same
physical modes can dynamically distinguish alternative collective radii
while controlling radial stability. Do not count conditional vacuum
overlaps alone as public records or fit a record threshold to a known
critical coupling. This is an admission calculation, not a new mechanism.

### Working fluctuation derivation to verify next

For the three-matrix potential above, expand X_i=kappa L_i+A_i with
adjoint operators mathcal L_i=[L_i, .]. Direct differentiation suggests
the full classical Hessian

    (K A)_i = kappa^2 (mathcal L^2 A_i - mathcal L_i mathcal L_j A_j)
              + 2 i kappa (alpha-kappa) epsilon_ijk mathcal L_j A_k.

This is OUR working calculation, not a completed verification or quotation.
At kappa=alpha the longitudinal directions should be gauge zero modes.
For divergence-free spin-l vector harmonics with total spin j=l+/-1,
angular-momentum addition predicts

    lambda_(l,+) = kappa*l*[kappa*(l-1)+2*alpha],
    lambda_(l,-) = kappa*(l+1)*[kappa*(l+2)-2*alpha].

The l=1,j=0 branch is collective radial motion, with eigenvalue
2*kappa*(3*kappa-2*alpha), consistent with differentiating the classical
radial potential. All these formulae still need direct finite-matrix
Hessian checks, normalization checks and actual constraint reduction.
Off-shell longitudinal Hessian eigenvalues need not vanish: a curved gauge
orbit through a nonstationary point also samples the first derivative.
Do not confuse that fact with gauge-symmetry breaking.

This is especially relevant because an off-shell effective-action
determinant is not automatically the physical fluctuation Hamiltonian.
Check the source's omitted quadratic term and its large-N scope before
using its determinant to define conditional quantum states or records.

Searches found no local prior read of0704.3183. Nearby new titles2608.29686
and2609.00328 were search leads only and have NOT been reviewed. Neither
absence from the local notes nor a novel-sounding abstract implies priority.

## Reproduction

    python matrix_source_response.py
    python -m unittest test_matrix_source_response test_matrix_joint_singlet test_matrix_invariant_readout -v

22 tests passed in7.718s. Five new response tests cover the analytic
orders, noncommutativity relation, direct evolution, cutoff stability and
actual coupling-operator covariances. Session20454 completed to exit0.
Historical full suite not rerun; goal active and unmet.
