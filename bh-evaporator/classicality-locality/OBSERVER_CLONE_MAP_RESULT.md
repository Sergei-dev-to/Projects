# Observer cloning: an encoding resource, not a derived common transition

Date: 2026-09-07. Gate closed for an additional-copy mechanism.
No claim of a new no-go theorem or of the nonexistence of emergent gravity.

## Direct prior art

[Harlow, Usatyuk and Zhao,2501.02359v2](https://arxiv.org/html/2501.02359v2)
already use a pointer-basis copy, including an observer/environment/clone
GHZ construction (Figure13). Sections3,4.1,4.3,4.4 and AppendicesC,D were
read. Classicality motivates a modified inner-product prescription; the
paper does not derive the record-production interaction. Its JT model
includes mass-dependent dilaton backreaction, so it is not accurate to
dismiss all its geometry as an inert background.

[Antonini et al.,2507.10649v2](https://arxiv.org/html/2507.10649v2),
Sections2.3-2.5 and3.1, distinguishes an external encoding from the
existence of a semiclassical closed universe. Its shell geometry and gas
entropy are independently specified resources.

[Akers et al.,2503.09681v1](https://arxiv.org/html/2503.09681)
already compares different observer prescriptions. Sections1-2.2 use
locality to modify an encoding; they do not derive locality from records.
Do not claim a new observer/environment boundary merely by drawing one.

## Exact finite-dimensional contraction

Here is our explicit bookkeeping of ideal additional copies, not a new
model of gravity. Let M be the input, Q its reference, B the internal
observer/environment/fixed ancillary input, and C_1,...,C_R retained copies.
Take normalized orthogonal states b_a in B, probabilities p_a, and prepare

    |omega_R> = sum_a sqrt(p_a) |b_a>_B |a>_C1 ... |a>_CR.

For example b_a=|a>_Ob|e_a>_E|f> with normalized e_a; orthogonality is
provided by Ob even if the e_a overlap. Pointer copying extends to a
unitary with blank ancillary inputs; it is not arbitrary quantum cloning.

Retain the original orthogonal O and its projection. Define row maps

    v_a |i> = <0| O (|i>_M |b_a>_B),
    K_R = sum_a sqrt(p_a) |a>^(tensor R) v_a,
    Vhat_R = sqrt(d) K_R,

where d is O's full input/output dimension. For any R>=1,

    K_R^dagger K_R = sum_a p_a v_a^dagger v_a.

This is exactly independent of R. The encoded inner products, singular
values, and rank therefore do not grow with the number of ideal copies.
The same statement holds for arbitrary coherent input/reference state
|chi>_MQ. If the projection were implemented as an experiment, its actual
success probability would be

    P_success = <chi|(K_R^dagger K_R tensor I_Q)|chi>,
    |out> = (K_R tensor I_Q)|chi> / sqrt(P_success).

It vanishes on unsuccessful input support. The scaled Vhat_R is an encoding,
not a deterministic channel: P_success=||Vhat_R chi||^2/d. Averaging O gives
E P_success=1/d, not success probability one. This operational completion
does not assert that the gravitational projection is a laboratory event.

Before projection the union of the retained copies has nonzero eigenvalues
p_a. Its Renyi entropy is independent of R, even though each fragment has
the same classical label entropy. Adding those marginal entropies would
double-count a shared label.

After projection, tracing out any one perfect copy removes cross terms
between distinct a. Every nonempty proper subset F of the copies has the
unnormalized map

    rho_M -> sum_a p_a (v_a rho_M v_a^dagger) |a>_F<a|.

This map is measure-and-prepare and cannot retain entanglement with Q.
The union need not have that restriction. These are ordinary copying and
quantum-information facts, not an original horizon mechanism.

## What actually responds in JT

Write s=sqrt(E*)>0. The antipodal saddle equation in source Eq98 is

    F(s)=beta*s+atan(2s/Delta_M)+atan(2s/Delta_Ob)-pi=0.

For positive parameters F is strictly increasing, starts at -pi and tends
to infinity. There is one positive root. Implicit differentiation gives

    F_s = beta + 2*Delta_M/(Delta_M^2+4*s^2)
               + 2*Delta_Ob/(Delta_Ob^2+4*s^2),
    ds/dDelta_Ob = [2*s/(Delta_Ob^2+4*s^2)]/F_s > 0.

Thus observer mass really does affect the saddle and the dilaton area.
But at fixed beta, masses and flavor-blind source couplings, neither p_a
nor R occurs in this equation. Changing p_a can change which entropy
bottleneck dominates without changing this background saddle; adding ideal
copies changes neither the union spectrum nor the saddle. A physical
mass/entropy/record-production relation has not been derived here.

This comparison does NOT exclude geometry from quantum information, or
confuse absence of traversability with absence of geometry. It excludes
counting extra ideal pointer copies as newly generated gravitational
capacity in this particular prescription.

## Decision

Do not run a random-isometry sweep to rediscover these identities.
The more directly relevant new lead is2602.13387v3, which proposes partial
observability as a mechanism for semiclassical predictability. Its coarse
conditioning must first be audited; see OBSERVATIONAL_CONDITIONING_RESULT.md.
The original common-unitary-origin goal remains active and unmet.
