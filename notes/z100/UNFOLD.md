## §0
Result: R1b repair. Round 1 used only the fixed-slice families II1 and I4 of Elsholtz–Tao (ET) §2 (the (U) and (U⁻¹) boxes of `POINTWISE_MORDELL17.md` Lemma 1.1).
For that slice union U_s, the ℓ-generic points x(2), x(1/2) and x(3) lie in the complement K_s, under the residue hypotheses below (Lemmas U1–U2).
The x(2) case is **prior**: `NONCONG_LIFTS.md` §5 Thm 2.6(b,c). The x(3) case and the self-similar form U1 are clean specialisations; the U-to-Type-II transformation is already in `POINTWISE_MORDELL17.md` §§5.
For the **full** seven ET families the slice statements are **false**: (Q) = II2 boxes cover x(2), x(6) at 11, x(2) at 13 and x(3) at 17 at level 1 (§3a).
The round-1 "PC_ℓ refuted" consequence is withdrawn as a statement about ET.
Label: PROVED (elementary; U1–U2 for K_s only); CERTIFIED-small (level-1 II2 controls, hand-checked and by script)
Scope: Fixed-slice classes II1 ∪ I4 on the ℓ-generic line, for odd primes ℓ ≥ 11 under the stated residue hypotheses. The success test of §2 is for odd primes p ≡ 1 (4) only. Nothing about the full ET failure set, all-seven finite menus, composites in general, or ES at any n.
Review: cross-model Astra `data/z100/xreview/REVIEW_UNFOLD_ASTRA.md` (commit 120ae55bd; round-1 target b8e4cffce: "major scope repair required"). All required repairs applied here except the review's ET "Prop 1.6" citation: in ET, Prop 1.6 is the odd-square vanishing; the parametrisations are §2 Props 2.2–2.3 and 2.6–2.7, as checked in `sources/lit2026/audit-elsholtz-tao-1107.1010.txt`.
Triage: NULL (at most a scoped B1 remark: the x(3) extension of `NONCONG_LIFTS` Thm 2.6; nothing for STATUS/FRONTIER)
STATUS delta: none

# z100 UNFOLD — round 1 checkpoint (Opus, direct-ES lane), repaired

## 1. Screen
* **T1:** odd squares lie in K_s, because each slice class is a non-square class (Astra replay, F1 below).
* **4 vs 8:** U1's algebra works with 8 in place of 4, so it is not a 4-specific mechanism (§5 F2).
* **B1/B6:** profinite slice membership is local data at a fixed p. §3 shows only that **fixed finite slice lists** miss infinitely many primes in a non-residue class. That is a scoped B1 line, not an all-ET statement.
* **Prior traps:** not used: Z62_INVERSE/F, z91 AMPLIFY, density-to-pointwise steps.

## 2. The slice test at primes (ET §2 Props 2.2–2.3 and 2.6–2.7; restated)
Let p ≡ 1 (4) be an odd prime. ES(p) holds iff there exist a, b, e ≥ 1 with e | a+b, gcd(e, 4ab) = 1 (e a unit), and
`4ab | p+e` (Type II) or `4ab | pe+1` (Type I).
* Common factors of a, b may be normalised away because e is a unit.
* The coprimality side conditions of ET Props 2.3 and 2.7 hold automatically at primes in this range.
* The size condition is automatic, since M | p+e forces p+e ≥ M.

Equivalently, ES(p) holds iff **for some** k ≡ 3 (4), the number N = A_k = (p+k)/4 or N = B_k = (pk+1)/4 has coprime u, v with uv | N and k | u+v. (Necessity uses gcd(k, N) = 1.) ES(p) fails iff this happens for no k.

Let U_s ⊂ Ẑ be the union of these II1/I4 unit classes (open) and K_s = Ẑ∖U_s (closed). Then **ES(p) ⇔ p ∉ K_s for odd primes p ≡ 1 (4)**. The open set depends on the family list:
* the seven-family union U_ET ⊋ U_s agrees with U_s on primes, not on Ẑ;
* for composite n, U_s-membership is sufficient for ES(n), not necessary.

Compactness applies only in this form: *if* the compact set P_ℓ = {u ∈ Ẑ^× : u ≡ 1 (4), (u/ℓ) = −1} lay inside U_s, finitely many slice classes would cover it.
A sufficient bridge (PC_ℓ) would need a uniform-control condition, e.g.: for each target p, a qualifying ℓ whose chosen menu has lcm prime to p (replace p's p-component by 1). This was the tested bridge; it is withdrawn for ET.

## 3. The sub-menu test (fixed slices only)
**EVIDENCE** (`z100_unfold_cover.py`). Finite slice menus with moduli 4ab | L **partially cover** the Mordell-hard classes that are non-residues at ℓ:
* ℓ=11: all such classes are uncovered at 4/30 (13.33%), 28/360 and 284/5760 as 13 and 17 are added to L.
* ℓ=11, classes that are squares at every prime of L except 11: 4/30, 16/180 (8.89%), 124/1440 (8.61%).
* ℓ=13: 8/36 and 400/5760; square-elsewhere 8/36 and 198/1440.

The script's `classes=` counts emissions across triples, not distinct classes. Distinct counts: 128, 471, 1702, 136, 1702 (Astra).

**Lemma U1 (PROVED; specialisation of `POINTWISE_MORDELL17.md` §5's U→Type II transformation with full U precision).** Let ℓ be an odd prime. Let x(ν) ∈ Ẑ be ν ∈ ℤ_ℓ^× at ℓ and 1 at every other prime (including 2). If a II1 or I4 slice class contains x(ν), then for some j ≥ 1 there are b, w, t, D ≥ 1 with
`4btw − D = ℓ^j`, `D | b+w`, and `b + νw ≡ 0` (II1) or `w + νb ≡ 0` (I4) (mod ℓ^j).
*Proof.* Unchanged from round 1. Steps:
1. ℓ ∤ ab is impossible.
2. Take ℓ^j ∥ a = ℓ^j a′; then e = 4a′bt − 1.
3. Put D = (4b²t + ℓ^j)/e and w = Da′ − b.
4. Then 4btw = ℓ^j + D and b + w = Da′.
5. ew = ℓ^j a′ + b, so ew ≡ b (mod ℓ^j).

The proof uses ℓ ∤ 4 and that the ℓ-power lies in exactly one of a, b. ∎

**Lemma U2 (PROVED for K_s; x(2) is prior, `NONCONG_LIFTS.md` §5 Thm 2.6(b,c)).** Let ℓ ≥ 11.
* x(2) ∈ K_s, and by the b↔w symmetry x(1/2) ∈ K_s.
* x(3) ∈ K_s.
* The inequality does not use the residue hypothesis. That hypothesis only makes the points non-squares: (2/ℓ) = −1, resp. (3/ℓ) = −1.

*Proof.* As in round 1: b + cw ≥ ℓ^j and 4bw ≤ ℓ^j + b + w. For c = 2 this leaves b = 1, w ≤ 2. For c = 3 it leaves b = 1 with 1 + 3w = ℓ^j, t = 1 and D | 2, so ℓ^j ≤ 10. ∎

**x(6) caveat (repair).** 6 ≡ 2⁻¹ only modulo 11, not in ℤ₁₁; inversion gives x(1/2), not x(6). x(6) at 11 does lie in K_s, by a separate inequality (Astra review §2, credited, not re-derived here): (4b−7)w ≤ 2b leaves b = 2, w ≤ 4 (or b = 3, w = 1), forcing N ≤ 26, or b = 1, forcing N ≤ 13. Both are excluded by the level-1 check.
Round 1's "the points 2 and 6 are never covered" is therefore true for slices, but the 6 part needed this extra argument. "Thin" sub-cylinders means only within the tested truncation (j ≤ 3). The quoted lift −1/9 ≡ 1183 (mod 1331) comes from II1 (13310, 1, 1479).

**Consequence (fixed slice lists only).** For any fixed finite list of II1/I4 classes, Dirichlet gives infinitely many primes they miss in the class x(2) mod lcm(840·11, moduli): not one prime missed by all lists, and nothing about all-seven menus.

## 3a. Exact controls against the full seven families (CERTIFIED-small; hand-verified; `scripts/z100_unfold_pq.py`)
Each row is a direct II2 = (Q) hit: 4ad | f+1, g = f/ℓ | 4a²d+1, box −4a²d (mod f) ≡ 1 (mod g) and ≡ ν (mod ℓ).

| ℓ | ν | (a,d,f) | −4a²d mod f | checks |
|---|---|---|---|---|
| 11 | 2 | (4,1,143) | 79 | 16 \| 144, 13 \| 65 |
| 11 | 6 | (9,1,143) | 105 | 36 \| 144, 13 \| 325 |
| 13 | 2 | (9,2,143) | 67 | 72 \| 144, 11 \| 649 |
| 17 | 3 | (2,3,119) | 71 | 24 \| 120, 7 \| 49 |

Script `z100_unfold_pq.py 17 300` confirms the 17 row. At level 1 at 17 it leaves exactly 5 and 7 = 5⁻¹ uncovered, matching the known surviving cell of 5 (FRONTIER line 1286).
So x(2), x(6) at 11, x(2) at 13 and x(3) at 17 lie in U_ET although they lie in K_s. U1 therefore does **not** extend to arbitrary ET hits.
This does not show that all of P_11 is ET-covered (its other coordinates are not fixed to 1). It also does not refute all-seven (PC_ℓ).
For the known full-family picture see FRONTIER lines 1286 and 2304, `notes/z79/R17_ALLDEPTH.md` and `POINTWISE_MORDELL17.md`. Round 1 adds nothing to it.

## 4. Bridge, missing step, falsifier (Assessment)
* **(i) Bridge.** For odd primes p ≡ 1 (4), ES(p) ⇔ p ∉ K_s. The withdrawn slice bridge says nothing about necessity of archimedean arguments for ET or for ES.
* **(ii) Decisive missing step.** Turn U1's mechanism around. For the actual p, unfold with p in the role of ℓ: a datum of p corresponds to covering y(ν) = (ν at p, 1 elsewhere) at depth 1. So ES-II(p) ⇔ the set {−b/w mod p} of data ratios is nonempty, which is circular as it stands. A non-circular version needs a reason why the *integer* p (all components equal to p) and the *points* y(ν) cannot all escape together. No such link is in hand.
* **(iii) Falsifier / pivot test (superseded by R1b: no height-clustering statistics; pivot in §7).** U2 shows that height controls escape. Next test (round 2): at the 14 (★)-zero primes and at 3361, compute for each window the height of the best ℓ-adic rational approximant forced by the failure table. Check whether simultaneous failure forces p to be ℓ-adically close, at many ℓ, to small-height rationals: the "pseudo-x(c)" structure. If failing windows show no such small-height clustering compared with controls, the archimedean route is dead too, and I pivot to a different direct mechanism.

## 5. F1–F4 (data/z58/screens)
| | status |
|---|---|
| F1 odd squares | In K_s. A square hit needs −e to be a square mod 4ab, so e ≡ 3 (4); reciprocity then gives (ab/e) = 1, but ab ≡ −b² (mod e) gives −1 (Astra replay). The escape points of U2 are non-squares. |
| F2 R₈ / numerator 8 | U1's algebra works with 8 in place of 4, and the size exclusion only gets stronger (cf. `NONCONG_LIFTS` Thm 2.6(a)), so this is a negative test, not a 4-specific mechanism. 8/n has no decomposition at 11, 17, 131 or 241 (Astra independent scan). All 12 R₈-zero inputs have slice hits for both numerators. |
| F3 composites | 4545 misses II1 but is **not** in K_s: I4 (1,41,7), since 4545·7+1 = 164·194. Of the 285 screen composites, 284 have slice hits; 105 has none (Astra exhaustive bounds). Composite membership in U_s is sufficient for ES, not equivalent to it. |
| F4 known zeros | All 14 (★)-zeros, 3361 and all 38 𝔊*-zeros have slice hits (II1 even with a = 1 at the (★)-zeros). These are positive witnesses, not re-certifications of the censuses. |

## 6. Replay
```
uv run --offline --no-project python scripts/z100_unfold_cover.py 11 13 17      # coverage table, ~1 min
uv run --offline --no-project python scripts/z100_unfold_onepoint.py 11 3 3000  # x(nu) coverage
uv run --offline --no-project python scripts/z100_unfold_ratio.py 11 5          # -b/w mod 11 of data of 11^j
# also: cover.py 11 | 11 13 | 13 | 13 11 17 ; onepoint.py 11 1 2000 | 11 2 2000 | 13 1 2000 | 13 2 2000
uv run --offline --no-project python scripts/z100_unfold_pq.py 11 300          # level-1 (P)/(Q) controls (also 13, 17)
```
The raw file is a digest of stdout, not a literal copy.
Raw outputs: `data/z100/unfold/round1_outputs.txt`.

## 7. Pivot (R1b): direct fixed-p mechanism. Status: no forcing proposition yet
Screened and discarded (R2b: **withdrawn as claims**; these are Assessments with no proof):
* *Gaussian two-variable identities in p = s² + t².* "Pythagorean pairs reach most classes" was not proved. The only proved relevant barrier is `GAUSSIAN_PELL_MENU.md` (fixed polynomial menus in a, b and integral negative-Pell witnesses; its scope applies). Nothing further is claimed.
* *Small-window norm compression.* 3A₃ − B₃ = 2 is an identity. Failure at k = 3 does force every prime factor of A₃ and B₃ coprime to 3 to be ≡ 1 (3). The claim that this equation has infinitely many prime-compatible solutions ("Pell-like") was not proved and is withdrawn.
* *Windows x ≫ p.* "Only recount" means: every solution has a smallest denominator ≤ 3p/4. Larger windows give nothing new for existence. This is elementary and standard.

Next direct attempt (round 2): look for an **identity** (not a statistic) that uses a divisor of A_k = (p+k)/4 *together with* a divisor of B_k = (pk+1)/4 at the same modulus k. Here kA_k − B_k = (k²−1)/4. Such an identity would merge the two per-window sets. A sum-set (Kneser-type) argument could then apply to |S_II ∪ S_I|, which is still below φ(k)/2 at polylog k. Kill test: an explicit identity, or a proof that no such cross identity exists within the ET coordinates. Kill it immediately if the cross condition is just Type I or Type II in disguise.

## 8. R2a (director R2a): cross identity, then a T1-sensitive primality input
**Cross identity: retired, not killed by z94 (R2b correction).** z94 `SIMULTANEOUS.md` §1 merges, inside the single shell number A_k = ebd at k = 4ebd − p, the Type II test (k | b+d) with the mixed Type I test (k | 4eb²+1). Here 4eb²+1 = 4·(eb)·b + 1 with eb and b both dividing A_k. Its Type I solutions are parametrised through A_k, not through B_k = (pk+1)/4, so it is related to my proposal but **not identical**. My proposed cross pair (u | A_k, v | B_k, k | u+v) has no known solution identity. Check (`scripts/z100_unfold_cross.py 600`): over primes p ≡ 1 (4) ≤ 600, 147 of the 445 windows with a cross pair have no Type I or II hit at the same k (first: p = 37, k = 11). So cross pairs are not solutions in disguise, and with no identity the merge plan has no support.
Original text, now superseded: There, on the `GEOM_LATTICE` shell k = 4ebd − p, k = uv with u | b+d and v | 4eb²+1. §1 derives the exact donor identities and simultaneous exits, and §2 the slope falsifier (it misses 5, 7, 10, 12 at 17). No new rule follows. I drop the §7 plan.

**Pivot: negative Pell as the T1-sensitive input (partial math, no forcing yet).** For a prime p ≡ 1 (4), x² + 1 = py² is solvable (Legendre). It is unsolvable at odd squares, so T1 is built in, and it is a genuine primality consequence. `GAUSSIAN_PELL_MENU.md` bars fixed polynomial menus in (a, b, x, y). It explicitly leaves open divisor selection and growing (orbit) menus. Exact facts at fixed p (x even, x = 2x′, y odd):
* (P1) Window k = 3y² ≡ 3 (4) has B_k = (pk+1)/4 = 3x′² + 1 (elementary). So Type I at this window ⇔ there are coprime u, v with uv | 3x′² + 1 and 3y² | u+v.
* (P2) Since 4x′² ≡ −1 (mod y²), B_k ≡ −x′² (mod y²). A complementary pair u·v = B_k with u ≡ −v (mod y²) needs u² ≡ x′² (mod y²). *(R2b repair.)* That means u ≡ ±x′ modulo **each** prime-power factor of y², with the signs chosen independently, not globally ±x′ (mod y²). It is excluded mod 3, because B_k ≡ 1 (mod 3) and −1 is a non-square mod 3. So any hit at this window needs a proper cofactor c > 1, as at every window (−1 is a non-square mod k).
* (P3) The same construction gives windows k = jy² for any j ≡ 3 (4), each with B_k = (j(x² + 1) + 1)/4. Along the unit orbit ε^{2n+1}, (x_n, y_n) runs over a growing family (E1).
**Decisive missing step:** a reason why some window k = j·y_n², or another orbit-built window, must contain a proper pair u + v ≡ 0 (mod k). This is once again a divisor-in-class event for the single integer (j(x_n² + 1) + 1)/4 (B2), now with height exp(O(√p log p)) instead of O(p). The Pell structure fixes B_k mod y_n² to −x_n′², but says nothing about how B_k factors.
**Pivot test (next):** look for an *algebraic* factorization of j(x² + 1) + 1, or of a Type II analogue, in ℤ[i] or ℤ[√p] that is forced by x² + 1 = py². For example, find j for which j(x² + 1) + 1 is a norm from a field where the norm form forces a factor ≡ −1 (mod k). Kill it if every such factorization is a fixed polynomial identity, which is already barred.

## 8b. R2b: size bound — the Pell windows are generically impossible (PROVED; elementary)
**Window bounds.** Let p ≡ 1 (4) be prime and k ≡ 3 (4).
* **Type II** at k needs u + v ≥ k with uv | A_k. Since u + v ≤ uv + 1 ≤ A_k + 1 = (p+k)/4 + 1, we get **k ≤ (p+4)/3**.
* **Type I** at k: write u + v = kt and d = (pk+1)/(4uv), with u ≤ v. Then 4uvdt = p(u+v) + t, so v(4udt − p) = pu + t. Hence 4udt > p, and 4udt ≤ 2p + t/v gives t(4u−1) ≤ 2p. Also v ≤ pu + t. Therefore k = (u+v)/t ≤ (p+1)u + 1 ≤ **(p+1)(2p+1)/4 + 1** (maximised at t = 1). This matches the shape of ET Lemma 2.8.

**Consequence for §8.** A window k = j·y² with j ≥ 3 can exist only if 3y² ≤ (p+1)(2p+1)/4 + 1, i.e. y ≲ p/√6. Along the unit orbit y_n only grows, so only the fundamental y can qualify; that needs ε_p ≲ p^{3/2}.
Count (`scripts/z100_unfold_pellsize.py 20000`; continued fraction of √p): among the 1125 primes p ≡ 1 (4) up to 2·10⁴, only **72** pass. They are mostly p = s²+1 (y = 1) or y = 5; e.g. 5, 13, 17, 37, 41, 101, …, 389 (y = 65).
For the rest, every window k = jy² exceeds both window bounds, so P1–P3 are vacuous. **Decision: no factorisation work on Pell windows.** For the qualifying p these windows are just a handful of ordinary small windows, with nothing new in them.

## 9. Decision (R2b): retire UNFOLD as a direct-proof lane
Three mechanisms were tested, plus three screened ideas:
* profinite compression (§§2–3a; sub-menu only; the full-ET version is the known R17 programme);
* the same-modulus cross merge (§8; no identity, cross pairs are not hits);
* negative-Pell windows (§§8–8b; excluded by size for almost all p);
* §7: three screened ideas, withdrawn as claims.

Each lands on B2: one integer of size ≍ p or pk must have a divisor pair in a class modulo its own window. I have no fresh forcing ingredient that gets past this.
* **Retire unless:** a mechanism produces a divisor *pair* summing to 0 (mod k) from structure tied to primality and the numerator 4. Examples: an identity making cross pairs into solutions, or a primality input that is non-menu and window-sized (≤ p²/2), unlike the Pell unit.
* **What would reopen:** an explicit identity turning any non-solution event at a fixed window into a hit at another window with a *smaller* certified size budget, i.e. a strictly decreasing descent in k. That is the only shape I see that is not B2 in disguise.
* **Exact bridge** (for the record): for odd primes p ≡ 1 (4), ES(p) ⇔ ∃ k ≡ 3 (4), k ≤ (p+1)(2p+1)/4 + 1, with a coprime pair u, v, uv | A_k or B_k, k | u+v (Type II needs only k ≤ (p+4)/3).
