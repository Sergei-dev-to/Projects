# Smooth source with initially silent receivers

Status: positive compatibility control, not original common emergence.
Extends `FUZZY_SPHERE_SHARED_OPERATOR_RESULT.md` without using the quadrupole's
already changed receiver preparation.

## Construction and limits

On the unit N-dimensional sphere, j=(N-1)/2, choose only u3 nonzero:

    u3 = C X3 (X3^2-j^2 I) (X3^2-(j-1)^2 I),
    ||u||_F = 1/sqrt(2).

This is odd, traceless and degree five. It vanishes on the four eigenvalues
belonging to the two end caps. At N6 it is exactly the original central
rank-two strain. At larger N it is distributed over the interior, NOT an
equally localized source. Its diagonal harmonic content has ell<=5 exactly;
the weighted-chain eigenbasis verifies this for N6,10,20. Endpoint zeroes
are engineered preparation conditions, not dynamically selected boundaries.

The initial harmonic branch displacements of both chosen cap canonical pairs
vanish. Their covariances agree. Thus the receivers initially have no branch
label, rather than inheriting it from a globally applied quadrupole.
Cat phase is already nearly inaccessible at time zero, just as before.

## Records at fixed input distinguishability

Use common harmonic unitary, source log inverse squared fidelity L32, total
coherent occupation8. Each row gives either cap's Gaussian q discrimination
error. Left and right agree numerically. No irreversible record is asserted.

| N | source | tau1 | tau1.75 |
|---|---|---:|---:|
| 10 | central rank two | 0.314644 | 0.078983 |
| 10 | cap-silent degree five | 0.00113392 | 0.0000910196 |
| 12 | central rank two | 0.441817 | 0.129405 |
| 12 | cap-silent degree five | 0.00223235 | 0.000245157 |

For the N12 smooth source, each cap's cat-phase guessing-advantage upper bound
is 9.35e-7 at tau1 and 3.67e-6 at tau1.75. Global branch squared fidelity
remains exp(-32). These bounds concern the specified canonical algebras, not
all conceivable regional operations. The expanded-cap overlap obstruction
has not disappeared. Nor has the exact diagonal-chain counter-control.

Matching L and normalized source norm does NOT match all resources. At N12,
the narrow source excitation energy is 84.4056893; the smooth source energy
is 31.7709339, in the existing dimensionless unit-sphere harmonic convention.
The displacement amplitudes are 1.7763313 and 3.0524054 respectively. Both
have occupation8. The support and mode distribution differ. Fixed-rank caps
also shrink relative to the sphere as N grows; this is not a fixed-observer
continuum study.

## Same family, operator diagnostic

The curvature/Laplacian source-derivative norm ratios, defined in the shared
operator note, are:

| N | ell3 | ell5 | ell6 | ell7 | ell8 | largest ell |
|---|---:|---:|---:|---:|---:|---:|
| 12 | 0.944 | 0.451 | 0.407 | 0.533 | 0.690 | 0.799 (ell11) |
| 16 | 0.918 | 0.411 | 0.338 | 0.288 | 0.249 | 0.535 (ell15) |

Identity residual <=2.17e-13. This family admits good records and reduced
non-Laplacian corrections in some sectors. It is not a uniformly controlled
geometric-optics regime: source bandwidth5, probe ell and cutoff N are still
poorly separated. These ratios divide operator norms; they do NOT bound a
relative response error for every vector, particularly near a Laplacian
derivative null direction. Actual receiver response additionally requires
preparation, readout and polarization terms, as the companion audit shows.
These stiffness ratios use the initial source profile, whereas the record
errors use the evolved source. The degree-five bandwidth is preserved by
harmonic evolution, but these numerical ratios need not be. A simultaneous
record-conditioned prediction of several probes has NOT been established.

## Program consequence

The earlier worry that making the source smooth would necessarily destroy
the public-record benchmark is not supported. This control supplies a joint
test family without initial cap labels. It does not explain why that family,
the sphere, or the receiver access structure should emerge.

Next priority: test SELECTION, not more successful hand-prepared profiles.
The harmonic evolution exactly preserves the diagonal spectral sectors; it
cannot itself erase rough source content in the full state. A serious native
selection test must distinguish an access-induced smoothness filter from
actual nonlinear redistribution and from a hand-chosen low-band preparation.
The existing cubic native tensor gives a possible first perturbative input,
but its finite-time error admission remains unfinished. A positive result
must survive a nongravitational chain comparison and establish more than
ordinary mode-dependent signal transmission.

## Reproduction

    python fuzzy_sphere_smooth_source_records.py
    python -c "from fuzzy_sphere_shared_operator import summarize; print(summarize(12, 'cap_silent'))"
    python -m unittest test_fuzzy_sphere_shared_operator test_fuzzy_sphere_response_parts test_fuzzy_sphere_smooth_source_records

Two record-control tests pass in1.731s. The four shared-operator tests pass
in0.110s. The response tests are documented in the companion note. Latest
combined focused-suite result is recorded in `RESEARCH_PROGRAM.md`.

No claim of bibliographic novelty is made for this polynomial construction
or harmonic broadcasting. Existing matrix emergent-geometry prior is cited
in the companion audit. The user-authorized original-mechanism goal is unmet.
