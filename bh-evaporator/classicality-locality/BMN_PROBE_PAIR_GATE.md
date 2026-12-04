# Native SO(3) probe-pair gate

## Result and scope

The proposed lowest-ellipticity pair-production channel in the unused SO(3)
point-probe modes cancels through r^-9 at one loop, for every irreducible
source rank. This is a fixed-order amplitude calculation, not an all-order
selection rule, an absence of occupation changes generally, or a no-go for
reference-free gravitational detection. Its research priority is unestablished.

The preceding `BMN_STOKES_RECEIVER_GATE.md` removes an external rapid orbital
clock from a conditional readout, but not its spatial orientation axis.
The present test asks whether native detector modes can provide an invariant
occupation signal without adding an abstract reference oscillator. The
simplest candidate does not supply that signal at the calculated orders.

## Background and insertions

Keep the source q=1/3, K_i=J_i/3+y delta_i3, and the previous SO(6) orbit

    x4=(r+epsilon) cos(omega t), x5=(r-epsilon) sin(omega t), omega=1/6.

Use the positive-frequency probe displacement y=z exp(2i omega t). The
point probe is rank one: its SO(3) trajectory is an exact tree oscillator,
with no nonlinear source-leg correction. Two y legs carry harmonic +4,
balanced by two ellipticity insertions. Only this holomorphic pair amplitude
is extracted; the y*y number-conserving response is a different calculation.

The new mass insertions are the coefficient B_y of y and V_y of ydot_E.
For direction 3:

    ghost: B_y=2J3/3, V_y=0;
    fermion: B_y=(2J3/3) tensor I16 - (i/2) I_n tensor gamma12,
             V_y=I_n tensor gamma3;
    boson: B_y=I10 tensor(2J3/3), plus (1,2)=-i I_n,(2,1)=+i I_n;
           V_y has (0,3)=2i I_n,(3,0)=-2i I_n.

All sectors have a y^2 identity insertion. The positive harmonic linear
insertion is B_y-V_y/3. Every previous ellipticity seagull, background
velocity, and shifted propagator remains in the determinant calculation.

The fermion insertion is independently checked by squaring

    H_F=sum_i J_i gamma_i/3 + y gamma3 - i gamma123/4.

The boson insertion is checked against K^2, mass terms and the general
off-diagonal SO(3) block 2[K_i,K_j]-i epsilon_ijk K_k. An unused gamma
anticommutes with this restricted H_F, pairing its first-order spectrum.
This does not settle determinant phases in arbitrary matrix backgrounds.

## Exact calculation and controls

Reuse the determinant word enumeration through a vertex-factory parameter,
leaving the radial-source default unchanged. Frequency orders through six
suffice at inverse power nine for this channel. An explicit guard rejects
any admissible word requiring a higher unimplemented frequency order.

For n=2 at r^-7 the exact weighted sector contributions to W are

    boson    69755/41472
    fermion -34433/20736
    ghost     -889/41472
    total                 0.

Thus the vanishing is not caused by empty sectors. Removing probe velocity
insertions instead gives -35/288; removing the direct y^2 seagull gives
-35/2304. Neither truncation is the on-shell physical amplitude. At this
particular order omitting frequency shifts alone still gives zero, so it
would be wrong to claim that this particular control detects their omission.

The ghost sector has an independent resummed scalar calculation. With
C2=(n^2-1)/4 and L the massive shifted loop integral, its two pieces are

    -2n [ L(4,-2,-2)
          -(2C2/27){2L(2,2,-2,-2)+L(2,-2,2,-2)} ].

Expansion of the mass r^2+C2/9 reproduces the ghost word sums through r^-9.
The coefficient 2C2/27 uses Tr(J3^2)=n C2/3 and the cyclic factor 1/2.

## Why small ranks suffice here

For each insertion its degree in source generators is bounded above by

    2 - y_degree - ellipticity_degree - radius_degree.

For a word of length l, total radius degree d, ellipticity degree e and
two y legs, the generator degree is therefore at most 2l-2-e-d. The
required frequency order is m=p+1-2l+d>=0 for inverse radius power p.
Consequently the generator degree is at most p-1-e.

The source and determinant traces are SO(3) covariant; at quadratic order
the two external direction vectors contract to their scalar product.
Normalized by n, their source trace is a Casimir polynomial of degree
at most floor((p-1-e)/2). This is a tighter bound than for radial-source
insertions, because a probe displacement replaces rather than multiplies
a source generator.

At e=2, ranks 1..3 suffice for p=7 and ranks 1..4 for p=9. Exact Gaussian-
rational evaluations at all those ranks vanish. The lower odd powers
vanish as well; p=1 has no admissible frequency-balanced word. Rank 5
at p=9 was also evaluated and gives zero, beyond what the bound requires.
This proves the stated all-rank, fixed-order cancellation, not an all-order
or nonperturbative result. Reducible source blocks add at this one-loop
probe-source determinant order.

## Literature boundary

The action, oscillator frequencies and orbital one-loop interaction are
established work, including
[Shin and Yoshida, hep-th/0409045](https://arxiv.org/html/hep-th/0409045).
The relation between matrix probe-source entanglement and tidal response
is also established in
[Gray, Sahakian and Warfield, 2103.06941](https://arxiv.org/abs/2103.06941).
Neither fact is a new result here. Targeted searches did not establish
priority for this pair coefficient; failure to locate it is not evidence
that it has not been calculated or follows from a known identity.

The worthwhile change is operational: an available frequency degeneracy
does not guarantee that the actual unitary dynamics writes information
into it. The zero removes an assumed detector channel. It does not turn
the prepared matrix source into an emergent classical geometry, and it
does not connect the Heisenberg cut to gravitational horizons.

## Next bounded comparison

Do not pursue ever higher inverse powers solely to rescue this channel.
Compare two native point probes on distinct orbits with the SAME source
partitions and include their mutual one-loop interaction. A scalar exchange
of their polarization coherences can be invariant under a common free
clock and planar rotation. For identically responding probes the leading
common phase cancels in that comparison; different radii may yield a
differential signal. Its quantum noise, source disturbance, and probe-probe
coupling must be derived together, not replaced by independent assumed
Kerr receivers.

This would only be a relational two-probe readout. A joint observable is
not redundant public access: disjoint independently readable composite
fragments would still have to be constructed. Spatial labels, orbit
preparation, microscopic time, and long-time effective-action control
remain supplied or unproved. Preserve that distinction at every gate.

Code: `bmn_probe_pair_vertex.py`; six tests in
`test_bmn_probe_pair_vertex.py`, including first-order fermion/general
boson checks, independent ghost loops, all-rank certificate data,
rotation/basis controls and deliberately incomplete-vertex controls.

The two-native-probe comparison is now implemented in
`BMN_RELATIONAL_PAIR_GATE.md`. It retains recoil, mutual coupling and
included radial channels, obtaining conditional error .00816094 atS=1e8.
This bypasses the unused SO(3) pair via an actual joint differential
readout, not by undoing the cancellation. Prepared plane/alignment and
full-matrix validity remain open. The next calculation is the omitted
epsilon^6 orbital action, before increasing detector complexity.
