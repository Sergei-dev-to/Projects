# Gravitational scattering and internal records: candidate I

Status: ideal-sector and normalizable-packet tests passed; resource bound derived.
Not an established original mechanism. See SCATTERING_RECORD_BOUNDS.md.
The original emergence objective remains unmet. Units: hbar=c=1.

## Why change models

H1a retains its fixed-background radiation distinguishability bounds. The
selected canonical CGHS constructions do not yet supply the joint outgoing
instrument and physical metric observable required by H1b. Kuchar, Romano
and Varadarajan leave physical-metric operator questions open in section 5
of [gr-qc/9608011](https://arxiv.org/html/gr-qc/9608011). The worked collapse
sector in [gr-qc/9801058](https://arxiv.org/html/gr-qc/9801058), especially
IV.2 and V, freezes the opposite chirality and does not compute a Hawking
instrument. This is a limitation of the selected routes, not a no-go for
quantum CGHS or perturbative gravitational measurements. Pause H as an
evaporation-tracking mechanism rather than substitute another filter.

The additional priority checks against [Casini 0712.0403](https://arxiv.org/html/0712.0403)
and [Reyes 2103.01230](https://arxiv.org/html/2103.01230) found close work on
regional mutual information and moving-mirror modular operators. Reading
was targeted, not a complete full-text priority clearance. Neither read
passage establishes originality of our two-collapse-state relative entropy.

## Prior art and the actual proposed difference

[Dubovsky, Flauger and Gorbenko 1205.6805](https://arxiv.org/html/1205.6805),
sections 5 and 6.1, already derive gravitational scattering entanglement,
decoherence, wavepacket broadening, universal time delay, and its classical
worldsheet-geometric counterpart. Their multiparticle formula depends on
total left/right momenta; they explicitly distinguish worldsheet-falling
from target-space detectors. None of these results is claimed here as new.

[Dubovsky, Gorbenko and Mirbabayi 1706.06604](https://arxiv.org/html/1706.06604),
section 2.1, supplies an exact unitary scattering operator for flat JT
gravity coupled to a seed matter theory. Dynamical coordinates follow from
the stress tensor. For a free massive seed, the elastic phase is pairwise,
with rapidity ordering. The metric is flat and gravity adds no propagating
local mode. The gravitational coupling and asymptotic coordinates are
inputs, not emergent outputs.

[Le, Mironowicz and Horodecki 2006.06364](https://arxiv.org/abs/2006.06364)
and [Tuziemski 2006.07298](https://arxiv.org/abs/2006.07298) already address
reference dependence of objectivity/decoherence. Tuziemski's main text,
including its controlled-momentum dynamics and SBS extension, has now been
read. Le et al.'s PDF theorem and dynamics passages were checked, but not
the full paper. A statement
that records depend on reference frames would not be an original result.

The additional read of [1305.6939](https://arxiv.org/html/1305.6939), sections
2, 3.1 and 3.2.1, verifies the massive phase normalization and explicitly
exhibits adjacent-cluster factorization. The separated-band cancellation
is consequently close to an existing structural result, not an independent
new locality mechanism. The residual-kernel rest-mass bound is the more
specific candidate requiring further priority review.

The proposed difference is narrower but physically explicit: calculate
internally readable, fixed-energy-momentum records in this SAME exact
gravitational S-matrix, including all observer-observer scattering. Test
whether rapidity ordering permits independent records and constrains how
many can coexist. This is not a claim of emergent spatial locality.

## Acceptance criteria before coding

1. Hypothesis: geometric scattering can generate records that survive
   removal of an external translation/time reference. A source-conditioned
   phase on an observer's equal-charge internal alternatives is a test.
2. Geometry: only the known JT dynamical-coordinate response is present.
   Neither a new causal manifold nor a horizon is being derived.
3. Access: distinguishable species define disjoint asymptotic fragments.
   Each fragment has two internal momentum configurations with identical
   total energy and momentum. Their logical readouts commute with those
   charges. Spatially localized implementation is an additional open gate.
4. Coupling: the exact gravitational phase alone acts on initially
   uncorrelated logical source/observer states. All pair phases are retained.
   Masses, preparation, coupling and rapidity bands are explicit inputs.
5. Difference from prior: equal-charge record distinguishability and the
   interleaving/crosstalk constraint, not Gaussian scattering entropy.
6. Controls: massless fixed-charge null; separated-rapidity null; Lorentz
   invariance; direct full-state partial traces versus phase formulas;
   spectator-induced crosstalk; preparation and wavepacket limitations.

## Analytic test

For on-shell particles with positive masses m_i and rapidities y_i, use

    Phi = (ell^2/2) sum_{i<j} m_i*m_j*abs(sinh(y_i-y_j)).

The absolute value implements incoming velocity ordering. For equal-mass
two-body COM scattering this equals ell^2*E*p, agreeing with the known
phase ell^2*sqrt(s*(s-4*m^2))/4. Overall sign conventions do not affect
the discrimination tests below.

A fragment's alternatives a=0,1 have the same total two-momentum. Define
the signed mass measure mu = sum_i m_i delta(y-y_i^1)
                            - sum_i m_i delta(y-y_i^0).
Then integral exp(+/-y) mu(dy)=0. For fragments A,B the invariant logical
controlled phase is

    theta_AB = Phi_11 - Phi_10 - Phi_01 + Phi_00
             = (ell^2/2) integral mu_A(dy) mu_B(dz) abs(sinh(y-z)).

Self-fragment phases and every branch-independent translation cancel.
If the rapidity supports are separated, the kernel factors into exp(+/-y)
and theta_AB is exactly zero. More strongly, if the convex hull of B's
support contains no atom of mu_A in its INTERIOR, the same result holds:
the potential of mu_A solves f''-f=0 throughout that interval, and B's
two vanishing exponential moments annihilate it. Endpoint atoms alone do
not suffice. This statement is about ideal momentum configurations.

Consequently, for observers with pairwise disjoint rapidity-hull interiors,
each nonzero source-observer controlled phase requires a distinct atom of
the source's signed measure. Their mutual controlled phases vanish. The
number of informative observers is therefore at most the number of
distinct nonzero source atoms, at most 2K for K source particles. This is
a restricted kinematic bound, NOT a general bound on Darwinist redundancy.
Overlapping bands, phase wrapping, correlated preparations and more general
readouts are outside that counting statement.

For initially |+> logical observers and a binary source, the complete
pairwise diagonal unitary gives each observer j conditional trace distance

    D_j = abs(sin(theta_Sj/2))
          * product_{k != j} abs(cos(theta_jk/2)).

Equal-prior optimal error is (1-D_j)/2. This is a standard controlled-phase
channel identity, not new information theory. The potential result is its
physical coefficients and restrictions from the gravitational S-matrix.

## Important limitations

Exact momenta are generalized scattering states. An ideal logical-sector
calculation must not be advertised as a normalizable localized apparatus.
Finite wavepacket support, preparation/readout dynamics and causal access
are required before calling these public spacetime records. Fixed-charge
readouts remove dependence on uniform translations, not all gravitational
dressing choices. The asymptotic species factorization is retained.
The subsequent normalizable-packet extension in SCATTERING_RECORD_BOUNDS.md
now supplies an abstract charge-preserving two-outcome POVM, but still not
a localized apparatus or autonomous memory.

The massless null concerns the fixed-charge/internal algebra only. Global
Poincare symmetry is physical in the cited JT setup, not a gauge symmetry
that authorizes discarding its boundary detectors. It does not refute the
authors' time-delay or entanglement results.

No calculation here establishes a classicality threshold, an emergent G,
a horizon transition, universality across Hamiltonians, or novelty yet.
