# z108 FIBRE — hostile verification of Hu, arXiv/Hexagon 2612.02171v1, and the k = 3 / R(n) transfer

```
Result: No gap found in Hu 2612.02171v1 §§1–7 (line-by-line, incl. Prop 3.2 and the moving-exceptional-locus device §§4–6);
        hence, CONDITIONAL on OAI26 Thm A (rational points) and Hu §§3–6: R(n), Σ_M R_M(n), signed R±(n) ≪_ε n^ε.
Label: Assessment (verification) + CONDITIONAL (the R(n) corollary; on OAI26 Thm A with K=Q, r=1, and on Hu §§3–6)
Scope: upper bounds only. No ES existence statement, no lower bound, no new theorem beyond a 5-line corollary of Hu's
       Thm 2.2 (credit: Hu; Thm A: OpenAI family 383). Internal single-model check; not refereed; no cross-reading of HU lane.
Review: none (cross-lab hostile review owed: deep/GPT on §§3–6 below)
Triage: RECORD (conditional, cross-review owed) for the R(n) upper side; otherwise DATA
STATUS delta: append to §1 "Upper side" row: "CONDITIONAL on OAI26 Thm A (Q-points; Lean statement kernel-replayed by
  Sutherland, faithfulness unaudited) and Hu 2612.02171 §§3–6 (internally checked, z108 `notes/z108/FIBRE.md`; cross-review
  owed): R(n), Σ_{M≥1} R_M(n) and the signed count R±(n) are ≪_ε n^ε. Upper side only."
```

Sources: `D/news/h2171.{pdf,txt}` (Hu, *Counting Egyptian fractions over all numerators via a truncated Vojta inequality*,
hexagon:2612.02171v1); `D/news/mitvojta` (Sutherland's verification page for family 383, updated 2026-12-12 21:39 UTC);
`/tmp/eslit99/TruncatedVojta.lean` (OpenAI challenge statement). D = `.pi/side-agents/campaign-z108` in the main checkout.

## 1. What Hu claims, and the dependency graph

* **Thm 1.1.** For fixed k, F_k(N) := Σ_{m ≤ kN} f_k(m,N) ≪_{k,ε} N^ε (f_k = #nondecreasing positive k-term representations).
* **Thm 2.2 (the engine).** U_k := {t ∈ G_m^k : Σ 1/t_i = 1, Σ_{i∈J} 1/t_i ≠ 0 for all nonempty J}. For wt(S) := Σ_{p∈S} log p ≤ B log H,
  A(H,S) := {t ∈ U_k(ℚ) : h(t_i) ≤ A log H, v_p(t_i) ≥ 0 ∀ p ∉ S} has #A(H,S) ≪_{k,A,B,ε} H^ε, uniformly in S. **Signs free.**
* **Cor 1.2.** log f_k(1,1) = o(2^k).
* External inputs: [OAI26] Thm A (Thm 2.1 there), Hironaka, BDPP duality, Mori's Hom-scheme dimension bound, Chevalley /
  fibre-dimension, Bézout, Bertrand. Everything else is in the paper.

Logical chain: Thm 2.1 + Prop 3.2 (psef of K_W+D, pole-only boundary) + §4 (minimal self-marked family, Lemma 4.1) +
§5 (relative small-diagonal blow-up, (5.2)–(5.4)) + §6 (prime p ≍ H^θ, congruence cluster, contradiction) ⟹ Thm 2.2 ⟹ Thm 1.1.

## 2. The external input pinned (what exactly suffices)

**Exactly what is used:** Thm A of OAI26 for K = ℚ, degree bound r = 1, i.e. the following for finitely many *fixed*
varieties W′ (depending on k, A, B, ε only):

> (TV_ℚ) X/ℚ smooth proper integral, D reduced normal-crossings divisor, A a big line bundle, M a proper model of X over
> ℤ[1/S₀], ε > 0. There is a proper closed Z ⊋ Supp D (independent of the height choices) with
> h_{K_X+D}(P) ≤ N^{(1)}_M(D,P) + ε h_A(P) + C  for all P ∈ X(ℚ) \ Z,  where N^{(1)}_M(D,P) = Σ_{p ∉ S₀, P̄_p ∈ closure(D)} log p.

Line-by-line match with the Lean challenge `OAI.NumberTheory.Vojta.truncated_height_inequality`
(`TruncatedVojta.lean` l.281): `Smooth π`, `IsProper π`, `IsIntegral X`; `HasNormalCrossings D` (étale-local, so SNC is a
special case; `Crossing` forces D reduced); `Big π A` is the usual h⁰(nA) ≫ n^{dim X} along a subsequence; `CountingModel`
= proper model over the S₀-integers; `count M D.support` counts each good prime once iff the (unique, by properness) extension
of P meets the **flat closure** of D (no vertical components — slightly cleaner than Hu's remark about removing bad primes);
for K = ℚ, r = 1, the field of definition is ℚ and `normalizedLogDiscriminant` = 0; `Weil` is a model-metrised Weil height
up to O(1); `∃ Z` precedes `∀ h_KD h_A`, so Z depends only on (X, D, A, M, r, ε). So Hu's Thm 2.1 is literally the
K = ℚ, r = 1 instance. No effectivity is used.

**Verification status of that input** (`D/news/mitvojta`): Sutherland's page, commit 0a7d702ba75d, Lean v4.34.1: sandboxed
build pass; `#print axioms` = propext, Classical.choice, Quot.sound only; leanchecker and lean4lean replay 1789/1789
modules; con-leche/con-ron `--compare` accept; **`lake comparator` (v4.36.0) rejects** with "Const does not match" on an
auxiliary instance-proof (`IsOrder._proof_3`: `IsLocalRing F` proved by different routes) — by proof irrelevance not a
statement difference. Sutherland's caveat stands: whether the Lean definitions say what the manuscript (and Vojta's
conjecture) say is *not* settled by these checks. Note TV_ℚ implies abc; it is not peer reviewed.
*(Update to `notes/z99/LIT_UPDATE.md` l.74, which says Thm A lies "outside the four abc challenges checked by Sutherland":
the separate family-383 page now records a kernel replay of the TruncatedVojta challenge. LIT_UPDATE is a note, not a
master file; no master file quotes it on this point — `git grep -i vojta` on STATUS/FRONTIER/WAVES is empty.)*

Definitional points I checked in the Lean statement and found unproblematic for Hu's use: D must be reduced NC (Hu's D, D′
are reduced SNC); Z ⊇ D.support (Hu includes it); the bigness of π*L (pullback of a big bundle under a birational
morphism is big). Not audited: the Hermitian-metric/`Weil` definitions and the `logCanonicalBundle` epsilon-choice in full
generality (they look standard; this is the residual "faithfulness" risk).

## 3. Line-by-line verification (no gap found)

**§1–2, deduction Thm 2.2 ⟹ Thm 1.1.** Scaling identity (1.3) F_k(N) = Σ_{a∈R_k(N)} τ(gcd a) correct (x_i = a_i/m, m | gcd).
Height bound L_{j+1} ≤ kL_j², a_i ≤ k^{2^{k−1}} N^{2^{k−1}} correct; t_i = a_i/N ∈ U_k (positivity ⟹ no vanishing subsum), poles
only at p | N, wt ≤ log N. ✓.

**Lemma 3.1** (finitely many (f_i) ∈ ∏H⁰(O(P_i)) with Σ1/f_i = 1, f_i(z) = c_i, c ∈ U_k(F)). The scheme S ⊂ ∏P(V_i ⊕ F) is
closed (equations multi-homogeneous in a basis of H⁰(O(ΣP_i)), using P_i ≥ 0). At an F-point: F_i ≠ 0 (else s_i c_i = 0 ⟹
s_i = 0, excluded); dividing by ∏F_j and evaluating at z gives 1 = Σ_{i∈I} 1/c_i, so I = [k] by c ∈ U_k. Hence S lies in
the affine chart {all s_i ≠ 0}; proper + affine ⟹ finite. ✓ (Valid in every characteristic.)

**Prop 3.2** (K_W + D psef for any smooth projective W birational onto a subvariety of U_k^q, D = reduced pole divisor).
BDPP reduces to (K_W+D)·C ≥ 0 for curves C → W through a point of W₀ (where Φ is an isomorphism onto its image, W₀ ∩ D = ∅).
Spread out, reduce to F_Q̄; f_a := f∘Fr^a fixes z; Mori: dim_{[f_a]} Mor(C,W; z ↦ f(z)) ≥ −Q^a deg f*K_W − g·w (valid for
inseparable f_a; only χ is used). Imposing (f′)*D ⊇ J := f_a*D costs ≤ deg J = Q^a deg f*D equations (zero locus of a section
of a rank-deg J bundle; Krull), and degree constancy on connected H upgrades ⊇ to =. If deg f*(K+D) < 0 the locus is
positive-dimensional, but every member has Φ_i∘f′ ∈ H⁰(C, O(MJ)) with fixed values at z ∉ Supp J and satisfies the row
equations: finitely many by Lemma 3.1; Φ∘f′ determines f′ via Ψ on W₀ and separatedness. Contradiction. ✓
Sanity checks: (i) a complete curve through W₀ missing D would make Φ constant on it — consistent with the claim
(K+D)·C ≥ 0 even for interior (−1)-curves (they cannot meet W₀); (ii) for q = 1 the explicit model of §4 below has K+D ~ 0.

**§4 (moving exceptional locus) and Lemma 4.1.** Admissible (ℓ, B₀, T): marked rows b_H ∈ B₀(ℚ) ∩ A_H^ℓ with
#(A_H ∩ T_{b_H}) ≥ H^η on a subsequence. Lexicographic minimum of (d, e) = (max geometric fibre dim, dim B₀) exists;
d ≥ 1 by the uniform Bézout bound for 0-dimensional fibres; the refinement to B₀ smooth, T → B₀ smooth of pure relative
dimension d, cut out by G = g(b)h(b,t) keeps (d, e) by minimality. Lemma 4.1: base j = 0 — b_H ∈ R infinitely often would
give an admissible family with base dim < e. Step — P = {u : dim R_u ≥ d} is constructible with dim P ≤ dim R − d (fibre
dimension), so the induction hypothesis kills prefixes in P; for prefixes ∉ P, a prefix with ≥ H^β fibre points would give
the admissible family (ℓ+j−1, U_k^{ℓ+j−1} \ P, R) with fibre dim ≤ d−1, contradicting minimality of d (any ℓ is allowed; the
new subsequence is a subsequence of the original, which is how admissibility is defined). Hence ≤ H^{o(1)} per prefix and the
bad proportion is ≤ H^{o(1)}/#C_H → 0. **Order of quantifiers is right:** R = Z is fixed (after r, α, all resolutions) before
the H-dependent prime p and class C_H are chosen. ✓ This is the step that defeats moving lines/curves whose coefficients grow
with H (they become fibres of a fixed family over marked actual solutions, which keep the height and pole-prime bounds).

**§5.** W° = T ×_{B₀} ⋯ ×_{B₀} T smooth of pure dim e + rd; ℚ-components disjoint; a component with a ℚ-point is geometrically
integral. V∩Δ° is open-closed in Δ° ≅ T, codim c = (r−1)d. (5.2) K_{W′}+D′ ≥ π*(K_W+D) + (c−1)E: E's generic point lies
over V where the blow-up is ordinary (discrepancy c−1, E ⊄ D′); for any other exceptional F, π*ω has at most a simple pole
and only if F ⊂ D′ — the standard log-discrepancy ≥ 0 of a log-smooth pair. ✓ (5.3) N^{(1)}(D′,P′) ≤ wt(S_H)+O(1): only
the direction "P̄′_p ∈ closure(D′) ⟹ some coordinate has a pole at p ⟹ p ∈ S_H" is needed, and it holds after spreading out
Φ_i∘π. ✓ h_{K_W+D} ≥ −αh_L − O(1) off a fixed closed set (psef + big = big; base change of a section from ℂ to ℚ). ✓
Height chain → (c−1)h_E(P′) ≤ (B+1)log H + O(1) with 2αAk(ℓ+r) < 1. Normalisations: h(a/b) = log max(|a|,|b|),
h_L = Σ_coords h + O(1), N^{(1)} unnormalised for ℚ (matches Lean's division by [F:ℚ] = 1). ✓

**§6.** G(b_H,t) has height ≤ C₁ log H so ≤ N₁ primes ≥ H^θ divide it; ≤ N₂ = ⌊B/θ⌋ such primes lie in S_H; M ≥ 2N₁+N₂+1 dyadic
Bertrand primes, averaging gives p ∉ S_H, p ∤ M₀, H^θ < p ≤ 2^M H^θ, with ≥ half of the rows G-good; pigeonhole over p^k
classes gives #C_H ≫ H^{η/2}. Lemma 4.1 gives P ∈ {b_H}×C_H^r \ Z. P and P_Δ = (b_H,t₁,…,t₁) are ℤ_p-points of the affine
model (G a unit), have equal reduction, hence lie in the same open-closed component V (so V is one of the treated ones —
no geometric irreducibility of fibres needed). P′'s reduction lies on E, so h_E(P′) ≥ log p − O(1) ≥ θ log H − O(1);
(c−1)θ > B+2 contradicts (5.4). ✓

**§7.** Lemma 7.1 (Curtiss–Soundararajan) and the fixed-tail truncation are correct; Cor 1.2 needs only F_s(N) ≤ C_s N. ✓

**Presentation-level remarks (not gaps).** (a) "Z containing Supp D" is used but harmless. (b) In §5 the blow-up of the
closure of V∩Δ° can be singular outside V and (π*D)_red is genuinely non-SNC over Δ̄ ∩ D (explicit in §4 below), so the
"log resolution away from V" is necessary, and Hu does it. (c) The paper's own AI statement: generated with GPT-6.3,
rewritten with Gemini; author "has not independently verified the proof in full". (d) The deep inputs Hironaka/BDPP/Mori are
standard; Prop 3.2 is the only novel geometry and I found it sound.

**Verdict.** Assessment: Thm 2.2, Thm 1.1, Cor 1.2 are correct *conditional on TV_ℚ*, as far as one hostile internal read can
establish. The single load-bearing risk is TV_ℚ itself (abc-strength; Lean-replayed, faithfulness and manuscript unrefereed).

## 4. k = 3 explicitly: what can and cannot be simplified

**Explicit compactification.** In s_i = 1/t_i, U_3 ⊂ P² = [s₁:s₂:s₀] with s₃ := s₀−s₁−s₂; U_3 = {s₀s₁s₂s₃ ≠ 0, s_i+s_j ≠ 0}.
t_i = s₀/s_i is undefined only at q₁=[0:1:0], q₂=[1:0:0], q₃=[1:−1:0] (on L_∞). X̃ := Bl_{q₁,q₂,q₃}P²; then Φ: X̃ → (P¹)³ is a
morphism, the pole divisor of t_i is the strict transform L̃_i of {s_i = 0} (q_i ∈ L_i only; E_i ↦ P¹ under t_i), and
D := L̃₁+L̃₂+L̃₃ is SNC (pairwise transverse at [0:0:1],[0:1:1],[1:0:1], away from the q's). Each q_i lies on exactly one L_j, so
K_{X̃}+D = π*(K_{P²}+L₁+L₂+L₃) = π*(−3H+3H) ~ 0: the pair is log Calabi–Yau, with π*(ds₁/s₁∧ds₂/s₂)-type log form; L̃_∞ (the
zero locus of all t_i) is *not* boundary — this is why numerator primes are invisible.

**Branch d = 2 (no concentration on moving curves) — fully explicit, no Prop 3.2.** W = X̃^r, D_r = Σ_j pr_j*D (SNC),
K_W + D_r ~ 0 exactly, so the psef/big-section step disappears (h_{K_W+D_r} = O(1)). Blow up the small diagonal Δ ≅ X̃
(codim 2r−2, discrepancy c−1 = 2r−3); near Δ∩D_r, with y_j the local equation of D on factor j and β_j normal coordinates,
y₁ and y₁+λβ_j share a differential at λ = β = 0, so (π*D_r)_red is not SNC there and a log resolution over Δ∩D_r is
required ((5.2) survives by the log-discrepancy argument). Model: the affine surface t₁t₂+t₁t₃+t₂t₃ = t₁t₂t₃ with
G = t₁t₂t₃(t₁+t₂)(t₁+t₃)(t₂+t₃) invertible; it is smooth on U_3 (∂/∂t₁ = t₂+t₃−t₂t₃ = 0 would force 1/t₁ = 0). This yields:

> **Explicit repulsion lemma (k = 3; CONDITIONAL on TV_ℚ).** For r ≥ 2, δ > 0 there are a proper closed Z_r ⊊ X̃^r and C such
> that for all S, all r rows t^{(1..r)} ∈ U_3(ℚ) with poles only in S and all primes p ∉ S, p ∤ M₀, with G(t^{(j)}) ≢ 0 and all
> rows congruent mod p, and (t^{(j)}) ∉ Z_r: (2r−3) log p ≤ wt(S) + δ Σ_j h(t^{(j)}) + C.

Together with Lemma 4.1 for (d,e) = (2,0) and §6 this proves Thm 2.2 for k = 3 *under the extra hypothesis* H₁: "no fixed
constructible family of curves over marked rows carries ≥ H^η points of A_H on a fibre". **Branch d = 1 (moving curves)
cannot be made explicit:** W is a compactified fibre power, over an unknown base B₀ ⊂ U_3^ℓ, of an unknown curve family, and
psef of K_W + D there is exactly Prop 3.2 (the base B₀ contributes, so curve-level Lemma 3.1 alone does not suffice). So the
"simpler standalone transfer" for k = 3 removes Prop 3.2 only in the generic branch; the moving-curve branch needs Hu's §3–§4
in full. I see no shortcut via R(n)'s extra integrality (t₂, t₃ ∈ ℤ only removes boundary contributions, which were already
bounded by wt(S)).

## 5. Transfer to R(n), R_M(n) and signed counts

**Proposition T (CONDITIONAL on TV_ℚ and Hu §§3–6).** Let n ≥ 2, M ≥ 1. Put R_M(n) = #{(a,b,d) ∈ ℕ³ : Mabd − a − b = n}
(R = R₄, FRONTIER §2.1) and R^±(n) = #{(u,B,C) ∈ (ℤ∖0)³ : 4uBC − u − B = n}. Then R(n) ≤ R^±(n) ≪_ε n^ε and
Σ_{M≥1} R_M(n) ≪_ε n^ε.

*Proof.* Map (u,B,C) ↦ t = (4uBC/n, 4BC, 4uC). Then Σ1/t_i = (n+u+B)/(4uBC) = 1. Vanishing subsums need t_i = −t_j:
u = −n gives B(4nC+1) = 0 and B = −n gives u(4nC+1) = 0 (impossible); B = −u gives n = −4u²C, impossible for n ≢ 0 (4) —
in particular for the odd n of FRONTIER §2.1; if 4 | n, drop these ≤ τ(n) triples. Poles of t only at p | n. From
4|u||B| ≤ |n+u+B| one gets (4|u|−1)(4|B|−1) ≤ 4n+1, so |u|,|B| ≤ n and |4uBC| = |n+u+B| ≤ 3n; every h(t_i) ≤ log 3n.
Injective: u = t₁n/t₂, C = t₃/(4u), B = t₂/(4C). So R^±(n) ≤ #A(4n, {p | n}) with k = 3, A = B = 1, and Thm 2.2 applies.
For R_M: t = (Mabd/n, Mbd, Mad) ∈ U_3 (positive entries), poles | n, Mabd = n+a+b ≤ 4n (from (Mbd−1)a = n+b etc.);
t determines a = t₁n/t₂, Md = t₃/a and b = t₂/(Md), so Σ_M R_M(n) ≤ Σ_{t∈A(4n,{p|n})} τ(t₃/a) ≪_ε n^ε. ∎

Equivalently R(n) ≤ f_3(4,n) ≤ F_3(n) (`PARITY_AUDIT.md` Lemma 2.1′) gives the positive case directly from Hu Thm 1.1; the
corollary is Hu's, not ours. Comparison: unconditional record R(n) ≪ n^{6801/21497+ε} (STATUS §1). Replayed check
(`data/z108/fibre/signedR.txt`): for n ∈ {5,13,101,1009,2521,7561,10009,30031} the map is injective, lands in U_3 (no
vanishing subsum), poles divide n, max h(t_i)/log 3n ≤ 0.93 (n=30031: 0.929); e.g. n = 30031: R = 16, R^± = 104.

## 6. Signed extension

Hu's Thm 2.2 is already signed. Moreover signed nondegenerate representations are automatically finite with polynomial
height, so no height cap is needed: if Σ_{i≤k} 1/x_i = m/N ≠ 0 with no vanishing subsum, the largest |1/x_1| ≥ |m/N|/k, and
the remainder m/N − 1/x_1 = m′/N′ is nonzero (it is a complementary subsum), N′ ≤ kN·N; inductively all |x_i| ≤ (kN)^{2^k}.
Hence (CONDITIONAL as above) the signed analogue F_k^±(N) := Σ_{0<|m|≤kN} #{signed nondegenerate reps of m/N} ≪_{k,ε} N^ε,
and for ES: the number of signed nondegenerate (x,y,z) with 4/n = 1/x+1/y+1/z is ≪ n^ε. Without nondegeneracy it is infinite
(1/x + 1/(−x) + 1/y). Signed counts bound positive ones; they do **not** produce positive solutions.

## 7. Self-attack and numerical probes

* **Could Thm 2.2 be false?** k = 2: points are t₁ = 1+u, t₂ = 1+1/u with u an S-unit, count = #S-units of height ≤ H^A =
  Ψ-type count with y ≍ log H, which is H^{o(1)} — consistent, and shows wt(S) ≤ B log H is sharp-ish (wt ≍ (log H)^{1+δ} would
  give H^{c}). Signed k = 3 families tried (λ = 1/m with m−1 an S-unit; a = N + j, j | N²) all give H^{o(1)}.
* **Toy check of the repulsion mechanism** on G_m^r (S-units, K+D = 0): the curves (u^{a₁},…,u^{a_r}) through (1,…,1) collide
  mod every p | 2^m − 1; TV forces only those with Σ|a_i| < (r−2)/ε into Z — consistent, and shows why the ε h_L term (and
  Hu's choice 2αAk(ℓ+r) < 1) matters.
* **r = 2 repulsion probe** (`scripts/z108_fibre_pairs2.py`, N ≤ 150, pairs of sorted solutions of 1/a+1/b+1/c = 1/N with
  no shared coordinate and both heights ≥ 6): g* = ∏_{p ∤ N∏a_i a′_i} p^{min v_p(a_i−a′_i)} (a lower bound for e^{h_E}) versus TV's
  prediction log g* ≤ log rad N + δ(h+h′) + C off Z. Largest ρ = (log g* − log rad N)/(h+h′) ≈ 0.19 at heights ≈ 10–18; the raw
  maxima log g*/log N ≈ 1.15 come from pairs with a fixed point t′ = (3,3,3), (5/2,5/2,5) etc., i.e. from U_3×{pt} ⊂ Z.
  **No tension, but also no power:** heights are far too small for an asymptotic test (DATA).
* **ES relevance (FRONTIER §4).** This is an upper-bound mechanism (Vojta forbids points; it never creates them). It passes
  the F-screens vacuously: an upper bound is true at every zero of `data/z58/screens` (14 star-prime zeros, 38 G* zeros, 12 R₈
  zeros, 285 composite zeros) and at odd squares (R(m²) = 0). An n^ε pointwise bound plus the known mean Σ_{p≤x}R(p) only gives
  ≥ x^{1−ε} solvable primes — weaker than existing almost-all results. No existence consequence; not CLAIMED anything.

| screen | file | status |
|---|---|---|
| F1 star-prime zeros (R(p)=0) | `star_prime_zeros.txt` | consistent (0 ≤ n^ε) |
| F2 G* zeros | `gstar_zeros.txt` | consistent |
| F3 R₈ zeros | `r8_zeros_1e10.txt` | consistent |
| F4 composite zeros / odd squares | `composite_zeros_le8e6.txt` | consistent; upper bound only, T1 irrelevant |

## 8. Open items / what would change the verdict

1. Cross-lab hostile review of §3 above, especially Prop 3.2 (Frobenius + BDPP; novel) and Lemma 4.1's minimality bookkeeping.
2. Faithfulness audit of the Lean `Weil`/`Hermitian`/`count` definitions vs Vojta's N^{(1)} (the only external risk).
3. Quantitative versions (η ≍ 1/log log H) would need r → ∞ with control of Z and O(1) — Hu §7 says so; not attempted.

## Replay

```
uv run --offline --no-project --with sympy python scripts/z108_fibre_pairs.py 150      # raw r=2 maxima (fixed-point pairs)
uv run --offline --no-project --with sympy python scripts/z108_fibre_pairs2.py 150 6   # -> data/z108/fibre/pairs_r2_N150.txt
uv run --offline --no-project python scripts/z108_fibre_signedR.py 5 13 101 1009 2521 7561 10009 30031  # -> signedR.txt
```
Dependencies: Python 3 + sympy (factorint only). Runtime a few minutes, < 200 MB.
