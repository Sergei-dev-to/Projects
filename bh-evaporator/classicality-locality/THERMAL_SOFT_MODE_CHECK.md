# B6: regulated triangle under smooth thermal-circle deformations

Status: analytic reduction and numerical regulator check, not a uniform
finite-N theorem or a new common-emergence mechanism.

## Defined calculation

On a unit circle use the increasing lift

    f(t)=t+a sin(2 pi m t)/(2 pi m),  |a|<1,
    f(t+1)=f(t)+1.

The conformal squared propagator is

    g_f(t1,t2)^2 = pi sqrt[f'(t1) f'(t2)]
                  / |sin(pi [f(t1)-f(t2)])|.

The factor C=2/(sqrt(pi) J) and dimensional temperature are stripped off.
Integrate the triangle over all three times, excluding adjacent circular
separations less than epsilon in PHYSICAL t coordinates. This averages the
anchor time, necessary because the deformed correlator is not stationary.

For ordered times a<b<c<a+1, the integrand is proportional to

    f'(a) f'(b) f'(c) / [sin(pi[f(b)-f(a)])
                         sin(pi[f(c)-f(b)]) sin(pi[f(c)-f(a)])].

The c integral has the elementary antiderivative

    log[sin(pi[f(c)-f(b)])/sin(pi[f(c)-f(a)])]
      / [pi sin(pi[f(b)-f(a)])].

This leaves a two-dimensional quadrature with no time-lattice cutoff.
An independent three-time quadrature checks this reduction.

For f(t)=t, the exact B4 expression becomes

    I_id(epsilon)=12 log(2)/epsilon - 4 pi^2
                 +(6-4 log(2)) pi^2 epsilon + O(epsilon^3).

Restoring units gives K3=C^3 T I(t0 T). The finite constant in I gives
the linear-in-T term in K3, while the leading divergence gives a
temperature-independent cutoff-sensitive contribution.

## Results and scope

The 24 stored checks use two quadrature orders, three nontrivial maps,
and four physical cutoffs. The results are consistent with

    I_f(epsilon)-I_id(epsilon)
       =(3-2 log(2)) epsilon Delta integral Sch(tan(pi f),t) + O(epsilon^3).

This asymptotic for arbitrary smooth maps is a candidate supported by the
checks and local invariant structure, not a proved general theorem here.
For the specified sinusoidal lifts the Schwarzian integral difference is
exactly

    pi^2 a^2 - 2 pi^2 m^2 [(1-a^2)^(-1/2)-1].

| amplitude, mode | difference/epsilon at .02 | at .0025 | local prediction |
| --- | ---: | ---: | ---: |
| .2, 2 | -1.968431 | -1.989943 | -1.990285 |
| .3, 2 | -4.660465 | -4.717807 | -4.718723 |
| .3, 3 | -11.992707 | -12.402273 | -12.408873 |

Thus the finite term appears unchanged under these deformations; the
remaining change vanishes with cutoff and has the expected local
Schwarzian form. This is stronger evidence than invoking covariance of
the divergent unregulated integral, but remains a regulated conformal test.

It does NOT average over the Schwarzian path integral, bound large or
rough reparametrizations, include all connected fermion contractions,
or match every ultraviolet term of finite-N SYK. At fixed physical t0,
the deformation changes K3 at order t0 T^2 for a fixed smooth shape.
Quantum shape fluctuations can themselves depend on temperature, so one
must not infer that all soft corrections have zero thermal derivative.

The transformation law and UV origin of the Schwarzian sector are standard;
see [Maldacena and Stanford, section 4](https://arxiv.org/html/1604.07818).
This check does not establish an original physical connection.

## Branch decision

B1-B6 have yielded exact diagnostics, a conditional low-temperature
response lower-bound route, and a kernel/regulator check. The result has
become a question about sample-dependent effective entropy and microscopic
thermometry. It neither creates public records nor makes causal organization
dynamical. It cannot meet the original aspiration on its own.

Retain the conditional result and open technical gates. Do not promote
another thermometry scan into a common-emergence result. Pause this as the
active mechanism search and return to the explicit unresolved exterior
receiver question in HORIZON_RECORDS.md. That question is also in a supplied
geometry, but directly tests the motivating horizon/classicality claim.
It must include a horizon-free material control before claiming that any
record pattern is specific to a horizon.

Reproduce:

    python -m unittest test_conformal_triangle_reparam -v
    python conformal_triangle_reparam.py

Three tests check the closed form, independent integration, and the
cutoff-dependent local contribution. Data: conformal_reparam_results.json.
