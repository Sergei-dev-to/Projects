# Same records, a specified causal-response observable

Status: reproduced operator identity and a restricted application to I1.
Not an original emergence mechanism or a compact detector construction.

## Finite-time literature gate

The canonical treatment by Benitez, Hernandez-Chifflet and Mato connects
constraints and the finite-volume spectrum, while explicitly retaining
operator-ordering qualifications in quantization. I read the earlier HTML
version's section V and conclusions, and the published PDF introduction;
further requests for the published PDF timed out. It does not supply our
many-species finite-time detector by those arguments alone.
[Primary text](https://arxiv.org/html/2401.00068),
[published version](https://doi.org/10.1103/9g3f-nc1f).

Cardy's section 6 interprets regulated field deformations as field-valued
coordinate shifts. This is not, by itself, a nonperturbative detector
instrument. [Primary text](https://arxiv.org/html/1907.03394).

There is, however, an explicit operator realization relevant to our phase.
Grosse and Lechner construct massive wedge-local fields with the exponential
two-body scattering function. Their sections 2-4 give the oscillator algebra,
opposite-wedge commutator and localization restrictions. The usual sufficient
regularity theorem for bounded-region observables does not apply to this
scattering function; this is not a theorem that those observables are absent.
[Primary text](https://arxiv.org/html/0706.3992).

The connection to TTbar is already explicit in Sailis, Castro-Alvaredo and
Negro, introduction and conclusions. Their recent form-factor analysis still
identifies problems with extending two-particle solutions to higher-particle
local operators. This is an active technical issue, not an overlooked easy
construction. Only the introduction, relevant equations and conclusion were
read, not a complete independent verification of that paper.
[Primary text, v3](https://arxiv.org/html/2506.20517).

## Operator check

Use p=(E,p_space), p.Q.q=kappa*(p_space*q_energy-E*q_space), and

    a_sigma(p) = exp[i sigma p.Q.P/2] a(p),   sigma = +/-1.

Opposite signs give

    [a_+(p),a_-^dagger(q)] = delta(p-q) exp[i p.Q.P].

The creation-creation and annihilation-annihilation commutators vanish.
Consequently the smeared field commutator is a function C_fg(P) of total
energy-momentum alone. In distributional point notation its free-commutator
argument is

    (t,x) -> (t+kappa*P_space, x+kappa*H).

This is the known commutator identity, not a proposed new causal law. With
our ordered two-body phase convention kappa=ell_squared/2. Mixed species
use the same total P; the crossed oscillator commutator also has a species
Kronecker delta. The free-field Fock dynamics and wedge assignment are
part of this realization. Equality of scattering functions does NOT prove
equality of all finite-time observables with a separate flat-JT quantization.

## Application to the existing records

Let nu_s be the joint spectral distribution of total (H,P) in a source-
conditioned state. The exact consequence is

    nu_0 = nu_1  =>  <C_fg(P)>_0 = <C_fg(P)>_1

for every permitted smearing f,g. Indeed the whole distribution of this
commutator observable, not merely its expectation, is the same. This is
because integration of ANY function of P uses the same spectral measure.

The two source windows in I1 have identical charge distributions. All
gravitational scattering factors multiply momentum amplitudes by phases,
so they preserve that equality after including the other three fragments.
Any momentum-diagonal incoming/outgoing identification also preserves it.
Thus the I1 alternatives with highly distinguishable parity records have
identical opposite-wedge linear-response kernels in this realization.

This rules out using that response change as an order parameter for these
records. It does not rule out their common dynamical origin in a broader
sense: other responses or correlations can contain information. A retarded
commutator controls linear susceptibility, whereas detector noise depends
on more than the commutator. Equal response is NOT equal detector output.
These wedge fields also cannot be assigned compact detector support merely
because their smearing functions are compact.

## Reproducible checks

    python -m unittest test_scattering_wedge_response -v
    python scattering_wedge_response.py

The sparse occupation-vector implementation acts with both fields before
subtracting. It has no particle-number ceiling that could fake a commutator.
The independent predicted expression uses only total momentum. Tests cover
mixed masses, vacuum and occupied states, coherent superpositions, the free
limit, deformation-sign conventions and a changed-charge non-null control.

Results: oscillator identity error 7.66e-15. In the existing four-fragment
quadrature state (32,768 amplitudes, all gravitational pairs retained), the
two conditional responses differ by 4.44e-16. Finite modes check the algebra,
NOT continuum causal support; the latter follows from the analytic identity.
This integration is a consistency check, not proof of a universal threshold.

## Adjustment

Do not continue inventing particle collision interpolations. We now have an
explicit wedge-field route, but compact access remains unresolved. Distinguish
three questions: a full local quantum algebra; a finite set of approximately
independent classical effects on specified states; and an actual instrument
that implements those effects. The first need not be necessary for the second,
but the second has not been established here.

A relevant prior lead is Andersson's operational-measurement use of operator
deformations, [1304.2806](https://arxiv.org/abs/1304.2806) and
[1509.04888](https://arxiv.org/abs/1509.04888). Abstracts and indexed passages
only so far. Next audit: does its enlarged system-apparatus unitary provide
the missing instrument, or merely reproduce a formally similar deformation?
Keep the tensor factors, positivity and apparatus state explicit. Do not
identify a deformed product with a physical coarse-graining channel by notation.

Follow-through: WARPED_MEASUREMENT_GATE.md reads the relevant construction
and rejects that identification with an explicit positivity witness. The
actual system-apparatus channel remains positive and is a different map.
