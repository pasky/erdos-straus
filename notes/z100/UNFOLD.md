## §0
Result: R1b repair. Round 1 used only the fixed-slice families II1 and I4 of Elsholtz–Tao (ET) §2 (the (U) and (U⁻¹) boxes of `POINTWISE_MORDELL17.md` Lemma 1.1).
For that slice union U_s, the ℓ-generic points x(2), x(1/2) and x(3) lie in the complement K_s, under the residue hypotheses below (Lemmas U1–U2).
The x(2) case is **prior**: `NONCONG_LIFTS.md` §5 Thm 2.6(b,c). The x(3) case and the self-similar form U1 are clean specialisations; the U-to-Type-II transformation is already in `POINTWISE_MORDELL17.md` §§5.
For the **full** seven ET families the slice statements are **false**: (Q) = II2 boxes cover x(2), x(6) at 11, x(2) at 13 and x(3) at 17 at level 1 (§3a).
The round-1 "PC_ℓ refuted" consequence is withdrawn as a statement about ET. Round 2 (§7) found no forcing mechanism; the lane is retired (NULL).
Label: PROVED (elementary; U1–U2 for K_s only); CERTIFIED (level-1 II2 controls, hand-checked and by script); EVIDENCE (§7 finite panels, Python and independent Astra checks)
Scope: Fixed-slice classes II1 ∪ I4 on the ℓ-generic line, for odd primes ℓ ≥ 11 under the stated residue hypotheses. The success test of §2 is for odd primes p ≡ 1 (4) only. Nothing about the full ET failure set, all-seven finite menus, composites in general, or ES at any n.
Review: cross-model Astra round 1 `data/z100/xreview/REVIEW_UNFOLD_ASTRA.md` (120ae55bd; target b8e4cffce: "major scope repair required"; repairs applied; its ET "Prop 1.6" citation is not used: Prop 1.6 is the odd-square vanishing, the parametrisations are §2 Props 2.2–2.3, 2.6–2.7 and the seven-class list is Prop 1.9, per `sources/lit2026/audit-elsholtz-tao-1107.1010.txt`). Astra supplement through R2b `data/z100/xreview/REVIEW_UNFOLD_R2_ASTRA.md` (df530da36; target c4b16febb..42891777f: accept fixed-slice scope, P1–P3 as algebra with P2 as corrected, both size bounds and the exact bridge; accept retirement/NULL; required withdrawals applied in §7). Citation corrected in 5de72eb46; final consistency addendum be574c937 on a91ca6b6f, scope edits applied.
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

Equivalently, ES(p) holds iff **for some** positive integers k ≡ 3 (4) and u, v with gcd(u,v) = 1, one has uv | N and k | u+v for one choice N ∈ {A_k = (p+k)/4, B_k = (pk+1)/4} (take k = e). ES(p) fails iff this happens for no k. The ET coprimalities hold **on a hit**, not for arbitrary windows: for Type II the size bound of §7 forces k < p, so gcd(p, A_k) = gcd(k, A_k) = 1; for Type I gcd(k, B_k) = gcd(p, B_k) = 1 and t = (u+v)/k < p (from pk+1 = 4duv ≥ 2kt). Positivity of Type I uses pe+1.

Let U_s ⊂ Ẑ be the union of these II1/I4 unit classes (open) and K_s = Ẑ∖U_s (closed). Then **ES(p) ⇔ p ∉ K_s for odd primes p ≡ 1 (4)**. The open set depends on the family list:
* the seven-family union U_ET ⊋ U_s (ET Prop 1.9 list) agrees with U_s on odd primes p ≡ 1 (4), not on Ẑ (e.g. 2 lies in the II2 class (1,1,3) but in no unit slice mod 4ab);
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
2. First normalise a common factor of a, b away (allowed since e is a unit; this may lower the depth but keeps some j ≥ 1). Then take ℓ^j ∥ a = ℓ^j a′; then e = 4a′bt − 1.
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

## 3a. Exact controls against the full seven families (CERTIFIED; hand-verified; `scripts/z100_unfold_pq.py`)
Each row is a direct II2 = (Q) hit: 4ad | f+1, g = f/ℓ | 4a²d+1, box −4a²d (mod f) ≡ 1 (mod g) and ≡ ν (mod ℓ).

| ℓ | ν | (a,d,f) | −4a²d mod f | checks |
|---|---|---|---|---|
| 11 | 2 | (4,1,143) | 79 | 16 \| 144, 13 \| 65 |
| 11 | 6 | (9,1,143) | 105 | 36 \| 144, 13 \| 325 |
| 13 | 2 | (9,2,143) | 67 | 72 \| 144, 11 \| 649 |
| 17 | 3 | (2,3,119) | 71 | 24 \| 120, 7 \| 49 |

Script `z100_unfold_pq.py 17 300` confirms the 17 row; this bounded search (AMAX = 300) finds no level-1 (P)/(Q) box at 5 or 7 = 5⁻¹. Exact level-1 absence there rests on the prior exhaustive results (`notes/z78/R17_EXACT.md`, `POINTWISE_MORDELL17.md`), not on this search.
So x(2), x(6) at 11, x(2) at 13 and x(3) at 17 lie in U_ET although they lie in K_s. U1 therefore does **not** extend to arbitrary ET hits.
This does not show that all of P_11 is ET-covered (its other coordinates are not fixed to 1). It also does not refute all-seven (PC_ℓ).
For the known full-family picture see FRONTIER lines 1286 and 2304, `notes/z79/R17_ALLDEPTH.md` and `POINTWISE_MORDELL17.md`. Round 1 adds nothing to it.

## 4. Bridge, missing step, falsifier (Assessment)
* **(i) Bridge.** For odd primes p ≡ 1 (4), ES(p) ⇔ p ∉ K_s. The withdrawn slice bridge says nothing about necessity of archimedean arguments for ET or for ES.
* **(ii)–(iii)** Superseded by §7 (round-1 height/pivot text deleted).

## 5. F1–F4 (data/z58/screens)
| | status |
|---|---|
| F1 odd squares | In K_s. A square hit needs −e to be a square mod 4ab, so e ≡ 3 (4); reciprocity then gives (ab/e) = 1, but ab ≡ −b² (mod e) gives −1 (Astra replay). The U2 escape points are non-squares only under the respective character hypothesis ((2/ℓ) = −1, resp. (3/ℓ) = −1; e.g. 2 is a square at 17). |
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
uv run --offline --no-project python scripts/z100_unfold_cross.py 600          # §7 cross-pair panel
uv run --offline --no-project python scripts/z100_unfold_pellsize.py 20000     # §7 Pell-window size filter panel
```
The raw file is a digest of stdout, not a literal copy.
Raw outputs: `data/z100/unfold/round1_outputs.txt`.

## 7. Round 2 record (R2a–R2b, repaired per Astra R2; earlier §§7–9 text removed as superseded)
**Withdrawn.** Round-2 claims withdrawn:
* the Gaussian/Pythagorean class assertion;
* "Pell-like infinitude" at k = 3;
* the undefined set-size bound |S_II ∪ S_I| < φ(k)/2 (false for ordinary divisor residues even at k ≤ log p, Astra R2 §2);
* the identification of the cross merge with z94 `SIMULTANEOUS.md` §1, which splits the *modulus* k = 4ebd − p = uv, not one divisor from each of A_k, B_k;
* "generically impossible" / "almost all p" for Pell windows;
* the height bound exp(O(√p log p));
* "already barred" for Pell factorisations.

**Kept (elementary, as reviewed).**
* *k = 3 joint test.* If both §2 tests fail at k = 3, then every prime factor of A₃ and B₃ coprime to 3 is ≡ 1 (3). This concerns the §2 tests, not the actual least-denominator window: at p = 73, B₃ = 55 admits (1,5).
* *Window size bounds* (necessary conditions on a hit; upper bounds, not claimed sharp; the quadratic scale is prior, ET Lemma 2.8):
  * Type II: k ≤ u+v ≤ uv+1 ≤ A_k + 1, hence k ≤ (p+4)/3.
  * Type I: with u ≤ v, u+v = kt and d = B_k/(uv), f := 4udt − p satisfies fv = pu + t. Hence f ≥ 1, t(4u−1) ≤ 2p and k ≤ (p+1)(2p+1)/4 + 1 (slightly above p²/2).
* *P1–P3 (identities only).* Take positive x, y with x² + 1 = py² (from the least unit of norm −1 in ℤ[√p]; x even, y odd), x = 2x′, and positive j ≡ 3 (4). Then window k = jy² has B_k = (j(x²+1)+1)/4, in particular 3x′² + 1 at j = 3.
  * P2 as corrected: complementary Type I pairs uv = B_k with k | u+v are impossible (they would give (2u)² ≡ −1 mod k), so a Type I hit needs the proper cofactor B_k/(uv) > 1.
  * For local complementary pairs uv = B_k with y² | u+v, u² ≡ x′² modulo y² holds with signs ±x′ chosen independently on each prime-power factor of y².
* *Finite panels only:*
  * **Cross pairs.** `z100_unfold_cross.py 600` covers primes 5 ≤ p ≤ 600, p ≡ 1 (4), 3 ≤ k ≤ (p+4)/3, k ≡ 3 (4) and gcd(u,v) = 1. Of 445 windows with a cross pair (u | A_k, v | B_k, k | u+v), 147 have no same-k Type I/II hit (first (37, 11)). So cross existence does not imply a same-k hit on this panel. Nothing is tested about other indices or other identities.
  * **Pell windows.** `z100_unfold_pellsize.py 20000`: among the 1125 primes p ≡ 1 (4) up to 2·10⁴, **1053 fail** the necessary test 3y₀² ≤ (p+1)(2p+1)/4 + 1 for the least y₀. The next odd power has y₁ = y₀(4py₀² − 3) ≥ 4p − 3, so all higher odd powers fail too. For those 1053 inputs, no window k = jy² of the orbit can carry a hit. The 72 passing inputs (25 with y = 1) are not analysed. No density statement is claimed.

## 8. Decision: retire UNFOLD (NULL)
No forcing mechanism was found for ordinary ES at a fixed prime. Profinite compression holds only for the slice sub-menu, and no cross-merge identity was found. The Pell windows give only identities, plus the finite size panel.

**Exact bridge (for the record).** For odd primes p ≡ 1 (4), ES(p) ⇔ there exist positive integers k ≡ 3 (4) and u, v with gcd(u,v) = 1 such that uv | N and k | u+v for one N ∈ {A_k, B_k}. Hits satisfy k ≤ (p+4)/3 (Type II) or k ≤ (p+1)(2p+1)/4 + 1 (Type I). These cutoffs make a finite search; they are not a lower bound.
