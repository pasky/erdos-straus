Result: In the divisor-sumset form of ES the target 0 is a purely multiplicative condition (`−1 ∈ D/D`), so no size, doubling, Fourier-uniformity or generation hypothesis on `D(px) mod (4x−p)` below the pigeonhole bound `|D(px) mod k| > φ(k)/2` forces a solution (sharp; realised at Mordell-class primes); the pigeonhole statement PC certifies ES at every odd prime ≤ 10⁸ except 87 481, 944 329, 1 915 201, 5 410 441, and no proof of ES is obtained.            Label: PROVED (rel. Kneser's theorem; Lemmas 1–3, Z, Theorem B, P1, E, P2, S) + CERTIFIED (censuses §5, one Python engine; exhaustiveness in k rel. Rosser–Schoenfeld) + Assessment (§7)
Scope: Claimed: the exact lemmas of §§1–4 for odd n / primes p; the no-go of Theorem B for the stated hypothesis class at a single x; the finite censuses of §5. NOT claimed: ES, ES for large p, PC for all large p, any statement at composites, any barrier for arguments that use the actual residues of the prime factors of p+k modulo k (that is B2, untouched).
Review: cross-model (data/z84/xreview/REVIEW_SUMPROD_EXPAND_R1_ASTRA.md)
Triage: BARRIER-SCOPED (with METHOD-CX primes and DATA)
STATUS delta: none

# z84 lane 6 — sum-product / divisor-sumset expansion at `0 ∈ D(px)+D(px) mod (4x−p)`

**No proof or disproof of ES is claimed.** The lane asked whether additive combinatorics (sum-product, expansion,
energy, Kneser, Fourier) applied to the divisor set `D(px)` modulo `k = 4x − p` can force a solution. Answer, in one
paragraph: the event `0 ∈ A + A` is `A ∩ (−A) ≠ ∅`, which does not see the additive structure of `ℤ/k` at all; the sharp
universal sufficient condition is the pigeonhole bound; that bound is attained without a solution by `QR_k` (the T1 shape)
and by half-progressions that generate the whole group, and both occur for real `(p, x)` with `p` in the Mordell classes.
What survives is a strictly stronger, purely counting statement **PC** (more than half of all unit classes are divisor
residues), which holds at all but four primes ≤ 10⁸, and an exact energy inequality relating positive and signed
solutions. Neither moves B2.

Notation: `D(m)` = positive divisors; `R(m; k) = {d mod k : d ∣ m}`; a **hit** at `x` means `0 ∈ R + R (mod k)` for the
relevant residue set. `𝔐 = {1, 121, 169, 289, 361, 529} mod 840`. Scripts: `scripts/z84_sumprod_expand_{lib,verify,stats,
extremal,census}.py`; data: `data/z84/sumprod_expand/`.

## 1. Exact equivalences (PROVED; replay V1, V2)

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
least denominator `x` satisfies `1/x < 4/p ≤ 3/x`. ∎

Since `gcd(k, px) = 1`, a hit `(a, b)` may be divided by `gcd(a, b)`; so at primes one may take `gcd(a, b) = 1`,
`ab ∣ px`. For Type II, `x = abc`, `a + b = mk` is `mp + a + b = 4abcm` (ET (2.15)), i.e. `(4acm − 1)(4bcm − 1) = 4cm²p + 1`.
At composite `n` the reduction fails when `gcd(a, b)` meets `n`: the object "`a, b ∣ x`" has no odd non-square zero below
2·10⁵, whereas "`ab ∣ x`" (= `N_II`) has exactly 4545 there (V6).

**Correction to the lane brief (T1 algebra).** With `g = gcd(a, b)`, `a = ga′`, `b = gb′`, `x = gca′b′`, `a′ + b′ = m₀k`
and `G = gcm₀`, the identity is

  `(4Ga′ − 1)(4Gb′ − 1) = 4gc·m₀²·n + 1`,

not `(2gcm₀)²n + 1`; the two agree iff `gc = 1` (V4b: 12 323 Type II solutions of primes `p < 2000`; the first form holds
in all, the brief's in exactly the 1 486 with `gc = 1`). At `n = m²` the right side is `gc·(2m₀m)² + 1`, which is not of
the shape □ + 1, so "odd divisors of □ + 1 are ≡ 1 (4)" does not apply. The correct reason is the Jacobi symbol
`(−gc/·)` (FRONTIER §4 item 1, kernel form), or Lemma 3 below, which needs no parametrisation.

## 2. Character transfer and T1 (PROVED; replay V3, V4a)

**Lemma 3.** Let `n` be odd, `x` an integer with `k = 4x − n > 0` and `gcd(x, n) = 1`, and `n* = (−1)^{(n−1)/2} n`. Then
for every `a ∣ x`: `(a/k) = (n*/a)` (Jacobi on the left, Kronecker on the right).
*Proof.* Both sides are multiplicative in `a`. For an odd prime `ℓ ∣ x`: `k ≡ −n (mod ℓ)` and `k ≡ −n (mod 4)`. If
`n ≡ 1 (4)` then `k ≡ 3 (4)` and `(ℓ/k) = (k/ℓ)(−1/ℓ) = (−k/ℓ) = (n/ℓ)`; if `n ≡ 3 (4)` then `k ≡ 1 (4)` and
`(ℓ/k) = (k/ℓ) = (−n/ℓ)`. For `ℓ = 2`: `k ≡ −n (mod 8)`, so `(2/k) = 1` iff `n ≡ ±1 (8)` iff `n* ≡ 1 (8)`. ∎

**Corollary 3.1 (sign rule).** Let `p ≡ 1 (4)` be prime, `ε = (·/k)`; then `ε(−1) = −1`, `ε(a) = (a/p)` for `a ∣ x`, and
`ε(p) = (x/p)`. Hence for `a, b ∈ D(px)`: `a ≡ b (k)` forces `ε(a) = ε(b)` and `a ≡ −b (k)` forces `ε(a) = −ε(b)`.
A hit at `x` is exactly a pair with `a ≡ ±b (mod k)` and `ε(a) ≠ ε(b)`.

**Corollary 3.2 (T1 in this language).** If `n = m²` is an odd square and `gcd(x, m) = 1`, then `{1, n}·D(x) ⊂ ker ε`
while `−1 ∉ ker ε`; so `0 ∉ {1, n}D(x) + {1, n}D(x) (mod k)`. (V4a: 1 051 432 pairs `(m, x)`, `m < 250`, no hit.)

## 3. The target 0 is blind to additive structure (PROVED; replay `extremal.py`)

**Lemma Z.** For `A ⊂ G = (ℤ/k)^×`: `0 ∈ A + A ⟺ A ∩ (−A) ≠ ∅ ⟺ −1 ∈ A·A⁻¹`. Consequently, for every automorphism
`σ` of the abstract group `G` with `σ(−1) = −1`, `A` hits iff `σ(A)` hits, and `σ` maps the divisor box of generators
`(ℓᵢ)` and caps `(vᵢ)` to the box of `(σℓᵢ)` with the same caps. If `G` is cyclic (e.g. `k` a prime power) every
automorphism `a ↦ a^u`, `gcd(u, φ(k)) = 1`, qualifies.

So the hit predicate is a function of the `Aut(G, −1)`-orbit of the tuple `(ℓ mod k)_{ℓ ∣ px}`. Additive statistics are
not functions of that orbit (Part C: along the 20 power maps of the `k = 67` example below, `max_t |Â(t)|/√k` ranges over
0.79–1.17 while the hit status is constant), so they can only enter through which classes the primes occupy.
This is where sum-product stops: sum-product theorems produce *nonzero* or *generic* targets from growth; here the single
target is the unique one whose representation count `|A ∩ −A|` is not an additive statistic.

**Theorem B (the pigeonhole bound is the only universal threshold).** Let `k ≡ 3 (mod 4)` be a prime, `h = (k−1)/2`,
`g` a primitive root, `QR_k` the squares and `HB_k = {g^j : 0 ≤ j < h}`.
* (a) Any `A ⊂ (ℤ/k)^×` (any `k ≥ 3`) with `|A| > φ(k)/2` hits.
* (b) `|QR_k| = |HB_k| = h = φ(k)/2` and neither hits. `QR_k` is a subgroup; `HB_k` generates `𝔽_k^×`, contains
  non-residues, and `|HB_k·HB_k| = 2h − 1 < 2|HB_k|`.
* (c) For `t ≢ 0`: `|Σ_{a∈QR_k} e(ta/k)| ≤ (√k + 1)/2` and, for `k ≥ 7`, `|Σ_{a∈HB_k} e(ta/k)| ≤ 1 + √k(1 + ½ ln k)`.
* (d) `QR_k + QR_k ⊇ 𝔽_k^×` for `k ≥ 7`: `c ≠ 0` has `(k − 1 − 2(c/k))/4` representations.

Hence no hypothesis on `A ⊂ (ℤ/k)^×` that holds for `QR_k` and `HB_k` — cardinality up to `φ(k)/2`, multiplicative
doubling ≤ 2, square-root additive Fourier uniformity, `A + A ⊇ 𝔽_k^×`, and (for `HB_k`) generation of the full group and
presence of non-residues — implies `0 ∈ A + A`.

*Proof.* (a) `a ≢ −a` for units when `k ≥ 3`, and `A`, `−A` are disjoint subsets of a set of size `φ(k)`. (b) `−1 = g^h`
is a non-residue, and `g^i·g^{−j} = g^h` needs `|i − j| = h`. (c) For `QR_k` the sum is `½((t/k)τ − 1)` with `|τ| = √k`.
For `HB_k` expand the indicator in multiplicative characters: the sum is `(k−1)^{−1} Σ_χ c_χ G(χ, t)` with
`|G(χ, t)| = √k` (`χ ≠ χ₀`), `G(χ₀, t) = −1`, `c_{χ₀} = h`, and for `χ(g) = e(s/(k−1))`, `s ≠ 0`:
`|c_χ| = |sin(πs/2)|/|sin(πs/2h)|`, which is 0 for even `s` and ≤ `h/min(s, 2h−s)` for odd `s`; summing over odd
`s ∈ [1, 2h−1]` with `Σ_{s odd ≤ h} 1/s ≤ 1 + ½ ln h` gives `|Σ| ≤ ½ + √k(1 + ½ ln h) + √k/(2h)`. (d) `¼ Σ_{a ≠ 0, c}(1 + χ(a))(1 + χ(c − a)) = ¼(k − 2 − 2χ(c) − χ(−1))`. ∎

Numerically (Part A, `k ∈ {7, …, 2003}`) `max_t |Â(t)|/√k` is 0.50–0.54 for `QR_k` and 0.85–1.05 for `HB_k`, and
`HB_k + HB_k ⊇ 𝔽_k^×` for the listed `k ≥ 11`.

**Realisation inside the ES family (CERTIFIED, Part B).** Both extremal shapes occur as `R(px; k)` for primes `p ∈ 𝔐`:
* *Constructed, half-box.* `p = 21 156 407 699 281 ≡ 1 (840)`, `k = 67`, `x = (p + 67)/4 = 197·887·859·211·167`: the 64
  divisors of `px` occupy exactly 33 = `φ(67)/2` classes, the prime factors of `px` generate `(ℤ/67)^×`, 197 is a
  non-residue mod `p`, and there is no hit. 48 such examples for `k = 67` and 2 for `k = 19`
  (`p = 25 938 529`, `x = 281·491·47`) were found and verified directly.
* *Natural, T1 shape.* `p = 87 481`: `|R(px; k)| = φ(k)/2` with no hit at `k = 3, 7, 11, 19, 35, 71` (V8); the least
  prime non-residue of 87 481 is 29.
* In the §5 samples the largest value of `ρ := |R(px; k)|/(φ(k)/2)` among non-hitting cells with `−1 ∈ ⟨R⟩` is exactly 1
  in every group of primes (10⁹ … 10¹⁸, the (★)-zeros, the hard primes).

So a proof step of the form "`D(px) mod k` is large / expanding / equidistributed-looking, hence `0 ∈ D + D`" is false
at these `(p, x)` unless its hypothesis implies `ρ > 1`.

## 4. What survives: pigeonhole, energy, Kneser (PROVED)

Throughout `p` is prime, `x > p/4`, `p ∤ x`, `k = 4x − p ≥ 3`, `R = R(px; k)`, `τ = τ(px) = 2τ(x)`.

**Lemma P1 (pigeonhole).** If `|R| > φ(k)/2` then `x` is a hit. In particular this holds if `px` has more than `φ(k)/2`
divisors below `k`. (Theorem B(a); divisors below `k` are distinct residues.)

P1 counts *distinct residues*, not divisors. `τ > φ(k)/2` alone yields only `a ≡ ±b` with `a ≠ b`, i.e. a positive
**or** a signed solution `4/p = 1/x + 1/y − 1/z` (`a − b = mk`, `y = mpx/a`, `z = mpx/b`), in agreement with FRONTIER §4
item 17.

**Lemma E (energy inequality).** Let `N⁻ = #{(a, b) ∈ D(px)² : a ≡ −b (k)}` and
`N⁺ = #{(a, b) ∈ D(px)² : a ≡ b (k)}` (ordered pairs; `N⁺ ≥ τ` from the diagonal). Then

  `N⁻ + N⁺ ≥ 2τ²/φ(k)`,  with equality iff `D(px)` is equidistributed over `(ℤ/k)^×/{±1}`.

*Proof.* Let `F(c)` be the number of divisors in the class `c ∈ (ℤ/k)^×/{±1}`. Then `Σ F = τ`, `Σ F² = N⁺ + N⁻`
(`a ≡ b` and `a ≡ −b` exclude each other), and Cauchy–Schwarz over `φ(k)/2` classes. ∎

So `x` is a hit as soon as `N⁺(x) < 2τ²/φ(k)` (**EC**; weaker than P1 by Cauchy–Schwarz). The off-diagonal part of `N⁺`
counts signed solutions at `x`. At an odd square (Cor. 3.2, with `D(px)` replaced by `{1, n}D(x)`) `N⁻ = 0`, hence
`N⁺ ≥ 2τ²/φ(k)`: **T1 implies that every admissible `x` carries at least twice the density value `τ²/φ(k)` of colliding
divisor pairs.** Proving ES through Lemma E therefore
needs, at one `x`, an *upper* bound for signed solutions with a constant below the index 2 of `ker ε` — the same
factor-2 loss as in an upper-bound sieve (Assessment; compare Brun–Titchmarsh's constant 2).

**Proposition P2 (Kneser certificate).** Write `px = ∏ ℓᵢ^{vᵢ}` and `G = (ℤ/k)^×`. Suppose that for every subgroup
`H ≤ G` with `−1 ∉ H`

  `Σᵢ (min(ord_{G/H}(ℓᵢ), 2vᵢ + 1) − 1) ≥ [G : H] − 1`.

Then `x` is a hit.
*Proof.* `T = R·R⁻¹ = ∏ Aᵢ`, `Aᵢ = {ℓᵢ^j : |j| ≤ vᵢ}`. Let `H = Stab(T)`; `1 ∈ T` gives `H ⊂ T`. If `−1 ∉ T` then
`−1 ∉ H` and `T` misses the coset `−H`, so `|T| ≤ |G| − |H|`, while Kneser's theorem gives
`|T| ≥ Σ|AᵢH| − (r − 1)|H|` and `|AᵢH|/|H| = min(ord_{G/H}(ℓᵢ), 2vᵢ + 1)`. This contradicts the hypothesis at `H`. ∎

Sharp as a statement about boxes: for one generator `ℓ` of a cyclic `G` with cap `v`, `2v = |G| − 2`, the sum at
`H = 1` is `[G:1] − 2` and `T` misses exactly `−1`. For a prime `k = 2h + 1` with `h` prime the only subgroups without
`−1` are `1` and `QR_k`, and for squarefree `px` without a prime factor `≡ −1 (k)` P2 reads: some prime factor of `px` is
a non-residue mod `k`, and at least `h` prime factors are `≢ 1 (k)`. P2 is stronger than P1 only in the trivial case
`R = −R`: if `R ≠ −R` and the hypothesis of P2 holds, then `H₀ = Stab(R)` does not contain `−1`, and Kneser for
`R = ∏{1, ℓᵢ, …, ℓᵢ^{vᵢ}}` with `min(o, v+1) − 1 ≥ ½(min(o, 2v+1) − 1)` gives
`|R| ≥ |H₀|(1 + ½([G:H₀] − 1)) > φ(k)/2`. (All 240 P2-certified cells of §5.3 have `ρ > 1`; asserted in `stats.py`.)

**Lemma S (smooth-`x` budget).** `d ∣ x` iff `k ≡ −p (mod 4d)`; the least such `k` is `k₀(d) = (−p) mod 4d`. A P1
certificate that uses only the divisors of `d` needs some `k ≡ −p (mod 4d)` with `φ(k) < 2τ(d)`. For fixed `d` the set
`K_d = {k : φ(k) < 2τ(d)}` is finite, of size `O(τ(d) log log τ(d))`, and each `k ∈ K_d` corresponds to the single class
`p ≡ −k (mod 4d)`; so this is a congruence condition on `p` met by `O(τ(d) log log τ(d))` of the `4d` classes.

So "choose `x` smooth" is not free: the divisor-richness `τ(d)` is paid for by `k ≳ d` unless `p` lies in a prescribed
class mod `4d`, and conditions of that kind are a congruence menu (B1). Likewise small `λ(k)` does not help: a hit needs
`−1` in a box with caps `v_ℓ(px)`, and a single prime `ℓ` supplies `−1 ∈ ⟨ℓ⟩` only with `v_ℓ(x) ≥ ord_k(ℓ)/2`.

**Definition (PC).** `PC(p)`: there is an integer `x ∈ (p/4, 3p/4]` with `|R(px; 4x − p)| > φ(4x − p)/2`. By P1,
`PC(p) ⟹ ES(p)`. PC is finite to decide and needs only small `k`: a certificate requires `φ(k) < 2τ(px) = 4τ(x)`.

**Anatomy (PROVED implications).** If ES failed at a prime `p`, then for every `x ∈ (p/4, 3p/4]`:
`|R(px; k)| ≤ φ(k)/2`; `px` has at most `φ(k)/2` divisors below `k`; `N⁺(x) ≥ 2τ(px)²/φ(k)`; and some subgroup
`H ∌ −1` of `(ℤ/k)^×` violates the inequality of P2.

## 5. Data (CERTIFIED unless marked; one Python engine, `verify.py` V8 re-checks the exceptional primes independently)

**5.1 Calibration (`verify.txt`).** V1: literal search for `4/p`, `p < 300`, agrees with Lemma 2(i) on 4 136 pairs
`(p, x)`. V2: the classical criterion `d ∣ N²`, `d ≡ −N (k)` agrees with Lemmas 1–2 on 296 912 pairs (`p < 3000`),
both types. V3: Lemma 3 on 191 154 triples. V5: numerator 8 (`k = 8x − p`) has no hit at any `x` exactly for
`p ∈ {3, 11, 17, 131, 241}` among odd primes below 20 000. V7: least hitting `k` at the 14 (★)-zero primes (≤ 23) and the
hard primes; `3 153 419 441 929` has least `k = 127` (Type I), `3 189 177 846 574 333 650 961` has `k = 3`.

**5.2 PC census (`census_pc_*.txt`).** Exhaustive in `k` up to `kbound(p)` (19 000 for `p < 10⁸`, 35 000 for
`p < 1.9·10⁹`; beyond it `φ(k) ≥ 4·max τ`, using the exact maximum of `τ` below `2^{⌈log₂(3p/4)⌉}` and
Rosser–Schoenfeld's lower bound for `φ`).

| range | primes | without PC certificate |
|---|---|---|
| all odd primes ≤ 10⁸ | 5 761 454 | 4: **87 481, 944 329, 1 915 201, 5 410 441** |
| `p mod 840 ∈ 𝔐`, `p ≤ 1.9·10⁹` | 2 920 912 | the same 4 |
| 400 random `𝔐`-primes in each of `[10^e, 2·10^e)`, `e = 12, 15, 18` (`k ≤ 60 000`) | 1 200 | 0 |
| the 14 (★)-zero primes and the 10 hard primes | 24 | 0 (least certified `k ≤ 23`, except 191 at 3 153 419 441 929) |
| numerator 8, all odd primes ≤ 2·10⁷ | 1 270 606 | 231 (incl. 3, 11, 17, 131, 241; last 19 991 329) |

The four exceptional primes lie in `𝔐` (classes 121, 169, 1, 1), have least prime non-residue 29, 19, 11, 29, and have
ES solutions only through cells with `ρ < 1` (least hits at `k = 31, 47, 47, 31` with `|R| = 8, 22, 15, 14` against
`φ(k)/2 = 15, 23, 23, 15`). The largest least-certified `k` is 159 (`p = 35 350 561`) below 10⁸ and 251
(`p = 566 181 001`) in `𝔐` below 1.9·10⁹. EC (at `k ≤ 399`) fails in addition only at 196 561, 957 402 601 and
1 214 369 209 in these ranges.

Reading (Assessment). PC is a statement of strictly smaller expected multiplicity than ES: P1-certified cells
number about `0.6 log p` per prime in the samples of §5.3 (14, 18, 21, 25 per prime at `10⁹, 10¹², 10¹⁵, 10¹⁸` for
`k ≤ 399`), against an expected `(log p)²–(log p)³` hits over all `k`. Whether its exceptional set is finite is not decided here, and PC is
**not** proposed as a conjecture for all large `p`.

**5.3 Per-cell statistics (`stats_summary.txt`; `k ≡ 3 (4)`, `k ≤ 399`, 100 cells per prime).**

| group | primes | hits | `−1 ∈ ⟨R⟩` | P1-certified | max `ρ` at a miss with `−1 ∈ ⟨R⟩` | `ΣN⁻ / Σ(N⁺ − τ)` |
|---|---|---|---|---|---|---|
| (★)-zero primes | 14 | 249 | 763 | 78 | 1.000 | 0.37 |
| hard primes | 10 | 222 | 556 | 83 | 1.000 | 0.74 |
| `𝔐`, ≈10⁹ | 25 | 899 | 1681 | 358 | 1.000 | 0.90 |
| `𝔐`, ≈10¹² | 25 | 1023 | 1737 | 446 | 1.000 | 0.92 |
| `𝔐`, ≈10¹⁵ | 25 | 1176 | 1809 | 536 | 1.000 | 0.98 |
| `𝔐`, ≈10¹⁸ | 25 | 1273 | 1923 | 624 | 1.000 | 0.92 |

Between one third (10¹⁸) and two thirds ((★)-zeros) of the cells in which the generated group contains `−1` still
miss: the box, not the group, is the constraint (cap 0). Hit rates at prime and at composite `k` are comparable
(0.56 and 0.48 at 10¹⁸). Lemma E and the relation P2 ⟹ P1 (unless `R = −R`) are asserted on every cell.

## 6. Falsifier table and FRONTIER §4 screens

| screen | status of this note |
|---|---|
| **F1 odd squares** | Every certificate fails at `n = m²`, `gcd(x, m) = 1`, at one named step: `{1, n}D(x) ⊂ ker(·/k)` (Cor. 3.2), so `|R| ≤ φ(k)/2` (P1 never applies), `N⁺ ≥ 2τ²/φ(k)` (EC never applies), and `H = ker(·/k)` violates P2. V4a. |
| **F2 numerator 8** | Lemmas 1–3, Z, B, P1, E, P2, S are implications "certificate at `x` ⟹ solution at `x`", valid for every numerator, and assert no existence; at 8/11, 8/17, 8/131, 8/241 no certificate exists (V5; all four are in the numerator-8 no-PC list). The only numerator-4 statements are finite censuses. PC for numerator 8 fails at 231 primes ≤ 2·10⁷, still at 19 991 329, so nothing here is numerator-uniform; 4 enters only through the density of admissible `k` (`k ≡ −p` mod 4 rather than mod 8). |
| **F3 composites** | Nothing is claimed at composites. Calibration: the `ab ∣ x` object has the single odd non-square zero 4545 below 2·10⁵ (V6). |
| **F4 hard primes** | All 14 (★)-zero primes and all listed hard primes have hits (V7) and PC certificates (§5.2). New test primes for counting/expansion arguments: 87 481, 944 329, 1 915 201, 5 410 441 (ES true, PC false). |
| **B2 tied modulus (§4 item 4)** | Not broken. `|R(px; k)|`, `N⁺` and the P2 sums are functions of the residues mod `k` of the prime factors of the single integer `p + k`; no theorem controls them. |
| items 5–7 | `p` is fixed in every lemma; no asymptotic is claimed; the PC multiplicity is ≍ `log p` (Assessment), below the `(log p)²` ES main term. |
| item 8 | P1 through divisors below `k`, and Lemma S, are congruence-plus-shape conditions; they inherit B1. |
| item 9 | PC replaces "the class `−1`" by "more than half of all classes", which needs no class information but needs an upper bound for collisions with constant < 2 (Lemma E); T1 shows the constant 2 is attained. |
| items 11, 17 | Lemma E is an inequality between counts, not a transfer of individual signed solutions; P1 uses distinct residues. Consistent with both items. |

## 7. Assessment

1. *Sum-product has no purchase on this encoding.* The condition is `−1 ∈ D·D⁻¹` in the abstract group `(ℤ/k)^×`
   (Lemma Z). Growth, energy and Fourier statements about `D mod k` can at best give `|R| > φ(k)/2`, and Theorem B shows
   that nothing weaker suffices, with both extremal shapes present at Mordell-class primes.
2. *Choosing `x`.* `k` is tied to `x`. Divisor-rich `x` at small `k` is either a congruence condition on `p` (Lemma S) or
   an accident of the factorisation of `p + k`; for `k` beyond `(log p)^{O(1)}` one has `τ(px)² ≪ φ(k)` and no counting
   argument applies.
3. *Simultaneity over `x`.* Different `x` live in different groups `(ℤ/(4x − p))^×` and share only primes dividing
   differences of the `k`'s (FRONTIER §4 item 10). The one inequality that survives summation is Lemma E, which converts
   ES into an upper bound for signed solutions with a sharp constant; at squares that bound fails with equality-type
   behaviour.
4. *What would be new.* A pointwise upper bound `N⁺(x) < 2τ(px)²/φ(k)` at one `x`, or equivalently a reason why the
   divisor residues of some `p + k` are not confined to half of `(ℤ/k)^×/{±1}`-multiplicity. This is B2 with the class
   `−1` replaced by a factor-2 collision bound; it is not easier by any argument found here.

**Proposed master-file text (for the orchestrator; not applied).**
* FRONTIER §6, one line: *Divisor-sumset expansion / sum-product on `D(px) mod (4x−p)` (z84,
  `notes/z84/SUMPROD_EXPAND.md`; PROVED + CERTIFIED): the target 0 is `−1 ∈ D/D`, invariant under `Aut((ℤ/k)^×, −1)`;
  nothing below the pigeonhole bound `|D(px) mod k| > φ(k)/2` forces a hit (`QR_k`, half-progressions; realised at
  `𝔐`-primes), and the pigeonhole statement PC itself fails at 87 481, 944 329, 1 915 201, 5 410 441 (only failures among
  odd primes ≤ 10⁸ and `𝔐`-primes ≤ 1.9·10⁹).*
* FRONTIER §4 item 14, one clause: *a counting/expansion argument that outputs a solution from the number of distinct
  divisor classes must fail at 87 481, 944 329, 1 915 201 and 5 410 441.*

## 8. Replay

```
uv run --offline --no-project python -B scripts/z84_sumprod_expand_verify.py        # ~25 s  -> verify.txt
uv run --offline --no-project python -B scripts/z84_sumprod_expand_extremal.py      # ~1 s   -> extremal.txt
uv run --offline --no-project python -B scripts/z84_sumprod_expand_stats.py         # ~20 s  -> stats_*.{tsv,txt}
uv run --offline --no-project python -B scripts/z84_sumprod_expand_census.py all 1e8 4        # ~4 min
uv run --offline --no-project python -B scripts/z84_sumprod_expand_census.py mordell 1.9e9 4  # ~5 min
uv run --offline --no-project python -B scripts/z84_sumprod_expand_census.py all 2e7 8        # ~2 min
uv run --offline --no-project python -B scripts/z84_sumprod_expand_census.py list 0 4
uv run --offline --no-project python -B scripts/z84_sumprod_expand_census.py sample 1e18 4
```
