# REVIEW_CRUX_OPUSF — independent hostile review of `notes/z133/CRUX.md` §7 (record gate) at `7a0882802`

Reviewer: Claude Opus (Pi side agent z133-rcruxf), cross-lab to the Astra author. Read via `git show 7a0882802:notes/z133/CRUX.md`;
`git diff 5260b7709..7a0882802` touches only `notes/z133/CRUX.md` (+74/−5; no scripts or data in the range).

**Verdict: ACCEPT-WITH-FIXES** for the §7 positive statistics (13), with the §0/STATUS-delta wording they feed.
Triage: correct as mathematics. As a STATUS item it is a **minor RECORD**: merge it as one clause into §1A (averages). Do not
add it as a new §1D row (fix F4). No CLAIMED proof. No major flaw. ES stays open, and §7 gives nothing at a prescribed prime.

## 1. Coverage

**Checked line by line by hand:** all of §7: the definition of U, the upper mean, the direct E R ≪ L² proof, the lower count,
(14), the conditional-mean (mod M) step, the high-gcd tail, the prime transfer (BV + Cauchy + m_z moments) and the conclusion.
The §§2–4 inputs that §7 uses: the privacy theorem (components are points or edges, and each triple has at most one shared
slot, so U ≤ 1); the base bijection (10); "shared slot ⇒ n<p"; the E N ≪ 1 route via BT ≤ √P and (12); and the §4
mean bound < 1/5 (numerics redone).

**External sources checked:** the archived `sources/lit2026/audit-elsholtz-tao-1107.1010.txt`, Thm 1.1. Its prime Type II line is
`N log²N ≪ Σ_{p≤N} f_II(p) ≪ N log²N`, with **no** log log. The text says earlier arXiv versions claimed the log log version, and
Jia found a gap. f_II counts ordered (y,z), so f_II = 2T.
**Internal source checked:** `notes/z80/R_BELOW_619.md` §4 (6): f_II(p) ≥ (1/(112ζ(3))−ε)log³p outside O(π(X)/log³X) primes
≤ X. It is internal, rel. z79 LOWER_TAIL Haar moments, with several Opus reviews.

**Replayed (scratch `mktemp -d`, uv, `ulimit -v 2000000`, `timeout 45`, one process, each run under 2 s):**
* Brute-force Type II enumeration (x ∈ (p/4,p/2), d | x², d<x, d ≡ −x mod 4x−p) at 8521, 241, 2521, 3361 and 679249.
  Results: privacy holds (max slot multiplicity 2, no triple with both slots shared); every shared A ≡ 0 mod 4; shared slots
  equal (10) hits plus the recursion rows of (6)–(7) with n | p+4e. At 679249 the counts are T=73, J=7, base=6, N=1, and the
  N row is (a,b,i)=(1,1,2), n=4895, A=1224. The §5 triples (169847,1224,719352), (169848,1224,40103), (2199,8,17592) and
  (2200,8,550) are confirmed exactly.
* Thirty random primes in the six hard classes mod 840, in (2·10⁵, 4·10⁵) (seed 133). Results: identity J = base + N holds at
  all 30 (N=0 at all), privacy holds everywhere, T=0 never occurs; ΣT=1114, ΣJ=93, 2ΣJ/ΣT=0.167, mean U=0.165. This only
  sanity-checks the bookkeeping. It is not a test of the 1/L rate, because the constants are uncontrolled.
* The §7 transitivity / constant conditional mean: for M ∈ {143, 121, 169}, Σ_{α,β mod M} φ(h)·1[r ≡ −4α mod h], with
  h = (16αβ−1, M), equals M² for every unit r (exactly constant). This includes non-unit α, which can never meet h.

**Not checked:** BV, BT and PNT themselves (standard); the internal z79 Haar machinery behind R_BELOW_619 (6) (taken as
reviewed); §§1, 5 and 6 beyond what §7 uses; the §4 resultant argument for (11) (used only via E N ≪ 1, which also follows
from BT + (12)); external literature on "shared-denominator proportion" statistics (no web search; nothing found in the repo).

## 2. The main deductions of §7, verified

1. **U is a proportion.** §2 makes each repeated slot lie in exactly two triples, and each triple has at most one repeated
   slot. So #{triples with a shared slot} = 2J ≤ T, and U ∈ [0,1]. ✓
2. **Upper mean E J ≪ L².**
   * J = #(10) hits + N. Since u+v is odd, exactly one endpoint is even, and the 4|endpoint hits are at most R/2 (ordered
     words, u ≠ v). ✓
   * The direct proof of E R ≪ L² is correct. The two smallest letters have product ≪ P^{2/3}, which gives BT with
     log(P/q) ≫ L.
     * Case "t largest": Σ 1/φ(4uv) ≪ L².
     * Case "v (or u) largest": dyadic (u,t) boxes; fixing the smaller variable, Σ_{d≪W²} μ²(d)/φ(d)(1+W/d) = O(W) gives O(1)
       per box, and there are O(L²) boxes.
   * E N ≪ 1 comes from §4: BT up to √P, then (12), whose dyadic count O(T^{1/3}log T) rows × 2P/T gives P Y^{−2/3}log Y.
     This uses n<p for any shared slot: for n>p, u = n−p ≡ 2 mod 4. ✓
3. **Lower count.**
   * Rows H<a,b≤H^{1.1}, 840|a, n = 16ab−1 ≤ P^{.12}, with (n,840) = (4a,n) = 1. A hit gives k = (p+4a)/n ≥ 1, a (10) hit and
     a genuine shared slot A = 4ab.
   * Distinct hitting rows give distinct slots: equal ab forces a ≡ a′ mod n with a,a′<n. So W ≤ J. ✓
   * μ = Σ1/n ≍ L² (tiny constant, irrelevant). ✓
   * (14) is right: φ(lcm)φ(gcd) = φ(n_i)φ(n_j) and compatibility is a_i ≡ a_j mod d.
4. **Conditional mean given p mod M.**
   * P(p ≡ c mod n | p mod M) = φ(h)/φ(n)·1[...] holds exactly, even when n/h shares primes with M (same φ-lcm identity).
   * Its square-sum is exactly the (d,M)-modified second moment, and the modification is exact for d ≤ Y, since d is coprime
     to 840 and d ≤ Y ⇒ d | M.
   * Asymptotic equidistribution of (a,b) mod M under the 1/(16ab) weights, together with the (a,b) → (ua, u⁻¹b) action, makes
     the conditional mean constant. I replayed this exactly for small M above. ✓
5. **High gcd.**
   * Dropping the nonnegative modified terms at d>Y gives a valid upper bound. ✓
   * Distinct compatible rows have b_i ≡ b_j as well, so d ≤ H^{1.1}. ✓
   * Per box: φ(d) residue pairs × Π(Z/d) × d/(Z₁Z₂Z₃Z₄) gives 1/d² for d ≤ H, and H^{.4}/d² for H<d≤H^{1.1}. The total is
     O(L⁴/Y + L⁴H^{−.6}). The diagonal is O(μ).
   * Hence E W² ≤ μ²(1+o(1)+O(1/Y)), and Var W = o(L⁴) after P→∞, then Y→∞. ✓ The order of limits is correct.
6. **Prime transfer.**
   * Each row or compatible pair is one reduced class mod 840z with z ≤ P^{.24}.
   * m_z ≤ (Σ_{d|z}τ(d+1))², because (a,b) ↦ n is at most τ(n+1)-to-one.
   * The Hölder step m_z² ≤ τ(z)³Στ(d+1)⁴ is correct, and so is z = dj with submultiplicativity.
   * Cauchy with the trivial E ≪ P/z, plus BV at arbitrary A, gives the relative error L^{1+(C−A)/2}.
   * Normalisation: φ(840)/φ(840z) = 1/φ(z). ✓
   * Chebyshev then gives W ≥ μ/2 with probability → 1. ✓
7. **Conclusion.**
   * E T ≍ L³: the upper bound is ET (corrected version, AP restriction and dyadic window cost constants); the lower bound is
     R_BELOW_619 (6).
   * E U ≪ 1/L: use J/L³ on the good set and U ≤ 1 off it, where the bad set has mass O(L^{−3}).
   * E U ≫ 1/L: use J ≫ L² w.h.p. together with Markov on T ≤ CL³.
   * Conditioning on T>0 costs a factor 1+O(L^{−3}).
   * The w-window holds in both directions, with w^{1/2} Markov thresholds. ✓

**Debated failure points that survived:**
* (a) The log log in ET would break every *lower* half: 2EJ/ET ≫ 1/L, E U ≫ 1/L and "for each w→∞". It is absent in the
  cited final version. This is load-bearing, so see F1.
* (b) The weights φ(n)/n are needed only to make the CRT mean exactly 1/n. They do not bias W ≤ J.
* (c) The (log P)^{−1+o(1)} claim needs both tails. The upper tail rests on the R_BELOW_619 lower tail of T at rate o(1);
  the mean bound E U ≪ 1/L needs that rate to be O(1/L), and L^{−3} suffices.

## 3. Required fixes (by location)

* **F1 (§7 Conclusion and §0 §7 label; required, small).** Pin the ET version: the corrected final arXiv 1107.1010 / JAMS
  2013 text, Thm 1.1 fourth line, `Σ_{p≤N} f_II(p) ≪ N log²N`. Earlier versions carry log log N, which would kill
  2EJ/ET ≫ 1/L, E U ≫ 1/L and the w-window lower side. Also say f_II counts ordered (y,z), so f_II = 2T.
* **F2 (§0 label; required).** Split the dependencies:
  * `2EJ/ET ≍ 1/L` and `E J ≍ L²` need only BT/BV/PNT, divisor moments and ET.
  * `E T ≫ L³`, `E U ≪ 1/L`, the U upper tail and "conditioned on T>0" also need R_BELOW_619 (6). That result is internal and
    unrefereed, and rests on the z79 LOWER_TAIL Haar moments. Name LOWER_TAIL explicitly instead of "its cited inputs".
* **F3 (§7 Lower count, precedence; required).** State that the rows are exactly the R_BELOW_619 §4 / z79 s=2 trial chart
  (periods 4ad−1, targets −a), restricted to 840|a. Also state that E R ≍ L² and almost-all R ≫ L² are known (Z53_PZ §9.1,
  NONCRT_POINTWISE, STATUS §1A).
  * So the orders in (13) are a restricted instance of existing ★ statistics, combined with the ET/R_BELOW_619 f_II orders.
  * The genuinely new input is the identification J = #(4|endpoint ★) + N (§§2–4). Even the base-collision family is
    anticipated by WINDSEMI §12 (16) (start c=1, a=4E).
  * No contrary statistical priority was found in the repo; external literature was not checked.
* **F4 (STATUS delta; required for promotion).**
  * Wrong section: this is an average/almost-all statement, so it belongs in §1A, not §1D (structure theorems).
  * STATUS is at its 250-line cap at `7a0882802`, and the 5-line delta does not pass the "strong number theorist" test as a
    separate item.
  * Recommend one clause appended to the existing R/f_II §1A row, e.g.: "Type II triples sharing a p-multiple: proportion
    (log P)^{−1+o(1)} in prime probability, order 1/log P in mean, on each hard AP (z133 `CRUX.md` §7)." Keep the fixed-p
    identity J = #(4|endpoint ★) + N (§3–4) in FRONTIER or the note, not STATUS. Otherwise demote to WAVES only.
* **F5 (§0 Result/STATUS delta conventions; minor).**
  * Say "mean over primes p ∈ (P,2P] in the fixed class, uniform weight" for the means as well, not only for the
    probability statement. §4 uses p ≤ P instead.
  * Keep "U = 0 when T = 0".
  * Say whether the six classes are essential. They are not: the §7 proof works in any reduced class ≡ 1 mod 4. State this or
    say "hard" is a scope choice.
* **F6 (§7 lower count; optional clarity).** Add one sentence: two hitting rows with equal ab cannot coexist (a ≡ a′ mod n), and
  this is why W ≤ J. Currently it is implicit in "by §3".

## 4. Labels, scope and falsifiers

* **Labels:** §7 PROVED rel. the named inputs is correct, and so is "ineffective" (BV). With F2 it becomes precise.
* **Scope:** the note's scope statements are honest (no fixed-p positivity, "least denominator may still be shared",
  ordinary positive triples). The §§6–7 split between signed and positive is respected.
* **Falsifiers:** F1–F4 in the note concern §§1–5. For §7 the natural falsifier is a hard-class prime population where
  sharing does not decay. The data above (U ≈ 0.17 at L ≈ 12.5) is consistent with C/L, and no contradiction was found.

## 5. Replay code

The scratch directory is not committed. The core enumerator is 20 lines:
* For each x, d runs over the divisors of x² with d<x and (d+x) ≡ 0 mod 4x−p; then A=(d+x)/k and B=(x²/d+x)/k.
* The base test is (16ab−1) | p+4a.
* The rows are iterated by (6), with n=4A−1, e=aS and the test n | p+4e.
