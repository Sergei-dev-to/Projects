# Full thermal distinguishability through Majorana weights

Status: exact finite-size identities and checked diagnostic. These use known
weight-enumerator methods; no novelty claim for the identities. The proposed
large-N application remains unsolved.

## Exact operational bound

Let D=rho(beta_1)-rho(beta_2), and let Gamma_S be normalized Hermitian
Majorana monomials, with Gamma_S^2=I and
Tr(Gamma_S Gamma_T)/d=delta_ST. Define

    c_S = Tr(D Gamma_S),    W_k = sum_{|S|=k} |c_S|^2.

For a uniformly selected even-size flavor subset A of size n, restricting
the even state to its fermionic algebra gives the exact identity

    S_n := mean_A [d_A Tr(D_A^2)]
         = sum_{k=0}^n choose(n,k)/choose(N,k) W_k.

Every degree-k monomial survives in choose(N-k,n-k) subsets. Orthogonality
then gives the formula. No disorder averaging, ETH, Gibbs approximation to
rho_A, or energy-only assumption enters this step. The Majorana degree is
not the number of qubits occupied by its Jordan-Wigner Pauli string.

The equal-prior error of an optimal single-fragment measurement obeys

    mean_A P_error(A) >= max(0, 1/2 - sqrt(S_n)/4),
    Pr_A[P_error(A) <= epsilon] <= min(1, S_n/[4(1-2 epsilon)^2]).

The first inequality follows from the Schatten norm bound and Jensen's
inequality; the second follows from Markov's inequality. These constrain
typical fragments, not the best adaptively selected fragment or partition.
Disjoint fragment readouts also require an independently stated operational
protocol. They are not a consequence of this static average.

The identity belongs to the established operator-weight/purity framework;
see [Rains, quantum weight enumerators](https://arxiv.org/abs/quant-ph/9612015)
and the generalized operator enumerators in
[Cao et al., PRX Quantum 5, 030313](https://doi.org/10.1103/PRXQuantum.5.030313).
The application here uses fermionic degree and a difference of thermal
states, with its counting identity derived explicitly above.

## Why energy alone cannot supply the required upper bound

For quartic SYK, H lies entirely in degree four. Therefore Cauchy-Schwarz
gives the exact lower bound

    W_4 >= [Tr(D H)]^2 / [Tr(H^2)/d].

The right side is the squared projection onto the energy direction. It does
not upper bound all degree-four information. Hence controlling high-degree
tails alone does not justify energy-only thermal discrimination.

This is visible in the finite-size data. For N=16, three disorder seeds,
the medians are:

| beta pair | energy projection / W_4 | degree-four share of S_8 | global error |
| --- | --- | --- | --- |
| 1, 4 | 0.7024 | 0.9991 | 0.3099 |
| 4, 16 | 0.1503 | 0.9929 | 0.2342 |
| 16, 64 | 0.0048 | 0.9822 | 0.2557 |

Thus the missed response in this diagnostic is mainly *within* degree four,
not primarily in higher-degree operators. This is a finite-N finding, not
a statement about the controlled Schwarzian regime. At these sizes low
temperatures resolve sparse low-energy spectra; one cannot extrapolate the
ratios into large-N physics without controlling that limit.

The mean-error lower bounds for n=8 are respectively 0.4540, 0.4307, and
0.4098. They are mathematically valid for each sample before taking medians,
but the full system is not highly distinguishable either. No compelling
public/private separation follows from this small benchmark.

## Reproducibility

`thermal_weight_access.py` computes all coefficients with a tensor Pauli
transform and an exact Jordan-Wigner degree map. `thermal_weight_results.json`
stores 18 spectra for N=12,16, three seeds, and three temperature pairs.
Three tests compare every coefficient at N=8 with direct Majorana products,
check Parseval and direct fragment reduction, and check a saturating
combinatorial example of the readable-fraction bound.

## Route to a controlled calculation

Define W(z)=sum_k W_k z^k. Since the weights are nonnegative,

    S_n <= W(n/N).

Introduce the linear degree filter D_z(Gamma_S)=z^|S| Gamma_S. Then

    W(z)=d Tr[(rho_1-rho_2) D_z(rho_1-rho_2)].

This is a difference of two self-overlaps and two mixed-temperature overlaps.
It supplies a route through replicated or doubled thermal path integrals.
The mixed overlap cannot simply be replaced by a thermal purity at an
average temperature: the degree filter does not generally commute with
thermal evolution as a superoperator. The cancellation in the difference
must be controlled, especially at small fragment fraction.

The obvious related methods are those of
[Qi and Streicher, 1810.11958](https://arxiv.org/abs/1810.11958), which already
study finite-temperature operator size in SYK. Their ordinary normalized
size distribution is not automatically the present mixed-temperature
difference, and mean size cannot control the low-degree tail needed here.
Read and adapt the actual generating function before asserting a new result.

Promotion requires a controlled bound or asymptotic for these overlaps in
a regime with good global discrimination and a semiclassical gravitational
sector. Another finite-size weight scan would not meet that requirement.
