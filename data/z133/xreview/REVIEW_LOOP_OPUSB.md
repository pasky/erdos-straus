# Hostile review (Opus, lab B) of z133 LOOP at `ae39db81a`, focused on the new §7

Reviewed: `git show ae39db81a:notes/z133/LOOP.md`. The diff `e7124b2b0..ae39db81a` touches only that note:
the new §7, the §0 "Pointwise loop threshold" paragraph, and the Label line. No scripts or data were committed.
Author: Astra (GPT). Reviewer: Claude Opus (other lab).

**Verdict: ACCEPT-WITH-FIXES (minor, form only).** I found no mathematical error in §7 or in the §1 foundations it uses.
Triage BARRIER-SCOPED and `STATUS delta: none` are right. No claim of ES, or of ES for large p, is made or implied.

## 1. Line-by-line checks by hand

**Foundations (§1) used by §7.**
* The identities `E=kA−x=nx−pA=(kn−p)/4` hold.
* `nm=1+4pF` holds.
* `EF−nd=A(nB−pF)=A²` holds, which is (2).
* The identity `4/p−1/x−1/(pA)−1/(pB)=d/(xAB)` holds.
* `p∤n` always holds: if `p|n` then `nB≡A` forces `p|A`, which contradicts `4A≡1`. So F is fixed mod n and B is fixed
  mod p.
* At d=0 we get `p/4<x<p/2` (strict, since p is odd).
* Ordinary solutions are all marked. This is also replayed in §2 below.

**(8)** `16pd=kNM−p(N+M)−2p−k`. I re-derived it from `4pF=NM−1` and `16AB=(N+1)(M+1)`. It is correct.

**Lower exclusion.** Correct, and it uses neither the mark nor deletion.
* `A≥p` gives `p≤(n+1)/4`. Also `k>0` and `k≡−p≡3 (mod 4)`, so `k≥3` and `E≥(11n−1)/16`.
* `F=n` is impossible, since `n∤1+4pn`.
* At most one F lies in `[1,n)`. For `F≥n+1`, `16n·d ≥ (10n−2)(n+1) = 10n²+8n−2 > 10n²`. So `d>5n/8≥(5/8)min(n,m)`,
  and each `A≥p` has at most one simple neighbour.
* Below p, `nB≡A` and `mA≡B` give a matching.
* Hence the components are double stars.
* Leaf degrees are finite: as `B→∞` the ratio `d/n→∞`, because `k−p/N>0`.
* One remark. Without the mark there is a self-loop at `A=B=p`. There `n=4p−1` and `χ(−1)=+1`. Then
  `d=(5p−3)/2 < 5n/8 = (20p−5)/8`. The mark excludes it, and in any case it is not a cycle of a simple graph. The proof is
  otherwise mark-free.

**Supply: the four packets.**
* The four vertices are distinct. Labels are `≡n,m (mod p)`, so all four packets are marked.
* `x=(p+k)/4` is integral. F is integral via `NM≡1 (mod 4p)`.
* `E,E_B>0` holds because `k>p/N,p/M`.
* Bracket `β=k−p/N−p/M−(2p+k)/(NM)` and `d/min(N,M)=max(N,M)β/(16p)`:
  * **00:** `β∈[1/3−2C−o(1), 12/5−C]`, which is negative. `|β|≤2C+2`, so `|d|/min≤(2C+2)/(16C)<1/4`.
  * **01 and 10:** `β∈(1/3−1/4−o(1), 12/5]`, which is positive. `M≤(4+1/C)p`, so the ratio is
    `≤3(4+1/C)/20=3/5+O(1/C)<5/8` for `C>6`.
  * **11:** `β=5/2+O(1/C)` and `max(N,M)/(16p)=1/4+O(1/C)`, so the ratio is `5/8+O(1/C)`. It sits strictly above 5/8,
    as the exclusion requires.
* The cycle is `a–b–(a+p)–(b+p)–a`. It has both signs: 00 is negative and the other three are positive.

**|J|/|I|.**
* Each window `[k−12/5, k−1/3]`, for `k≡3 (mod 4)`, has length `31/15` per period 4. That gives the fraction 31/60.
* The weight `p/t²` varies by a relative `O(1/C)` per period.
* There are `O(C)` windows, giving an `O(C)` count error, which is `O(C²/p)` relative. This is fine.

**(7).** The derivation is correct.
* The zero mode gives `(p−1)|U||I|/(2p²)`.
* Every nonzero mode `(h,h')≠(0,0)` gives one of four sums, each `≤2√p`:
  * a Kloosterman sum (Weil);
  * a Salié sum, for the `χ` twist (bounded by `2√p` by its explicit evaluation);
  * a Ramanujan sum (= −1), when exactly one frequency is zero, untwisted;
  * a Gauss sum (`√p`), likewise, twisted. Here I used `χ(t̄)=χ(t)`.
* `‖Î‖₁=O(log p)`: a geometric series, with `4h` ranging over all residues.
* `‖Ĵ‖₁=O(√C log p)` (Parseval/translation argument). I checked each step:
  * the translate `J+4r` differs from J on at most `2r` points per step-4 interval, so `O(Cr)` in total;
  * for `L≤p/8`, `L·r/p ≥ 1/4−L/p ≥ 1/8`; for `p/8<L≤p/4`, `r≥1` gives `>1/8`; and `2Lr/p≤1/2`;
  * so `|e(·)−1| ≥ 2 sin(π/8)`;
  * with Parseval normalisation `(1/p)Σ|f|²`, the block sum is `O(Cr/p)=O(C/L)`;
  * Cauchy over the `≍L` frequencies gives `O(√C)` per block, and there are `O(log p)` blocks.
* The ratio of error to main term is `≪ C^{5/2}log²p/√p ≤ (log p)^{-1/2}` for `C≤p^{1/5}/log p`. So "o uniformly" is
  right, though the decay is slow.

**Inclusion–exclusion.**
* The marked inverse relation is symmetric, since `χ(n⁻¹)=χ(n)`.
* Hence `|J×J| ≥ 2|J×I| − |I×I|`, giving `(2·31/60−1+O(1/C))·main = (1/30+O(1/C))·main`. This is correct.
* `n≠m`, because `n≢±1` in the range.

**Removal of ordinary classes.**
* `kA=x(1+A/B)≤2x<p` holds.
* If `A≤√p`, that is at most √p classes directly. The parenthetical "(test `E|A²`)" is superfluous: A alone fixes the
  class.
* If `k≤√p`, then `EE_B=x²` holds at d=0 (I re-derived it), giving `≤√p·τ(x²)=O(p^{1/2+ρ})` classes.
* This is `o(p/C²)`, because `C²≤p^{2/5}`.
* A Type I slot has `p|4A−1` (from `(4A−1)xy=pA(x+y)` with `p∤xy`), so it cannot lie in a nonzero class.
* Three p-denominators are impossible.
* The inverse-label class `{n, n⁻¹} mod p` is invariant along p-slot edges at every error.
* So "no payment anywhere in the component, at any error, under p-slot moves" is correct within the stated scope. The
  scope already excludes moves that retain x alone.

**"Sharp" and the vanishing increment.**
* The exclusion holds at exactly 5/8 for every p. The supply holds at `5/8+K/C` with `C` up to `p^{1/5}/log p`. So the
  threshold is sharp as `p→∞`, and `η` may decay like `log p/p^{1/5}`.
* "`≫_η p`" means `≫ p/C² ≍ η²p`. This is correct.

## 2. Replays

All replays ran in `/tmp/loopB.LBKiY1`, with `uv run --offline --no-project python`, `ulimit -v ≤3e6`, a single process,
and each run under 6 s.

* **Exclusion, brute force.** Primes p = 1009, 2521, 4001, 7057, all `A,B≤3p`. An edge exists iff the minimal admissible
  x has `d≤(5/8)min(n,m)`; d increases with x, so this is exact for the upper budget.
  * Marked: **0 cycles** and **0 vertices `A≥p` of degree >1**, at every prime.
  * Unmarked: the only "cycles" are self-loops. They sit at `A=p` (the one noted in §1) and at `A=(p+1)/2`, which has
    `n=2p+1≡1`, `n²≡1`. This is consistent.
  * Budget `5/8+1/10`: cycles appear (4, 9, 11 and 14 of them respectively).
* **Kruskal first-cycle budget**, marked graph, `A,B≤2p`. The upper-one-sided and the two-sided `|d|` thresholds agree:

  | p | first-cycle budget |
  |---|---|
  | 1009 | .6609 |
  | 7057 | .6533 |
  | 40009 | .6349 |
  | 40013 | .6335 |
  | 100049 | .6272 |
  | 100057 | .6305 |
  | 100069 | .6337 |

  These are upper bounds on the true thresholds, since the window is restricted. They fall toward 5/8 from above, which is
  consistent with sharpness.
* **Supply replay.** p = 1000033 (C = 6, 10), p = 4000037 (C = 12) and p = 100000049 (C = 40, 80).
  * The script computes I and J, the marked inverse pairs, and the ordinary classes.
  * Ordinary classes are enumerated via the `k≤√p` and `A≤√p` split. This split agrees exactly with a brute-force
    enumeration over all x at p = 2521, 4129, 8089, 9241, which also confirms `kA<p`.
  * For every surviving class (21, 10, 23, 79 and 16 classes) it asserts all of the following: F integral; `E,E_B>0`;
    identity (8); all four packets marked; the sign pattern `(−,+,+,+)`; `00<1/4`; `01,10≤3(4+1/C)/20`; and
    `11>5/8`.
  * The 11 ratio satisfies `C(r₁₁−5/8)≈0.18`, so `K≈0.2` suffices empirically.
  * The pair count `II` matches the main term of (7) to within 3–15%: 216 vs 217.0; 90 vs 78.1; 212 vs 217.0; 530 vs 488.3;
    116 vs 122.1.
* **Foundations.**
  * Every ordinary Type II solution is marked, at p = 2521, 4129, 8089, 9241, 10009, 12401 (3–31 solutions each).
  * The §3 examples at 2521 reproduce exactly: `d=+1` with `χ=−1`; `d=−1` with `χ=−1`; `d=0`.
  * The divisors of `p+4` and `4p+1` at 2521 are all `≡1 (mod 4)`.

## 3. Critique and debate

* **Numerics cannot reach the regime of (7).** The uniform range `C₀≤C≤p^{1/5}/log p` is nonempty only for
  `p ≳ (C₀ log p)^5`. For p = 10⁸ that cap is about 2.2. The replays above therefore only test the identities and the
  construction, not the counting argument.
  * At feasible sizes the inclusion–exclusion lower bound `2JI−II` is often negative: −16 (p = 1000033, C = 6), −2
    (p = 1000033, C = 10), −2 (p = 100000049, C = 80). The true `JJ` count is still positive.
  * The margin is `2·31/60−1 = 1/30`, which is thin, and `|J|/|I|` was 0.47–0.535 at the C tested.
  * The note is purely asymptotic ("No numerical onset" in Scope), so this is not an error. A one-line remark would
    prevent misreading. A wider window would raise the margin: the 01 edge in fact tolerates `k_n−p/n` up to `≈5/2`, above
    about `1/4`, i.e. fraction ≈9/16.
* **Relation to §5.** For every budget `≤5n/8`, the §7 exclusion already gives cycle-freeness of the simple graph at
  **every** prime, with no density and no deletion. That includes §5's `n^{1/2−ε}`.
  * The surviving content of §5 part 2 is the finer **no-turn** statement: stars and bundles rather than double stars.
  * §0 half-says this ("Even without the deletions"). An explicit sentence would keep readers from over-weighting §5's
    "no cycles" content.
* **Strength as a barrier.** §7 works at linear error `|d|≈0.6n`, far from ES. What it kills is narrow but real: any
  argument that turns a cycle or loop in this relaxed p-slot graph into a payment fails at every large prime. The reason is
  that the cycles live in inverse classes with no ordinary solution at all. Below 5/8 there are no cycles to use.
  * BARRIER-SCOPED is the right class. It is not BARRIER-BROAD: the obstruction is specific to this graph and moves that
    retain a p-slot.
  * The Gap paragraph is honest.
* **Label.** The Label line has PROVED elementary plus the classical Weil and Salié bounds and the divisor bound for §7.
  That matches what is used. No PNT is needed in §7.

## 4. Required fixes (minor)

1. **§0, "Pointwise loop threshold":** change "at **every** prime in the class" to "at every prime `p≡1 mod 4`". The
   theorem does not need `1 mod 840`, and "the class" reads as the density class of the Result line.
2. **§7, removal step:** delete "(test `E|A²`)". Instead say "at most √p classes, since A fixes the class".
3. **§0, Review line:** record this review.

Optional:
4. In the lower exclusion, add that the mark is used only to exclude self-loops (unmarked `A=B=p`).
5. Add the remark from §3 on the 1/30 margin, and on the asymptotic-only range of the counting step.
6. Add a sentence that §7's exclusion subsumes §5's cycle-freeness pointwise, so that §5's content is the no-turn
   refinement.
7. Optional: commit a small replay script for the four-packet construction and the brute-force exclusion. The checks in
   §2 take seconds.

## 5. Coverage and what was not checked

**Checked:**
* all of §7 (statement, exclusion, |J|/|I|, (7) including the ℓ¹ bounds, inclusion–exclusion, removal, the four packets,
  class invariance);
* §0 as it bears on §7;
* the §1 identities and the mark claim;
* the §3 2521 examples (numerically only).

**Not checked:**
* the proofs in §§2–6: the descent (4)–(5), the turn count (6), the density theorem, and the §6 supply. I re-verified none
  of them; §7 does not depend on them;
* the explicit values of `C₀` and `K` (`K≈0.2` is only observed);
* the classical Weil and Salié bounds themselves (cited);
* priority (the note makes no claim).

Triage: **BARRIER-SCOPED**. STATUS delta: none. FRONTIER §6: merge into the one LOOP line, e.g. "the p-slot relaxed graph
is cycle-free up to `d≤5n/8` at every p; above it there are barren signed four-cycles at every large p (z133 LOOP §7)".
