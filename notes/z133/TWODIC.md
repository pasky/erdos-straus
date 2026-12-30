# TWODIC — local matching by moving one puncture

## §0

Result: At one prescribed prime, a geometric marked curve at 2, the signs and every valuation-zero test of the proposed pro-2 criterion can all be met by a global outer action through class four, **also at the numerator-eight failures**; on the hard primes and both controls the completed difference classes can even come from full local sections prime by prime.  Label: PROVED rel. the classical inputs below; interpretation for the GLN route: Assessment.

Scope: All odd primes p > k, k = 4 or 8 (§§1–4); §5 adds a local condition for k=4, p≡1 mod 8 and for `8/131, 8/241`, on the Kummer data only. Finite ramification set depending on the construction, not bounded in terms of the proposed `4p^8` cutoff. Actual pro-2 nilpotent quotients (no exponent cutoff), not yet an action on the free pro-2 group. No pointwise ES or restricted-family positivity claimed.

Review: none.

Triage: BARRIER-SCOPED (low quotients of the proposed lifting test).

STATUS delta: none.

Inputs: Dirichlet's theorem in progressions; Kummer theory, local Tate and Poitou–Tate duality (finite modules, modified at the real place), Chebotarev, finiteness of finitely ramified extensions of bounded degree; characteristic-zero étale π₁ comparison and its arithmetic exact sequence, prime-to-residue-characteristic good reduction of a smooth marked projective line with disjoint sections, elementary free pro-2 group facts. For the arithmetic duality conventions compare [z110 SECTION §3](../z110/SECTION.md), and Neukirch–Schmidt–Wingberg, *Cohomology of Number Fields*, global duality. No GLN result used in the construction. Internal comparison only, no priority claim.

**Interface.** Write `w=k/p`. Use finite labels `0,1,w,r,s,R=1+r,S=1+s` and `∞`, and take `t=(r,s−r,w−s)`. Class at ∞ below means the real place when referring to signs, the eighth label when referring to marks. We supply the following at the **same p**, with no averaging:

* A rational seed, used as the geometric curve at 2. All nonzero finite differences have dyadic valuations in `[-1,3]`, each `v₂(t_i)≤0`. Two actual integer denominators x and y; the third rational denominator has **one** numerator defect `Q^E` in its reciprocal (`E=32` through §3, 512 in §4, **8192** in §5).
* A continuous outer action of `G_{ℚ,Σ}(2)` on `F₇/Γ₅F₇` with the eight peripheral generators sent to conjugates of their cyclotomic powers. Here Γ is the closed lower central series and Σ some fixed finite set for this action. At 2 the action agrees with the marked geometric one. At infinity all signs are the seed signs. The difference Kummer classes satisfy `K(w)=κ(k/p)`, `K(1−w)=κ(1−k/p)`, `K(R−r)=K(S−s)=0`. For each q and i, **either** `v_q(t_i)=0` **or** `v_q(1−t_i)−v_q(t_i)=0` in ℤ₂. Here `v_q` of a difference means the inertia valuation of its Kummer class, not an assertion that the class comes from a rational number.
* The new step is §2: exact interpolation of the displacement **and its nonabelian local matching at 2** by a single cocycle in a filtered Tate lattice, followed in §4 by the nonlinear odd-weight lift. This avoids paying the tied divisor only at low weight. The arbitrary finite auxiliary set is chosen **after** the seed and lattice; there is no passage to varying-Σ limits. No descent minimality, incoming debt state, or claims on the number of winners. A direct decoder for honest solutions remains `k/p = 1/x + 1/y + 1/z` from the three differences **only if** they are rational with the indicated global classes and signs. At a fixed first slot x, obtaining both remaining integers still requires `(dy−px)(dz−px)=(px)²` with positive factors `≡−px mod d`, `d=kx−p`.

|Screen|Outcome|
|---|---|
|F1 odd squares|The auxiliary g of §1 needs a negative unit symbol of p at g; `g≡−1 mod k` makes k a square there. The launch fails at odd squares. This is not a no-solution statement on the full square-denominator surface.|
|F2 C-even / numerator 8|Same construction with k=8 at **131, 241**; thus low-weight matching cannot be a numerator-uniform decoder. No C-even ★ result.|
|F3 composites|Only primes are needed; e.g. 4545 can also be used in §1 (impose the sign at 5 or 101 via reciprocity, avoiding 3). No Type II conclusion there.|
|F4 restricted zeros|Includes 409, 2521, 3361, and prime near-squares whenever `p>k`. Neither ★, Type A nor a split slice is assumed or inferred.|

**Why these screens.** The relevant full hypothesis is `IsGeometricWithCusps` in the [pinned GLN specification](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L36425-L36448), with `ProPLawWithCuspsAtEveryPrime` at 37205–07, 37713 ([provenance](../z132/GLN.md)). This needs an entire pro-2 geometric kernel. The present nilpotent action does **not** meet that requirement. Unlike [z77 bounded étale-Brauer repairs](../z77/DISPROOF_KUMMER.md) and [z78 WILD_ES §2](../z78/WILD_ES.md), §2 keeps all dyadic precisions at once, but with completed valuations and only 2-adic geometry, **not** positive outer-integral adeles with an actual integral point at every finite place. Cf. [z75 DISPROOF_OBSTRUCT §3](../z75/DISPROOF_OBSTRUCT.md): demanding honest nonnegative integer valuations on the denominator classes, finite support and local matching at 2 with signs would already reconstruct a positive integer solution, by injectivity of `ℚ₂× → (ℚ₂×)^∧₂`. No conclusion from a finite-menu, a genus average, first moments, or the parity of the launch alone (`FRONTIER.md` §§3–4).

## 1. A seed with controlled dyadic separation

Fix `k=4,8`, `p>k` prime, `E=32`. Choose a prime g with `g=kh−1`, `h=2h′` and `h′(p−k)≡1 mod 4`, such that `(p/g)=−1`. This is a reduced class at 2 together with a choice modulo p by reciprocity and Dirichlet. Thus `g≡3 mod 4`, `(k/g)=1` (for k=8, `g≡7 mod 8`), and `−p/k` is a square modulo g. Since `(E,g−1)=2`, choose a prime `Q≡3 mod 8`, `Q∤ph`, with `kQ^E≡−p mod g`, again by Dirichlet. This is the shot of [POWER_LADDER_ES §2.2](../../POWER_LADDER_ES.md) with extra 2-adic control. Put

    x=(ph+Q^E)/g,     y=ph,     r=1/x,     s=r+1/y,
    t₃=w−s=Q^E/(xy),     R=1+r,     S=1+s.

Indeed `gx=ph+Q^E` and `kxy/p=(g+1)x`; x is a positive integer and `Q∤xy`. The marks are distinct since `0<r<s<w<1<R<S`. The first two differences have positive integral reciprocals, `v_Q(t₃)=E` and `v_Q(S−w)=v_Q(1−t₃)=0`. All other primes pass the ordinary denominator test. At 2, x is odd, `v₂(y)=1`. We have `v₂(x+1)=1` from `g(x+1)=(p+k)h+Q^E−1`, and `v₂(x−1)=2` from `g(x−1)=(p−k)h+Q^E+1`. Hence s and S have valuation −1, R has valuation 1 and `r−1` has valuation 2. Differences involving s or S and a 2-integral mark have valuation −1, and `S−s=R−r=1`. This proves the claimed separation.

**Which correction?** Keep every difference class except `b=K(S−w)`. Add a class z to b with `v_Q(z)=E`, trivial at 2 and at the real place, unramified at every other old odd prime. New primes A are harmless in this projection: `v_A(t₃)=0` already. Now at Q both formal `v_Q(t₃)` and `v_Q(1−t₃)` equal E. This is allowed by the zero test but impossible on actual Q-adic numbers with that additive relation. Thus **this seed cannot lift to a rational marked line**. It is a stress test of the proposed tower, not a population of candidate rational lifts. Changing just one edge keeps the necessary correction linear in §3.

## 2. Relative interpolation with auxiliary primes

Write `G_B` for the **full** Galois group of ℚ unramified outside B, where B contains 2, the real place and Q, and `G_v` for a local group. Always `Q≡3 mod 8`. Let T be a free finite-rank ℤ₂-lattice for `G_B` with a stable filtration, successive pieces sums of ℤ₂(j), `1≤j≤m`, in the order that weight 1 is the quotient, then weight 2, and so forth (empty pieces allowed). Define

    b_j = v₂(3^j−1),          C_m = ∑_{j=2}^m (b_{j−1}+b_j).

**Lemma.** Some finite set A of primes `a≡3 mod 8` outside B has the following property. For any `u∈H¹(G_Q,T)` (here the subscript Q denotes the *local* prime), the tuple `2^{C_m}u` at Q and zero at `B∖{Q}` is the restriction of one class in `H¹(G_{B∪A},T)`. This is a simultaneous integral, not just ℚ₂-linear, assertion, and A need not depend on u.

**Proof.** Let `D=Hom(T,μ_{2^∞})` with its discrete topology. It has a filtration beginning with a trivial divisible subgroup `D₀` dual to weight 1 and followed, in order, by sums of `(ℚ₂/ℤ₂)(1−j)` for `2≤j≤m`. Write `D⁻=D/D₀`. For finite A, the image of the global restriction to B is the annihilator, under the sum of local Tate pairings, of restrictions of

    L_A = {c∈H¹(G_B,D) : c|G_a=0 for every a∈A}.

Indeed take finite-module Poitou–Tate for `T/2^n` and `D[2^n]` on `B∪A`, then the inverse limit on the compact side and direct limit on the discrete side. The degree-one groups on the compact side are inverse limits, by finiteness in degrees 0,1; equivalently, compatible solutions exist by compactness if the finite systems are solvable. Local duality uses Tate modification at infinity (ordinary H¹ there). Projecting the compact image to B means testing characters zero at A. A class trivial at a is unramified there, so descends from `G_{B∪A}` to `G_B` if trivial at all a in A: D is unramified there and its cocycle vanishes on the normal closure of those inertias.

`H¹(G_B,D)` is an Artinian 2-primary group. Its 2-torsion is finite by the exact sequence for multiplication by 2 and finiteness of `H¹(G_B,D[2])`; a 2-primary group with finite socle embeds in finitely many copies of `ℚ₂/ℤ₂` (extend an embedding of the socle by injectivity; a nonzero kernel would meet the socle). Hence we can take A finite attaining the intersection of **all** the `L_{ {a} }` at `a≡3 mod 8` outside B. The argument does not take a limit of classes with varying ramification.

Represent such a c by a continuous cocycle, still denoted c. For every `f∈G_B` with `χ₂(f)≡3 mod 8`,

    c(f) ∈ (f−1)D.                                             (1)

For arithmetic Frobenii this follows from local triviality, also for conjugates. By Chebotarev they are dense in this clopen set. To see the required **closedness**, the cocycle has bounded exponent image, say `2^N`, by compactness. On the j-th piece after `D₀`, `f−1` acts by a scalar of valuation `b_{j−1}` by the 2-adic lifting-the-exponent formula. Thus its kernel on `D⁻` is killed by `2^B′`, `B′=∑_{j=2}^m b_{j−1}`, by successive projection. If (1) holds, any preimage maps to `D⁻[2^{N+B′}]`; it can be adjusted by a member of the divisible, trivial `D₀` to belong to the **finite** `D[2^{N+B′}]`. The condition is a finite union of closed conditions. This proves (1).

At Q the projection of the local class to `H¹(G_Q,D⁻)` is killed by `2^{B″}`, `B″=∑_{j=2}^m b_j`. Indeed on `(ℚ₂/ℤ₂)(1−j)` the unramified H¹ is zero since Frobenius minus one is onto. Inertia H¹ invariants are killed by `Q^j−1` (tame pro-2 inertia is `ℤ₂(1)`; wild pro-Q does not contribute), of valuation `b_j`. Apply the long exact sequences through the filtration. Thus after multiplication by `2^{B″}` and subtraction of a local coboundary the cocycle takes values in `D₀`, hence is a homomorphism. It still satisfies (1) for the corresponding local elements. On a Frobenius F and every `Fτ` with τ in local inertia its values lie in `D₀ ∩ (Fτ−1)D` (use τ=1 for F), killed by `2^{B′}` by the kernel estimate on `D⁻`. These elements generate a dense subgroup. So `2^{B′+B″}c|G_Q=0`. The annihilator description gives exactly the assertion. ∎

**Calibration.** For `m=2` we get `C₂=1+3=4`. If `T→ℤ₂(1)` has kernel a sum of ℤ₂(2), `2κ(Q)` lifts locally to T: local `H²(G_Q,ℤ₂(2))` is dual to `H⁰(G_Q,(ℚ₂/ℤ₂)(−1))`, killed by 2. The lemma therefore gives a global T-class with projected valuation 32 at Q and zero local class at every other place of B, **including 2**. A cocycle may be chosen identically zero on the fixed dyadic decomposition group by subtracting a global coboundary with the same coefficient as the local one.

## 3. Through class three of the outer action

Let `V=ℙ¹∖{0,1,∞,w,r,s,R}` and let `Π=π₁(V̄,S)^(2)` be the geometric pro-2 fundamental group, based at the rational moving mark S. It is free pro-2 of rank six. Its Galois action via S is unramified outside some finite B as in §2: include all bad marks and primes of collision, as well as 2, Q and infinity. Write `H=Π^ab`, freely generated by the six finite meridians, with cyclotomic action. Projection to the j-th coordinate is detected by the Kummer tower of `u−z_j` on V, where `u` is the coordinate of the moving point and `z_j` a deleted finite mark. In `Π/Γ₃Π` take the preimage T of the w axis in H. This is an **abelian** Galois module: commutators depend only on the two images in H, and vanish on a line. Explicitly

    0 → ∧²H → T → ℤ₂(1) → 0,

since the degree-two part of the free pro-2 lower central series is the exterior square (also immediate from commutator collection and projection to each two-generator Heisenberg quotient). In particular T is a free finite-rank lattice of the kind in the calibration.

Take the cocycle supplied there and view it as a nonabelian cocycle in `Π/Γ₃Π`. Twist the base section by this cocycle. This gives an actual global section modulo `Γ₃Π`, equal to the original at 2. In Kummer coordinates the change is z in just `S−w` and zero in the five other moving differences; all fixed differences are unchanged. Indeed pulling back the Kummer towers along the section adds the cocycle of the displacement in H to the rational fibre cocycle, with the meridians oriented by multiplication of roots. At the real place the class of the displacement is zero. This proves the tests of §1. The projection of the cocycle is allowed to have genuinely 2-adic coefficients at A. It cannot be the Kummer class of a rational number: it restricts trivially to 2, yet has nonzero valuation at Q.

Here are details on the outer action interpretation. Use the family of lines with the seven fixed punctures and an eighth puncture moving over V, with fibre at S. Its arithmetic fundamental group acts by outer monodromy of `π₁(V,S)` on the geometric pro-2 group F of the fibre. Equivalently use the exact fibre sequence for the ordered configuration of two distinct points of V over the first point. For clarity on injectivity of the fibre, over ℂ the projection is a locally trivial bundle (move one point in a small disk fixing its boundary); `π₂(V(ℂ))=0`, and the discrete π₁ extension splits since the base π₁ is free. Every characteristic finite quotient of the fibre extends to a finite semidirect-product quotient using the finite automorphism action of the base. Such quotients are cofinal by finite generation; completion therefore preserves the injection. Use comparison and the arithmetic exact sequences. The fibre is free pro-2 of rank seven, with eight peripheral classes. The geometric base acts trivially on the abelianization since the punctures are labelled; thus its outer action factors through Π (the kernel of the action on mod-2 abelianization is pro-2, by the finite 2-group Frattini criterion). Its `Γ₃Π` acts trivially on `F/Γ₄F`: automorphisms trivial modulo `Γ_{i+1}` and `Γ_{j+1}` have commutator trivial modulo `Γ_{i+j+1}`. This follows by commutator collection, since the first changes an element of `Γ_a` by an element of `Γ_{a+i}`, and likewise the second; apply to generators in either composition. The assertion descends to outer automorphisms by taking representatives. Hence the twisted section really induces the stated outer action, cyclotomic on peripheral classes, matching the fibre action at 2. It factors through `G_{B∪A}(2)` by good reduction for the base section, its unramified cocycle and the same mod-2 criterion.

The Kummer coordinates used here are also visible already on the class-two outer quotient. Choose paths to the finite tangential cusps and a tangential base at infinity with coordinate `1/T₀` on the fibre (affine coordinate `T₀`) and unit tangent. For an automorphism carrying `c_i` to `h_i c_i^χ h_i^{-1}`, the j-coordinate of `h_i` in the free abelianization for `i≠j` is determined modulo class two: ambiguity centralizes `c_i^χ` and thus projects into the i-line by the exterior-square calculation. An inner change adds the same vector to all conjugators. Subtract the j-coordinate for `h_l`, `l≠i,j`. The result, up to path coboundary and with the conjugator convention of transport from the base, is the Kummer cocycle of `(z_i−z_j)/(z_l−z_j)`: in the cover `Y^{2^n}=T₀−z_j` the lift at i is a choice of root of `z_i−z_j`, and likewise at l, so the common base lift cancels. This argument works over the moving base as well, since these differences are units there and the tangent sections are labelled. The paths in this description may be taken to give the standard free basis at the reference fibre. Taking `j=0,l=1` first and then `l=0` for other j recovers the normalized differences. Thus this is not a tuple of formal symbols detached from the action.

In particular the first nonabelian dyadic matching for point-pushing is not obtained by merely making a global cup vanish and allowing an arbitrary local primitive. The cocycle in T **itself** vanishes at 2. In terms of the extension this kills the corresponding relative cup obstruction, with the local primitive fixed. For example its projection z satisfies `∑q v_q(z) log₂ q = 0` (sum over the finite odd support, `log₂` the 2-adic logarithm killing signs), but that linear equation alone would not have effected the lift.

## 4. A nonlinear lift: through class four of the outer action

**Odd twists.** For `j≥3` odd let `L=ℤ₂(j)` and `B₀={2,∞}`. We use

    H¹(G_{B₀},L) → H¹(G₂,L)   surjective,
    H²(G_U,L) → ⊕_{v∈U} H²(G_v,L)   injective for any finite U ⊇ B₀.     (2)

In the first line the target is local at 2. To prove injectivity in the second line, Poitou–Tate duality as above identifies the kernel dual with the everywhere-on-U locally trivial subgroup of `H¹(G_U,(ℚ₂/ℤ₂)(1−j))`. Such a class factors through `G_{B₀}` because the twist is unramified at odd primes. The local map from this group at 2 is injective: the image of the local absolute group already surjects onto the maximal pro-2 quotient of `G_{B₀}`. Indeed it does so on its Frattini quotient by the independence of the squareclasses `−1,2` in `ℚ₂×` and global Kummer theory, and the pro-2 Frattini criterion applies. All these cocycles factor through that quotient **before** Frattini reduction, since the finite-image cocycle paired with the cyclotomic action lands in a pro-2 semidirect product. Thus triviality at 2 suffices here.

For surjectivity in the first line, `H²(G_{B₀},𝔽₂)` injects into real `H²` by Poitou–Tate (dual H¹ local kernel zero by the same squareclasses; the sum of local invariants at 2 and infinity is zero). The reduction of `H²(G_{B₀},L)` is therefore zero since `H²(G_ℝ,L)=0` for odd j. Multiplication by 2 is surjective there, hence this compact pro-2 group is zero. Consequently `H¹(G_{B₀},L)` surjects onto `H¹(G_{B₀},𝔽₂)`. Locally `H¹(G₂,L)/2` has dimension two: `H¹(G₂,𝔽₂)` has dimension three by local Kummer and `H²(G₂,L)[2]` dimension one by local duality (`H⁰(G₂,(ℚ₂/ℤ₂)(1−j))` is finite cyclic of even order). The two independent global classes thus fill the local image modulo 2. Compactness or Nakayama gives the assertion. This proof uses neither a conjectural regulator nor any uniformity in U.

**Application, j=3.** Start §1 afresh with `E=512`, unchanged congruence choices and dyadic separation. Run §2 and the T construction of §3 on **this** seed to give a cocycle `y₀` with w-coordinate of valuation 32 at Q. Take `y=16 y₀`, giving exactly the required 512. We lift this cocycle to `Π/Γ₄Π`. The kernel over `Π/Γ₃Π` is the central `L₃=Γ₃Π/Γ₄Π`, a sum of ℤ₂(3) by freeness and commutator collection. The preimage of T has nilpotency class at most two because T is abelian. Choose a continuous set lift `a(g)` of `y₀(g)`, identity when the latter is zero (e.g. lift ordered powers of a basis). Use `a(g)^16` to lift `y(g)`. Its defect

    a(g)^16 · (g a(h))^16 · a(gh)^(−16)

lies in `8L₃`. Indeed the class-two power formula gives the sixteenth power of the original defect times a commutator to power `±binom(16,2)=±120`, and both elements powered are in `L₃`. This gives divisibility by 8 **in cohomology**, since division of the defect 2-cocycle by 8 is a continuous 2-cocycle by torsion-freeness.

On `U=B∪A` the obstruction is locally zero. At Q and every a in A, `H²(G_v,L₃)` is killed by 8 by `v₂(v²−1)=3` and local duality. At every other place of U the original T-class is zero, so a local lift exists as a coboundary. The second line of (2) gives a global cocycle lift. Since y is identically zero at 2, the lifted restriction there is an `L₃` cocycle; subtract a global `L₃` cocycle with this restriction class by the first line of (2), and then a coboundary so the restriction is exactly zero. The new section still passes all the Kummer and sign tests and really agrees at 2. By the commutator argument of §3 the point-pushing outer action now descends to `F/Γ₅F`, as claimed. This step includes the new noncommuting brackets with two occurrences of the displaced puncture; a metabelian truncation retaining only one such occurrence would not give the result.

**Where the argument changes.** At the next central layer, weight four, dyadic matching expects a rank-one local constraint per Lie coordinate: the mod-2 proof of surjectivity in (2) used odd weight essentially. Even before questions of varying support, multiplying the displacement by a large 2-power does not kill a nonzero ℚ₂-valued obstruction. The bad valuation pair at Q from §1 is still present. No full lift or GLN hypothesis follows.

## 5. Even the local tangential **Kummer** constraints can be met

For this section assume `k=4, p≡1 mod 8`, or `(k,p)=(8,131),(8,241)`. The unmodified §1 choice need not comply with the stronger cusp tests from odd-prime covers. We now arrange, **simultaneously** with §4, that the Kummer data of our action at every place agree with those of some **full local section** for the moving mark. They are the seed's on `B∖{Q}`. For Q and A we use tangential sections; outside `B∪A` we use unramified sections. We do not assert that the higher local restrictions of our global nilpotent section agree with those particular full sections. In particular this does not assert local extendibility of the entire class-four action.

### 5.1. Congruences and split sensors

In §1 take `E=8192`. For `z=0,1,r,R,s` put `h_z=(S−z)/(w−z)`. We require

    (i)  h_z square at Q for z≠s;   (g/Q)=−1;
    (ii) H=ℚ(√h_z : z=0,1,r,R,s) disjoint from ℚ(μ_{2^∞});
    (iii) every sensor a in A split in H, a≡3 mod 8.

Here (i) is **not** splitting in H: `h_s=xy/Q^E`, with `xy≡(ph)²/g mod Q`, so `h_s` is a nonsquare at Q. It would be wrong to assume that Frobenius at Q is a limit of the chosen sensor Frobenii.

To arrange (i),(ii), first use that the odd factors of `p+k` and `p−k` are independent modulo squares: the two numbers are coprime odd nonsquares (for k=4 they are `5 mod 8`; for k=8 the pairs are `139,123` and `249,233`). Choose two distinct odd primes outside `2p(p²−k²)`, one to divide `ph+1` exactly once and the other `ph−1` exactly once. Impose these by CRT on `g=kh−1` modulo their squares (the required classes of g are nonzero). Choose g by Dirichlet as in §1, larger than `p+k`; it divides neither `ph±1` as `kh≡1 mod g`. Now the four rational numbers

    h₀=(p+k)/k,    h₁=k/(k−p),    ph+1,    1−ph

have independent odd squareclasses, avoiding g. By quadratic reciprocity prescribe Q≡3 mod 8 in a reduced progression making them all squares modulo Q. Indeed, once Q mod 8 is fixed, signs at odd primes dividing the numbers are free by CRT, and the four parity vectors on those primes are independent. At g require `Q^E≡−p/k` as in §1, choosing the root with `(Q/g)=+1` (the two roots are opposite and g is 3 mod 4). This gives `(g/Q)=−1`. At Q the reductions of `h_r,h_R` are `ph+1,1/(1−ph)` because `w−s=t₃` reduces to zero. This proves (i), provided Q avoids the finitely many bad constants.

For (ii) use the exact equalities

    h_s=ph x/Q^E,    h_r=(ph+1)x/[h(kx−p)],    h_R=x/[h((k−p)x−p)].

View `x=(ph+Q^E)/g` as a polynomial in Q. Require three new distinct odd primes respectively to divide `x, kx−p, (k−p)x−p` exactly once, with each avoiding the other two values and all fixed constants and earlier moduli. This is possible: clearing g, the three polynomials have nonzero constant terms and simple, pairwise disjoint roots in characteristic zero (for the last constant use `(k−p)h−g=1−ph`). Each has roots modulo infinitely many primes by Schur's theorem on prime divisors of polynomial values, and outside finitely many primes these roots are simple, nonzero and disjoint. Prescribe a root with a nonroot lift modulo the corresponding prime square. The three resulting odd valuation rows on `h_s,h_r,h_R` have rank three and vanish on `h₀,h₁`. Hence all five are independent even modulo `⟨−1,2⟩` and squares, proving (ii) since the only quadratic subfields of the dyadic cyclotomic tower have classes `−1,2,−2`. All prescriptions on Q are simultaneous by CRT and Dirichlet. In particular the polynomial congruences impose no bounded-size or least-prime requirement.

### 5.2. Finite-index Chebotarev by polynomial interpolation

Enlarge B to include the ramification of H. In the case `m=2` of §2 we can impose (iii) at the expense of replacing `2^{C₂}=16` by **256**. Take A stabilizing the intersection over the restricted set of sensors. Equation (1) holds by exactly the same proof for elements fixing H and with `χ₂≡3 mod 8`. For any f with `χ₂(f)=λ≡3 mod 8`, not necessarily fixing H, take `f₀∈G_B` fixing H with the same cyclotomic image λ by (ii). Put `d=f f₀⁻¹` and `f_n=d^n f₀`. The even-index `f_n` fix H. On D, `(d−1)²=0`, so `d^n` is linear in n and

    c(f_n)= n c(d) + binom(n,2)(d−1)c(d) + d^n c(f₀)    (n≥0).

The D-valued expression `P_n=(f_n−λ^{-1})c(f_n)` is therefore polynomial of degree at most three in the sense of integral binomial polynomials. It vanishes for even n since `(f_n−λ^{-1})(f_n−1)=0` on D and (1) applies to these n. The identity

    16 P₁ = 5 P₀ + 15 P₂ − 5 P₄ + P₆

holds on integral binomial polynomials of degree at most three, hence also with torsion coefficients. Thus `16(f−λ^{-1})c(f)=0`. A coboundary does not change this equation. As in §2, `8c` is locally cohomologous at Q to a homomorphism valued in `D₀`. On this group `f−λ^{-1}` acts by a scalar of valuation 1. Applying the new equation to every `Fτ` as before gives the desired annihilator `8·16·2=256`. This proves the restricted interpolation **without** an assumption on Frobenius at Q in H.

### 5.3. Assembling the local conditions

Lift `2κ(Q)` locally in T, interpolate with multiplier 256, then multiply by 16 as in §4 to handle the nonlinear lift. The resulting correction has localization `8192 κ(Q)` at Q, zero at `B∖{Q}` and possibly new support on A. The §4 proof is unchanged. For all odd primes `v≡3 mod 8`, a unit is trivial in completed Kummer theory precisely when it is a square on reduction (principal units are uniquely 2-divisible and `v₂(v−1)=1`).

* At Q compare to the tangent at **s**, with value 1 for the parameter `u−s`. For `z=0,1,r,R`, the ratio `(S−z)/(s−z)` reduces to `h_z`, hence gives equal Kummer values. The difference `S−s=1` is as required. At w, `s−w=−Q^E/(xy)` and `(−xy/Q)=+1` by (i), whereas `S−w` is a unit reducing to 1. The corrected Kummer value is therefore exactly `κ_Q(s−w)`.
* At a sensor a compare to the tangent at **w**, choosing its parameter class equal to the corrected class of `S−w`. For every other finite deleted z the values agree because of (iii) and because the `h_z` are units there (all bad reduction was included in B). Arbitrary **completed** parameter classes are allowed here: start with a unit tangent and twist the tangential section by a cocycle in cusp inertia `ℤ₂(1)`; projection to the `u−w` Kummer tower gives precisely this correction. All other `u−z` are units at that cusp and unchanged. This works even for exponents outside ℤ and is not an assertion of an ordinary tangent vector with that valuation.
* Outside `B∪A` the displacement is unramified, but its local Kummer class need **not** vanish on Frobenius. The same issue would arise already in §1 if unramified and trivial were conflated. The local restriction of the global section here factors through the unramified quotient in the split arithmetic extension based at S. It lifts to a full unramified local section: choose a lift of the displacement of Frobenius to Π and take the homomorphism from `Ẑ` given by this lift paired with Frobenius (the action is unramified by good reduction), then inflate. At `B∖{Q}` the Kummer data agree with the seed.

Thus all **ramified** Kummer tests which follow from local cusp normalization are met, not by vanishing of one product `E·κ` but by actual local equality of the completed classes. The global action is still only through class four. The full local sections just exhibited need not be geometric points at odd primes. In particular, §1's ordinary Q-adic additive impossibility has not been removed.
