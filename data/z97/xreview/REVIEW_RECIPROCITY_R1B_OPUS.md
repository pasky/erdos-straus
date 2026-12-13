# Cross-lab hostile supplement (Opus) of z97 RECIPROCITY R1b

* **Range reviewed:** `9d89beb1d..7188c366b`. This consists of `aee6f8ce9` (fixes made after the first Opus review) and
  `7188c366b` (new §§6–8 and the `four_reserves()` check). Read with `git show`.
* **Earlier review:** `data/z97/xreview/REVIEW_RECIPROCITY_OPUS.md` (commit `a4d9f0d26`).
* **Reviewer:** Claude Opus (other lab than the author).
* **Replays:**
  * the committed script at `7188c366b`, which runs in 0.7 s with all asserts passing;
  * new independent sympy checks of my own (no z97 code reused), each under 8 s, with `ulimit -v 3e6`.

There is no ES claim, and nothing here is CLAIMED.

## 0. Verdict

| item | verdict |
|---|---|
| Earlier R1 (the (p/t)=−1 signing restriction is self-imposed; the t=3 levels at 2377 and 3361) | **Fixed** in §1, §3 and §5. |
| Earlier R2 (GRH named in the §0 label) | **Fixed.** |
| Earlier R3 (F1 stated for every D and every t) | **Fixed.** The proof sketch given is correct. |
| Earlier O1–O3 (`c ≥ d_min`; 3361 is the circular case; §4 is numerator-blind) | **Applied.** |
| §5 relabelled CERTIFIED ("independently replayed by Opus") | **Now fully justified.** This supplement replays the remaining columns independently: R₈ psd is 12/12, and the odd and turn columns give 14/13, 37/34 and 247/218. Earlier only the psd and pair columns had been replayed independently. |
| §6 full-order supply theorem (rel. Lean-checked Dirichlet GRH, unrefereed, and the lower linear sieve) | **Correct.** Every arithmetic step was checked; no gap was found. Effective thresholds are astronomical (O1). |
| §7 large-band miss theorem (the `√p` and `p^{3/4}` bands) | **Correct.** The quantifiers are as stated. The §0 summary overstates its scope (fix S1). |
| §7 multivariable remark | **Correct** (orthogonality). |
| §8 folding lemma | **Correct.** Proof checked; 3000 random replays, 0 violations. |
| §8 example (`p=1776294679009`, `t=227`) | **Correct.** Exact replay. |
| Triage NULL, STATUS delta none | **Agreed.** Promotion is warranted at most as a FRONTIER §6 one-liner. |

## 1. Earlier fixes (aee6f8ce9)

* **§1** now says the signing restriction is self-imposed and that §2 also works at unsigned levels.
* **§3** now reads "misses 2377 among signed prime levels; t=3 succeeds (`X=595, D=5`)". The 3361/t=39 example is
  flagged as the circular `D=u, r=v` case, and the unsigned t=3 hit (`X=841, D=29`) is noted. The O1 inequality `c ≥ d_min`
  is stated.
* **§5:**
  * F1 is restated for every t and every D, with the reciprocity proof. This matches my earlier 652k-case replay.
  * F2 now says that §4 alone is numerator-blind.
* The remaining wording ("3361 has no signed-prime hit through 999"; the 1201 first falsifier) is accurate in context.

## 2. §6: supply theorem

**Elementary exit.** For `s ∈ {11,19}` with `s | p+1`:

    pc + p + 1 = c(p+s),   so   1/X + 1/(cX) + 1/(pcX) = (p+s)/(pX) = 4/p.

Here X is an integer because s ≡ 3 (4). ✓

**Class conditions.** The congruences `t ≡ −p (4R)` and `t ≡ 3 (8)` define a single class mod 8R.
* The 𝔐 classes are all ≡ 1 (8), so p+t ≡ 4 (8): X is odd and R | X.
* Since m = (t−1)/2 and t ≡ −p:
  * 3 ∤ m because p ≡ 1 (3);
  * 7 ∤ m because p is a square mod 7;
  * 11 ∤ m and 19 ∤ m exactly when the elementary exit does not apply.
* Symbols:
  * `(q/t) = −(t/q) = (−t/q) = (p/q) = +1` for q = 3, 7;
  * `(D/t) = (X/t)(R/t) = (p/t) = −1`.
* Replayed on 1200 levels (60 random primes in 𝔐 of size 10⁸–10¹⁰, outside the exit, b=1): 0 failures.

**Sieve.**
* The density of `d | m` is `1/φ(d)` for d coprime to 8R.
* The χ_p twists are nonprincipal since p ∤ 8Rd. The GRH error per d is `O(√T log² p)`.
* Summed to level `T^.45`, the error is `T^{.95} log² p`. At `T=(log p)^64`, `log² p = T^{1/32}`, so this is `T^{.98125}`,
  against a main term of `T^{.99}/log²T`. ✓
* The sieving limit `s = .45/.22 > 2` puts the lower linear sieve in its positive range. Mertens gives `V(z) ≍ 1/log T`. ✓

**Joint generation.**
* Every surviving m has all prime factors above `T^.22`. Hence:
  * a proper subgroup has size at most `T^.78`;
  * m has at most 4 distinct prime factors (5·0.22 > 1).
* Pigeonhole on `[0,L]^4` with `L = ⌈T^{.195}⌉` produces nonzero vectors e. The integers `∏r_i^{e_i^+} ∓ ∏r_i^{e_i^-}` are
  nonzero because 3, 7, 11², 19² are multiplicatively independent, and have log `O(L)`.
* So the lost levels number `O(L⁵/log T) = O(T^{.975}/log T)`, which is `o(T^{.99}/log²T)`. ✓

**Single generator.** For each prime ℓ | m, the vectors w ∈ [0,4]⁴ whose `∏ r_i^{w_i}` lies in `G^ℓ` form at most 1/5 of
the box (ℓ > 5, nonzero linear form). With at most 4 primes, at most 4/5 is lost. ✓
* Replay: 893 levels with joint generation and at most 4 prime factors, all >5: a generator was found in [0,4]⁴ every time.
* `D r^{⌊b/4⌋} | X` because `4⌊b/4⌋ ≤ b`. ✓

**Numerator 8.** X is odd, so the F2 claim (no reuse at numerator 8) holds.

## 3. §7: large-band miss theorem

I checked the three algebraic eliminations:
* `t | b′p + 4ahu²`: multiply (7.1) by 4hu and use `4huv = p+t`. The h,v analogue `t | ap + 4b′hv²` holds by symmetry.
* `4hc′uv = c′p + au + b′v`, hence `v | c′p + au`.
* `(4hc′u−b′)(4hc′v−a) = 4h c′² p + ab′`, verified symbolically with sympy. Both factors are positive by the previous
  identity.

Counting:
* **`√p` band:** `M ≤ R^{48} ≤ T^{.48}` and `huc′ ≪ MX/t ≪ T^{1.48}`. The two smallest variables have product at most
  `T^{.987}`, giving `T^{.9867+o(1)}` exceptional levels against a supply of `≫ T^{.99}/log²T`. ✓
* **`p^{3/4}` band:** two of h, u, v have product at most `p^{2/3}`. The w-box contributes `p^{4·.014}` and the prime
  divisors above T contribute `O(E/log p) = p^{.014}`. The total is `p^{.7367+o(1)} < p^{.7425}`. ✓

**Corollary for c.** Assume `H_0 > 0`, which holds for a generator. §3 then gives `N_i > 0` with `|i| ≤ c`, i.e. (7.1)
with vector `i·w` and `‖i·w‖∞ ≤ 4c`. So `c > 12b`, respectively `c > E/4`, at the non-exceptional levels. ✓

**Multivariable remark.** Averaging `∏ψ([r_i])^{k_i}·P_ψ` over all characters counts only pairs whose projection lies
in the box. That count is exactly 0 at the non-exceptional levels. ✓

The counting covers every D | X, w = 0 included. At almost all supplied levels in these two bands there is therefore no
Type II solution *at that level* at all. That is a cleaner reading of the same result (O2).

## 4. §8: folding lemma and example

**Proof check.** Folding a to d = m/2−a multiplies each factor at `x=j/m` by `(−1)^{ej}`. These signs cancel when the
folded e sum to an even number. The resulting product is an entire exponential sum in x, so a sign change between
samples forces an odd-multiplicity zero in the open interval between them. For d > 0 the interior zeros of
`sin(2π(e+1)dx)/sin(2πdx)` on `(0,1/2)` number `⌈(e+1)d⌉ − ⌈d⌉ = ⌊ed⌋`, for both integral and half-integral d (checked by
cases), and they are simple. ✓

**Replay.** 3000 random cases (prime t ≡ 3 (4) below 700, r a positive generator, D a random product of 1–4 prime powers
with exponents up to 4, negative mod t). The exact c was compared with the minimum of `Σ⌊ed⌋` over parity-admissible folds:
0 violations, with the bound tight in 366 cases.

**Example (independent replay).**

| check | result |
|---|---|
| p, t prime; `p ≡ 529 (840)`; t ≡ 3 (8) | ✓ |
| `p+1` mod 11 and mod 19 | 5 and 2, so the elementary exit does not apply |
| `X = A·D`, `D = 17·28477` | ✓ |
| `(p/t) = (D/t) = −1`; all four bases positive | ✓ |
| `ord_t A = 113 = m` | ✓ |
| logs mod sign | 55 and 56 |
| exact `N = {±1, ±2}` | gives c = 1 |
| folds | 3/2 and 1/2, so the bound is 1 |
| `17A + 28477 = 68822·227` | ✓ |
| `[-1,1]^4` box | only `±(1,1,1,1)` work |
| exact ES identity | ✓ |

The postselection caveat and "b=1, not the asymptotic band" are stated in the note.

## 5. Required fixes

**S1 (required, scope in §0).** The R1b Result line says "at almost all these levels even the enlarged correction box
misses for every signed subbudget". §7 proves this only in the two power-scale bands `T=√p` and `T=p^{3/4}`, with box radii
48b and `⌊p^.014⌋`. In the band `T=(log p)^64`, §8 itself says §7 gives no control. The §0 line should name the bands and
the radii, and read "all but `o(T/(R log²T))` of the supplied levels".

No mathematical error was found.

## 6. Optional changes

* **O1.** State the effective thresholds:
  * `b ≥ 1` needs `log T ≥ 100 log A ≈ 1372`, i.e. `T ≳ 10^{596}`;
  * the `(log p)^64` band therefore needs `log p ≳ e^{21.4}`.

  The §6–7 statements are purely asymptotic, and no finite replay can touch them; the §8 example has `t = 227 ≪ A`.
* **O2.** Say explicitly that §7 includes w = 0. At almost all power-band levels there is then no Type II solution at that
  level at all, which is the heuristically expected sparsity.
* **O3.** §7's exceptional counts are elementary, but "o(supply)" inherits the GRH supply count. The "expected polylog
  number of winners" sentence is heuristic and should be labelled an Assessment.
* **O4.** One possible FRONTIER §6 line: "Relative-trace sign variation with GRH-supplied full-order reserves (z97
  RECIPROCITY §§6–7): at almost all supplied levels in the √p and p^{3/4} bands, every box correction (7.1) misses,
  so c > 12b; the `(log p)^64` band is uncontrolled; ends at level selection (B2)."

## 7. Not checked

* The explicit dependence on the conductor in the GRH prime number theorem, beyond its order.
* The constants in the lower linear sieve.
* Lean (none exists).
* Literature priority.
* Any finite instance of §6–7, which is impossible at feasible sizes (O1).
