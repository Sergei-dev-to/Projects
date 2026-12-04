# Size-uniform finite-window response locality

Date: 2026-09-09. Analytic follow-up to the conditional rigidity result.
Status: internally audited derivation at fixed onsite regulator, not a
priority-cleared theorem or an independently refereed result.

Follow-up: `RELATIVE_LOCALITY_CONTINUUM_GATE.md` now checks the proposed
energy-based cutoff removal, finds explicit coercivity and tail obstructions,
derives a protected low-total-excitation sector, and tests a DISTINCT
positive-square model. None of those steps removes this theorem's cutoff
or certifies the earlier numerical regime. Native constants are not reused
for the modified model.

## 1. Result and change of question

The full non-Gaussian Hartree model admits an exponential source-response
bound with constants independent of the number of sites. This goes beyond
the previous fixed-size bond-order rule, but does NOT uniformly bound its
epsilon^(2 distance) quotient. The preparation also changes: the proof below
uses a weak finite-depth UNITARY circuit, not the previous normalized
imaginary-time filter. Neither difference should be suppressed.

For a bounded even source G_a, source angle theta, and bounded one-site
receiver O_b, the result is

    |<O_b>_(theta,t) - <O_b>_(0,t)|
        <= ||O_b|| |theta| C0 exp(B_T t - beta d(a,b)),  0 <= t <= T.

The constants below are explicit, finite, and independent of site count L.
The same bound applies to the one-site reduced-state trace norm, with
||O_b|| omitted. Its trace DISTANCE is at most half this expression, capped
by 1. It does not apply to arbitrary many-site measurements or finite-N
collective fluctuation channels.

This is conditional persistence of state-supported locality under a family
of non-Gaussian dynamics. It is not selection of spatial states by scaling,
an all-time local phase, a spacetime reconstruction, or a record mechanism.

## 2. Precise setting

Use the Hartree equation in `relative_locality_rigidity.py`, with density=0:

    i dot psi = h[psi] psi,
    h[psi] = sum_ij [(U delta_ij - R Q_ij) p_i p_j - R P_ij q_i q_j]
             + 2 lambda sum_i Q_ii q_i^2 + sum_i v_i,
    Q_ij = <q_i q_j>,   P_ij = <p_i p_j>.

Each factor has a fixed finite dimension. Local q,p are bounded, Hermitian,
traceless, and odd under onsite parity. Each v_i is a state-independent even
onsite Hamiltonian, such as g q_i^4. No smallness or Gaussian closure is
assumed for v_i. U and v_i do not enter the estimates; lambda enters the
nonlinear feedback estimate. Units have hbar=1.

The graph E and its shortest-path distance d enter through INITIAL STATE
data only. Start with a parity-even product state omega, and apply D layers
of pair unitaries. Each layer is a matching of graph edges. D and graph
degree Delta are bounded independently of L. In the implementation:

    U_ij(epsilon) = exp[-i epsilon (q_i p_j + p_i q_j)/2].

The order of layers is fixed. Gates on a matching commute. Follow this
preparation by exp(i theta G_a), where G_a is even and onsite. This source
acts on all flavors in the native large-N interpretation, as before.

Let alpha_mu bound the integrated weighted pair-interaction norm of the
preparation. For the above gates, one may choose

    alpha_mu = ||q|| ||p|| exp(mu) sum_layers max_edges |epsilon_e|.

Empty layers contribute zero. A bounded-degree tree can be edge-colored
into a bounded number of matchings. More generally, the proof applies to
any specified bounded-depth edge circuit on a graph satisfying the volume
bound below. It does not derive a preferred graph, dimension, or topology.
The oscillator tensor factors themselves are also input structure.

At each finite L the regulated nonlinear equation has a global smooth
norm-preserving flow. The estimates are applied along these existing
solutions; existence of a size-uniform propagation bound is not presumed.

## 3. Constants and theorem domain

Choose mu>0 and beta>0. Define

    K = 16 |R| ||q||^2 ||p||^2,
    y0 = 1 - exp(-16 alpha_mu),
    yT = y0 exp(16 K T).

Require yT<1. For alpha_mu>0 and K>0 this means

    T < log(1/y0)/(16 K).

For alpha_mu=0 the background remains exactly a product of autonomous
onsite states and there is no restriction from this comparison equation.
The same comparison has no finite-time restriction when K=0.

Set

    A_T = (1-yT)^(-1/2),
    Cmix = 8 A_T + 16 A_T^2,
    kappa = mu/4,
    eta = kappa-beta > 0,
    V_eta = sup_i sum_j exp[-eta d(i,j)].

Require V_eta bounded independently of L. A sufficient bound for graphs
of maximum degree Delta>=2 is

    V_eta <= 1 + Delta exp(-eta) / [1-(Delta-1) exp(-eta)],
    (Delta-1) exp(-eta) < 1.

This includes chains at Delta=2. Polynomial-growth graphs permit better
bounds at every eta>0; the degree-only bound is deliberately conservative.
For Delta=1 use V_eta<=1+exp(-eta), and for Delta=0 use V_eta=1.

With M=max(||q||,||p||), take

    C0 = 8 A_T ||G_a||,
    B_T = 8 (|R|+|lambda|) Cmix M^4 V_eta^2.

These constants give the response bound in section 1. They need not be
useful at short separation: bounds above the trivial observable/trace-norm
limit are vacuous there. All numerical evaluations are ordinary floating
point, not interval-certified inequalities.

## 4. Proof: influence and covariance

For an observable A define its site oscillation

    delta_i(A) = ||A - E_i^Haar A||,

where E_i^Haar replaces factor i by its normalized trace. For a small pair
gate generated by h_ij, J_ij=||h_ij||, the oscillations obey

    delta_i(U^dagger A U)
      <= delta_i(A) + 4 dt J_ij [delta_i(A)+delta_j(A)] + O(dt^2).

To see this, subtract E_i^Haar E_j^Haar A, which commutes with the gate;
the remaining norm is at most delta_i(A)+delta_j(A). The commutator bound
contributes 2 J_ij and ||Id-E_i^Haar||<=2. Oscillations outside the pair
are unchanged. Onsite unitaries preserve every oscillation exactly.

Trotterization gives a nonnegative influence matrix mathcal M with

    B_ij = 4 J_ij  (i != j),   B_ii = 4 sum_(j!=i) J_ij,
    delta(evolved A) <= mathcal M delta(A).

For the weighted matrix norm ||F||_mu=sup_i sum_j |F_ij| exp(mu d(i,j)),
the triangle inequality makes this norm submultiplicative. Both mathcal M
and its transpose are bounded by exp(8 integral j_mu), because each
instantaneous B is symmetric. Time ordering does NOT require mathcal M
itself to be symmetric; reversing the factors proves the transpose bound.
The diagonal entries of mathcal M are at least 1.

For any product state omega, its site conditional expectations give a
martingale decomposition and the covariance inequality

    |cov_omega(A,B)|
      <= sum_k ||(Id-E_k^omega)A|| ||(Id-E_k^omega)B||
      <= 4 sum_k delta_k(A) delta_k(B).

In detail, telescope by successively averaging sites in product order.
Different martingale increments have zero product expectation, and each
increment is a contraction of (Id-E_k^omega)A. The second inequality uses
(Id-E_k^omega)E_k^Haar A=0 and ||Id-E_k^omega||<=2. It does not replace a
nontracial state expectation by a trace expectation.

Global parity is preserved, so <q_i>=<p_i>=0 along every source branch.
For the influence matrix of preparation plus evolution, this yields

    |Q_ij| <= 4 ||q||^2 (mathcal M^T mathcal M)_ij,
    |P_ij| <= 4 ||p||^2 (mathcal M^T mathcal M)_ij.

More generally, for an odd one-site u_k=q_k or p_k and arbitrary B_Y,

    |cov(u_k,B_Y)|
      <= 8 ||u_k|| ||B_Y|| sum_(l in Y) (mathcal M^T mathcal M)_kl
      <= 8 ||u_k|| ||B_Y|| A_T^2 exp[-mu d(k,Y)].

There is no |Y| factor in this last step: use the weighted ROW SUM of
mathcal M^T mathcal M, not an entrywise estimate followed by counting Y.
This matters because the later truncation region can be large.

## 5. Proof: self-consistent background bound

The pair part of h, using unordered pairs, is

    h_ij = -2 R [P_ij q_i q_j + Q_ij p_i p_j],  i<j.

Define

    j_mu(t) = sup_i sum_(j!=i) exp(mu d(i,j)) ||h_ij(t)||,
    S(t) = alpha_mu + integral_0^t j_mu(s) ds.

The influence norms are at most exp(8 S). Removing the diagonal, which is
at least 1, from the nonnegative overlap matrix gives

    j_mu(t) <= K [exp(16 S(t))-1].

Set y=1-exp(-16 S). Then y'<=16 K y and hence y(t)<=y0 exp(16 K t).
Consequently, throughout the theorem window,

    j_mu(t) <= K y(t)_comparison/[1-y(t)_comparison],
    ||mathcal M||_mu, ||mathcal M^T||_mu <= A_T.

The same A_T bounds a frozen propagator segment between any s and t in
the window. Here "frozen" means the time-dependent coefficients along
one exact Hartree trajectory, not constant coefficients or neglected
feedback. All source angles have the same bounds, since their extra
initial gate is onsite. No L-dependent total Hamiltonian norm was used.

Background locality alone would be insufficient: a nonlinear onsite
generator can depend instantly on a distant site's state. The density
counterperturbation in the parent note gives exactly that failure. We
therefore still have to control the derivative of h with respect to state.

## 6. Proof: the mixed response kernel

Let tau_(t,s) O_X be an even observable evolved backward along a fixed
branch, with |X|<=2. For u=q or p we need the expectation, not merely the
operator norm, of

    [u_k u_l, tau_(t,s) O_X].

Fix D=d(k,X)>0 and truncate the evolved observable to the graph ball
Y=X_(D/2) by Haar-averaging all outside factors. Call the result O'. The
oscillation tail and its weighted sum give

    ||tau O_X - O'|| <= 2 |X| A_T ||O_X|| exp(-mu D/2).

The operator O' remains even and its norm does not exceed ||O_X||. Site k
is outside Y. If l is also outside, [u_k u_l,O']=0. If l lies inside,

    [u_k u_l,O'] = u_k [u_l,O'].

The second factor is odd and supported on Y, while <u_k>=0. The covariance
bound therefore applies with ||[u_l,O']||<=2 M ||O_X|| and
d(k,Y)>=D/2. Including the truncation error gives

    |<[u_k u_l,tau O_X]>|
      <= (8 A_T+16 A_T^2) M^2 ||O_X|| exp(-mu D/2).

For D=0 the trivial commutator bound suffices. Repeat the argument with
l as the distant endpoint, then take the geometric mean of the two upper
bounds. The resulting kernel bound is

    |<[u_k u_l,tau O_X]>|
      <= Cmix M^2 ||O_X||
         exp[-kappa (d(k,X)+d(l,X))],   kappa=mu/4.

Diagonal k=l terms also satisfy the argument: either the site is outside
the truncation, or the trivial bound applies. No pair is omitted.

## 7. Proof: nonlinear response closure

Differentiate the exact flow with respect to source angle. Write partial
theta as delta. Duhamel's formula for the variational equation gives

    delta<O_X>_t = Tr[delta rho(0) tau_(t,0)O_X]
                + integral_0^t <i[delta h(s),tau_(t,s)O_X]>_s ds,
    delta h = -R sum_kl [delta Q_kl p_k p_l + delta P_kl q_k q_l]
              +2 lambda sum_k delta Q_kk q_k^2.

The sum here is over ORDERED pairs. The initial tangent is
delta rho(0)=i[G_a,rho(0)], so the homogeneous term is a usual commutator
with the onsite source. Influence bounds give

    |Tr[delta rho(0) tau O_X]|
      <= C0 ||O_X|| exp[-mu d(a,X)].

Define a weighted tangent norm on pairs, including diagonals:

    F_beta(t) = sup_ij exp[beta d(a,{i,j})]
                max(|delta Q_ij|,|delta P_ij|)/M^2.

For Y={k,l}, the metric triangle inequality implies

    d(a,X)-d(a,Y) <= max(d(k,X),d(l,X)).

Thus multiplying the mixed kernel by the tangent weights leaves a
summable envelope exp[-eta(d(k,X)+d(l,X))]. Its ordered-pair sum is at
most (|X| V_eta)^2 <= 4 V_eta^2. Bounding the two pair terms and the local
lambda term conservatively then gives

    F_beta(t) <= C0 + B_T integral_0^t F_beta(s) ds
              <= C0 exp(B_T t).

There is no site-count factor in this closure. Substituting the result
back into the same variational equation for a one-site even receiver
gives the bound of section 1 after integration from source angle 0 to
theta. The constants are uniform on that interpolation.

Every branch is globally parity-even, so its one-site marginal commutes
with local parity. Odd receiver expectations vanish. For any Hermitian
receiver, its parity-even projection has no larger norm and the same
expectation difference. Norm duality therefore upgrades the result to
the one-site trace-norm bound stated above. This is an actual nonlinear
response statement, not a mutual-information proxy or a frozen-Hamiltonian
commutator misidentified as a physical response.

## 8. Relation to rigidity and to earlier work

The weak tree circuit preserves the earlier parity/cut proof: removing a
path-edge gate factorizes autonomous components, and parity on one side
flips only that gate angle. Analyticity again supplies the squared factor
of every path bond, at fixed L and cutoff. The present exponential bound
is a DIFFERENT estimate. It does not bound the quotient of those squared
factors uniformly in L, distance, or cutoff.

For a D-layer weak circuit choose mu=log(c/|epsilon|). Its alpha_mu is
bounded by D ||q|| ||p|| c. For example beta=mu/8 leaves eta=mu/8; at
sufficiently weak epsilon the degree-volume condition holds. A fixed
choice of c and T inside the window then gives a size-uniform envelope
roughly (|epsilon|/c)^(distance/8), with uniformly bounded constants when
eta stays above the graph-growth threshold by a fixed margin. This is
weaker in bond order than the fixed-size squared-path rule, but it controls
the previously uncontrolled growth with system size.

The correlation-dependent hopping and locality of selected initial states
are already the subject of [Lee, 1811.07241](https://arxiv.org/html/1811.07241),
sections II-IV. Connected-path propagation and loss of local structure
are discussed in [Ji and Hung, 2112.07541](https://arxiv.org/html/2112.07541),
including Appendix A. Neither is being credited to this calculation.

The link from local propagation to correlation growth is established
Lieb-Robinson methodology; see
[Bravyi, Hastings and Verstraete, quant-ph/0603121](https://arxiv.org/abs/quant-ph/0603121).
The candidate extension here is the bootstrap of the nonlinear couplings
AND their source variation for this regulated non-Gaussian model. Whether
an equivalent result exists elsewhere is not settled by a bounded search.

Two further nearby precedents were checked:
[Bru and de Siqueira Pedra, 2103.06731](https://arxiv.org/pdf/2103.06731),
Appendices A.1.2 and A.3, formulate self-consistent dynamics with a supplied
short-range interaction class; and
[Arbunich et al., 2302.10519](https://arxiv.org/pdf/2302.10519), Theorem 1.1,
bound nonlinear Hartree propagation in a supplied continuum space. These
are precedents for nonlinear propagation estimates, not proofs of the
present covariance-generated graph-response bound. The bounded audit did
not locate this exact result; it does not establish priority.

## 9. Limits and next decision

A deliberately small-regulator example shows that the inequality need not
be completely vacuous. With d=3, R=lambda=1, a two-layer chain preparation,
|epsilon|=1e-8, mu=12, beta=1.5, theta=.3, and T=.001:

    alpha_mu = .0048826437,
    yT = .1336826461,
    T_comparison_limit = .0044935531,
    one-site trace-distance bound at graph distance 4: .0268241,
    one-site trace-distance bound at graph distance 8: 6.64903e-5.

These are evaluations of the analytic upper bound, NOT measured responses
or simulations of a large chain. Their constants apply to any chain size
with the same preparation budget. At distance 1 the bound is vacuous.
The extremely weak preparation and short interval make this an existence
example, not evidence of a physically useful persistent local regime.
The numerical helper saves the full parameter set and unrounded values.

- Fixed onsite cutoff: ||q|| and ||p|| grow with oscillator dimension, so
  the time window and response constants are NOT regulator-uniform.
- Hartree only: native finite-N convergence was justified at fixed L;
  a joint N,L limit and fluctuation signalling remain uncontrolled here.
- Changed initial preparation: no claim for the earlier imaginary-time
  filter without a separate, uniform initial-state locality estimate.
- Locality is supplied in initial correlations. No generic large-system
  concentration or dynamical selection of this sector has been shown.
- Arbitrary state-independent even onsite terms are permitted, but the
  correlation-controlled pair coupling is essential. The same-symmetry
  density counterperturbation is excluded, for a demonstrated reason.
- Constants can make a certificate practically weak; the proof does not
  certify the earlier t=.3, d=10, epsilon=.08 numerical regime.
- No gravity, Planck scale, classical record formation, or universal
  public/private transition follows from this result.

The next useful gate is an energy/moment-controlled replacement for the
cutoff-dependent estimates, or a demonstrated obstruction to it. A joint
native finite-N estimate is a separate gate, not a consequence of this
Hartree theorem. More small-chain bond-exponent fits would not address
either issue. The original common-emergence goal remains ACTIVE/UNMET.

## Reproduce

    python relative_locality_uniform_bound.py --output relative_locality_uniform_bound_results.json
    python -m unittest test_relative_locality_uniform_bound

The helper evaluates conservative analytic bounds and implements the new
unitary preparation separately. Tests check algebra, domain restrictions,
and finite-system consistency; numerical tests are not proofs of uniformity.

Verification: 11 new focused tests pass. Combined uniform-bound, rigidity,
moving-source, fluctuation, and native-parity regression: 54 tests pass in
13.601 s. The broad repository suite was not rerun. No command session
remains active. The saved JSON includes the nonvacuous example and the
failure of the conservative comparison domain at the earlier parameters.
