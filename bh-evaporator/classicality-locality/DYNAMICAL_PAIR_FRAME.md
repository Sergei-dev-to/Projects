# A fixed instantaneous metric coefficient need not give a propagation cone

Status: exact spectral diagnostic. Originality unestablished; no common
emergence, redundant records, or spaceless substrate has been demonstrated.
Files: `dynamical_pair_frame.py`, `test_dynamical_pair_frame.py`.

## Why this follows the receiver correction

`POLAR_PAIR_RECORD_ACCESS.md` showed why physical particle observables must
replace an assumed quasiparticle partition. The next question is also
operational: when a pairing component is quantum dynamical, is its formal
metric bilinear enough to predict physical fermion spectral poles?

This is a counterexample to that inference, not a proposed gravity model.
The momentum label, laboratory dispersion, pairing amplitude, two-state
collective truncation and its tunneling scale are supplied. The model is
unitary but mean-field pairing conserves only fermion parity, not physical
particle number. A number-conserving microscopic condensate derivation is
still absent. The separate finite-number control does not fill this gap.

## Physical Hamiltonian and exact spectrum

Use two physical fermion modes R,L and a sign spin with Pauli operators
Q_x,Q_z. Define P^dagger=c_R^dagger c_L^dagger and

    H = xi(n_R+n_L-1) + a(P^dagger+P)
        + i d Q_z(P-P^dagger) + Omega Q_x,       Omega >= 0.

For a momentum block of the prior band, a=c p_x and d=b p_y. At fixed
Q_z=+/-1, the even paired sector has ordinary BdG energy

    E_static = sqrt(xi^2+a^2+d^2).

The instantaneous even-sector fermion Hamiltonian squares to exactly
(xi^2+a^2+d^2) times identity, including on the sign spin. Thus the
coefficient conventionally identified with the transverse metric,
b^2 Q_z^2, has NO fluctuations. This statement uses an operator identity,
not an average-field substitution. Nevertheless Q_z does not commute with
the complete Hamiltonian when Omega is nonzero.

Let E0=sqrt(xi^2+a^2) and L=sqrt((E0+Omega)^2+d^2). Squaring the even
block gives energies +/-sqrt((E0+/-Omega)^2+d^2); its ground energy is -L.
The odd fermion sectors have energies +/-Omega, since pairing vanishes
there. Therefore physical addition/removal of one R fermion has two poles
at positive excitation energies

    epsilon_low  = L-Omega,
    epsilon_high = L+Omega,

with respective summed addition/removal weights

    w_low  = [1+(E0+Omega)/L]/2,
    w_high = [1-(E0+Omega)/L]/2.

The weights sum to one by the fermion anticommutator. One derivation notes
that the odd-sector energies are the eigenvalues of Omega Q_x and that
<Q_x> in the initial ground state is -(E0+Omega)/L. The physical fermion
operator commutes with Q_x. In exactly degenerate ground sectors we use
the normalized ground-space projector for the symmetric zero-temperature
state; this prescription is explicit in the numerical Lehmann calculation.

On the transverse ray E0=0 and |d| << Omega,

    epsilon_low = d^2/(2 Omega) + O(d^4/Omega^3),
    w_low = 1-d^2/(4 Omega^2) + O(d^4/Omega^4).

The actual low-energy pole is QUADRATIC in p_y, with weight tending to
one, while the fixed instantaneous metric predicts |b p_y|. This is not
a pole with vanishing observable residue. For Omega=.2 and d=.0002, the
ratio epsilon_low/|d| is approximately .0005 and w_low>.999999.

At Omega=0 both poles coincide at E_static and recover the static cone.
For finite Omega a static-cone approximation can hold above the tunneling
scale, but fails asymptotically toward the transverse node. Limits
Omega->0 and momentum->0 require an explicit order. No physical
space-time signaling cone has yet been calculated from this mode family.

Three focused tests compare full eight-dimensional Fock-space Lehmann
weights and four spectral moments with the analytic poles, check the
instantaneous-square identity, resolve the quadratic low pole, and recover
the static limit. The equal-time square alone fails this physical test.
Full-suite verification: 563 tests pass in 38.767 s.

## Prior-art boundary

[Nakashima and Ikeda, section II](https://arxiv.org/html/2101.10762)
explicitly treat the additional polar-distorted pairing component as a real
Ising field; its sign is chirality. Their collective fluctuation action is
already dynamical. Merely replacing a pairing parameter with an Ising
variable is therefore not a novel framing. Their clean polar transition
is a formal comparison, not the stable experimental clean phase.

Fluctuating pairing and fermion spectral functions have an extensive
literature. Primary leads located include
[Gusynin et al.](https://arxiv.org/abs/cond-mat/0007271) and
[Lange et al.](https://journals.aps.org/prb/abstract/10.1103/PhysRevB.96.064506).
Only abstracts/search descriptions were inspected for these leads; no
claim that their derivations omit or contain the exact example above.
The present calculation is independent elementary finite-system algebra.
No novelty claim follows from missing search keywords.

## Next common-mechanism gate

Update: this gate has now been executed for a finite symmetric paired bath;
see `SHARED_PAIR_BACKREACTION.md`. The common spectral/record example has
a concentration countercontrol, so homogeneous sign-bath sweeps have been
retired as the main route. The outline below records the tested proposal.

The potentially relevant connection is not a metric average. It is whether
the same matter modes that acquire public information about an order field
also suppress its coherent motion enough to establish a reproducible
low-energy propagation law. This has to survive known tunneling-dressing
physics, and it must not be implemented by appending an unrelated recorder.

The nearest first test is a sign spin coupled to MANY paired modes from
the same band, with the same d_k=b p_y vertex. Ask whether their actual
physical fragment records and their backreaction on the sign dynamics
predict the physical fermion poles in the SAME state and energy window.
A bare tunneling parameter Omega is a remaining independent input; an
eventual microscopic order-field theory must supply its dynamics.

An adiabatic product-ground-state projection would suggest
Omega_eff=Omega*product_k E0_k/sqrt(E0_k^2+d_k^2). That overlap formula is
known dressing physics and is NOT yet a calculation of the full model.
The earlier graphity audit in `RESEARCH_PROGRAM.md` already demonstrated
why virtual processes can survive small ground-state overlaps. Reuse that
lesson: check the actual spectral kernel, residues, virtual excitations,
and order of limits before inserting Omega_eff into the two-pole formula.

[Lampo et al., section II](https://arxiv.org/html/1702.08427) study record
formation in a pure-dephasing spin-boson model, explicitly with conserved
pointer operator. That calculation supplies relevant record methodology,
but cannot settle suppression of noncommuting Omega Q_x. No novelty is
claimed for bath-induced tunneling suppression or for spin-bath records.

Acceptance conditions for further work:

1. Keep noncommuting sign dynamics; do not insert a frozen pointer by hand.
2. Use record carriers from the same pairing Hamiltonian, not an independent
   dephasing bath selected to obtain the desired answer.
3. Define physical fragment observables, respecting the particle versus
   quasiparticle correction. Momentum fragments are not spatial observers.
4. Compare true fermion spectral poles and weights with record quality;
   equal-time bilinears, overlaps and source decoherence do not substitute.
5. Control concentration of all information in one fragment: orthogonality
   without redundancy must not be called public classicality.
6. Retain explicit laboratory geometry and mean-field limitations. A
   successful shared dependency here would be an analogue result, not GR.

First bounded action: audit the noncommuting-source many-mode projection
against exact small-system spectra and nearest primary dressing/record
literature. Abandon the extension if it only repackages known overlap
suppression with an independently attached probe. The full common-emergence
goal remains unmet.
