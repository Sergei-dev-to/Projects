# B5: an exact lower-bound route and an entropy interpretation

Status: exact identities and four tests; the low-temperature asymptotic
coefficient remains conditional. No original common-emergence result.

## Avoiding an unnecessary remainder requirement

Let F=-T log Z, c_I=partial F/partial h_I, and x_I=partial_T c_I for
H=sum h_I Gamma_I. The exact Maxwell relation and energy identity are

    x = -gradient_h S,
    h dot x = C_V.

These hold for a noncommuting Hamiltonian too. Consequently the complete
quartic response is bounded below by its projection onto any chosen
coefficient vectors. A small omitted correction to c itself would not have
controlled its temperature derivative; an exact projection avoids that error.

For independent centered Gaussian h_I of variance v, define

    Q=P_4(H^2/2),
    D_h=E ||h||^2=choose(N,4) v,
    D_Q=E ||Q||^2=choose(N,4) 3 choose(N-4,2) v^2,
    B(T)=E[Q dot x]/D_Q.

Gaussian odd moments give E[h dot Q]=0 exactly. Orthogonal projection in
the joint disorder/coefficient Hilbert space then gives

    E ||x||^2 >= (E C_V)^2/D_h + B(T)^2 D_Q.             (1)

This is an ensemble lower bound, not a typical-realization assertion or
an equality. Other Gaussian-chaos components cannot cancel the two
orthogonal projections in (1). The projected coefficient B itself still
contains all finite-N corrections and must be calculated or bounded.

For four-Majorana fragments the exact state form from B3 implies

    E F_T(A) >= E ||x||^2/choose(N,4).                   (2)

Permutation symmetry of the disorder relates a fixed four-mode fragment
to the coefficient average. Equation (2) uses 1/(1-c_I^2)>=1. Neither
equation turns small Fisher information into an independently readable bit.

## What kernel must actually be controlled

Write Q_I=sum_(A,B) s_IAB h_A h_B, with unordered distinct quartic pairs
A symmetric-difference B=I and Gamma_I Gamma_A Gamma_B=s_IAB I.
Two Gaussian integrations by parts give the finite-N identity

    E[h_A h_B x_I] = v^2 E[partial_A partial_B x_I]
                      = v^2 partial_T E[F_(IAB)].

F_(IAB) is the third coupling derivative of the normalized free energy,
equivalently the integrated connected imaginary-time three-point response.
It is not an unnormalized six-fermion moment. In particular,

    B(T)= [1/M] sum_(I,A,B) s_IAB partial_T E[F_(IAB)],
    M=choose(N,4) 3 choose(N-4,2).

The factorized large-N contraction used in B4 predicts B=partial_T K3.
Thus establishing B -> -32 sqrt(pi)/J^3 in the proposed double limit
would suffice to establish an excess-response LOWER BOUND, even without
a uniform expansion for every omitted quartic component. It would NOT
establish the full two-term asymptotic or an exact crossover location.

The ordinary Hilbert-space projection and Gaussian integration by parts
are standard tools. This changes the proof obligation; it is not claimed
as a new theorem in quantum information or statistical mechanics.

Finite disorder samples are not exactly orthogonal. The implementation
uses their full Gram matrix, including E_sample[h dot Q], rather than
inserting the infinite-ensemble formula into noisy sample averages.

## What the candidate response means thermodynamically

The Maxwell relation makes the interpretation less exotic than the initial
kernel comparison might suggest. A temperature-independent x is a coupling
gradient of the low-energy entropy, not an independent kind of geometry.
Define the cubic invariant L3=Tr(H^3)/(6d), so gradient L3=Q exactly.
The schematic B4 free-energy term is K3(T) L3. Its linear-temperature
part would therefore be an entropy correction

    delta S = 32 sqrt(pi) L3/J^3.

This is a statement about that particular invariant contribution. When
differentiating it, the coupling dependence of its kernel/energy scale
must also be kept; the radial subtraction ensures scale invariance of S0.
Do not identify Q alone with the exact entropy gradient.

The standard low-energy form is

    log Z = -E0/T + S0 + (3/2) log(C T) + 2 pi^2 C T + ...,

up to a convention-dependent temperature-independent normalization. It
gives entropy-gradient terms from S0, the prefactor, and C. Coupling
dependence of the normalization cannot be discarded in this problem.
The result concerns which effective-theory data determine microscopic
readout, not a new failure of gravitational thermodynamics.

## Prior art and the remaining useful gate

[Berkooz et al.](https://arxiv.org/html/2104.03336), sections 5-7,
already relate coupling invariants to sample-dependent correlators and
additional low-energy data. [Maldacena and Stanford](https://arxiv.org/html/1604.07818),
sections 4-5, provide the reparametrization sector and thermodynamic
expansion. Searches for sample-dependent entropy and the triangle response
did not locate the specific derivative comparison, but this is not an
exhaustive novelty clearance. The entropy-gradient interpretation is a
standard thermodynamic identity, not a new physical mechanism.

The next bounded calculation is the soft-mode dependence of the integrated
triangle. Its conformal integrand has weight one at every integrated
vertex, making the unregulated integral reparametrization invariant.
However it is UV divergent. A fixed physical-time cutoff is not invariant,
so cancellation of soft corrections must be checked with a matched
regulator, not inferred from the unregulated expression. Even a successful
check would leave non-soft connected terms and higher-order corrections.

Reproduce the exact controls with:

    python -m unittest test_thermal_response_projection -v

The four tests cover noncommuting entropy response, the energy identity,
empirical projection including singular Gram matrices, and Gaussian
integration by parts in an independently soluble commuting triangle.
