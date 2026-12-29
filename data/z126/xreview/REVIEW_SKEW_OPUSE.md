# REVIEW_SKEW_OPUSE — hostile cross-lab review of SKEW R2 (§§9–11) at `5133bc4e0`

Reviewer: Claude Opus (Pi side agent z126-rskewe). Author: Astra. Object: `git show 5133bc4e0:notes/z126/SKEW.md`, §0 delta
and §§9–11 (diff `e6d2313bc..5133bc4e0` touches only the note; R2 adds no script or data).

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§9–11. Every structural claim I could test holds at every
prime `p≡1 (4)`, `13≤p≤5200`, using an engine I wrote myself. Both worked examples replay. The fixes are about scope, form
and data, plus one convention that has to be made explicit (F3). **No CLAIMED proof of ES**, and the note does not claim
one.

## 1. What was checked and how

The engine is mine; I did not read or run the author's `z126_skew.py`. I compute `b(u)` as the centred value of
`1/(4u) mod p` and form `G_u=[(1−4ub)/p, 2u; −2b, p]`. I reduce column 2 by nearest-integer peeling with the letters
`A=[1,0;2,1]` and `B=[1,−2;0,1]`, then multiply out to confirm the word gives back `G_u` exactly. Next I walk the Schreier
graph from `u=0`, where A adds 1 to u and B subtracts 1 from `b=1/(4u)`. This gives `W_u`, and I assert that every walk
ends at ∞ and that no switch falls at 0 or ∞. Elimination runs in batches from the empty set: a list counts when it has
exactly one occurrence outside the marked set, and I assert that the pairing is mutual and that the process never stalls.
Positions are counted with orientation, so odd positions are `e` and even positions are `e⁻¹`. Each check ran in one
process, with `ulimit -v 1000000`, a timeout under 170 s, and scratch space from `mktemp -d`.

**Range for (a)–(h):** all primes `p≡1 (4)`, `13≤p≤5200`, with no failures:

* (a) Batch 0 is `±Div(h)` with `W_z=(h/z)`. Every member is χ-positive.
* (b) Every batch-1 list has length 3, its pivot is in the middle, and its pair is `(2,2)` from both ends.
* (c) When `L₁` has no negative, every batch-2 pair falls into one of three classes, and no other occurs:
  * lengths `(3,3)`, forward positions `(1,1)`, backward `(3,3)`;
  * the mirror of that, `(3,3)/(1,1)`;
  * lengths `(5,5)`, `(3,3)` in both directions.

  No batch-2 list of length ≥5 begins with three old entries. Paired characters agree. For length 5, both exterior powers
  are signed divisors of h and the word has six runs.
* (d) Reflection `x↦−x` and reversal `x↦−b(x)` preserve batches and χ, and act on the lists as stated in §9.
* (e) **The §10.1 lemma holds beyond its hypotheses.** Take any list of length ≥5 in batch ≥2 that starts `s∈S`, `y∈L₁`.
  Then `f(z)=f(y)` for its third entry z in all 435,250 such lists. This holds even when z is new and when `L₁` contains
  negatives.
* (f) **The §11 identities.** At every χ-negative length-5 pair (whenever `L₁` has no negative), the identities (9) and
  `p=AD+4BC` hold exactly. So do `BC>0`, `2|B|,2|C|>max(|A|,|D|)`, and "at least one of A,D is negative". In the mixed
  case after normalising, `s,S>0`; in the both-negative case the sign pairs `(s,l)` and `(S,L)` agree.
* (g) **The sign formula.** With `B,C>0` it gives `ν≡1 (2)` at every such pair, on both x and y. Without that
  normalisation it fails (F3).
* (h) The product of χ over `W_x` equals `χ(x)` (7368 lists, at nine primes from 13 to 3361).

**Payment replay, 13 ≤ p ≤ 2600.** This covers every batch-1 negative, and every length-3 batch-2 negative at primes
where `L₁` has no negative. For each one I found an earlier χ-positive z with a length-two reduced `W_xW_z⁻¹` (Δ, common
suffix) or `W_z⁻¹W_x` (`Δ′`, common prefix). From it I formed the actual three-run words on both tapes and set n to the
product of the first exponents. I then **verified a Type II identity `4/p=1/n+1/(pnk/a)+1/(pnk/b)` in exact rationals**:
536 suffix cases and 536 prefix cases at `p≤1500`, and 436 of each for `1501≤p≤2600`. This step does not use EISEN §6;
it is pure arithmetic.

**Hand checks:**

* §9's two-entry rule, `q=4sj−1`, `sgn t=sgn j`, `b(y)=−a−t`, `4s(a+t)−p=4st−1`.
* The "no preimage" argument, line by line.
* The `|u|≥2` case of §10.1, line by line. The bounds `|m|≥3N|k|`, `|U|>2N|k|`, `|c|≤|U|/(2N)`, `|U′|≤2|U|<2|z|` all
  follow.
* Both §11 exits, with explicit denominators:
  * **II test.** Denominators `N, pNk/B, pNk/s` with `k=(B+s)/e`; needs `e|B+s`, `s|N` and `p∤N`.
  * **I test.** `pu+v₀≡0 (e)` follows from `4Rv₀=4Nu≡pu`. `p∤k` because `v₀|N`.
* §10.3: `289=17²`, `497=7·71`. At the exception primes `41, 137, 761, 1889, 2377`, the list of `x=7N` begins with
  powers `N,−1,−1,−1,−1` and has two new entries in positions 4 and 5. This agrees with the note; at these primes `L₁`
  has negatives in any case.

**Examples replayed exactly:**

* **p = 1129, x = 385, y = 380.**
  * Lists and powers as printed. Partners `W_376`, `W_−281` as printed.
  * `D=−3, A=5, B=11, C=26`, `4ν=4`.
  * The I test passes on both B and C. `4/1129=1/286+1/22022+1/956263` exactly.
* **p = 2521, x = 365, y = 723.**
  * Everything as printed, including `A=9, D=−7, B=19, C=34`.
  * No test passes. The generalised congruences fail too (`e=63`, `B+s=21`, `C+S=35`).

**New DATA (this review), all primes `p≡1 (4)`, `13≤p≤5200`:**

* With no seeds, the first χ-negative always appears in batch 1 or batch 2. Batch ≥3 never happens.
* 33 primes have their first negative in batch 2:
  13, 37, 61, 181, 229, 277, 397, 421, 541, 757, 853, 1093, 1237, 1381, 1549, 1741, 2269, 2293, 2389, 2437, 2521, 2557,
  2797, 3037, 3229, 3361, 3613, 3877, 4093, 4261, 4789, 4813, 5077.
* **Only at 2521 are all first negatives synchronized length-5 pairs.** Everywhere else a length-3 batch-2 negative pays.
* Synchronized negative pairs, as orbits under reflection and reversal:
  * **Mixed:** 229, 1093, 1381, 1549, 1741, 2389, 2521, 3037, 3229, 3613, 4261, 4813.
  * **Both-negative:** 277, 2293, 2797, 3361.
* §11's exits pass at only four of the mixed primes:
  * 3037, coprime II test;
  * 1741, 3613 and 4261, only through the "check modulo e itself" form of II.

  The **Type I exit never passes inside its regime.** Its only example, 1129, has its first negative in batch 1. In this
  range §11 is never decisive; at the one residual prime (2521) it fails.

**Not checked:**

* EISEN §§6, 8, TWIST §3, PERIOD §7: the period dictionary and the arm weight. I took the sign formula's derivation from
  them and checked only its parity.
* The `|u|=1` branch of §10.1 and the inequality chain of §10.2 by hand. They are covered only numerically, through (c)
  and (e).
* The derivation of (9) from §8's `Ψ` identity. It is covered only numerically.
* §§1–8 again, beyond reusing them as inputs. They were reviewed in A/B/C.
* Primes above 5200.

## 2. Critique

1. **Substance holds up.** §9–10 yields a real reduction. If the first negative arrives by batch 2, the only geometry that
   does not pay is a synchronized length-5 pair whose four exterior powers divide h. The three-old obstruction is the key
   step. It is strong numerically ((c), (e)), and the parts I checked by hand are correct. The §0 wording "forces Type II
   or …" is accurate.
2. **§11 is weaker than its framing suggests.** "Two arithmetic exits" sounds as if it might close the residual case. In
   the data the exits never decide a prime: at the only residual prime they fail, and the I exit has no instance in its
   regime. The note's own Gap paragraph admits the misalignment, but the triage "positive conditional exits" should carry
   this count.
3. **The ordering of quantifiers is fine.** §0's Scope states plainly that no claim is made that a negative occurs by
   batch 2. The data above shows it always does for `p≤5200`. That is worth recording as DATA and must not be promoted to
   a claim.
4. **There is a hidden dependency.** Batch-1 payment and "all old indices positive" both need χ-positivity of `S=±Div(h)`.
   That follows from §7 ("First layer … ν=0"), or directly from reciprocity: for an odd prime `q|h`, `p≡1 (q)`; and
   `2|h ⇒ p≡1 (8)`. §9 and §11 should cite it. The product-of-characters rule alone is circular on S.
5. **The notation collides.** In §§10–11 the letters `S, A, B, D, W` each denote both an earlier object (the set `L₀`,
   the shears, the tilt, the lists) and a new integer. This makes the most delicate sections hard to audit.

## 3. Required fixes, by location

* **F1, §0 Result.** The R2 rewrite dropped the R1 headline: the 193/2521 one-round obstruction of §5. Restore it in one
  clause. Replace "outer lengths dividing (p−1)/4" with "exterior powers signed divisors of h".
* **F2, §0 Label.** Add "§11 sign formula rel. TWIST §3 and PERIOD §7 (arm weight)". Note that the §11 II and I exits are
  elementary and come with explicit denominators.
* **F3, §11 "Sign interruption".** State that the displayed `4ν` formula holds in the `B,C>0` normalisation. Without it
  the formula fails. For example, at `p=229, x=y=−79` (powers `(−1,−1,−3,−1,−2,1)`, `B=C=−8`), it gives 0 although the
  period is odd. Similar failures occur at 1093, 1381, 1549 and 1741.
* **F4, §9 batch-1 claim and §11 first line.** Cite χ-positivity of S (§7 First layer, or reciprocity), as in §2 item 4.
* **F5, §9 two-entry rule.** Expand "If y were in S, `b(y)=−a` would follow". The missing step: on S, `f(b(y))=−y`, so
  `y=s` and `b(y)=b(s)=−a`, which contradicts `t≠0`.
* **F6, §11 Example/Gap.** Add the DATA sentence from §1 above, or cite this file. It should cover four points:
  * the residual regime occurs only at 2521 for `p≤5200`;
  * the exits pass at 3037 (II) and, via the mod-e form, at 1741, 3613 and 4261;
  * the both-negative case occurs at 277, 2293, 2797 and 3361;
  * Type I never passes in its regime.

  Say explicitly that 1129 lies outside the regime.
* **F7, §§10–11 notation.** Rename the local integers, for example `S→σ` and `A,B,C,D→α,β,γ,δ`, or the like.
* **F8, Review line.** R2 has no script. Either add a census script for §§9–11 or point to this review as the
  independent replay with its coverage.

## 4. Triage

Agreed with the author's triage, with this sharpening:

* **§§9–10:** an exact structural lemma, BARRIER-SCOPED / METHOD-reorganization of the Type II search. It merits at most
  one FRONTIER §6-style line.
* **§11:** METHOD with partial exits. Not decisive at any prime `≤5200`.
* **Numerics:** DATA.
* **STATUS delta: none** (agreed).
* No CLAIMED item.
