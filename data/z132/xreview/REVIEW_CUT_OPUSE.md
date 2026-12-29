# REVIEW_CUT_OPUSE — hostile cross-lab review of z132 CUT §5 (Opus, of Astra work)

Target: `notes/z132/CUT.md` at `719a88c07`; diff `1d6fdf7ac..719a88c07` is only CUT §5 (+20 lines). No scripts/data in the diff.
Reviewer: Claude Opus (side agent z132-rcute). Scope: **§5 only**, plus the §1 facts it consumes ((1), level k₁ of (2)).

**Verdict: ACCEPT-WITH-FIXES** (form/clarity only; no mathematical error found). Triage NULL unchanged; STATUS delta none is correct.
No CLAIMED proof; §5 explicitly does not close the §4 gap and I agree.

## 1. Line-by-line check of the §5 lemma

* **Residues mod 4g.** From (1), every q ≡ −P⁻¹ mod 4g, and units mod 4 or 8 square to 1, so even-subset products ≡ 1 (lie in
  G) and m₀ = P·q^{odd} ≡ Pq ≡ −1 mod 4g. Hence −1/m₀ ≡ 1 mod 4g lies in G. ✔. |G| = φ(4gB′)/φ(4g) ≤ B′ ≤ 2Y′ (also for even B′). ✔
* **Sizes.** N = 2^(⌈2V⌉−1) > e^V = Y′ once V > 1.8. ✔. Products of ≤⌈2V⌉ primes ≤ 64X: log ≤ (2V+1)(l+4.2) ≤ 5lV for l,V large
  (V ≥ l). ✔ So every nonzero difference |A−B| ≤ exp(5lV) and lies in the range of Δ.
* **Collision count.** Off-diagonal pairs: B′ | A−B, ≤ Δ such B′ per pair ⇒ ≤ ΔN²; diagonal ≤ (Y′+1)N ≤ 2Y′N ≤ 2ΔN² (uses N>Y′).
  Total ≤ 3ΔN². ✔ Cauchy: r residues ⇒ ≥ N²/r collisions. Per block ≤ 24ΔY′/J bad B′; summed ≤ 24ΔY′ (B′,block) pairs;
  B′ with ≥ J/2 bad blocks ≤ 48ΔY′/J. ✔ (implicit constant 48).
* **Kneser.** Multi-set form |ΣA_i| ≥ Σ|A_iH| − (J−1)|H|, H = stab(ΣA_i). If |H| < 4Y′/J, each of ≥J/2 good blocks contributes
  > 4Y′/J, total > |H| + 2Y′ > |G|. ✔ So |H| ≥ 4Y′/J, [G:H] ≤ J/2. 1 ∈ S ⇒ H ⊂ S; −1/m₀ ∉ S ⇒ ∉ H ⇒ [G:H] ≥ 2. ✔
* **Pair condition.** With c_i = #H-cosets met by A_i: |S|/|H| ≥ 1 + Σ(c_i−1) and |S|/|H| ≤ [G:H]−1 ⇒ #{blocks ⊄ H} ≤ [G:H]−2
  (the note says ≤[G:H]−1: true, slightly weaker). So ≥ J−[G:H]+2 ≥ J/2+2 blocks lie in H; A_i ⊂ H ⇔ all pair products in H since
  even subsets are disjoint unions of pairs. ✔ The "joint obstruction" reading (one H for all blocks) is correct.
* **Δ bounds.** Primes: ≤ 5lV/V = 5l prime B′ > e^V divide u. ✔ Ω(B′) ≤ k: ω(u) ≤ 5lV/ln2 < 8lV, multisets ≤ (1+ω)^k. ✔ Rough
  (factors ≥ e^{V/w′}): ≤ 5lw′ primes, Ω(B′) ≤ w′(1+ln2/V) ≤ 2w′. ✔ "Absolute exception, no density factor": correct and important.
* **Application.** If m ≡ −1 mod 4gB′ then gB′ | H=(m+1)/4. I re-derived level k₁ of (2): m | p+4H²b²/g from 4H≡1, F≡0 (m odd);
  numerator ≡ 1, m ≡ 3 mod 4 ⇒ k₁ ≡ 3 mod 4; mx₁ = H(p+Hb²/g), (m,H)=1 ⇒ x₁ = HV, (V,b)=1 ⇒ d = H/g, credit H, debt b. ✔ Lock
  then rel. CHARGE §3 (not re-checked); m = p^{o(1)} needs #q = o(L/l), the cap ⌈l^7⌉ is ample. ✔

**Independent replay** (toy, exhaustive, `uv`, ulimit 2 GB, <90 s, scratch `mktemp -d`): 3000 random instances, g∈{1,2},
B′≤120, J∈[4,7] blocks of 2–4 primes ≡ −1 mod 4g; computed S, its stabilizer, and checked the multi-set Kneser inequality and,
in the 393 obstructed cases, [G:H]≥2, H⊂S, −1/m₀∉H, #{blocks⊄H} ≤ [G:H]−2. **0 violations.** (Toy only; does not test asymptotics.)

## 2. Challenges / required fixes (by location)

1. **§5 last paragraph — understated failure (substantive clarity).** The obstruction to the application is structural, not
   specific to V=l²: J ≤ #q/⌈2V⌉ ≤ I_b/(2V) ≪ L/(lV), so the exception Y′Δ/J ≥ Y′/J ≫ Y′·lV/L ≥ Y′l²/L for **every** V ≥ l, every
   ℬ and even Δ=1. With the q-cap ⌈l^7⌉ it is ≥ ~Y′/l^6, which exceeds any arrival set of Ω-type density (≤ 2^J/B, far below l^−6).
   State this; it shows the absolute (non-relative) exception estimate itself, not the parameters, is what blocks §5.
2. **§5 notation clashes.** H = stabilizer vs H=(m+1)/4 in the same paragraph's application; G = group vs coefficient G in (2);
   V = log Y′ vs V in x₁=HV (§1) and §4; Y′ also WIDE's band scale in §3; J flagged but still reused. Rename (e.g. 𝒢, Stab, V₀).
3. **§5 "earlier strict arrival"** is undefined in this note; give the definition or pointer (debt of a preceding exhibited
   minimizer charged into the credit), and note B′>b needs Y′≥2X or is an extra condition (Y′≥X alone allows B′<b).
4. **§0** does not mention §5. Add one Result/Label line ("§5: PROVED, elementary + Kneser; a conditional link test; application
   rel. CHARGE §3; does not close §4 gap").
5. Optional: sharpen "at most [G:H]−1" to [G:H]−2 and "at least half" to ≥J/2+2; state the constant 48.

## 3. Coverage
Checked: all of §5 by hand; §1's level-k₁ computation and the mod-4g facts from (1); toy replay of the Kneser step.
**Not checked:** §§1–4 (GRH/sieve/Hughes/WIDE/CORREL adaptations), CHARGE §3 lock, the multi-set Kneser corollary beyond the
toy, any use of §5 outside this note. Labels/scope of §5 are accurate; F1–F4 screens unaffected (no ES or restricted claim).
