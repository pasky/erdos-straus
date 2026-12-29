# Hostile cross-lab review D: z131 PRIMITIVE at `02f332b17` (Opus)

Object: `notes/z131/PRIMITIVE.md` at `02f332b17`. `git diff a6531d9fb..02f332b17` touches only this note: it adds §§2–6
and the Limit paragraph and changes §0 and F1. There are no scripts or data. The dependencies I read were WIDE §§1–6 at
`643c46606`, CHARGE §3 at `a0563abc2`, DENSE §2 at `265005188`, MICRO §0 at `3a11f0c74`, the earlier PRIMITIVE review
`REVIEW_PRIMITIVE_OPUS.md` (`7d09e082b`, on §1), and the verdict and coverage sections of the three WIDE §§1–3 reviews
(`5bae7f871`, `9792658f3`, `e3818e5a8`).
Reviewer: Claude Opus. The author lab is GPT/Astra. Scratch work was done in `mktemp -d` under `ulimit -v 2 GB`, one process
at a time, and was not committed.

**Verdict: ACCEPT-WITH-FIXES.** Triage **NULL** is agreed, and so is **STATUS delta: none**. I found no CLAIMED proof of
ES and no major flaw. Every deduction in §§2–6 that I checked by hand holds. Every explicit scale inequality holds, with the
large constant giving room to spare. The scope "not polylogarithmic" is stated honestly, and the Limit paragraph is
correct. The remaining dependence is the one already in the label: WIDE §§2–3 (Hughes as adapted) carried over to
`l=log X ≪ log p`. §3 audits this carryover parameter by parameter, but nobody has independently re-run it.

## 1. What was checked line by line (by hand)

* **§2 scales.** Here `w ≥ 10²⁰√Z log Z`, so `log U = 10⁻¹⁰w² ≥ 10³⁰ Z(log Z)²`. The bound
  `log B ≤ 4·10¹⁰ Z(log Z)²` then gives `B < U` with a margin of more than 10¹⁹. Also `S=T² ≤ U`, `K=⌊.001w⌋ ≥ 10⁵ log Z`
  and `w₁=e^{.05w}/2 ≥ Z(log Z)³`. From `w<Z` we get `m₀ ≥ e^{−2K} ≥ T^{−.002}`. The arithmetic for `log D`, `log E`,
  `log R₀` and `log Q₀` was rechecked: `2.2·10⁵`, `4.2·10³`, `4.5·10⁵` and `3.07·10¹⁰` (in the units used there) are all
  upper bounds. The "beats `exp((log p)^ε)`, not polylog" claim is correct, since `exp(C√Z log Z) = o(e^{εZ})` while
  `w² = o(Z)` at `X=T^{1000}`.
* **§3 (WIDE at the new K and U).** `16^K = l^{.00277}`. `K log(J+1) = 5·10⁻⁵w²`, against `4000 log U = 4·10⁻⁷w²`. Note
  that this is now a **fixed ratio** (5·10⁵), not a ratio tending to infinity as in WIDE. That is enough, because only a
  fixed U-power saving is needed. `B_*^K` and the `(J+1)^K` omissions are `exp(O(w²)) = f^{o(1)}`. The path mass satisfies
  `R K J l^{.07} = l^{.42}w = o(l)` and `R log U = o(l)`. The Hölder exponent satisfies `K(J+1)w/R → 0`. The bound
  `log d₀ ≤ l^{.103+o(1)}` holds.
  * The conductor enters only through the GRH prime-sum logs, `T^{O(1)}`, and these lose against `log f ≍ l^{.05} ≫ Z`.
  * The truncation order `w³` is needed, because `w^{3/2}` no longer saves `U^{−20}`. The tail `exp(w³ log(9e/w²))` and
    the term-count logs `w³ l^{.053}` are `o(l)`. This is valid only because `F=1`: there is no `P₀` test.
  * The Q-prime and β roughness and the `x^{1/6}` lengths still hold, since `.0133 l ≫ Z`.
  * The Chebyshev count is `≥ |𝒮|m₀/24 ≥ T^{1.9}`. The exception is `≪ |ℬ|/(|𝒮|m₀) ≤ |ℬ|T^{−1.99}`.
* **§4.**
  * E: the `.51` per draw holds, since the GRH error is `Z^{−18+o(1)}` relative. The small-f mass is `≤ T^{−67}`. The
    large-f range gives `O(2^{−100Z})` per dyad by periods mod `4E < F`.
  * Q₀ is GRH-free: for r with `(2/r) = −1`, exactly one `g₀` works.
  * (7) was derived from scratch:
    * k₁ is integral, because `4H²b²/g₀ ≡ (H/g₀)(−4pg₀) ≡ −p (mod m)`.
    * `m x₁ = H(p+(H/g₀)b²)` and `(b,V)=1`, so the credit is H and the debt b.
    * `(H,x₀)=1` follows via `r | p(t+1)/4`. This includes `r=2`, since x₀ is odd for `t≡3 (8)`, and `r=t`.
    * `k₀, k₁ ≡ 3 (mod 4)` since `p≡1 (8)`.
  * The cosine mean: `E cos² < 1/2` over units. The primes dividing j number `≤ 7·10⁵Z = o(J₀)`. The mean discrepancy is
    `≈ exp(−2·10⁷Z log Z)`, against the required `1/(64R₀) = exp(−4.5·10⁵ Z log Z)`.
  * The incidence and multiplicity count: `|Ω|/l` divided by `T/l` gives `|Ω|/T`.
* **§5.**
  * `(n,B)=1`.
  * The column signs: `(e/n) = (n/e)(−1)^{(e−1)/2} = 1` from `n≡−1 (mod e)`.
  * The target parity: `(−p/n) = −(n|p) = 1`.
  * The rank argument: `v≠0` since `n≡3 (4)`. An extra annihilator t gives `f = min(t, n/t)`, which is odd, nonsquare,
    `≤ √n`, and has `(r/f)=1` by multiplicativity.
  * The `2/f` class bound needs `B√(8XT²) < X`. The `T²·T^{−10}` union is fine.
  * The CRT digit model: within a class mod B, b mod `P²` is uniform. `r_i > S, B` makes `n/r_i mod r_i` independent
    uniform units given `r_i∥n`. z_i is fixed by `(g, r_i)`, so the bad event depends on b mod `P²` only.
  * Rounding is `X^{o(1)}B/X`. `Σ1/P = ∏V_i < 1`. The union bound is
    `T^{−300}·T²·T^{70}·T·T = T^{−226}`.
  * This discharges, at this use, the digit-equidistribution gap R1 raised by the earlier review.
  * `MnT^{−8} ≤ 8XT^{−5} < Y/T`.
* **§6.**
  * Rankin gives `exp(−V/10)`. The `ω(Q) ≤ t` tail is `≈ exp(−10¹⁴ Z log²Z)`. Both are counted over all `n ≤ 8XT²` per s
    (b ↦ n is injective at fixed s), and both beat `T⁵ B`.
  * `#Q ≤ (O(VT/l)·2V)^t`.
  * `Σ N_G² ≪ X l^{O(1)}`: the `(2j+1)` pairs and `ρ(r^j) ≤ 2` at `r ∤ 2pG` give `∏(1+6/r)`.
  * Cauchy gives (4).
* **Locks.** At all three levels CHARGE §3 (2) holds with left sides `≤ p^{.7+o(1)}`, using the squarefree reductions
  `(1,H)`, `(g₀,(H/g₀)b)` and `(g, adc)`.

## 2. Replay

The script `chain.py` (sympy, under uv) runs the full chain (7) followed by §1's third lift. The toy parameters are
`p ∈ (10²⁴,10²⁵)` in the hard classes, `D=3`, `E=5·7`, `R₀=D²E`, Q₀ a product of two split primes, t a split prime
`≡3 (8)`, and q, b, s, g, a, c searched. It asserts every identity, gcd and congruence in §4 (7) and in "Use". It then
brute-forces the **unrestricted** minimum debt at each level, over all `G|x`, `d|x/G`, `A∈{1,p}` and h. There were
7 cases, including `g₀=2` and `a=3` (with `g ∈ {1,5,7}`). The minima were exactly `H`, `b` and `c` in **7/7** cases, and no
assertion failed.

## 3. Required fixes

1. **§0 Review/Label.** Write "cross-review owed" until the gate is met. Say that §3 transfers WIDE §2 from `l ≍ L` to
   `l = o(L)`.
2. **§3, first bullet.** State that the dirty-part comparison is now a fixed ratio, not WIDE's "ratio → ∞", and that
   this is enough because only a fixed U-power is needed. Add one sentence asserting that **no** step of WIDE §§2–3 or
   Hughes §§4–8 uses `l ≍ L` except the GRH log factors, or else list the steps that do. Right now this is implicit.
3. **§1, carried over.** The earlier review's R2, R3 and R5 are still unapplied:
   * restate the Lemma hypotheses in "Use";
   * note `b<n`, so that `I⊂[0,2]`;
   * give the credit of every minimizer (a multiple of `F/a`).

   Also note that §5 now supplies the digit model that R1 asked for.
4. **§3, last bullet.** Make the count `≥ |𝒮|m₀/24` explicit (`W≤6`, signed and unsigned combined).
5. **§6.** State the injectivity of b ↦ n at fixed s, which the "charging T² choices of s" relies on.
6. **Notation, minor.** Fix these clashes:
   * V: §6 size parameter vs. §1/§4 cofactors;
   * t: §6 count vs. §4 prime vs. §1 circle variable;
   * Y: `X/T` vs. WIDE's band scale;
   * Z: `log T` vs. WIDE's roughness;
   * U and `U_i`;
   * T vs. CHARGE's type.

## 4. Coverage

* **Checked:** everything listed in §1, by hand, and the toy replay in §2.
* **Not checked:**
  * the internal correctness of WIDE §2 and of Hughes §§4–8 (taken from the three WIDE reviews and the CORREL audits; I
    checked only the parameter substitutions);
  * GRH and Lean provenance;
  * DENSE's t reciprocal-sum lower bound;
  * HARMONIC §3 beyond the Rankin step re-derived here;
  * MICRO §2's (M) and the comparison with it;
  * priority.

  No asymptotic-scale computation is possible. The "stopped early" item below adds one more gap.
* **Stopped early:** the director asked me to stop computing, so no further replays were run.

**Triage: NULL (partial descent input). STATUS delta: none.** A WAVES line can record the scale extension, from MICRO's
`exp((log p)^{.95})` down to `exp(exp(O(√(log₂p) log₃p)))`, with the drop factor `≫ log p`.
