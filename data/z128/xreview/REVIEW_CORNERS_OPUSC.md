# REVIEW_CORNERS_OPUSC — hostile cross-model review of the z128 CORNERS extension at `d9f07fff6`

Reviewer: Opus C (Claude), independent of the Astra author. Object: `notes/z128/CORNERS.md` at `d9f07fff6`,
diff `5ddf090d1..d9f07fff6` (the note is the only changed file: §0 Result line, and the new §3 paragraphs
"An unrestricted divisor family, without requiring K4" plus the rewritten **Gap**). No scripts or data were added by
the diff.

**Verdict: ACCEPT-WITH-FIXES** (all fixes are minor: wording and one-line justifications). No CLAIMED proof, no
major flaw. Triage NULL and `STATUS delta: none` remain correct.

## 1. Scope and quantifiers

* The claim (5) `4ab−1 ∤ bp+3` "for **all** positive a,b" is made only at a prime under the §1 hypotheses
  (Mordell class mod 840, exact threes exist, MIDDLE (6) high price at exact winding three). §0 "never divides"
  inherits that hypothesis from the Result sentence's leading "Under MIDDLE (6) …". Correctly scoped; nothing
  unconditional about ES is claimed. The Scope line ("necessary conditions at one prescribed prime"; "no ordinary
  ES conclusion") still covers the new material.
* Inputs actually used by the new paragraph: `p≡1 mod 120` (from §1 / MIDDLE §4), `p>6`, absence of Type II
  (MIDDLE §3 under (6)), and the §1 transfer (1) ⇒ contradiction. All are inside the existing Label
  ("PROVED rel. MIDDLE §§3–5, TILT §1, hence EISEN …"). No K4 is used, as claimed.
* Upper range of a is not an issue for the logic (the statement is a universal negative), but for numerics note
  that any hit has `X=ac`, so `a≤X<p/2`; a check over `a<p/2` is exhaustive.

## 2. Line-by-line check of (5) (by hand)

1. *Equivalence* `D∣bp+3 ⇔ D∣p+12a`: `4a(bp+3)=(D+1)p+12a≡p+12a (mod D)`, and `gcd(4a,D)=1` since D is odd and
   `D≡−1 mod a`. ✓
2. `k=(p+12a)/D ≡ 3 mod 4`: `D≡3`, `p+12a≡1 mod 4`. ✓ `k<p`: `p+12a<p(4a−1)` iff `p>6a/(2a−1)`, and
   `6a/(2a−1)≤6`. ✓ Hence `p∤k`, as (1)/(2) require. Also `3∤k` since `3∤p+12a`.
3. `X=(p+k)/4=ac` with `c=bk−3`: `4a(bk−3)=k(D+1)−12a=p+k`. ✓ `c>0` is then automatic from `4ac=p+k>0`
   (equivalently `bk=3` would force `p=−3`); the note asserts `c>0` without this one-liner (fix F1).
4. *Branch `3∣ab`*: if `3∣a` then `3∣X`; if `3∣b` then `c≡−3≡0`, so `3∣c∣X`. The note says only "then `3∣X`"
   (fix F1). Type II: with `A=c, B=3` dividing X and `A+B=bk`, `4/p=1/X+1/(pbX/c)+1/(pbX/3)`, since
   `4/p−1/X=k/(pX)`. ✓ (This is the standard opposite-divisor Type II test at k; no novelty claimed for it.)
5. *Branch `3∤ab`*: `3∤D` because `D∣p+12a` and `3∤p` (the note says "since 3∤D" without why; fix F1). Then
   `D≡ab−1≢0`, so `ab≡2≡−1 mod 3`. ✓ `D≡1 mod 3` gives `k≡p mod 3`, hence `p+5k≡6p≡0 mod 3`, so
   `3∣(p+5k)/4=X+k` (note: this does **not** need `p≡1 mod 3`; the note gives no reason here, fix F1). Then
   `c∣(p+k)/4`, `n=3∣(p+5k)/4`, `c+n=bk≡0 mod k`, `n≡3 mod 5`, `k≡3 mod 4`, `p∤k`: exactly (1). ✓ Equivalently this is
   (2) at `n=3` (which needs `3∣ab+1`), so the extension's content is: the complementary residue `3∣ab` of (2)
   at `n=3` is paid by Type II, making the family unrestricted in a,b. Correctly described.
6. *Consequence b=1*: `D=4a−1` runs over all positive integers `≡3 mod 4`, so `p+3` has no divisor `≡3 mod 4`;
   `(p+3)/4` is odd (`p≡1 mod 8`), so its prime factors are `1 mod 4`. A prime factor `r≡2 mod 3` gives Type II at
   `k=3` with divisors `(r,1)`; `r=3` is impossible. Hence `1 mod 12`. ✓
7. *Consequence a=1*: `4b−1∤p+12` for all b, `p+12` odd ⇒ all prime factors `1 mod 4`. ✓
8. The pre-existing `(p+7)/8` claim restated in §0 was rechecked: odd prime factor `r≡4,2` gives `c=r,2r≡4 mod 7`;
   `r≡3,5,6` gives Type II with `(2r,1),(r,2),(r,1)`; `r≡0` impossible. ✓ The §3 `k=7` argument is the `k=7`
   instance of (5) (`c=7b−3≡4 mod 7`); consistent.

## 3. References

* [MIN](../../../notes/z126/MIN.md) §3 after (4a), second bullet: the test there is a **prime**
  `q≡7 mod 12, q≡−1 mod 4m, q∣p+12m`, with **supplied** K4, excluding `r>3`; it also derives "every prime factor
  of `p+12` is `1 mod 4`" (11 mod 12 via II). CORNERS's comparison sentence ("K4-dependent 7 mod 12 test …
  excluding a global odd minimum above three"; here "exactly three") is accurate. CORNERS's family is wider:
  composite D, both residues mod 3, no K4. The `a=1` consequence coincides in statement with MIN's but holds
  under a different hypothesis; the note does not claim otherwise. ✓
* [BANK](../../../notes/z127/BANK.md) §8: compact starts `4G(uv+ke)=p+k`, final test `u∣x/G`; "compact roots need not
  divide even the first budget in (1)" matches. ✓
* [MIDDLE](../../../notes/z127/MIDDLE.md) §3 `α²<L` (narrow-cut corollary) and "(6) excludes Type II by §3" (MIDDLE
  §0 Scope) exist as cited. ✓

## 4. Independent replay (own script, scratch `mktemp -d`, uv, `ulimit -v 3e6`, one process)

* **R1 algebra of (5), hypothesis-free.** For the first 4000 primes `p≡1 mod 120` (`p<~5.9·10⁶`) and `a≤400`,
  enumerating all divisors `D≡−1 mod 4a` of `p+12a`: 41,739 hits; all satisfy items 1–5 above; 24,029 in the
  `3∣ab` branch, each with the Type II identity verified exactly in `Fraction`; 17,710 in the other branch, each
  satisfying all conditions of (1) at `n=3`. No failure.
* **R2 falsifier / nonvacuity probe** (not claimed by the note). Among the 521 primes `p≡1 mod 3360` below
  `~5.9·10⁶`: the stated necessary conditions kill all 521 (304 by `(p+3)/4`, 139 by `(p+7)/8`, 33 by `p+12`,
  45 by (5) with `a≤3000`), before even testing `36p+1=qQ`. Separately, (5) **alone** holds exhaustively
  (`a<p/2`) at 3361 and 30241, and for `a≤20000` at 2476321, 3511201; these four are all killed by the
  factor/Type II conditions (e.g. `(3361+3)/4=29²`, 29 ≡ 5 mod 12; `19∣(30241+7)/8`, 19 ≡ 5 mod 7). So (5) is not
  self-contradictory, and the full set of conditions has no survivor in range — EVIDENCE only, consistent with
  the note's "no ordinary ES conclusion".

**Not checked:** the §1 transfer (the four-step donor, (4) bridging, the eight-row table and its 56-pair residue
coverage) and the MIDDLE/TILT/EISEN inputs were taken as given (pre-existing at `5ddf090d1`, outside this
extension); the MIN comparison was read, not replayed.

## 5. Required fixes (by location)

* **F1 (§3, proof of (5)):** add the four one-liners: `c>0` from `4ac=p+k`; `3∣b ⇒ 3∣c`; `3∤D` because `D∣p+12a`,
  `3∤p`; `3∣X+k` because `D≡1 mod 3` gives `k≡p`, so `p+5k≡6p`.
* **F2 (§3 Gap, "A hit does not need to be −1 mod 3"):** ambiguous (D? ab? k?). Write e.g. "A hit need not have
  `ab≡−1 mod 3` (the other residue gives Type II), need not have D prime or `7 mod 12`, and need not supply K4."
* **F3 (§0 Result, optional):** say "for all positive a,b" explicitly; optionally add the `p+12` consequence,
  which §3 derives but §0 omits (harmless).
* **F4 (§0 Review):** replace "none" by the review files once collected.

## 6. Triage

NULL (positive refit at a putative obstruction), STATUS delta none — agreed. The extension widens the §3
necessary conditions; it neither forces (1) nor removes the high-price hypothesis, as its Gap says.
