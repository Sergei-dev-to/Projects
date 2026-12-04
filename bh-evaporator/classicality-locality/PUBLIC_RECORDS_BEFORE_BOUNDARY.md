# Public records before the rank-one instrument boundary

Date: 2026-09-06. D3 criterion control, not a new emergence mechanism.

## Result and scope

In the SAME unitary spin-monitoring model, many disconnected field fragments
can carry reliable records while the normalized fine-record measurement
effect remains far from every rank-one projector. There is an asymptotic
regime where the number of good records diverges, their joint error vanishes,
and the effect's effective rank also diverges. Fixed positive anisotropy does
not prevent the record statement. The exact effect spectrum comparison is
isotropic only.

This answers a necessary-criterion question; it does not solve Jackson/Caves'
late-time anisotropic filtering problem. Nor does it derive spatial geometry.
The relevant prior art already includes classical spin behaviour under coarse
resolution and unitary environmental record amplification. No priority claim
is established for this comparison or for its elementary proof.

## Supplied unitary model

Take a spin-j irrep, no source Hamiltonian, three independent vacuum fields,
and Hermitian couplings L_a = sqrt(gamma*g_a) J_a, with fixed g_a > 0.
The source/field dynamics is the unitary vacuum dilation

```
dU = [sum_a L_a(dB_a^dagger-dB_a) - (1/2)sum_a L_a^2 dt] U.
tau = gamma*T;  G = diag(g_x,g_y,g_z).
```

This notation is a continuum limit of unitary Gaussian-meter collisions,
not fundamental stochastic collapse. The input field factorization, clock,
three axes, spin algebra, and readout quadratures are supplied. They are not
derived locality. Fresh time bins cease interacting after their collision.
An orthogonal change of axes covers any real positive monitoring matrix G.

For a spin-coherent input |n>, compare the exact joint state |Psi_n> with

```
|Phi_n> = |n> tensor |alpha_n>,
alpha_{n,a}(t) = sqrt(gamma*g_a)*j*n_a,  0 < t < T.
```

The reference field is a tensor product of coherent states over disjoint
bins. No such factorization is assumed for the actual field.

## Full-state bound

Contracting the output with this coherent reference gives exactly

```
<Phi_n|Psi_n> = <n|exp[-tau*Q_n/2]|n>,
Q_n = sum_a g_a (J_a-j*n_a)^2 >= 0.
```

For example, a single Gaussian-meter pulse has its Kraus operator relative
to standard-normal measure given by

```
R_L(z) = exp[sqrt(dt)*z*L-dt*L^2],
E_z[R_l(z)*R_L(z)] = exp[-dt*(L-l)^2/2].
```

Trotter composition gives the contraction above. The spin-coherent variances
are Var(J_a)=j*(1-n_a^2)/2. Jensen's inequality for the positive spectral
measure of Q_n therefore yields

```
F_joint >= exp[-c(n)*j*tau],
c(n) = (tr G - n^T G n)/2,
D_joint <= delta_n = sqrt(1-exp[-c(n)*j*tau]).
c(n) <= c_max = (tr G - g_min)/2.
```

F_joint here is squared pure-state overlap; D is trace distance. The bound
also controls each marginal and every joint measurement on the source and
outputs. For G=I, |n> is an eigenvector of Q_n with eigenvalue j, so the
joint overlap is exactly exp[-j*tau/2]. For the coherent input the reduced
source fidelity is at least exp[-c(n)*j*tau].

## Actual records, including their joint failure

Divide each field into R equal time bins. Observer r owns bin r in all
three streams and measures its integrated amplitude quadrature Y_{a,r}.
Write ell=T/R. In the reference product state,

```
Y_{a,r} ~ Normal(2*sqrt(gamma*g_a)*j*n_a*ell, ell),
n_hat_{a,r} = Y_{a,r}/(2*sqrt(gamma*g_a)*j*ell).
z_a = 2*epsilon*j*sqrt(g_a*tau/R).
```

All reference errors are independent, hence their exact joint failure is

```
p_ideal = 1 - [product_a (1-2*Phi(-z_a))]^R.
P_actual(any r,a: |n_hat_{a,r}-n_a| > epsilon) <= p_ideal + delta_n.
```

Cap probabilities at one. Crucially, delta_n is added ONCE to this joint
event, not R times. This is a coordinate error, not an angular error.
The actual output may have correlated errors; the full-state bound includes
them. Finite integrated quadratures suffice for the readout. The continuous
fine-record instrument used below is a compatible refinement, not a second
source interaction.

For fixed desired trace-distance penalty d0 and ideal failure p, a convenient
sufficient condition follows from a Gaussian tail union bound:

```
R*log(3R/p)/(2*g_min*epsilon^2*j^2) <= tau
tau <= -log(1-d0^2)/(c_max*j).

j >= c_max*R*log(3R/p)/(2*g_min*epsilon^2*(-log(1-d0^2))).
```

There is no universal critical spin or state count. Resolution, redundancy,
allowed disturbance, anisotropy, and monitoring normalization all matter.
In particular, with fixed coupling kappa to J_a/j rather than fixed gamma
to J_a, gamma=kappa/j^2. The scaling below then takes T=j^(1-beta)/kappa,
not a vanishing physical time. Each fragment lasts j^(1-beta-alpha)/kappa.
This avoids inferring arbitrarily fast recording from a fixed-bandwidth bath;
fresh field capacity and increasing observation time are still resources.

## Comparison with the physical instrument law

For isotropic monitoring, the normalized input effect has eigenvalues
proportional to exp(2*a*m), m=-j,...,j. D2 gives its actual Born radial law:

```
a^2/tau ~ noncentral-chi-square(df=3, noncentrality=(2j+1)^2*tau).
lambda_2/lambda_1 = exp(-2*a),
lambda_max = (1-exp(-2*a))/(1-exp(-2*(2j+1)*a)),
effective_rank = 1/Tr(rho_effect^2) = tanh((2j+1)*a)/tanh(a).
```

The radial distribution, unlike the angular distribution, is independent of
the input state within the irrep. It therefore applies to the cat below too.
This is the effect on the INPUT Hilbert space, not the conditional source
state. All finite-time effects still have full matrix rank; concentration,
not literal rank loss, is at issue.

Take tau=j^(-1-beta), R approximately j^alpha, where 0<beta<1 and
0<alpha<1-beta. Fixed positive G and fixed epsilon give

```
delta = O(j^(-beta/2)) -> 0,
z_min^2 = O(j^(1-beta-alpha)) -> infinity,
p_ideal -> 0 even for all R fragments together.
```

In the isotropic case, a/(2*j^(-beta)) converges in probability to one.
Consequently

```
lambda_2/lambda_1 -> 1,
lambda_max ~ 4*j^(-beta) -> 0,
effective_rank ~ j^beta/2 -> infinity.
```

The minimum trace distance of the normalized effect to ANY pure state is
1-lambda_max, which approaches one. Thus public finite-resolution records
do not require near-rank-one effects. The effects still resolve a shrinking
classical angular region containing many quantum-scale distinguishable
states. This is not a contradiction of phase-space measurement theory.

For beta=1/2, alpha=1/4, epsilon=.3:

| j | R | isotropic all-record failure bound | G=(.8,1,1.2) bound | isotropic effective rank lower bound, probability .95 |
|---:|---:|---:|---:|---:|
| 1e4 | 10 | .932035 | .957805 | 46.103 |
| 1e8 | 100 | .010001 | .010497 | 4959.09 |
| 1e12 | 1000 | .001000 | .001049 | 499589 |

The first row is deliberately retained: this sufficient certificate is poor
there. For j=1e8 the isotropic effect has lambda_max <=.000403219 and
lambda_2/lambda_1 >=.99959678 with probability .95. The table does not assert
independence between the spectral and record-success events. Their joint
success is bounded by the union bound.

## A quantum-superposition control

Starting in a coherent state would by itself test recordability, not the
decoherence of a superposition. Also consider the normalized antipodal cat

```
|cat> = (|n>+|-n>)/sqrt(2),
|Phi_cat> = (|n>|alpha_n>+|-n>|alpha_-n>)/sqrt(2).
```

The source branches are exactly orthogonal. Linearity and the branch norm
bounds give D(Psi_cat,Phi_cat) <= 2*sqrt(1-exp[-c(n)*j*tau/2]), capped at one.
In the isotropic case this improves to the EXACT pure-state trace distance
sqrt(1-exp[-j*tau]): the cross contractions vanish because Q_{+/-n} is a
function of J_n and the source branches have different eigenvalues.

Define S=j^2*tau*n^T G n. A fixed matched homodyne sign decoder on a single
bin has reference error Phi(-2*sqrt(S/R)). The all-bin failure is
1-[1-Phi(-2*sqrt(S/R))]^R, plus the cat trace-distance penalty. Success is
defined by agreement with a final source projection onto |+n> or |-n>;
population outside that two-dimensional source space counts as failure.
Thus no initial classical mixture is silently substituted for the cat.

The two total coherent field branches overlap by exp(-2*S). Tracing out all
but one bin leaves source-plus-bin within exp[-2*S*(1-1/R)]/2 of its equal
branch mixture in the reference state, plus the cat error for the actual
state. The source alone is correspondingly close to its equal mixture.
Global evolution nonetheless remains pure. Phase is hidden in joint
correlations, not destroyed. For j=1e8, tau=1e-12, R=100, n=(.3,-.4,sqrt(.75))
and G=(.8,1,1.2), both the all-bin sign failure and source-plus-bin mixture
distance have bounds below .014.

This is a quantitative realization of the familiar Darwinist public-bit /
globally encoded phase distinction. It does not establish its gravitational
origin. It shows why effect purity is an inappropriate proxy for that
distinction even in the same instrument.

## Literature and decision

- [Jackson/Caves, 2107.12396v3](https://arxiv.org/html/2107.12396v3), sections
  3.1.3 and 3.7-3.8: direct spin-instrument construction and anisotropy
  question. The present short-time state-family bound does not solve their
  operator-level approximation or its long-time extension.
- [Jackson, 2510.13980v2](https://arxiv.org/html/2510.13980v2), sections IV-VI:
  instrument composition, group convolution, and universal simulation
  structure. Relevant main sections and concluding remarks were read; this
  was not a citation-by-citation audit of every antecedent. No operational
  anisotropy theorem matching the target was identified there.
- [Genoni/Lami/Serafini, 1607.02619](https://arxiv.org/pdf/1607.02619), section
  5: conditional Gaussian covariance obeys a Riccati equation. Reproducing
  tangent-plane squeezing alone would not be a new result, which is why
  D3 switched to a full-output bound before running a trajectory scan.
- [Kofler/Brukner, quant-ph/0609079](https://arxiv.org/pdf/quant-ph/0609079):
  macroscopic spin behaviour depends on measurement resolution; resolving
  individual levels is not required for classical behaviour. This is direct
  conceptual prior art against calling the scale separation itself a new
  discovery. Their analysis also explicitly acknowledges supplied structure
  in the definition of coarse-grained observables.
- [Zwolak/Riedel/Zurek, 2016](https://www.nature.com/articles/srep25277):
  distinguishability of environmental fragments quantifies record
  amplification. The cat control uses this established mechanism.

Decision: retain the bound as a verified criterion control. Do not identify
the instrument's rank-one boundary with the onset of public classicality.
The late-time anisotropic phase-space limit remains unproved here, but
solving it alone would no longer address the proposed onset identification.
The original question about a common origin of records and causal geometry
remains open. The next mechanism search must target access and causal
organization, not replace them by effect purity or a phase-space metric.

## Reproduction

```
python -m unittest test_continuous_spin_records -v
python continuous_spin_records.py
```

Eight tests cover independent Gaussian-meter quadrature, completeness,
coherent-reference contraction and its Trotter limit, physical output
characteristic functions, the anisotropic fidelity bound, exact finite-spin
spectra and Born quantiles, large-spin record certificates, and the cat
control against an independently evolved Lindblad density matrix. Large-j
certificates use formulas, not huge dense matrices or Monte Carlo samples.
