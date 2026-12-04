# Direct geometric records: a missing leading channel

Status: positive common-harmonic-unitary benchmark and correction of an
overbroad interpretation. Not a new common-emergence mechanism, full
regional privacy theorem or native finite-h certificate.

## Why the next action changed

The previous observable Tr[A_R(X3) X1] senses transverse fluctuations.
Its covariance signal falls as sqrt(h) at fixed source distinguishability.
This does NOT bound information available in the receiver's geometry.
The local spectral spread

    Q_R(Y)=Tr[A_R(Y3)^2]/2

detects the strain directly. Its linear gradient is A_R in species3.
Its signal and vacuum noise both scale as sqrt(h), leaving a finite
signal-to-noise ratio. Thus any inference that geometric semiclassicality
necessarily weakens ALL receiver records in this model must be withdrawn.
The old covariance calculations remain valid for their stated channel.

## The common-unitary calculation

`fuzzy_sphere_direct_records.py` uses the native physical Hessian about
the N=6 unit sphere, source S=(2,3), receivers R1=(0,1), R2=(4,5).
In physical normal coordinates the common Hamiltonian is
H2=sum_i(p_i^2+omega_i^2 q_i^2)/2. The vacuum covariance is
V=diag(omega^(-1),omega)/2. Two source alternatives are opposite coherent
displacements +/- a u, with u the source strain direction. They evolve
under ONE quadratic unitary, not separate conditional Gaussian equations:

    d(t)=a (cos(omega t)u, -omega sin(omega t)u),
    a^2=L/(2 u^T omega u), F_global=exp(-L).

The leading total excitation occupation is L/4. The source preparation
is the leading weak-strain limit of the previously admitted smooth
unitary; its finite-h affine squeezing and nonlinear corrections are
not included in this harmonic calculation.

Each restricted receiver has a canonical pair with linear q gradient
g_R and momentum gradient g_R/||g_R||^2. Disjoint pairs commute in this
limiting physical algebra. Their means are initially identical; source
and receiver vectors are orthogonal at t=0. Exact common global fidelity
is conserved. A separate full native classical integration verifies the
direct Q_R response against this harmonic limit.

The full regional algebra is larger than this pair. Bounds below apply
to ALL measurements on these one- or two-mode canonical algebras, but
not to unadmitted additional regional observables.

## Two distinguishable records and a phase-access bound

The equal-prior q-readout error is Phi(-sqrt(m_q^T V_q^(-1)m_q)).
The joint covariance, including correlations, is used for the joint
readout. The conditional q correlation of the two caps is -.00884859;
they have not been assumed independent.

For globally pure branch states |+>,|-> with real overlap c=sqrt(F),
let X_R=Tr_complement |+><-|. The identity
||X_R||_1=root-fidelity(rho_complement^+,rho_complement^-)
is standard; see [Rosgen and Watrous, Lemma 2.1](https://jhwatrous.github.io/RosgenWatrous2005.pdf).
For equal-covariance Gaussian branches, it is

    ||X_R||_1=exp[-d_C^T V_C^(-1)d_C/2].

Here C spans the symplectic complement of the receiver algebra. The
common-covariance formula follows from Eq.9 of
[Banchi, Braunstein and Pirandola](https://arxiv.org/html/1507.01941).
Root fidelity and squared fidelity must not be interchanged.

Compare the normalized global cats (|+> +/- |->)/sqrt(2(1+/-c)).
Their reduced trace distance is bounded by
(||X_R||_1+c)/(1-c^2), capped at one. Hence their phase-guessing
advantage over chance is at most half that number. This is a bound on
optimal quantum measurements in the stated receiver algebra, not merely
an unsuccessful quadrature phase measurement. Explicit reduced coherent
cat states independently test the trace-norm bound and normalization.

At tau=1:

| L | input occupation | each cap label error | joint label error | each cap phase advantage upper bound |
| --- | --- | --- | --- | --- |
| 1 | .25 | .36519989 | .31224399 | .5 (uninformative) |
| 32 | 8 | .02562881 | .00281119 | 1.03219e-6 |

For L=32 the joint phase advantage is bounded by 1.66143e-5. These
numbers are exact for the stated harmonic Gaussian-branch model, apart
from numerical linear algebra, and only leading native weak-strain
predictions. No collapse, stochastic term, external meter or pinned
source is added.

## Important limitations of this positive result

At tau=0 both caps have label error .5, but the L=32 phase-access bound
is ALREADY only 1.22060e-7 per cap. Therefore this calculation shows
formation of label records while phase remains locally inaccessible;
it does not show the onset of privacy or a horizon forming at tau1.
The normalized cat alternatives are specified global initial states,
not a demonstrated deterministic local preparation protocol on an
independent source tensor factor. Vacuum regional correlations matter.

The records are transient. A .01-grid scan on tau in[0,4], followed by
root finding, brackets intervals where BOTH cap q errors are below .05:

    [.92515934, 1.20727007], [1.57026967, 1.93854077].

This is not an exhaustive temporal certification below the scan scale,
a long-time memory bound, or an irreversible limit. At tau1.75 the
individual label error is .00842595 and phase advantage is bounded by
4.50812e-6. Finite harmonic evolution can return information.

These finite leading signals are less fragile than an O(sqrt(h))
covariance contrast: ordinary state-norm convergence toward the harmonic
limit can preserve an O(1) record signal for sufficiently small h.
It still does not give a numerical h threshold, especially for a
millionth-level phase bound. Native nonlinear readouts, prepared-state
errors and slice-radius/cutoff control remain necessary for finite-h claims.

## Prior and relevance to the aspiration

Harmonic quantum Darwinism and coherent-branch broadcasting are already
well studied. For a concrete primary comparison, see the oscillator
model and classical-record discussion in
[Non-Markovianity hinders Quantum Darwinism](https://www.nature.com/articles/srep19607).
That work also emphasizes that information return can compromise records.
Our native matrix Hessian and geometric receiver are an application,
not a new broadcasting mechanism. Small conditional correlations plus
two distinguishable labels are not a proof of spectrum broadcast structure.

Most importantly, the fuzzy sphere and its geometric regional labels
are selected as the background. Geometry has not been derived from the
newly formed records, nor has their formation selected that background.
The original common-origin aspiration is therefore still unmet.

## Revised next tests

UPDATE: `FUZZY_SPHERE_EXPANDED_ACCESS_RESULT.md` completes a larger leading
access audit and reproduces the relevant record statistics with an exact
constrained harmonic-chain control. This benchmark is not evidence for
new common-emergence physics. The next test must leave the blind diagonal
sector and address geometry-sensitive propagation as well as records.

Prioritize this direct channel over finishing a delicate certificate for
the weaker transverse covariance channel. First enlarge the receiver
algebra and check whether phase privacy survives, while retaining initial
label matching and Gauss/canonical constraints. Then test record duration
and redundancy beyond two caps at fixed input resources.

A non-geometric comparison must separate geometry from ordinary oscillator
broadcasting. An isospectral rotation can preserve source autocorrelation
and source resources, but an unrestricted random rotation also destroys
angular-momentum selection rules and dilutes signal into many more modes.
That would be an insufficient control by itself. Match symmetry and
accessible-mode count, or explicitly report their separate effects.
Do not substitute this quadratic control for a non-geometric phase of
the same native matrix Hamiltonian.

Verification: five new direct-record tests pass in the focused94-test
run (18.517s). Earlier native error-admission work is retained, not
treated as completed or as a reason to postpone these goal-facing tests.
