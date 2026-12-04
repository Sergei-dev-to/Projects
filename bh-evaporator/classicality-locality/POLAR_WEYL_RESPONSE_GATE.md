# Polar-to-Weyl response and physical propagation

Status: checked analogue benchmark; originality and common-emergence status
NOT established. No emergent GR, G, horizon, or public-record threshold.

## Question and scope

Can the same fermionic coupling that sets an effective tetrad supply
evidence for classical geometric records? A necessary preliminary check is
whether the modes in its response actually propagate according to that
tetrad. A relativistic-looking frequency exponent alone is insufficient.

This is a different test from the retired de Sitter branch-sign example:
positive changes of the order-parameter magnitude change the dispersion
relative to fixed material laboratory rods and clocks. They are not a
coordinate relabeling. Nevertheless laboratory locality, the mean ordered
background and the comparison apparatus are inputs. Only the low-energy
quasiparticle metric is emergent. The calculation below does not dynamically
prepare the mean field or select an order-parameter branch.

The eventual common-mechanism test would require a quantum collective
coordinate obtained from the same pairing interaction, and conditional
states of disjoint material receivers. This file does not pass that gate.
It tests a prerequisite using a specified clean quadratic Hamiltonian.

## Primary comparison

- [Nissinen/Volovik 1710.07616v2](https://arxiv.org/html/1710.07616): read
  introduction, II.1-II.4 and opening III.1. The BdG Hamiltonian and its
  tetrad interpretation, the polar nodal line, and the orientation change
  are explicit prior. Their integrated orbital action is not an operational
  record calculation. Subsequent nonlinear pseudo-EM derivations not audited.
- [Nakashima/Ikeda 2101.10762v1](https://arxiv.org/html/2101.10762): read
  I-III and opening IV. Their BCS pairing-field construction supplies a
  microscopic origin for the collective variable. Clean polar fluctuations
  have a |omega_n| term; columnar disorder changes this to omega_n^2 log
  at low frequency. The clean transition is expressly hypothetical, not
  the claimed real-aerogel phase diagram. Disorder and finite-temperature
  response are not included in our benchmark.
- [Moore et al. 1912.07611v2](https://arxiv.org/html/1912.07611): read
  introduction, general setup, nodal-semimetal calculation through Eq. (15).
  Weyl optical viscosity scales as omega^3, hence the stress spectral
  function as omega^4. In the isotropic single-node convention their shear
  coefficient is omega^3/(640 pi v^3). Our two-node diagonal stress limit
  agrees with the associated coefficient. The exponent is NOT new.
- [Barcelo/Garay/Jannes 1002.4651v2](https://arxiv.org/html/1002.4651):
  read I-II. Condensation and Lorentz-linearization scales are already
  distinguished in analogue gravity; helium does not acquire Einstein
  dynamics merely because it has Weyl excitations. Their later collapse
  scenario is not being used or endorsed here.

A short spin-foam source search preceded this choice. Read
[Vojinovic 1307.5352v3](https://arxiv.org/html/1307.5352) I-II and
[Christodoulou/Riello/Rovelli 1206.3903v1](https://arxiv.org/html/1206.3903)
main text. Neither supplies a verified unitary
record-selection dynamics for the proposed orientation question. Do not
equate a constraint amplitude with a unitary channel, or loss of interference
with suppression of unwanted branch populations. No spin-foam calculation
has been started.

## Defined spectral quantity

Use hbar=1 and one formal BdG block per momentum,

    H_b(p) = xi_p tau_z + c p_x tau_x + b p_y tau_y,
    xi_p = (p^2-p_F^2)/(2m), v_F=p_F/m, 0<=b<c.

Spin multiplicity and physical Nambu double-counting factors are deliberately
not assigned; this fixes a mathematical normalization, not a helium rate.
The spectral integral below has neither a 2 pi Fourier factor nor a volume
factor. Negative band occupied and positive band empty is the reference.

    E_p = sqrt(xi_p^2+c^2 p_x^2+b^2 p_y^2),
    O_b = dH_b/db = p_y tau_y,
    |<+|O_b|->|^2 = p_y^2 [1-b^2 p_y^2/E_p^2],
    S_b(omega) = integral d^3p/(2 pi)^3 |<+|O_b|->|^2 delta(omega-2E_p).

This is the interband response to a uniform small modulation of b. It is
not a local density of records or a count of independently readable modes.
Momentum fragments are not substituted for spatial receivers.

## Independent shell calculation

For b p_F,omega << c p_F,E_F, linearize normal to the polar nodal ring
but retain its full angular coordinate phi. Put p_y approximately
p_F sin(phi), and use radial energy coordinates (c p_x,v_F delta p).
The radial delta integral gives omega/4. Therefore

    S_b(omega) = p_F^3 omega F(x)/(16 pi^2 c v_F),
    x=omega/(2 b p_F),
    F(x)=integral_0^(2pi) dphi sin^2(phi)
          [1-sin^2(phi)/x^2] 1_{|sin(phi)|<x}.

For x>=1, F=pi[1-3/(4x^2)]. For 0<x<1, set a=arcsin(x):

    F=4 [a/2-sin(2a)/4
          -(3a/8-sin(2a)/4+sin(4a)/32)/x^2],
    F=(8/15)x^3+(4/35)x^5+O(x^7).

Consequently the small-frequency point-node limit is

    S_b = omega^4/(240 pi^2 c v_F b^3) [1+O(x^2)],

whereas exactly at b=0 the polar limit is

    S_0 = p_F^3 omega/(16 pi c v_F).

The order of frequency and b limits matters. These are response laws, not
classicality transitions. The limiting exponents match known response
physics; the finite-b interpolation has not been priority-cleared.

In the Weyl approximation b O_b is the diagonal orbital stress T_yy.
For c=b=v_F=v, multiplying S_b by b^2 gives the two-node stress density
omega^4/(240 pi^2 v^3). Multiplying by pi/omega gives twice (4/3) times
the single-node viscosity coefficient quoted above. This matches the
known tensor and multiplicity conventions, not a new universal constant.
Outside the Weyl approximation, b O_b omits the radial-band contribution
to the physical laboratory strain stress; do not equate the two operators.

## Full-band checks and the separate cone scale

`polar_weyl_response.py` also integrates the exact quadratic radial band.
For fixed angular A=c^2 mu^2+b^2(1-mu^2)sin^2(phi), the on-shell p^2 roots
are

    u_+/- = p_F^2-2m^2 A +/- m sqrt(omega^2-4A p_F^2+4m^2 A^2).

The numerical angular chart cancels the root-coalescence singularity.
An independent test instead eliminates p_z in Cartesian coordinates with
an elliptical transverse chart. This checks the full-band normalization,
not only agreement of two discretizations of the shell formula.

The physical linear cone near p=(0,0,p_F) has transverse speed b. On
the nominal transverse ray p=(0,E/b,p_F), however,

    E_full/E_linear = sqrt[1+(E/(2m b^2))^2].

Uniform linearization therefore requires E<<m b^2, not only E<<b p_F.
The shell integral follows the curved Fermi surface and can retain its
point-node scaling well above that linearization range. A nonlinear change
of momentum coordinates in an integral is not a local coordinate change
of a physical wave packet in laboratory space.

The discrepancy affects a finite portion of the response. Weight the
positive-band group velocity by the same nonnegative spectral measure:

    v_y = p_y (xi_p/m+b^2)/E_p,
    <v_y^2>_S = integral v_y^2 dS / S.

In the small-x shell limit, the sphere angles n_y=b p_y/E and n_3=xi/E
give v_y/b=n_y+r n_y n_3, r=E/(m b^2). With weight
n_y^2(1-n_y^2), elementary angular moments yield

    <v_y^2>_S/b^2 = 3/7 + (2/21)r^2 + shell corrections.

For the full band n_y^2+n_3^2<=1 exactly, so |v_y|/b<=1+r/2. If P_out
is the fraction of this response weight with |v_y|>b, then

    P_out >= max(0,(<v_y^2>_S/b^2-1)/[(1+r/2)^2-1]).

This is a positive-measure bound, not an assertion about an isolated ray.
It describes conditional transition weight, NOT a fraction of public
classical records. It is not faster-than-light propagation in actual GR;
the microscopic laboratory model remains the specified nonrelativistic one.

At m=1,p_F=10,c=.8,b=.005,omega=.01:

    exact S             = 4.230800655687496e-6,
    shell S             = 4.230800414361944e-6,
    quartic asymptote S  = 4.2217159850974075e-6,
    exact/quartic        = 1.002151890516121,
    ray energy ratio    = 100.00499987500625.

The exact weighted RMS transverse speed exceeds 61 b, and the bound above
puts more than 37 percent of response weight outside the transverse Weyl
speed. Both the spectral density and velocity moment are checked by the
two independent root integrations. Eight focused tests pass.

## Consequences and next gate

Historical sequence below: the receiver gate has since exposed a physical
particle/quasiparticle partition mismatch; see `POLAR_PAIR_RECORD_ACCESS.md`.
The active next action is the dynamical-order spectral test in
`DYNAMICAL_PAIR_FRAME.md`, not the static spatial-receiver sweep below.

This calculation disqualifies a tempting inference: a Weyl-like response
exponent does not certify that the excitations involved in branch imprinting
respect the proposed effective metric. The general separation of energy
scales is known. The response-weighted application is a candidate technical
extension, not yet a priority-cleared original result or common mechanism.

The current result is limited to homogeneous linear response around an
already ordered mean field. Quasiparticle production is also not itself a
public record: conditional pair phases can disappear on restriction to one
receiver. In particular opposite weak pulses can differ in vacuum/pair
coherence while agreeing in number statistics to leading nonzero order.

Next bounded gate: specify a spatially bounded pairing-field perturbation
and parity-even material receiver coupling in this same laboratory model.
Compare no pulse versus a pulse, with opposite-pulse and zero-coupling
controls. Determine whether the response-weighted velocity discrepancy is
present in a *conditional receiver probability* and survives localization
and bandwidth errors. Do not call a global modulation a localized signal,
or a positive-energy mode projector a compact physical detector.

Only after that access test, and a closer response/analogue-propagation
priority comparison, could it be useful to solve for the collective field
with the same microscopic pairing interaction and backreaction. A Gaussian
overlap, viscosity power law, or two-level quench alone will not meet the
original common-emergence goal. No new universal size or mass follows here.

Full-suite verification: 548 tests pass in 36.787 s. No live sessions.
