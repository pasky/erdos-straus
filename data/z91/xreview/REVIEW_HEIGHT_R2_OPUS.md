# Hostile cross-lab review: z91 HEIGHT R2a (§§10–11) (Opus)

**Assigned:** `ad822b6f2..9cb7388b2`. Two commits:

* `7c0d2f0c5`: bookkeeping and scope fixes from R1c.
* `9cb7388b2`: new §§10–11, `scripts/z91_height_split.py`, `data/z91/height/split.txt`.

I reviewed via `git diff`/`git show` of that exact range.

**Overall verdict.** Every claim in §§10–11 is **correct as scoped**:

* the Five alternatives, Eleven lists, cascade and Dickson stress in §10;
* the moving-field Kneser bound in §11.

I found no mathematical error. The replay is byte-identical. Independent replays with a different factorization engine,
different word and box enumerations, and a brute-force check of §11 found 0 mismatches. There is no ES claim, and none is
implied. Triage NULL / STATUS delta none is acceptable.

One fix is **required (attribution)**: the §11 bound is, verbatim, LONGSHOT_PIGEONHOLE Prop 1.4 at target −1, and it is sharp
by CLASS_FORCING Lemma 4.1. Say so. One FRONTIER merge is recommended (§5).

## 1. Prior fixes (`7c0d2f0c5`)

* The Review line now cites all three earlier Opus reviews and "none §§10–11". Correct.
* O9 is applied: (10) is now labelled "ineffective".
* The R1c scope "e>1 and d≠p" now appears in §0.
* O8 (the qualifier 4i−p>4/3) and O5/O6 were not applied. They are optional.

## 2. §10 Five (PROVED rel. the negative-word decoder): correct, and exact

* **F and J.** F=(p+5)/6 and J=(5p+1)/6=5F−4. Both are odd, ≡1 mod 4 and prime to 5 when p≡1 (24).
* **Signs.** Reciprocity gives the sign χ(q)=(−5/q) on q|6L, from p≡−5 and p≡−1/5 respectively.
  * The positive classes mod 20 are 1, 3, 7, 9 and the negative ones 11, 13, 17, 19. I re-derived this as (−1/q)(q/5).
  * The primes 2 and 3 are positive.
* **Words.** If n is a negative divisor of L with residue 13, 17 or 19 mod 20, then D=3n, 2n or n respectively satisfies
  D|6L, D≡4 mod 5 and (D/p)=−1.
  * Outer family (F): r=5, m=(D+1)/5, t=6L/D gives mrt−r−t=6F−5=p.
  * Middle family (J): m=5 gives (DE−1)/5=p with E=6J/D≡4 mod 5. E=4 is impossible because v₂(6J)=1.
  * All letters are ≥2. In particular D=6L is impossible because n is odd and divides L.
  * mr−1=D in both families.
  * The decoder (DEDEKIND_ES Thm 4.5, n≡1 (4), interior length-3 word, negative A) gives ES. The script also asserts the
    Thm 4.5 4-divisibility condition on each negative word.
* **Conclusion.** Negative divisors are ≡11 mod 20, and 11r≡11 forces every positive prime r to be ≡1 mod 20. So either all
  primes are positive (split in ℚ(√−5); 3 is included, since (−5/3)=1), or all are ≡1 mod 5 (split completely in ℚ(ζ₅)).
* **Converse.** Every outer-5 word has D=5m−1 | 6F, and every middle-5 word has 6J=(5r−1)(5t−1). In the cyclotomic
  alternative the divisors of 6L are 1, 2 or 3 mod 5, never 4. So the alternatives are exact.
* **Replay.** I enumerated the words independently, looping over letters rather than divisors, with GNU `factor` and Euler
  signs. On all 1574 eligible primes ≤3·10⁵, "negative word exists ⇔ neither alternative" held, with 0 mismatches.

## 3. §10 Eleven, cascade, Dickson stress: correct

**Eleven (PROVED, elementary).**

* **Budgets.** A(11)=3K and B(11)=3T, with K≡p and T≡1 mod 11.
* **The K-side slot for p is legitimate.** If δ | (pA)² and δ≡−pA mod 11, then y=(pA+δ)/11 and z=(pA+(pA)²/δ)/11 complete
  4/p−1/A. So the K test is the full Type II window at x=A(11). The T test is the Type I u+v≡0 test on 3T. Both are
  necessary at a failure.
* **The box.** Ratios of divisors are exactly the per-occurrence {−1,0,1} box.
* **Case analysis**, writing nonresidues as −3^j with 3 of order 5:
  * Negatives with exponent 0 or ±1 are paid by the reserved 3. Only 2=−3² and 6=−3^{−2} survive.
  * Any positive non-identity occurrence (exponent ±1 or ±2), together with the 3, reaches ∓2.
  * Three negatives: signs summing to 6, then −1 from the 3.
  * T≡1 excludes {2,2} and {6,6}.
  * On the K side, {2,2} or {6,6} gives p≡4 or 3, a positive slot.
  * Converse: in all-square lists, {2,6} and singletons, the reachable exponents are ±2+{−1,0,1}, never 0. Correct.
* **Replay.** I used my own ratio-box closure mod 11 (including p and the 3) against the predicate. Over 13 428 primes
  ≤3·10⁶ (p≡1 (24), p≡±1 (5)), on both sides, there were 0 mismatches.
* **Consequence.** For T only the all-square list and {2,6} can occur.

**Cascade (PROVED).**

* **Shape of K.** If (p/11)=−1 then K≡p is a nonresidue, so the K list is {2} or {6}. Then K=r·A with v_r(K)=1,
  r≡p≡2 or 6, and r of order 10, i.e. inert in ℚ(ζ₁₁).
* **11 in the other budget.** F=2K−1 and J=10K−9, so 11|F at p≡6 and 11|J at p≡2.
* **Five alternative.** (11/p)=(p/11)=−1, so Five forces the ℚ(ζ₅) alternative on that budget.
* **Count of primes ≡11 mod 20.** Such primes are ≡3 mod 4, and the budget is ≡1 mod 4, so their count is even; with 11
  among them it is ≥2.
* **p≡1 mod 5.** At p≡6 this follows from F≡1 (5). At p≡2, the Mordell classes give p≡±1 (5). The value p≡4 puts 5 | K,
  and 5 is a non-identity square mod 11, which pays.
* **Replay.**
  * 224 cases ≤3·10⁶ with (p/11)=−1 and both 11-misses. All have the unique non-1 occurrence with valuation 1, r≡p, and
    11 dividing the predicted budget.
  * Of these, 78 also miss Five there. All have only 1-mod-5 primes, an even count of primes ≡11 (20), and p≡1 (5).
  * Separately, all 210 cases with p≡2 and a K-miss have p≡1 (5) without using Five.
* **Script counts.** The note's 5/8 branch counts are reproduced by the script, which requires both Five tests to miss.

**Dickson stress (CONDITIONAL on Dickson, rel. Dirichlet).**

* **Base rows.** All factors check by GNU `factor`: 2521 → 421, 11·191, 211, 2311; 12601 → 11·191, 10501, 1051, 11551.
  The script output gives the alternatives 'both/C' and 'C/both' with all 11-tests missing.
* **Coefficients.** M is divisible by 66·220, so the five forms are integral and fixed mod 220.
* **New primes.** Primes ≡1 (mod M) are ≡1 (20) and ≡1 (11), so they are neutral in all four tests.
* **Admissibility, checked prime by prime.**
  * At 2, 3 and 5 the forms are constant, and the base values are primes >5.
  * At 7 and 11 the forms are constant. I checked that the base values are units for both rows. For example, at 12601 the
    values mod 11 are 1, 4, 7, 6, 1.
  * At the assigned primes, the CRT valuation-one placement makes all values units.
  * Every other ℓ≥7 sees at most five roots.
* **Conclusion.** Correct. It is the same style as Z68_U7O §6A.3 Prop K ("no bounded cascade can close"). Citing it is
  optional.

## 4. §11 moving-field Kneser (PROVED): correct, but this is a prior result

* **The argument.**
  * S is the full ratio box of pX mod t. This is the z80 ES_JUGULAR §11 smallest-denominator window with m=4X−p=t.
  * The stabilizer H is contained in S and −1∉S, so |H| is odd, H lies in the squares, and [G:H]=2m with m odd.
  * p̄≠1 because p is a nonresidue. p̄≠−1̄ because otherwise −1∈pH⊂S. So the order of p̄ is 2d with d|m, d≥3, and m≥3.
  * Order 2 for any occurrence is excluded the same way.
  * Kneser with trivial stabilizer (partial products inherit it) gives 2n+1≤|S̄|≤2m−1.
  * The p slot then leaves ≤m−2 exceptional occurrences of X.
  * Parity follows from 4X≡p. No exceptional occurrence lies in −H.
* **Replay (brute force).** p≡1 (24) prime <2·10⁴, prime t≡3 (4) <min(p,1500), (p/t)=−1: 14 328 actual window misses.
  * Every claim held: |H| odd, m odd and ≥3, exceptions ≤m−2, an odd number of nonresidue occurrences all exceptional, and
    no occurrence in −H.
  * **Equality m−2 is attained**, so the bound is sharp in practice.
* **Required (attribution, R2-1).** The inequality is exactly LONGSHOT_PIGEONHOLE Prop 1.4 with t₀=−1 and per-occurrence
  sets of size 3: 1+Σ(min(2v_i+1,o_H)−1) ≤ |G:H|−1. Its group-theoretic sharpness is CLASS_FORCING Lemma 4.1 (n−1 escaping
  elements x^{±1}, with x of order 2n). The note's "cf. CLASS_FORCING §4" is only indirect, although that section itself
  says it is Prop 1.4. Cite Prop 1.4 explicitly. State that only these points are new:
  * m≥3 via the image of p;
  * the parity and complex-conjugation remarks;
  * the fixed-field reading.
* **Assessment paragraph.** It is accurate. There is no upper bound on the index, and for H trivial and
  (t−1)/2≥Ω(X)+2 nothing is forced. This matches CLASS_FORCING Prop 4.2 and the FRONTIER B3 reading.

## 5. Relation to prior known results

* **Eleven vs WORD_SIGN §2** (FRONTIER line on Words, "three outer miss cores per hard nonresidue fibre; middle misses
  include the all-square case as well as four cores"):
  * HEIGHT's full-window tests reduce the outer cores at p≡2/6 to the singleton {v}, and the middle cores to {u′,v′}={2,6}.
  * Containment check: at p≡2, WORD_SIGN's {v}, {b,u}, {u,v,v} are {2}, {4,6}, {6,2,2}. At p≡6 they are {6}, {3,2}, {2,6,6}.
    For the middle test: {2,6}, {2,2,6,6}, {2,2,3}, {6,6,4}.
  * HEIGHT's lists are subsets of these, so the two results are consistent. The thinning comes from using the full Type II
    window with the p slot, and the Type I window on 3T, instead of word divisors of 12K or 12T.
  * **Recommended:** merge this, at export, as a scoped refinement of that FRONTIER Words line (one clause) rather than as
    a new item.
* **Five.** I found no prior outer-5 or middle-5 classification in the repository (`git grep` for (p+5)/6, ζ₅, outer/middle 5).
  The z83 ES_JUGULAR §5 exact middle tests cover m|24 only. The Five classification is new as scoped. Its method is the
  standard reciprocity/decoder pattern of WORD_SIGN §2.
* **Cascade.** I found no prior statement in the repository. WORD_SIGN §1's last paragraph only suggests retesting a
  nonresidue prime of K.
* **Norm-chain context.** Z68_U7O Lemma N / notes.md §9.4 give quadratic norm conditions only. The quartic and inert
  conditions here are new, but Dickson-compatible, like Prop K.

## 6. Labels, scope, tests

* **§0 R2a.** "PROVED (rel. word decoder, reciprocity, Kneser); controls CONDITIONAL on Dickson" is correct. The decoder is
  DEDEKIND_ES Thm 4.5, which is PROVED by an exhaustive cell check.
* **Checks paragraph.**
  * The F1–F4 statements are accurate.
  * The checks are labelled "EVIDENCE, single engine". This review now adds an independent engine for §10 and a brute
    force for §11. §11 was not covered by the author's script.
  * The script also prints the control 1897561 (C/C, both 11-tests fail), which the note does not mention. Optional: one
    clause about it.
* **No claim of ES**, of a simultaneous miss, or of a conditional ES result. The Dickson rows are explicitly not failures.

## 7. Fixes

* **Required.** R2-1, attribution: cite LONGSHOT_PIGEONHOLE Prop 1.4 (and CLASS_FORCING Lemma 4.1 for sharpness) as the
  source of the §11 inequality, and scope the novelty as in §4.
* **Recommended at export.** Merge Eleven as a refinement of the FRONTIER WORD_SIGN line (§5). Mention Five and the cascade
  in WAVES only.
* **Optional.**
  * Cite Z68_U7O Prop K beside the Dickson stress.
  * Mention 1897561.
  * The leftover O5, O6 and O8 items.

## 8. Coverage and not checked

* **Replays** (all well under 90 s, `ulimit -v` ≤3 GB):
  * byte-identical replay of `split.txt`;
  * independent Five/Eleven/cascade checks via GNU `factor` (Five words ≤3·10⁵, Eleven and cascade ≤3·10⁶);
  * the p≡2 ⇒ p≡1 (5) check;
  * the §11 brute force on 14 328 misses;
  * primality of the base rows.
* **Not checked.**
  * DEDEKIND_ES Thm 4.5 was not re-proved; I relied on its PROVED status and on the script's assertion of its
    4-divisibility conditions.
  * The Dickson construction was checked by hand, not numerically.
  * I did no literature search outside the repository and no Lean work.
