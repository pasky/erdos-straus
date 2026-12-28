# Hostile cross-model review of z124 SPLIT §§3–5 (Opus 5.5)

Target: `notes/z124/SPLIT.md` at `7f1ff478d` (Astra lane; diff `903e8d724..7f1ff478d` = this one note, no scripts or data).
Reviewer: Opus 5.5 (Claude), side agent `z124-rsplitb`. Primary scope §§3–5; §§1–2 are covered by a separate review and
were used here only at their interfaces (the arm matrices (1)–(2) were re-derived). Internal review only.

## Verdict

**ACCEPT-WITH-FIXES.** I found no mathematical error in §§3–5. The cut test (5), the balance lemma (6), the
factor-count bound (7), the Type I exit (8) and the four §5 profile rows all hold. I checked them by hand and by an
independent exact replay (below). The fixes concern scope and wording: what actually breaks the §2 restriction, the
12601 example, the primality used in (5), and how §5 relates to known window results. **No CLAIMED proof of ES; no major
flaw.** Triage: **BARRIER-SCOPED** for the note as a whole is acceptable. §§3–5 by themselves are **NULL/METHOD**: (5) is
a restatement of a size-restricted subset of Type II at the denominator X, and §5 is the p-containing half of the known
window analysis. STATUS delta: **none**, as proposed.

## 1. Hand audit

* **(1).** `p=k²+4dY`, `4X=p+k`, `kT=X+Y`, `kx=hp+Y`, `X=dY+hk` are re-derived using `4dh=d(k+1)` and `(k²−1)T=4hP`. ✓
  Replay: the full U and V arm matrices equal `[−k,2d;−2Y,−k]` at 3361 for every layout with `T>h`. ✓
* **§3 cut formula.** For `F=(1,j), G=(i)`, `M=[p−4i, 2((4i−p)j−i); 2, 1−4j]`, so `λ=1/z`, and the ORBIT (2) test is
  `z | gcd(i,j)²`. In the original U orientation `F=(X), G=(1,j)` the matrix is `[−k,−2;−2z,−(4j−1)]`, and
  `4j−1=(p+4z)/k=L`. ✓ `gcd(i,z)=gcd(i,pj)=gcd(i,j)` needs `p∤i` (primality, see Fix 4). The step `z|gcd(X,z)² ⇔ z|X²`
  holds valuation by valuation. ✓
* **Positivity.** On U, `z` increases in i. `z(X−1,j)≤(k−4)T−X+1<0`, because this is equivalent to `Y+1<4T`. ✓ On V,
  `z(x,j)=Y−(h−j)(4T−1)`, which forces `j=h`. `z=ki−hp≡Y`, and `z | gcd(h,z)² ⇔ z|h²`. ✓
* **Overlap.** U: the images of −1 and 0 are `(k−2)/(2z−L)<0<2/L`. That edge crosses the imaginary diagonal of Q. V: the
  images of 0 and ∞ are `2/k<1<L/2z`. That edge crosses the side `Re=1` at height `√((1−a)(b−1))>0` and enters Q. ✓
* **Remaining U cuts** `(X,1),(1,j)`: `z=(X−jk)/d≤X/d<Y+k`, with `z≡Y` mod k. So `z≤Y` and nothing new arises. ✓
  **V cuts with the final g A** are not actual (the four-vertex argument). ✓
* **Controls.** At 3361 the output is `(841,10,29;1,290,29)`; at 4201 the V cut `z=3, i=1146` gives
  `(1146,1,3;1,3,382)`; at 12601 scale 1/3 gives `(1065,2,9;3,6,355)`. All satisfy EISEN (7) exactly, with
  `E=3,383,179` and `q=1159,11,71`. `3365=5·673`, `4205=5·29²` and `12605=5·2521` have no factor ≡3 mod 4. ✓
* **(6).** `z=Xb/a` is an integer dividing X², and `z≡−X≡Y`. Failure of the U test means `z≥Y+k`. The converse holds
  by splitting the valuations of `z/X`. `X/(Y+k)<d ⇔ h<d`. ✓
* **(7).** For a minimal signed representation of −1, the partial products are distinct mod ±1, so `r≤m/2`. The unused
  occurrences have no subproduct ≡1, since such a subproduct would be at least `k+1` and multiplying it into the larger
  side would break (6). So there are at most `m−1` of them. A prime ≡1 mod k is excluded from both places. ✓ (Valid
  for composite k.)
* **(8).** `4z≡−1`, so `pz≡−X`. Both completions are integral, and `(ky−pX)(kw−pX)=(pX)²` gives `4/p=1/X+1/y+1/w` with
  `p` dividing y only. ✓ Primality is not used here.
* **§5 rows.** p≡1 (840) gives `X₃` odd, `2|X₇` with `3,5,7∤X₇`, `3|X₁₁` with `X₁₁` odd, and `2|X₁₅` with `X₁₅≡4` mod
  15. Each row checks:
  * At 3 and 7, the pairs `(ℓ,1),(ℓ,2),(2ℓ,1)` have ratios ≥5, 6.5 and 26, all above d.
  * At 11, the targets 8, 10 and 7 come from the multipliers `1,3,9`. Cauchy–Davenport on `{1,3,9}·{1,t,t²}` fills C₅.
    Also `2³≡8` and `6³·9≡8`. In the converse the exponent ranges are `[−6,2]` against the target 3 mod 10, and the
    Type II range is `[−4,4]` against 5.
  * At 15, `13·2≡14·4≡11` and `2·7³≡11`; there is also the coset parity. ✓ `p>225` is exactly `T>h` at d=14.

## 2. Independent replay (fresh Python, exact arithmetic; scratch scripts in `/tmp`, not committed)

| check | coverage | result |
|---|---|---|
| (5) ⇔ the set of actual degree-one tilted folds on U and V | **every** prefix pair of both arms, both tape orientations. The ORBIT (2) test, the c of (4), and open overlap by an exact Klein-model separating-edge test. All primes p≡1 (8) below 6000 (460 layouts), plus all layouts at 3361, 4201 and 12601 | 0 mismatches. The z sets coincide exactly. Every passing `(X,1),(1,j)` cut has z in the predicted set. All passing V final-A cuts are non-actual |
| convention sanity | ORBIT matrices at 3361 `(29),(29,10)` and 21841 `(8,18),(684)` | reproduced |
| (6) iff and (7) | all p≡1 (8) primes < 10⁶ and all layouts with T>h: 82 870 layouts, 49 003 U-failures, 1 542 with an opposite pair | 0 violations. The bound (6) is attained with equality |
| §5 rows | all 9 632 primes p≡1 (840) < 3·10⁷ (implications checked row by row, which is stronger than the joint premise) | 0 violations. The mixed-11 case occurs 735 times, and no Type II arises there. All four layouts fail U, V and (8) at 749 primes |
| §5 rows at 11 and 15 as group statements | exhaustive residue-occurrence multisets: 11 with counts ≤3 per class and 3 present; 15 with product ≡4 and 2 present | the profiles are **iff** for failure of (8). 0 mismatches |
| F1 | odd squares n<1500 with all layouts (5 320) | V and (8) never pass. U and opposite pairs pass only when `gcd(n²,k)>1` (632 cases, Fix 4) |

**Not checked.** §§1–2 (other review). Upstream ORBIT, SWITCH, TRANSPORT and THREE geometry, beyond reproducing the
conventions. Whether the "tree itinerary" join realises the cuts as actual paths, beyond open overlap. Reversed or star
arms and `U_s` for s>1 in §3. Priority of §§4–5. Any sweep above the stated bounds.

## 3. Required fixes

1. **§0 Result / §3 opening: what breaks the restriction.** At 4201 the V cut passes at **scale 1**: λ=3 and g_A=3, so it
   is a literal tilted fold. Redistribution (t≠1) is therefore not what breaks §2; the tilt λ≠1 does. Say "a tilted
   (literal or redistributed) fold at a cut".
2. **§3 12601 control.** Only *that cut* needs scale 1/3. The prime 12601 also has literal degree-one cuts: d=2 with
   z=23 or 137 (`X=3151=23·137`), and d=30 with z=4, on both U and V. Add one clause so that readers do not infer that
   12601 needs redistribution.
3. **§3 "a B with the other tape empty … portal rule".** These cuts have λ<0 in either orientation (`−jp` or `−1/(jp)`),
   so they fail the fold test outright. State this; the SWITCH dependency is then unnecessary there.
4. **Primality in (5).** The step `gcd(i,j)=gcd(i,z)` and the unit claims need p prime (in general, `gcd(N,k)=1`). At
   odd squares with `k|N`, the arithmetic of (5) passes spuriously. Add this to the F1/F3 rows: (5) is asserted only for
   prime p.
5. **§3 scope sentence.** "The full test for an actual cut" should read "on U=U₁ and V from O, both tape orders". It does
   not cover `U_s` (s>1) or the reversed arms; §0's "original two arms" is correct and should be echoed here.
6. **§5 premise.** The 3 and 7 rows use only the U test, and the 11 and 15 rows use only (8). Say so in the theorem
   statement (it is a stronger and cleaner result), instead of the joint "cut tests and (8) fail at all layouts".
7. **§5 relation to known results.** (8) is exactly the p-containing half of the GAP_ES §3 window criterion
   (`pz≡−X ⇔ p·b/a≡−1` with `z=Xb/a`), i.e. ET Type I at the denominator X. The 11 mixed profile is the GAP_ES §10 exponent
   pattern. Say this, so that the 11 and 15 rows read as a refinement of known window obstructions, not a new obstruction.
8. **§4 title.** "including when a whole window was missed by U" is unclear. Suggested: "size test for U given ordinary
   Type II at X". Note also that equality in (6) occurs.
9. **§0 Review line.** Record this review and the §§1–2 review when the fixes are applied.

## 4. Debate points (no change required)

* (7) is weak, because Ω(X) ≤ 3φ(k)/2−1 is rarely binding. The note correctly presents the "half-subgroup plus Ω"
  input as a fixed-p sufficient test with no density claim. I agree that nothing here forces a cut at a prescribed prime.
* The 749 primes below 3·10⁷ at which all four small layouts fail every test show that §5's profiles are jointly
  satisfiable in practice. The note does not claim otherwise, and it should not suggest that the joint profiles are
  close to inconsistent.
