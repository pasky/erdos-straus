> Independent Opus 5.5 review of the z120 pin `4e3cc6b04` (2026-12-28 UTC). Line numbers and verdicts refer to that pin.

# Review: z120 `REGULATOR.md` §§10–14 (second author pass), with the §§1–9 results they depend on

**Pin:** `4e3cc6b047020fe0d9c099e9e07c006f458b6d96`, file `notes/z120/REGULATOR.md`, lines 419–714. The note was last changed in commit `08b16ed24`.

**Scope:**
- §10: local extension to arbitrary odd k, Γ⁺, J, Q, μ⁺ and (19).
- §11: Theorems D and E.
- §12: Theorem F and the postfilter (25).
- §13: Theorem G and the comparison loss.
- §14: normalization audit, local index and Selmer descent, analytic test (27).
- §14.1: test (28) and barrier (29).
- §§1–9, only as far as §§10–14 use them: (5), the §3 table and its proof, (7)–(10), the §6 denominator lemma behind (12), and the value of α.

**How I reviewed it:**
- I re-derived every estimate in §§10–14 by hand.
- I read the cited `paper5.tex` lines (178–205, 12873–12919, 13905–13926, 14560–14700) from the read-only cache.
- I wrote my own small controls in `/tmp/regrev/`, pure Python with exact rationals and floats for the archimedean series, run with `ulimit -v 1800000`. I did not reuse the author's script.

## Overall verdict

**ACCEPT-WITH-FIXES.** I found no fatal error in §§10–14. All the theorems I checked hold as stated, within their stated scope.

The defects found:
- one typo in a formula, repeated in §3 and §10, that does not affect any conclusion;
- one comparison-loss sentence whose stated justification is incomplete, although the claim itself is true;
- one label that is too strong under `AGENTS.md` conventions;
- some missing entries in the inputs list.

The framing is honest:
- no ES claim is made;
- supply (2A, Theorem D) and need ((1+c)A with c ≤ 0.1, Theorem F) are kept clearly apart;
- Theorem E shows that the Gaussian fibre cannot close the gap;
- the comparison loss in §13 correctly stops the thin block from being read as a universal target.

| item | verdict | severity of issues |
|---|---|---|
| §10 local extension, Γ⁺, J, μ⁺, (19) | ACCEPT-WITH-FIXES | cosmetic (x(4P) typo) |
| §11 Theorem D (Gaussian direction, (20)) | ACCEPT | none; one optional sharpening |
| §11 Theorem E (μ⁺ > 1.10A at density one) | ACCEPT | cosmetic (inputs) |
| §12 Theorem F (relative pinning) and (25) | ACCEPT | none |
| §13 Theorem G | ACCEPT | none |
| §13 comparison loss | ACCEPT-WITH-FIXES | local (justification incomplete, claim true) |
| §14 normalization audit | ACCEPT (independently controlled) | none |
| §14 local index and Selmer exactness | ACCEPT | none |
| §14 analytic test (27), infimum = μ/A | ACCEPT as a CONDITIONAL interface; inherited 387 theorems UNCHECKED | none |
| §14 coarse-test rigidity (|G| = IT, #Sha = 1) | ACCEPT | none |
| §14.1 test (28) | ACCEPT (conditional on strong BSD with rank equality) | none |
| §14.1 barrier (29) | ACCEPT-WITH-FIXES | local (label) |

## 1. Dependencies and normalization in §§1–9

**The (5)–(7) machinery.** I re-derived these:
- the local formula F_l = λ(R)/2 + (λ(R+P)+λ(R−P))/4 − λ(P)/2;
- the surcharges (1/2, 1/4, 0, 1/4)·e_l;
- the pairing bound |λ₊−λ₋|/4 ≤ w_l log l.

All three follow from the class table. In particular, n_l = ord_l N cancels at l∣k exactly as claimed in §10:
- class 0: −2J₁/4 + J₁/2 = 0;
- class 1: −J₁/2 − e/4 + J₁/2 = −e/4;
- class 2: −e/2.

**(9) for arbitrary k.** It still holds: ∑ j_l(P) log l = (5/4) log k + ½ log N. That is what gives h = A/2 + o(1) in §10.

**Coset-constancy of j_l on a non-minimal model.** The argument (§3) is sound:
- log|x(R)−x(S)|_l = 2b(S) log l, from the double y-root at the singular point;
- this gives j(R+S) + j(R−S) = 2j(R), so j is affine along R + iS and bounded, hence constant.

**§6 denominator lemma, used by (12), (22) and (24).** It is correct, including for arbitrary k:
- exponent of the denominator of s ≤ max(b₊, b₋) + e_l;
- s is integral and s ≡ −m mod l^{e_l} in class 2;
- e_l ≤ 4·surcharge in the other classes.

Off k, the exponent is in fact ≤ 2w_l, which is what case 2 of Theorem F uses.

**α.** f₀(−v) = ¼log(v² + 2/v) + ¼(L₀(Z) − log Z) is correct, and α = ¼log((9/4)2^{2/3}) = 0.31826 checks.

**Discriminant and c₄ (replay).** For 2000 random (k, m, t) I computed Δ from the a-invariants, and c₄ = 16k² at t = 0. Both match the note.

**Typo, cosmetic (lines 131 and 429).** The note gives `x(4P)=1/m²−2k−k²t/m`. Exact group law gives **x(4P) = 1/m² − kt/m − 2k**:
- the doubling slope at 2P = (0, k²m) is 1/m − kt;
- control: k=45, m=462, t=12 gives a difference of 360/7 = kt(k−1)/m.

Every use survives the correction. At l∣k, ord(kt/m) = e + ord t − ord m > −2 ord m, so x(4P) is still "a unit or a pole" and 4P ∈ E₀. Fix the formula in both places.

**Table replay (§10, the case that matters).** I took k = 45 = 3²·5, n = 231, t = 12, N = 474 = 2·3·79, so at l = 3 we have e = 2, ord₃N = 1 and 3∣m. I computed j_l as the limit of 4^{-n}·ord_l(content) of the unreduced iterates of pair (6). The results are:
- j₃(P) = 3 = 5e/4 + n/2, j₃(2P) = 2 = e, j₃(4P) = 0;
- j₅ = (5/4, 1, 0);
- j₂ = j₇₉ = (1/2, 0, 0).

These are exactly the §10 corrections. H(P) from the local sum, 1.341245, agrees with the closed form (9) and with the global limit 1.3407 at n = 6.

**BSD normalization, independent control.** On 37a1 with P = (0,0), I computed lim 4^{-n} h_x(2^nP) = 0.051111 at n = 8. The standard regulator of 37a1 is 0.0511114. So the BSD regulator is computed with H = lim 4^{-n}h_x and B(P,P) = H(P), as in (11), §14 and `paper5.tex:186–193` / 13909–13926. The paper's polarization reading (12900–12910) also gives B = ½(H(P+Q) − H(P) − H(Q)). The note's audit is correct.

## 2. §10: local extension, Γ⁺ and μ⁺

**What checks:**
- J ≥ 0, because the pair has integral coefficients on a primitive input.
- J is P-translation invariant, because P ∈ E₀ off kN.
- ∑F_l = −½log k + W − J.
- The pairing estimate is unchanged.
- Q is constant on cosets of ℤP, and the minimum exists because the projected form is positive definite modulo ℤP + torsion.

**(19).** b_* ≤ min(h/2, L + O(1)) holds. Theorem A transfers to μ⁺:
- for L ∈ [α, h/2], the function L − (L+C)²/h is concave, so the lower bound A + α − o(1) is attained at the small end;
- the W = 0 decoding never uses J.

**Class-2 congruence with e_l ≥ 2.** It checks by the chord formula:
- the base point X is a unit or a pole, since X ≡ 0 would be the singular point;
- this gives x(R) ≡ 0 mod l^{2e};
- hence ord(x+k) = e, d and ab are integral, and s ≡ −m mod l^e.

**Verdict:** ACCEPT-WITH-FIXES (the typo only).

## 3. §11: Theorem D

I re-derived each step:
- R lies on the curve, and a = s/r, b = r/s, d = p/(rs).
- x(R−2P) ≡ 1/a² mod l at every l∣k. This uses kab − 1 = k − 1 ≡ −1 and m ≡ −a−b. It includes the case k = p and l with e_l ≥ 2.
- At 2: R ≡ ±P according to the parity of r and s.
- W = ½log(rs).
- H + J = A + L(z) − ½log(k·2rs) + ½log(rs) = 2A + O(1), **uniformly even when s = 1**. The potentially divergent −½log|z+e| is cancelled exactly by W.
- J ≤ ¼log(27km² − 16), with j = i(b−i)/b ≤ b/4 at I_b in the doubled normalization.
- The finite part of B is ½log(s/r), the archimedean part is (1/3)log(r/s) + O(1), and the bound proj ≥ 0.42A holds.

**Replay.** For p ∈ {10009, 10037, 10069, 65537, 1000033, 999961}, against the formulas in Theorem D's statement:
- the finite part of B(R,P) matches ½log(s/r) to 10⁻¹⁶;
- B + (1/6)log(r/s) ≤ 3·10⁻⁴;
- H + J − 2A ∈ [−0.35, −0.26];
- h − A/2 ≈ 0;
- the local sum agrees with the global limit (8.3925 vs 8.3924 at p = 10009).

At I₂ fibres (p = 109, l = 7 and 13) I found j_l(R) = 1/2 = b/4, as predicted.

**Optional sharpening.** J(R) = 0 in all six test primes. By the singularity test of §7, R is singular at l∤kN only if r² ≡ s² and 3k ≡ 1 mod l, i.e. l ∣ gcd(r²−s², 6rs+2). This matches the I₂ hits above (13 ∣ r+s, 7 ∣ r−s, 3·61 ≡ 1). So R usually lies in Γ itself. The "m^{o(1)} multiplier" remark (line 491) is correct but pessimistic.

**Verdict:** ACCEPT.

## 4. §11: Theorem E

I re-derived the whole proof:
- **Discards.** O(X/(log X)³) primes with small s, and O(√X) primes with k = p. After that, k = X^{1−o(1)} and A = (½+o(1)) log X.
- **Cost reduction.** Cost ≤ 1.10A gives λ ≤ 0.225 and λ ≤ 0.1 + 2λ². The smaller root is 0.13820, so L ≤ 0.0695 log X ≤ 0.071 log X.
- **(22).** e^{4W} = D₀⁴D²g₀²g₁, from surcharges (2e, e, 0, e)·log. The sign of my first expansion of ord(x+k) from (5) was off; after correcting it I get the note's formula, with corrections 0/ord N at l∣N and 0, 2e, e, 2e at l∣k. Then S = ±2^i p^j D₀²g₀/(Dg₁). The case j = 1 is excluded because |S| ≤ X^{0.142+o(1)} < X^{0.716}.
- **Congruence.** k ∣ C₀ + 2pB₀ holds prime by prime: class-2 primes by the congruence, g₀ and g₁ by the explicit factors. 0 < H₀ ≤ X^{0.568+o(1)}.
- **Quadratic identity.** (2B₀r − H₀s)² − (H₀² − 4B₀²)s² = 2B₀(H₀ − C₀) checks by expansion.
- **Cases:**
  - Δ = 0 forces |r − s| ≪ X^{0.142}, giving X^{0.642} pairs;
  - for zero right side, coprimality of (r, s) leaves one ratio;
  - square Δ: divisor pairs;
  - definite or indefinite nonsquare Δ: τ(R) ideals × O(log X) units, uniformly in Δ, since the fundamental unit is ≥ (1+√5)/2.
- **Total.** X^{0.852+o(1)}, which is o(X/log X).

**Cosmetic.** PNT, or even Chebyshev in progressions mod 4, is used only to make the discards and the X^{0.852} exceptions relatively negligible. It should appear in the §0 inputs line (line 11), which currently does not list it.

**Verdict:** ACCEPT.

## 5. §12: Theorem F and (25)

**Numerical thresholds (replayed):**
- the quadratic roots are 0.002008, 0.010208 and 0.13820, all below 0.0021, 0.0103 and 0.139;
- (4θ−1)/(1+θ/2) = 0.02128 at θ = 0.256, against 8·0.0021 = 0.0168;
- 0.1053 at θ = 0.28, against 0.0824;
- 1.793 at θ = 0.9, against 1.112.

**Case 2, small θ, is tight but correct:**
- L ≤ 0.0103·(1/3 + θ/6) log m ≤ 0.00391 log m, which is below 0.004 log m, the minimum surcharge of a prime ≥ m^{0.016};
- so every prime of k is in class 2;
- then den(s′) ≤ e^{2W}, and log(k/Y_k) ≤ 2L;
- at θ = 0.256 that is 0.00768 log m, against (4θ−1)/3 = 0.0080 log m.

The margin is a fixed power of m, so the contradiction holds for large m.

**Rest of the proof:**
- s₀ is unique, because 0.5Y_k < k ⇔ k > (m/8)^{1/4}.
- The step "integer sum + squarefree-denominator product ⇒ integral roots" is correct, since a rational pair with integral sum has product with square denominator.
- Parity forces a = 2u, b = 2v, d₀ = 2w with w odd, because m ≡ 2 mod 4 and 4∣t.
- The last-cost paragraph is correct: class ±1 would give ord(x+k) ≥ 2e + n, while x ≡ 0 mod k² gives e.

**Non-vacuity claim via §8.** The §8 boxes give s₀/Y_k → 4^{1/3} ≈ 1.587 ∈ [1.5, 2]. They also give τ = O(η), 4∣t since u+v is odd and w is odd, d₀ = 2w squarefree, and k ≍ p/Y³ ≥ m^{0.9}.

**(25).** It is complete as an elementary postfilter.

**A remark for the director, not a defect.** By (25), anything (27) certifies on a fibre of (23) is also checkable by a finite word test at that fixed k. The analytic route adds existence leverage only, not a cheaper certificate. The note essentially says so.

**Side control.** For words with gcd(k, uvw) > 1 (e.g. k = 45, (u,v,w) = (1,2,3); k = 3, (3,6,9)), the j-pattern of R + iP at l∣k equals the class-2 pattern. The note's caveat that subgroup acceptance of every (25)-word is unproved stays appropriate. Locally:
- l ∤ ab gives class 2 directly, since x(R−2P) ≡ 1/a²;
- l∣a gives a pole;
- only l∣b, l∤a needs finer analysis.

**Verdict:** ACCEPT.

## 6. §13: Theorem G and the comparison loss

**Construction of k.** The window for {m/(16k)} with X in place of k gives s₀ ∈ (1.8Y, 1.919Y). That lies inside [1.5Y_k, 2Y_k], because Y_k ∈ [0.9967Y, Y].

**Exponential sums.** The fourth-derivative bound Vλ^{1/14} + V^{3/4}λ^{−1/14} is Titchmarsh's Theorem 5.13 with k = 4, K = 8. I checked the exponents:
- the three terms of (26) are m^{0.246}, m^{0.24671} and m^{0.212}, all o(Y/log m);
- λ = jq⁴m^{−0.28} ≤ m^{−0.13};
- second- and third-derivative tests fail for q = 1 (λ₂ = m^{0.232}; the third-derivative bound is m^{0.252} > Y), so fourth order is needed.

**Sieve.** The lower linear sieve applies with s = 0.035/0.016 = 2.1875 > 2, and f(s) > 0.

**Choice of t:**
- the square deletions cost 2∑_{l≥3}1/l² = 0.79 < 1, plus O(m^{0.24}) = o(T);
- for the Fejér arcs I checked the dyad exponents: at most 0.22 (third derivative, a ≤ 0.28), and at most 0.24 and 0.22 at the ends (second derivative, 0.28 ≤ a ≤ 0.40);
- the cofactor argument works above m^{0.40}.

Theorem G: ACCEPT.

**Comparison loss (line 627), local fix.** The text says "(3) and its s₀ require u, v ≪ P^{0.248}". That covers only words with s = s₀, which are the ones Theorem F produces. For the stated "**any** word in G's block", unbalanced words on a block fibre can have v up to P^{0.37}. The claim still holds:
- for fixed (k, t), #{(u,v) : kuv(u+v) ≪ P} ≍ (P/k)^{2/3} = P^{0.496};
- the case u + v < t is impossible, since kuvw ≤ P^{0.985};
- the total is again P^{0.256+0.243+0.496} = P^{0.995}.

Either restrict the sentence to Theorem-F-detected words, which is all the conclusion needs, or add this count.

## 7. §14: normalization audit, descent and the analytic test

**Normalization.** I confirmed it against the paper text and the 37a1 control (§1 above).

**|G|.** The formula is right under the stated minimality: P has order 2 in the component group at l∣N and order 4 at l∣k. The kernel of localization is Γ, so the image has order [E(ℚ):Γ] = I·T, because Γ ∩ tors = 0.

**Selmer exactness.** The proof is correct:
- the map on Sel induced by [b/e_G] on E[b] → E[e_G] sends δ_b(P) to δ_{e_G}(P), and acts on Sha by multiplication by b/e_G;
- hence g_b ≤ IT when exp(Sha) ∣ b/e_G, and g_b ≥ IT always;
- S_b = |Sha[b]| uses rank 2, which the note states.

**(27).** LHS ≥ (IT)²(L″/2)/(#Sha·Ω·C·hA) = D_Γ/(hA) = μ/A. This needs P primitive and Γ torsion-free, which hold on (23) for small fixed δ by Theorem A's lower bound. The infimum is μ/A in the limit; it need not be attained, and "infimum" is the right word.

**Moment method.** The note's v_j, U_n match `paper5.tex` Proposition count-certificate (lines ~14590–14625), with r = 2 and T_n = log U_n. The reliance on the paper's RH preprint (line ~13904, `[H]`) is disclosed by "rank/RH inputs".

**Coarse-test rigidity.** It holds: any defect multiplies the left side by at least 4, which exceeds (1+c)/(1−o(1)).

**§14.1 test (28).** Correct: old point plus rank equality gives ord ≥ 1, the sign makes it even, and L″ ≠ 0 forces order exactly 2.

**Barrier (29).** I re-derived it:
- the Fejér explicit formula gives ≫ log N/L ordinates in |γ| ≤ C/L, where L = log log N (the tail is O(1/C) via a j⁻² window count);
- (a²/(a²+γ²))^n ≥ e^{−nγ²/a²};
- v_n < 1 is needed;
- together these give n ≫ a²L³.

N_E ≥ k holds; in fact N_E ≥ k², since the reduction at l∣k is additive, but this is cosmetic.

**Label fix, local (line 691).** "PROVED rel. … elliptic RH" should read **CONDITIONAL on RH for L(E,s)**, which here comes from an unrefereed preprint. Under `AGENTS.md` §3, "PROVED rel." is reserved for published theorems. The barrier only concerns a test that already presupposes RH, so the content is unaffected.

## 8. Required fixes

1. **Lines 131 and 429:** replace `x(4P)=1/m²−2k−k²t/m` with `x(4P)=1/m²−kt/m−2k`. The unit-or-pole conclusion is unchanged.
2. **Line 627:** justify "any word" with the (P/k)^{2/3} count, or restrict it to words with s = s₀.
3. **Line 691:** relabel the barrier CONDITIONAL on elliptic RH (plus the classical explicit formula, modularity and Hasse).
4. **Line 11 (§0 inputs):** add Erdős–Turán and Titchmarsh's k-th derivative test (Theorem G), PNT or Chebyshev (Theorem E), and the explicit formula with RH (§14.1).
5. Optional: note at line 491 that J(R) = 0 unless l ∣ gcd(r²−s², 6rs+2).

## 9. Residual uncertainty and what I skipped

**Inherited, not independently verified:**
- the 387 leading-coefficient formula;
- the elliptic RH preprint;
- paper5's finite enclosures for the g_j.

I checked these only as interfaces, by reading the cited lines.

**Standard results taken on trust:**
- Titchmarsh 5.13;
- the lower linear sieve;
- the Néron I_b correction i(b−i)/b, which I spot-checked at I₂.

The O(1) constants in Theorems D–F are uniform by the §4 compactness argument, which I accepted.

**Not reviewed** (assigned to the first-half reviewer): §§1–9 beyond the dependencies above, i.e. Theorems A–C proper, §6 (12) beyond its denominator lemma, §7, §8 (including (16)), §8.1, the §1 paper4 reading, and the author's `scripts/z120_regulator.py`, which I did not run. No Lean was built, and no bulk searches were run.

**Replay limits:** one engine (mine), at small heights only. The density statement of Theorem E and the counts in Theorem G were not tested numerically; I checked them by derivation only.
