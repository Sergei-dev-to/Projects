# Clock-neutral readout and the remaining orientation resource

2026-09-07. The imposed rapid orbital quadrature phase can be removed in
the current conditional BMN receiver. A spatial reference remains. A
separate two-mode invariant-access control makes that distinction precise;
it is not a new superselection rule or a general reference-free no-go.

## The physical observable

Use the two circular polarizations of the EXISTING physical point probe,
c_+,c_-, not an added reference oscillator. With A0 the initial physical
carrier occupation, define

    O_theta=(exp(-i theta)c_+^dagger c_- + h.c.)/sqrt(2A0).

It commutes with H_free=omega(N_++N_-), so no rotating fast-clock phase is
needed to measure it. In the physical projected transverse coordinates
from `BMN_RECOIL_RECEIVER_GATE.md`, this is

    O_theta = {cos(theta)[omega(Q4^2-Q5^2)/2+(Pi4^2-Pi5^2)/(2omega)]
               +sin(theta)[omega Q4 Q5+Pi4 Pi5/omega]}/sqrt(2A0).

The transverse projected canonical algebra justifies this operator form.
It is an ellipse-orientation observable, not a geometric horizon or a
new definition of classicality. It transforms under planar spatial
rotations because c_+^dagger c_- has angular charge two. Thus it removes
the fast orbital phase reference, not the spatial orientation axis.

## The carrier is not inert

The prior joint-unitary bound compares the actual orbital dynamics with

    H_product=[chi(K)-chi(A)](B^2+B)+chi(A)L^2.

The first term is the carrier's own branch-dependent dynamics. Discarding
it was allowed for a counter-only quadrature, but not for this observable.
We now approximate that carrier factor by its tangent at K=A, giving a
coherent carrier phase

    theta_+,s=t(B^2+B)chi_s'(A).

On the good charge sector K>=k0, Taylor's theorem bounds the additional
state error by

    d_linearize <= t(B^2+B) M2 sqrt(3A^2+A)/2,
    M2 = 20412 c7/(6k0)^(11/2)+32076 abs(c9)/(6k0)^(13/2).

Use the finite-reduced-mass coefficients here. The omitted charge sector
adds the same type of 2sqrt(p_bad) term as the preceding gate. The bound
uses the exact Poisson fourth central moment and a second-derivative bound;
it is checked against an explicit finite Fock-state evolution. No claim
that the actual carrier remains exactly coherent is made.

Apply the exact relative/total-center beam splitter to this comparison
state. Its physical carrier amplitude is

    p_s=sqrt(A0)[eta exp(-i theta_+,s)+delta],

while the physical counter state is the same displaced, attenuated Kerr
state as before. Here eta=S/(S+1), delta=1/(S+1). This keeps the carrier's
source response rather than introducing an unaffected phase standard.

## Exact comparison-state moments and error bound

Let the counter mean be m, its centered anomalous moment k=<c_-^2>-m^2,
and its isotropic quadrature variance v0=<N_->+1/2-|m|^2. For a coherent
carrier p and an otherwise arbitrary counter state,

    mean(O_theta)=sqrt(2/A0) Re[exp(-i theta)p* m],
    Var(O_theta)={|p|^2 v0+<N_->/2
                  +Re[exp(-2i theta)p*^2 k]}/A0.

The last formula avoids subtracting large raw moments. In particular,
the finite quantum carrier contributes approximately B0/(2A0)=.005 of
extra variance in the example; it is not a classical local oscillator.
An explicit two-mode state calculation verifies these moments.

Choose ONE axis along the difference of p_s* m_s and ONE midpoint
threshold. Cantelli's inequality supplies the comparison-state error.
Add the previous joint-unitary error and d_linearize branch by branch.
At S=1e8, distance ratio 10, epsilon/r=.1, target separation 12:

| Quantity | Value |
| --- | ---: |
| Stokes means A, B | +8.67589, -8.67651 |
| Stokes variances A, B | .505, .505 |
| Extra carrier-linearization bounds A, B | 4.21795e-6, 3.95415e-6 |
| Comparison-state readout error bound | .00666390 |
| Full included-channel error bound | .00943600 |

The slightly larger mean contrast comes from also reading the carrier's
branch-dependent response. The calculation still uses the slow readout
time, about 5.027e30 mu^-1, but O_theta does not rotate at the bare orbital
frequency. This does not establish arbitrary-time stable records or bound
the omitted effective-action terms over that interval.

## What if neither a fast phase nor an orientation reference is admitted?

Define a CONTROL with single-time measurements on ONLY these two physical
probe modes, invariant under both

    N=N_++N_- and J=N_+-N_-.

This is an explicit operational restriction. BMN's global spatial rotation
is not a gauge redundancy that automatically imposes it. A supplied frame,
extra relational modes, measurement apparatus or temporal protocol can
change the accessible algebra and invalidate the restriction.

Within this control, every joint (N,J) eigenspace is one-dimensional, so
every allowed effect is number diagonal. In the infinite-mass diagonal
orbital Hamiltonian the two source branches preserve identical Poisson
number probabilities exactly. The phase signal disappears under this
restricted access even if the underlying states differ greatly.

There is also a finite-recoil bound for the CHARGE-CONSERVING restricted
normal form. Let epsilon_s bound the probability that the included source
center/radial sector leaves its initial vacuum. Initially the source has
zero free and angular charge, while the probe number distribution p0 is
the same in both branches. Conservation implies that, if the source
returns to that vacuum, the measured probe numbers equal the initial
charge labels. Coupling the initial charge distribution to the final
number measurement therefore gives

    TV(p_s,p0)<=epsilon_s,
    P_error_invariant >= [1-epsilon_A-epsilon_B]/2.

This does not assume the initial coherent state is a classical mixture:
the invariant final measurement makes its distinct-charge coherences
irrelevant. A direct finite charge-block unitary test checks the bound.
The known radial Kerr self-Hamiltonian preserves these charges; the result
does not extend to arbitrary added terms that break the assumed charges.

Using the preceding included-source escape bounds .00448786 and .00271723
gives

    P_error_invariant >= .49639746.

Thus the same selected dynamics supports a <1% clock-neutral oriented
readout but no useful two-mode, doubly invariant readout under these
assumptions. This identifies a reference resource in the proposed record;
it does not show that scalar gravitational information is fundamentally
inaccessible without a classical frame.

The multiplicity-free qualification is essential. With more detector
modes, distinct states can have the same total free and angular charges,
and invariant operators can read relative phases inside that degeneracy.
A simple four-mode control in the tests demonstrates this failure of the
two-mode obstruction. It is only a limitation check, not a new model of
emergent frames or an implemented BMN detector.

## Literature and relation to the original aspiration

Reference-dependent objectivity is established prior art:
[Le, Mironowicz and Horodecki](https://arxiv.org/html/2006.06364) study
objectivity under changes of quantum reference frame.
[Cwiek and Korbicz](https://arxiv.org/html/2506.05545) explicitly study
multi-observer covariant frame agreement and limitations of their readout's
non-disturbance. The program already audited these papers; this is not a
newly discovered gap in that literature. Do not restart a generic spin
reference-frame model or present broadcast orientation as novelty.

The BMN calculation now distinguishes rapid clock phase, spatial reference
and invariant record access. That is useful for identifying what the
candidate actually assumes. The common emergence of public classical
variables and geometric/causal structure is still unproved. In particular,
completing a readout in a supplied spatial frame would not establish it.

## Next calculation, using actual detector degrees of freedom

The BMN point probe has unused SO(3) oscillators of frequency mu/3, not
only the active SO(6) plane of frequency mu/6. Their scalar pair channels
provide possible degeneracies absent from the two-mode control. Before
adding any abstract reference, calculate the actual mixed vertex with
probe SO(3) displacement and orbital ellipticity, including its squared
mass and velocity insertions. A probe pair can match the fourth orbital
harmonic. The relevant question is whether the same matrix interaction
populates an invariant detector observable in a source-dependent way.

This is a proposed calculation, not an assumed squeezing Hamiltonian or
a proved record. Keep the full detector/source action and source disturbance
in the comparison. The resulting channel could vanish, be too weak, or
fail the self-consistency bound. Remaining non-radial source channels,
projector/slow-operator matching and long-time errors also remain open.

Code: `bmn_stokes_receiver_gate.py`. Eight focused tests:
`python -m unittest test_bmn_stokes_receiver_gate -v`.

Follow-up completed in `BMN_PROBE_PAIR_GATE.md`: the proposed native
SO(3) pair amplitude cancels through r^-9 for every irreducible source
rank, with full velocity/seagull insertions. Do not assume that resonant
frequency matching alone supplies an occupation readout. The next
comparison uses two native probes with their mutual interaction retained.
