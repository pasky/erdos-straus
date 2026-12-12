# Hostile cross-lab review: z91 HEIGHT R1b supplement (Opus)

**Assigned:** `78578bcd6..388b1f3ac`, two commits:
* `c51304b69`: R1 restatement and wording fixes;
* `388b1f3ac`: new §§5–7.

Only `notes/z91/HEIGHT.md` changed. I reviewed via `git show`/`git diff` of that exact range, not uncommitted work. The prior
review is `REVIEW_HEIGHT_OPUS.md` (R1a, `d158137a8`).

**Overall verdict.** Every claim in R1b is **correct as scoped**:
* the elementary full normalization;
* the abc pair test (5), block test (6) and growing-progression corollary;
* the abc rectangle test (7);
* the support-only completion and its exact reduced denominator;
* the PROVED synchronization (sharing) lemma;
* the abc unequal-ratio test (8) and its equal-ratio degeneration.

I found no error. The prior R1 is resolved. No ES claim is made, and none is implied. Triage NULL / STATUS delta none
remains appropriate. All three fixes below are optional; none is required.

## 1. Prior R1 and optional items
* **R1 resolved.** The Theorem now holds "uniformly as primes p≡1 mod 8 grow, for every positive e≡3 mod 8 with (p,e)=1, p^η≤H,
  eH²<p". This covers the §4 application. The proof is unchanged and needs only coprimality of (p,em²).
* **Optional items:**
  * O1 resolved: Langevin/Elkies and Granville 1998 are now named.
  * O3 resolved: the three wording fixes are in.
  * O2 and O4 were not taken up. That is fine.
* **Corollary.** The "(e/p)=−1" qualifier is now correctly attached to the valuation-one corollary.

## 2. §5 full normalization (elementary): correct
* **Range and bound.** The least denominator X satisfies p/4<X≤3p/4, so p∤X, and p divides y or z.
  * If ph is largest, h ≤ X·y ≤ X·2pX/(4X−p) < 2p³.
  * If ph is the middle denominator, h ≤ 2X.
* **Cell algebra.** D=(4h−1)X−ph=sA with s=gcd(4h−1,p). Then (A,m)=(Ph,m)=1, because m|4h−1 and (m,P)=1 for both s.
  Also (A,P)=1, and m·Xh≡Ph² mod A. So the reduced denominator of PXh/A is exactly A/gcd(A,h²)=U. This holds in the s=p
  rows too.
* **Replay** (scratch, exact `Fraction`):
  * I enumerated *all* solutions with least denominator first for every prime p≡1 (4), 5≤p<400. Each maps to a cell
    (X,h) with h≤2p³, U=1, and the recovered third denominator.
  * D=sA and denominator(PXh/A)=U were checked on 3000 random cells per prime, deliberately including s=p rows.

## 3. Pair test (5) and block test (6), CONDITIONAL on abc: correct
* **(5).** We have A_i−A_j=m(i−j), and c=gcd(A_i,A_j) divides i−j because (A,m)=1. Outside h, v_q(U)=v_q(A). A prime divides
  a primitive entry iff the two valuations differ, i.e. iff it divides R_ij. So rad(ab)≤rad(R_ij)rad(h). The abc step
  and the cancellation of c are as written.
* **(6).** E_j=Y+jZ with gcd(Y,Z)=1, so gcd(E₀,E₁)=1 and no prime divides all entries. Every prime outside h of some E_j
  therefore has unequal valuation in A (the shared v_q(C) cancels) and lies in R. The marks are 0, ∞, −1,…,−(k−1):
  k+1 linear forms, giving M^{k−1−ε} by the Langevin bound already reviewed in R1a. Correct. The warning about not
  deleting primes of C is right.
* **Growing progressions.** I re-derived the argument:
  * Inside a block starting at j, the content is still C, because gcd(E_j,Z)=1.
  * M=E_j≥jZ≥√N, and the bound is Σ log(E_i/rad_out E_i) ≤ 3 log M + log h + O_k(1).
  * Since h≤2p³ and M≥p^{δ/2}, log h/log M ≤ 6/δ+o(1). So there are O_{δ,η}(1) exceptions per block of length k.
  * Taking p→∞ and then k→∞ gives the o(N) bound, uniformly in h and in the progression.
* **Optional (O5).** (5) is vacuous in most rows. A≤mX≤3ph while rad(hm) can reach ≈4h², so the right side is
  automatically met once h is around p or larger. Only (6) and the growing version have real content there. A one-line
  remark would avoid over-reading (5).

## 4. Rectangle test (7), CONDITIONAL on abc: correct
* **Determinant.** D is bilinear in (X,1),(h,1) with matrix [[4,−1],[−p,0]]. Hence
  det = (i−j)(h−k)·det = −p(i−j)(h−k). Checked symbolically and on random cells.
* **Valuation equality.**
  * Away from p, a prime lost in D→U divides h and A, hence X. A prime outside G therefore cannot be lost in any of the
    four cells.
  * At p, s depends only on h and cancels between (i,h) and (j,h). If p|h then s=1 and p∤A.
  * Replay: for p∈{241,409,3361}, I checked the determinant and, prime by prime, equal valuations of V and the D-ratio
    outside G on ≈1000 random rectangles, deliberately including s=p rows.
* **Example arithmetic.** X∈[p/3,p/2] and h∈[p,2p] give D≥(p/3)(h−1), so L≫p⁴. With G≤p² and gaps ≤p^.1 this gives
  rad V≫p^{.8−4ε}. Correct.
* **Optional (O6).** The closing sentence about paying cells "not expected to be near each other" is a heuristic. Label
  it Assessment.

## 5. §7 support-only completions, sharing (PROVED), ratio test (8): correct
* **Support-only completion.** For t<p, X=i_t lies in the §5 range. D(i_t,h)=th−i_t, so h_t=i_t(1+w)/t gives D=i_t w.
  The reduced denominator is w/gcd(w,i_t), because (w,t)=(w,1+w)=1 and p∤i_t. Replay: on 52 instances (p=241, 3361,
  5101441; q≤13; t<4000) it equals the §5 U. So a hit at such a completion is equivalent to w|i_t.
* **Sharing lemma.** I checked the reciprocity step: (q/t)=(t/q)(−1)^{(q−1)/2}=(−p/q)(−1)^{(q−1)/2}=(p/q)=(q/p)=−1.
* **Coverage.** (i_t/p)=(t/p)=(p/t)=−1 forces an odd negative prime of odd valuation. Oddness uses (2/p)=1, i.e.
  p≡1 (8), which holds for hard primes. Replay at p=3361: all 117 primes t≡3 (4), t<p, with (p/t)=−1 are covered, and
  Euler's criterion holds for every grouped (q,t) with q≤23.
* **Euler step.** The (t−1)/2 are odd, so their lcm is odd, and q^M≡−1 at every member.
* **Miss criterion.** ord_t(q)=2d with d odd, and q^k≡−1 iff k is an odd multiple of d. So on a miss
  v_q(i_t)<ord_t(q)/2. Correct.
* **(8).**
  * (w+1)/(v+1)=t h_t i_s/(s h_s i_t) is exact.
  * C=gcd(w+1,v+1) is prime to g and divides w/g−v/g.
  * The primes of the primitive pair are those of the reduced ratio, which lie in rad(h_t/h_s)·rad(t s i_t i_s).
  * g's primes lie in rad(i_t i_s).
  * Using only the marks 0,1,∞ makes it uniform in p. Correct.
* **Stress example.** I replayed the note's snippet (OK) and recomputed it independently:
  * i_71=858 and i_379=935 each contain exactly one 11.
  * The half-orders are 35 and 27, and M=945=lcm(35,189).
  * The reduced ratio is 858·379/(935·71)=29562/6035.
  * 1015=945+ord_71(11) preserves the first congruence.
  * The 241 aside also checks: (7/241)=(3/7)=−1, i_11=63=7·9 and i_67=77=7·11.
* **Degeneration logic.** With w=v the difference is 0, so (8) is inapplicable. With w=q^{M+ord}, w/g−v/g is fixed, so (8)
  forces rad(h_t/h_s)≫_{p,ε}L^{1−ε} at bounded real value. This is a correct conditional consequence of abc on
  1+q^{M+o} versus 1+q^M; it does not contradict the claim.
* **Obstruction paragraph.** It is an accurate Assessment: maximal sharing gives a zero difference rather than a nonzero
  difference with low radical, and nothing in U>1 forces the reduced h's to be smooth.

## 6. Labels, §0, screens
* **§0.** "R1b: CONDITIONAL on abc (estimates); PROVED (synchronization)" is correct.
  * The normalization is correctly called elementary in the text.
  * "Private radicals" is qualified in §5 ("a prime can still recur at differences divisible by it"). Optional (O7):
    carry that qualifier or "outside h and the content C" into the §0 sentence.
  * The Review line will need this file added for §§5–7.
* **Screens.** The R1b screen paragraph raises no new numerical claims beyond the 241 and 3361 examples, both verified.
  The F1–F4 data of R1a is unchanged.
* **Triage.** NULL with no STATUS delta remains right. The R1a suggestion of an optional FRONTIER §6 METHOD-CX line could
  absorb the R1b point, for example: "abc ratio tests on the unpaid matrix: maximal synchronized sharing gives equal ratios
  (zero difference); HEIGHT §7".

## 7. Fixes
* **Required:** none.
* **Optional:**
  * O5: note that (5) is vacuous once h is around p or larger.
  * O6: label the rectangle heuristic as Assessment.
  * O7: tighten the "private" wording in §0 and add this review to the §0 Review line.

## 8. Coverage and what was not checked
* **Replays.** Python scratch scripts, all under 25 s with `ulimit -v` 2 GB:
  * §5 normalization, by exhaustive solution enumeration for p<400;
  * §5 cell algebra and §6 rectangle valuation equality, on random cells;
  * the §7 completion denominator on 52 instances;
  * §7 sharing coverage at 3361;
  * the note's §7 snippet.
* **Not checked:**
  * the asymptotic (6)/(7)/(8) conclusions numerically (they cannot be tested);
  * `CAP_DOWN.md` §3, which was not compared;
  * the radicals of 1+11^{945}/1+11^{1015}, since factoring them is infeasible and the note does not need them;
  * any literature search;
  * any Lean formalization.
