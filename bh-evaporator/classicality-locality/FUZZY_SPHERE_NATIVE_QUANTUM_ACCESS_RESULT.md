# Full low band, native quantum correction and failed vacuum records

Status: leading native degenerate quantum perturbation calculation and exact
access within its effective scalar block. No finite-time native error bound,
regional public records, common emergence or originality claim.

## Full six-coordinate symbol

The previous three-coordinate diagonal ansatz omitted three physical shape
directions. `fuzzy_sphere_full_low_band.py` restores all six l1 directions
using the symmetric slice X_i=(I+Q)_ia L_a, Q=Q^T. Its unit-inertia symbol is

    H2 = .5 Tr(P^2)+Tr(Q^2),
    H3 = 2 Tr(Q)Tr(Q^2)-(5/3)Tr(Q^3)-(1/3)Tr(Q)^3,
    H4_potential = [(Tr Q^2)^2-Tr(Q^4)]/4,
    H4_kinetic = ||[Q,P]||_F^2/8.

The last term comes from gauge reduction and is not optional. Potential and
kinetic coefficients were independently checked against the existing full
singlet chart at N2 and N3. The diagonal restriction reproduces the prior
normal form. All five shape directions have the same radial cross-phase
coefficient -7/18 and pair-conversion coefficient -1/72 at unit inertia.

This does not remove higher angular modes from the quantum theory. Their
vacuum fluctuations change the effective low-band operator even though the
classical matrix ansatz closes.

## Native quantum block

In trace-orthonormal weak-fluctuation coordinates,

    H = H2 + sqrt(h) H3 + h H4 + ...,
    h=1/(N kappa^3), tau=kappa t.

`fuzzy_sphere_low_band_quantum.py` computes the degenerate two-quantum l1
block with all higher angular modes initially in the reference vacuum:

    K_E = P H4 P + P H3 Q (E-H2)^(-1) Q H3 P,
    E=2 sqrt(2), Q=1-P.

P has21 states. The second term includes ALL physical virtual cubic modes
of the finite-N model; no three-coordinate quantum truncation is used. A
cubic operator on these states produces at most five quanta, so the virtual
sum is finite without imposing an arbitrary excitation cutoff. Its enumerated
state counts are270 (N2),9799 (N3),76966 (N4), including tiny numerical entries.
No cubic denominator vanishes; at N3/N4 the smallest is.378937381963.

The first term includes the full six-coordinate Weyl quartic and higher-mode
vacuum contractions of BOTH the potential and reduced kinetic symbols.
For the metric polynomial .5 p^T B(q)G B(q)^T p, these include high-q
contractions into low-p^2 and high-p contractions into low-q^2. An independent
native quartic-symbol polarization test verifies their factors and signs.

At this order the native flat-measure scalar and Weyl-versus-divergence
ordering correction contribute only identity terms. They are dropped, since
the block's level differences and mixing are unchanged. The difference
between the cubic Moyal commutator and its classical quartic Poisson symbol
is likewise constant. As an independent quantum check, at N2 the direct
Fock virtual sum agrees with the Weyl-quantized symbolic normal form up to
an identity matrix. This does NOT justify ignoring ordering at later orders.

## Rotational scalar pair sector

Inside P, define normalized states

    |R> = (a_r^dagger)^2 |vac>/sqrt(2),
    |S> = sum_(s=1..5) (a_s^dagger)^2 |vac>/sqrt(10).

Their two-dimensional scalar sector has leakage below3.5e-14 within the
effective21-dimensional block. Let C0=Tr(L_i^2)=N(N^2-1)/12 and report
K_tilde=C0 K_E with its scalar trace removed. The off-diagonal element is
-sqrt(5)/36 in all tested cases. Higher-mode vacuum effects change the gap:

| N | gap K_SS-K_RR | off-diagonal | maximum effective R->S probability |
|---|---:|---:|---:|
| 2 | -10/9 | -sqrt(5)/36 | 1/81 = .0123456790 |
| 3 | 8.0215204197 | -.062112999375 | .000239776966 |
| 4 | 27.4044392539 | -.062112999375 | .0000205482211 |

These maxima use4g^2/(Delta^2+4g^2) for the effective two-state Hamiltonian.
They are NOT full-native all-time conversion bounds or evidence of monotonic
large-N behavior. In the scaled time tau, its propagator uses slow time
s=h tau/C0=tau/(N kappa^3 C0). At unit kappa the physical correction is
K_tilde/[N Tr(L_i^2)]. Finite-h preparation/observable dressing and evolution
remainders have not been bounded over those slow times.

The vacuum-induced gap reversal at N3 illustrates why using only the
classical radial/shape coefficient table as a quantum Hamiltonian was unsafe.
The two-quantum radial excitation is better protected against this particular
conversion in the tested larger models, but that is not the same as a good
public record or a generally protected radial pointer.

## Label versus phase: the actual access test

Compare input source labels |0_r> and |2_r>, with the SAME five-mode shape
vacuum. Compare separately their normalized plus/minus superpositions to
test phase access. In the leading effective dynamics,

    |0_r,0_shape> -> |0_r,0_shape>,
    |2_r,0_shape> -> a |2_r,0_shape> + b |0_r,S>,
    p=|b|^2.

Reduced density matrices, not merely a diagonalized source density matrix,
give the exact trace distances in this model:

| accessible algebra | label distance | plus/minus phase distance |
|---|---:|---:|
| all five shape modes | p | sqrt(p) |
| any one shape mode | p/5 | sqrt(p/5) |

Equal-prior label error is(1-D_label)/2; phase guessing advantage isD_phase/2.
At maximum conversion the collective label errors are.49382716, .49988011
and.49998973 for N2,3,4. N2's collective phase advantage is.05555556, versus
only.00617284 label advantage. At N3 the corresponding numbers are.00774237
and.00011989. The information which does escape is not preferentially a
classical label with inaccessible relative phase.

The five oscillator factors are physical mode algebras in the local chart,
NOT five spatially separate observers. Full regional access and native
operator/preparation dressing remain unadmitted. This test therefore rules
out a proposed vacuum-readout route within the leading benchmark; it does
not establish a general obstruction to emergent classical geometry.

## Literature and interpretation

This isometry is, up to phases, the standard amplitude-damping dilation.
Preskill's original lecture notes Sec3.4.3, Eq3.129 were read directly:
https://www.preskill.caltech.edu/ph229/notes/chap3.pdf
Thus the access behavior is known quantum-channel physics, not a newly
discovered common mechanism. Here the native matrix calculation fixes its
coupling, vacuum-induced gap, and the failure of the desired access criterion.

Quantum normal forms and Weyl/Moyal methods are also established prior:
Cargo, Gracia-Saz and Littlejohn, math-ph/0507032, relevant HTML discussion
read: https://arxiv.org/html/math-ph/0507032
Their integrable all-order construction is NOT an integrability theorem for
our resonant matrix problem. The finite-order block here is verified directly.

## Program adjustment

Vacuum protection should not be described as classicality: it suppresses
both disturbance and useful record acquisition. Next use occupied probes,
but compute their complete native resonant interactions rather than keeping
only a convenient cross-phase term. Those interactions can convert radial
action to shape action while changing a probe within its degenerate band.
The record-rate/disturbance comparison must include that backaction and the
same geometric-response coefficients. Details are in
`NATIVE_OCCUPIED_PROBE_GATE.md`.

The original goal remains open: the sphere, access organization and probe
preparation are still inputs. A successful dispersive measurement would not
by itself explain the common emergence of geometry and classical records.

Verification: full-low-band3 tests and quantum/access5 tests pass together
in3.720s. Latest full focused result is in `RESEARCH_PROGRAM.md`.
