# REVIEW_COVER_R1B_OPUS — cross-lab hostile review of z92 COVER R1b (Astra)

Reviewer: Claude Opus (cross-lab). Assigned diff: **exactly `e4d858249..d3b3ef9d6`**, a single commit `d3b3ef9d6`. It
changes `notes/z92/COVER.md` (§0, the §2 Proposition preamble, the §3 Interpretation, and a new §5) and adds
`scripts/z92_cover_budget.py`. I did not review uncommitted changes. I have no descendants, made no merges, and made no
edits outside this report. The R1a review is `REVIEW_COVER_OPUS.md`.

**Overall verdict: ACCEPT WITH MINOR FIXES.**
* The §5 algebra (line equations, clips, positivity, primitivity and the convergent property) is correct.
* The "U cannot overflow" proposition and the weighted occupancy inequality are correct.
* The script's enumeration of endpoints is exhaustive for the quantity it reports.
* Every table entry replays.
* One exhaustiveness statement is literally incomplete, for the **unfiltered** column only (nonprimitive and non-CF anchors). A bounded supplement shows that it does not change any table entry.
* The R1 fixes are applied correctly. One of my own R1 pointers was imprecise and should be adjusted (§5 below).
* There is no CLAIMED item. Triage stays METHOD-CX with STATUS delta none.

## 1. Line equations, clips, positivity and primitivity (all PROVED; re-derived)

**Setup.** Write f = 4std − j, k = 4sbd − p and u = 4btd − 1.

**Identities.** Subtracting from 4sbtd = pt + jb + s gives:
* fb = pt + s;
* kt = s + jb;
* us = pt + jb. ✓

**Size of s and coprimality.**
* From us ≤ p(t+b) and u ≥ 4bt − 1 we get s ≤ p(t+b)/(4bt−1). This is ≤ 2p/3, because (8b−3)t − 3b − 2 ≥ 0 for b, t ≥ 1.
* Since 0 < s < p and fb = pt + s, p does not divide b.
* (b,t) divides s and (t,s) = 1, so (b,t) = 1.
* (b,s) divides p, so (b,s) = 1.
* None of this uses the CF cut. ✓

**Convergent.** b/t − p/f = s/(tf) < 1/(2t²) exactly when f > 2st. So b/t is a regular convergent from above. ✓

**D-line.** Fix (f, t, s); then b is fixed. Next, j = 4std − f has period 4st, so a has period st. The cut f > 2st is constant along the line, and d ≥ 1 is automatic when j ≥ 1. ✓

**U-line.** Fix (b, t, d).
* j = uf − 4pt²d and s = fb − pt.
* Since j ≡ −f (mod 4), f ≡ 3 (mod 4), so f advances by 4 and a by u.
* Clip: substituting f = (j + 4pt²d)/u into f(2tb−1) < 2pt² gives (2tb−1)j < (4d−2)pt². I checked this line by line.
* Positivity: s = (pt + jb)/u > 0. ✓

**K-line.** Fix (s, b, d).
* j = (kt − s)/b. (b,k) divides p, so t is fixed mod b, and mod 4b once f ≡ 3 (mod 4) is imposed. Then a advances by k.
* Clip: 4std − j > 2st with t = (s + jb)/k gives j(k − 2sb(2d−1)) < 2s²(2d−1). Since k − 2sb(2d−1) = 2sb − p, this is (2sb − p)j < (4d−2)s². When 2sb < p there is no clip; 2sb = p is impossible.
* Positivity: t = (s + jb)/k > 0. ✓

**Only one line per key.** k ≡ 3 (mod 4) and u ≡ 3 (mod 4) are odd, and (b,k) = 1. So each key (f,t,s), (b,t,d) or (s,b,d) carries a single residue class mod 4h, and a single line. ✓

**Primitive filters.**
* U: (s,t) = (fb,t) = (f,t) = (j,t).
* K: (k,s) = (p,s) = 1, so (s,t) = (s,kt) = (s,s+jb) = (s,j).
* Hence the filter is exactly (4a+1, m) = 1 with m = 1, t or s. ✓
* Direct check: on the 174169 K-line I filtered with gcd(t,s) itself, not with the shortcut, and obtained the same J = 1795.

**Endpoints without primitivity.** The §1 certificate is an identity and needs no coprimality. So nonprimitive endpoint positions are genuine ES certificates. This is relevant to §3 below.

## 2. Capacities

**Unfiltered capacity.** Interior positions lie in [1, I], I = min(M, N−1), all in one class. Hence #endpoints ≥ J − ⌈I/h⌉. For M = N the capacity can be exceeded only if h divides N or N − 1, because ⌈y/h⌉ steps up between y and y+1 exactly when h | y. ✓

**"U cannot overflow" (PROVED; re-derived).**
* u | N: then p ≡ 1 (mod u), and at either endpoint u | t + b. But t + b < u = 4btd − 1.
* u | N − 1: then p ≡ 5 (mod u) and (u,p) = 1.
  * j = p gives u | t + b again.
  * j = 1 needs u | 5t + b. That forces (4bd−5)t ≤ b + 1, hence (b,d) ∈ {(1,1), (2,1)}. The listed (1,2) is redundant but harmless.
  * (1,1): u | 9, so u = 3, but p ≡ 1 (mod 3).
  * (2,1): u = 7 and p ≡ 5 (mod 7), whereas the hard classes mod 840 are ≡ 1, 2 or 4 (mod 7).
* The table agrees: no U column ever appears.

**Weighted unit inequality (PROVED; checked).**
* C(h,m,I) is a genuine upper bound on the interior primitive records in the line's class.
* (J_L − C)₊ ≤ #(primitive endpoint records on L).
* Summing with weights whose total through each record is ≤ 1 gives the inequality. A tuple lies on exactly one D-, one U- and one K-line, so uniform weights 1/3 are admissible.
* "Conversely … all integral steps are genuine": confirmed by brute force in §3.

**Script's capacity code.**
* `count = 1+(j−1)//(4h)+(top−j)//(4h)` equals the a-unit formula, since ⌊⌊x⌋/h⌋ = ⌊x/h⌋.
* `interior = (min(top,p−1)−1)//4` is I.
* `unit_budget` maximizes over the classes a = 1..min(h, I) on the interior range only. Truncating at `actual` is harmless for the positive part.
* The `lru_cache` key (p, top, h, m, j) is complete.

## 3. Script coverage and exhaustiveness

**Endpoint search.**
* j = 1: k ≤ s + b ≤ 2sb, so X ≤ p/2.
* j = p: the equation is symmetric in b and t. Under b ≤ t, 4X ≤ 2p + s ≤ 2p + X, so X ≤ 2p/3.
* The swap is done before the CF cut, and it preserves primitivity because (b,s) = 1 without the cut.
* The loop to 3p/4 is a superset. ✓

**Gap (required clarification, unfiltered column only).** "A line not meeting an endpoint cannot overflow … to get all endpoint records with their lines" covers only lines through **primitive, CF** endpoints. Two kinds of anchor are missed:
1. **Nonprimitive endpoints.** These exist, for every g ≥ 2 with g² | d of a primitive record: (gs, gb, gt, d/g²) satisfies the equation with the same j and f, and with f > 2g²st. My supplement found 54 at 174169, 43 at 977209 and 54 at 1083289, and none at 2521 or 3361. Since the unfiltered J counts nonprimitive positions, their lines belong to that comparison. The unit column is unaffected: a unit overflow needs a primitive endpoint.
2. **Non-CF endpoints** (f ≤ 2st). These anchor the *full* (unclipped) U and K lines, to which the sentence "not even one … overflows, including clipped capacities" also refers.

**Supplement (bounded reviewer scratch, < 25 s each).** I re-anchored at both kinds of missing endpoint and found **no unfiltered overflow**:
* Lifts, full and clipped, at 174169 and 977209.
* Non-CF anchors, full U and K, at 174169, 977209 and 1083289.
* Lifts, full only, at 1083289. I did not check the clipped version there.

So the table stands, but the exhaustion paragraph should say so, or should define the unfiltered comparison over lines through primitive CF records only.

**Independent brute force (new engine, `/tmp` scratch, 22 s).** At 2521 and 3361 I enumerated **all** CF tuples, primitive or not, by loops over (s, b, d). Here b ≤ (p+s)/(2s) follows from the CF cut, and k ≤ s + pb. I grouped the tuples by line and counted actual tuples rather than formula counts. I computed C by brute force over all classes. The results:
* every line's tuples formed a **complete** arithmetic progression of step h up to the clip, so the steps are genuine and the clip formulas are exact;
* the endpoint records were 6 for j = 1 and 10 for j = p at 2521, and 4 and 22 at 3361, exactly as in the table;
* no nonprimitive CF endpoints occur at these two primes;
* the overflow sets agree:
  * 2521: clipped D and unit D, 4 incidences each;
  * 3361: clipped D and K, 4 incidences each; unit D 4; unit K 2.

**Same-engine replay of the script** (`ulimit -v` 2–3 GB, each run < 11 s, at most 206 MB): all five table rows reproduce exactly.

| p | before/after CF cut, j=1 and j=p | overflow sets |
|---|---|---|
| 2521 | 6/6, 12/10 | clip D, unit D |
| 3361 | 4/4, 26/22 | clip D, clip K, unit D, unit K |
| 174169 | 72/72, 108/81 | unit K only |
| 977209 | 82/82, 140/109 | none |
| 1083289 | 78/78, 136/107 | none |

* At 2521, D gives (1,159,7,2,2) with h = 14 and J/C = 46/45. Both endpoints lie on this line because 14 | 630 = N.
* The 174169 K example checks: k = 23, t = 1, f = 43547, J = 1795, C = 1794. Only a = 0 is on the line, since N ≡ 3 (mod 23).
* 174169 and 977209 are ≡ 289 (mod 840) and 1083289 is ≡ 529 (mod 840); all are ≡ 1 (mod 8).

**Note on the stated timeout.** The note's replay line uses `timeout 180`; each prime individually needs ≤ 11 s.

## 4. Labels and scope

* **Labels.**
  * §5 algebra, "U cannot overflow" and the occupancy inequality: PROVED, correct.
  * Pressure table: EVIDENCE, which is conservative. The 2521 and 3361 rows now have an independent second engine (§3) and could be CERTIFIED. The other three rows are single-engine with a same-engine replay plus my anchor supplement.
* **Scope.** "Not a scalable counterexample or a bound on the actual count" is correct. The 977209 statement ("zero right-hand side for every admissible weighting") is correct for D/U/K lines given exhaustiveness, which holds for the unit budgets.
* **Gap paragraph.** Assessment only. The phase identity j ≡ −s/b (mod k) on K-lines with X = sbd = (p+k)/4 is correct.

## 5. R1 fixes

1. **§1 label → CERTIFIED: applied.**
2. **Priority: applied.** BRIDGE §17 is described correctly (rel. Dirichlet GRH, PNT and the divisor bound; tagged equidistribution on small cuts of individual rows). The novelty claim is narrowed to "simultaneous … up to near-full modulus (not h=k) at every large row". ✓
   * **Correction of my own R1 pointer.** I wrote "z84 `CAP_TO_ZERO` §6", following FRONTIER's citation. But §6 of that note is "moving the cost to a set of factors of one integer", which the note now paraphrases accurately. The Dickson prefix failure "even with every actual factor available" is **§4**, with its cap-zero version in §8. The citation should be `CAP_TO_ZERO` §§4, 8 (optional).
3. **Optional items.**
   * Applied: ineffective q, K depending on the profile, the h = k exclusion, the title, and removal of the unclear "mark" sentence.
   * Not applied, and harmless: the (2,2) pair in the §4 replay, and "nine" where "eight" would do.

## 6. Fixes

**Required (minor):** amend the §5 "Exhaustion" paragraph. Either:
* restrict the unfiltered comparison explicitly to lines through primitive CF records; or
* note that the lines through nonprimitive endpoints (g² | d lifts) and through non-CF endpoints (full lines) were also checked, citing this review's supplement, which found no extra overflow.

The unit-budget claims need no change.

**Optional:**
* Upgrade the 2521 and 3361 table rows to CERTIFIED, citing this review's independent brute force.
* Use `CAP_TO_ZERO` §§4, 8 for the Dickson prefix failure.
* Drop the redundant (b,d) = (1,2) case.
* State the per-prime runtime.

**Promotion:** unchanged from R1a. One FRONTIER §6 METHOD-CX line. §5's "three line budgets can all fail at 977209" may be appended as a half-clause. No STATUS change.

**Not checked:**
* the clipped lift lines at 1083289;
* the brute-force line enumeration above p ≈ 3400, which is quadratic in p;
* the BRAINSTORM, `GEOM_LATTICE` §5, `WILD` §6 and `Z68_SIGN` comparisons beyond checking that the pointers exist (`ES_JUGULAR` "C" is Theorem C in §7, which is correct);
* the Assessment in the Gap paragraph.
