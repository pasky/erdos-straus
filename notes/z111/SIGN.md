# Independent dyadic branches at a moving modulus

## 0. Result

Result: At a hypothetical all-squares prime P of a U-model, for each ordinary `s≥1`, `k=2^s` and ordinary even `c≥4`, the units modulo `P−c^k` have **at least `2^{s+1}` squareclasses**. If the modulus is prime, its residue field even admits a free pro-2 Galois quotient of rank `s+1`.
Label: PROVED rel. the inputs below, including classical pro-2 group theory.
Scope: Necessary conditions on an **unconstructed** model. The modulus may be composite. No conclusion that it is prime or that any field with this property occurs, no ES or IE₁ decision.
Review: cross-model, `data/z111/xreview/REVIEW_SIGN.md` (coverage there).
Triage: BARRIER-SCOPED (logic: moving-prime tests)
STATUS delta: none; merge into the existing all-squares screen.

**Inputs.** U as in z83 `IE1_DECIDER.md` §10; z79 `IE1_BASE.md` §§4,8 and z110 `BRAUER.md` §§1,7 (in particular the clopen partition argument at a nonzero principal modulus). Use z110 `QUAD.md` §§3–4,10–11,14–15,19 and `FIBRES.md` §§1–3,5–6, with the classical inputs there. In particular we use the open-subgroup Kurosh theorem for pro-2 groups, arithmetic and local reciprocity over ordinary number fields, étale covering theory, and also the classical theorem that a closed subgroup of a free pro-2 group is free pro-2. No priority claim. All proofs are external, replay on paper.

**Credit.** The signed two-branch problem in §5 was proposed in the TOWER investigator's public lead A8, with a separate unreviewed reconstruction in `data/z111/xreview/REVIEW_TOWER.md`. The proof here and the multi-branch results are for separate audit. `FIBRES` §6 detects a cyclotomic constraint at the *base*. `QUAD` §§14–15,19 isolate a rational dyadic point in a cover. The key extra step here is to retain **independent** contributions of *all* dyadic places, including nonrational ones, even for one composite modulus.

| Screen (`FRONTIER.md` §4 and `data/z58/screens/`) | Application |
|---|---|
| F1 odd squares | P is prime and nonsquare in the fraction field; the radical cover is connected. |
| F2 numerator 8 | No positive solution law for any numerator, in particular none at 131 or 241. |
| F3 composite zeros | A composite modulus is treated as a ring, not as a field; there is no claim of an ES witness. |
| F4 restricted zeros | Neither (★) nor any restricted menu is asserted positive. |

## 1. Branches

Write R for the signed ring, K its fraction field, P a positive odd prime with every unit modulo P square. Then P is infinite, `P₂=1` under ordinary dyadic specialization. Put `A=R[1/(2P)]`. By QUAD §§10–11 the maximal pro-2 fundamental group of `Spec A` is

```
              G = D * I,     D = dyadic image,    I = ⟨τ⟩ ≅ ℤ₂
```

(free pro-2 product), with I the image from the punctured P-local specialization, and the conjugacy class from the ordering represented by an involution in D. Let `χ:G→ℤ₂^×` be the cyclotomic character. Write `W=R_(2)[1/2]` as in QUAD §10; this is a localization of A with residue field mapping to `ℚ₂`.

Fix `k=2^s`, s ordinary positive. Use the connected 2-cover `S=A[t]/(t^k−P)`, corresponding to an open subgroup H of G. Indeed it is étale, the normal closure has 2-power degree, and `T^k−P` is Eisenstein at the P-specialization (QUAD §10: a complete DVR with P as uniformizer and residue field having no nontrivial quadratic extension). Equivalently the P-local action is transitive. Over `ℚ₂` the factors have fields

```
         L_i=ℚ₂(ζ_{2^i}),           0≤i≤s,
```

using `ζ₁=1, ζ₂=−1`; the maps `δ_i:S→L_i` take t to these roots. In particular `L₀,L₁` are two distinct copies of `ℚ₂`. The open-subgroup Kurosh theorem gives free factors of H

```
                H_i=H ∩ g_i D g_i⁻¹,       0≤i≤s,
```

one for each dyadic orbit, identified with the respective local images. Indeed the cosets are the sheets, and stabilizers in the absolute local group cut out the displayed fields. There is also one factor conjugate in G to `I ∩ H` up to choice of base sheet (transitivity), and possibly a free factor. The pullbacks of χ to all the local groups are the usual cyclotomic characters. The two real points `σ₀,σ₁` take t to the positive and negative k-th root, respectively. Their images land up to H-conjugacy in `H₀,H₁` respectively: use the involution in D, acting by inversion on roots of unity and fixing precisely the sheets ±1. The squareclass of the unit t distinguishes the positive point (trivial on the +1 dyadic image) from the negative one. This is the matching of QUAD §14.

For `z∈Frac(S)^×` a unit over W (in `S⊗_A W`), define

```
   u_i(z) = odd(Norm_{L_i/ℚ₂}(δ_i z)) / e_i(z) ∈ ℤ₂^×,
   e_i(z) = sign(σ_i z) if i=0,1, and 1 otherwise.
```

Here `odd(b)=2^{−ord₂ b}b`. The maps are multiplicative.

## 2. A norm test one branch at a time

**Lemma.** Let `N=2^r`, r ordinary positive. If `(z)=J^N` for an invertible fractional S-ideal J and z as above, then

```
                            u_i(z) ≡ 1  mod 2N                          (1)
```

for every i.

*Proof.* Repeat the calculation in QUAD §14 for `f=1`, spelling out the change at a nonrational branch. For any character `a:(ℤ/2N)^×→ℚ/ℤ` take the character ρ on H equal to `a∘χ` on `H_i` and zero on every other Kurosh factor (and on the remaining free factor). It is killed by N. Corestrict `(ρ,z)` to K. At each localization of A remove the N-th power of a local generator for J in the finite semilocal extension. The character is étale there and the adjusted argument is a unit. At P the character vanishes on the whole indicated inertia factor, so the punctured specialization splits. As in QUAD §14 and BRAUER §7, the corestriction consequently descends to an ordinary class unramified away from 2 and infinity. This uses the same filling argument as there, including at the punctured valuation rings; it requires neither principality of J nor unramifiedness of S at P.

At 2, base change of corestriction and the local invariant formula sum over all `L_j`. All terms vanish except at i. There the contribution is

```
                 −a(odd(Norm_{L_i/ℚ₂} δ_i z))
```

by local reciprocity and functoriality of the **norm** (not multiplication of this answer by the local degree). The W-unit hypothesis allows direct specialization. The real contribution is `a(e_i(z))`: at complex factors it is zero, and a real conjugation has cyclotomic value −1. Ordinary reciprocity and variation of a give (1). ∎

**Transfer to a smaller stabilizer.** Now let `α∈S` be a W-unit with `S/(α)≅R/mR` for some positive odd nonunit m prime to P. Suppose `H′≤H` is open, with associated connected cover algebra T, and the quotient map `S→S/(α)` extends to `T→S/(α)`. Then for each i

```
     u_i(α)  ∈  closed subgroup generated by  ⋃_{h∈H} χ(H′ ∩ hH_i h⁻¹).   (2)
```

Indeed the kernel of this extension is an invertible ideal with norm `(α)` in S. Modulo α the section is an open and closed factor, so the ideal locally is either the unit ideal or generated by α, and the quotient has determinant ideal `(α)` over S (as in FIBRES §6). T is a 2-cover over A as well. By FIBRES §1 write the kernel as `(b) C^N` with C invertible. We can make b a unit over W: the ring there is semilocal and a local generator of C can be absorbed into b to the N-th power. Put `z=Norm_{T/S} b`. Then `(α/z)=(Norm C)^N`, so by (1) `u_i(α)≡u_i(z) (2N)`.

The local norm of `δ_i z` to `ℚ₂` is a product of norms from the fields over `L_i` in T. By local reciprocity their odd parts belong to the cyclotomic images of the corresponding local stabilizers. These are precisely images in the union in (2), by the double cosets of `H_i` on the sheets of T over S. If `e_i(z)=−1`, some real place over `σ_i` is real in T, so the same union also contains −1 by the matching in §1. Thus (2) holds modulo `2N` for all N, proving it in the limit. ∎

## 3. A squareclass lower bound, including composite m

Keep α and m as in (2), and put `B=R/mR`. At every maximal ideal M of B take the image from the étale fundamental group of `Spec B_M` in H, fixing any one path per M. Let J be the **closed subgroup generated** by all these images. Neither a common residue field nor a global choice of a prime divisor of m is assumed.

For every open normal V of H the cover associated to `JV` has a section over `Spec B`. Indeed its identity coset is fixed over each `B_M`. The algebra is finitely presented, so this gives a section on a basic open containing M. These opens cover `Spec B`: they cover the maximal ideals and hence all their generalizations. By `(Sep)` and Bézout we may refine a finite such cover to a finite disjoint clopen partition (z110 BRAUER's argument for `V(g)`): idempotents separate distinct maximal ideals; by compactness each maximal ideal has a clopen neighborhood inside the desired open, since one can exclude the compact closed complement in the maximal spectrum. Refine finitely many of the neighborhoods by differences. Inclusion at the maximal ideals suffices here because on a clopen piece every prime is contained in a maximal ideal of the piece, itself maximal in B. Thus the sections can be glued. The same argument trivializes all line bundles on `Spec B`.

Apply (2) to `JV` and take V down to the identity. At each finite cyclotomic level the union of images in (2), **before** generating the subgroup, decreases to exactly the union for J. Indeed occurrence of a value is a closed condition on the compact set of pairs `(x,h)∈H²` with `x∈JV` and `h⁻¹xh∈H_i`. Use the finite intersection property, then finiteness of the value set to obtain stabilization. It follows that

```
    u_i(α) ∈ closed subgroup generated by ⋃_{h∈H} χ(J ∩ hH_i h⁻¹).      (3)
```

Map H to `(ℤ₂^×)^{s+1}` by the homomorphism λ which equals χ in coordinate i only on the free factor `H_i`, trivial on all remaining factors. In particular any element of a conjugate of `H_i` maps to the i-th axis. By (3), the compact image `λ(J)` contains the **individual axis vectors** with values `u_i(α)`.

**Conclusion.** Write `a=#{i:u_i(α)≠1}`. Then

```
                         |B^×/B^{×2}| ≥ 2^a.                            (4)
```

To see this, reduce λ to a sufficiently high *finite* level that all a nontrivial values stay nontrivial. Let C be the resulting image of H, C′ that of J. The finite abelian 2-group C′ has 2-rank at least a: take the order-two elements in those distinct cyclic axis groups. The C-torsor over S reduces over B to a C′-torsor, by the section argument for the quotient modulo C′. Its pushouts give an injection

```
                Hom(C′,𝔽₂) → H¹_et(B,𝔽₂).
```

Indeed over each local ring `B_M` the image on this torsor is just the original local image in C regarded inside C′: changing the choice of fibre point is harmless as C is abelian. These local images generate C′. Thus a nontrivial character cannot have trivial pushout at every M. Since 2 is invertible and `Pic B=0`, Kummer identifies the right side with the unit squareclasses. This proves (4). In particular mere dependencies in an abstract product of local images would not have sufficed: (3) is what separates the axes.

**If m is prime**, set `b=#{i:u_i(α)∉{1,−1}}`. Then its residue field has a free pro-2 Galois quotient on b generators. Indeed J now is the image of one absolute Galois group. Project each `H_i` by χ to `ℤ₂^×/{±1}≅ℤ₂`, using the corresponding factor in the free pro-2 product of `s+1` copies of `ℤ₂`, and kill the remaining factors of H. In the abelianization this recovers λ modulo signs. Hence the image of J has abelian image of `ℤ₂`-rank at least b, by the axis vectors. This image of J in the free pro-2 group is closed, hence free pro-2 of rank at least b, and maps onto the free pro-2 group on b generators. ∎

## 4. Explicit moduli

For ordinary even `c≥2` take `α=c−t`, `m=P−c^k`. It is positive, odd and prime to P, `S/(α)=R/mR` by evaluation, and `α` is a W-unit since `c^k−P` is odd. The actual signs at the two real places are − and +, respectively. We obtain

```
         u₀ = 1−c,       u₁ = 1+c,       u_i = 1+c^{2^{i−1}}  (i≥2),
```

by the cyclotomic polynomials. These are all different from 1. For `c≥4` they are also different from −1. This proves the two assertions of §0; the squareclass assertion even holds at `c=2`. In particular if M of `notes/z110/RISE.md` §2 holds (at most two unit squareclasses at every odd prime), **all** these moduli are composite. We do not assume M in (4).

The ranks are unbounded as ordinary s varies. One cannot conclude that the **same** moving modulus supports arbitrarily high ranks from this, nor use an internal nonstandard exponent s. A supply of many independent unit squareclasses on a ring need not even produce one field of high rank: ordinary squarefree numbers with many prime factors illustrate the distinction.

## 5. Signed splitting with moving factors

Here is the two-branch rule behind the initial question. Take `k=2`, `v=t`, `α=x+yv` with `x,y∈R` coprime, `m=|x²−Py²|` odd and prime to P. Then `y` is invertible modulo m for `m>1`. For an ordinary `N=2^r`, `r≥1`, suppose

```
      m = d₊d₋      (positive factors),
      −x/y is an N-th power modulo d₊,     x/y is an N-th power modulo d₋,
```

where the condition at 1 is empty. Then, **without coprimality of the factors**,

```
        odd(x₂±y₂) ≡ sign(x±y√P) d_±   (mod 2N).                       (5)
```

*Proof.* If m=1 use (1). Otherwise `S/(α)=R/mR` by `v↦−x/y`. In S we have

```
                 (α) = (α,d₊) (α,d₋).
```

At any maximal ideal containing α, `y` and v are units; thus `x−yv` is a unit too since it reduces to `−2yv`. So locally `(α)=(m)` and the equality follows; elsewhere all ideals are units. Write `J_±=(α,d_±)`; each has quotient `R/d_±R`, hence determinant norm `(d_±)` in A.

In `T_±=S[Z]/(Z^N∓v)` there is by hypothesis a section over `S/J_±`. As in §2, its kernel has relative norm `J_±` and by Picard divisibility can be written `(b_±) C_±^N` with `b_±` units over W. These algebras are 2-covers by the radical construction (or argue componentwise). Set `γ_±=Norm_{T_±/S} b_±`. At the *opposite* real point the extension has only complex factors, and at that dyadic point it specializes to `ℚ₂(ζ_{2N})`. Hence `u_1(γ₊)≡u_0(γ₋)≡1 (2N)` by positivity and local reciprocity. On the other hand

```
       Norm_{S/A} γ_± = d_± w^N e,        w∈K^×,   e∈A^×,
```

by taking ideal norms (invertible fractional ideals of A are principal). Here `e=±2^j P^l` for ordinary signed integers j,l by primality of 2 and P. The signed odd dyadic part of e is therefore 1. Taking the odd part divided by the actual sign on the norm yields `u₀(γ_±) u₁(γ_±)≡d_± (2N)`, since odd N-th powers are 1 modulo `2N`. As `α/(γ₊γ₋)` generates an N-th ideal power, (1) gives (5). ∎

**Example of the constraint.** When m is prime with at most two unit squareclasses and `m₂≠1`, FIBRES §6 puts its decomposition image in a conjugate of D. The two dyadic sheets of `v²=P` have `v=1,−1`; over +1 an N-th root of v exists, over −1 one of `−v` exists. Thus modulo m one of `v=−x/y` or `−v=x/y` admits the indicated root for every ordinary N with a common choice of sign (use that single conjugate, or the nested root conditions). Consequently one of the two signed odd parts in (5) equals 1 exactly. This also follows from (4). This rule does not manufacture roots modulo a general m.
