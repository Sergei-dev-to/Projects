# Bridge 1: record distinguishability and effective transition rates

Date: 2026-09-06

Status: a known physical connection made explicit and tested for relevance to
our program. Positive result: one recording interaction affects both classical
readability and effective kinetics. Negative result: this alone neither
selects spatial locality nor removes long-range transitions. This is not the
original plan's subsystem-selection Step 3.

## 1. Why this is a different question

Step 2 used a complete dephasing operation between pulses. On the rescaled
clock its leading rates were simply proportional to |H_xy|^2. The recording
step did not distinguish population-changing edges by their destinations.

Here we ask whether continuous, finite-strength record formation can supply
a kinetic distinction between transitions WITHOUT deleting matrix elements
from the Hamiltonian. The candidate bridge is quantum Zeno kinetics: rapidly
recorded distinctions suppress coherent transitions.

This mechanism is established prior art. Bauer, Bernard, and Tilloy derive
strong-monitoring jump rates, distinguish ensemble populations from
conditioned trajectories, and explain the necessary Zeno time rescaling:
[Computing the Rates of Measurement-Induced Quantum Jumps](https://arxiv.org/html/1410.7231v2),
especially sections II and III.1 (full relevant text checked 2026-09-06).
We do not claim to have discovered this mechanism or its rate formula.

Our calculation uses unconditioned reduced dynamics, derived below from
unitary collisions. It does not require fundamental stochastic collapse and
does not independently prove the stronger conditioned-history results in
that paper. General collision-model context:
[Ciccarello et al.](https://arxiv.org/abs/2106.11974).

## 2. Setup and what is supplied

Use n pointer alternatives |x>, with a dense Hamiltonian H and commuting
readout observables A_alpha. Their joint eigenvalues are vectors a_x.
This is an n-level model, NOT n spatial sites derived from a many-body
factorization. Neither the basis nor the readout observables are selected
dynamically here.

For a time increment dt, each readout component interacts with a fresh
ancilla initially |0> through

\[
W_\alpha=\exp[-i\sqrt{2\gamma\,dt}\,A_\alpha\otimes Y].
\]

All ancillas may be retained. Conditional on fixed x, each ancilla is rotated
to cos(sqrt(2 gamma dt) a_xalpha)|0> + sin(sqrt(2 gamma dt) a_xalpha)|1>.
Conditional overlaps in one increment are

\[
K_{xy}(dt)=\prod_\alpha
     \cos[\sqrt{2\gamma dt}(a_{x\alpha}-a_{y\alpha})]
  =1-\Gamma_{xy}dt+O(dt^2),
\quad\Gamma_{xy}=\gamma\|a_x-a_y\|^2.
\]

Combining with exp(-iH dt) and taking the collision limit gives

\[
\dot\rho=-i[H,\rho]-\gamma\sum_\alpha[A_\alpha,[A_\alpha,\rho]].
\]

This Lindblad equation is an effective description of the unitary system and
fresh ancillas. The continuum construction has the usual singular weak-
collision scaling and requires a reservoir of fresh low-entropy degrees of
freedom. It is not a bounded-resource autonomous Hamiltonian derivation.

## 3. One ingredient does two jobs

For a fixed pointer alternative, the environment overlap after time t is
exp(-Gamma_xy t). Hence Gamma_xy controls record distinguishability as well
as suppression of the corresponding system coherence.

Split the total monitoring strength equally into r independent streams.
The equal-prior binary readout error from one stream is

\[
P_{\rm err}(t)=\frac{1-\sqrt{1-e^{-2\Gamma_{xy}t/r}}}{2}.
\]

To reach error epsilon requires

\[
t_{\rm rec}=\frac{r}{2\Gamma_{xy}}
                 \log\frac{1}{4\epsilon(1-\epsilon)}.
\]

This is a conditional, fixed-label binary discrimination benchmark. It does
not prove accurate tracking of arbitrary changing n-state histories or
guarantee an efficient decoder. Splitting fixed monitoring strength into more
streams increases the time needed by each stream.

In the regime where nondegenerate readout dephasing is fast compared with
the population evolution, eliminate the fast coherences. With
Delta_xy=H_xx-H_yy,

\[
\rho_{xy}\simeq\frac{-iH_{xy}(p_y-p_x)}{\Gamma_{xy}+i\Delta_{xy}},
\qquad
W_{y\leftarrow x}\simeq
\frac{2|H_{yx}|^2\Gamma_{xy}}{\Gamma_{xy}^2+\Delta_{xy}^2}.
\]

The many-level elimination is an asymptotic approximation, not an exact
identity at finite gamma. We compare it against exact evolution of the full
finite-dimensional Lindblad generator. Degenerate readouts are rejected by
the code: coherences within a degenerate block cannot be eliminated this way.

For zero diagonal energies, used in the scan,

\[
W_{y\leftarrow x}\simeq\frac{2|H_{yx}|^2}{\Gamma_{xy}}.
\]

Thus the SAME distinguishability rate makes records faster to acquire and
coherent transitions slower. Strong recording provides a separation between
record acquisition and effective dwell times. This is more than an extra
name for a diagonal density matrix, but it is known Zeno physics.

## 4. Does this yield locality?

Take all off-diagonal Hamiltonian elements equal, normalized so that
max_x sum_y |H_xy|=1. Every pair is directly coupled. Let a_x=x for one scalar
readout, centered at zero. Then

\[
W_{y\leftarrow x}\propto\frac{1}{(x-y)^2}.
\]

The effective dynamics favor similar readout values even though H has no
preferred graph. This is a kinetic structure in the space of readout values,
NOT a derived spatial geometry. Energy or magnetization readout values could
have this structure without being locations.

There are four decisive limitations.

1. Gamma_xy and the readout spectrum were supplied. One scalar observable
   supplies an ordered label space; this does not explain physical dimension.
   Using equidistant joint readouts a_x=e_x/sqrt(2) gives equal Gamma_xy and
   equal effective rates for the same uniform H, not a line-like preference.
2. Once the strong-monitoring approximation applies, increasing gamma
   multiplies ALL rates by 1/gamma. Their ratios do not change. Apparent
   disappearance of long jumps at fixed physical time would also be freezing
   short jumps, not selective emergence of locality.
3. Inverse-square jump tails remain substantial. From the center of a long
   equally spaced readout interval, the conditional probability of a jump
   beyond the nearest alternatives tends to 1-6/pi^2, about 39.2%. The
   conditional squared jump length diverges with interval size. This is not
   a nearest-neighbor or finite-second-moment diffusive kernel on that clock.
4. The Hamiltonian still matters: H_xy proportional to |a_x-a_y| cancels the
   denominator and restores uniform rates, with an overall normalization
   keeping the incident-strength bound. This control is checked explicitly.

For the tail test, we condition on a jump. With the chosen incident-strength
normalization, the total physical jump rate also decreases as n grows. We do
not infer a nontrivial infinite-system transport limit without specifying a
clock and normalization. Holding scalar readout spacings fixed makes the
readout operator norm grow with n; holding that norm fixed shrinks spacings
and requires stronger monitoring for the same separation of time scales.
The equidistant readout uses more independent channels. It is a conceptual
control, not a resource-matched implementation comparison.

## 5. Executed tests and results

The scan uses n=4,5,6, uniform and signed dense H, scalar and equidistant
readouts, and gamma=2,4,8,16,32: 60 parameter sets, each at t/gamma=0.25,1,4.
Times grow with gamma so that the effective dynamics remain visible rather
than being declared local because they freeze. The earlier models and tests
are retained unchanged.

For n=5, uniform dense H, and scalar readout:

| gamma | Max population TV from effective process | Non-adjacent fraction of effective rates | Binary record time / shortest effective dwell |
| ---: | ---: | ---: | ---: |
| 2 | 0.0242232 | 0.205517 | 0.129745 |
| 4 | 0.00765614 | 0.205517 | 0.0324362 |
| 8 | 0.00191350 | 0.205517 | 0.00810904 |
| 16 | 0.000476556 | 0.205517 | 0.00202726 |
| 32 | 0.000119026 | 0.205517 | 0.000506815 |

TV compares populations of the unconditioned quantum density matrix with
the effective Markov distribution, maximized over the three sampled times.
The last column uses two equal-strength streams, 5% binary error, the least
distinguishable pair, and the largest total effective exit rate. It is a
timescale diagnostic within the approximation, not a rigorous tracking-error
bound. The non-adjacent fraction sums rates over all sources; the 39.2% limit
above is instead the central-source large-interval conditional distribution.

At interval radii 4,16,64,256, the central-source non-nearest jump fractions
are 0.297561, 0.368825, 0.386289, 0.390629. Corresponding conditional squared
jump lengths are 2.810, 10.099, 39.278, 155.999.

Verification: 9 new regression tests plus all 17 existing tests pass. Checks
include independent commutator construction of the generator, explicit
unitarity and record overlaps of a collision, convergence of the collision
limit, binary record times, a two-level Schur-complement rate calculation,
strong-monitoring population convergence, permutation covariance, the
equidistant and compensated-H controls, and a degeneracy guard.

## 6. What this changes in the program

We now have an explicit bridge between two familiar topics: the rate at which
an environment distinguishes alternatives and the rates of transitions among
those alternatives. The readout interaction does two explanatory jobs. The
bridge is known, not a demonstrated novel connection.

It falls short of the desired third job: spatial locality. Even kinetic
proximity in outcome space is not proximity between physical subsystems.
The calculation tells us precisely what must not be conflated:

```text
record distinguishability -> dephasing and Zeno kinetics
does not by itself imply
spatial geometry, sufficiently short-range transport, or causal horizons.
```

This is a substantive constraint on the proposed viewpoint, not a reason to
add distance weights by hand. Further work would have to explain the physical
origin of the readout algebra and why its outcome relations describe spatial
relations with adequately suppressed transition tails. Changing gamma or
adding record streams alone will not do that in this model.

## Reproduce

```powershell
python -m unittest discover -s bh-evaporator/classicality-locality -p "test_*.py" -v
python bh-evaporator/classicality-locality/record_zeno_geometry.py --output bh-evaporator/classicality-locality/zeno_results.json
```
