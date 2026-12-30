# TWODIC — local matching by moving one puncture

## §0

Result: For `k=4, p≡1 mod 8` prime or `k/p=8/131,8/241`, each prescribed finite section class `m≥2` admits a separately chosen seed and finite ramification set (no p-only bound imposed) satisfying the §0 tests through fibre class m+1; its **Kummer data** agree with those of a full local section at every place, not necessarily its higher local restrictions.

Label: PROVED rel. the classical inputs below; interpretation for the GLN route: Assessment.

Scope: For all primes `p>k`, `k=4,8`, §§1–4 give the basic tests through fibre class four. §§5–9 use the range in the Result, with extra local Kummer conditions. These are outer actions on pro-2 nilpotent quotients (no exponent cutoff), not a claim about extensions by those quotients or an action on the free pro-2 group. The first data of §§5–9 are obstructed at a later, seed-dependent depth by [TRANSFER](TRANSFER.md) §10 (`57d24bb8e`; §11 sharpening pending review), see §9.3. No pointwise ES or restricted-family positivity claimed.

§10: PROVED rel. Faltings, ineffective. Fixed support modulo 2 of the two indicated products leaves only finitely many rational seeds. With increasing precision on the target valuation tests and matching positive signs, all sufficiently late seeds are already solutions.

Review: internal cross-lab Opus (accept with fixes). Links below use the wave integration tree; review pins are given separately from the TWODIC commits they cover. No review of the final wording or a Lean proof.

* `3417508f6` §§1–3: [A](../../data/z133/xreview/REVIEW_TWODIC_OPUS.md) `7e57c6425` and [B](../../data/z133/xreview/REVIEW_TWODIC_OPUSB.md) `8824a9f96`, seed and 8-failure replays, interpolation and class-three descent; A checked the GLN hypothesis. Neither fully audited the configuration-space comparison or path signs. A §1 includes the executable replay for the seed and both failures; we refer to that code rather than duplicate it.
* `dd7d600b5` §4: [C](../../data/z133/xreview/REVIEW_TWODIC_OPUSC.md) `6e169b75e`, odd localization and nonlinear lift, seed replays at E=32,512. `be5d0ade6` §5: [D](../../data/z133/xreview/REVIEW_TWODIC_OPUSD.md) `ec96f3afc`, including E=8192 examples; identified a **gap** in (ii): the old three-marker proof used the Q-reductions of h₀,h₁ as rational identities. Corrected with exact radicands and two extra private markers in `3fbfd4026`, rechecked by E and G.
* `3fbfd4026` §§6–9: [E](../../data/z133/xreview/REVIEW_TWODIC_OPUSE.md) `963952af4`, [F](../../data/z133/xreview/REVIEW_TWODIC_OPUSF.md) `949bfe23d`, [G](../../data/z133/xreview/REVIEW_TWODIC_OPUSG.md) `ee7eef262`, tangent spanning, relative duality and Vandermonde argument, nonlinear recursion and uniformity. Exact rank replays through degree five (E) and four (F,G). Standard inputs assumed; new explicit loss accounting below not separately audited.
* `99c2011a8` §10: [H](../../data/z133/xreview/REVIEW_TWODIC_OPUSH.md) `babb4e635`, parity and quartic arguments, comparison with LIFT and TRANSFER, 8-failure replay. These reports do not certify the sibling obstruction theorems.

Triage: BARRIER-SCOPED (all fixed nilpotence classes of the proposed lifting test with unbounded old support).

STATUS delta: none.

Inputs: quadratic reciprocity, Dirichlet's theorem in progressions; Kummer theory, local Tate and Poitou–Tate duality (finite modules, modified at the real place), local/global Euler characteristics, Chebotarev (including with the multiquadratic and cyclotomic conditions), finiteness of finitely ramified extensions of bounded degree; characteristic-zero étale π₁ comparison and its arithmetic exact sequence, prime-to-residue-characteristic good reduction of a smooth marked projective line with disjoint sections, Schur's theorem on prime divisors of polynomial values, free pro-2 group facts, Hall commutator collection, Lazard elimination and nilpotent BCH, and Faltings's finiteness theorem for curves in §10. For the arithmetic duality conventions compare [z110 SECTION §3](../z110/SECTION.md), and Neukirch–Schmidt–Wingberg, *Cohomology of Number Fields*, global duality. No GLN result used in the construction. Internal comparison only, no priority claim.

**Interface.** Write `w=k/p`. Use finite labels `0,1,w,r,s,R=1+r,S=1+s` and `∞`, and take `t=(r,s−r,w−s)`. The symbol ∞ denotes either the real place (for signs) or the eighth mark (on the line). We supply the following at the **same p**, with no averaging:

* A rational seed, used as the geometric curve at 2. All nonzero finite differences have dyadic valuations in `[-1,3]`, each `v₂(t_i)≤0`. Two actual integer denominators x and y; the third rational denominator has **one** numerator defect `Q^E` in its reciprocal (`E=32` through §3, 512 in §4, 8192 in §5, sufficiently large `2^N` for each given class in §§6–9).
* A continuous outer action of `G_{ℚ,Σ}(2)` on `F₇/Γ₅F₇` in §4, and on `F₇/Γ_{m+2}F₇` in §6 for any fixed m≥2, with the eight peripheral generators sent to conjugates of their cyclotomic powers. Here Γ is the closed lower central series and Σ some fixed finite set for this action. At 2 the action agrees with the marked geometric one. At infinity only the weight-one signs are required; they agree with the seed. The difference Kummer classes satisfy `K(w)=κ(k/p)`, `K(1−w)=κ(1−k/p)`, `K(R−r)=K(S−s)=0`. For each q and i, **either** `v_q(t_i)=0` **or** `v_q(1−t_i)−v_q(t_i)=0` in ℤ₂. Here `v_q` of a difference means the local valuation of its Kummer class (read on inertia for odd q), not an assertion that the class comes from a rational number.
* The new step is §2: exact interpolation of the displacement **and its nonabelian local matching at 2** by a single cocycle in a filtered Tate lattice, followed in §4 by the nonlinear odd-weight lift. The key extension §§7–9 uses the entire tangent orbit and a bounded relative obstruction to cross **even** weights as well. The finite auxiliary set is chosen **after** the seed and lattice; there is no passage to varying-Σ limits. The fixed-depth construction never supplies the required divisor. A direct decoder for honest solutions remains `k/p = 1/x + 1/y + 1/z` from the three differences **only if** they are rational with the indicated global classes and signs. At a fixed first slot x, obtaining both remaining integers still requires `(dy−px)(dz−px)=(px)²` with positive factors `≡−px mod d`, `d=kx−p`.

|Screen|Outcome|
|---|---|
|F1 odd squares|The auxiliary g of §1 needs a negative unit symbol of p at g; `g≡−1 mod k` makes k a square there. The launch fails at odd squares. This is not a no-solution statement on the full square-denominator surface.|
|F2 C-even / numerator 8|Same construction with k=8 at **131, 241**; thus matching through every separately prescribed finite nilpotence class (§§6–9) cannot be a numerator-uniform decoder. No C-even ★ result.|
|F3 composites|Only primes are needed; e.g. 4545 can also be used in §1 (impose the sign at 5 or 101 via reciprocity, avoiding 3). No Type II conclusion there.|
|F4 restricted zeros|Includes 409, 2521, 3361, and prime near-squares whenever `p>k`. Neither ★, Type A nor a split slice is assumed or inferred.|

**What the construction tests.** The relevant full hypothesis is `IsGeometricWithCusps` in the [pinned GLN specification](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L36425-L36448), with `ProPLawWithCuspsAtEveryPrime` at 37205–07, 37713 ([provenance](../z132/GLN.md)). For a pro-2 hyperbolic extension over ℚ with cusps this asks for cofinite unramifiedness and local geometricity **only above 2**, but for the **entire** pro-2 kernel. The nilpotent outer action here does **not** meet that hypothesis. In the proposed decoder [TRANSFER §§1–4](TRANSFER.md) (`57d24bb8e`), the full free kernel and marked peripheral classes would, conditional on GLN, yield a rational line with rational cusps. After calibration by w and `1−w`, the dyadic configuration then gives rational increments and translates (the imposed global `K(w)=κ(k/p)` also permits calibration at p via `v_p(w)=−1`). For rational t the disjunction is precisely `v_q(t)≤0`, so positivity gives three positive integral reciprocals. The support cutoff in TRANSFER §1 is all primes through `4p⁸`, sufficient for a genuine ES triple; here `Σ=B∪A` is not so bounded. This note stresses only the finite-class **existence** tests, not that cutoff or full hypothesis.

**Two limitations.** At Q even an ordinary local point is impossible by §1. The basic construction does not promise cusp compatibility (the replays A,B fail the cusp-at-s square checks); §5 deliberately attains it on Kummer data only. At some auxiliary prime the valuation of `K(S−w)` necessarily lies in `ℤ₂∖ℤ` (§3). Thus requiring ordinary integer valuations of all difference classes would also reject these examples.

Unlike [z77 bounded étale-Brauer repairs](../z77/DISPROOF_KUMMER.md) and [z78 WILD_ES §2](../z78/WILD_ES.md), §2 keeps all dyadic precisions at once, but with completed valuations and only 2-adic geometry, **not** positive outer-integral adeles with an actual integral point at every finite place. Cf. [z75 DISPROOF_OBSTRUCT §3](../z75/DISPROOF_OBSTRUCT.md): demanding honest nonnegative integer valuations on the denominator classes, finite support and local matching at 2 with signs would already reconstruct a positive integer solution, by injectivity of `ℚ₂× → (ℚ₂×)^∧₂`. No conclusion from a finite-menu, a genus average, first moments, or the parity of the launch alone (`FRONTIER.md` §§3–4).

## 1. A seed with controlled dyadic separation

Fix `k=4,8`, `p>k` prime, `E=32`. Choose a prime g with `g=kh−1`, `h=2h′` and `h′(p−k)≡1 mod 4`, such that `(p/g)=−1`. This is a reduced class at 2 together with a choice modulo p by reciprocity and Dirichlet. Thus `g≡3 mod 4`, `(k/g)=1` (for k=8, `g≡7 mod 8`), and `−p/k` is a square modulo g. Since `(E,g−1)=2`, choose a prime `Q≡3 mod 8`, `Q∤ph`, with `kQ^E≡−p mod g`, again by Dirichlet. This is the shot of [POWER_LADDER_ES §2.2](../../POWER_LADDER_ES.md) with extra 2-adic control. Put

    x=(ph+Q^E)/g,     y=ph,     r=1/x,     s=r+1/y,
    t₃=w−s=Q^E/(xy),     R=1+r,     S=1+s.

Indeed `gx=ph+Q^E` and `kxy/p=(g+1)x`; x is a positive integer and `Q∤xy`. The marks are distinct since `0<r<s<w<1<R<S`. The first two differences have positive integral reciprocals, `v_Q(t₃)=E` and `v_Q(S−w)=v_Q(1−t₃)=0`. All other primes pass the ordinary denominator test. At 2, x is odd, `v₂(y)=1`. We have `v₂(x+1)=1` from `g(x+1)=(p+k)h+Q^E−1`, and `v₂(x−1)=2` from `g(x−1)=(p−k)h+Q^E+1`. Hence s and S have valuation −1, R has valuation 1 and `r−1` has valuation 2. Differences involving s or S and a 2-integral mark have valuation −1, and `S−s=R−r=1`. This proves the claimed separation.

**Which correction?** Keep every difference class except `K(S−w)`. Add a class δ to it with `v_Q(δ)=E`, trivial at 2 and at the real place, locally zero at every other old odd prime. New primes A are harmless in this projection: `v_A(t₃)=0` already. Now at Q both formal `v_Q(t₃)` and `v_Q(1−t₃)` equal E. The zero test allows this, but the ultrametric inequality forbids an actual local point: it would give `v_Q(S−s)≥E` rather than zero. Even for cusp packets, the cusps w or ∞ also fail (respectively the `S−s` coordinate or equality of all moving valuations); cusps `0,r` have the wrong `S−w` valuation, as do 1 and R respectively when `Q∤p−k` and `Q∤ph−1`. A cusp at s instead needs the extra comparisons of §5. Thus **this corrected tuple cannot come from a rational marked line**. It is a stress test of the proposed tower, not a population of candidate rational lifts. Changing just one edge keeps the necessary correction linear in §3.

## 2. Relative interpolation with auxiliary primes

This is a Poitou–Tate interpolation argument of standard type using auxiliary ramification; the integral loss is derived below. Write `G_B` for the **full** Galois group of ℚ unramified outside B, where B contains 2, the real place and Q, and `G_v` for a local group, writing `G_{ℚ_Q}` at the prime Q. Always `Q≡3 mod 8`. Let T be a free finite-rank ℤ₂-lattice for `G_B` with a stable filtration, successive pieces sums of ℤ₂(j), `1≤j≤m`, in the order that weight 1 is the quotient, then weight 2, and so forth (empty pieces allowed). Define

    b_j = v₂(3^j−1),          C_m = ∑_{j=2}^m (b_{j−1}+b_j).

**Lemma.** Some finite set A of primes `a≡3 mod 8` outside B has the following property. For any `u∈H¹(G_{ℚ_Q},T)` (here the subscript Q denotes the *local* prime), the tuple `2^{C_m}u` at Q and zero at `B∖{Q}` is the restriction of one class in `H¹(G_{B∪A},T)`. This is a simultaneous integral, not just ℚ₂-linear, assertion, and A need not depend on u.

**Proof.** Let `D=Hom(T,μ_{2^∞})` with its discrete topology. It has a filtration beginning with a trivial divisible subgroup `D₀` dual to weight 1 and followed, in order, by sums of `(ℚ₂/ℤ₂)(1−j)` for `2≤j≤m`. Write `D⁻=D/D₀`. For finite A, the image of the global restriction to B is the annihilator, under the sum of local Tate pairings, of restrictions of

    L_A = {c∈H¹(G_B,D) : c|G_a=0 for every a∈A}.

Indeed take finite-module Poitou–Tate for `T/2^n` and `D[2^n]` on `B∪A`, then the inverse limit on the compact side and direct limit on the discrete side. The degree-one groups on the compact side are inverse limits, by finiteness in degrees 0,1; equivalently, compatible solutions exist by compactness if the finite systems are solvable. Local duality uses Tate modification at infinity (ordinary H¹ there). Projecting the compact image to B means testing characters zero at A. A class trivial at a is unramified there, so descends from `G_{B∪A}` to `G_B` if trivial at all a in A: D is unramified there and its cocycle vanishes on the normal closure of those inertias.

`H¹(G_B,D)` is an Artinian 2-primary group. Its 2-torsion is finite by the exact sequence for multiplication by 2 and finiteness of `H¹(G_B,D[2])`; a 2-primary group with finite socle embeds in finitely many copies of `ℚ₂/ℤ₂` (extend an embedding of the socle by injectivity; a nonzero kernel would meet the socle). Hence we can take A finite attaining the intersection of **all** the `L_{ {a} }` at `a≡3 mod 8` outside B. The argument does not take a limit of classes with varying ramification.

Represent such a c by a continuous cocycle, still denoted c. For every `f∈G_B` with `χ₂(f)≡3 mod 8`,

    c(f) ∈ (f−1)D.                                             (1)

For arithmetic Frobenii this follows from local triviality, also for conjugates. By Chebotarev they are dense in this clopen set. To see the required **closedness**, the cocycle has bounded exponent image, say `2^N`, by compactness. On the j-th piece after `D₀`, `f−1` acts by a scalar of valuation `b_{j−1}` by the 2-adic lifting-the-exponent formula. Thus its kernel on `D⁻` is killed by `2^β`, `β=∑_{j=2}^m b_{j−1}`, by successive projection. If (1) holds, any preimage maps to `D⁻[2^{N+β}]`; it can be adjusted by a member of the divisible, trivial `D₀` to belong to the **finite** `D[2^{N+β}]`. The condition is a finite union of closed conditions. This proves (1).

At Q the projection of the local class to `H¹(G_{ℚ_Q},D⁻)` is killed by `2^{γ}`, `γ=∑_{j=2}^m b_j`. Indeed on `(ℚ₂/ℤ₂)(1−j)` the unramified H¹ is zero since Frobenius minus one is onto. Inertia H¹ invariants are killed by `Q^j−1` (tame pro-2 inertia is `ℤ₂(1)`; wild pro-Q does not contribute), of valuation `b_j`. Apply the long exact sequences through the filtration. Thus after multiplication by `2^{γ}` and subtraction of a local coboundary the cocycle takes values in `D₀`, hence is a homomorphism. It still satisfies (1) for the corresponding local elements. On a Frobenius F and every `Fτ` with τ in local inertia its values lie in `D₀ ∩ (Fτ−1)D` (use τ=1 for F), killed by `2^{β}` by the kernel estimate on `D⁻`. These elements generate a dense subgroup. So `2^{β+γ}c|G_{ℚ_Q}=0`. The annihilator description gives exactly the assertion. ∎

**Calibration.** For `m=2` we get `C₂=1+3=4`. If `T→ℤ₂(1)` has kernel a sum of ℤ₂(2), `2κ(Q)` lifts locally to T: local `H²(G_{ℚ_Q},ℤ₂(2))` is dual to `H⁰(G_{ℚ_Q},(ℚ₂/ℤ₂)(−1))`, killed by 2. The lemma therefore gives a global T-class with projected valuation 32 at Q and zero local class at every other place of B, **including 2**. A cocycle may be chosen identically zero on the fixed dyadic decomposition group by subtracting a global coboundary with the same coefficient as the local one.

## 3. Class two of the moving point, class three of the fibre

Let `V=ℙ¹∖{0,1,∞,w,r,s,R}` and let `Π=π₁(V̄,S)^(2)` be the geometric pro-2 fundamental group, based at the rational moving mark S. It is free pro-2 of rank six. Its Galois action via S is unramified outside some finite B as in §2: include all bad marks and primes of collision, as well as 2, Q and infinity. Write `V₁=Π^ab`, freely generated by the six finite meridians, with cyclotomic action. Projection to the j-th coordinate is detected by the Kummer tower of `u−z_j` on V, where `u` is the coordinate of the moving point and `z_j` a deleted finite mark. In `Π/Γ₃Π` take the preimage T of the w axis in V₁. This is an **abelian** Galois module: commutators depend only on the two images in V₁, and vanish on a line. Explicitly

    0 → ∧²V₁ → T → ℤ₂(1) → 0,

since the degree-two part of the free pro-2 lower central series is the exterior square (also immediate from commutator collection and projection to each two-generator Heisenberg quotient). In particular T is a free finite-rank lattice of the kind in the calibration.

Take the cocycle supplied there and view it as a nonabelian cocycle in `Π/Γ₃Π`. Twist the base section by this cocycle. This gives an actual global section modulo `Γ₃Π`, equal to the original at 2. In Kummer coordinates the change is δ in just `S−w` and zero in the five other moving differences; all fixed differences are unchanged. Indeed pulling back the Kummer towers along the section adds the cocycle of the displacement in V₁ to the rational fibre cocycle, with the meridians oriented by multiplication of roots. At the real place the class of the displacement is zero. This proves the tests of §1. In this construction and all variants below, δ has a valuation in `ℤ₂∖ℤ` at some prime of A. Otherwise finite support, integer valuations and the real sign make it a rational Kummer class by unique factorization at every 2-power precision. Its restriction at 2 is trivial, forcing that rational number to be 1 by dyadic injectivity, contrary to `v_Q(δ)=E`. Adding the rational seed valuation cannot remove the nonintegral exponent.

Here are details on the outer action interpretation. Use the family of lines with the seven fixed punctures and an eighth puncture moving over V, with fibre at S. Its arithmetic fundamental group acts by outer monodromy of `π₁(V,S)` on the geometric pro-2 group F of the fibre. Equivalently use the exact fibre sequence for the ordered configuration of two distinct points of V over the first point. For clarity on injectivity of the fibre, over ℂ the projection is a locally trivial bundle (move one point in a small disk fixing its boundary); `π₂(V(ℂ))=0`, and the discrete π₁ extension splits since the base π₁ is free. Every characteristic finite quotient of the fibre extends to a finite semidirect-product quotient using the finite automorphism action of the base. Such quotients are cofinal by finite generation; completion therefore preserves the injection. Use comparison and the arithmetic exact sequences. The fibre is free pro-2 of rank seven, with eight peripheral classes. The geometric base acts trivially on the abelianization since the punctures are labelled; thus its outer action factors through Π (the kernel of the action on mod-2 abelianization is pro-2, by the finite 2-group Frattini criterion). Its `Γ₃Π` acts trivially on `F/Γ₄F`: automorphisms trivial modulo `Γ_{i+1}` and `Γ_{j+1}` have commutator trivial modulo `Γ_{i+j+1}`. This follows by commutator collection, since the first changes an element of `Γ_a` by an element of `Γ_{a+i}`, and likewise the second; apply to generators in either composition. The assertion descends to outer automorphisms by taking representatives. Hence the twisted section really induces the stated outer action, cyclotomic on peripheral classes, matching the fibre action at 2. It factors through `G_{B∪A}(2)` by good reduction for the base section, its unramified cocycle and the same mod-2 criterion.

The Kummer coordinates used here are also visible already on the class-two outer quotient. Choose paths to the finite tangential cusps and a tangential base at infinity with coordinate `1/T₀` on the fibre (affine coordinate `T₀`) and unit tangent. For an automorphism carrying `c_i` to `d_i c_i^χ d_i^{-1}`, the j-coordinate of `d_i` in the free abelianization for `i≠j` is determined modulo class two: ambiguity centralizes `c_i^χ` and thus projects into the i-line by the exterior-square calculation. An inner change adds the same vector to all conjugators. Take the j-coordinate of `d_l` minus that of `d_i`, `l≠i,j`, in the path convention of [TRANSFER §3](TRANSFER.md) at `57d24bb8e`, (3)–(5) (conjugators translate by base minus cusp). The result, up to path coboundary, is the Kummer cocycle of `(z_i−z_j)/(z_l−z_j)`: in the cover `Y^{2^n}=T₀−z_j` the lift at i is a choice of root of `z_i−z_j`, and likewise at l, so the common base lift cancels. This argument works over the moving base as well, since these differences are units there and the tangent sections are labelled. The paths in this description may be taken to give the standard free basis at the reference fibre. Taking `j=0,l=1` first and then `l=0` for other j recovers the normalized differences. Thus this is not a tuple of formal symbols detached from the action.

In particular the first nonabelian dyadic matching for point-pushing is not obtained by merely making a global cup vanish and allowing an arbitrary local primitive. The cocycle in T **itself** vanishes at 2. In terms of the extension this kills the corresponding relative cup obstruction, with the local primitive fixed. For example its projection δ satisfies `∑_q v_q(δ) log₂ q = 0` (sum over the finite odd support, `log₂` the 2-adic logarithm killing signs), but that linear equation alone would not have effected the lift.

## 4. A nonlinear lift: through class four of the outer action

**Odd twists.** For `j≥3` odd let `L=ℤ₂(j)` and `B₀={2,∞}`. We use

    H¹(G_{B₀},L) → H¹(G₂,L)   surjective,
    H²(G_U,L) → ⊕_{v∈U} H²(G_v,L)   injective for any finite U ⊇ B₀.     (2)

In the first line the target is local at 2. To prove injectivity in the second line, Poitou–Tate duality as above identifies the kernel dual with the everywhere-on-U locally trivial subgroup of `H¹(G_U,(ℚ₂/ℤ₂)(1−j))`. Such a class factors through `G_{B₀}` because the twist is unramified at odd primes. The local map from this group at 2 is injective: the image of the local absolute group already surjects onto the maximal pro-2 quotient of `G_{B₀}`. Indeed it does so on its Frattini quotient by the independence of the squareclasses `−1,2` in `ℚ₂×` and global Kummer theory, and the pro-2 Frattini criterion applies. All these cocycles factor through that quotient **before** Frattini reduction, since the finite-image cocycle paired with the cyclotomic action lands in a pro-2 semidirect product. Thus triviality at 2 suffices here.

For surjectivity in the first line, `H²(G_{B₀},𝔽₂)` injects into real `H²` by Poitou–Tate (dual H¹ local kernel zero by the same squareclasses; the sum of local invariants at 2 and infinity is zero). The reduction of `H²(G_{B₀},L)` is therefore zero since `H²(G_ℝ,L)=0` for odd j. Multiplication by 2 is surjective there, hence this compact pro-2 group is zero. Consequently `H¹(G_{B₀},L)` surjects onto `H¹(G_{B₀},𝔽₂)`. Locally `H¹(G₂,L)/2` has dimension two: `H¹(G₂,𝔽₂)` has dimension three by local Kummer and `H²(G₂,L)[2]` dimension one by local duality (`H⁰(G₂,(ℚ₂/ℤ₂)(1−j))` is finite cyclic of even order). The two independent global classes thus fill the local image modulo 2. Compactness or Nakayama gives the assertion. This proof uses neither a conjectural regulator nor any uniformity in U.

**Application, j=3.** Start §1 afresh with `E=512`, the same congruence conditions and dyadic separation but Q re-chosen for E=512. Run §2 and the T construction of §3 on **this** seed to give a cocycle `η₀` with w-coordinate of valuation 32 at Q. Take `η=16 η₀`, giving exactly the required 512. We lift this cocycle to `Π/Γ₄Π`. The kernel over `Π/Γ₃Π` is the central `L₃=Γ₃Π/Γ₄Π`, a sum of ℤ₂(3) by freeness and commutator collection. The preimage of T has nilpotency class at most two because T is abelian. Choose a continuous set lift `a(g)` of `η₀(g)`, identity when the latter is zero (e.g. lift ordered powers of a basis). Use `a(g)^16` to lift `η(g)`. Its defect

    a(g)^16 · (g a(h))^16 · a(gh)^(−16)

lies in `8L₃`. Indeed the class-two power formula gives the sixteenth power of the original defect times a commutator to power `±binom(16,2)=±120`, and both elements powered are in `L₃`. This gives divisibility by 8 **in cohomology**, since division of the defect 2-cocycle by 8 is a continuous 2-cocycle by torsion-freeness.

On `U=B∪A` the obstruction is locally zero. At Q and every a in A, `H²(G_v,L₃)` is killed by 8 by `v₂(v²−1)=3` and local duality. At every other place of U the original T-class is zero, so a local lift exists as a coboundary. The second line of (2) gives a global cocycle lift. Since η is identically zero at 2, the lifted restriction there is an `L₃` cocycle; subtract a global `L₃` cocycle with this restriction class by the first line of (2), and then a coboundary so the restriction is exactly zero. The new section still passes all the Kummer and sign tests and really agrees at 2. In §3 the section was also locally conjugate to the seed on `B∖{Q}`. Here at the real and other old odd places only agreement on Kummer data is asserted: killing the central restriction at 2 need not preserve the others. By the commutator argument of §3 the point-pushing outer action now descends to `F/Γ₅F`, as claimed. This step includes the new noncommuting brackets with two occurrences of the displaced puncture; a quotient retaining only terms linear in that puncture would not give the result.

**Where the argument changes (Assessment).** The injectivity in (2) also holds for weight four: a locally unobstructed central lift globalizes. The issue is matching at 2. By the local and global Euler characteristics and (2) (the local H² groups are finite), `H¹(G_U,ℤ₂(4))` has rank zero whereas `H¹(G₂,ℤ₂(4))` has rank one. The global group is torsion of order 16 by `H⁰(G_U,(ℚ₂/ℤ₂)(4))`. In weight three both ranks are one with torsion of order two by the same calculation, so the surjection at 2 is an isomorphism even with U enlarged. Thus modifying that fixed lift is not free: its next dyadic discrepancy would have to be checked, not assumed nonzero. This is the type of dimension issue in Chabauty–Kim theory (compare Kim and Dan-Cohen–Wewers on Selmer varieties). We do not assert class-five failure. §§6–9 instead choose the seed and earlier layers anew.

## 5. Even the local tangential **Kummer** constraints can be met

For this section assume `k=4, p≡1 mod 8`, or `(k,p)=(8,131),(8,241)`. The unmodified §1 choice need not comply with the stronger cusp tests from odd-prime covers. We now arrange, **simultaneously** with §4, that the Kummer data of our action at every place agree with those of some **full local section** for the moving mark. They are the seed's on `B∖{Q}`. For Q and A we use tangential sections; outside `B∪A` we use unramified sections. We do not assert that the higher local restrictions of our global nilpotent section agree with those particular full sections. In particular this does not assert local extendibility of the entire class-four action. Order of choices: Q, then H, then B enlarged for H, then the lattice T and finally A.

### 5.1. Congruences and split sensors

In §1 take `E=8192`. For `z=0,1,r,R,s` put `h_z=(S−z)/(w−z)`. We require

    (i)  h_z square at Q for z≠s;   (g/Q)=−1;
    (ii) H=ℚ(√h_z : z=0,1,r,R,s) disjoint from ℚ(μ_{2^∞});
    (iii) every sensor a in A split in H, a≡3 mod 8.

Here (i) is **not** splitting in H: `h_s=xy/Q^E`, with `xy≡(ph)²/g mod Q`, so `h_s` is a nonsquare at Q. It would be wrong to assume that Frobenius at Q is a limit of the chosen sensor Frobenii.

To arrange (i),(ii), first use that the odd factors of `p+k` and `p−k` are independent modulo squares: the two numbers are coprime odd nonsquares (for k=4 they are `5 mod 8`; for k=8 the pairs are `139,123` and `249,233`). Choose two distinct odd primes outside `2p(p²−k²)`, one to divide `ph+1` exactly once and the other `ph−1` exactly once. Impose these by CRT on `g=kh−1` modulo their squares (the required classes of g are nonzero). Choose g by Dirichlet as in §1, larger than `p+k`; it divides neither `ph±1` as `kh≡1 mod g`. Now the four rational numbers

    (p+k)/k,    k/(k−p),    ph+1,    1−ph

have independent odd squareclasses, avoiding g. By quadratic reciprocity prescribe Q≡3 mod 8 in a reduced progression making them all squares modulo Q. Indeed, once Q mod 8 is fixed, signs at odd primes dividing the numbers are free by CRT, and the four parity vectors on those primes are independent. At g require `Q^E≡−p/k` as in §1, choosing the root with `(Q/g)=+1` (the two roots are opposite and g is 3 mod 4). This gives `(g/Q)=−1`. At Q the reductions of `h₀,h₁,h_r,h_R` are `(p+k)/k,k/(k−p),ph+1,1/(1−ph)` because `w−s=t₃` reduces to zero. The first two constants are **only reductions**, not the rational numbers `h₀,h₁`. This proves (i), provided Q avoids the finitely many bad constants.

For (ii) use the exact equalities

    h_s=ph x/Q^E,    h_r=(ph+1)x/[h(kx−p)],    h_R=x/[h((k−p)x−p)],
    h₀=((y+1)x+y)/(xy w),     h₁=(x+y)/(xy(w−1)),   y=ph.

View `x=(ph+Q^E)/g` as a polynomial in Q. Require five new distinct odd primes respectively to divide `x, kx−p, (k−p)x−p, (y+1)x+y, x+y` exactly once, with each avoiding the other four values and all fixed constants and earlier moduli. This is possible: clearing g, the five polynomials have nonzero constant terms and simple, pairwise disjoint roots in characteristic zero for sufficiently large g (see (13) below). Each has roots modulo infinitely many primes by Schur's theorem on prime divisors of polynomial values, and outside finitely many primes these roots are simple, nonzero and disjoint. Prescribe a root with a nonroot lift modulo the corresponding prime square. The last four rows each isolate one of `h_r,h_R,h₀,h₁`, and the first detects `h_s` as well. Hence all five are independent even modulo `⟨−1,2⟩` and squares, proving (ii) since the only quadratic subfields of the dyadic cyclotomic tower have classes `−1,2,−2`. All prescriptions on Q are simultaneous by CRT and Dirichlet. In particular the polynomial congruences impose no bounded-size or least-prime requirement.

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
* Outside `B∪A` the displacement is unramified, but its local Kummer class need **not** vanish on Frobenius. The same issue would arise already in §1 if unramified and trivial were conflated. The local restriction of the global section here factors through the unramified quotient in the split arithmetic extension based at S. It lifts to a full unramified local section: choose a lift of the displacement of Frobenius to Π and take the homomorphism from `Ẑ` given by this lift paired with Frobenius (the action is unramified by good reduction), then inflate.
* At `B∖{Q}` the correction is locally zero, so the Kummer data agree with the section at the rational seed S.

Thus all **ramified** Kummer tests which follow from local cusp normalization are met, not by vanishing of one product `E·κ` but by actual local equality of the completed classes. The global action is still only through class four. The full local sections just exhibited need not be geometric points at odd primes. In particular, §1's ordinary Q-adic additive impossibility has not been removed.

## 6. Every prescribed finite nilpotence class: statement and plan

**Theorem.** In the range of §5, given **any** integer `m≥2` and any desired precision `a≥1` (a is a bit count here, not a sensor prime), there is a §1 seed with `E=2^N` for N sufficiently large depending on m,a (`N≥a` is necessary, §9.3), and finite sets B and A as above, giving

* a global section modulo `Γ_{m+1}Π` over the moving mark of §3, and hence a global peripheral outer action on `F/Γ_{m+2}F`;
* the dyadic geometric action exactly after one global change of section by the conjugator `exp b₂` of §9, real signs, and **every valuation disjunction** of §0 exactly, in ℤ₂;
* the local full-section compatibility **on Kummer data** of §5, and all displacement valuations zero modulo `2^a` at A, where all primes are `3 mod 8`.

The dependence is important: first fix **p**, m and a, then choose N, the seed, its old supports B and finally the split sensors A. The displacement still changes **only** `K(S−w)`; its valuation there at Q is `2^N` above the old one. The entire displacement may be taken arbitrarily close to zero in the fixed nilpotent quotient by increasing N. This is a fixed-depth theorem with **no** fixed bound on B, even outside A. In particular it works unchanged at both full `8/p` failures. It does not give the compactness input of [TRANSFER §5](TRANSFER.md) at `57d24bb8e`.

**Plan.** For the nilpotent group in play, take the kernel of forgetting w. Its integral tangent module T includes *all* Lie words containing the letter w, not just those with one occurrence. Three facts are needed:

1. The orbit of the weight-one direction spans T to bounded index, uniformly in E (§7). This is where the extra arithmetic of the seed enters. Using just the `Q^E` term would incur an uncontrollable loss of N bits.
2. Under that orbit condition, the needed part of relative H² for T can be killed by a bounded 2-power after allowing finitely many split auxiliary primes (§8). This includes the even-weight local matching obstructions, not just their tame residues.
3. Solve the nonlinear cocycle problem by a convergent formal power series, costing bounded denominators per order (§9). Choose N beyond that cost. This step does not use a fixed-depth vanishing theorem for untwisted even-weight regulators.

## 7. The tangent orbit

### 7.1. The lattice and its leading operators

Use `Π_m=Π/Γ_{m+1}Π`, and let `N_w` be the kernel of forgetting the puncture w in this quotient. Let `𝔫` be the ideal generated by the letter `e_w` in the free Lie algebra of class m on the six finite letters, over ℚ₂. Take `T` to be the ℤ₂-span of `log N_w`. This is a Galois-stable lattice in `𝔫`, filtered by Lie degrees ≥j, with successive pieces sums of `ℤ₂(j)` and weight-one projection `ℤ₂(1)e_w`. The filtration refers to the intrinsic lower central filtration of the ambient free group, **not** to the lower central filtration of the kernel.

Here are details on the nilpotent coordinates used below. We use the classical Hall basis and commutator collection theorem for a free nilpotent group, and the nilpotent Baker–Campbell–Hausdorff (BCH) formula. In the rational Lie model with group law BCH, send each basis meridian to the exponential of its letter. Ordered powers of the basic commutators with ℤ₂ exponents give a compact subgroup: the integral powers give the discrete free nilpotent group by collection, and the displayed set is its closure. This is pro-2 (e.g. represent it unipotently by left multiplication on the degree-truncated enveloping algebra, take a stable lattice by compactness, and use that each finite reduction has 2-power element orders). The map therefore extends from the free pro-2 group. Every element modulo `Γ_{m+1}` is an ordered product of this kind by density and compactness, and the exponents are unique by taking successive degrees, where the leading terms are the Hall Lie basis. For `N_w` use just the commutators containing w, since setting w to zero projects onto the complementary Hall basis (use a compatible Hall order). This proves the lattice assertions; a group automorphism acts in the Lie model by substituting the logarithms of the images of the generators. The triangular coordinate maps and their inverses are polynomials with fixed denominators. In particular `exp(2^r T) ⊂ N_w` for some `r=r(m)`, independent of the seed. The same holds for the intersection with any degree filtration piece. The 2-denominators of BCH on this lattice are bounded in terms of m alone.

For an element d of the kernel of the cyclotomic character, `d−1` raises degree by ≥1, and its degree-one leading operator on the free Lie algebra is a derivation. Fix a compatible generator ζ of `ℤ₂(1)` defining the meridians. For any odd prime ℓ, fix a decomposition group and choose inertia `τ_ℓ` with tame 2-character ζ, i.e. the compatible translation on roots of a uniformizer is ζ. If v is the ℓ-valuation row on differences, write `D_v` for the degree-one part of **`1−τ_ℓ`** in the §3 convention:

    D_v e_i = ∑_{j≠i} (v(z_i−z_j)−v(S−z_j)) [e_j,e_i].       (12)

Indeed in the cover `Y^{2^n}=u−z_j` of §3 transport a chosen lift of the base point S along the path defining `e_i`. For `j≠i` the transported point at the cusp i gives a root of `z_i−z_j`; the starting lift is a root of `S−z_j`. The conjugator translates by the starting root cocycle minus the transported one, as in [TRANSFER §3](TRANSFER.md) (`57d24bb8e`). On odd inertia the roots of units are unramified, so the j-coordinate is `v(S−z_j)−v(z_i−z_j)` at `τ_ℓ`, even if S collides with j on reduction. Conjugation contributes its bracket with `e_i` to the degree-two part of `(τ_ℓ−1)e_i`; the i-coordinate drops out. This proves (12). Odd inertia acts trivially on the abelianization as χ₂ is unramified, hence through a pro-2 group by the Frattini argument; wild and prime-to-2 tame inertia act trivially. A conjugate choice scales the leading operator by a cyclotomic unit, removed by the common normalization. We may use ℤ₂-linear combinations of these derivations. Write `D_{ij}` for the formal operators for unordered differences, including `D_{Si}=−ad e_i`. We still have to obtain the operators from actual inertias.

### 7.2. Arithmetic isolation of leading operators

Use §5 with `E=2^N`, N large. We may impose the following extra marker primes without changing any of its conclusions. Give h an odd prime dividing it exactly once outside `2p(p²−k²)` and the two earlier `ph±1` markers, by an extra CRT condition on g. Make h sufficiently large. Write `y=ph`. As functions of x, all the nonconstant linear factors in the finite differences, apart from `gx−y=Q^E`, have roots in

    0, −y, −1, −y/(y+1), 1, y/(y−1), p/k, p/(k−p), −y/(y−g).      (13)

In fact the first six correspond to x and the numerators of `s,R,S,r−1,s−1`; the last three to `w−r,w−R,S−w`. The roots are distinct and different from `y/g` for all sufficiently large h: they are distinct rational functions of h for `p>k`, `g=kh−1` (for the last root use `y−g=(p−k)h+1`). Using the **numerators as written before dividing by their leading coefficients**, namely

    x,  x+y,  x+1,  (y+1)x+y,  1−x,  (1−y)x+y,
    kx−p,   (k−p)x−p,   (y−g)x+y,

choose one new odd prime for each, with exact valuation 1 and zero on all other factors and constants. This is exactly the simple-root argument in §5.1 after substituting `x=(y+Q^E)/g` and clearing g. The last numerator corresponds to `S−w` with denominator `xy`. Each marker row reads off the formal coefficient of that factor in all differences. No restriction is needed on its Frobenius at any other prime.

After subtracting multiples of these rows the remaining constants are generated by `p,k,p−k,y,y−1,y+1` and signs, and the separate `Q^E` factor. To check this list, use

    w=k/p,   w−1=(k−p)/p,    r=R−1=1/x,    s=S−1=(x+y)/(xy),
    s−r=S−R=1/y,    S−r=(y+1)/y,    s−R=(1−y)/y,
    w−s=Q^E/(xy),   R−r=S−s=1,

and the numerators just listed with denominators x, xy or px. At each fixed-constant prime (p, primes of `p−k`, and the three markers for h and `ph±1`) first subtract **every** varying-numerator row multiplied by its valuation there, including the x row. The three constant markers are distinct from each other, from Q and from the nine polynomial markers. In these cleaned rows the valuation at the h marker isolates y. Those at the two `ph±1` markers isolate `y±1`. At p isolate p by subtracting the y row. At an odd prime of odd valuation in `p−k` isolate `p−k` by subtracting y and `y±1` rows and dividing by an odd integer. The constants k and signs contribute nothing at odd primes. Choose Q outside all the fixed constants. In particular the row of Q is **not needed**. This extraction uses only integral 2-adic coefficients, independently of the size or factorization of the chosen integers.

It follows that the span of the leading operators includes

* `D_{wi}` for `i=0,1,r,R` (the isolated p row is `−D_{w0}−D_{w1}−D_{wr}−D_{wR}`, the `p−k` row gives `D_{w1}`, and the `kx−p,(k−p)x−p` markers give the last two), and `−ad e_w=D_{Sw}`;
* `D_{s0}+D_{S1}` from `x+y`, and `D_{s1}` from `(1−y)x+y`;
* the row `D_x` of the factor x, where the only nonzero valuations are −1 on edges between `{0,1,w}` and `{r,s,R,S}`. This follows directly by specializing (13) at x=0, using the factor `Q^E` as a unit at this marker.

### 7.3. Generating every Lie word in the kernel

Let M be the graded linear span obtained from `e_w` by iterating the operators just found. It is a Lie subalgebra: it is stable under `ad e_w`, and `[D_v,ad b]=ad(D_v b)` for each of the derivations shows inductively that `ad b` preserves M for every b in M (in the truncated algebra). We claim `M=𝔫`.

Modulo `[𝔫,𝔫]`, the words with a single w span, and they are spanned by iterated adjoints of the other letters applied to `e_w` by Jacobi. A word with at least two w's vanishes here, by induction on its outermost bracket. On a single-w word `D_{wi}` inserts the adjoint of `e_i` at the innermost w, since its terms replacing `e_i` create an extra w. The missing insertion is s. Use

    𝒟 = D_x + (D_{s0}+D_{S1}) + D_{s1}.

In (12), `𝒟 e_w` has the term `[e_s,e_w]` with coefficient −1 and all other terms have no s. On every letter other than w the operator 𝒟 **does not increase the number of s's**: the `−[e_s,e_i]` terms on `i=0,1` cancel, there are none on r or R, and the image of s has at most one s. Consequently any single-w word with b occurrences of s is obtained, up to sign and terms with fewer occurrences, by these insertions applied from the outer letters inward. Induction on b at each length proves surjectivity onto `𝔫/[𝔫,𝔫]`. Since M is a Lie subalgebra of a nilpotent algebra, this gives the claim (or induct on total degree for brackets in the derived ideal).

The same argument works integrally in the ℤ₂ Hall Lie ring: the leading insertion coefficients are units, and induction on degree handles the derived ideal without division. In particular the integral iterates span the full Hall ideal `𝔫₀` generated by `e_w`. This is also the single-letter case of the Lazard elimination description of the ideal by iterated adjoints (see Reutenauer, *Free Lie Algebras*, elimination and Lyndon bases; the unitriangular Lyndon basis gives purity in the tensor algebra). We distinguish this Hall ideal from the possibly different logarithm lattice T.

**Uniform orbit conclusion.** For any `σ₀∈G_B` with `χ₂(σ₀)=3` let v be its weight-one eigenvector in `T⊗ℚ₂`, normalized to have leading term `e_w`. It exists since the graded scalars `3^j` are distinct and the weight-one quotient has rank one. Spectral projection by a polynomial in `σ₀` puts `2^β v` in T with `β=∑_{j=2}^m b_{j−1}` as in §2: the denominators are `3−3^j`. The ℤ₂-span of the Galois orbit of `2^β v` contains `2^{c_T} T` for a constant `c_T=c_T(m)` independent of p and N. Indeed apply iterated linear combinations of `d−1` to this vector with d the odd inertias above. The leading vectors in every degree include `2^β` times an integral Hall basis by §7.3. Let J and J′ be the maximum nonnegative denominator losses in bits in the two ordered-coordinate polynomial maps of §7.1, from Hall powers to log and back, in the Hall basis. Then `2^J T⊂𝔫₀` and one may use `r(m)=J+J′` there (the inverse has zero constant term). The triangular determinant relative to `𝔫₀` has valuation `β dim 𝔫`; higher components do not affect it. Thus `c_T=(β+J) dim 𝔫` suffices by the index bound relative to T.

## 8. Uniform annihilation of relative H²

Use the T of §7, the multiquadratic H of §5, and `D=Hom(T,μ_{2^∞})`. Let `L=Hom(T,ℤ₂(1))` so `D=(L⊗ℚ₂)/L`. For finite split sensors A as in §5.1 write

    H²_rel(T) = H² of Cone(C•(G_{B∪A},T) → ⊕_{v∈B} C•(G_v,T))[−1],

using continuous cochains. The differential is `(u,b) ↦ (du,res u−db)`. Ordinary cochains suffice at the real place for degree two, by the five lemma on `H¹(global) → ⊕H¹(local) → H²_rel → H²(global) → ⊕H²(local)`: Tate modification agrees with ordinary local cohomology in degrees one and two.

**Lemma.** One can choose A so `2^{C_ker}` kills the kernel of localization of `H²_rel(T)` at A. Then `2^C` kills the subgroup with zero local weight-one images at A, with `C=C_ker+β`. These exponents depend only on m and are specified in §8.3.

**Dual description.** The full compact-support cone for `B∪A` in degree two is dual by Poitou–Tate to `H¹(G_{B∪A},D)`. Passing to the cone imposing conditions only at B gives a cokernel of the local degree-one groups at A followed by a subgroup of the local degree-two groups at A. More precisely, the exact sequence is

    ⊕_{v∈A} H¹(G_v,T) → H²_c(T) → H²_rel(T) → ⊕_{v∈A} H²(G_v,T) → H³_c(T).

Thus **only the image of `H²_c(T)`** is dual to `L_A`: at A the weight-one local `H²(ℤ₂(1))` has infinite exponent.

If the weight-one image is zero, the local class comes from `H²(G_v,T_{≥2})`. The latter is killed by `2^β` by the filtration and local duality: the dual of `H²(G_v,ℤ₂(j))` has order `2^{b_{j−1}}` for `j≥2`, `v≡3 mod 8`. This accounts for the second assertion without claiming a bound on arbitrary weight-one images.

The duality and exact sequence follow by finite-module Poitou–Tate and inverse limits as in §2. Triviality on A of a dual class again gives descent to `G_B`. By the Artinian argument choose A so this triviality holds on **all** the allowed sensors. We now show every such dual c is killed by a uniform 2-power.

### 8.1. Testing the weight-zero projection

For `λ≡3 mod 8` let

    P_λ(X) = ∏_{j=2}^m (X−λ^{1−j}).

Equation (1) shows `P_λ(f)c(f)=0` if `χ₂(f)=λ` and f fixes H. Indeed `P_λ(f)(f−1)=0` by the filtration. The conclusion holds up to a uniform scalar for all such f **without** the H condition. As in §5.2 write `f_n=d^n f₀`, where d acts unipotently, `(d−1)^m=0`, and `f₀` fixes H. Then `d^n` and `c(d^n)` are integral binomial polynomials of degrees ≤`m−1` and ≤m respectively (sum the cocycle). Hence `P_λ(f_n)c(f_n)` is such a polynomial of degree ≤`m²`, zero at all even n. Interpolation at `0,2,…,2m²` and clearing denominators gives vanishing at n=1 after multiplication by a fixed 2-power, independent of f. This uses the integer identities for each binomial basis element, so is valid on torsion coefficients. Multiply c by this power. In the rest of the proof we are allowed further such multiplications, each bounded in terms of m only.

Fix `σ₀` with cyclotomic value 3 (the cyclotomic tower is unramified outside 2). Subtract a coboundary so that `c(σ₀)` is in the weight-zero group `D₀`, since `σ₀−1` is onto `D/D₀`. This preserves the projection tests. Multiplication by `2^{∑_{j=2}^m b_{j−1}}` now kills `c(σ₀)` because `P₃(σ₀)` is scalar of that valuation on `D₀`. We have reduced to

    c(σ₀)=0,          P_λ(f)c(f)=0  whenever χ₂(f)=λ≡3 mod 8.        (14)

A useful consequence of §7.3: if u in D satisfies `P_λ(f) f u=0` for every such f, u is killed by a uniform 2-power. Indeed take `f=ρ σ₀ ρ⁻¹` and evaluate at `ρ 2^β v` of the orbit conclusion. On that evaluation f acts trivially on the dual (its multiplier and the eigenvalue on the vector are both 3). Thus `P₃(1)` kills these evaluations. The bounded-index span gives `2^{β+c_T}u=0`.

### 8.2. Separating a cocycle from a positive-weight conjugation

Put `K=ker χ₂`, and `D_{≤j}` for the part of D of weights `0,−1,…,1−j`, the annihilator of the degree `≥j+1` lattice. Descend from j=m to j=1. Assume `c(d)∈D_{≤j}` for all d in K. We show that scaling c by another uniform 2-power removes the last piece for **all** d simultaneously.

For any such d let `R_n=σ₀^n d σ₀^{−n}`. Apply (14) to `f R_n` for `n≥0`:

    P_λ(f R_n) · ( c(f) + f σ₀^n c(d) ) = 0.                    (15)

This is a Laurent-polynomial identity at `z=3^n`, with bounded denominators in the following sense. On `L⊗ℚ₂` write `π_i` for the projector onto the `3^{1−i}` eigenspace of `σ₀`; these projectors are polynomials in the integral action with denominators bounded solely in terms of m. Then

    R(z)=1+∑_{i<l} z^{l−i} π_i (d−1) π_l,      U(z)=∑_{i≤j} z^{1−i} π_i

represent `R_n` and `σ₀^n` (the latter on weights through j), since `d−1` strictly raises the weights on the dual. In particular `R(0)=1`. Multiply the two operator expressions `P_λ(fR(z))` and `P_λ(fR(z)) f U(z)` by the **same** `2^e` making every coefficient integral, `e=e(m)`, and only then apply the coefficients to `c(f), c(d)`. Equations (15) give zero at all `z=3^n` for this D-valued Laurent polynomial: the second operator agrees after scaling on the sublattice for `D_{≤j}` and therefore on its torsion quotient. This argument never applies a rational projector directly to torsion.

The exponents lie in a bounded interval depending only on m. Clearing the negative powers and using a square Vandermonde matrix at the first sufficiently many `3^n` shows that every coefficient is killed by a uniform 2-power (multiply by the adjugate). At the lowest possible power `1−j` the coefficient is

    P_λ(f) f (2^e π_j)c(d),

since for j=1 the additional constant term vanishes by (14). Enlarge e if necessary before extraction to ensure `2^e π_j` integral. The orbit consequence after (14) now shows that `2^e π_j c(d)` is killed by a uniform 2-power. On the quotient of `D_{≤j}` by the higher weights this operator acts as `2^e`. This proves the descent step.

After m steps c vanishes on `K=ker χ₂`; its values are K-fixed since `c(dg)=c(g·g⁻¹dg)` for `d∈K`. Thus it factors through `ℤ₂×`, with `c(3)=0`. Commuting with 3 forces every value to be fixed by `σ₀`, hence to be in `D₀` after a bounded scaling by the kernel estimate of §2. It is then a homomorphism, zero on the closed group generated by 3. That group has index two (`9` generates `1+8ℤ₂`), so one further doubling kills c. This proves the kernel assertion of §8, with a bound independent of the seed and A.

### 8.3. One explicit loss budget

Use the following crude nonnegative bit counts (the `b_i` are as in §2):

    M=m²,  I=v₂ det [binom(2i,j)]_{0≤i,j≤M},
    W=m(m−1),  V₀=v₂ det [(3^i)^j]_{0≤i,j≤W},
    ω=max_{1≤i≤m} ∑_{1≤l≤m, l≠i} b_{|l−i|},   e=(2m−1)ω,
    C_ker(m)=I+β + m(e+V₀+β+c_T) + β+1,    C(m)=C_ker(m)+β.

Here I clears the even-index interpolation by the adjugate on the binomial basis, and β normalizes (14). Each projector costs at most ω by its differences of eigenvalues. Each factor in `P_λ(fR(z))` costs at most `2ω`, and U costs at most ω, giving e. The powers in §8.2 range from `1−j` to `(m−1)²`, hence V₀ suffices after multiplying by `z^{j−1}`. Each descent step pays e for the scaled projection, V₀ for the coefficient and `β+c_T` for the orbit. The last `β+1` in the kernel bound is for descent through `ℤ₂×`.

## 9. Nonlinear local-to-global interpolation

### 9.1. Prescribing a small local section

Fix m. All powers of 2 lost in this section are bounded in terms of m, uniformly in N. Use a formal variable t, distinct from the three differences `t_i`. At Q seek a local cocycle `exp u_g(t)` in the nilpotent Lie model of `N_w`, equal to 1 at `t=0`, with weight-one projection **exactly** `t κ_Q(Q)` (fix a continuous cocycle representative, with Q a uniformizer). At degree one in t choose a lift of this linear cocycle into `T⊗ℚ₂`. This is possible with bounded denominators: lifting the cochain in T gives a 2-cocycle in `T_{≥2}`, whose local H² is killed by a bounded 2-power since Q≡3 mod 8. After dividing a primitive by that power, subtract it. At each subsequent order n, the coefficient of `t^n` in the log of the defect

    exp u_g · g(exp u_h) · (exp u_{gh})^{-1}

for the already solved orders is an ordinary continuous 2-cocycle in the degree ≥2 ideal over ℚ₂. Indeed modulo `t^{n+1}` the error at order n commutes with all series starting at the identity, and associativity gives the additive cocycle equation. Its weight-one part is zero because the projection is already exactly a cocycle. Solve by the same local H² bound and subtract a primitive at order n. At every other place v in B the target `exp u_v` is identically 1.

### 9.2. Relative recursion with the local weight-one exception

Construct a global formal cocycle `exp a_g(t)` on `G_{B∪A}` and local conjugators `exp b_v(t)` at B, all with zero constant logarithm, so that

    exp a_g · g(exp b_v) = exp b_v · exp u_{v,g}                 (g local at v).

At order n the two defects are the order-n log coefficients in

    exp a_g · g(exp a_h) · (exp a_{gh})^{-1},
    exp a_g · g(exp b_v) · (exp u_{v,g})^{-1} · (exp b_v)^{-1}.

At this step use the already constructed global and conjugator coefficients of orders `<n`, and the local targets up to order n. These defects form a relative 2-cocycle: associativity gives the ordinary global 2-cocycle equation as above, and locally the coboundary of the second defect equals the restriction of the first by multiplying two consecutive comparison identities and using the target cocycle equation. Adding `(a_n,b_{v,n})` at order n changes the pair by `(d a_n,res a_n+d b_{v,n})`, the relative differential with sign reversed on the local correction variable. At n=1 the global defect is zero. At n>1 its projection to weight one is identically zero by additivity in that quotient and the absence of order n in the partial global series. In particular after clearing cochain denominators its restrictions at A have zero weight-one image. The **restricted** annihilator of §8 is therefore sufficient, at every order, to solve the relative coboundary problem over ℚ₂ with bounded additional denominators. No false surjectivity for arbitrary local degree-two classes is required.

### 9.3. Convergence, choice of N and the surviving gap

All cochains here are continuous, with bounded denominators on their compact domains. Measure denominator loss by the least nonnegative b with values in `2^{-b} T` (or its indicated sublattice). Each absolute or relative primitive costs at most a fixed additional number of bits: clear the denominator of the error, multiply by the annihilator from §8 or the local computation, solve in integral continuous cochains, and divide back. Each nonlinear log-product polynomial has order at least two in the inputs after removing the linear terms, and its coefficients in fixed lattice bases have bounded denominator, uniformly in the Galois elements since they preserve the lattice.

Let P be the maximum nonnegative denominator loss in bits among the log-product polynomials in §§9.1–2 (BCH of at most four factors in a fixed basis of T including a basis of `T_{≥2}`); the actions preserve this lattice and cost nothing more. Use

    Λ(m)=C(m)+P+2,    Λ₁=4Λ(m),    N₀(m)=Λ₁+r(m)+2,    N≥N₀(m)+a.

The local primitive loss is at most β and the global one at most C. The coefficients of the local targets at order n have loss ≤`Λ₁n−2Λ`, and those of the global solution and local conjugators ≤`Λ₁n−Λ`. Indeed at the first order the successive primitive bounds suffice; at later orders every nonlinear term is a product of at least two earlier coefficients whose orders sum to n, saving at least `4Λ` locally or `2Λ` globally before polynomial and primitive losses. The linear new local coefficient entering the global comparison already saves `2Λ`. This proves the estimates by induction, including for continuous cochains without a choice of continuous right inverse between cochain spaces.

Choose N as above **before** choosing the arithmetic data in §7.2. The bounds above are uniform, so at `t=2^N` the n-th terms lie in `2^{(N−Λ₁)n+Λ}T`. All series converge uniformly, with values as deep as desired in `2^r T`. Their exponentials are actual elements of `N_w` by §7.1. The formal equations give the required continuous cocycles and conjugacies, and the displacement Kummer coefficients are globally divisible by `2^a` by increasing N. The local value at Q is exactly `2^N κ_Q(Q)` on the w-axis; all other places of B match the original section. For `b=exp b₂` replace the global cocycle c by `b⁻¹ c(g) g(b)` to match at 2 as cocycles; weight-one classes are unchanged. The construction of §5 now applies unchanged to the Kummer data, and §3 gives the global pointed construction and its outer action on the next nilpotent quotient. This proves the theorem of §6.

**The sensor precision has a ceiling.** For `q∈A` put `e_q=v_q(δ)`. As in §3,

    2^N log₂ Q + ∑_{q∈A} e_q log₂ q = 0

with the dyadic logarithm. All these primes are `3 mod 8`, hence each logarithm has valuation 2. Thus `min_{q∈A} v₂(e_q)≤N`, in particular `a≤N`. For the special sensor condition of [TRANSFER §§7–8.1](TRANSFER.md) at `57d24bb8e`, (15) there obstructs depth of order `(N+1)2^N` (so `N ≳ log m` for growing section class m). We do not impose that additional condition.

**A stronger fixed-data obstruction.** [TRANSFER §10](TRANSFER.md) at `57d24bb8e` applies regardless of sensors. Normalize by `U=(T₀−s)/(−s)`. At Q, `u_S=−1/s` and `1−u_S` are units since `s≡w=k/p` and Q avoids `kp(p+k)`, while `v_Q(u_w)=E>0`. Thus (16) there holds, and `v₂(v_Q(δ))=N`. With these first characters and dyadic geometry the section is impossible at the depth (17) there, and the peripheral outer action one class later. This does not contradict §6: N was chosen **after** m and already exceeds m, so (17) exceeds m too. The further bound (23) of TRANSFER §11.2 at that pin (**pending review**) would obstruct by section class `N+1+⌈2 log₂(Q+1)⌉+⌊log₂(N+1)⌋` (ordinary real base-two logarithms). The tangent at s can match the abelian data but not the required projection of the entire section after filling w. Thus one cannot hold this single-edge input fixed and extend to arbitrary depth, even allowing new ramification.

**Failure of compactness with seeds allowed to change.** The extra primes A can have both low `v₂(q²−1)` and arbitrarily small 2-adic displacement. But the seed itself has uncontrolled moving **old** prime support. For example `r=1/x` has valuation −1 at the x marker in §7.2, which can explicitly be chosen outside any prescribed finite set. Large 2-divisibility of the *correction* there (indeed, it is locally trivial) does not make that seed valuation zero. Thus one cannot apply the moving-prime lemma of [TRANSFER §5](TRANSFER.md) at `57d24bb8e` to this construction just by increasing N. Section 10 below gives a separate reason why forcing bounded old support would already require solutions. No ES conclusion follows.

## 10. Why shrinking the old support is not a routine refinement

Fix a finite set Σ. Assume that the action difference valuations vanish mod 2 outside Σ and agree there mod 2 with a rational seed on the ten differences occurring in `f_w(r),f_w(s)` below. This includes the support requirement of [TRANSFER §5](TRANSFER.md) at `57d24bb8e` **provided such seed agreement holds**: hypothesis 1 gives the vanishing even at the moving extra primes, and outside the stage support the action is unramified. There is no claim of such rational approximants for arbitrary 2-adic configurations. The parallel [LIFT §5](LIFT.md) at `4821c2177` gives the quartic fixed-set obstruction and the repeated-seed implication below; our refinement uses the translated marks R,S to need only **one product parity per free mark**, rather than fourth powers.

**Proposition (fixed p, fixed Σ).** Let `0<w=k/p<1`, and let Σ be any fixed finite set of primes. For `u=r,s` in a rational configuration `0,1,∞,w,r,s,1+r,1+s` with distinct marks, put

    f_w(u)=u(u−1)(u−w)(u+1)(u+1−w).

There are only finitely many such rational configurations with

    v_q(f_w(r)) ≡ v_q(f_w(s)) ≡ 0 mod 2    for all q outside Σ.      (16)

In particular, even if a sequence of actions agrees with rational configurations only at the **mod-2** level on all difference valuations, vanishing of the actions' difference valuations mod 2 away from Σ allows only finitely many such rational seeds. This says nothing yet about the size of the subsequent displacements on this finite list.

**Proof.** Each factor is up to sign a marked difference, the last two using the translate. From (16) the squareclass of each product belongs to the finite subgroup generated by −1 and the primes of Σ. For each representative b, `bY²=f_w(X)` has smooth projective model of genus two: the five roots `0,1,w,−1,w−1` are distinct and infinity is the sixth branch point. By Faltings each curve has finitely many rational points. This applies separately to r and s. ∎

**Consequence for rational seeds (compare [LIFT §5](LIFT.md), `4821c2177`).** Suppose in addition that the valuations on the three pairs `(t_i,1−t_i)` agree with the seeds modulo `2^{a_n}` for `a_n→∞` at all primes, with matching **positive** signs of the three t's. Suppose the required zero disjunctions hold in this precision, including at 2 or with the corresponding ordinary dyadic inequality on the seed. Then **all sufficiently late seeds already give honest ES solutions** (or `8/p` solutions in that version). On the finite list the signed valuations and their differences are bounded integers, so for large n the modular zeros are actual zeros. For a rational t, the disjunction is precisely `v_q(t)≤0`. Equivalently each seed recurring infinitely often is a witness; the others occur finitely often. Thus `1/t_i` are positive integers and their reciprocal sum is w. This argument needs only the indicated congruences, no compactness of the space of actions. It is ineffective here. At `8/131,8/241` no sequence of this kind can exist, and at 4 it is not a way to avoid producing an actual point.

**Smaller data variant ([LIFT §5](LIFT.md), `4821c2177`).** Even without the translated marks, requiring just `v_q(t),v_q(1−t)∈4ℤ` away from Σ leaves finitely many rational t. Write `t=A/C, 1−t=B/C` with `A+B=C` primitive. The three integers are pairwise coprime, so their signed classes modulo fourth powers belong to a finite set. The corresponding diagonal plane quartics `aX⁴+bY⁴=cZ⁴` are smooth of genus three and again Faltings applies. This explains why adding support hypotheses to a small rational perturbation is a genuine change of problem even for the three target pairs alone. It does **not** exclude nonperturbative displacements, approximations on a changing subset of primes, or initial Kummer data with no global rational configuration lift.
