# BMB scale mode: source, stability, and the same matter fields

2026-09-07. Completed restricted stability diagnostic. No common record/geometry mechanism established.

## Pre-calculation gate

Hypothesis: a scale mode, unlike the BEC common phase, can be massless and
have a nonzero matter source. Before using its field species as record
carriers, it must have a physically usable background. We test the actual
large-N vector model and its known finite-N logarithmic potential.

Geometry is NOT derived: the model starts in 2+1 dimensional spacetime.
A slowly varying constituent mass can give a scalar point-particle metric
interpretation, but no new causal structure follows. No fragment algebras
or public readout have been supplied yet. The source uses the constituent
fields themselves, not an independently attached measurement reservoir.

First verify the scalar bubble, positive collective kinetic coefficient,
and the logarithmic curvature. Then ask whether positive, adiabatically
conserved quasiparticle populations can stabilize a nonzero mass. Failure
would disfavor the simplest occupied-background repair, not all dilaton
models or all nonequilibrium states. Controls: a positive-log-coefficient
potential and the exactly flat infinite-N limit.

Closest primary work:

- [2502.07880v2](https://arxiv.org/html/2502.07880): read introduction,
  selected IV.1-IV.2, and extracted PDF equations 63, 83, 90-95 and the
  appendix discussion of ring resummation. The leading flat mass direction
  is lifted by next-order logarithms. The ring integral has a restricted
  convergence domain, and fixed-order large logarithms require RG care.
- [1605.00750](https://arxiv.org/html/1605.00750): read introduction and
  the renormalization/RG-improvement and Hessian discussion. Its nonzero
  stationary background has an unstable dilaton pole, not a light stable
  Goldstone particle. This instability is explicit prior art.
- [2001.07682](https://arxiv.org/html/2001.07682): read main-text RG and
  finite-N fixed-point construction. Its correlated d=3-alpha/N limit
  and singular-potential boundary layers do not supply a fixed-d=3,
  finite-N stable massive vacuum with a Lorentzian record channel.
  Not a refutation of its distinct functional-RG result.

The proposed addition is an occupied-state stability check tied to the
same prospective record carriers. Novelty is unestablished; do not identify
an elementary potential derivative or a reproduced tachyon as new physics.

## Verified pole and source

Independent scalar-determinant calculation, with N real constituent fields:

```
Pi(p) = atan(p/(2M))/(4*pi*p)
      = 1/(8*pi*M) - p^2/(96*pi*M^3) + ...
L_kin = N/(96*pi*M) (partial delta M)^2
Z_M = N/(48*pi*M) > 0.
```

The positive kinetic coefficient follows by expanding N/2 Tr log about M;
the momentum-dependent quadratic term is -N*M^2*Pi(p)*delta M(p)*delta M(-p).
Numerical Feynman-parameter integration and a small-momentum difference
independently check the bubble and its kinetic normalization.

For x = eta_bar in 2502.07880 conventions, the NLO potential has the form
V = M^3[c0(x)+c1(x) log(M/mu)], with

```
c1(x) = x^2*(pi^2*x-12)/(12*pi)
beta_x = 2*x^2*(12-pi^2*x)/N
c1 = -N*beta_x/(24*pi).
```

This normalization follows from their eq90 and the RG equation. The
unqualified equality c1=-beta in printed eq93 omits that normalization;
we use the explicit potential and beta function, not that shorthand.
Our subtracted ring integration gives f(1)=-0.969966029016 and reproduces
their eq92 coefficient 9.0584. It does NOT continue the ring expression
past its verified real domain 0<=x<=1.

At a nonzero stationary point V''=3*c1*M. Near x=1,

```
m_D^2 = V''/Z_M = -12*(12-pi^2)*M^2/N
gamma/M = 5.0561593316/sqrt(N).
```

The mode is tachyonic, not a ghost. This agrees with the explicitly
unstable dilaton in 1605.00750, including its introductory pole formula
after converting couplings. It is reproduction, not a new instability.
At N=10000 the instability e-folding time is about 19.78/M. This is not
a measured lifetime of a record-supporting phase: initial fluctuations,
their growth and nonlinear backreaction still have to be specified.

Unlike a uniform condensate phase, M has a nonzero diagonal matter vertex:
E_p=sqrt(p^2+M^2), dE_p/dM=M/E_p. In a slow-background point-particle
approximation, -integral M(x) ds_eta is equivalent to a conformal metric
g=(M/M_ref)^2 eta. This is only a massive-particle interpretation in
supplied spacetime; causal cones remain the supplied ones. It does not
establish universal quantum-field coupling, emergent locality, or GR.

## Can the same constituent populations stabilize it?

Take positive, adiabatically conserved occupation densities n_j at fixed
laboratory momenta p_j and volume. In the dilute quasiparticle approximation,
add sum_j n_j*sqrt(p_j^2+M^2) to the potential. No independent bath is added.
Define F=V_total'/M^2. Direct differentiation gives

```
F = 3*c0+c1+3*c1*log(M/mu) + sum_j n_j/(M*E_j)
F' = 3*c1/M - sum_j n_j*(p_j^2+2*M^2)/(M^2*E_j^3).
```

For c1<0, F'<0 at every positive M. At any nonzero stationary point,
V_total''=M^2*F'<0. Thus these populations cannot turn the stationary
mass into a minimum. The exactly flat c0=c1=0 control is also lifted
toward smaller M by a positive population. A c1>0 vacuum gives the
expected stable-minimum control. Root finding and finite differences
check the signs for rest and mixed-momentum populations.

The conclusion is not just an artifact of freezing the logarithm.
For the leading-log improved potential N*M^3*(1-x(M))/(24*pi),

```
F_vac = N*[3*(1-x)-beta_x]/(24*pi)
dF_vac/dM = -N*beta_x*(3+d beta_x/dx)/(24*pi*M).
```

Near the BMB coupling at large N, beta_x>0 and 3+beta_x'>0, so this
derivative and the occupation contribution remain negative. Numerical
running-coupling integration checks the derivative for N=100,1000,10000
and x=.9,1,1.05. This is a local leading-log check, not a continuation of
the ring integral or an exact RG-completed potential.

Scope: fixed positive occupations, dilute quasifree carriers, fixed
volume/momenta, small enough background gradients, and controlled local
large-N expansion. Dense populations change the self-consistent gap and
loops; squeezing, coherent pairs, gradients, driving and interactions
are not covered. Do not claim a universal finite-density instability or
an exact potential unboundedness from the fixed-order logarithm.

## Program decision

Do not build a stable-vacuum record simulator on this BMB saddle. A transient
is not excluded, but showing records during a long large-N transient would
still not derive causal organization: this candidate changes a conformal
mass scale in an already local theory. Positive population stabilization
has failed within its stated approximation; this is a useful feasibility
filter, not the requested original common-emergence mechanism.

Read [2005.03676v3](https://arxiv.org/html/2005.03676), introduction and
selected sections 3.2-3.3: its biconical quartic model has two quadratic
invariants, negative cross coupling, and a positive semidefinite coupling
matrix. Its large-rank flat valley is thermally deformed. The tangent mode
is massless; finite-rank/fractional-dimension qualifications matter, and
continuous thermal order cannot simply be continued to 2+1 dimensions.
This is not a repair of the one-mass BMB saddle or a counterexample to
our restricted potential calculation. It prevents extending that result
to every scale-symmetry model. No public records or derived locality were
established in the sections read. The thermal prior-art audit is not
exhaustive, and originality of our occupied-state derivative is unestablished.

Next source/access check: in a fully scale-invariant completion, an
external fixed rod or clock can conceal an important cancellation.
[1612.03157](https://arxiv.org/html/1612.03157), introduction and selected
section II, argues that a scale-invariant matter sector can decouple the
dilaton from the ordinary fifth-force source. [2210.06396](https://arxiv.org/html/2210.06396),
introduction and II.1 read, addresses frame-independent force calculations.
These are scalar-tensor gravity models, NOT the flat-background BMB model;
their result cannot simply be imported to cancel the verified BMB vertex.
Before a new simulator, compare the complete response and internal clock
readout in an actual action. Distinguish global rescaling, a physical local
dilaton fluctuation, and a change of field variables. Check section IV-V
of 2210.06396 rather than treating its abstract as a completed derivation.

Verification: eight focused tests; full suite 612 tests in 40.036 s.
The numerical outputs are reproduced by `python bmb_source_stability_gate.py`.
