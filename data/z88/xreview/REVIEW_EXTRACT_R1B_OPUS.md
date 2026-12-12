# Hostile cross-lab review R1b: `notes/z88/EXTRACT.md` §§5–8, 579ddd558..379f07311

Reviewer: Claude Opus. Range audited by `git diff 579ddd558 379f07311` (EXTRACT.md, z88_extract.py) and
`git show 379f07311:scripts/z88_extract_strip.py`. Replays ran on a `git archive 379f07311` extract in
`/tmp/z88r1b/arch` (scripts + `data/z58/screens`); my own scripts `/tmp/z88r1b/r1b.py`, `supply.py` (sympy;
key logic described below). R1 is `REVIEW_EXTRACT_OPUS.md` (f7999a0af).

## Verdicts

| item | verdict |
|---|---|
| R1 fix: full e=1 line at 37, 3361 | **closed**. Bound `f≤p` is valid (`p=4bd−(b+d)/f ≥ 2bd ≥ b+d ≥ f`), and the new assert passes at the exact commit |
| §6 reciprocity `(r/s)=(r/p)`, m even, Type I identity | **correct** |
| §6 conservation test `m>2|B| ⇒ ES` | **correct** (proof checked line by line; 0 failures in a 5.9M-tuple abstract check, 1.68M of them in the test range). One wording fix is required (W1) |
| §6 adaptive pairing | **correct**; the "gain iff B loses ≥2" criterion is right |
| §7 half-size seeds, `|D|=2j+1`, `|B|=2j−c≤1`, length bound and optimality | **correct**; independent reimplementation for all 196 primes `s≡3 (8)` in [19, 6000) |
| §7 four-letter miss | **correct**; the adverse four letters also violate conservation |
| §7 arithmetic supply (rel. Dirichlet) | **correct**, and its quantifiers are stated properly (a congruence family per s, not all p, no averaging). Instantiated once at s=43 |
| §8 rows and sharpness | **replayed independently**; all quoted facts hold |
| §0 / triage NULL, STATUS delta none | appropriate |

No ES proof or disproof is claimed or implied. **Scoped acceptance is warranted** for §§6–7 as PROVED (elementary, plus
Dirichlet for the supply) and for §8 as EVIDENCE, once W1 is fixed.

## 1. Conservation B (§6)

* `X=(ps+1)/4` is an integer, and `p∤X`. If `r|X` then `ps≡−1 (r)`. Since `p≡1 (4)` and `s≡3 (4)`, quadratic
  reciprocity gives `(r/p)(r/s)(−1/r)=(−1/r)`, so `(r/p)=(r/s)`. When `r=2`, `8|ps+1` forces `s≡7 (8)`, and then
  `(2/s)=(2/p)=1` ✓. Since `(X/s)=(4^{−1}/s)=1`, m is even ✓.
* Type I: `bt|X`, `b+t≡0 (s)`, `d=(b+t)/s`, `e=X/(bt)` give `1/(ebd)+1/(etd)=s/X`, and adding `1/(pX)` gives `4/p` ✓.
* Extraction 1: if `∏_S a∈D` with `|S|` odd, say `=u/v` with `uv|P`, then `b=v∏_S N_i`, `t=u` satisfies `b≡−t` and
  `bt|X` ✓. Extraction 2: cancelling common indices keeps opposite parities, and the remaining products give ratio −1 ✓
  (`b=1` is allowed).
* Counting: if both extractions fail, each odd product o lies in T, and so does its odd complement `w/o`. Hence
  `O_m⊆B` ✓. In the growth step, if neither E nor O grows then `aO=E` and `aE=O`, so E is `a²`-invariant. Because h
  is odd, E is then a-invariant, which forces `E=O` and contradicts disjointness ✓. This gives
  `|E_{m−1}|+|O_{m−1}|≥m`, then `|O_m|≥m/2`, so `|B|≥m/2` ✓.
* **Abstract replay.** For s ∈ {7, 11, 19, 23, 31, 43}, I took 60 random seeds each and m ∈ {2, 4, 6}. I enumerated
  all letter tuples `a∈H^m` with `∏a=w`, exhaustively when there were at most 20000 and by sampling 20000 otherwise.
  I checked the note's *own* two extractions separately from a general signed-hit search.
  * Over 1.68M tuples with `m>2|B|`, the extractions never failed.
  * General misses occur only when `m≤2|B|` (e.g. 2564 at s=19), which is consistent with the strict inequality being
    needed.
* **W1 (required, wording).** The note proves that m is always even, including after pairing. So "with |B|=1 …
  **three** negative prime occurrences suffice" really means four, and "with B=∅ **one** suffices" really means two.
  §8 ("wins at m≥4") and the §7 supply ("three more" negatives, parity forcing a fourth) are consistent with this. Fix:
  state the threshold as `m≥2|B|+2`.
* Pairing: putting a pair of negatives into P as an indivisible letter of class `ab∈H` keeps `uv|P` integral, and the
  proof only uses the product of the remaining letters ✓.

## 2. §7 construction and supply (quantifiers)

* `ord_s(4)` is odd and at least 3 when s≥19, so `g≤h/3`. The generator z with `z^u=4` exists because `(u,h)=g`
  (h is odd) ✓. Choosing `c∈{2j−1,2j}` with `b≡j (2)` gives `|b|≤j` ✓.
* The digits grow without gaps (`d≤2r+1`). The signed total is `a(2R−j)=b`, the final radius is j, and the
  closing letter `j−R≤R` ✓.
* `T` has exponents `[j+1,3j]`, and `|T∩(T−c)|=2j−c` ✓.
* Optimality: `|B|≥2|T|−h` gives `|D|≥2j`. Since D is symmetric of odd size, `|D|≥2j+1`, and that needs at least
  `log₃(2j+1)` letters ✓.
* I reimplemented the construction from the prose, without the author's `build`, for all 196 primes `s≡3 (8)` in
  [19, 6000). Each case passed:
  * `|D|=2j+1`, `|B|=2j−c≤1`;
  * the seed has at most `⌈log₃(2j+1)⌉+1` letters, all in H;
  * four copies of `−z^{2j}` give no signed hit, and their product is not w.
* Supply: the quantifier is "for each s and L, infinitely many p in an explicit CRT progression" (Dirichlet). It is
  not every p, there is no averaging, and the note says so ✓. In a concrete instance at s=43 (seed classes 14, 24, 9,
  `|B|=0`, three negative primes), the prime `p=392475356532841` (1 mod 840) has m=4, and an exhaustive search finds
  50 hits with exact fractions.

## 3. §8 replay (independent sympy factorisation; every `bt|X` with `b+t≡0 (19)`)

* `s=19, P=23²`: D={1,4,5,6,16}, T={7,9,11,17}, w=11, B={7} ✓ (hand and script). Four copies of −9 miss, and
  `9⁴≡6≠w` ✓.
* `p=31486449409` (289 mod 840): `X=23²·31²·67·4391`, m=4. All 10 coprime hits use exactly 3 negative occurrences
  and a factor 23 ✓. The split (2077, 2322839) is present ✓.
* `p=18080329` (169 mod 840): `X=23²·31·5237`, m=2. The exhaustive search over all divisor pairs finds **0** hits ✓,
  so the strict inequality is sharp at this seed.
* `p=2761152²+25` is prime and 169 mod 840, with `X=13²·23²·89·1931·2357` and m=4, and has hits ✓.
* `p=25979661214249`: `X=13²·31⁴·67·11801`. All 8 occurrences are nonresidues mod 19 ✓, `|B|=7` without a seed ✓,
  and `13·31≡4` ✓. The quoted split has `gcd(b,t)=31` but `bt|X` (31⁴), and the exact-fraction triple is valid ✓.
* F1: when `p=n²` every r has `(r/s)=1`, so m=0 ✓. F2: at s=19 and `p≡1 (8)`, X is odd, so pX is odd and the triple
  cannot be halved ✓. The m²+1 remark holds: 5 is a nonresidue mod 23.
* Author scripts at 379f07311 (`z88_extract.py`, and `z88_extract_strip.py` via `-m`): all asserts pass, and the
  output matches the note and R1.

## 4. Optional

* Update the §0 Review field to cite R1b.
* The Type I divisor criterion `bt|(ps+1)/4`, `s|b+t` is classical; only the conservation count is new here, and the
  note claims no priority.
* The odd-order growth step is Cauchy–Davenport-like, and could be called that.

## 5. Not checked

* The comparisons with `CARRY` §5, `BUDGET_MULTI` §2 and `ES_JUGULAR` §2, and the "single-letter test fails"
  assertion as a separate statement.
* The "Gap (B1–6)" assessment paragraph, which is opinion.
* Whether W1's misleading counts are copied into any master file. I found none, since the commit touches no masters.
