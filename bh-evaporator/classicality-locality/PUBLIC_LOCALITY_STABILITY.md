# Public locality: finite-recording stability diagnostic

Date: 2026-09-06

Status: analytic effective-rate bounds, exact conditional quantum evolution,
72 parameter sets, and 12 additional tests completed. The mechanism is known;
this is a diagnostic of the proposed framing, not a locality derivation.

## 1. The question actually tested

Can public dynamics remain approximately insensitive to interactions that
are nonlocal relative to a supplied candidate geometry?

Step 2 already distinguished separated phase pulses, which perfect records
can hide, from simultaneous phase and hopping interactions, which need not
be hidden. This calculation quantifies the latter case at finite recording
strength and growing spectator count. It does not rediscover the pulse-order
limitation or attempt to infer the microscopic graph from records.

Use a target dimer with one excitation: |L> = |10>, |R> = |01>. In units
hbar = 1, the target plus M spectator spins has Hamiltonian

```text
H = J X_T + (Z_T/2) (delta + sum_k v_k Z_k).
Delta(s) = delta + sum_k v_k s_k,   s_k = +/-1.
```

The spectators are static pointer states; preparations or flips before a
run are interventions. A physically written density coupling
`sum_k (u_Lk n_L + u_Rk n_R) Z_k` gives `v_k = u_Lk - u_Rk` plus a term
proportional to the identity on the target sector. Thus it is the change in
interaction energy across the hop, not the absolute interaction energy,
that matters. Equal couplings to L and R are exactly invisible to this
target, even without monitoring. That is a conservation/common-shift control,
not an effect of classical record formation.

The target has pointer-basis dephasing at off-diagonal rate Gamma. We reuse
the fresh-ancilla unitary collision dilation from [Bridge 1](BRIDGE1_ZENO.md).
The reduced master equation is effective, not fundamental stochastic collapse.
Its exact evolution is a 4 by 4 Liouvillian in each spectator sector. The
large-M scan exploits this exact sector reduction; it is not an unrestricted
simulation of 4096 dynamical qubits.

The observable is the target occupation at a terminal time, which can be
copied into classical records. No phase-sensitive probe is used. A supplied
subsystem structure, pointer basis, local hop, fresh record ancillas, and
external interventions remain assumptions. Spectators are designated remote
in a candidate geometry, but no distance dependence or causal cone is derived.

## 2. Effective rate and analytic bounds

Eliminating fast coherences for Gamma >> J gives the symmetric jump rate

```text
w(Delta) = 2 J^2 Gamma / (Gamma^2 + Delta^2).
w0 = 2 J^2 / Gamma.
r(Delta) = w(Delta)/w0 = 1 / (1 + (Delta/Gamma)^2).
```

Compare at fixed kinetic time `u = w0 t`, not fixed physical time: otherwise
strong monitoring would make the target appear insensitive merely by freezing
its motion. Starting in L, the effective terminal probability is
`p_R(u; Delta) = [1 - exp(-2 r(Delta) u)]/2`.

For `B = |delta| + sum_k |v_k|`, every spectator configuration obeys

```text
0 <= 1 - r(Delta) <= B^2 / (Gamma^2 + B^2).
Gamma >= B sqrt((1-epsilon)/epsilon)
```

where the second line suffices for relative rate distortion at most epsilon
from the resonant reference. This is not a relative error bound around an
arbitrary small detuned reference rate.

A flip of subset S changes Delta by at most `2 sum_{k in S}|v_k|`. Since
`max_Delta |dr/dDelta| = 3 sqrt(3)/(8 Gamma)`,

```text
|r' - r| <= min(1, 3 sqrt(3) sum_{k in S}|v_k| / (4 Gamma)).
|p_R' - p_R| <= min(1, u |r' - r|).
```

These are bounds on the leading effective generator and its terminal
probabilities, not rigorous bounds for all quantum histories. Numerical
comparisons track finite-Gamma approximation errors separately. In the
half-block scan the maximum individual probability error is 0.0191, 0.00249,
0.000616, and 0.000154 for Gamma = 4, 8, 16, and 32, respectively. Exact
quantum probability differences, not the approximate bounds, establish the
reported finite-Gamma leakage.

## 3. Growth, typicality, and intervention cost

Take equal positive `v_k = kappa/M^alpha`, with kappa = 1 in the scan.

| Normalization | alpha | Worst detuning B, delta=0 | RMS fair-background detuning |
| --- | --- | --- | --- |
| Fixed pair strength | 0 | kappa M | kappa sqrt(M) |
| Fixed RMS strength | 1/2 | kappa sqrt(M) | kappa |
| Fixed total absolute strength | 1 | kappa | kappa/sqrt(M) |

Only the last normalization holds the worst incident strength fixed. The
first two cannot be used to claim failure at a fixed worst-case budget.
The RMS comparison instead holds the variance under independent fair signs
fixed; its aligned configurations become atypical as M grows.

At M = 4096, Gamma = 16, J = 1, u = 0.5 (physical time t = 4):

| Normalization | One-spin intervention: exact probability change | Half-block intervention: exact probability change | Worst effective rate distortion |
| --- | --- | --- | --- |
| Fixed pair | 0.002893 | 0.316028 | 0.999985 |
| Fixed RMS | 7.12e-7 | 0.287113 | 0.941176 |
| Fixed total absolute strength | 1.74e-10 | 0.000727883 | 0.00389105 |

Both interventions start with balanced signs and zero detuning. The first
flips one negative spin; the second flips M/2 negative spins to align all
spectators. Its control cost grows with M. The table therefore does not
compare equal-resource interventions. It separates fixed-size and collective
access, which any operational locality claim must specify.

The binomially averaged effective rate distortion is 0.740555, 0.00386135,
and 9.54e-7 in these three cases. This average of conditional rates is not
the generator of the spectator-averaged target state: static spectators
produce a mixture of different relaxation rates.

A control flips all spectators from all-negative to all-positive. It gives
zero terminal occupation difference because both exact populations and the
effective rate are even in Delta. A null response to that particular
intervention would therefore be misleading evidence for decoupling.

## 4. Finite records do not make a causal barrier

At Gamma = 16, the existing fixed-label benchmark allows two separate record
streams, each with 5% binary discrimination error, in about 0.013 baseline
dwell times. This is a fixed-label benchmark, not a proof of faithful records
of complete evolving histories, nor a bound on access to every bath mode.

For an explicit terminal-record test, add a symmetric 5% binary readout error
to each exact occupation outcome. Compare Delta = 0 and Delta = 1, Gamma = 16,
u = 0.5. The observed probabilities are 0.33443247 and 0.33377738. Optimal
equal-prior discrimination has error approximately 0.49967 for one trial,
0.24371 for one million trials, and 1.90e-12 for one hundred million trials.
These are independent preparations and runs, not extra copies of one outcome.
Each run takes t = 4, excluding reset, readout, and control overheads.

Thus small leakage is compatible with a resource-limited approximation but
not an exact causal prohibition. This example proves distinguishability by
one available public protocol; it does not optimize over all protocols.

## 5. Prior work and review

The transition-rate mechanism is already explicit in
[Lesanovsky and Garrahan (2013), equations 1-2](https://arxiv.org/html/1307.8078v2):
dephasing yields classical jumps whose rates retain interaction-induced
conditional energy shifts. Their Rydberg gas assumes a spatial lattice and
power-law couplings. It is not a derivation of locality from record formation.
[Bauer, Bernard, and Tilloy (2015)](https://arxiv.org/html/1410.7231v2) place
measurement-induced classical jump rates in a more general framework.
Both full HTML sources were checked; this is not an exhaustive novelty search.

Our bounds, normalization comparisons, and binary discrimination calculation
are elementary consequences of this known mechanism. Rephrasing them as
public/private access does not by itself establish a new physical result.

What survives is a more precise conditional question: which microscopic
variations leave public transition statistics invariant, or below a declared
error for a declared class of interventions and observation resources? This
is more useful than equating a dense microscopic graph with nonlocal public
physics, but remains a framing to develop, not established novelty.

For this model, the relevant ratio is the spectator-induced transition-energy
shift divided by the recording linewidth. Record quality alone does not set
that ratio. Holding its worst-case budget small gives size-uniform approximate
rate stability; allowing collective shifts to grow defeats that stability.
Nothing in the calculation selects a spatially local hopping graph, makes
the monitoring autonomous, or produces a horizon, Newton's constant, or a
universal state-count threshold.

The next substantive requirement would be an independently motivated reason
for small remote transition-energy shifts for the admissible observers,
without assuming the desired spatial decay. Merely adding more spins,
stronger imposed monitoring, or another graph scan does not supply it.

## 6. Reproduce

From C:/Users/serge/Projects:

```powershell
python bh-evaporator/classicality-locality/public_locality_stability.py --output bh-evaporator/classicality-locality/public_locality_results.json
python -m unittest discover -s bh-evaporator/classicality-locality -p "test_*.py" -v
```

[Implementation](public_locality_stability.py), [tests](test_public_locality_stability.py),
and [raw output](public_locality_results.json). All 51 tests pass, including
12 new checks of sector reduction, Schur-complement rates, exact-state
physicality, kinetic convergence, analytic bounds, controls, normalizations,
and repeated-trial inference against direct binomial sums.
