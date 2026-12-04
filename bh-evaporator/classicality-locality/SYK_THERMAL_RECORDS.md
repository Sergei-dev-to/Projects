# Thermal records and the Schwarzian regime: first feasibility test

Status: finite-size diagnostic and literature audit. No new common mechanism
or large-N record threshold established. This is ordinary quartic SYK, not
the previously closed double-scaled SYK detector-resource proposal.

## Question worth retaining

Do the conditions for a semiclassical low-energy gravitational description
also guarantee independently readable records of its thermodynamic state?
A separation would constrain the proposed identification of classicality
with spacetime emergence. Coincidence alone would not establish causation.

Specify the access: an instantaneous measurement on n flavor Majoranas,
with no later interaction with their complement. This is not a bulk spatial
region, a detached detector record, or a finite-duration thermometer. Access
over time must be analyzed separately; the model already supplies time.

## Prior work and overlap

- [Cao and Nussinov, 2603.15743v2](https://arxiv.org/html/2603.15743v2)
  derive thermodynamic record redundancy under subsystem thermalization.
  Their all-to-all discussion explicitly includes SYK and estimates
  n_* ~ N^((q-1)/q), R ~ N^(1/q). Energy-density separation and preparation
  matter. Neither thermal records nor that all-to-all scaling is new here.
- [De Pasquale et al., 2016](https://www.nature.com/articles/ncomms12782)
  define reduced-state inverse-temperature QFI as local thermal susceptibility.
  This already distinguishes optimal local thermometry from local heat
  capacity. Using the metric is not a novelty claim.
- [Huang and Gu, 1709.09160](https://arxiv.org/abs/1709.09160)
  derive an upper bound on eigenstate subsystem entropy and argue saturation
  at leading extensive order in SYK. The bound does not prove small trace
  distance to the maximally mixed state. Nor does its saturation at extensive
  order control the subextensive information needed for our question.
- [Bentsen, Nguyen and Swingle, 2310.07770v2](https://arxiv.org/html/2310.07770)
  connect approximate SYK code distance to long wormholes. They calculate
  two-sided fragment-reference mutual information and discuss temperature
  scaling and extrapolation limitations, including in Appendix F. This is
  direct prior work for the privacy/geometry connection, not our discovery.
  Their fixed-ensemble reference correlation is not identical to binary
  discrimination between two different canonical temperatures.
- [Chandrasekaran and Levine, 2203.05058](https://arxiv.org/html/2203.05058)
  connect SYK reconstruction, modular inclusions, and emergent bulk structure.
  A generic claim that SYK information access relates to geometry is already
  covered. Neither paper by itself provides a new record-formation mechanism.

The bounded search did not identify our exact proposed two-temperature
comparison, but absence from these searches is not evidence of priority.

## Observable and exact control

Use H=sum J_ijkl chi_i chi_j chi_k chi_l, {chi_i,chi_j}=delta_ij,
with independent coupling variance 6 J^2/N^3. The canonical state includes
both parity sectors. An even initial segment of Majoranas defines a fragment
in a Jordan-Wigner representation; no emergent factorization is claimed.

For rho_A(beta)=Tr_complement exp(-beta H)/Z, compute

    F_A(beta) = sum_ab 2 |<a|d_beta rho_A|b>|^2/(lambda_a+lambda_b).

The spectral formula uses eigenvalues and eigenvectors of rho_A. Derivatives
are evaluated directly from the global energy spectrum. Compare with the
classical Fisher information of measuring H_A, grouping degenerate energy
outcomes. Data processing requires

    FI(energy measurement) <= F_A <= F_global = Var_beta(H).

At beta=0 an exact identity gives

    F_A(0) = Tr_A(H_A^2)/dim(A) = sum_{ijkl in A} J_ijkl^2/16,
    disorder_mean F_A(0) = choose(n,4) 6 J^2/(16 N^3).

This is a known high-temperature susceptibility identity applied to SYK.
It checks implementation and normalization, not the gravitational regime.

Also compute the single-copy equal-prior Helstrom error between reduced
states at beta and 1.2 beta. This avoids declaring a classical record merely
because the infinitesimal QFI is nonzero. A 20% increase in inverse
temperature is a 16.7% decrease in temperature.

## Measured result

`syk_thermal_records.py` stores 210 rows for N=12,16, three disorder seeds,
beta J=0,1,4,16,64, and all even initial fragments. The following are medians
over three seeds; ratios are medians of per-seed ratios.

| N | n | beta J | F_A / FI(H_A) | beta^2 F_A | Helstrom error |
| --- | --- | --- | --- | --- | --- |
| 12 | 6 | 4 | 1.891 | 0.026055 | 0.492484 |
| 12 | 6 | 16 | 2.396 | 0.067911 | 0.491004 |
| 16 | 8 | 4 | 1.901 | 0.034380 | 0.492654 |
| 16 | 8 | 16 | 4.293 | 0.047694 | 0.490842 |
| 16 | 8 | 64 | 7.591 | 0.145664 | 0.485524 |

The full N=16 system at beta J=16 has median beta^2 F=1.208293 and
Helstrom error 0.463222. Even global single-copy discrimination is weak for
these small systems and this hypothesis spacing. Thus small fragment
readability alone is not evidence for a special public/private transition.

The useful finding is methodological: the energy measurement misses a
substantial part of fragment thermometry at finite N and low temperature.
Do not elevate an energy-only signal-to-noise estimate into an upper bound
on all fragment records. These sizes cannot establish a controlled
semiclassical Schwarzian regime or determine asymptotic exponents.

Four tests check the Clifford algebra, direct quartic construction,
high-temperature coefficient, derivative finite difference, information
ordering, degeneracy handling, and elementary Helstrom normalization.

## Proposed scaling, not a result

[Maldacena and Stanford](https://arxiv.org/html/1604.07818) derive the
low-energy Schwarzian description and linear heat capacity. In scaling
notation C~N/J, the leading thermal energy above the ground energy is
2 pi^2 C T^2, while small relative Schwarzian fluctuations require C T >> 1.
This is a low-energy gravitational sector, not a derivation of pure GR.

For two temperatures separated by a fixed small relative amount delta,
Delta e/J scales as delta (T/J)^2. If fragment information were dominated
by the energy-direction tangent with approximately infinite-temperature
fragment fluctuations, an energy signal-to-noise estimate would give

    signal_to_noise^2 ~ (Delta e/J)^2 n^4/N^3,
    R_energy ~ [N (Delta e/J)^2]^(1/4)
             ~ N^(1/4) sqrt(delta) T/J.

This suggests comparing T/J~N^(-1/4) with the Schwarzian scale ~N^(-1).
It does NOT establish a no-record window. The assumptions on the full
reduced-state derivative, higher operators, and subextensive corrections
are unproved. The finite-size result above explicitly rejects an exact
energy-only identification. No universal number follows.

## Next promotion gate

Derive or bound the leading low-temperature information in the *full*
fragment state, with a stated large-N/fragment-size regime. Determine
whether thermal response orthogonal to H_A is subleading uniformly when
temperature scales with N. Match the hypothesis spacing so that global
discrimination is good before claiming fragment blindness.

Compare with the existing two-sided SYK code calculation, not merely its
abstract. If the proposed result is its direct consequence, attribute it
and do not promote it as a new mechanism. If no controlled route supports
the conjectured comparison, retire the threshold claim instead of extending
finite-size curves until they appear persuasive.
