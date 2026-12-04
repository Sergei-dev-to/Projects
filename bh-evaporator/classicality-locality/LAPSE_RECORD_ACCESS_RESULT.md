# Boundary records and elapsed gravitational time

Date: 2026-09-07. A checked connection between two established results,
not a new common-origin mechanism. Originality of the application is not
established; the general mathematical bound is explicitly prior art.

## Why this is relevant

An energy-record coupling can change the boundary clock relation in the
same action. This is closer to the desired record/causality question than
a detector added to an unchanging geometry, but still assumes gravity.

[Marolf, Holographic Thought Experiments,0808.2845v3](https://arxiv.org/html/0808.2845)
SectionsI-IV and the end ofVI were read. Its external apparatus couples
to boundary observables; it is not required to respect boundary spatial
locality. A gravitational-flux coupling changes the boundary lapse. The
Gaussian-pointer estimate relates energy resolution to measurement time
when the lapse remains positive. The complete projection protocol also
requires interference and many identical systems. Other long-duration
protocols avoid the short-time difficulty. This is not spontaneous
formation of geometry or records from a nongeometric substrate.

[Heemskerk, Marolf, Polchinski and Sully,1201.3664v2](https://arxiv.org/html/1201.3664)
Sections2,3,4.1 and4.4 were read. It explicitly distinguishes unrestricted
external access to CFT operators from causal local observers in the CFT.
The former's transhorizon measurement is not a claim about an ordinary
local instrument. The construction uses semiclassical bulk dynamics and
exact boundary evolution; it does not derive geometry from records.

## Restricted unitary model and the clock resource

In units hbar=1, take

    H(t) = Phi tensor N(t),  N(t) = I-f(t)P,
    L = integral N(t) dt = T I-g P,
    U = exp(-i Phi tensor L).

All meter generators commute, and the free meter Hamiltonian is zero.
Phi is the boundary energy. N(t) is the lapse operator in this restricted
boundary action. We require N(t)>0 on the occupied meter support; thus
L>0. Positivity is NECESSARY for the proposed semiclassical interpretation,
not sufficient to establish a complete smooth metric or small fluctuations.

For two candidate energies differing by d=|E1-E0|, a pure ready meter with
spectral weights p_j in L has outcome-record overlap

    gamma = sum_j p_j exp(-i d L_j),
    F = |gamma|^2,  e = (1-sqrt(1-F))/2.

The mean integrated lapse mu=<L> is a time resource. It is not in general
the laboratory coordinate duration T. In particular, changing the mean
pointer momentum changes mu. Neither positivity nor smoothness alone
sets mu=T. The interpretation is relative to the specified external clock.

## Non-Gaussian result using an existing exact bound

[Hornedal and Sonnerborn,2301.10063v3](https://arxiv.org/html/2301.10063)
prove the arbitrary-fidelity Margolus-Levitin bound and identify optimal
two-level states. We read SectionII and the concluding part of AppendixB.
Use their dimensionless function alpha(F), Equation5, NOT the generally
incorrect replacement arccos(sqrt(F)) for a mean-energy bound. Our
application treats d as the evolution parameter and L as its generator:

    d*(mu-L_min) >= alpha(F),
    d*mu >= alpha(4*e*(1-e)).

Restoring units divides each left side by hbar. The second line follows
from L_min>=0. It holds for any finite-spectrum pure meter in this
commuting model, without a Gaussian assumption. A finite-dimensional
purification gives a necessary bound for accessible mixed-meter records
as well, using fidelity monotonicity; that extension is not in the tests.

Computed dimensionless costs:

| Equal-prior optimal error e | alpha(4e(1-e)) |
| --- | --- |
| 0 | 1.570796327 |
| 0.01 | 1.216337463 |
| 0.10 | 0.575398737 |
| 0.25 | 0.187274829 |
| 0.40 | 0.027934852 |

These are established quantum-speed-limit numbers in a different physical
application, NOT a state-count threshold, Planck scale or emergent G.
Strictly positive two-level lapses saturate the first inequality. The
second is approached as the minimum lapse tends to zero; exact saturation
at zero lapse is not an admissible smooth nondegenerate clock history.

## Two controls that matter

1. Positivity alone does not force a laboratory-time resolution bound.
   Run a fixed positive L over a shorter T with N=L/T. The record is
   unchanged and no lapse becomes negative, but the gravitational elapsed
   time has not become shorter. This is not a counterexample to the full
   holographic protocol or a way to measure the past without consequences.
2. Rare very large positive lapse values can make phase QFI huge at fixed
   mu without giving reliable binary readout. With p=(.999,.001),
   L=(.1,900.1), d=.01, mu=1, QFI=3236.76 but e=0.469103243.
   The high-variance resource is nearly useless for this binary question.
   It also does not describe a narrowly defined semiclassical clock rate.

Copying a final measurement outcome into additional memories adds no
further Phi coupling. There is no factor of the number of public copies
in the bound. This control is tested in WILSON_RECORD_CAUSALITY_RESULT.md.

## Driven controls: verified correction

`lapse_record_access.py` and `test_lapse_record_access.py`: the original 6 tests cover
the known endpoints, optimal meters, 80 seeded multilevel examples,
direct Helstrom discrimination, rare tails and coordinate-time rescaling.
Four additional tests cover exact integrated expectations, seeded driven
positive meters, the counterexample below, and invalid inputs. All 10 lapse
tests pass; 43 combined focused tests pass in 0.487s. Full suite not rerun.

The static speed-limit result must NOT be extended by replacing L with
an integral of noncommuting operators. A verified elementary bound,
whose priority and optimality are NOT established, is as follows.
For the two actual meter trajectories generated by

    H_x(t) = H_M(t)+E_x N(t),  N(t)>=0,

with the same initial state and the same prescribed controls, their
overlap obeys

    |dot(gamma)| <= d*sqrt(<N>_0 <N>_1).

Positivity gives the displayed matrix-element estimate. Integrating from
gamma(0)=1 and applying time Cauchy-Schwarz gives

    d*sqrt(tau0*tau1) >= 1-|gamma(T)|,
    tau_x = integral <N(t)>_x dt.

For equal-prior optimal pure-state error e, the right side is
1-2*sqrt(e*(1-e)). We assume hbar=1 and common externally prescribed
controls, not controls that secretly know the unknown energy branch.

An analytic strictly positive counterexample excludes the tempting stronger
extensions. Set E0=0, E1=1, H_M=0, initial state |0>, Y=sigma_y,
R(t)=exp(-i*Y*t), and epsilon,nu>0. Choose

    N(t) = R(t) [[epsilon,-i],[i,1/epsilon]] R(t)^dagger + nu*I.

The central matrix is positive semidefinite (determinant zero); N is
strictly positive. The exact states are

    psi0(t)=|0>,
    psi1(t)=exp(-i*(epsilon+nu)*t)*R(t)|0>.

At T=pi/2 they are orthogonal, while

    tau1=(epsilon+nu)*pi/2,
    tau0=pi*(epsilon+1/epsilon)/4 + nu*pi/2.

For nu=o(epsilon), epsilon->0, tau1 tends to zero and
sqrt(tau0*tau1) tends to pi/(2*sqrt(2)), below the static ML cost pi/2.
Thus neither one branch's cost nor the geometric mean obeys that static
constant under arbitrary driving. The weaker bound of 1 survives.
The code integrates piecewise-constant segments spectrally, including each
branch's exact integrated expectation; 400/800 midpoint segments reproduce
this smooth example. Tests use epsilon=.1, nu=.001.

The operator norm and tau0 diverge in this limit. This is NOT a counterexample
to a semiclassical gravitational clock bound with limited control resources.
Nor is tau_x automatically an operational classical proper-time outcome.

## Prior audit and program decision

[Paiva, Lobo and Cohen,2106.00523](https://arxiv.org/html/2106.00523),
Sections 2-5 and the start of 6, explicitly distinguish external duration
from internal elapsed time in energy measurements. Their ideal clock is
unbounded below. Clock-conditioned nonunitarity is not evidence of physical
decoherence. Our earlier clock distinction therefore has direct prior art.

[Becker et al.,2006.06659](https://arxiv.org/html/2006.06659), introduction,
Theorems 1 and 3 and the start of supplemental III.2, treats energy-constrained
unitary discrimination, including relative-boundedness estimates for two
time-independent generators. This is relevant prior, not an identification
of our elementary estimate as original. The full supplement was not read.

Retain the driven correction as a tested constraint. Close the plain meter
route as a proposed common-origin mechanism: it assumes a gravitational
clock coupling and does not generate geometry. Reopening requires a physical
model in which the same degrees of freedom generate geometric response and
records, with a specified relational clock and admissible control budget.
