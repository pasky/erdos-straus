# REVIEW — TRANSFER at `8d8acef0d`, focus §7 (hostile, Opus, cross-lab)

Reviewed: `git show 8d8acef0d:notes/z133/TRANSFER.md`, diff `4acf2e0af..8d8acef0d`. The diff touches only the note: §0
lines and the new §7, no scripts or data. Context read: TWODIC at `be5d0ade6` (§§1–5) and the earlier TRANSFER and TWODIC
reviews (`REVIEW_TRANSFER_OPUSC/D`, `REVIEW_TWODIC_OPUSD`).

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §7. §7.4 (rigidity) and §7.5 (finite-depth contradiction)
are correct as stated, and their quantifiers are in the right order. All fixes below concern form, labels and scope. One of
them is substantive for interpretation: the obstruction is created by the sensor choice (12), and the note should say so.
**No CLAIMED proof or disproof of ES. ES remains open.** STATUS delta: none (agree).

Triage: **METHOD-CX**. This is a counterexample to the inference "local Kummer matching at every place, plus a class-four
outer action, ⇒ a deep lift". It is better described that way than as BARRIER-SCOPED. It takes one FRONTIER §6 line,
**merged** with the existing TWODIC/TRANSFER-§6 point-pushing line, since the root cause is the same: a single-edge
displacement with auxiliary support. WAVES line otherwise.

## 1. Line-by-line checks of §7

| item | how checked | result |
|---|---|---|
| Theorem: scope and quantifiers. The tuple is fixed first, then a, then every section σ′ fails | by hand | SOUND (see §2) |
| §7.1 reductions mod Q: h₀→(p+k)/k, h₁→k/(k−p), h_r→y+1, h_R→1/(1−y). Exact forms h_R=x/[y((w−1)x−1)], h_s=xy/Q^E, w−s=Q^E/(xy) | sympy, symbolic in k,p,h, with Q^E a symbol | SOUND |
| §7.1 five polynomial conditions in Q. Constant terms h²p(p+k), h²kp, p, −p(ph−1), hp, all nonzero. Roots simple off ℓ∣E·c₀c₁ | sympy plus hand | SOUND |
| §7.1 valuation rows. ℓ at −y/(y+1), −y, 1/w, 1/(w−1) is private to h₀,h₁,h_r,h_R. ℓ at x=0 gives odd valuation on all five. Triangular, rank 5. w,1−w are separated by p and the odd nonsquare p−k | by hand | SOUND. This repairs the REVIEW_TWODIC_OPUSD F1 gap (exact h₀,h₁) |
| §7.1 Q mod g: (−p/k / g)=+1, E-th powers = squares since gcd(E,g−1)=2. Choosing the root with (Q/g)=+1 gives (g/Q)=−1 | by hand | SOUND |
| §7.2 L normal: α↦−α multiplies U by (γ/(α−1))², β↦−β by ((β−1)/δ)² | by hand; toy replay (S=7/5, w=3/11): U's character mod a is independent of all four root choices at every split a<20000 | SOUND |
| §7.2 U∉M², Gal(L/ℚ) nonabelian with Gal(L/M)=[G,G]=⟨ε⟩ central, exponent 4, L∩ℚ(μ_{2^∞})=ℚ | by hand (σ_α, σ_γ commutator acts by −1 on √U); toy: 70 vs 61 square/nonsquare among split primes | SOUND |
| (13) holds for every root choice; collisions are finitely many | by hand | SOUND |
| §7.3 f_{4j} has image ε (exponent 4) and χ=λ. (d−1)²=0 on D. P_j has binomial degree ≤3 and vanishes at j=0,4,8,12 | by hand | SOUND |
| §7.3 Lagrange: 128P₁ = 77P₀+77P₄−33P₈+7P₁₂ | exact replay on C(j,0..3); coefficients 2-integral, and 128 is needed (ℓ₁,ℓ₂ have exact 2-denominator 128) | SOUND |
| §7.3 8·128·2=2048, E=2·2048·16=2¹⁶, §4 lift unchanged (v₂(a²−1)=3) | by hand | SOUND |
| §7.3 local matching: at Q, (−g/Q)=+1 gives κ_Q(s−w)=Eκ(Q). At a, tangent at w (all h_z ∈ M split). Disjunctions in (2): second at Q, first at a | by hand | SOUND |
| §7.4 rigidity | by hand, see §2 | SOUND |
| (14): z₀=±Q^EΠa^{e_a} in ℤ₂-completed S-units, zero at 2 ⇒ E·log Q+Σe_a log a=0. v₂(log a)=2 for a≡3 (8) | hand; replay of v₂(log₂ a)=2 for a=3,11,19,27,43,1000003 | SOUND |
| §7.5 lift to Y²=T₀ at base α. Y−1 is a unit on X₀. Pushforward to t=(Y−β′)/(1−β′) is an open immersion, so H↠P | by hand | SOUND |
| §6 finite version at n=18: orbit lengths of i↦qi+b mod 2^18, b odd, q≡3 (8), all divisible by 2^17 | full replay for (q,b)=(3,1),(11,5),(19,3),(1000003,7): min v₂(length)=17 | SOUND |
| Depth: b=18+17·262145=4,456,483, d=1+2b=8,912,967. Core index ≤2^{1+2b}, class ≤2b. Y−1 mod 2^18 needs 2n+1=37≤d | arithmetic replay plus hand | SOUND |

## 2. The two sharpest claims, stressed

**§7.4.** Precise form: fix d∈ℕ∪{∞}, a rational base point and rational punctures over ℚ, and the ℓ=2 setting. Take any
continuous section σ′ of `(Π₀/Γ_{d+1})⋊G_ℚ`, with any ramification. Suppose its abelian classes equal the seed's and its
restriction to G_{ℚ₂} is conjugate to the seed's by some π. Then σ′ is globally conjugate to the seed, by the **same** π.

The proof runs as follows. Conjugating by π makes the displacement δ literally trivial on G₂.
* j=1: δ₁=(g−1)v with v∈(⊕ℤ₂(1))^{G₂}=0.
* j≥2: δ_j|I_q is a homomorphism, and στσ⁻¹=τ^q gives (q^j−q)δ_j(τ)=0 in a torsion-free module. Wild inertia contributes
  nothing. Hence δ_j factors through G_{ℚ,{2,∞}}. It then factors through the maximal pro-2 quotient, because
  ℤ₂(j)⋊ℤ₂^× is pro-2 and the kernel N admits no nonzero G-equivariant Hom(N,ℤ₂(j)). G₂ surjects onto that quotient by
  Frattini, since ⟨−1,2⟩ injects into ℚ₂^×/□. So δ_j=0.

Every step checks. I also ran a consistency check: applied to TWODIC's own class-three section, §7.4 predicts that the
∧²H₀-part of the interpolated T-class vanishes. It does: H¹(ℚ_Q,ℤ₂(2)) has order 8 and is killed by 2048. No conflict.

The result is specific to ℚ (more generally, to fields whose decomposition group at the dyadic prime generates the maximal
pro-2 quotient unramified outside 2,∞). The note calls it a "general observation" without listing these hypotheses (fix
4).

**§7.5.** The order of quantifiers is right. The tuple, and hence z₀, is fixed by the construction. (14) then picks one a
with v₂(e_a)≤16. Every σ′ fails at that a.

* The conjugation subtlety is harmless. δ″=πδ′(gπ)⁻¹ stays in H, because Galois acts trivially on Π/H.
* The choice of root α versus −α is covered, since (13) holds for every root choice.
* §6's base point −1 versus t(α) is a transport by an étale path, with unit constants.
* The step "Y−1 character = κ_a(α−1) mod 2^18" is valid at depth ≥37.
* B_{β′} is a nonsquare unit at a≡3 (8), so b is odd and T∈H_N. Both signs give 2^17 | v_a(A_{β′}). Their sum is e_a,
  which contradicts (14).

Consistency with the positive half: the constructed section lives at depth 3, and the smallest depth this test can see is
about 15 (n=2), so there is no clash. The full local section at a (tangent at w) evades the test as it should, because its
Y−1 character is κ_a(±β−1). So the obstruction is genuinely global (§7.4) against local (§6).

**Plausible failure points probed, none fatal.**
* Exactness of the classes: the abelian classes are full ℤ₂-classes at every finite depth.
* "Any extra primes": §7.4 handles every odd q.
* Is z₀'s support exactly {Q}∪A? Yes, because the localization is zero at the old places, so no other log q terms enter
  (14).
* Does the depth-d section induce the test quotient? Yes: Γ_{d+1}Π lies in a G_a-stable kernel.

## 3. Required fixes, by location

1. **§7 Theorem line and §7.3 opening.** "§5's interpolation idea" and "the change to §5.2" mean **TWODIC §5.2**.
   TRANSFER §5 is the unrelated moving-prime lemma, and TRANSFER has no §5.2. Say "TWODIC §5.2" explicitly.
2. **§0.** Give §7 its own label and split the dependencies:
   * Positive half: PROVED rel. TWODIC §§1–4 at `be5d0ade6` plus the TWODIC §5.2 variant restated in §7.3, and the
     classical inputs.
   * Obstruction (§7.4–7.5): PROVED rel. classical inputs only (étale dictionary, prime-to-q good reduction, Chebotarev
     not even needed), given z₀'s listed properties: support {Q}∪A, v_Q=2¹⁶, zero at 2 and at the old places, sensors
     satisfying (12).

   Set `Review:` to point to this file. Earlier review fixes are still unapplied at this commit: OPUSD fixes 1–3
   (Review/Inputs line, §4 wording, §5 Scope) and OPUSC fixes 1–3 (h_∞ at every precision in §5, §6's forced-failure
   families and METHOD-CX). Apply them or record why not.
3. **§7, after the Theorem (substantive scope).** State the root cause as a lemma. For any global moving-point section of
   depth ≥2b(n)+1 whose five non-w classes equal the seed's and which matches the seed at 2,
   `v_a K(S−w) ≡ 0 mod 2^{n−1}` at **every** prime a≡3 (8) outside the bad set with Frob_a(L)=ε. At full depth this means
   K(S−w) is unramified at all ε-primes.

   Then say plainly that (12) puts **all** auxiliary support on ε-primes, so the obstruction is engineered by the sensor
   choice. With sensors having Frob_a(L)=1 this test gives nothing. §7 therefore does **not** show that TWODIC §5's own
   section (sensors only split in H) fails to extend. Change the triage to METHOD-CX, merged with the TWODIC line.
4. **§7.4.** List the hypotheses of the "general observation": base ℚ, ℓ=2, rational punctures and base point, and the
   key input G_{ℚ₂}↠G_{ℚ,{2,∞}}(2). Add that it fails over fields with several dyadic primes, or where dyadic decomposition
   does not generate. Say that the conjugating element is the one at 2 (fixed embedding), with no further conjugation.
5. **§7.5.** Add one sentence each:
   * work with the globally conjugated σ″, noting δ″∈H because Galois acts trivially on Π/H;
   * (13) for all root choices makes the sign of α irrelevant;
   * §6's base point −1 is reached by path transport from t(α).
6. **Theorem bullet 2 (optional precision).** The gap between depth 3 (exists) and d (impossible) is not analysed. The
   test bites once 2n+1 and 2b(n)+1 ≤ depth, with n=v₂(e_a)+2. Say that intermediate depths are unknown.
7. **Links.** `TWODIC.md` is a dead relative link at `8d8acef0d`, because `be5d0ade6` is not an ancestor and
   notes/z133/TWODIC.md is absent. Either keep the commit pins (already present) and make sure both land together, or
   link the pinned blob.
8. **Priority.** Add "no priority claim; Wickelgren's lower-central-series and Massey obstructions for punctured lines, and
   Hoshi's pro-p sections, not checked". The §7 phenomenon (local Kummer data fine, higher nilpotent global obstruction)
   is of that family.

## 4. Coverage

* **Hand-checked:** all of §7 (7.1–7.5 and the depth check), the §6 finite version as used in §7.5, and the TWODIC §2/§5.2
  steps reused in §7.3.
* **Replayed:** `uv run --offline --no-project --with sympy`, `ulimit -v 2000000`, `timeout 45`, scratch
  `/tmp/rtransferf.0VfgsB`, one process, each run under 45 s:
  * the Lagrange identity at 0,4,8,12;
  * orbit 2-adic lengths mod 2^18 for 4 (q,b) pairs;
  * v₂(log₂ a)=2 for 6 primes;
  * the b,d arithmetic;
  * a toy check of §7.2 root-choice invariance and the 50/50 split;
  * the §7.1 symbolic identities, reductions and constant terms.
* **Not checked:**
  * an actual instance of the §7.1 data (Q^{65536} and the five Schur primes were not constructed);
  * TWODIC §§1–4 beyond what §7.3 reuses (reviewed elsewhere);
  * GLN/Lean semantics (§2);
  * §§1–5 of TRANSFER beyond the earlier reviews;
  * the literature and priority.
