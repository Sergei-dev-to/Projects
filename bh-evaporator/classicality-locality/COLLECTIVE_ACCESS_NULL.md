# E1c: collective access without public records

## Decision

The no-record null succeeds. A finite-norm collective transport term can
be almost invisible to localized preparations without decoherence,
monitoring, or public records. This invalidates that invisibility as evidence
for record-induced locality. Pause the graph branch as a stability control.
The graph-specific coefficient in DRESSED_GRAPH_TRANSPORT.md remains a
verified result; its priority and uniform real-time application remain open.

## Exact standalone channel

Take a one-particle ring with N sites, nearest-neighbor adjacency A, and

    H = H_loc - g P,  H_loc = -J A,
    P = |u><u|,  u_i = 1/sqrt(N).

The graph calculation motivates this structure but does not prove that this
is a uniform real-time approximation to the full graph Hamiltonian.
The ring and its distance are supplied, not emergent.

Because [H_loc,P]=0,

    U(t) = U_loc(t) [I + (exp(i*g*t)-1) P].

For a pure initial state with p=<P>, trace distance (half trace norm) is

    D(U psi, U_loc psi) = 2 |sin(g*t/2)| sqrt(p*(1-p)).

Every localized site state has p=1/N. Convexity therefore gives, for every
site-diagonal density operator, at ALL times,

    D(U rho U^dag, U_loc rho U_loc^dag)
      <= 2 |sin(g*t/2)| sqrt((1/N)*(1-1/N)) <= 2/sqrt(N).

The same bound holds with an arbitrary classically correlated reference,
rho_SR=sum_i p_i |i><i| tensor rho_R,i. It is not a diamond-norm bound:
coherences between sites and extensive encodings are excluded. Nor does it
cover arbitrary interspersed time-dependent controls.

For a coherent preparation supported on m sites, Cauchy-Schwarz gives
p<=m/N. If m<=N/2 the pure-state bound is at most
2|sin(g*t/2)|sqrt((m/N)*(1-m/N)). No record argument enters this estimate.
In particular, the null can use a known PURE localized input, so it does
not depend on postulating a fundamentally mixed closed system.

## A sender operation, not a changed Hamiltonian

Let A_sender and B_receiver be opposite quarters of the ring. The sender
encodes a bit as either the uniform W state on its quarter (bright) or the
same state with a sign flip on half that quarter (dark). The latter has
zero overlap with u. The encoding operation acts only on the sender region;
the Hamiltonian and receiver observable are identical for both messages.

For J=0, the bright receiver occupation is

    Pr(B|bright) = 4 f_A f_B sin^2(g*t/2),

while Pr(B|dark)=0. At f_A=f_B=1/4 and t=pi/g the difference is 1/4.
For J=1,g=4, exact FFT evolution gives:

| N | bright Pr(B) | dark Pr(B), numerical | same-support mixture Pr(B) |
|---|---|---|---|
| 64 | 0.25 | < 3e-32 | 0.015625 |
| 256 | 0.25 | < 3e-32 | 0.00390625 |
| 1024 | 0.25 | < 3e-32 | 0.0009765625 |

The local-only bright probability is also below 3e-32 in these calculations.
Those values are numerical floors, not analytically exact zeros for J!=0.
The extensive coherent preparation is an additional resource. Its physical
preparation time and cost are not derived here. This is not a protocol using
only a bounded-size sender and receiver.

## Actual records do not change the null

A controlled modular-add unitary can produce

    sum_i psi_i |i>_S |i>_A |i>_B.

Either register independently reads the site label perfectly. Tracing both
registers leaves the site-diagonal state, but the same subsequent system
channel results from that reduced state prepared otherwise. Future readout
of S alone cannot certify how its mixed state was prepared. Conversely,
Fourier measurements of both record registers and conditional phase
correction erase the records and restore the coherent input. These are
ordinary unitary copying and quantum erasure, not a new mechanism.

Four tests check independent dense evolution, exact trace distances,
same-Hamiltonian bright/dark readout, and the explicit copying unitary plus
all eraser outcomes. Run:

    python -m unittest test_collective_access_null -v
    python collective_access_null.py

## Prior-art and interpretation audit

Many-site versus one-site access in long-range systems is already central
to [Guo et al., 1906.02662](https://arxiv.org/html/1906.02662).
The rank-one identity above is an elementary channel control, not a claimed
new locality theorem.

[Catalano et al., 2212.07744v2](https://arxiv.org/html/2212.07744v2)
derive strong-dephasing classical jump rates proportional to squared
long-range hopping amplitudes. Their finite-power interactions retain
algebraic tails even where the bulk becomes diffusive. BRIDGE1_ZENO.md
already implements the corresponding record/dephasing logic. Appending
that known mechanism here would not demonstrate a common origin of records
and geometry.

What survives is a useful distinction: small individual transport matrix
elements, a small channel on restricted preparations, and absence of a
collective channel are different assertions. None alone establishes public
classicality. Further graph work is deferred unless a genuinely new
record/geometry dependence survives this preparation-only null.
