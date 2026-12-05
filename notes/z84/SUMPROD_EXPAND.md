Result: For `R = D(px) mod k`, `k = 4x − p`, a solution at `x` is exactly `−px ∈ R·R`; the certificates `|R| > φ(k)/2` (PC) and `R·R = (ℤ/k)^×` (FC) satisfy `PC ⟹ FC ⟹ solution` and are sharp; among all odd primes ≤ 10¹¹ and all Mordell-class primes ≤ 10¹² PC fails at exactly 87 481, 944 329, 1 915 201, 5 410 441 and FC fails nowhere; no proof of ES is obtained.            Label: PROVED (rel. Kneser's theorem and the upper-bound sieve; Lemmas 1–3, C, Z, GP, Theorem B, P1, E, P2, S, Theorem M) + CONDITIONAL on Dickson (Prop. D) + CERTIFIED (censuses §5; see "Engines" for which engine covers which range) + CONJECTURE (FC⁺, PC⁺, §7) + Assessment (§7)
Scope: Claimed: the exact lemmas of §§1–4A; that cardinality of `R` alone, and the listed properties of `QR_k` and half-progressions at the stated thresholds, do not force a solution at a single `x`; Theorem M (the PC form of a known fixed-window sieve bound); the finite censuses of §5. NOT claimed: ES, ES for large `p`, a pointwise proof of FC or PC at an arbitrary uncensused prime, any positivity statement at composites beyond the listed calibration, novelty of the Type II pigeonhole test, of the fixed-window sieve bound for misses, of single-window failure counts or of the Dickson construction (prior art below), or a barrier against growth arguments in general.
Review: cross-model (R1: data/z84/xreview/REVIEW_SUMPROD_EXPAND_R1_ASTRA.md; R2: data/z84/xreview/REVIEW_SUMPROD_EXPAND_R2_ASTRA.md; both "request changes", all findings addressed, §9)
Triage: DATA (certificate censuses; scoped METHOD-CX: half-cardinality plus generation does not force a hit), with two CONJECTUREs offered for the orchestrator's triage
STATUS delta: none

# z84 lane 6 — divisor-sumset expansion at `0 ∈ D(px)+D(px) mod (4x−p)`

**No proof or disproof of ES is claimed.** The lane asked whether additive combinatorics applied to the divisor set
`D(px)` modulo `k = 4x − p` can force a solution. What was found:

* The condition is multiplicative: with `R = D(px) mod k` and `c = px mod k`, a solution at `x` is `−1 ∈ R·R⁻¹`,
  equivalently `−c ∈ R·R` (Lemma C). The relevant growth is product growth of a divisor box in the abelian group
  `(ℤ/k)^×` (Kneser territory), not sum-product.
* Two cardinality certificates are sharp: `|R| > φ(k)/2` (pigeonhole, PC) and `|R·R| = φ(k)` (full product cover, FC),
  with `PC ⟹ FC`. Misses with `|R| = φ(k)/2`, `|R·R| = φ(k) − 1` and `⟨R⟩ = (ℤ/k)^×` occur at Mordell-class primes.
* PC fails at exactly four primes among all odd primes ≤ 10¹¹ and all Mordell-class primes ≤ 10¹²; FC at none, also
  not at the 61 759 primes of two families with least non-residue ≥ 83 below 10¹⁴ nor at 795 CRT-built primes below
  2⁶² (Round 2, §5.4). No pointwise proof at an arbitrary remaining prime is obtained: both certificates need the
  residues mod `k` of the prime factors of `p + k`, which is B2.
* Round 2 also records, in this language: the forced-window packing Lemma GP and its relation to `WORD_SIGN`; the
  fixed-window sieve bound of `POINTWISE_XWIN` for the larger event "PC fails in `J` windows" (Theorem M); and the
  Dickson construction with a finite least FC window above any bound (Prop. D).

**Prior art (found by the cross-review; this lane was run with light priming).**
* The exponent-box form for `D(px)`: `notes/z80/ES_JUGULAR.md` §11 (FRONTIER §4 "Anatomy"), and the lane brief.
* The Type II half-density test `2|S_ρ| > φ(ρ)` on distinct unit residues of divisors of `(p + ρ)/4`, the character
  transfer `(ℓ/ρ) = (ℓ/p)`, T1 as "occupancy ≤ φ/2", and the census of `p ≡ 1 (24)`, `p ≤ 2·10⁶` with exactly 17
  PH-zero primes (including 87 481, 944 329, 1 915 201): `Z61_PIGEON.md` §§1–4.
* The window form, the forced-support lemma and the Kneser threshold at prime modulus (conclusion: the ternary box is
  the whole generated group): `JOINT_BUDGET.md` §3 (Lemma 3.1, Prop. 3.2), which attributes them to
  `LONGSHOT_PIGEONHOLE` (O135) Lemma 1.1, Prop. 1.4, Lemma 2.1.
* Forced windows, packing at the least non-residue, programmed hit/miss patterns and an almost-all PC statement:
  `main:notes/z84/WORD_SIGN.md` §1, §5 and `main:notes/z84/BUDGET_MULTI.md` Thm A (main at `c588c52c4`).
* The fixed-window sieve bound with exponent `1 + J/2` for Type II misses, and growing menus: `POINTWISE_XWIN.md`
  Thm 1.2, Cor. 1.3, Thm 1.5. Single-window failure counts of order `X/(log X)^{3/2}`: `POINTWISE_WINDOW.md` Thm W1
  (`k = 3`) and `notes/z80/EXTREME.md` Thm I (every fixed `k`). The Dickson construction: `CAP_BOUNDED.md` Thm 1.3,
  `POINTWISE_SIZE.md` Prop. 8.4.
* **Increment here:** (i) the full test with the Type I generator `p` and its census to 10¹¹ (all odd primes) and
  10¹² (`𝔐`), with a numerator-8 control; (ii) the certificate FC, the chain `EC ⟹ PC ⟹ FC ⟹ hit`, and FC's census;
  (iii) Mordell-class cells with `|R| = φ(k)/2`, `|R·R| = φ(k) − 1`, `⟨R⟩ = (ℤ/k)^×` and no hit; (iv) Lemma E;
  (v) a correction of the brief's T1 identity; (vi) the extension of the fixed-window sieve bound from misses to PC
  failure (Theorem M). Priority against the rest of the repository was **not** checked beyond the files named here
  (all of them were pointed out by the two cross-reviews).

Notation: `D(m)` = positive divisors; `R(m; k) = {d mod k : d ∣ m}`; a **hit** at `x` means `0 ∈ R + R (mod k)` for the
relevant residue set. `𝔐 = {1, 121, 169, 289, 361, 529} mod 840`. Scripts: `scripts/z84_sumprod_expand_{lib,verify,stats,
extremal,census,r2,adversarial}.py` and the C engine `scripts/z84_sumprod_expand_fc.c`; data:
`data/z84/sumprod_expand/` (Round 2 in `r2/`).

## 1. Exact equivalences (PROVED; replay V1, V2, V9)

**Lemma 1 (two unit fractions).** For positive integers `k, N`: `k/N = 1/y + 1/z` has a solution in positive integers
iff there are `a, b ∈ D(N)` with `a + b ≡ 0 (mod k)`.
*Proof.* (⇐) `a + b = mk`, `y = mN/a`, `z = mN/b`. (⇒) Write `y = gy′`, `z = gz′`, `gcd(y′, z′) = 1`. Then
`kg·y′z′ = N(y′ + z′)` and `gcd(y′z′, y′ + z′) = 1`, so `y′z′ ∣ N`; put `t = N/(y′z′)`, so `t(y′ + z′) = kg`. With
`s = t/gcd(t, g)` the numbers `a = sy′`, `b = sz′` divide `N` and `a + b = k·g/gcd(t, g)`. ∎

**Lemma 2 (ES forms).** Let `p` be an odd prime, `x > p/4` an integer with `p ∤ x`, `k = 4x − p`. Then `gcd(k, px) = 1` and
* (i) `4/p = 1/x + 1/y + 1/z` is soluble iff `0 ∈ R(px; k) + R(px; k)`;
* (ii) it is soluble with `p ∣ y`, `p ∣ z` (Type II at `x`) iff `0 ∈ R(x; k) + R(x; k)`;
* (iii) ES(p) ⟺ (i) holds for some `x ∈ (p/4, 3p/4]`.

*Proof.* `4/p − 1/x = k/(px)`; apply Lemma 1 with `N = px`, resp. `N = x` after dividing `y, z` by `p`. In (iii) the
least denominator `x` satisfies `1/x < 4/p ≤ 3/x`, and `x < p`. ∎

If `k = 1` (only for `p ≡ 3 (4)`, `x = (p+1)/4`) every residue is 0 and the hit is trivial. Otherwise `k ≥ 3` and all
divisors of `px` are units mod `k`.

**Lemma C (complement symmetry; the classical criterion).** Let `c = px mod k`. Then `R = c·R⁻¹` for `R = R(px; k)`,
`R·R = R((px)²; k) = c·R·R⁻¹`, and

  hit at `x` ⟺ `−1 ∈ R·R⁻¹` ⟺ `−c ∈ R·R` ⟺ some `d ∣ (px)²` has `d ≡ −px (mod k)`.

*Proof.* `d ↦ px/d` is a bijection of `D(px)` and `px/d ≡ c·d⁻¹`; products of two divisors of `N` are exactly the
divisors of `N²`; and `a ≡ −b` iff `a·b⁻¹ ≡ −1`. ∎ (The same holds for Type II with `x` in place of `px`.)

Since `gcd(k, px) = 1`, a hit `(a, b)` may be divided by `gcd(a, b)`; so at primes one may take `gcd(a, b) = 1`,
`ab ∣ px`. For Type II, `x = abc`, `a + b = mk` is `mp + a + b = 4abcm` (ET (2.15)), i.e. `(4acm − 1)(4bcm − 1) = 4cm²p + 1`.
At composite `n` the reduction fails when `gcd(a, b)` is not a unit mod `k`: the object "`a, b ∣ x`" has no odd non-square
zero below 2·10⁵, whereas "`ab ∣ x`" (= `N_II`) has exactly 4545 there (V6).

**Correction to the lane brief (T1 algebra).** Let `g = gcd(a, b)` be a unit mod `k` (automatic if `gcd(x, n) = 1`),
`a = ga′`, `b = gb′`, `x = gca′b′`, `a′ + b′ = m₀k` and `G = gcm₀`. Then

  `(4Ga′ − 1)(4Gb′ − 1) = 4gc·m₀²·n + 1`,

not `(2gcm₀)²n + 1`; the two agree iff `gc = 1` (V4b: 12 323 Type II divisor-pair witnesses of primes `p < 2000` —
several witnesses can represent one solution; the first form holds in all, the brief's in exactly the 1 486 with
`gc = 1`). At `n = m²` the right side is `gc·(2m₀m)² + 1`, which is of the shape □ + 1 only when `gc` is a square, so
"odd divisors of □ + 1 are ≡ 1 (4)" does not cover the general case. The correct reason is the Jacobi symbol `(−gc/·)`
(FRONTIER §4 item 1, kernel form), or Lemma 3 below, which needs no parametrisation.

## 2. Character transfer and T1 (PROVED; replay V3, V4a; prime-level form in `Z61_PIGEON.md` Thm 3, steps 3–4)

**Lemma 3.** Let `n` be odd, `x` an integer with `k = 4x − n > 0` and `gcd(x, n) = 1`, and `n* = (−1)^{(n−1)/2} n`. Then
for every `a ∣ x`: `(a/k) = (n*/a)` (Jacobi on the left, Kronecker on the right).
*Proof.* Both sides are multiplicative in `a`. For an odd prime `ℓ ∣ x`: `k ≡ −n (mod ℓ)` and `k ≡ −n (mod 4)`. If
`n ≡ 1 (4)` then `k ≡ 3 (4)` and `(ℓ/k) = (k/ℓ)(−1/ℓ) = (−k/ℓ) = (n/ℓ)`; if `n ≡ 3 (4)` then `k ≡ 1 (4)` and
`(ℓ/k) = (k/ℓ) = (−n/ℓ)`. For `ℓ = 2` (only if `x` is even): `k ≡ −n (mod 8)`, so `(2/k) = 1` iff `n ≡ ±1 (8)` iff
`n* ≡ 1 (8)`. ∎

The lemma uses `k ≡ −n` modulo 4 and 8; it holds verbatim for numerators `M` with `4 ∣ M` (replace `x` by `Mx/4`), and
fails for other numerators (`M = 6`, `n = 5`, `x = 2`, `k = 7`: `(2/7) = 1 ≠ (5/2)`).

**Corollary 3.1 (sign rule).** Let `p ≡ 1 (4)` be prime and `ε = (·/k)`. Then `ε(−1) = −1` (as `k ≡ 3 (4)`),
`ε(a) = (p/a) = (a/p)` for `a ∣ x`, and `ε(p) = (p/k) = (k/p) = (4x/p) = (x/p)`. Hence for `a, b ∈ D(px)`: `a ≡ b (k)`
forces `ε(a) = ε(b)` and `a ≡ −b (k)` forces `ε(a) = −ε(b)`. A hit at `x` is exactly a pair with `a ≡ ±b (mod k)` and
`ε(a) ≠ ε(b)`.

**Corollary 3.2 (T1 in this language).** If `n = m²` is an odd square and `gcd(x, m) = 1`, then the two-layer box
`{1, n}·D(x)` lies in `ker ε`, which has index 2 and does not contain `−1`; so `0 ∉ {1, n}D(x) + {1, n}D(x) (mod k)`.
(V4a: 1 051 432 pairs `(m, x)`, `m < 250`, no hit.) This is a statement about `{1, n}D(x)`, **not** about `D(nx)`: proper
divisors of `n` escape `ker ε`, e.g. `n = 9`, `x = 4`, `k = 7`, where `D(36)` covers all six units and
`4/9 = 1/4 + 1/6 + 1/36`.

## 3. Cardinality thresholds and their extremal sets (PROVED; replay `extremal.py`, V9)

**Lemma Z.** For `A ⊂ G = (ℤ/k)^×`: `0 ∈ A + A ⟺ A ∩ (−A) ≠ ∅ ⟺ −1 ∈ A·A⁻¹`. Consequently, for every automorphism
`σ` of the abstract group `G` with `σ(−1) = −1`, `A` hits iff `σ(A)` hits, and `σ` maps the divisor box with generators
`(ℓᵢ)` and fixed caps `(vᵢ)` to the box with generators `(σℓᵢ)` and the same caps. If `G` is cyclic (e.g. `k` an odd
prime power) every automorphism `a ↦ a^u`, `gcd(u, φ(k)) = 1`, qualifies.

So the hit predicate is a function of the `Aut(G, −1)`-orbit of the capped tuple `(ℓ mod k)_{ℓ ∣ px}`. The count
`|A ∩ −A| = (1_A * 1_A)(0)` is of course an additive convolution value (with a Fourier formula involving the phases of
`Â`), but it is constant on these orbits, whereas e.g. `max_t |Â(t)|` is not (Part C: 0.79–1.17 times `√k` along the 20
power maps of the `k = 67` example below). Lemma Z does **not** exclude sufficient conditions that vary along an orbit;
it only says that the truth value does not.

**Theorem B (two extremal families at the cardinality threshold).** Let `k ≡ 3 (mod 4)` be a prime, `k ≥ 7`,
`h = (k−1)/2`, `g` a primitive root, `QR_k` the squares and `HB_k = {g^j : 0 ≤ j < h}`.
* (a) Any `A ⊂ (ℤ/k)^×` (any `k ≥ 3`) with `|A| > φ(k)/2` hits.
* (b) `|QR_k| = |HB_k| = h = φ(k)/2` and neither hits. `QR_k` is a subgroup. `HB_k` generates `𝔽_k^×`, contains
  non-residues, and `HB_k·HB_k` has `2h − 1 = φ(k) − 1` elements. Cardinality, `|A·A|` and the absence of a hit are
  unchanged under translation `A ↦ c·A` by a unit.
* (c) For `t ≢ 0`: `|Σ_{a∈QR_k} e(ta/k)| ≤ (√k + 1)/2` and `|Σ_{a∈HB_k} e(ta/k)| ≤ 1 + √k(1 + ½ ln k)`.
* (d) `QR_k + QR_k ⊇ 𝔽_k^×`: `c ≠ 0` has `(k − 1 − 2(c/k))/4` ordered representations.

*Proof.* (a) If `A` misses, `A` and `−A` are disjoint (`a ≢ −a` for units when `k ≥ 3`) inside a set of size `φ(k)`.
(b) `−1 = g^h` is a non-residue, and `g^i·g^{−j} = g^h` needs `|i − j| = h`; `HB·HB = {g^j : 0 ≤ j ≤ 2h − 2}`.
(c) For `QR_k` the sum is `½((t/k)τ − 1)` with `|τ| = √k`. For `HB_k` expand the indicator in multiplicative characters:
the sum is `(k−1)^{−1} Σ_χ c_χ G(χ, t)` with `|G(χ, t)| = √k` (`χ ≠ χ₀`), `G(χ₀, t) = −1`, `c_{χ₀} = h`, and for
`χ(g) = e(s/(k−1))`, `s ≠ 0`: `|c_χ| = |sin(πs/2)|/|sin(πs/2h)|`, which is 0 for even `s` and ≤ `h/min(s, 2h−s)` for
odd `s`; summing over odd `s ∈ [1, 2h−1]` with `Σ_{s odd ≤ h} 1/s ≤ 1 + ½ ln h` gives
`|Σ| ≤ ½ + √k(1 + ½ ln h) + √k/(2h)`. (d) `¼ Σ_{a ≠ 0, c}(1 + χ(a))(1 + χ(c − a)) = ¼(k − 2 − 2χ(c) − χ(−1))`. ∎

**What Theorem B does and does not exclude.** A hypothesis on `A ⊂ (ℤ/k)^×` cannot imply a hit if it holds for `QR_k`,
or if it holds for `HB_k`. So none of the following, alone or together, forces a hit:
`|A| ≥ φ(k)/2`; `|A·A| ≤ 2|A|`; `sup_{t≢0} |Â(t)| ≤ 1 + √k(1 + ½ ln k)` (for `QR_k` even `≤ (√k+1)/2`); and, by `HB_k`
alone, `⟨A⟩ = 𝔽_k^×` together with `|A·A| ≥ φ(k) − 1`; and, by `QR_k` alone, `A + A ⊇ 𝔽_k^×`. (For `HB_k` the inclusion
`A + A ⊇ 𝔽_k^×` is only observed, at the listed `k ∈ {11, …, 2003}`; it fails at `k = 7`. The Fourier ratios in Part A,
0.50–0.54 for `QR_k` and 0.85–1.05 for `HB_k`, are floating-point evidence.)
It does **not** exclude hypotheses that fail for both sets: `|A·A| = φ(k)` for a set with `A = cA⁻¹` (Lemma C),
`|A + A| = k`, or the pigeonhole inside a subgroup `H ∋ −1` containing `A` (`|A| > |H|/2`). The first of these is a
genuine growth certificate below the pigeonhole bound (§4, FC).

**Realisation inside the ES family (CERTIFIED; Part B, V8, V9).**
* *Constructed, generating half-progressions.* `p = 21 156 407 699 281 ≡ 1 (840)`, `k = 67`,
  `x = (p + 67)/4 = 197·887·859·211·167`: the 64 divisors of `px` occupy exactly 33 = `φ(67)/2` classes, forming a
  translate `c·HB_67(g)`; `|R·R| = 65 = φ(67) − 1`; the prime factors of `px` generate `(ℤ/67)^×`; 197 is a non-residue
  mod `p`; no hit. 48 such examples for `k = 67` and 2 for `k = 19` (`p = 25 938 529`, `x = 281·491·47`,
  `|R| = 9`, `|R·R| = 17`) were found; the three printed per `k` are verified to be such translates.
* *Natural, kernel shape.* `p = 87 481`: at `k = 3, 7, 11, 19, 35, 71`, `R(px; k)` is exactly the kernel of the Jacobi
  symbol `(·/k)` (half of the units; for `k = 35` this is not the subgroup of squares) and there is no hit. The same
  holds at 944 329 (`k = 3, 7, 11, 15, 23, 55`) and 5 410 441 (`k = 3, 7, 11, 23, 47, 55, 119`).
* *Natural, non-kernel half occupancy.* `p = 1 915 201`: no hit and `|R| = φ(k)/2` at `k = 11, 31, 63`, where `R` is not
  the Jacobi kernel.
* In the §5.3 samples the largest `ρ := |R(px; k)|/(φ(k)/2)` among non-hitting cells with `−1 ∈ ⟨R⟩` is exactly 1 in
  every group of primes.

So a step "`D(px) mod k` is large and generates, hence `0 ∈ D + D`" is false at these `(p, x)` whenever its hypothesis
holds for them. This does not say that a valid hypothesis must imply PC or FC: at `p = 3313`, `k = 35`, `x = 837` one
has `|R| = 12 = φ(k)/2`, `⟨R⟩` full, `|R·R| = 23 < 24`, and a hit (`3p ≡ −1`) with neither certificate.

## 4. Certificates: pigeonhole, product cover, energy, Kneser (PROVED)

Throughout `p` is an odd prime, `x ∈ (p/4, 3p/4]`, `k = 4x − p`, `R = R(px; k)`, `τ = τ(px) = 2τ(x)`; for `k = 1` every
certificate below holds trivially (`φ(1) = 1`), so assume `k ≥ 3`.

**Lemma P1 (pigeonhole; Type II form: `Z61_PIGEON.md` Prop. 1).** If `|R| > φ(k)/2` then `x` is a hit. In particular
this holds if `px` has more than `φ(k)/2` divisors below `k`. (Theorem B(a); divisors below `k` are distinct residues.)

P1 counts *distinct residues*. `τ > φ(k)/2` alone yields only `a ≡ ±b` with `a ≠ b`, i.e. a positive **or** a signed
solution `4/p = 1/x + 1/y − 1/z` (`a − b = mk`, `y = mpx/a`, `z = mpx/b`), in agreement with FRONTIER §4 item 17.

**Lemma FC (full product cover).** If `R·R = (ℤ/k)^×` — equivalently `R·R⁻¹ = (ℤ/k)^×`, equivalently the divisors of
`(px)²` meet every unit class mod `k` — then `x` is a hit. If `|R| > φ(k)/2` then `R·R = (ℤ/k)^×`. Conversely a miss has
`|R| ≤ φ(k)/2` **and** `|R·R| ≤ φ(k) − 1`, and both bounds are attained together (§3).
*Proof.* Lemma C; and if `|R| > φ(k)/2` then `R` meets `u·R⁻¹` for every unit `u`. ∎

FC is strictly weaker than PC as a hypothesis: at `(p, k) = (944 329, 47)`, `|R| = 22 < 23` but `|R·R| = 46 = φ(47)`;
likewise `(5 410 441, 31)` with `|R| = 14 < 15`, `|R·R| = 30` (V9; found by the cross-review).

**Lemma E (energy inequality).** Let `N⁻ = #{(a, b) ∈ D(px)² : a ≡ −b (k)}` and
`N⁺ = #{(a, b) ∈ D(px)² : a ≡ b (k)}` (ordered pairs; `N⁺ ≥ τ` from the diagonal). Then

  `N⁻ + N⁺ ≥ 2τ²/φ(k)`,  with equality iff `D(px)` is equidistributed over `(ℤ/k)^×/{±1}`.

*Proof.* Let `F(c)` be the number of divisors in the class `c ∈ (ℤ/k)^×/{±1}`. Then `Σ F = τ`, `Σ F² = N⁺ + N⁻`
(`a ≡ b` and `a ≡ −b` exclude each other), and Cauchy–Schwarz over `φ(k)/2` classes. ∎

Call **EC** the condition `N⁺(x) < 2τ²/φ(k)`. Then `EC ⟹ PC`: with residue multiplicities `m_r`,
`N⁺ = Σ m_r² ≥ τ²/|R|`. So EC is the most restrictive of the three certificates,

  **EC ⟹ PC ⟹ FC ⟹ hit**,

and none of the implications reverses (196 561 has PC but no EC cell with `k ≤ 399`; the cells above have FC without PC;
`(87 481, 31)` is a hit with `|R·R| = 10 < 30`). An upper bound for `N⁺` is therefore sufficient, not necessary, for a
hit. `N⁺ − τ` counts ordered *divisor pairs* `a ≠ b` with `a ≡ b (k)`; each gives a signed solution, but several pairs
may give the same one (as for positive pairs: `(1, 2)` and `(2, 4)` at `p = 13`, `x = 4`, `k = 3`).
At an odd square (Cor. 3.2, with `{1, n}D(x)` in place of `D(px)`) `N⁻ = 0`, hence `N⁺ ≥ 2τ²/φ(k)`: T1 implies that
colliding divisor pairs are at least twice the density value `τ²/φ(k)` at every admissible `x`.

**Proposition P2 (Kneser certificate; generalises `JOINT_BUDGET.md` Prop. 3.2 to composite `k`, the generator `p`, and
the single target `−1`).** Write `px = ∏ ℓᵢ^{vᵢ}` and `G = (ℤ/k)^×`. Suppose that for every subgroup `H ≤ G` with `−1 ∉ H`

  `Σᵢ (min(ord_{G/H}(ℓᵢ), 2vᵢ + 1) − 1) ≥ [G : H] − 1`.

Then `x` is a hit.
*Proof.* `T = R·R⁻¹ = ∏ Aᵢ`, `Aᵢ = {ℓᵢ^j : |j| ≤ vᵢ}`. Let `H = Stab(T)`; `1 ∈ T` gives `H ⊂ T`. If `−1 ∉ T` then
`−1 ∉ H` and `T` misses the coset `−H`, so `|T| ≤ |G| − |H|`, while Kneser's theorem gives
`|T| ≥ Σ|AᵢH| − (r − 1)|H|` and `|AᵢH|/|H| = min(ord_{G/H}(ℓᵢ), 2vᵢ + 1)`. This contradicts the hypothesis at `H`. ∎

Sharp as a statement about boxes: for one generator `ℓ` of a cyclic `G` with cap `v`, `2v = |G| − 2`, the sum at
`H = 1` is `[G:1] − 2` and `T` misses exactly `−1`. For a prime `k = 2h + 1` with `h` an odd prime the only subgroups
without `−1` are `1` and `QR_k`, and for squarefree `px` without a prime factor `≡ −1 (k)` P2 reads: some prime factor of
`px` is a non-residue mod `k`, and at least `h` prime factors are `≢ 1 (k)`. P2 is stronger than P1 only in the trivial
case `R = −R`: if `R ≠ −R` and the hypothesis of P2 holds, then `H₀ = Stab(R)` does not contain `−1`, and Kneser for
`R = ∏{1, ℓᵢ, …, ℓᵢ^{vᵢ}}` with `min(o, v+1) − 1 ≥ ½(min(o, 2v+1) − 1)` gives
`|R| ≥ |H₀|(1 + ½([G:H₀] − 1)) > φ(k)/2`. (In §5.3 all 240 P2-certified cells are P1-certified; `stats.py` prints the
number of P2-only cells, 0.)

**Lemma S (smooth-`x` budget; cf. `JOINT_BUDGET.md` Lemma 3.1).** `d ∣ x` iff `k ≡ −p (mod 4d)`; the least such `k` is
`k₀(d) = (−p) mod 4d`. A P1 certificate that uses only the divisors of `d` needs some `k ≡ −p (mod 4d)` with
`φ(k) < 2τ(d)`. For fixed `d` the set `K_d = {k : φ(k) < 2τ(d)}` is finite, of size `O(τ(d) log log(3τ(d)))` because
`φ(k) ≫ k/log log(3k)`, and each `k ∈ K_d` corresponds to the single class `p ≡ −k (mod 4d)`. So for a fixed `d` (or a
fixed finite menu of `d`'s) this is a congruence condition on `p` met by `O(τ(d) log log(3τ(d)))` of the `4d` classes.
It says nothing about choices of `d` that depend on `p`.

Small `λ(k)` does not help by itself: a single prime `ℓ` puts `−1` into the box only if `ℓ^{o/2} ≡ −1 (mod k)` for
`o = ord_k(ℓ)` even, and `v_ℓ(px) ≥ o/2`.

**Definitions.** `PC(p)`, `FC(p)`, `EC(p)`: some integer `x ∈ (p/4, 3p/4]` satisfies the hypothesis of P1, of Lemma FC,
resp. EC. Each implies ES(p). PC is finite to decide: a certificate requires `φ(k) < 2τ(px) = 4τ(x)`.

**Anatomy (PROVED implications).** If ES failed at an odd prime `p`, then `p ≡ 1 (4)` and for every `x ∈ (p/4, 3p/4]`:
`|R(px; k)| ≤ φ(k)/2`; `|R·R| ≤ φ(k) − 1`; `px` has at most `φ(k)/2` divisors below `k`; `N⁺(x) ≥ 2τ(px)²/φ(k)`; and
some subgroup `H ∌ −1` of `(ℤ/k)^×` violates the inequality of P2.

## 4A. Many windows: forced windows, packing, fixed-window sieve bound, a conditional obstruction (Round 2)

Here `p ≡ 1 (4)` is prime and a *window* is a `k ≡ 3 (4)`, `k ≤ 2p`, with `x = x_k = (p + k)/4` and `ε = (·/k)`. Most of
this section restates known results of the campaign in the language of `R`; the increments are marked.

**Forced windows (terminology of `main:notes/z84/BUDGET_MULTI.md` §1).** `x ≡ p/4 (mod k)` and 4 is a square unit, so
`ε(x) = ε(p) = (p/k) = (x/p)`. The window is *forced* if `ε(x) = −1`. Then complementation `d ↦ x/d` on `D(x)` flips
`ε`, so it is a bijection between the residues of `D(x)` in `ker ε` and those outside:
`|R(x; k)| = 2·|R(x; k) ∩ ker ε|`. At an unforced window a hit needs at least two prime factors of `x`, counted with
multiplicity, that are non-residues mod `p`. At an odd square no window is forced (F1). For a general numerator `M`,
`ε(p) = ε(M)ε(x)`, and the hypothesis that matters is `ε(x) = −1`, not `(p/k) = −1` (for `M = 8`, `p = 5`, `k = 3`, `x = 1`:
`(p/3) = −1` but `ε(x) = +1` and there is no hit).

**Lemma GP (packing in a forced window; PROVED).** Let `ε(x) = −1` and let `U ⊂ D(x)` be a set of divisors with
pairwise distinct residues mod `k` and `(d/p) = +1` for `d ∈ U`. Then `|R(x; k)| ≥ 2|U|`; so `|U| > φ(k)/4` gives PC
(hence FC and a Type II solution). By the displayed identity the lemma with the best `U` detects exactly the forced
windows with `|R(x; k)| > φ(k)/2`. Two sufficient specialisations: `U` = the divisors `d < k` of `x` with `(d/p) = +1`
(distinct integers below `k`); and, if `x` has `s` distinct prime factors `ℓ ≤ y` with `(ℓ/p) = +1` and `y^j < k`, the
products of at most `j` of them, so that `Σ_{i ≤ j} C(s, i) > φ(k)/4` suffices.
*Proof.* `U` and `{x/d : d ∈ U}` have `|U|` residues each, in `ker ε` and in its complement. ∎

Relation to `main:notes/z84/WORD_SIGN.md` (main at `c588c52c4`). Its §1 packing theorem treats the window `k = n_p`
(row 1, the least non-residue, when `n_p ≡ 3 (4)`), where every small prime factor of `p + k` is a residue; its row 2 is
an outer `4q` word, not a window in the present sense. It replaces the pigeonhole by block growth plus Kneser, reaches
a subgroup of index at most `D`, and then needs an order test or a repair. Both it and the binomial form of Lemma GP
ask for many small prime factors of the one integer `p + k`, which is available for primes prescribed by CRT
(WORD_SIGN's scope line: "no uniform supply at a prescribed prime") and, for fixed primes, is a congruence condition
on `p` (Lemma S). In the samples of §5.6 (X3) the small-divisor form (`d < k`) certifies 4–13 % of the PC cells. This
says nothing about the unrestricted lemma, and PC cells do not need large prime factors: at `p = 577`, `k = 11`,
`x = 147 = 3·7²` (unforced) the divisors of `x` alone occupy six of the ten units.

Two cited tools (`main:notes/z84/LIT_SCOUT.md` §4, Lane 6) do not bridge either: Cochrane–Cochrane–Spencer
(`|A + A| ≥ |A|^{3/2}/8` for suitable subgroups) is an additive-growth bound for subgroups, whereas the cell needs
multiplicative cover by a capped box (Lemma Z, Lemma C); Harper–Matthiesen–Shparlinski bounds additive energy of
smooth numbers on average, not the residues of the divisors of one integer modulo a tied `k`. Rel. the Dirichlet-GRH
bound `n_p < (log p)²` quoted there, for `p ≡ 1 (24)` the first forced window is at most `3n_p < 3(log p)²` (`k = n_p`
if `n_p ≡ 3 (4)`, else `k = 3n_p`); this locates a free non-kernel element, not occupancy.

**Theorem M (fixed-window stacking for the PC predicate; PROVED rel. the upper-bound sieve).** Let `k_1 < … < k_J` be
integers `≡ 3 (mod 4)`. The number of primes `p ≤ X`, `p ≡ 1 (4)`, at which PC fails in each of the windows
`k_1, …, k_J` is `≪_{k_1,…,k_J} X/(log X)^{1 + J/2}`.

This is `POINTWISE_XWIN.md` Thm 1.2 / Cor. 1.3 with the predicate enlarged: that theorem proves the same bound, by the
same sieve, for primes with no Type II hit in the windows. PC failure is a larger event (a window can hit, even with
the generator `p`, without a PC cell), and it is the only increment of Theorem M. FC failure and a miss are
sub-events, so the bound holds for them too.
*Proof.* If PC fails at `k_j`, put `B_j = (ℤ/k_j)^× ∖ R(px_j; k_j)`; then `|B_j| ≥ φ(k_j)/2`, and no odd prime `ℓ` with
`ℓ mod k_j ∈ B_j` divides `p + k_j` (such an `ℓ` would divide `x_j`, so its class would be in `R`). There are finitely
many tuples `(B_j)`; fix one. Sift the integers `n ≤ X` by the primes `ℓ < z = X^{1/2}`, removing `n ≡ 0 (ℓ)` for all
`ℓ`, and `n ≡ −k_j (ℓ)` for `ℓ > k_J` with `ℓ mod k_j ∈ B_j`. For `ℓ > k_J` the classes `0, −k_1, …, −k_J` are distinct
mod `ℓ`, so `ω(ℓ) = 1 + #{j : ℓ mod k_j ∈ B_j} ≤ J + 1 < ℓ`. Every prime `p > z` in question survives. By the
upper-bound sieve (Halberstam–Richert, *Sieve Methods*, Thm 2.2 = Richert, *Lectures on Sieve Methods*, Thm 11.3;
dimension at most `J + 1`, remainders `|r_d| ≤ ω(d)` for an interval of integers) the number of survivors is
`≪ X ∏_{ℓ<z}(1 − ω(ℓ)/ℓ) ≤ X exp(−Σ_{ℓ<z} ω(ℓ)/ℓ)`, and by Mertens' theorem in progressions to the fixed moduli `k_j`,
`Σ_{ℓ<z} ω(ℓ)/ℓ = (1 + Σ_j |B_j|/φ(k_j)) log log z + O(1) ≥ (1 + J/2) log log z + O(1)`. ∎

**Corollary M1.** For every `A > 0` the number of primes `p ≤ X` at which PC fails is `≪_A X/(log X)^A`.
*Proof.* Primes `p ≡ 3 (4)` have the trivial window `k = 1`. For `p ≡ 1 (4)` use the windows `3, 7, …, 4J − 1` with
`J = ⌈2A⌉`; finitely many small primes are absorbed in the constant. ∎

M1 is recorded only as the fixed-window consequence. It is superseded on each Mordell class by the private-window
theorem of `main:notes/z84/WORD_SIGN.md` §5, whose exceptional set (for a success that includes PC) is `O(X·2^{−K})`
with `K` the number of primes in `(7, (log X)^{1/8}]`, and `POINTWISE_XWIN.md` Thm 1.5 treats growing menus for misses.
For ES itself all of these are weaker than Vaughan's `X exp(−c (log X)^{2/3})`. The factor `2^{φ(k)}` per window in the
proof above is a feature of this proof, not of the predicate: PC failure implies that the law `μ` of a random squarefree
subproduct of the primes of `x` has `|supp μ| ≤ φ(k)/2`, hence `Σ_{χ ≠ 1} |μ̂(χ)|² ≥ 1` by Cauchy–Schwarz and Parseval,
which gives character-product majorants as in `notes/z80/EXTREME.md` §6 without enumerating missing sets (remark of the
R2 review; not carried out here).

Lower bounds (prior results, quoted). A single window does fail on the expected scale: `POINTWISE_WINDOW.md` Thm W1
gives `≫ X/(log X)^{3/2}` primes `p ≡ 1 (840)` with no hit at `k = 3` (there `R = {1}`, so PC and FC fail), and
`notes/z80/EXTREME.md` Thm I gives order `≍_k X/(log X)^{3/2}` on `𝔐` for every fixed `k ≡ 3 (4)` (rel. the preprint cited
there). So the exponent `J/2` is sharp for `J = 1`. Simultaneous lower bounds for `J ≥ 2` windows are the open
distinction (`POINTWISE_WINDOW.md` W2 for `{3, 7}` is conditional on Elliott–Halberstam).

**Proposition D (CONDITIONAL on Dickson's conjecture; (i) is `CAP_BOUNDED.md` Thm 1.3 / `POINTWISE_SIZE.md` Prop. 8.4 in
the present language, (ii) is the R2 review's addition).** Let `K ≥ 7`.
* (i) There are infinitely many primes `p ≡ 1 (840)` with no hit — hence no FC and no PC cell — in any window `k ≤ K`.
* (ii) Let `q ≡ 3 (4)` be a prime `> K + 1`. There are infinitely many such `p` that in addition have a PC (hence FC)
  cell at the window `q`. So the least FC window, and the least PC window, take finite values exceeding any bound.

*Proof.* (i) Let `𝒦 = {k ≤ K : k ≡ 3 (4)}` and `L = lcm(840, lcm 𝒦, ∏_{ℓ ≤ K+1} ℓ^{1 + max_{k∈𝒦} v_ℓ(k+1)})` (all primes
`ℓ ≤ K + 1`). For `p = 1 + Lt` and `k ∈ 𝒦`: `v_ℓ(p + k) = v_ℓ(k + 1)` for every prime `ℓ ∣ k + 1`, so `p + k = (k + 1) r_k`
with `r_k = 1 + (L/(k+1)) t`, and `p ≡ r_k ≡ 1 (mod k)`. The forms `1 + Lt` and `1 + (L/(k+1))t`, `k ∈ 𝒦`, have no fixed
prime divisor: a prime `q′ ≤ K + 1` divides `L` and every slope, so all forms are `≡ 1 (q′)`; a prime `q′ > K + 1` exceeds
the number of forms, each of which has at most one root mod `q′`. Dickson's conjecture gives infinitely many `t` with
all of them prime. Then `R(px_k; k) = {d mod k : d ∣ (k+1)/4}`, a set of integers in `[1, (k+1)/4]`; two of them sum to
at most `(k+1)/2 < k`, so there is no hit.
(ii) Let `s > q` be a prime that is a primitive root mod `q`, and restrict `t` to the class with
`1 + Lt ≡ −q (mod s^{q−2})` (possible since `s ∤ L`). Modulo `s` the forms are now constant and non-zero
(`p ≡ −q`, `r_k ≡ (k − q)/(k + 1)`, and `0 < q − k < s`), and nothing changes at the other primes; so Dickson applies
again. At the window `q`, `s^{q−2} ∣ x_q` and the residues of `1, s, …, s^{q−2}` are all `q − 1` units. ∎
(X4 checks the bookkeeping of both parts for `K = 23`, `q = 31`, `s = 43`.)

The construction has `log p ≫ K` (primorial in `L`); it gives no lower bound of order `log p` for the first successful
window. Unconditionally, `main:notes/z84/BUDGET_MULTI.md` Thm A programs hit/miss patterns on the first `J` *forced*
windows; it does not control unforced windows. Theorem M bounds the number of primes with `J` simultaneous failures
from above. No prime at which FC fails in every window was found (§5.2, §5.4).

## 5. Data (CERTIFIED unless marked)

Engines. All lane scripts are Python and share one factor routine (`lib.py`; Miller–Rabin with the 13 prime bases ≤ 41,
deterministic below 3.317·10²⁴ — the R1 version claimed that range for 12 bases, which is false above 3.18·10²³; no
input of this note was affected). The three exhaustive PC censuses were re-enumerated by the cross-lab reviewer's C++
program `scripts/z84_sumprod_r1_crosscheck.cpp` (segmented sieve, trial division, explicit divisor lists; no shared
code), with identical counts, exceptions and least-`k` records; re-run in this lane, it reproduces the output hash
stated in the review. Round 2 adds a third engine, `scripts/z84_sumprod_expand_fc.c` (segmented sieve with per-`x` prime lists,
trial division on the exhaustive slow path, 64-bit Miller–Rabin and Pollard rho only in `list` mode). It reproduces
the Round 1 Python censuses exactly (all odd primes ≤ 10⁸: same four PC-negative primes, same least FC cells, same
histogram and record; numerator 8 ≤ 2·10⁷: 231 and 22) and agrees with the Python library cell by cell on the
fixture primes and on 60 primes near 10¹⁸ (X1, X2).

Coverage, per claim:
* PC, all odd primes ≤ 10⁸ and `𝔐`-primes ≤ 1.9·10⁹, numerator 8 ≤ 2·10⁷: lane Python, lane C, and the R1 reviewer's
  C++ (archived).
* FC, all odd primes ≤ 10⁸ and numerator 8 ≤ 2·10⁷: lane Python (at the PC-negative primes), lane C, and an independent
  cross-lab re-enumeration reported in the R2 review (smallest-prime-factor sieve, explicit divisors, pair products;
  no artefact other than the review text). EC: lane Python only.
* Beyond those ranges (to 10¹¹ / 10¹²): the lane C engine alone classified every prime. The R2 reviewer independently
  reproduced the prime populations of the six Mordell chunks, the least windows at every chunk record, and the
  histograms on ten slices of 67 201 integers, and re-enumerated both `lqnr` families of §5.4 in full with matching
  counts, ranges, maxima and histograms.
* Reproducibility: after the last source edits (input validation, the numerator-8 histogram label) the final binary
  was re-run on `[3, 10¹⁰]` (all), on the first Mordell chunk `(10¹¹, 2.5·10¹¹]`, on the fixture and CRT lists and on
  the `count` run, byte-identical; the numerator-8 file was regenerated (only its histogram label changed).

**5.1 Calibration (`verify.txt`; every expectation is asserted).** V1: literal search for `4/p`, `p < 300`, agrees with
Lemma 2(i) on 4 136 pairs `(p, x)`. V2: the criterion `d ∣ N²`, `d ≡ −N (k)` agrees with Lemmas 1–2 on 296 912 pairs
(`p < 3000`), both types. V3: Lemma 3 on 191 154 triples. V5: numerator 8 (`k = 8x − p`, `x ∈ (p/8, 3p/8]`) has no hit
exactly for `p ∈ {3, 11, 17, 131, 241}` among odd primes below 20 000. V7: least hitting `k` at the 14 (★)-zero primes
(≤ 23) and the hard primes; `3 153 419 441 929` has least `k = 127` (Type I), `3 189 177 846 574 333 650 961` has
`k = 3`. V8: the four PC-negative primes cell by cell. V9: the cells quoted in this note, with Lemma C asserted.
V10: agreement with the `Z61_PIGEON.md` list.

**5.2 Certificate censuses (`r2/fc_census_*.txt`, C engine; Round 1 Python files `census_pc_*.txt`).** Each census is
exhaustive in `k`: a PC cell needs `φ(k) < 4τ(x)` and an FC cell `φ(k) ≤ 3τ(x²)`; `k` is odd and at most `2·10¹²`, so it has
at most ten distinct prime factors and `k/φ(k) < 3.28`; with the exact maxima `T₁ = max τ(n)`, `T₂ = max τ(n²)` over
`n ≤ ⌊3·HI/4⌋ + 1` (printed in each file; e.g. 6144 and 426 465 for `HI = 10¹²`) no PC cell exists at `k ≥ 16T₁` and no FC cell
at `k > 12T₂`. The engine scans PC to `16T₁`, records the least FC cell on the way, and would scan FC to `12T₂` for a
prime without one (this never happened for numerator 4). The Round 1 Python engine used the weaker but sufficient
`kbound` (Rosser–Schoenfeld); V10 re-checks the 17 Type II PH-zeros of `Z61_PIGEON.md` §3 against it.

| population | primes | no PC cell | no FC cell | largest least PC `k` | largest least FC `k` |
|---|---|---|---|---|---|
| all odd primes ≤ 10¹¹ | 4 118 054 812 | 4: **87 481, 944 329, 1 915 201, 5 410 441** | 0 (least FC `k` = 63, 47, 55, 31 at the four) | 407 at 57 222 100 321 | 167 at 10 848 758 761 |
| `p mod 840 ∈ 𝔐`, `10¹¹ < p ≤ 10¹²` | 1 046 544 177 | 0 | 0 | 527 at 790 631 178 481 | 159 at 265 693 908 481 |
| numerator 8, all odd primes ≤ 2·10⁷ | 1 270 606 | 231 (last 19 991 329) | 22 (last 18 476 641) | 671 | 831 |

So **for numerator 4, FC holds at every odd prime ≤ 10¹¹ and every Mordell-class prime ≤ 10¹², and PC holds at every
one of them except four**: at some `x ∈ (p/4, 3p/4]` the divisors of `(px)²` meet every unit class mod `4x − p`. Among
the 4 118 054 812 primes ≤ 10¹¹ the least FC window exceeds 31 at 96 658 primes and 99 at 19 primes; the least PC window
exceeds 99 at 175 primes (HIST lines).

Of the four PC-negative primes, 87 481, 944 329 and 1 915 201 are among the 17 Type II PH-zeros of `Z61_PIGEON.md` §3;
the other 14 PH-zeros there are rescued by the generator `p`; 5 410 441 lies beyond that census. The four primes are
in `𝔐` (classes 121, 169, 1, 1) with least prime non-residue 29, 19, 11, 29. Their hits lie in cells with
`|R| ≤ φ(k)/2`: least hits at `k = 31, 47, 47, 31` with `|R| = 8, 22, 15, 14` against `φ(k)/2 = 15, 23, 23, 15`, and two
hits with equality, `(87 481, 215)` and `(944 329, 95)` (V8, V9). PC-positive primes without an EC cell at `k ≤ 399`
(Python engine, ranges of Round 1): 196 561, 957 402 601, 1 214 369 209.

Numerator 8 (same engine, exhaustive): of the 231 primes without a PC cell, 91 exceed 5 410 441 (the first is
5 417 329). The 22 primes without an FC cell are 3, 11, 17, 131, 241 (no solution of `8/p` at all) and 17 primes that
do have hits (113, 1249, 2161, 3361, 30 241, …, 18 476 641). So for numerator 8 "FC" is
strictly stronger than solubility at prime level, and neither PC nor FC is numerator-uniform; for numerator 4 no such
prime is known.

**5.3 Per-cell statistics (`stats_summary.txt`; `k ≡ 3 (4)`, `k ≤ 399`, 100 cells per prime; measured counts only).**

| group | primes | hits | `−1 ∈ ⟨R⟩` | FC cells | PC cells | max `ρ` at a miss with `−1 ∈ ⟨R⟩` | `ΣN⁻ / Σ(N⁺ − τ)` |
|---|---|---|---|---|---|---|---|
| (★)-zero primes | 14 | 249 | 763 | 119 | 78 | 1.000 | 0.37 |
| hard primes | 10 | 222 | 556 | 130 | 83 | 1.000 | 0.74 |
| `𝔐`, ≈10⁹ | 25 | 899 | 1681 | 552 | 358 | 1.000 | 0.90 |
| `𝔐`, ≈10¹² | 25 | 1023 | 1737 | 672 | 446 | 1.000 | 0.92 |
| `𝔐`, ≈10¹⁵ | 25 | 1176 | 1809 | 813 | 536 | 1.000 | 0.98 |
| `𝔐`, ≈10¹⁸ | 25 | 1273 | 1923 | 916 | 624 | 1.000 | 0.92 |

In these windows FC accounts for 48–72 % of the hits and PC for 31–49 %. Between one third (10¹⁸) and two thirds
((★)-zeros) of the cells in which the generated group contains `−1` still miss: the box, not the group, is the
constraint (cap 0). Lemma E and the chain `EC ⟹ PC ⟹ FC ⟹ hit` are asserted on every cell in exact integers.

**5.4 Adversarial inputs for FC (Round 2; `r2/fc_list_*.txt`, C engine `list` mode, cells `k ≤ 20 000`).** Primes
that look like squares to all small moduli are where certificates should be scarcest (every prime factor of `x` below
the least non-residue lies in `ker ε`).

| family | primes | least odd non-residue | no hit / no FC / no PC | largest least hit, FC, PC window |
|---|---|---|---|---|
| all primes `p ≡ 1 (8)`, `p ≤ 10¹³`, with every prime ≤ 79 a residue (`lqnr`) | 30 487 | 83 … 149 | 0 / 0 / 0 | 103, 111, 135 |
| the same in `(10¹³, 10¹⁴]` with every prime ≤ 97 a residue | 31 272 | 101 … 157 | 0 / 0 / 0 | 103, 127, 155 |
| `p = m² + jQ`, `Q = 8·∏_{3≤q≤43} q`, `p < 2⁶²` (`crt43`) | 400 | 47 … 83 | 0 / 0 / 0 | 39, 39, 39 |
| `p = m² + Q′`, `Q′ = 8·∏_{3≤q≤47} q` (`crt47`), `p ≈ 2.46·10¹⁸` | 400 | 53 … 89 | 0 / 0 / 0 | 39, 39, 39 |
| all primes `p = 1 + jQ < 2⁶²` (`one43`; `p ≡ 1` mod 8 and mod every odd prime ≤ 43) | 18 | 47 … 73 | 0 / 0 / 0 | 19, 23, 27 |
| fixtures: (★)-zeros, hard primes < 2⁶², PC-negative primes, item-14 primes, census records | 33 | — | 0 / 0 / 4 | 127, 127, 251 |

No prime without an FC cell was found. The rows overlap: `one43` is the `m = 1` part of `crt43`, and `crt43`, `crt47`
share five further primes, so the three CRT rows contain 795 distinct primes; the two `lqnr` rows are disjoint (61 759
primes). The `lqnr` rows are exhaustive for their stated conditions only (`p ≡ 1 (8)`; residues up to 79, resp. 97);
they are not all primes below 10¹⁴ with least non-residue ≥ 83. At the record prime 3 153 419 441 929 the least hit
(`k = 127`) is already an FC cell; its least PC cell is `k = 191`.

**5.5 How far from FC-zero (Round 2; `r2/fc_count_mordell_1e8_k2000.txt`).** For the 179 468 Mordell-class primes
≤ 10⁸ and the windows `k ≤ 2000` (not exhaustive in `k`): 11 295 879 hits, 3 595 864 FC cells, 1 975 211 PC cells. No prime
has fewer than two FC cells; exactly two occur only at 3361 and 19 441; at most three at 2521, 3889, 5569, 31 249,
61 681, 118 801; 177 073 primes have at least eleven. The least hit cell is itself an FC cell at 177 707 primes (99.0 %);
in the two `lqnr` families this holds at 99.2 % and 99.3 %.

**5.6 Python-side checks (Round 2; `r2/r2_checks.txt`; the transcript is written only after every assertion, including
the populations and the numbers quoted here, has passed).** X1, X2: cross-engine agreement (above), on the
regenerated families. X3: on the §5.3 sample, the small-divisor form of Lemma GP (`d < k`) certifies 10, 4, 33, 26, 28, 28 of the 78, 83,
358, 446, 536, 624 PC cells;
the integer count "more than `φ(k)/2` divisors of `px` below `k`" certifies 0, 0, 6, 1, 0, 1; about half of the PC cells
(42, 34, 183, 212, 245, 299) lie in forced windows, and 83, 115, 380, 462, 563, 607 hits lie in unforced windows. X4:
the bookkeeping of Prop. D for `K = 23` (`L = 53 542 288 800`; part (ii) with `q = 31`, `s = 43`). X5 (F3 calibration): for odd non-squares `n < 20 000`,
with cells restricted to `gcd(x, n) = 1` and `R = D(nx) mod k`, every `n` has a hit, an FC cell and a PC cell.

## 6. Falsifier table and FRONTIER §4 screens

| screen | status of this note |
|---|---|
| **F1 odd squares** | For the two-layer box `{1, n}D(x)`, `n = m²`, `gcd(x, m) = 1`, every certificate fails at one named step: the box lies in `ker(·/k)` (Cor. 3.2), so `|R| ≤ φ(k)/2`, `R·R ⊂ ker`, `N⁺ ≥ 2τ²/φ(k)`, and P2 with `n` as a single generator of cap 1 fails at `H = ker(·/k)`. V4a. For `D(nx)` with the proper divisors of `n` nothing is claimed and T1 does not apply (mixed solutions such as `4/9 = 1/4 + 1/6 + 1/36`). Lemma GP needs a forced window `(n/k) = −1`, which does not exist for a square `n`. Theorem M and Prop. D are statements about primes. |
| **F2 numerator 8** | Lemmas 1, C, Z, Theorem B, P1, FC, E, P2 are implications "certificate at `x` ⟹ solution at `x`", valid for every numerator, and assert no existence; Lemma 3 needs `4 ∣ M`; Lemma GP needs `ε(x) = −1`, which for a general numerator is `ε(p)ε(M) = −1`, not `(p/k) = −1` (§4A). No certificate exists at 8/3, 8/11, 8/17, 8/131, 8/241 (V5; all five have no PC and no FC cell, exhaustively). Theorem M and Cor. M1 are numerator-uniform but are upper bounds for the *number* of failing primes, so they prove nothing false at these five. The numerator-4 statements "PC except at four primes" and "FC everywhere" are finite censuses, and both conjectures of §7 are false for numerator 8: PC⁽⁸⁾ fails at 231 primes ≤ 2·10⁷ (91 of them above the cutoff 5 410 441 of PC⁺, last 19 991 329) and FC⁽⁸⁾ at 22 (last 18 476 641), exhaustively in `k`; this refutes the transported conjectures, not every eventual version. Numerator 8 differs from 4 in two ways: the admissible `k` are `≡ −p` mod 8 instead of mod 4, and at a common `k` the divisor set shrinks, `x₈ = x₄/2` (at `p = 17`, `k = 7`: `x₄ = 6` gives five residues and a hit, `x₈ = 3` gives `{1, 2, 3}` and a miss). Nothing is asserted about the C-even (★) sub-line or pure numerator-8 Type II. |
| **F3 composites** | No positivity statement is made at composites. Lemma 3, Cor. 3.2 and V6 are statements about odd `n`; calibration: the `ab ∣ x` object has the single odd non-square zero 4545 below 2·10⁵ (V6), which does not obstruct full composite ES. With cells restricted to `gcd(x, n) = 1` and the full `D(nx)`, every odd non-square `n < 20 000` (4545 and 105 included) has a PC cell (X5); the conjectures of §7 are stated for primes only. |
| **F4 hard primes** | All 14 (★)-zero primes and all listed hard primes have hits (V7) and PC certificates (§5.2); so do the item-14 fixtures 193, 66 529, 5 101 441 (least PC `k` = 7, 31, 19). These are tests of the full divisor set, not rescues on a zero line. 87 481, 944 329, 1 915 201, 5 410 441 are test inputs for arguments whose output is `|D(px) mod k| > φ(k)/2` — not for growth arguments in general (FC holds there). Round 2: no prime without an FC cell among all odd primes ≤ 10¹¹, the Mordell-class primes ≤ 10¹², the 61 759 primes of the two `lqnr` families below 10¹⁴ (least non-residue ≥ 83), and 795 distinct CRT-built primes below 2⁶² with least non-residue ≥ 47 (§5.2, §5.4). The square-class and CRT experiments give no near-square theorem and no thin-family transfer. |
| **B2 tied modulus (§4 item 4)** | Not broken. `|R|`, `|R·R|`, `N⁺` and the P2 sums are functions of the residues mod `k`, with caps, of the prime factors of the single integer `p + k` and of `p mod k`; no theorem controls them at even one `k`. |
| items 5–7 | `p` is fixed in every lemma of §§1–4 and in Lemma GP; Theorem M and Cor. M1 average over `p` (B6: they are almost-all statements and say nothing at a prescribed prime); the sample statistics are measurements; no asymptotic and no lower-tail bound is claimed. |
| item 8 | P1 through divisors below `k`, Lemma GP through small prime factors, and Lemma S are congruence-plus-shape conditions for fixed `d`; they inherit B1. |
| item 9 | PC and FC replace "the class `−1`" by a cardinality; a quadratic sign or generation of the group does not establish either (Theorem B). |
| item 10 | Different `x = (p + k)/4` share only primes dividing `(k − k′)/4` (apart from the common generator `p` of `px`); nothing is pooled. |
| items 11, 17 | Lemma E is an inequality between weighted pair counts, not a transfer of signed solutions; P1 uses distinct residues. Consistent with both items. |
| items 12, 13, 18, 19 | No relaxation or transport (Lemma 1 builds actual positive integers), no BM, logic or torsor claim. |

## 7. Assessment

1. *Where growth can enter.* A hit is `−px ∈ R·R`. Additive statistics of `R mod k` are not what is needed; product
   growth of the divisor box in `(ℤ/k)^×` is, and its sharp endpoints are `|R| > φ(k)/2` and `|R·R| = φ(k)`. Kneser's
   theorem gives such growth only from knowledge of the classes and caps of the prime factors (P2), in the worst case
   with about `φ(k)/2` of them. Nothing here proves either endpoint at a single new prime.
2. *Choosing `x`.* `k` is tied to `x`. For a fixed `d`, divisor-richness through `d ∣ x` is a congruence condition on
   `p` (Lemma S). For counting certificates the divisor bound gives only `k ≤ exp(O(log p/log log p))`, and this
   cannot be improved to a polylogarithmic cut-off through `τ` alone: for primes in suitable classes mod `4d`, `d` a
   product of `r` primes, one has `k = 3^r`, `log p = O(r log r)` and `τ(px)²/φ(k) → ∞` (R1 review, finding 4). This
   says nothing about the size of the least successful window.
3. *Simultaneity over `x`.* Different `x` live in different groups. Two things are available. (a) Lemma E can be
   summed over `x`; it would need an upper bound for colliding divisor pairs below twice the density value at one `x`,
   which is sufficient but not necessary, and which fails at squares. (b) The fixed-window sieve (Theorem M, after
   `POINTWISE_XWIN`): failure in `J` prescribed windows forces the prime factors of `J` shifted values `p + k_j` into
   half of the classes mod `k_j`. This bounds the *number* of such primes; with `WORD_SIGN` §5 it gives PC outside a
   set of size `O(X·2^{−K})` on each Mordell class. None of this is pointwise.
4. *The other direction.* Single windows fail on the scale `X/(log X)^{3/2}` (`POINTWISE_WINDOW`, `EXTREME`), and
   conditionally on Dickson the least FC window is finite and unbounded (Prop. D). The largest least FC window found
   is 167 (`p = 10 848 758 761`); the largest least hit window known is 127. No prime at which FC fails in every window
   was found, and the natural candidates (large least non-residue) still have FC cells at `k ≤ 127` (§5.4).

**Conjectures (CONJECTURE; evidence §5.2, §5.4, §5.5; offered for triage, not proposed as STATUS targets).**
* **FC⁺.** For every odd prime `p` there is an integer `x ∈ (p/4, 3p/4]` such that the divisors of `(px)²` meet every
  unit class modulo `4x − p`.
* **PC⁺.** For every prime `p > 5 410 441` there is an integer `x ∈ (p/4, 3p/4]` with `|D(px) mod (4x − p)| > φ(4x − p)/2`.

Each implies ES at the primes it covers (Lemma FC, P1). Screens: both fail at odd squares for the box `{1, n}D(x)`
(Cor. 3.2); both are false for numerator 8 (22 exceptions, resp. 91 above the cutoff, ≤ 2·10⁷), so a proof must use the numerator 4
through the density of windows and the size of `x`, or carry a threshold; neither is a statement about one fixed line,
and neither breaks B2 — a proof would have to control the classes mod `k` of the prime factors of some `p + k`.
Caveat (Assessment): no validated heuristic supports either conjecture; the censuses are the only support, and the
exceptional set of PC could still be infinite. (A Poisson comparison in the R2 draft was withdrawn: it used a mean
measured on a different population and window range, and independent cells would not be Poisson anyway.) FC cells
are about 1.5–1.8 times as frequent as PC cells in the same windows (§5.3, §5.5).

**Proposed master-file text (for the orchestrator; not applied).** One line for FRONTIER §6, to be merged with the
existing `Z61_PIGEON` entry if there is one: *Full divisor-residue certificates on `D(px) mod (4x−p)` (z84,
`notes/z84/SUMPROD_EXPAND.md`; PROVED + CERTIFIED): `EC ⟹ PC ⟹ FC ⟹ hit`, PC: `|R| > φ(k)/2`, FC: `R·R = (ℤ/k)^×`; both
thresholds are sharp (misses with `|R| = φ(k)/2`, `|R·R| = φ(k) − 1`, `⟨R⟩` full, at `𝔐`-primes). With the Type I
generator `p`, PC fails at exactly 87 481, 944 329, 1 915 201, 5 410 441 among odd primes ≤ 10¹¹ and `𝔐`-primes ≤ 10¹²;
FC at none there, nor at two families of 61 759 primes < 10¹⁴ with least non-residue ≥ 83; numerator 8: 231 resp. 22
failures ≤ 2·10⁷. The fixed-window bound `≪ X/(log X)^{1+J/2}` of `POINTWISE_XWIN` Thm 1.2 holds for the larger event
"PC fails in `J` windows". Sufficient tests only; no pointwise growth is proved; independent-check coverage: three
engines to 10⁸ / 1.9·10⁹ (PC), one C engine beyond, with cross-lab spot checks (R2 review).* No FRONTIER §4 item, no
new barrier and no new single-window problem is proposed. The
census could also be weighed for STATUS §1F if the `Z61_PIGEON` census is listed there (AGENTS §3: a census reaches
§1F only if it extends a listed one).

## 8. Replay

```
uv run --offline --no-project python -B scripts/z84_sumprod_expand_verify.py        # ~40 s  -> verify.txt
uv run --offline --no-project python -B scripts/z84_sumprod_expand_extremal.py      # ~2 s   -> extremal.txt
uv run --offline --no-project python -B scripts/z84_sumprod_expand_stats.py         # ~25 s  -> stats_*.{tsv,txt}
uv run --offline --no-project python -B scripts/z84_sumprod_expand_census.py all 1e8 4        # ~4 min
uv run --offline --no-project python -B scripts/z84_sumprod_expand_census.py mordell 1.9e9 4  # ~5 min
uv run --offline --no-project python -B scripts/z84_sumprod_expand_census.py all 2e7 8        # ~3 min
uv run --offline --no-project python -B scripts/z84_sumprod_expand_census.py list 0 4
uv run --offline --no-project python -B scripts/z84_sumprod_expand_census.py sample 1e18 4
# Round 2 (C engine; delete /tmp/z84_fc afterwards)
cc -O3 -std=c11 -Wall -Wextra -Werror scripts/z84_sumprod_expand_fc.c -o /tmp/z84_fc
/tmp/z84_fc census 4 3 1e10 all                         # 82 s  -> r2/fc_census_all_3_1e10.txt
/tmp/z84_fc census 4 10000000001 55000000000 all        # ~7 min; then 55000000001 100000000000
/tmp/z84_fc census 4 100000000001 250000000000 mordell  # ~15 min each; six chunks of 1.5e11 up to 1e12
/tmp/z84_fc census 8 3 20000000 all                     # numerator-8 control
/tmp/z84_fc count 4 3 100000000 2000 mordell            # ~2 min -> r2/fc_count_mordell_1e8_k2000.txt
for f in fixed one43 crt43 crt47; do uv run --offline --no-project python -B scripts/z84_sumprod_expand_adversarial.py $f \
   | /tmp/z84_fc list 4 20000 > data/z84/sumprod_expand/r2/fc_list_$f.txt; done
/tmp/z84_fc lqnr 3 10000000000000 79 | /tmp/z84_fc list 4 20000 \
   | uv run --offline --no-project python -B scripts/z84_sumprod_expand_adversarial.py summarize   # -> fc_list_lqnr79_summary.txt
/tmp/z84_fc lqnr 10000000000001 100000000000000 97 | /tmp/z84_fc list 4 20000 | ... summarize  # ~25 min -> fc_list_lqnr97_summary.txt
uv run --offline --no-project python -B scripts/z84_sumprod_expand_r2.py                       # X1-X5 -> r2/r2_checks.txt
c++ -O3 -std=c++17 scripts/z84_sumprod_r1_crosscheck.cpp -o /tmp/z84-pc-check && timeout 900 /tmp/z84-pc-check   # reviewer's engine, ~8 min
```

## 9. Review log (GPT-Astra, cross-lab; reviews archived verbatim)

### R1

Verdict: request changes. Dispositions, by finding of `data/z84/xreview/REVIEW_SUMPROD_EXPAND_R1_ASTRA.md`:

1. *"Nothing below pigeonhole" was false.* Accepted. The R1 note claimed that no growth/Fourier/energy hypothesis below
   `|R| > φ(k)/2` forces a hit. Withdrawn; Theorem B is now scoped to cardinality and to the properties of its two
   extremal sets at stated thresholds; Lemma C and the certificate FC were added (and censused); Lemma Z's reading was
   corrected; prior art is attributed; triage lowered from BARRIER-SCOPED to DATA.
2. *Strict inequality at all hits of the exceptional primes was false.* Accepted; `≤`, with the two equality hits; V8
   now lists equality cells of both kinds.
3. *EC is stronger than PC; "equivalently" and the sieve reading were unjustified.* Accepted; chain stated and
   asserted; "divisor pairs" wording; the `≍ log p` fit and the Brun–Titchmarsh sentence removed.
4. *Polylogarithmic cut-off.* Accepted; §7 item 2 rewritten.
5. *F1/F2/F3 objects.* Accepted; table rewritten (`{1, n}D(x)` vs `D(nx)`; Lemma 3 needs `4 ∣ M`; `x₈ = x₄/2`; 8/3;
   composite scope).
* Proof audit items: accepted (□+1 wording; unit-gcd hypothesis; `(p/k)` derivation; B(a) by contradiction; `k ≥ 7`
  in Theorem B; translates; kernel verified rather than inferred; odd prime powers; fixed caps; `h` odd; `k = 1`;
  totient bound and fixed-menu scope in Lemma S; single-generator sentence).
* Script items: accepted (13-base Miller–Rabin with range assertion; all expectations in `verify.py` asserted before the
  transcript is written; exact-integer Lemma E assertion; P2-only cells counted; mode/numerator/limit validation and
  sample-interval check in `census.py` and `stats.py`; "independent" removed where the factor routine is shared).
* Export advice: accepted; the blanket FRONTIER §4 item-14 proposal is dropped.

Process note: the reviewer subagent wrote the review file itself and also committed its checker as
`scripts/z84_sumprod_r1_crosscheck.cpp`, a path outside this lane's `scripts/z84_sumprod_expand_*` pattern. It is left
in place and unmodified, because the verbatim review cites it by that path and by output hash; whether to rename it is
for the orchestrator.

### R2

Verdict: request changes; the numerator-4 census and Theorem M were confirmed (including an independent
re-enumeration to 10⁸, of numerator 8, and of both `lqnr` families). Dispositions, by finding of
`data/z84/xreview/REVIEW_SUMPROD_EXPAND_R2_ASTRA.md`:

1. *Prior art for window failures and for the sieve bound.* Accepted. §4A now presents Theorem M as the PC form of
   `POINTWISE_XWIN` Thm 1.2, quotes the single-window lower bounds (`POINTWISE_WINDOW` W1, `EXTREME` Thm I), records
   that Cor. M1 is superseded by `WORD_SIGN` §5, and drops the "not settled here" sentence and the Vaughan-only
   comparison; the character/Parseval remark is quoted.
2. *Lemma GP.* Accepted: hypothesis `ε(x) = −1`; exactness remark; X3 described as the small-divisor form; the false
   sentence about factors above `k` removed (`p = 577` example); numerator-8 counterexample recorded in §4A and F2.
3. *818 rows vs 795 primes; `lqnr` not exhaustive for "least non-residue ≥ 83".* Accepted; counts corrected, X2
   asserts 795.
4. *Prop. D and a finite least FC window.* Accepted; part (ii) added with the reviewer's construction (X4), and the
   `K ≪ log p` remark corrected.
5. *Poisson comparison.* Accepted; withdrawn. The numerator-8 count above the PC⁺ cutoff (91) is stated.
6. *Remnants of the R1 overstatement.* Accepted; the three sentences are corrected (`p = 3313` example added).
* Proof-audit items: accepted (`J = ⌈2A⌉` and the trivial window in M1; "index at most `D`"; row 2 of `WORD_SIGN` is not
  a window; citations pinned to `main` at `c588c52c4`; `CAP_BOUNDED` / `POINTWISE_SIZE` credited; `⌊3·HI/4⌋ + 1`).
* Script items: accepted. C engine: `lqnr` rejects `Y < 17`; integer arguments, ranges and list lines are validated;
  the numerator-8 histogram bin is labelled "other `k < 35`". `r2.py`: populations regenerated rather than read from
  the transcript, quoted numbers asserted, transcript written last. Summariser rejects truncated or inconsistent
  input. `stats_per_prime.tsv`: column renamed `sum_Nplus_offdiag`.
* Export advice: accepted; no new barrier and no single-window open problem is proposed.

