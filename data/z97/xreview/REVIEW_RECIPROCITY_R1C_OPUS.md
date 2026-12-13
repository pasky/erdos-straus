# Cross-lab hostile review (Opus) of z97 RECIPROCITY R1c

* **Range reviewed:** `7188c366b..e5c8e3fe3`. This consists of `da38bc091` (the S1 and O1–O3 fixes from the R1b review)
  and `e5c8e3fe3` (new §§9–11). Both change only `notes/z97/RECIPROCITY.md`. Read with `git show` and `git diff`.
* **Earlier reviews:**
  * `data/z97/xreview/REVIEW_RECIPROCITY_OPUS.md` (commit `a4d9f0d26`);
  * `data/z97/xreview/REVIEW_RECIPROCITY_R1B_OPUS.md` (commit `933c55bf8`).
* **Reviewer:** Claude Opus (other lab than the author). No outside sources were used.
* **Replays:** independent sympy checks of my own, under 1 s each, with `ulimit -v 3e6`.
* **Notes consulted for existence only:** `notes/z84/SUMPROD_EXPAND.md`, `Z73_PROBE_FORCING.md`, `Z69_MINE.md`. I did not
  re-audit them.

There is no ES claim, and nothing here is CLAIMED.

## 0. Verdict

| item | verdict |
|---|---|
| S1 (the §0 R1b scope now names the two bands, both radii and `o(T/(R log²T))`) | **Fixed.** |
| O1 (thresholds `T ≥ 917301^100`, i.e. `log p ≥ 917301^{100/64}`) | **Added**, and correct. |
| O2 (w=0 included: no Type II pair at all at nonexceptional power-band levels) | **Added.** |
| O3 (the "expected polylog winners" sentence marked heuristic; the comparison inherits the supply inputs) | **Added.** |
| §8 example relabelled CERTIFIED (two engines) | **Justified.** |
| §9 cluster theorem (rel. §6 GRH and the lower linear sieve) | **Correct.** Quantifiers and costs were checked line by line; no gap. |
| §9 extraction of the disjoint cluster (`≫T^.055/log⁴T` rows, pairwise coprime `X/R`) | **Correct.** |
| §10 split theorem (necessary and sufficient completion form; exception count `T^{.976+o(1)}`) | **Correct.** The first line is exact. The second line holds at all but `o(T/(R log⁴T))` rows. |
| §11 pivot (Gaussian mixed frames) | **Algebra correct. The p=409 finite check reproduces exactly.** It is unlabelled in §0 (optional O1). |
| Triage NULL, STATUS delta none | **Agreed.** At most a FRONTIER §6 line is warranted. |

**No required fixes.** No mathematical error was found.

## 1. Earlier changes (da38bc091)

* **S1.** The §0 R1b line now reads: "only in the `√p` and `p^{3/4}` bands, all but `o(T/(R log² T))` of the supplied levels
  miss every signed subbudget even at correction radii `48b` and `⌊p^.014⌋`". This is accurate; §7 in fact covers every
  D | X. The label adds "comparison to supply inherits the supply inputs" ✓.
* **§6 threshold remark.** `b ≥ 1` needs `log T ≥ 100 log A`, i.e. `T ≥ A^{100}`. In the `(log p)^64` band this means
  `log p ≥ A^{100/64}` ✓.
* **§7 scope.** The w=0 consequence and the "heuristic only" label are present ✓.
* **§8 example.** Relabelled CERTIFIED with a pointer to my R1b §4 replay ✓.
* **§0 Review line.** Updated correctly ✓.

## 2. §9: cluster theorem

**Class.** Take `p+t ≡ 4Rq₁q₂ (mod 8R·rad(R)·q₁q₂)`. Then:
* `X = Rq₁q₂(1+2k·rad R)`, so W is odd and coprime to R, and R is exact.
* `p+t ≡ 4 (8)` because `Rq₁q₂` is odd and p ≡ 1 (8). Hence t ≡ 3 (8).
* The class is reduced, since `4Rq₁q₂ − p` is odd and prime to 3, 7, 11, 19, q₁, q₂.
* W is *not* forced coprime to q₁q₂. That is why the later exclusion of `q² | X` is needed, and it is done ✓.

**Mark supply (GRH for χ_p).**
* The negative primes in `(T^.065, T^.067]` and `(T^.068, T^.070]` have reciprocal sums
  `≈ ½ log(.067/.065) ≈ .015` and `≈ .0145`, both bounded below.
* The error/main ratio is `log²p/√y ≤ T^{1/32 − .0325} = T^{−.00125} → 0` ✓. The margin is extremely thin but valid
  asymptotically, and the band is asymptotic anyway.

**Sieve per pair.**
* The condition `d | W` is equivalent to `t ≡ −p (d)` for squarefree d prime to `2Rq₁q₂` ✓.
* The GRH main term is `T/(2φ(Q)φ(d))`. The level is `T^.30` with sifting limit `z = T^.14`, so `s = 2.14 > 2` ✓.
* The summed error is `T^{.80+1/32} = T^{.83125}`. The per-pair main term is `≥ T^{1−.01−.137}/log T = T^{.853}/log T` ✓.
* Excluding q₁ and q₂ from the sieve changes `V(z) ≍ 1/log T` by a factor `1+O(T^{−.065})`, so the dimension stays one ✓.
* **Incidences:** `Σ_{q₁,q₂} T/(Rq₁q₂ log²T) ≫ T/(R log²T)` ✓.

**Second moment.**
* For two pairs with lcm L of the marks, the number of rows is at most `T/(RL)+1`.
* The bands are disjoint, so q₁ ≠ q₂′. With 0, 1 or 2 shared primes, `Σ 1/L = O(1)` by Mertens.
* The `+1` terms over pairs of pairs total at most `(T^{.137})² = T^{.274}`, which is `O(T^.28)` ✓.
* Cauchy gives `(T/(R log²T))²/(T/R) = T/(R log⁴T)` rows ✓.
* **Square exclusion:** `Σ_q (T/(Rq²)+1) = O(T^{.935}/R + T^{.070})`, negligible ✓.

**Symbols.** For each odd prime q | X: `(q/t) = (−1/q)(t/q) = (−t/q) = (p/q) = (q/p)` (t ≡ 3 (4), and `4X = p+t`). Hence
* `(q₁/t) = (q₂/t) = −1`;
* `(R/t) = +1`, because 3 and 7 are squares mod p for p in 𝔐 and the other two bases are squares;
* `(W/t) = (X/t)·(R/t)·(q₁/t)(q₂/t) = (−1)(+1)(−1)(−1) = −1`.

So there is a q₃ | W to odd multiplicity with `(q₃/t) = (q₃/p) = −1` ✓. Replay of the identity `(q/t) = (q/p)` over 1069 odd
prime factors of X (random p in 𝔐, t ≡ 3 (8), `(t/p) = −1`): 0 failures.

**Extraction.**
* Remove the §10 exceptions (`T^{.976+o(1)} = o(T/(R log⁴T))`).
* Pigeonhole over `T^{.935}` intervals of length `T^{.065}` gives `≥ T^{.065}/(R log⁴T) ≥ T^{.055}/log⁴T` rows in one
  interval ✓.
* `gcd(X_t, X_{t′}) | (t−t′)/4`, which is an integer since t ≡ t′ (8) and is `< T^{.065}/4`. Every prime of `X/R` is at
  least `q₁ > T^{.065}`. Hence the `X/R` are pairwise coprime ✓.
* The note says correctly that this is privacy within the cluster only.

## 3. §10: split theorem

**First line (exact).**
* The remainder is `4/p − 1/X = t/(pX)`, with `gcd(t, pX) = 1`.
* Write `y = gA′`, `z = gB′` with `(A′,B′) = 1`. Then `tgA′B′ = pX(A′+B′)`, so `A′B′ | pX` and `t | A′+B′`.
* Splitting p, S and W gives the displayed `a, b′, u, v, h, δ`. The sufficiency formula checks.
* Brute-force replay of "`t/N` is a sum of two unit fractions ⟺ some AB | N has `t | A+B`" for N < 700, t < 40,
  `gcd(t,N) = 1`: 16 055 cases, 0 mismatches.

**The three eliminations**, using `4Shuv = p+t`:
* multiply by 4Shu: `t | 4Sahu² + b′p^{δ+1}`;
* multiply by 4Shv: `t | ap + 4Sb′p^δhv²`;
* directly: `t | au + b′p^δv`.

All three are positive with log `O(log p)` ✓.

**Cost.**
* At most `T^{.137}` mark pairs; `τ(S)²·2 = T^{o(1)}` choices of a, b′, δ, since `τ(R)` is polylog in T.
* `O(T^{.82} log T)` small pairs, and `O(log p/log T) = O(T^{1/64})` prime divisors above T.
* Total: `T^{.9756+o(1)}`, against `T^{.99}/log⁴T` rows ✓.

The consequences hold as stated: the second-largest of h, u, v exceeds `T^.41`, and when W is prime this is impossible.
The note scopes these to the §9 band ✓.

## 4. §11: pivot

**Algebra.**
* `N(uβ₁+vβ₂) = pn² + (u+v)² − 2auv` with `n = u+2v`, `a = 2p+1−U`.
* `V² = (4a+1)p − a(a−2)`.

Both were verified symbolically by hand and numerically on all sign/order choices at p=409.

**Type II test.** "`q | pf+b`, `4fb | q+1`" is exactly the Type II form `pf+b+d = 4efbd`, with `q = 4efb−1` and
`d = (pf+b)/q` ✓.

**p=409** (a star zero, listed in `data/z58/screens/star_prime_zeros.txt`):
* The primitive representations are `410 = 7²+19² = 11²+17²` and `1637 = 26²+31²` (1637 is prime).
* `|V| ∈ {101, 241, 277, 407, 711, 771, 783, 813}`. The eligible q (q ≡ 3 (4), coprime to p and to 4a+1) are exactly
  `{3, 11, 27, 79, 87, 271, 407, 711, 771, 783}`.
* A brute search over all `f, b ≤ (q+1)/4` finds no Type II solution for any of these q.

All three points match the note ✓.

**Star-hit remark.** The statement that "a prime q ≡ 3 (4) dividing p+1 or 4p+1 gives a star hit" is consistent with the
panel: none of the 14 star zeros has such a factor. I checked only this necessary direction. The `q | 4p+1` case does give
a Type II solution (`A = p`, `B = (q+1)/4`, `q | A+B`). I did not verify the (★) "C=1" terminology itself.

## 5. Optional changes

* **O1.** §0 gives no label for §11. Suggest "Assessment (pivot); CERTIFIED finite check at p=409".
* **O2.** Note in §9 that the mark-supply step has margin `T^{−.00125}` in the GRH χ_p sum, as for the §6 thresholds.
  Again this is asymptotic only.
* **O3.** The §8 "Decision" paragraph still says that nothing controls the `(log p)^64` band. Add a pointer: §§9–10 now
  control it partially (completions after 1/X need a large split of W).
* **O4.** One possible FRONTIER §6 line: "Disjoint negative-mark clusters at log-power levels (z97 RECIPROCITY §§9–10):
  at all but `o(T/(R log⁴T))` GRH-supplied rows, any completion after 1/X needs a split W = huv with all pair products
  `> T^.82`; an unsplit cofactor is useless; ends at selecting a split (B2)."

## 6. Not checked

* The explicit dependence on the conductor in the GRH prime number theorem.
* The linear-sieve constants.
* The audits behind `notes/z84/SUMPROD_EXPAND.md` §1 and `Z73`/`Z69`. I re-derived the criterion myself instead.
* Whether the §11 mixed-frame programme can work at all. It is labelled preliminary.
* Any finite instance of §§9–10, which is impossible at feasible sizes.
* Lean.
* Literature priority.
