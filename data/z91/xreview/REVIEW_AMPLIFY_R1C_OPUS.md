# Hostile cross-lab supplement (Opus): z91 AMPLIFY R1c, `1344695da..eea682f57`

**Scope.** This supplement covers the exact commits in that range:
* `d50c179bf`: §8, pooled slots, GRH supply and the cross-input collision.
* `be9c5a3c6`: the R1 fixes.
* `eea682f57`: §§9–10, plus `scripts/z91_amplify_chain.py` and `scripts/z91_amplify_joint.py`.

I reviewed these commits through `git show` only and looked at no uncommitted work. The earlier report is
`REVIEW_AMPLIFY_OPUS.md` (§§1–7, through `1344695da`).

**Bottom line.** All the stated mathematics checks out. The finite claims at p=2521 replicate on an **independent
engine**: my own triple enumeration, my own implementation of the §9 moves from the note text, and my own join search.
The one-join "necessity" in §10 depends on the cost convention, and §0 states it without that qualifier. This is the only
required fix (R2). Triage NULL with no STATUS delta remains correct. Nothing here bears on ES itself, which remains open.

## 1. R1 fixes (`be9c5a3c6`)

R1 is adequately addressed. §5 now credits:
* `AMPLIFY_EXCEPTION.md` Thm 2.2 (switched, 4ab|pq−1) for Type II at q;
* the I1 e↔f exchange (4ad|pq−1) for Type I at q;
* Thm 2.2(a,b) for the general principle.

It confines novelty to §§6–7. The §0 Review line is correct. O3 (naming the Kloosterman/Salié bounds) is done. O1 and O2
were not taken; both were optional.

## 2. §8: pooled tests, global budget, GRH supply, cross-input valuations

**Difference slot (correct).**
* From `p−q=4x(m−1)` with m≥2 we get `p+k=4mx` and `p≡mq (k)`.
* q∤x, so for prime q every split is nonmixed.
* Sending `(qa,b)` to `(pa,mb)` preserves k|sum, and `pa·mb | pmx`.
* The residual is `4/p−1/(mx)=k/(pmx)`.

*Minor attribution fix (should):* this is the same-type transport H|q−p of Thm 2.2 for Type II at q, and the I1 fixed-f
transport (4ad|p−q) for Type I at q. One clause in §8 should say so, parallel to the §5 paragraph.

**Global budget, the pooled control (PROVED rel. ET Prop 1.7; correct).**
* Fix an output triple at p and one of its three slots. That fixes k: `k=(4Y−1)/p` in the product case, `k=4X−p` in the
  difference case.
* Then x divides Y or X, both <p², and q=4x−k is forced.
* So there are at most `3·p^{o(1)}` pairs per triple, and `f(p)=f_I+f_II≤p^{3/5+o(1)}`.

This correctly shows that the pooled exclusions cannot give a density contradiction.

**GRH supply (correct; label wording only).**
* Slot ranges: 4x/q=(d/D)(p/q−1)∈(1.64,1.6766), so x/q∈(.41,.4192)⊂(.40,.45). Also 4x | p−q, since d|D and 4D|p−q.
* Supply: the q-interval has length ≫pB/D for every B∈[1,D]. Orthogonality mod 4D gives the main term ≫pB/(D²log p).
* The twisted part: χ·(·/p) is nonprincipal mod 4Dp, and the GRH error is O(√p log²p). The result is ≥p^{.98−o(1)}
  distinct q.
* Sign: q≡p (4D) and p≡1 (8) give (d/q)=(d/p) and (D/q)=(D/p) by reciprocity, so (x/q)=(d/p)(q/p)(D/p)=−1.
* Sanity replay: p=1000000003801≡1 (840), D=19#, all 255 divisor bins, 59 slots. All have 4x|p−q, x∈(.40q,.45q), (x/q)=−1
  and (d/p)=σ. There were no failures, though the test is small.

*Label wording (should):* the repo convention (STATUS §1B/§1, z84 LIT_SCOUT) is "PROVED rel. Lean-checked Dirichlet GRH
(Alpöge; unrefereed; deduction not formalized)". §0's phrase "internally used unrefereed Dirichlet GRH input" is unclear
and should use that wording.

**Cross-input valuation test (correct; Assessment caveat).**
* `q_i≡(Y_k/x_i)^{-1} (k)` holds.
* The box width is v(Y_k).
* The ratio of opposite classes is reduced, and if it lies within the width then UV|Y_k, so Y_k splits.
* The p=97 example replays: Y=1140; both x are negative at 97; 551+13≡0 (47); the ratio is 19²/15; and 1140 has no split
  at 47.

*Caveat (optional to add):* every class used is a divisor-fraction of Y_k, so the pooled cross-input test is
a redistribution of p's own label-k split test (B2). It is stronger than testing the slots one at a time, but it can never
be stronger than the Type I test of p at label k. The note's "does not force any opposite pair" is consistent with this.

## 3. §9: moves and the finite transfer tests at 2521

**The operations (all PROVED; checked by hand).**
* X/Y: r≡−h (4uv) gives uv|X, and the residual is h/(rX) or h/Y.
* D/P:
  * the residual is reduced when q∤x, which gives av|x;
  * r≡mq (h) in D and mq≡1 (h) in P;
  * the products divide rX and Y respectively.
* L/I:
  * one entry contains q, since otherwise uv|L and k≤u+v≤L+1<4L−1;
  * the congruences r≡q (k) and rq≡1 (k) give the sums.

**Independent replay** (`/tmp` scratch, 1.5 s):
* Triples are enumerated over **all** δ|(qx)², not the script's q-exponent shortcut, and every one is checked by
  `Fraction`.
* The moves are written directly from the note text, and every output was asserted to be an enumerated triple at r.

Results:
* Primes ≡1 (24) up to 2521: 903 states, with a distance histogram identical to the script's.
* At q=241 all eight triples are incompatible with both §8 tests. Their distances in sorted-triple order are
  `3,5,5,3,3,5,4,3`, which matches the note's `5,3,3,5,5,3,4,3` triple by triple after reordering.
* Hard primes only: 81 states.
* I computed **productive** h directly: odd h with h/(pX_h) or h/Y_h splitting gives 12 values. All lie in the script's H
  (21 fully reduced slot costs of p's triples; the 9 extras are p-divisible slot costs coming from Type II).
* The adversarial closed set has exactly 9 triples (1009:1, 1129:2, 1201:3, 1801:3) whether forbidding by H or only by
  productive h.
* The argument that productive ⊆ H checks out:
  * In case X with p|h, the split labels would be prime to p, with sum ≤x′+1<h, which is impossible.
  * In case Y the slot pY_h has reduced cost h/gcd(h,Y_h)=h.

**Scope.** §9 is correctly labelled EVIDENCE and caveated. The adversarial set is closed only under §9 moves, and the
productive-divisor test is restricted to hard primes.

## 4. §10: the joint example and the change of convention

**Independent replay** (my own engine and my own join search, which includes one- and three-factor products, inverses,
repetitions and the (4x/q)^{±1} step under 4x≡q (h), (q,h)=1):

| item | result |
|---|---|
| states / reverse-reachable | 4972 / 3492 (the script's run also prints 4972) |
| outside triples at 953 / 1013 | 1 of 41 / 3 of 35; the outside lists agree |
| join arithmetic | (12067/5)(1100/1097)=2420, (19/8)·3040=7220, (8/19)/66880=1/158840, all ≡−1 (3); 4x≡q (3) at all three slots; product 110; 4·220−877=3, 110 \| 877·220, split gives (220,64898,7138780) |
| path edges | 953→1097 (P) and 1013→2477 (Y) are edges of my graph; the 877 target has distance 6 |
| unreduced convention, singletons | 953: no join; 1013: no join |
| unreduced convention, pooled | a join exists. My search returned a different witness first: h=7, 1280·1280/81920=20 |
| **fully reduced convention** | 953: still no join; **1013 joins alone**: h=3, factors 1280·(19/8)/11552=19/5 (the script's own path: 19/8 at 2477, 1/7220 at 1013, 11552 at 1621), target (2153,(680,2584,3477095)) |

The 2153 target is exactly the edge case of the convention. Here x=2153·1615 and 4L−1=6459=3·2153, so the unreduced cost
6459 forbids the join that the reduced cost 3 allows. The split itself is valid: 19·5 | 1615 and 3 | 24.

So "neither input alone works" holds **only** with the unreduced cost h=(4X−r)/gcd(r,X). That convention is an
artificial restriction: the fully reduced cost is the natural one, and §9 itself uses it for H at 2521. The note discloses
this in its sensitivity check. However, the §0 Result sentence ("An all-choices finite test needs a joint cancellation
from two smaller prime inputs in the one-join calculus") does not, and it is what will be quoted in WAVES. Inputs and
interval were also selected after trying alternatives (disclosed).

## 5. Required vs optional changes

* **R2 (required).** §0 Result, and any WAVES line, must say that two-input necessity holds only under the unreduced-cost
  one-join convention. Under fully reduced costs, which is §9's convention, 1013 suffices alone, and only the 953 survivor
  needs a second input or more. Equivalently, state that the §10 necessity is an artefact of the convention, selected
  after search.
* S1 (should). Credit the §8 difference test to the same-type transport (Thm 2.2, H|q−p) and to I1 with fixed f.
* S2 (should). Use the repo's standard GRH label: "rel. Lean-checked Dirichlet GRH (Alpöge; unrefereed; deduction not
  formalized)".
* O4 (optional). Add the Assessment that the cross-input valuation test (§8) and the simultaneous valuation test (§9)
  redistribute p's own split tests at k or h. They are not independent constraints.
* O5 (optional). The §§9–10 finite claims are now two-engine EVIDENCE (this report), so §0 "one-engine" can be updated.

## 6. Verdicts

| item | verdict |
|---|---|
| R1 fixes | adequate |
| §8 difference test + global budget | PROVED rel. ET Prop 1.7; correct (S1) |
| §8 GRH supply | PROVED rel. Lean-checked Dirichlet GRH + PNT, repo convention; correct (S2) |
| §8 cross-input valuation | correct; a re-encoding of p's label-k test (O4) |
| §9 moves and the 2521 tests | operations PROVED; finite results replicated independently, EVIDENCE |
| §10 joint example | correct and replicated; necessity convention-dependent (**R2**) |

No promotion is warranted beyond a WAVES line. Triage NULL is confirmed.

**Not checked:**
* I did not rederive the explicit-formula constants under GRH.
* I did not check the join calculus beyond one join, or inputs and intervals other than those in the note.
* I did not check composite intermediate inputs.
* I did not re-verify ET Prop 1.7 in the source.
