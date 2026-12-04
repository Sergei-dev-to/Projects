# Next physical gate: does the native fermion see the gap record?

Date: 2026-09-07. Hypotheses and next calculation, not an executed result.

Executed and closed: `C1_NATIVE_READOUT_RESULT.md`. The operator map is
direct2005 prior art; full native density-harmonic covariance is checked.
A native compact exterior current changes already at first order in the
initial gap-local preparation. Stop this pulse as a common-origin candidate.

`C1_GAP_EXACT_RESPONSE_RESULT.md` establishes good records in a spatial
gap-boson algebra while its low-energy cone fails. The same pulse only
excites a sparse set of native fermion energy levels. The unresolved
physical question is not abstract factorization ambiguity: it is the
explicit operator map for THIS state and its finite-resolution readouts.

## First operator to verify

Let sigma_k lower gap r_k by one with unit matrix element (annihilating
the zero state), and sigma_k^dagger raise it. Ordered native fermion
levels are 1-based. Consider the one-step energy shift

    T_1=sum_(m>=1) psi_(m+1)^dagger psi_m.

Raising a fermion's level by one, without crossing the next fermion,
suggests the exact gap identity

    T_1 = sigma_1^dagger
        + sum_(j=2)^N sigma_j^dagger sigma_(j-1).

Verify signs, boundary conventions and matrix elements against explicit
fermion fillings BEFORE relying on it. For the hard box of length pi,
multiplication by cos(x) has adjacent-level matrix elements1/2, so its
many-fermion density harmonic is (T_1+T_1^dagger)/2. This supplies a native
spatial observable rather than a newly postulated observer algebra.

The centered symmetric gap source has only odd gap modes populated.
Since K conserves every occupation, even modes remain in vacuum. Thus
the adjacent-gap terms above appear to have zero expectation at every
time, leaving only sigma_1^dagger. Its mean is bounded by1, independently
of the macroscopic gap coherent amplitude. This is a useful first check,
not a no-go for native access: variances, higher harmonics, and joint
receiver measurements can still carry information.

## Execution and stop conditions

1. Verify the map with exact small fermion/gap states and a hard-box
   position integral. Check the initial-state symmetry exactly.
2. Compute the full-unitary expectation AND covariance of this native
   harmonic, then move to a smooth local density window only if the
   first result identifies a physical distinction worth following.
3. Establish whether the gap-local preparation is native-local. Do not
   confuse a branch's identical initial gap exterior with an identical
   initial native exterior.
4. Separate conclusions: access in a chosen algebra; low-energy causal
   propagation; a state-dependent replacement geometry; genuine gravity.

If this recovers only familiar nonlocal bosonization, close the hard-box
route as a diagnostic. Do not sell a new observable basis or additional
amplitude curves as the original common-origin mechanism. A useful next
lead must supply a physically motivated observer/geometry selection rule.

Prior-art lead to verify: an
[ICTS institutional report](https://www.icts.res.in/sites/default/files/seminar%20doc%20files/ICTS_Activity_24-25%20%28Interactive%29_compressed%20%281%29.pdf)
mentions ongoing work by Mandal, Mohan and Gaikwad on lattice bosons and
Wigner phase-space variables. Only the indexed pertinent excerpt was
read here, not the full report or any resulting paper. Search publication
records before claiming the operator-map direction is unoccupied.
