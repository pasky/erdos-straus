# Hostile cross-lab review: z128 REVERSE at `0d5d15017` (Opus, reviewer C)

Target: `git show 0d5d15017:notes/z128/REVERSE.md`. The range `752b47eba..0d5d15017` touches only this note (110 lines).
There are no scripts or data. Author lab: Astra (GPT). Reviewer: Claude Opus. I made no changes to the work.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§1–4. Both payment identities, the Type I/II
integrality criterion, the root count `2^n`, the reciprocity step, the sign-obstruction bound (6), and the
multiplicity/divisor-moment bookkeeping all check by hand. A toy replay found zero exceptions. The fixes concern the
wording of §0 (what is "paid"), the provenance of the label, one typo, and the utility statement. **No CLAIMED proof. No
major flaw.** Triage NULL / STATUS delta none: I agree.

## 1. Coverage

| item | how checked | outcome |
|---|---|---|
| (3) identity, both types | by hand: `pFVJ·RHS ⇒ kJ = V + a d r²` | ✓ |
| J integral | by hand: `4FG(V+adr²) ≡ Gp − aTG ≡ 0 (mod k)`; `gcd(4FG,k)=1` since `4F | p+k` and F has no prime p | ✓ |
| third denominator integral ⇔ `r|V` | by hand, valuation argument (both directions). Note: `r` is coprime to k because T and G are units | ✓ |
| reverse form `k|T+4Gu²`, `k≡−p mod 4Gu` | by hand: `4Gu² = 4F²r²/G`, `4Gu = 4Fr` | ✓ |
| REMDESC §1 chamber, both types | by hand: `4G(uv+te) = 4G(kdJ−u²) = p+k` (II), `= t(p+k)−4Gu² = 1+pt` (I); `t≡3 (4)`; `d|e`; `e=0 ⇔ r|V` | ✓ (typo F3) |
| `u<v` needs `F²k²=o(p)` | numerics: fails only outside that regime | ✓ |
| §3 reciprocity `(b/k) = (b/p)` | by hand (`k≡3 (4)`, `p≡1 (4)`); numerics | ✓ |
| span ⇒ exactly `2^n` pairs; distinct r and u (needs `QB<k`) | by hand (F₂ linear algebra, `2^{n+1−s}·2^{s−1}`); numerics | ✓ |
| (6) obstruction bound | by hand, incl. non-squarefree k (`h=rad k` allowed; `k/h>p^c`) | ✓ |
| §2 discrepancy and sieve | by hand at sketch level (exponents, ranges, uniformity order) | ✓ as sketch (F5) |
| §4 Burgess/Vinogradov mass, B harmonic sum, τ² moment | by hand | ✓ |
| §5 comparisons with REMDESC §§1, 17, 22 and SCARCITY §0 | read the sources | ✓ no contradiction |
| BANK §8, LEAST §2, CAP_ZERO §3, RARETAIL §5.3, BUDGET_MULTI §1.2, LIT_SCOUT §2 | **not re-read** | — |

**Replay.** I used a scratch `mktemp -d` and the script `replay.py` (106 lines, sha256 prefix `1865d87362988492`; not
committed, per the brief), with `uv run --offline --no-project`, `ulimit -v 2e6` and under 90 s. I drew random primes
`p≡1 (8)` in `[10⁷,10⁹]` and levels `k≡3 (4)` up to 1500. I factored `x=(p+k)/4`, chose a negative prime `Q|x`, n ∈ {1,2,3}
other odd primes `B|x`, and a divisor `z` with `4QBz>k`. Then, for all `G|QB` and `0<r<k/2`, both T:

* **Run 1:** 2416 levels, 1882 of them spanning, 17 536 pairs.
  * Identity (3) held exactly in rationals at every pair (assert).
  * `integral ⇔ r|V` failed 0 times; there were 284 actual hits, each an exact ES solution.
  * Reciprocity failed 0 times.
  * Spanning with `QB<k` always gave exactly `2^n` pairs with distinct r and distinct u (494 checks, 0 bad).
  * Non-spanning levels deviated from `2^n` 1068 times, as expected.
  * Every chamber failure (16 045) was **only** `u<v`, and **all** of them had `F²k² ≥ p`. Inside the regime there were 0 failures.
* **Run 2** (`replay2.py`, z restricted to `(QBzk)²<p`): the chamber held on 316/316 pairs and the counts on 82/82.

Not checked numerically: anything asymptotic (θ, the ranges of ρ, c, ε, the sieve constants, the discrepancy). With
`L^{1.04−1}` margins in §3, toy p cannot test them.

## 2. Line-by-line notes on the sharpest steps

* **§1 sizes.** I verified each of these:
  * `QB ≤ p^{θ+ε/4+o(1)} < K = p^{θ+ε/2−4ρ}` (uses `ρ<ε/100`);
  * `F ≥ U > k p^{4ρ}/2`;
  * `d ≥ z > U/Q ≥ p^{ε/4}`;
  * `F²k² ≤ p^{2θ+ε+o(1)} ≈ p^{0.303+ε} = o(p)`;
  * small-ℓ case: `d ≥ z > U/ℓ ≥ U p^{−ρ} > k p^{2ρ}`.
* **§2 discrepancy fact.**
  * `H = h·p/(4BtU)·(1+o(1))` is independent of Q and m.
  * For `h ≤ p^{20ρ}`, `t ≤ p^ρ`, `ε<.01` it lies in `[p^{.8}, p^{.9}]`.
  * `N ∈ [p^{ε/5}, p^{.16}]`, so w lies in a compact set in (1, ∞) depending on ε, and `l = O(1/ε)`.
  * The l-fold differenced second derivative is `≍ (∏a_i)·f^{(l+2)}`, which has constant sign. The exponent lies in
    `[−3/2, −1/4]` as claimed.
  * Fixing `ρ₀ = ε/100` first and shrinking ρ afterwards is legitimate, because the ranges only shrink.

  This is a correct sketch of the standard q-th derivative test.

  The y-class shift `c ≡ p(4BQz)^{-1} (mod t)` depends on z. It is constant on each class `z mod st`, so "constant
  shifts are harmless" is right, but the note should say that this is why. The sieve densities `1/l` at `l|4BQ` and
  `2/l − 1/l²` elsewhere follow from `(z,k)=1`. The error budget `p^ρ L(Zp^{−10ρ} + M/Z) = o(M/L²)` holds.
* **§3.**
  * The F₂ duality (non-spanning ⇔ some h with `(b/h)=1` for all b) is correct. `h ≠ k` holds for squarefree k via
    `(Q/k) = −1`, and trivially for non-squarefree k. In both cases `f = min(h, k/h) ∈ (p^c, √(2K)]`.
  * The 2^{−n} saving and the requirement `(3/2) log 2 ≈ 1.04 > 1` are right. The margin is only `L^{−0.04}`, so the
    "sufficiently large" threshold is astronomically large. The note disclaims any onset, which is fine.
* **§4.**
  * Choosing `β ∈ (1/4, 1/4 + √e ε/4)` makes `log(β/(θ+ε/4)) < 1/2`, so the Vinogradov trick gives negative-prime
    mass `≫_ε 1` ✓.
  * The B harmonic sum is in fact `≥ (0.6e)^{n(1+o(1))} > 1`, which is stronger than the claimed `L^{−O(1)}` ✓.
  * Block packing gives at most 21 blocks, hence `τ(m)² ≪ Σ_{d|m, d≤p^{.1}} τ(d)^{42}` ✓.
  * The x (or `x/ℓ`) run over consecutive integers ✓.
  * "F determines k" holds ✓.

## 3. Required fixes (by location)

* **F1 — §0 Result, first sentence (wording; required).**
  * The problem: "pay a factor `F > k p^η` of the price `Gu`" counts the squarefree coefficient G as paid. G can be as
    large as `QB ≈ p^{θ+ε/4}`. The paid part of **u** in the unconditional clause is only `d = F/G ≥ z > p^{ε/4}`, which
    may be far below k. Only the small-ℓ clause gives `d > k p^{2ρ}`.
  * The fix: state `d ≥ p^{ε/4}` (paid part of u) next to `F > k p^η` in §0. The title "pay more than the level" should
    refer to `Gd = F`, not to u.
  * Why it matters: otherwise a reader who sees only §0 would think that the unconditional theorem pays more than k of u
    itself.
* **F2 — §0 Label (provenance; required).**
  * The GRH input is the classical Ankeny (1952) / Bach (1990) bound `ℓ ≪ log² p`. Cite it, rather than an "external
    Lean check, unrefereed".
  * Also state that the small-ℓ clause is **unconditional at every p with `ℓ ≤ p^ρ`**. The theorem is stated that way
    already. GRH is needed only to say "all large p". This includes all but `X^{o(1)}` primes up to X (Linnik); cite
    this or omit it.
* **F3 — §1 chamber paragraph (typo; required).** "in I `jt ≥ V/r − 1`" should be "`j ≥ V/r − 1`, so `jt ≥ (V/r−1)t > 2u`".
  As written, the inequality is dimensionally wrong.
* **F4 — §5 third bullet / §0 (utility honesty; required).**
  * The note should add the one-line heuristic. At a surviving level the final test asks whether some divisor of V lies
    in the `2^{n+1}` classes `±r (mod k)`. The expected number of hits is at most `≈ 2^{n+1}τ(V)/k ≤ L^{O(1)}/K`, so the
    whole family carries at most `L^{O(1)}` expected hits and no power margin.
  * The final step **is** the ordinary Type I/II divisor criterion at level k (verified: it is equivalent to
    `k | T+4Gu²`, `4Gu | p+k`), restricted to the subfamily `d | u`. It is not a simplification of that criterion.
  * Also make §0 say "residue classes of roots", not "residual roots to test against". Divisors `r > k/2` of V in these
    classes also give solutions: (3) and the integrality criterion need only the congruence, not `r < k/2`. §5 already
    admits this; §0 should not suggest that `2^n` integer tests are the whole test.
* **F5 — §2 (rigour; recommended).**
  * Replace the hand-rolled differencing paragraph by a citation of the q-th derivative test (Graham–Kolesnik Thm 2.8 /
    Titchmarsh §5.13), applied with `q ≍ w`.
  * Say explicitly that the shift `c(z)` is constant on classes mod `st`.
* **F6 — §0 Scope / §1 (clarity; recommended).**
  * `p ≡ 1 (8)` is used only to make ℓ odd in the small-ℓ clause, so that `Q = ℓ` is admissible. The main theorem works
    for `p ≡ 1 (4)` with odd negative Q, and the Burgess/Vinogradov step restricts to odd integers. Say so, or say why
    the restriction is kept.
  * Similarly, in the pooled case `Q | z` is possible (`Q > p^ρ > p^c`). This is harmless, but deserves a parenthesis
    next to "F = QBz".
* **F7 — form (recommended).**
  * Terms like "bill", "owners", "BANK prime", "linked capped packet assertion" and "the tie in FRONTIER §4" are
    undefined in the note. Either define them in one line each or drop them.
  * The screens table is fine. Since nothing pointwise is claimed, F1 (squares) correctly locates T1 in the existence of
    Q.

## 4. Challenges considered and dismissed

* **Is the root count spoiled by non-squarefree k or prime powers?** No. `−TG` is a square mod `q^a` iff it is a square
  mod q (q odd, a unit), and the number of roots is `2^s` for odd k.
* **Does Q | z (or Q | V) break the menu?** No. G stays squarefree and `d = F/G` stays integral.
* **Could the pooled and fixed-Q obstruction counts be mismatched?** No. (6) uses only B's columns (plus Q for `h ≠ k`),
  so it applies to every Q simultaneously.
* **Does this contradict REMDESC §22?** No. The §22 levels are `m ≤ ℓ^{1+γ}`, whereas here `k ≈ p^{θ+ε/2−4ρ}` with
  `ℓ ≤ p^ρ`, and no solution is claimed.
* **Is SCARCITY's obstruction evaded legitimately?** Yes. SCARCITY's rich-level negative result and the polylog-τ typical
  denominators are consistent with this construction, which deliberately takes `τ(x) ≤ L^C`.

## 5. Labels and triage

* The label PROVED (rel. the listed classical inputs) is appropriate after F2; §2 is sketch-level but standard.
* Scope is stated correctly: partial divisibility only, and no ES statement.
* Triage NULL for STATUS, STATUS delta none: agreed. If kept at all, it is at most a one-line FRONTIER §6 METHOD-CX/"route"
  entry: "pre-paid large F at polylog-τ levels; final test unchanged".
