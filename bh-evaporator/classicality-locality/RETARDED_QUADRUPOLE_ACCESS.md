# Retarded quadrupole audit of point-curvature access

## Decision

The radiation-only fixed-start saturation is an exact operator benchmark,
but it is not a controlled prediction for unlimited observation at fixed
radius. A leading nonrelativistic retarded quadrupole already has omitted
tidal terms whose optimal distinguishability eventually exceeds that of
the wavefront. This removes a potential false positive for an access
boundary. It does not refute common-origin models in general.

There can still be an intermediate radiation-dominated regime when the
receiver radius greatly exceeds the pre-event baseline. The bounds on
that regime must concern the full covariance dual norm, not a pointwise
wave-zone estimate or just the old optimal filter.

## Source and metric conventions

The starting multipole solution is established, not our result. See
Blanchet, [Post-Newtonian theory for gravitational waves,
Section 2.1.2, Eq. (65)](https://arxiv.org/pdf/1310.1528).
We read that section and converted its gothic inverse-metric variable
to the physical perturbation g=eta+h with mostly-plus signature.
The linearized mass-quadrupole contribution, with c=1, is

    bar h_00 = 2G partial_kl [I_kl(t-r)/r],
    bar h_0i = 2G partial_j [dot I_ij(t-r)/r],
    bar h_ij = 2G ddot I_ij(t-r)/r.

These are lower indices and bar h is trace reversed. The plus sign in
bar h_0i includes the change from upper to lower indices. The exterior
solution assumes conserved monopole and dipoles. We use only its leading
mass quadrupole; this is not the complete relativistic scattering metric.

Our source difference has the same incoming state and outgoing equal-mass
pairs along x versus y. At leading order in beta=v/c,

    I_ij(u) = q(u) S_ij,  S=diag(1,-1,0),
    q(u) = 2 m beta^2 [u_+^2 * h_tau](u),
    h_tau(u)=(1-|u|/tau)_+/tau.

Temporal convolution is the earlier conserved-source idealization, not
an autonomous collision Hamiltonian. The common monopole and dipole cancel.
Higher multipoles and relativistic corrections have not been bounded in
the measurement norm. The receiver is at (0,0,r) with D=S/sqrt(2).

## Retarded curvature calculation

With E_ij=R_0i0j and F=q(t-r)/r, direct Cartesian differentiation gives

    D:E = G sqrt(2) [2 ddot F_r/r - q''''/r - F_rr/r^2 + F_r/r^3]
        = -G sqrt(2) [q''''/r + 2q'''/r^2 + 3q''/r^3
                       + 3q'/r^4 + 3q/r^5].

Useful axis identities are partial_xx F=F_r/r and
partial_xxxx F-partial_xxyy F=2(F_rr/r^2-F_r/r^3).
A separate SymPy Cartesian differentiation with q(u)=exp(k u) gives
zero difference from the displayed polynomial in arbitrary k. This checks
all five derivative coefficients, not just the radiation term.

Define H=step*h_tau, J=u_+*h_tau, P=u_+^2*h_tau. The curvature difference is

    delta E_D = -C_D/(2r) [h_tau' + 2h_tau/r + 3H/r^2
                           + 3J/r^3 + 3P/(2r^4)],
    C_D = 8 sqrt(2) G m beta^2.

The first term agrees with the previous wavefront normalization. After
the pulse, H=1, J=u, P=u^2+tau^2/6: the rest does not disappear.
These terms cannot be extrapolated to arbitrarily late times using a
finite-order source expansion.

## Same norm, different errors

Use the point-vacuum covariance and restricted Green function G_5 from
`POINT_CURVATURE_MEMORY_ACCESS.md`. For the five bracketed terms s_i, compute

    M_ij = integral_I du dv s_i(u) G_5(u,v) s_j(v),  I=(-L,T).

The physical squared mean-to-noise norm is

    Q_full = 5 C_D^2/(16 G hbar r^2) sum_ij M_ij.

Three diagnostics must not be conflated:

    full correction/radiation norm = sqrt(sum_i,j>0 M_ij / M_00),
    fractional mean shift in old optimal filter = sum_j>0 M_0j/M_00,
    Q_full/Q_rad = 1 + 2(old-filter shift) + (correction norm ratio)^2.

The first controls the approximation uniformly over admissible filters.
The second need not detect an additional signal direction.
All of these retain prescribed source branches, a free Gaussian noise
model, and an ideal point observation. They are not apparatus channels.

## Long-interval scaling

The first persistent term is 3H/r^2. For tau,L fixed and T large, H fills
almost all the interval. The known torsion function on (-1,1) is
(1-u^2)^(5/2)/120, giving integral du dv G_5=pi/384 there. By scaling,

    ||3H/r^2||_*^2 ~ 9 pi T^6/(24576 r^4).

For tau much smaller than L, ||h_tau'||_* ~ sqrt(2/pi) L. Therefore

    ||3H/r^2||_*/||h_tau'||_*
        ~ [3 pi/sqrt(49152)] T^3/(r^2 L),
        coefficient = .04251 approximately.

This is an asymptotic within the quadrupole model, not permission to take
T=infinity physically. Its crossover scale is approximately
2.86 (L r^2)^(1/3). The other persistent terms bring additional powers of
T/r. There is a parametric intermediate window

    tau << L << T << (L r^2)^(1/3) << r

when L/r is small enough, in which this obstruction can be suppressed.
It is an intermediate plateau, not an ultimate public/private horizon.
Restoring c, the criterion uses (cT)^3/[r^2(cL)].

## Finite-pulse check

For L=4, tau=1, r=10000, integrating all five terms gives:

| T | correction/radiation norm | old-filter mean shift | Q_full/Q_rad |
| ---: | ---: | ---: | ---: |
| 16 | .00047124 | -.00041351 | .99917320 |
| 64 | .00042234 | -.00039811 | .99920397 |
| 256 | .00211768 | -.00093466 | .99813517 |
| 1024 | .12371865 | -.01816386 | .97897859 |
| 2048 | 1.02998736 | -.10454668 | 1.85178061 |

Different T values have different radiation denominators. The slight
reduction in the ratio at intermediate T is interference between signal
components, not a violation of monotonicity of access to a fixed signal.
At the last row T/r=.2048. For sufficiently small beta the source remains
compact relative to r over this finite observation period; nevertheless
a uniform higher-multipole error bound is still absent.

## What this changes

The earlier mathematical saturation does not establish an enduring
physical information barrier for the scattering experiment. It isolates
a transient radiation channel while excluding a continuing tidal signal.
The discrepancy becomes relevant in the measurement norm well before a
formal T=infinity limit. Conversely, an intermediate plateau can exist;
the calculation does not justify saying that every saturation effect is
an artifact.

No originality clearance is claimed. Multipole fields, matched filtering,
and the Green kernel are known. The specific optimized-error comparison
is a checked diagnostic in this program; a dedicated prior-art search
must precede treating it as a new result. It supplies no emergent G,
causal structure, or relation between a Heisenberg cut and a true horizon.

Next gate: remove or operationally distinguish persistent branch-dependent
source fields before comparing durable records to causal inaccessibility.
Possibilities include recombining the source, retaining a material memory
detector after the pulse, and explicitly comparing the accessible algebras.
Those changes alter the physics and cannot be claimed as consequences of
the present calculation. Also retain the finite-aperture and source-error
gates; neither is solved here.

Verification: six new tests pass in .269s, covering direct pulse
convolutions, scaling, covariance positivity, quadrature convergence,
the independent torsion normalization, and the distinct error diagnostics.

## Immediate literature disposition

Read Pang and Chen, [1903.09378v1](https://arxiv.org/html/1903.09378),
Sections II.3 through IV.3. They relate interferometer waveform QFI to
radiated gravitational power, and relate decoherence to QFI under a
white-noise, Born-Markov approximation. Their finite-arm antenna factor
and optical transduction are explicit. They distinguish the stationary
driven-radiation setup from the initial-state decoherence setup, and note
that quantum signal fluctuations complicate a classical-signal QCRB.
They assume a background spacetime and a perturbative quantum GW field.

Program consequence: a generic reciprocity between measurement,
gravitational radiation, and decoherence is not a new target. Their
calculation does not by itself provide our compact-time curvature norm,
nor derive classical records and causal structure together. It is a
receiver-model prior that must be matched before introducing another
linear apparatus. This read is not a normalization audit of their equations
or proof that the present near-zone comparison has no prior counterpart.

Final full-suite verification: 512 tests pass in 38.827s. No live sessions.
