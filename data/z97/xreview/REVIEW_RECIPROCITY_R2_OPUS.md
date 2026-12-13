# Cross-lab hostile supplement (Opus) of z97 RECIPROCITY R2a

* **Range reviewed:** `e5c8e3fe3..26aca4d97`. This consists of:
  * `cbf97cd6e`, the fixes from the R1c review;
  * `26aca4d97`, the new §§12–13 and `scripts/z97_reciprocity_width.py`.

  Read with `git show` and `git diff`.
* **Earlier reviews:**
  * `REVIEW_RECIPROCITY_OPUS.md` (`a4d9f0d26`);
  * `REVIEW_RECIPROCITY_R1B_OPUS.md` (`933c55bf8`);
  * `REVIEW_RECIPROCITY_R1C_OPUS.md` (`91b0e3157`).
* **Reviewer:** Claude Opus (other lab than the author).
* **Replays:**
  * the committed width script, which runs in 0.6 s with all asserts passing and output as described;
  * my own exact `Fraction`/sympy checks, under 3 s each, with `ulimit -v 3e6`.

There is no ES claim, and nothing here is CLAIMED.

## 0. Verdict

| item | verdict |
|---|---|
| R1c O1 (label for §11: Assessment, plus CERTIFIED for the 409 check) | **Applied.** |
| R1c O2 (GRH margin `T^{−.00125}` noted in §9) | **Applied.** |
| R1c O3 (pointer from §8 "Decision" to §§9–10) | **Applied.** |
| §12 construction (endpoint identity, unit-fraction conditions, `g=4hu²−d−e`, `h \| de ⇒ h \| UV`, least-nondivisor sufficiency, common-content obstruction `g ≤ 2`) | **Correct.** |
| §13 width theorem, case p \| z (`g ≥ √(hu/8)`, all h including p \| h) | **Correct.** Proof checked line by line; replay found 0 violations. |
| §13 width theorem, case p ∤ z with `h ≤ u/4` (`g ≥ u/(4h)`) | **Correct.** Proof checked; replay found 0 violations. p \| h cannot occur here, since `h ≤ u/4 < p`. |
| Corollary (`p ∤ z`, `h ≫ p/log p`) | **Correct.** |
| Least-grid and lcm logic (`h₀`, refinement scaling, `log h = O(log p)`) | **Correct.** |
| Type I middle orientation | **Correct,** with one implicit step that should be written out (fix M1). |
| `u²/(N,u²) \| g` | **Correct.** Replayed on 148 486 gaps with p ∤ z. |
| Examples (20521 at h=2; 48409 missing at h=1, 2, 4 and paid at h=5; 21529 at h=4) | **Exact,** by an independent engine. All are **Type I with p in the last slot** (p \| z), so they are not automatic intervals. |
| Scope and labels (§0 R2a "PROVED (elementary, §13); EVIDENCE"; screen paragraph) | **Accurate.** |
| Triage NULL, STATUS delta none | **Agreed.** |

**Required:** only M1, a one-line expository gap. No mathematical error was found.

## 1. Earlier changes (cbf97cd6e)

* The §0 R1c label now ends "Assessment (§11 pivot); CERTIFIED (§11 check at 409)" ✓.
* §9 states the margin "`T^{−.00125}` in the relative error, asymptotic only" ✓.
* The §8 "Decision" paragraph ends with the pointer to §§9–10 ✓.
* The Review line is updated ✓.

## 2. §12: the rational positive-difference test

**Endpoint identity.** `1/u − 1/(pu) = (p−1)/(pu) = 4/p` ✓, checked with sympy.

**Unit-fraction conditions.** With `A = U/h`:
* `1/u − h/U = 1/x` ⟺ `x = u + hu²/d`, where `d = U − hu` and `d | hu²` ✓.
* Symmetrically, `z = hv²/e − v` with `e | hv²` ✓.
* `h/U − h/V = hg/(UV)`, so `y = UV/(hg)` ✓.
* `g = h(v−u) − d − e = 4hu² − d − e`, because `v − u = (p−1)u = 4u²` ✓.

**Grid divisibility.** If `h | de`, then `UV ≡ −de ≡ 0 (h)` ✓. `g < L(N)` implies `g | N` ✓.

**Common content.** `C | g`. If `g < L(C²/h)` and `g > 1`, then `g−1 | C²`. Since `gcd(g−1, C) = 1`, this forces `g = 2` ✓.

## 3. §13: width theorem

**Case p | z.**
* `z + v = hp²u²/e ≡ 0 (p)`, so `e | hpu²`.
* `e ≥ 3hu² − g` because `d ≤ hu²`. If p ∤ e, then e divides the p-free part of `hpu²`, hence `e ≤ hu²`, which is a
  contradiction. This holds also when p | h. So `e = pm` with `m | hu²`.
* `hu/2 < m < hu`: the lower bound reduces to `hu² > hu`, i.e. u > 1, and the upper bound follows from `pm < 4hu²`.
* Put `k = hu − m`, so k ≡ hu (m). Then `m | k²` and `m | ku`, hence `k ≥ √m` and `k > h/2`.
* `d = 4hu² − p(hu−k) − g = pk − hu − g`. Since `(3u+1)k > 1.5hu > hu + g`, we get `d > ku`.
* `gcd(d,m)` divides `4hu²`, d and pm, hence g. Since `lcm(d,m) | hu²`, `g ≥ dm/(hu²) > k/2 > √(hu/8)`. Contradiction ✓.

**Case p ∤ z.**
* `v_p(e) = v_p(hp²u²)`, so `e = p²m` with `m | hu²` ✓.
* `g > 0` forces `p²m < 4hu²`, so `m < h/4`, and `H = h − 4m ≥ 1`.
* `4Hu² − d = m(p² − 16u²) + g = (8u+1)m + g < u²`, using `m < u/16` from `h ≤ u/4` ✓. Then `d > 3u²` and `j = hu²/d < h/3`.
* The identity `(4Hj−h)u² = j((8u+1)m+g)` gives `u | j(m+g)`. With `i = j(m+g)/u` we have `0 < i < j`, because
  `m + g < u/16 + u/4`.
* Rearranging gives `(8i − 4Hj + h)u = 8jg − i`, and every step checks.
* `0 < 8jg − i`, because `8gu > m + g` when g ≥ 1. Also `8jg − i < 8(h/3)·u/(4h) = 2u/3 < u`. Contradiction ✓.

**p | h.** Case 1 handles it explicitly, as above. Case 2 can never have p | h, because `h ≤ u/4 < p`.

**Exhaustive replay** over all `d | hu²` and `e | hv²` with g > 0:

| range | gaps | violations | min `g/√(hu/8)` | min `4gh/u` |
|---|---|---|---|---|
| p ≡ 1 (4), 17 ≤ p < 140, h ∈ {1..12, p, 2p, 3p} | 149 225 | 0 | 5.06 | 499 |
| case-2 stress: 80 < p < 1500, 5 ≤ h ≤ min(30, u/4), plus h = p | 390 790 (case 2) | 0 | – | 499 |

So both bounds hold with ample room, and case 2 is very loose.

## 4. Corollary, least grid and orientation

**Corollary.**
* Let `L(N)` be the least positive non-divisor of N. Then `lcm(1, …, L−1) | N`, so `L ≪ log N`. Also `UV/h < hv²`. Hence
  an automatic interval needs `g ≪ log(ph)`.
* Case 1 gives `√(hu/8) ≫ log(ph)` uniformly in h ≥ 1, which is impossible for large p.
* Case 2 forces `h ≫ u/log p`.
* For `h > u/4` the bound `h ≫ p/log p` holds trivially ✓.

**Least grid.**
* `A = u + u²/k` and `B = v − v²/l`, with `k = x − u` and `l = z + v`. Hence `h₀ = lcm(k/(k,u²), l/(l,v²))`.
* The bounds `x₁ ≤ 3p/4`, `x₂ ≤ 2p·x₁`, `x₃ ≤ p·x₁x₂` give `h₀ ≤ p^{O(1)}` ✓.
* Refining to `h = m·h₀` scales g by m, so `m ≪ log(ph)` ✓.
* Replayed on 3386 paid triples (p < 260, h ≤ 40): in every case h₀ | h and `g = (h/h₀)·g₀`.

**Orientation.**
* p ∤ z forces `v_p(e) ≥ v_p(h) + 2`, hence p | V.
* p | x forces p | U, because `U = hux/k` and `k ≡ −u` is prime to p.
* Replay over all gaps in that range: 0 counterexamples to either implication.
* **M1 (required, minor):** the conclusion "only Type I with the p-slot in the middle" needs the step **p ∤ g**. Since
  `g = O(log p) < p` for large p, p cannot divide both U and V, so p ∤ x. Then p ∤ x and p ∤ z force p | y alone. The
  note leaves this step implicit. Add one sentence.

**Divisibility.**
* With p ∤ l, `(l, v²) = (l, u²)`, so `h₀ = N/(N,u²)` for `N = lcm(k,l)`. This checks prime by prime.
* `B − A = u²(4xz − p(x+z))/(kl)` and `4xz − p(x+z) = (4k−1)l − p²k`, both confirmed with sympy.
* Hence `g₀ = u²Q′/(N,u²)` with Q′ an integer.
* Replay over all 148 486 gaps with p ∤ z (17 ≤ p < 200, h ∈ 5..60 ∪ {p, 2p}): `u²/(N,u²) | g` in every case, 0 failures.

The one paid gap with p ∤ z in that range is `4/17 = 1/5 + 1/510 + 1/30` (h = 49, g = 40, `u²/(N,u²) = 8`). It is Type I
with p in the middle, as predicted. Here g is not small, so this is not an automatic interval.

## 5. Examples (independent engine)

The engine enumerates all `d | hu²` and `e | hv²` with g > 0, and tests whether `h/U − h/V` is a unit fraction directly,
with `Fraction`. It recovers:

| p | grids that miss | paid grid | triple | g | p divides |
|---|---|---|---|---|---|
| 20521 | h=1 | h=2 (unique) | `(5133, 9585022, 10001401854)` | 190 797 525 | z only |
| 48409 | h=1, 2, 4 | h=5 (unique) | `(12104, 84013864, 22848467092)` | 2 489 792 868 | z only |
| 21529 | – | h=4 (two triples) | including the script's `(5394, 2471351, 11008079106)` | – | z only |

* All the triples are exact.
* All are Type I with p in the **last** slot, i.e. case 1, which can never be an automatic interval at large p.
* Their gaps are about 10⁸–10⁹. The note says correctly that these are "exact payments, not small-gap certificates".
* Across p < 260 and h ≤ 40, the paid orientations were 3090 Type I (p | z) and 296 Type II (p | y, z).

## 6. Scope and labels

* **§0 R2a result line:** "would require last denominator prime to p and grid index h ≫ p/log p". This matches the
  Corollary.
* **Optional O1:** add "and p in the middle slot (Type I)" to the §0 line.
* **Labels:** "PROVED (elementary, §13); EVIDENCE (finite tests)" is appropriate. The width-script outputs are exact
  enumerations, so CERTIFIED would also be defensible.
* **Screen paragraph:**
  * the numerator-8 remark is correct: `(p−1)/8` is not an integer for 11 and 131;
  * the statements that the construction is not square-sensitive and has no supply argument are honest.
* **Not re-audited:** the cited notes for retiring the Gaussian route (GEOM_LATTICE §8, EXTRACT, JOINT, STANDARD,
  INTERIOR).

## 7. Not checked

* The T1 "strict hits impossible at odd squares" remark (referenced from FRONTIER, not re-derived).
* The cited notes retiring the Gaussian route.
* Literature priority.
* Lean.
