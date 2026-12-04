# Exact limit of the dressed virtual-transport coefficient

Date: 2026-09-06. Status: analytic extension, priority not cleared.

## Result and relevance

For the model and oriented cubic coefficient C_n defined in
[DRESSED_GRAPH_TRANSPORT.md](DRESSED_GRAPH_TRANSPORT.md), with
k_n=kappa/sqrt(n), Delta>0 and 0<|kappa|<Delta,

```
lim n*C_n = x^4 / [kappa^2 (1-x^2)],
3 |kappa| x^2 + Delta x - |kappa| = 0,  x>0.
```

This was previously a two-channel prediction with only rigorous nonzero
lower and finite upper bounds. The argument below closes that particular
limit. It does not establish a uniform expansion in the tagged hops,
finite-time communication, public records, or emergent geometry. Its
physical relevance is that the extensive conversion cloud does not erase
the long-range cubic coefficient in this specified graph model.

## Concentration also supplies local shift continuity

Use the sign gauge in which the matching ground amplitudes g_r are positive
and off-diagonal entries are -t_r. Set t outside the matching index range
to zero, and W_r=Delta*r-t_r-t_(r-1). The exact quadratic-form identity is

```
E_n = sum_r W_r g_r^2 + sum_r t_r (g_(r+1)-g_r)^2.
```

The existing matching-sector energy argument gives E_n/n -> e(nu),
where nu=x^2/2 is the unique minimizer on [0,1/2] of

```
e(q)=Delta*q-2*|kappa|*(1-2*q)*sqrt(q/2).
```

W_r/n converges uniformly to e(r/n). Consequently the ground probability
concentrates at nu and the nonnegative kinetic sum divided by n tends to
zero. On every compact interval inside (0,1/2), t_r/n is bounded below
by a positive constant for large n. Therefore

```
sum_(r/n in K) (g_(r+1)-g_r)^2 -> 0.
```

This is local shift continuity in norm, not an assertion of pointwise
ratios or a Gaussian ground state.

## A cutoff makes the operator approximation controlled

Choose a fixed Lipschitz cutoff chi(q), equal to one on a neighborhood
of nu and zero outside a larger compact interval in (0,1/2). Put
h_r=chi(r/n)*g_r. Define a two-column map T_n into the defect space:

```
(T_n a)_(A_s)=a_A h_(s+1),
(T_n a)_(B_s)=a_B h_(s+2).
```

Both columns have norms tending to one and disjoint support, so
T_n^* T_n -> I_2. Gauge the defect basis by (-1)^(s+1) on A and
(-1)^(s+2) on B for positive conversion; all its off-diagonals become
negative. Negative conversion is unitarily equivalent.

Compare each diagonal block with the matching recurrence at r=s+1
for A and r=s+2 for B. On compact density intervals the missing upper
and lower hopping coefficients have the uniform limits

```
A: t_parent - t_defect -> |kappa|/(2*sqrt(2*q))  (each direction),
B: t_parent - t_defect -> |kappa|*(1-2*q)/sqrt(2*q) (each direction).
```

The interchannel coefficient tends to |kappa|*sqrt(2*(1-2*q)).
The diagonal energies agree with the parent recurrence in both channels.
Concentration replaces the bounded continuous coefficients by their
values at nu; local shift continuity replaces adjacent h's by h in norm.

Commuting chi through the parent recurrence adds coefficients
t_r*(chi((r+1)/n)-chi(r/n)), bounded uniformly in n. They are supported
away from a neighborhood of nu. Their action on g therefore vanishes in
norm by concentration. No endpoint estimate or assumed tail rate is
needed. These facts give the operator residual

```
||(H_D-E_n) T_n - T_n M|| -> 0,
M = |kappa| [[1/x, -sqrt(2*(1-x^2))],
             [-sqrt(2*(1-x^2)), 2*(1-x^2)/x]].
```

This is convergence on a two-dimensional trial subspace, NOT convergence
of the entire defect operator to a two-dimensional operator.

## Inverting and extracting the coefficient

In this gauge the exact source alpha has only A components,
alpha_(A_s)=g_(s+1)*sqrt(2*r*(n-2*r)/(n*(n-1))), r=s+1.
It obeys ||alpha-T_n b|| -> 0 with b=(x*sqrt(1-x^2),0).

The earlier full-defect estimate supplies H_D-E_n >= gamma I, uniformly,
where gamma=3*Delta/2-sqrt(Delta^2/4+2*kappa^2)>0. Hence

```
||(H_D-E_n)^(-1) alpha - T_n M^(-1)b||
 <= [||alpha-T_n b||
     + ||((H_D-E_n)T_n-T_n M) M^(-1)b||] / gamma -> 0.
```

The A component of M^(-1)b is x^2/(|kappa|*sqrt(1-x^2)).
Using C_n=||P_A(H_D-E_n)^(-1)alpha||^2/(n-2) proves the limit.

The proof does not give an n^(-1/2) error rate. Finite-size error is instead
certified by the actual residual divided by the proven gap. The executable
cutoff check in dressed_graph_transport.py uses exact radial ground states
and a fixed-width density cutoff; it does not fit the asymptotic packet.

## Priority and remaining gate

The cutoff, quadratic-form and gapped-resolvent techniques are standard.
The only candidate contribution here is their application to the explicit
conversion-dressed graph coefficient. The prior-art audit in the parent
note remains applicable and does not establish priority for this result.
An exact cubic limit must not be presented as a thermodynamic signalling
theorem. Uniform higher-order control and physically specified access
remain separate missing requirements.

## Verification checkpoint

Four focused tests check the exact quadratic-form identity, reduced inverse,
finite residual certificates, coupling-sign equivalence and the proven
parameter domain. Full suite: 460 tests pass in 36.863s.

At Delta=2, kappa=1, the exact limit is 1/72. The intertwining residual
norms at n=200,800,3200,12800 are approximately 5.7072,1.8131,.2845,.1304.
At n=12800 the certified interval for n*C_n is [.01181765,.01613197].
These finite-size observations check the implementation, not the proof
of convergence. They do not support a claimed rate from small n.

Targeted searches for graphity conversion/matching/virtual transport did
not locate this coefficient; that search result is not priority clearance.

## Executed finite-time follow-through

Let D_n=H_D-E_n in the positive ground gauge, and let
R_n=D_n*T_n-T_n*M. Duhamel's identity gives, for every fixed time window,

```
||exp(-it D_n) alpha - T_n exp(-it M)b||
 <= ||alpha-T_n b|| + |t| ||R_n|| ||b|| -> 0.
```

All evolutions here are unitary. This bound requires no extrapolated
decay rate. Define the occupied-link two-pulse response kernel

```
K_n(t2,t1) = alpha^* exp(-it2 D_n) P_A exp(-it1 D_n) alpha / (n-2).
```

The projected middle-link overlap P_A/(n-2) is the previously derived
exact radial matrix element. The convergence above and T_n^*P_A T_n ->
diag(1,0) imply

```
n*K_n(t2,t1) -> b^* exp(-it2 M) diag(1,0) exp(-it1 M)b.
```

For implementation, compare the exact evolved left/right vectors with
their cutoff trials. If their error bounds are e_L,e_R, the finite-n
scaled-kernel error is at most

```
n/(n-2) * [e_L*||alpha|| + ||trial_left||*e_R].
```

The code calculates these certificates and the exact radial exponentials.
An independent dense spectral decomposition in the original sign gauge
checks the kernel, including zero and signed times. At Delta=2,kappa=1,
t2=.2,t1=.4, its limiting scaled value is
-.01458176491-.08183075090i. The exact scaled-kernel errors at n=100,400,1600
are approximately .001261,.000313,.0000780. These observations do not
establish an asymptotic error rate.

This is a finite-time ONE-DEFECT RESPONSE result. It is not an all-orders
matter channel, a communication capacity, or a derivation of public
records. The pulse insertions and retained subspace are specified inputs.
Its relation to C_n is a resolvent/propagator connection, not an independent
mechanism. Next priority is to audit whether a controlled full preparation
can expose this response before extending the calculation further.

Final verification for this extension: all 462 tests pass in 36.877s.
The existing COLLECTIVE_ACCESS_NULL.md still excludes interpreting
restricted-preparation invisibility as evidence for record-induced
locality. No further preparation/dephasing variant is justified by this
kernel alone.
