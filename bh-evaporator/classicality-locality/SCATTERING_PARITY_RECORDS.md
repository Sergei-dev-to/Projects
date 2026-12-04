# I1: symmetry-cancelled self phases and intrinsic parity records

2026-09-06. Candidate quantitative application, priority NOT cleared.
The same known massive flat-JT interaction now generates three high-quality
records of an equal-charge source alternative in a specified intrinsic
observable, without a self-phase compensating operation. This is an
asymptotic construction, not emergent spacetime or a localized apparatus.

## Why the previous precision cost is avoidable

SCATTERING_SHAPE_RECORDS.md found a large m^2 self-phase dispersion for
the old two windows. That was a preparation/readout limitation, not an
unavoidable gravitational loss of information.

Replace each observer's alternatives by parity-related configurations in
its COM frame, with angular centers 0 and pi. For every internal offset,
COM energy and boost,

    p_i^COM(phi+pi) = -p_i^COM(phi),
    Phi_self(phi+pi) = Phi_self(phi).

The second identity follows exactly from reversal of all COM rapidities
in the absolute-sinh pair phase. It does not require small velocities,
narrow energy packets, or tuning a phase compensation. Equal masses are
used for the explicit angular parametrization, not for the basic parity
invariance of the pair phase.

The reader is internal COM parity

    Pi = exp(i*pi*J), Pi^2=I, E_even/odd=(I +/- Pi)/2,

using the relational J defined in SCATTERING_SHAPE_RECORDS.md. It commutes
with the fragment's asymptotic energy, momentum and boosts. For matching
opposite windows with cross-overlap a, its probabilities are

    p_even=(1+2*Re(a))/2, p_odd=(1-2*Re(a))/2.

Unlike the earlier J modulo four coarse graining, this readout can
perfectly distinguish the even and odd superpositions of opposite
configurations. It is not the optimal POVM chosen after diagonalizing the
conditional density matrices. The initial observer packets are even,
with real equal amplitudes, and the same parity measurement is used in
every charge fiber. No charge-dependent reference phase is applied.

## The source coupling survives

Keep the original source alternatives at r=5, m=1. Place the observer
boosts at .04 above three distinct source rapidities:

    B = (.04, .9070147264905651, 1.3569578969248166).

Each observer has r=3.01. Its two configurations have momenta in the COM
frame (2q,-q,-q) and (-2q,q,q). The required particle rest masses are

    m = (78.7806058853, 39.3903029426, 78.7806058852),

in units ell=1 and source particle mass=1. They set the source-observer
controlled phases to (-pi,+pi,-pi). The receiver resource remains large;
this is not a generic microscopic mechanism or a universal mass threshold.

In the ideal configurations, one source alternative has all its atoms
outside each selected observer's rapidity band. Its phase is then
independent of internal configuration by the fixed-charge cancellation.
The other alternative has an atom within that band and changes parity.
The offset .04 matters: centering an odd parity difference exactly on a
source atom can make the two responses equal and give no record.

The observer rapidity bands have disjoint continuous hulls, even including
the normalizable charge-packet widths. Thus inter-observer gravitational
phases depend only on their total charges, not on their internal angles.
They do not spoil the charge-preserving parity readout. No pair interaction
is dropped from the underlying scattering state.

## Normalizable packet result

Angular half-width .001, COM-r and boost half-widths .0001, with ALL self
phases retained, give equal-prior parity decision errors

    observer 1: .00103303500011
    observer 2: .00000527612800
    observer 3: .00006967827022.

Increasing angular quadrature from 9 to 17 and charge quadrature from 3
to 5 changes the distances by less than 1e-12. Direct integration of the
full sinh phase and the residual-kernel density-matrix calculation agree
within 1e-14 for these runs. Tiny negative probabilities around -2e-16
in the raw baseline output are roundoff, not physical negative weights;
they are retained rather than silently clipped.

Five focused tests additionally check exact self-phase equality, the
parity projectors, a zero-gravity no-record control, the separated-band
geometry, and agreement with the full FOUR-fragment finite-charge state.
The last comparison retains every intra- and inter-fragment phase and
agrees within 1e-10 at its smaller quadrature.

The three parity algebras commute on the asymptotic fragment factors.
Their individually decoded outcomes all agree with the source bit with
probability at least 1-sum(errors), or .99889201. This union bound does not
assume independent errors. Parity remains conserved under subsequent
asymptotically free motion. These are meaningful record statements within
the specified asymptotic algebra, not a thermal memory stability result.

## What is and is not original

Known inputs include the exact massive dressing
[1706.06604](https://arxiv.org/html/1706.06604), its geometric delay and
entanglement interpretation [1205.6805](https://arxiv.org/html/1205.6805),
ordinary parity symmetry, and the general logic of conditional-phase
record formation. Symmetry-protected phase cancellation is not new in
quantum information.

The candidate added content is an explicitly charge-preserving intrinsic
parity record of equal-charge INTERNAL source alternatives, with multiple
receiver bands, all gravitational phases included, and normalizable
packet errors calculated. It also supplies a counterexample to treating
the previous m^2 self-phase precision cost as inevitable. Targeted searches
have not established priority either way; missing matching keywords are
not novelty clearance. This remains a candidate application of known
physics, not a demonstrated original common-origin theory.

## Remaining physical gate

Parity of an entire three-particle fragment is a collective observable.
It has not been coupled to a localized apparatus or mapped to separate
finite-resolution arrival records. Neither Poincare invariance nor a
two-outcome spectral formula proves local measurability. The prior
contact-reader and fully included nondiffractive momentum-reader bounds
still apply to those readers: this observable is not diagonal in the
momentum multiset and therefore evades their MEASUREMENT assumption.

Related caution: [1607.01025 III.3-4 and IV.1](https://arxiv.org/html/1607.01025)
distinguishes Poincare-singlet observables from compactly localized ones
and discusses state-dependent approximate localization. Those targeted
passages were read. Its perturbative higher-dimensional dressing result
is not asserted as a theorem about this exact two-dimensional construction.

Self-phase cancellation is exact, but arbitrary seed dynamics are not
covered. In particular, parity symmetry alone does not imply that inserting
a matter interaction BETWEEN the U factors of U S_seed U preserves the
same record. Do not claim Hamiltonian independence from this example.

Next: audit whether a finite relational position/arrival measurement can
recover the parity information, including its actual reference and finite
resolution. Compare with ordinary phase-grating interferometry before
claiming a new result. If access needs a separately supplied collective
reader, preserve the construction as intrinsic algebraic records and say
so; do not promote it to a common classicality/spacetime transition.

Follow-through: SCATTERING_PASSIVE_ACCESS.md establishes that simultaneous
late free-position measurements of these fixed MASSIVE normalizable
packets lose the conditional phase signal. This does not apply to arbitrary
finite-time arrival instruments or massless channels. The encoded parity
record survives, but a passive far-field readout is not the missing reader.

Verification: five focused parity tests and eight shape tests pass. The
complete suite passes 332 tests in 29.641 seconds. All numerical generation
and verification sessions have finished.
