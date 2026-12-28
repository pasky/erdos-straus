# Hostile cross-model review: z124 TILT (Opus 5.5 on Astra)

Target: `notes/z124/TILT.md` at `ea69f5f36` (diff `903e8d724..ea69f5f36`: this note only, no scripts or data).
Reviewer: Opus 5.5 (side agent z124-rtilt). Verdict: **ACCEPT-WITH-FIXES** (all fixes are form or scope; no mathematical error found).
Triage agreed: **NULL** (structural lemma for descent). STATUS delta `none` is correct. No claim of ES, Type II or a winding improvement, and none is implied.

## 1. Coverage

* **By hand, line by line:** §1 recurrences (2), the invariant `xy−dz=p`, the boundary values (`E_{−1,j}=pK(b₂…b_j)`, start `(1,0,0,−p)`), the matrix forms of both steps, the parity pattern (`E_ij` odd iff `i≡j mod 2`), positivity by ratio monotonicity, the reversal/complementary-neighbour rule, the join criterion (3) including the 2×2-block uniqueness argument, closure, the depth-8 substitution corollary, and the recentering formula (`−x/d+i√p/d ↦ y/d+i√p/d`, heights `>1/2` iff `d<2√p`, no ties, counts inside the next runs). §2: scale law (4), the integrality range `t=T/g, T|gh`, `2h|x, 2g|y`, the even-depth test (5) (my own derivation gives `d | T′u+Tv`, which is equivalent under `T′↦gh/T′`), and the odd-depth rule (6). §3: both selectors, straight and crossed, both directions, the automatic mate congruence, compatibility, `N<M`, and the reduction (8). §4: (9), the step bound, and (10) via `f_i²−f_{i−1}f_{i+1}=p`. §5: all three bullets, (11), (12) and (13), and the quantifiers.
* **Independent replay** (my own Python, separate from the author's; `uv`, `ulimit -v 1e6`, each run under 90 s, one process). It enumerates formal positive paths by (2) with labels at most `2p` and depth at most 8 at p ∈ {13,17,29,37,41,53,61,73}, which gives 1412 closed pairs, and separately the winding-one pairs at 3361.
  * **Closure:** every closed pair satisfies `D F = J G J D` exactly as integer matrices.
  * **Rectangles:** all entries are positive, none is divisible by p, the reversal identity `E_{n−i,m−j}` holds, and every pair has `n+m≡0 mod 4`.
  * **§4:** on the min-sum shuffle, (10) and `|Δd|<√p` hold.
  * **§5 bullet 2:** a (7) hit exists at every odd split `s+t=L−2` (4100/4100).
  * **Scaling (4)/(6):** checked on 58 560 rescaled prefixes, neighbours included.
  * **§3 iff:** brute force over all two-step continuations, building the output and testing the matrix identity, against the prediction of (7) on 600 random prefix-state pairs. They agree 600/600, with 90 hits of both kinds.
  * **(5) iff:** brute force over `T,T′` against the prediction on 4915 even-depth prefixes. They agree 4915/4915, with 1628 hits.
  * **(8):** agrees with direct divisor enumeration on 7284 cases.
  * **Recentering:** grid-sampled overlap of `Q` and `MQ` is found at **all** 4794 cuts with `d<2√p`, including those at 3361. Without recentering only 3083 of these cuts overlap.
* **3361 control:** I reran the note's script verbatim and got exactly the stated output: `(1,29)` has the straight hit 3 and crossed hits `3·1159`; `(5,25)` has only `39·99`. Both tapes, `(29,290,1),(29,10,841)` and `(5,5,34),(170,1,25)`, are verified returns. Their rectangles are `[[1,58,1159],[58,3,2],[33639,1682,1]]` and `[[1,340,679],[10,39,68],[99,50,1]]`. For `(5,25)`, (13) checks out: 5, 25 and 125 are not 1 mod 39 or mod 99.
* **(12)/(13) at r=1:** over 60 primes in [1001, 9000), 0 violations at the min-sum optimiser.
* **Not checked:** EISEN §10 realization and the SWITCH §1 no-wrap input to `p∤d` (taken as inputs; `p∤d` is supported numerically only); the "rotated chart by S" sentence in §1 (the recurrences were verified directly instead); ★ membership of the 3361 example; the F-screens beyond reading; priority. No primes with `r>1` were available, so bullets 1 and 3 were checked only as implications, at r=1 and at arbitrary returns.

## 2. Substance: points of attack and outcome

1. **Formal versus actual prefixes.** All splice statements rely on closure: any digit list with even digits ≥2 whose path reaches `d=1` at even/even is an actual return. Verified (§1 above). Positivity of the full rectangle then follows from the corner value, so off-block entries are not an issue.
2. **Is p∤d needed?** It is needed for (5) (gh prime to d) and for the unit relations in (6)/(7). The note correctly carries `p∤ac` as a hypothesis on formal states in §5. Rescaled states remain prime to p.
3. **Winding parity of the splice.** The statement "when (s+t+2)/4 is not integral there is no hit" is true. It is not arithmetic in (7) itself: it follows only via closure together with the upstream switch count `4ν`. Numerically, (7) predicts 0 hits in 5963 random pairs with `s+t+2≡2 (4)`, against 1779 of 6037 when `≡0`. **Fix F3.**
4. **Minimality argument (11).** It is sound. Rescaled states are formal prefixes; their hit gives a winding-r return at the same split with a smaller sum. (12) and (13) use only the minimum of `a+c`, not the secondary minimum of `q`. The secondary minimum is used only in the sentence "at equal sum every new q is at least the chosen one". It is harmless but nearly decorative. **F5.**
5. **Scope of "gcd(g_L,g_R)=1".** It holds **only if the optimiser has a straight hit**. At r=1 this is the minority case: among the first 200 primes `1 (4)` above 1000, only 33 have a straight hit in the min-sum set, and 13 have a min-sum pair with `gcd>1`. The 3361 paragraph shows awareness of this, but §0 and the sentence after (12) can be misread as unconditional. **F2.**
6. **Physical recentering.** The claim is confirmed numerically (every cut overlaps). The proof relies on chart conventions that were not independently derived. Acceptable as stated ("by generic geodesic realization").
7. **No hidden overclaim.** §5 and "Gap" say plainly that (11) is not forced to conflict with the earlier misses. Bullet 2 actually holds on every return of winding r, not only at the minimum; stating this would make the claim stronger and clearer. **F4.**

## 3. Required fixes (form and scope)

* **F1 (§§2–5, notation).** Several letters are overloaded: K (continuant and the K in (8)); t (scale in §2 and depth in §§3,5); i,j (indices, the integers in the proof of (8), and the imaginary unit); g (tape and gcd); `f_i` versus tape f; A (shear and state); M (matrices and `2 lcm`); L (length and the subscript in `g_L`). At minimum rename the quantity in (8) (e.g. κ), the integers in its proof, and the depth t in §§3,5 (e.g. s′).
* **F2 (§0 Result and §5 after (12)).** Write "if the optimiser has a straight hit, then gcd(g_L,g_R)=1", and add the r=1 frequency or the 3361 example as the reason.
* **F3 (§3, after (7)).** Justify the non-integral case: closure gives an actual return, and returns have 4 | n+m (EISEN switch count). Alternatively state that a hit forces `s+t≡2 (4)`.
* **F4 (§5 bullet 2).** Say that the existence of a hit with `a≤f_s, c≤f_t` holds on every return of winding r (§4 does not use minimality). Minimality is needed only to make 4r−2 the first admissible sum.
* **F5 (§5 bullet 3).** Either state where the secondary minimum of q is used, or drop it.
* **F6 (§0 Label).** Label the 3361 finite check as **CERTIFIED** (single engine; independently replayed by this review). Replace the jargon "first admissible depth sum has no gaps" in §0 with "every odd split s+t=4r−2 has a (7) hit".
* **F7 (§1, p∤d).** Mark this as relative to SWITCH §1 no-wrap for complete prefixes of actual returns, and note that formal or rescaled states need p∤ac as a hypothesis (as §5 already does).

None of F1–F7 changes a theorem. Accept after the fixes. Cross-model review of §§1–5 is now done (this file). A second review is not needed for NULL triage.

## S1. Delta recheck of `2584dedd3` (supersedes `ea69f5f36`; diff `ea69f5f36..2584dedd3`, TILT.md only)

Verdict on **`2584dedd3`: ACCEPT.** I read the delta by hand. No theorem changed and no new claim was added, so no new computation was needed. The checks in §1 above apply unchanged: the renames (t→s′, K→κ, i,j→h₁,h₂) are purely notational.

* **F1:** done for the harmful clashes (κ and h₁,h₂ in (8), depth s′, a gloss on "g tape"). The remaining overloads (A, M, L, `f_i`, i as the imaginary unit) are acknowledged or local; I accept them.
* **F2:** done in §0 and after (12): gcd(g_L,g_R)=1 is now conditional on a straight hit, and the crossed-only 3361 case is cited.
* **F3:** done. A hit forces `s+s′≡2 mod 4`, via closure plus the EISEN switch count. This is consistent with my replay (0 hits in 5963 pairs with the wrong residue).
* **F4:** done. The second bullet is now stated "without minimality", and §0 matches.
* **F5:** done. The tie-break on q is removed, and the text says that only the sum minimum is used in (11)–(13). Nit (optional): the §5 heading still says "and a secondary minimum".
* **F6:** done. The 3361 check is labelled CERTIFIED, and §0 is rephrased.
* **F7:** done. p∤d is now scoped to complete-run prefixes of actual returns, rel. SWITCH §1, with p∤ac imposed for formal or rescaled states; SWITCH is added to the Label line.
* The §0 Review line describes this review accurately, including what it did not cover.

Triage NULL and STATUS delta `none` stand.
