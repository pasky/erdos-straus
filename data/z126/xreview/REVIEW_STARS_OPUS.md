# Hostile cross-lab review: z126 STARS (Opus 5.5 on Astra), §§1–2 and §5

Target: `notes/z126/STARS.md` and `scripts/z126_stars.py` at `e666ff09fa` (diff `c284767f2..e666ff09fa` touches only these two
files). The scope is §0 as it concerns §§1, 2 and 5; §1; §2; and §5's positive bridge theory together with its two table bridges and
the 88729 "Limit". §§3–4 are reviewed separately; I touch them only where §5 or the tautology question depends on them.

**Verdict: ACCEPT-WITH-FIXES.** Every deduction in §§1, 2 and 5 that I checked by hand is correct, and so is every one I replayed by
machine. I found no mathematical error. There is, however, a framing problem. The §2 "forced contraction" is **essentially
tautological as a descent**: its endpoint, and any row it can reach with `j(j−2)<p`, is active without any input. §0 should say so
(F1). The remaining fixes are proof glosses and hypotheses that should be stated (F2–F5). There is no CLAIMED proof and no major
flaw. Triage: I agree with METHOD-CX / BARRIER-SCOPED, with the §2 theorem itself a structural NULL lemma. STATUS delta: none
(agree).

## 1. What was replayed

The scratch directory was `mktemp -d` (`/tmp/stars-rev-caYk`), with uv, `ulimit -v 1000000` and one process; every run took under
65 s.

* **Author script.** `git archive e666ff09fa scripts` followed by the documented command. It ran green in 7.5 s, and every printed
  count matches the note (509945/827, 573926/1076, 890377/1161, 1222048/1391, 3185053/2878; 419 twos; the 12 marks; the exits).
* **Own engine** (written independently of `z123_seam`/`z124_patch`/`z125_corners`): matrix products of
  `A=[1,0;2,1]`, `B=[1,−2;0,1]`, the test `HF=GH`, and the partner word recovered from `G=[[F22,F21/p],[pF12,F11]]` by the negative
  even continued fraction of `G21/G11`, re-verified by multiplication.
  * Nine pairs verified this way: both §5 bridges, the final II pair `(119,23960,1),(599,40,71281)`, the 4545 word, the 3361 pair,
    and the four symmetric inputs at 88729, 231961, 285121 and 704449.
  * The §5 table reproduced: `(a,d,R)=(16,3640,37)` and `(86,1349,453)`, `j=11,3`, `N=wz`, `f₄=(A+z)/j`, `g₄=(B+w)/j`.
  * The exits verified as exact identities `4/p=1/m+1/y+1/z`: 231961 at 11 (I, `3+13p`), 285121 at 3 (II, `119+1`), 704449 at 143.
* **Brute force at small primes.** At the ten primes `p≡1 (4)` from 101 to 197 I took all 3+3 pairs (first two powers `<p`) and all
  5+5 pairs (first four powers `≤22`, last power from the congruence `F21≡0 mod p`): 206 and 3494 pairs.
  * On **every** pair the following hold: `(2u−1)(2s−1)<p<4us`, `0<e<p`, `a,d,R>0`, `4ad=p+eR`, `a=qs−pv`,
    `evy≥uv+sy`, `(2v−1)(e−2u)<2s−1` (both orientations), `qe>p`, and (6) with `D=max(uv,sy)`. (6) was rechecked on 940 pairs.
  * On every 5+5 pair the relations of (8)–(9) hold: `A,B>0`, `4AB=p+jR`, `wz=N`, `j=4N−p`, and both fourth powers. This is the
    converse direction, and it holds for **either** sign of Δ.
  * Sufficiency of (9) was checked over `v,y,i,k≤11` with `1≤Δ≤(e−3)/4`: all 406 constructed pairs satisfy the matrix equation.
  * **Completeness of (9).** On a common box (`u≤s`, `u,f₄≤22`, `v,y,i,k≤11`, `Δ≥1`) over twelve primes 101–233, the brute-force
    set equals the (9)-predicted set exactly: 312 pairs.
* **§2 case analysis replayed exhaustively.** For every prime `97≤p≤6000`, `p≡1 (4)`, every `D≤3000` and every `t|g`, I followed the
  note's own branch (small `j<√p`; short q; long q with `t≥2`; long q with `t=1,j<q`; long q with `j=q`). In each case I constructed
  the explicit x (`1/(2t)`, `φ_t(1/m)`, `2V/q`, `φ₁φ_D(1/m)`, or `φ₁(1/((q−1)/2))`) and checked `Q(Q−Q₋)≤p` and `2S−1<px<2S` in
  exact rationals. I also checked `0<Z<q`, `4Z=qj−p`, `g=gcd(Z,D)`, `j=` the first integer `≡3 (4)` above `p/q`, and the long-q
  facts `j≤q`, `(q−2)²<p<q(q−2)` when `j=q`, and `j(j−2)<p` when `t=1,j<q`. Counts: about 1.68M small, 7001 short, 72 long `t≥2`,
  93 long `j=q`, 11 long `t=1,j<q`. No failure.
* **`Z|g² ⇒` II at N.** On 200k random `(p≤20000, D)` there were 895 cases with `Z|g²`, and all pay II at N.
* **88729 "Limit".** I checked this independently and over a wider scope than the note.
  * Each end forces the other: `158` is the only partner of `141` and vice versa.
  * Over `v,y≤400`, `v=y=1` is the only pair with `R<a+d`, and there `(a,d,R)=(225,242,337)`.
  * The candidates are exactly `(k,i)=(1,2),(2,1)`, giving `j=311,243`, and (9) fails at both.
  * **No cost-two pair at all** has these ends. I swept the 5+5 case over all `(v,y,i,k)` with `0<j<p`, **any sign of Δ**: 1010
    candidates, with the loops cut by monotonicity of j. I swept the unbalanced 3+7 and 7+3 cases by every three-run tape
    `(141 or 158, v, w)` with `v<4p` and a decomposition of the partner. That is about 1.42M tapes and 0 hits. This independently
    confirms `two_at`. The caveat is that the 3-run sweep uses the bound `v<4p`, not a proof that interior powers are bounded.
* **Rows 3 and 7 on the panel.**
  * 88729: row 7 pays.
  * 225289: misses both rows.
  * 231961: misses both rows; its first payment is I at 11.
  * 285121: row 3 pays.
  * 704449: row 7 pays.

**Not checked:**
* the proofs of the cited inputs, EISEN §§5–10 (Thm 8.1), THREE §8, UNWIND Thm 9.1 and TILT §§1, 3, 4. I checked only that the
  statements match their use (below);
* completeness of the author's symmetric-three enumeration and all of §§3–4 beyond the items above;
* priority.

## 2. Geometric inputs as used

* **EXIT §6** "Lower bounds": `(2u−1)(2s₀−1)<p<4us₀` for the two initial exponents of every O→O return, and at the reversed end.
  Used correctly in §1.
* **TILT §1 rectangle.** With doubled digits:
  * `E₁₁=4us−p=e`;
  * `E₂₁=(4uv−1)2s−2pv=2a`;
  * `E₁₂=2u(4sy−1)−2py=2d`;
  * `E₂₂=(4uv−1)(4sy−1)−4pvy=R`.

  Hence `xy−dz=p` at (2,2) is exactly `4ad=p+eR`, and positivity comes from TILT's "all entries positive". On 3+3 pairs, (2,2) is
  the terminal corner, so `R=1`; that is consistent. The update rule in §3 is TILT (2) with `b=2t`.
* **UNWIND Thm 9.1.** Part 1 gives (7) for `W` on one tape and the complete initial exponent S on the other. It holds for every
  length when used for sufficiency, with hull condition `Q(Q−Q₋)≤p`. K contains its endpoints 0 and 1, and every `1/m`:
  `φ_{m/2}(0)` for m even and `φ_{(m+1)/2}(1)` for m odd. A point of `K_W` *strictly* inside the open interval suffices by the gap
  proof's "retaining a given point" refinement. The note's reading is correct.
* **(4) from the converse of UNWIND 9.1.** I rederived `2u−β=(q−2uθ)/(2v−θ)` and `γ=2a/q−pθ/(q(q−2uθ))`, and from these
  `e=2uγ+β(2s−γ)`. This gives `(2v−1)(e−2u)<2s−1`, strictly, because `2u>1/(2v−1)`. Combined with `v>s/e` (that is, `a>0`) this
  gives (3) exactly: `2s/e−(2s+2k−1)/(e+(4k−2)u)=(2k−1)p/(e(e+(4k−2)u))`.
* **Padding.**
  * Reversal is an anti-automorphism `w↦J wᵀ J` fixing A and B, with `J H J`-transpose equal to H. Hence `(rev G, rev F)` is a pair,
    and `C L C*` (optionally `C X L X* C*`) is a symmetric return with cost `2(c+x)+ℓ`, odd.
  * THREE §8 indeed gives a symmetric odd return at every prime with no II₁ hypothesis.
  * EISEN Thm 8.1 gives every sufficiently large winding for X.
  * A-merging at the seams alters only C's last runs.

  Correct.

## 3. Is the descent tautological? Mostly yes, and §0 should say so

The theorem in §2 is stated for **every** `D≥1`. The input word enters only through the choice `D=max(uv,sy)`, which yields (6).
Its own "small offsets" step proves that **every** factorization of every row with `j(j−2)<p` is active, with no input at all; this
covers all `j≤√p`, and in particular rows 3 and 7. Consequently:

1. "Repetition on returned words reaches 3 or 7" carries **no** information. Both terminal rows are active unconditionally, with
   every factorization, at every common large symmetric odd cost. The payment question there is just (2) at `e=3,7`, the classical
   first-offset test. It pays at 3 of the 5 panel primes (88729@7, 285121@3, 704449@7) and fails at 225289 and 231961.
2. One step of the contraction carries input information only through `t≥2` with `t|g=gcd(N,D)`, or through retaining `(t,D/t)` in
   the short-q case. When `g=1` and `j(j−2)<p`, the step's conclusion "(1,N) active" is independent of the input. The one genuinely
   new activation for `t=1` is the long-q `j=q` window `(q−2)²<p<q(q−2)` (93 instances in my replay).
3. Cost is lost completely: the realized starts sit on padded returns of uncontrolled cost. The note says this ("contraction of the
   offset, not of the cost", "unrestricted high-cost complete donor coverage is automatic at the early rows"). But the §0 Result
   sentence, "one of the two adjacent products **forces** a strictly smaller realizable starts product", reads as leverage. In fact
   it is the rounding `N=⌊pD/q⌋+1` plus a universal activation statement.
4. The §§3–5 escapes all end at a row where (2) holds, at primes where Type II holds (all five have unrestricted odd minimum one;
   the note concedes this). By CORNERS §2's cost check, some route always exists at cost `r+2` once Type II holds. So the escapes
   are existence illustrations of specific moves, not evidence for a selection mechanism. The note says "existence example, not a
   selection theorem". That is adequate, but it belongs in §0 too.

None of this is an error. It is the difference between a correct lemma and a reduction, and the §0 text should leave no doubt that
there is no reduction.

## 4. Line-by-line findings (all minor unless marked)

* **§1, "In particular `e≥s/v+u/y`".** This does not follow from `a,d>0`, which give only `e>max(s/v,u/y)`. It follows from `R>0`:
  `R=4(evy−uv−sy)+1>0` gives `evy≥uv+sy` as integers. Say so.
* **§1, "s determines u".** The proof treats only `u` and `u+1≤s`. Non-consecutive `u<u′≤s` follows by monotonicity, since
  `(2u′−1)(2s−1)≥(2u+1)(2s−1)`. This is trivial, but state it.
* **§1, "In particular keeping u,v while changing s … requires `q(q−2u)<p`".** This is placed as a corollary of (3), but it is
  proved later by the interval-length argument from (4). With `v′=v`, (3) gives a different condition. Reorder, or cite the right
  source. (3) also silently uses `e′−2u=e+(4k−2)u>0`, which is fine.
* **§2 long q, "`p>(j−4)q≥j²−16`".** This needs `q≥j+4`, which comes from `j<q` with both `≡3 (4)`. State it.
  "`q<p/(√p−4)`" comes from `j>√p` and `j<p/q+4`. State it.
* **§2 long q, `j=q`, "The preceding interval for m with t=1".** This must mean the **small-offsets** interval for `W=(1)`, not the
  short-q interval for `W=(1,D)`. The latter is unavailable here, because `q(q−2)>p` violates (7). The membership
  `(q−1)/2∈((p/q+1)/2,(p/(q−2)+1)/2)` is correct. Say which interval.
* **§2, "(6) alone would not ensure …".** Fine. Also note explicitly that each iterate needs both tapes to have at least three runs
  for (1). This is automatic on the padded returns.
* **§5, (8)–(9).** These are correct as stated, at fixed `(u,v,s,y,i,k)` with `1≤Δ≤(e−3)/4`. The Δ hypothesis is **not**
  decorative. With `Δ<0` and `j≥p` the recipe can output a zero digit: `p=101`, `(u,v,i)=(1,4,3)`, `(s,y,k)=(27,11,7)`, `Δ=−74`,
  `N=p`, `z=p` gives `g₄=0`. With `Δ≤0` but `0<j<p`, all 125 constructed pairs at six small primes verified. The "Remaining gap"
  proposal to *raise* the offset by `Δ<0` should therefore state the hypothesis `0<j<p` (equivalently `p∤N`).
* **§5, "`R<a+d` necessary"; the finite box; the 88729 Limit.** All confirmed (§1 above). The Limit's stronger "no cost-two pair at
  all" claim is confirmed by an independent method.
* **Notation.**
  * A and B are both the shears and the quantities in (8).
  * q is both the continuant denominator in (7) and `4D−1`.
  * j is both the φ index and the offset.
  * d and D clash.

  TILT already flags one such clash. A one-line disambiguation would help.
* **§0 labels.** "no independent check yet" and "Review: none" should now cite this review, with the coverage above. Triage and
  STATUS delta are fine.
* **Screens F1–F4.** I spot-checked them: the 4545 word is a genuine pair, and 3361 behaves as stated. They are adequate for a
  method note.

## 5. Required fixes

* **F1 (§0 Result and the end of §2).** State that the §2 theorem is input-free (any D). State that every row with `j(j−2)<p`
  (hence 3 and 7) is active with all factorizations unconditionally, so the iteration endpoint carries no information. State that
  the only input-dependent content is `t≥2|g` or retained `(t,D/t)`, at uncontrolled padded cost. Replace "forces" by wording such
  as "rounds to an active". Add that the §§3–5 escapes occur at primes where Type II holds and are not selection evidence.
* **F2 (§1).** Give the source of `e≥s/v+u/y` (`R>0`), the non-consecutive case of "s determines u", and the source of the
  `q(q−2u)<p` corollary (the interval argument, not (3)).
* **F3 (§2 long q).** State `q≥j+4` and the derivation of `q<p/(√p−4)`, and identify the "preceding interval" as the `W=(1)`
  small-offsets interval.
* **F4 (§5).** Keep `1≤Δ≤(e−3)/4` explicit as essential (with the p=101 zero-digit example). Any `Δ<0` use requires `0<j<p`.
* **F5 (§0 Review/Label).** Cite this review and its coverage; disambiguate the notation.

Merge or promotion: there is nothing for STATUS, and at most a WAVES line. I have no objection to export after F1–F5.
