# Opus hostile review: z100 MULTIPLE (R1a), at exact commit 60d0396b3

Reviewed: `git show 60d0396b3:notes/z100/MULTIPLE.md` and `git show 60d0396b3:scripts/z100_multiple.py`. The parent commit is c10f70b95.
Reviewer: Claude Opus (cross-lab relative to the author). Dependencies: none beyond elementary arithmetic and SymPy 1.14
(`factorint`/`isprime`, deterministic below 2⁶⁴; `divisors`/`primefactors` in my engine).

## Verdict (summary)

| item | verdict |
|---|---|
| §1 midpoint test (1) ⇒ ES(p) via T | **Correct.** |
| §2 cost lemma (gcd of column costs divides 2; odd prime power ⇒ one cost 1 per column; shapes (r,1,1)/(1,s,t)) | **Correct.** |
| §2 column parametrisation (2L=rX+a, 2M=X+ra′, aa′=X², (a,r)=1, parity, positivity, converse) and equation (2) | **Correct.** I re-derived it, including the positivity of both factors and the converse gcd(r,L)=1. |
| §2 cutoff (H, the r bounds, 1/L≠D, J≤pUL) | **Correct but loose.** The 2X<p bound is actually r<2a/(p−2X); the stated pa/(p−2X) is weaker but still valid. 1/L≠D requires p≡1 (4), which the setup assumes. |
| §2 mod-q controls and their non-vanishing | **Correct.** |
| Label PROVED (finite reduction) | **Warranted.** |
| §3 script completeness | **BUG (required fix).** The all-mixed branch imposes *two* incompatible normalisations, which loses matches. There is a confirmed missed hit at 241. |
| §3 nulls at 2521, 3361 (and 97, 193, 577), all odd prime powers | **Survive** the corrected script, an independent engine and a definitional brute force for small m (below). |
| Triage METHOD-CX, STATUS delta none | **Agree.** Scoped promotion to FRONTIER §6 as one METHOD-CX line is warranted **after** the script fix and replay. |

No claim about ES itself is made or implied. The scope ("one simultaneous three-column rule … not a failure of ordinary ES")
is accurate.

## 1. Mathematics, checked line by line

* **(1) ⇒ ES.** If m(A_i+B_i) | 2A_iB_i then 2/T_i = m/A_i + m/B_i. Summing over the columns gives Σ2/T_i = 2m·4/(mp), so ΣT_i⁻¹ = 4/p. ✓
* **Costs.** Write m/A=r/L and m/B=r′/L′ in lowest terms. If an odd prime ℓ divides both r and r′, then from T(rL′+r′L)=2LL′
  we get ℓ | LL′, which contradicts (r,L)=(r′,L′)=1. ✓ For odd prime powers the costs are q-powers with gcd 1, so one of them is 1.
  Both rows are nonscaling, so each has a cost >1. Three columns can then hold at most one row with ≥2 costs >1. This gives the
  shapes (r,1,1)/(1,s,t), with s=1 the common-paid case. ✓
* **Column.** (2L−rX)(2M−X)=rX², and r | 2M−X because L(X−2M)≡0 mod r. Then a=2L−rX and a′=(2M−X)/r. Both are positive,
  since if both were negative then r/L+1/M>4/X. (a,r)=(2L,r)=1 because r is odd. The parity a≡a′≡X holds. For the converse,
  gcd(r,(rX+a)/2)=1. ✓ Equation (2) is half the normalised A-row, and the B-row then follows. ✓
* **The least m and "however large".** If A_1=mL/r, then the cost of A_1 at every multiple m of lcm(r,s,t) is again r. Hence a
  normalised hit at lcm(r,s,t)=q^e is a hit at every q^k with k≥e, and a null over all normalised data is a null over all k. ✓
  The brute force confirms this: the 13-hit at 27 reappears at 81, and the 241 m=5 hits reappear at 25.
* **Cutoff.** 1/W+1/V = D + a/(XU) because r/U = 1/X − a/(XU). ✓
  * **2X<p.** Positivity gives 2Xa > (p−2X)rX, i.e. **r < 2a/(p−2X)**, which is stronger than the note's pa/(p−2X). Either
    way r<pX², U<pX³+X², and L≤2pU because the numerator of (2U−pr)/(pU) is at least 1. ✓
  * **2X>p.** L<2/D=2pX/(2X−p), and the floor is fine. ✓
  * **1/L≠D.** 2/p=1/X+1/L ⇔ (2X−p)(2L−p)=p². The divisors of p² are ≡1 (4), so L is odd, whereas W and V are even. ✓
    This **requires p≡1 (4)**. The setup assumes it, but the script does not assert it (see §4, optional).
  * **The two regimes.** If 1/L>D, then the gap |1/L−D| ≥ 1/(pXL) gives r < apL/X ≤ pXL. If 1/L<D, then J<pXL, and
    r ≤ 2LJ follows from (2) reduced, using (r,U)=1. Together these give R=2pXH² in the code. J≤pUL. ✓
* **Mod-q.** For the A-row with q|r and q∤U: p(V+W)≡2VW, V≡Z, W≡Y (all-mixed) or Y+b (common). ✓ For the B-row in the
  common case: (2X−p)(Y+b′)−pX. ✓
  * **Non-vanishing.** The common case uses the even-denominator argument, and the all-mixed case uses 1/X=2/p. ✓
  * **A filter the note does not mention.** In the all-mixed case the B-row (1,s,t) gives **q | 2X−p** directly: p≡4M≡2X
    mod q. I used this in my independent engine (§3).

## 2. Required fix: double normalisation in the all-mixed branch

§2 normalises the all-mixed case by **W≤V**, the order of the A denominators. The cutoff (`Y >= H` return, the s-loop bound
`(H−Y)//b`) and the check `V < W: continue` rely on W=min(W,V). However, `run()` *also* discards every orientation with
`T1[1] > T1[2]`, i.e. it imposes **Y≤Z**. Swapping columns 2 and 3 can achieve one of these orders, not both. Every match with
Y<Z but W>V is therefore lost. This contradicts §3's "Try every orientation".

**The miss is confirmed** at p=241, m=23:

    A=(1386, 8381016, 92191176), B=(1518, 364392, 16632), T=(63, 30366, 1446)

Here T has Y>Z. The original script reports one all-mixed hit at 241, while the corrected script, my engine and the
definitional brute force at m=23 all find two.

**The fix.** In `run()`, drop the `if not common and T1[1] > T1[2]: continue` filter, and try all orientations in both
branches. Rerun and update §3. The quoted nulls are unchanged.

**Optional wording.** At 13 there are **two** all-mixed hits at 27, both with T=(5,10,130). The second is
(105,540,49140)/(189,180,1820). "One hit at 27 uses …" reads as uniqueness. The script's common-case counts double-count row
exchanges. The note does not quote those counts.

## 3. Independent replays (all under 90 s each, `ulimit -v` ≤ 2000000, one process, run in /tmp)

1. **The original script, verbatim** (`git show 60d0396b3:scripts/z100_multiple.py`), on 13 97 193 241 409 577 2521 3361, ran in
   9.7 s. Triple counts: 4, 8, 6, 8, 15, 18, 9, 15. Hits: **13 mixed 2**, 241 mixed 1, 241 common 4 (row-swap
   duplicated), 409 common 2; every other entry is 0. The 2521/3361 lines also replay under the note's `ulimit -v 500000`.
2. **The original with the T1 filter removed**: the same, except **241 mixed 2**. The nulls at 97, 193, 577, 2521 and 3361 hold in
   both branches.
3. **An independent engine** (my own code). It enumerates targets via `sympy.divisors((px)²)` and checks them with Fractions. It
   tries all 6 orientations and normalises W≤V. For q it uses **only q | 2X−p** in the all-mixed case (B-row; not the note's
   A-row integer), and **only the B-row integer** in the common case. V comes from the Fraction residual. The c and t values are
   recovered by looping over the divisors of Z² (not the note's gcd trick). Each hit is rebuilt as actual rows A and B and checked
   against the definition. Results: identical hit sets to replay 2 at 13, 97, 193, 241, 409, 577 and 2521 (90 s for the batch), and
   at 3361 (70 s, run separately). In particular, **2521 and 3361 have 0 hits in both cases.** The triple counts 9 and 15 also
   match.
4. **A definitional brute force with no reduction.** It enumerates all solutions of 4/(mp) whose row is not entirely divisible by m,
   and tests all pairs and all column bijections against (1) for odd prime powers m:
   * p=13, m≤81: hits only at 27 (2 matches × row swap) and 81 (the scaled ones).
   * p=97, m≤27: none.
   * p=241, m≤25: hits at 5, 23 (both matches) and 25, exactly as the reduced search predicts.
   * p=2521, m≤25: none.
   * p=3361, m≤13: none.

The decisive nulls therefore have two engines that share the reduction (which I re-derived) but use different q-filters, divisor
recovery and orientation handling, plus a reduction-free check at small m. **With the fix applied, the 2521/3361 nulls meet the
CERTIFIED bar** (exact; two engines; reduction reviewed). Until the fix is committed and replayed, keep EVIDENCE.

## 4. Optional changes

* Assert p≡1 (4) in the script. Both 1/L≠D and the non-vanishing of the common integer use it. At p≡3 (4), `odd_primes(0)` could
  trip the assertion.
* State the sharper r<2a/(p−2X).
* Mention the simpler all-mixed necessary condition q | 2X−p. It is much stronger than the A-row integer, because |2X−p|<p for the
  first column of a sorted solution.
* The phrase "preserve one pair ratio" in the 241 example would be clearer as "A_2/B_2 = A_3/B_3 = 483".

## 5. Not checked

* The (★)-zero status of 409 and 577 (F4), and the F2 cross-references.
* The priority and novelty claims against `ES_CONNECTIONS_TODO` Z1812, `DELTA_TRANSPORT` §3.3 and `AMPLIFY_EXCEPTION`.
  I only skimmed `notes/z93/DIRECT.md` §§6–8 and confirmed that it is a different (projective-chord, 2/p-donor) test.
* Composite or even m: not claimed.
* p other than the 8 listed.
* There is no Lean formalisation.
* The brute force covers only small m. The all-k claim rests on the reviewed reduction plus the two reduced engines.

## 6. Recommendation

Fix the orientation filter, rerun §3, and amend the 241 and 13 hit statements. After that, accept the result as **METHOD-CX**:
PROVED reduction, and CERTIFIED nulls at 2521/3361 for all odd prime powers m. It gets one FRONTIER §6 line and no STATUS change.
The headline survives the bug, because no quoted null changes.
