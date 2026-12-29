# Hostile cross-lab review B of `notes/z128/REMAINDER.md` at d4f97ec32 (Opus, reviewing Astra work)

**Verdict: ACCEPT-WITH-FIXES.** I checked the substance line by line and found it sound. The fixes are presentation and scope only; none changes a claimed exponent or label. **No CLAIMED proof of ES and no major flaw.** Triage: **RECORD**, repository only, ℓ-form of `K_gen` only. It replaces the number in the existing STATUS §1D sentence, with "cross-review owed" until the fixes are in. This review is the one other-lab review.

Diff reviewed: `752b47eba..d4f97ec32`, which touches only `notes/z128/REMAINDER.md` (+106 lines, new file). **There are no lane scripts or data**, so there was nothing to replay; my own replay is described in §4.

## 1. What I checked, in order

### §2.1 Energies (3): correct
* **Split-prime lists.** Fix primes l≠l′ in one of the three mod-4 lists. Then `t ↦ (−t/ll′)` is a nonprincipal character of period `ll′ ≤ 4Z²`. The second moment over `B<t≤2B` is `≤ BJ + J²·4Z²`, and Chebyshev gives `O(B/J+Z²)` exceptional t. That is `O(B^{3/4+o(1)})` at `Z=N=B^{1/4}`. ✓ The exceptions are independent of w and d. ✓
* **Root existence.** I re-derived `(m/b)=1` and `(wn/b)=1` from `(−b/m)=(−b/n)=1`, `m≡1`, `n≡−b (4)` and `(w/b)=−(−1/b)`, separately for `b≡1` and `b≡3 mod 4`. ✓
* **Radical-norm argument for `T₂(U)`, with `U={h x₀}`.**
  * A tuple is balanced iff each radical's signed coefficient is 0.
  * Balanced tuples come from two pairs (`O(M²H²)`, with `h` matched) or from one radical (`O(MH³) ≤ O(M²H²)` since `H≤M`). The patterns 3+1 and 2+1+1 are impossible. ✓
  * For an unbalanced tuple, the product over all 2⁴ sign choices is a nonzero rational integer of size `B^{O(1)}`. Every b at which the mod-b relation holds divides it: reduce at a prime of the multiquadratic field above b, which is unramified since `m<b`. So each tuple contributes O(1) primes. ✓
  * Hence `Σ_b T₂ ≪ B(HM)² + (HM)⁴`, and Markov finishes the proof. This needs `HM ≤ B^{1/2}`, and here `HM=B^{1/4−η/2}`, so there is a lot of room. ✓
  * Sublists (retained classes mod d, split primes only) have smaller energy, so no union bound over w or d is needed. ✓
* **`T₄(Y)`.** The common factor `√(w/4)` cancels. Balanced tuples number `O(N⁴)`, and `N⁸ = B·N⁴` exactly at `N=B^{1/4}`. ✓ The argument is the same as REMDESC §19.1's.

### §2.2 Bilinear bound (4) and the short interval: correct
* **Inequality (4), re-derived step by step.**
  * Hölder: `|W|⁴ ≤ |U|³ Σ_u|F(u)|⁴`.
  * Cauchy over the index Y⁴: `|W|⁸ ≤ |U|⁶|Y|⁴ Σ_{y⃗}|Σ_u e(uz)|²`.
  * Cauchy plus orthogonality on `Σ_a ν(a)Σ_z r(z)e(az)`, where ν counts U-differences and r counts the signed four-term Y-sums: the sum is `≤ √T₂(U)·√(b T₄(Y))`.
  * This gives exactly `(b T₂ T₄/(|U|⁴|Y|⁸))^{1/16}`. ✓
  * Unit weights `c_h = sgn S_h` pass through Hölder because they depend only on h. ✓
* **Margins (exact fractions, replayed).**
  * Including `d^{12}` and the log losses, the exponent is `−1/32 + (1.32/16)η = −1/32 + 0.0825η ≤ −1/32 + η/5` for every η>0. At `η=.001` it is `−12467/400000`.
  * Error/main ratio: `H·B^{−1/32+.0825η} = B^{−.4175η} → 0`. ✓
  * `ρH ≥ B^{η/2−η/100}/O(1)`, so the smooth tail `(ρH)^{1−j} = o(ρ)` for fixed `j ≫ 1/η`. ✓
* **Poisson and the bump.** The coefficients `≪_j ρ(1+ρ|h|)^{−j}` hold on `|h|≤b/2` since `ρb = R/(2d) → ∞`. ✓
* **Digit modulo d.** I checked the reduction `r = r* + 2d t`. It turns the condition into "`(x₀y₀ − r*/2)/d` lies in an interval of length `R/(2d)`", with scalar `λ = d^{-1}`. ✓ The conic `r²+bv²=c` mod q, with c a unit and `q|d`, `q∤b`, has a nonsingular point and lifts. ✓
* **Where the gain over REMDESC §19 comes from.** I re-derived the optimisation. Diagonal energies give saving `(HM)^{−1/8}` at `N=B^{1/4}`. Taking N larger gives no gain, because `T₄ ≈ N⁸/B` gives the same saving. The binding constraint is `H⁷ ≤ M`; balancing `R²/D = b²/(H²D)` against `bD` gives `H=B^{1/32}, M=B^{7/32}, D=B^{15/32}`, and `s ≈ B^{47/32}`. With `H=1`, the same calculation reproduces REMDESC's `M=B^{2/9}` and `53/36`. So the improvement comes exactly from moving the frequency sum inside the energy, together with the smooth bump in place of the `O(log b)` ℓ¹ norm. That matches the note's own account. ✓

### §2.3 Completing s: correct
* **Congruences.** I checked `s≡w` modulo 4, b and d separately; mod 4 it is `b/(−b) = −1`. ✓
* **The sieve.**
  * For `l ≤ B^{c₁}`, `l∤2bDd`, a quadratic in the progression index with nonzero leading coefficient `b(2Dd)²` removes at most two classes.
  * At primes of d no class is removed, since `s ≡ w` is a unit there.
  * `ω(3)=2<3` is admissible for the dimension-2 fundamental lemma. Level `B^{η/2}`, remainder `≪ B^{η/2}log B`. ✓
* **Common factors.** For `q | (r,v)` with `q > B^{c₁}`, `q ∤ 2Dd`, there are O(1/c₁) such q, each costing `O(B^{η−c₁}+1)`.
  * `q|d` cannot divide both r and v, since `r_d²+bv_d²` is a unit.
  * `q∈{m,n}` dividing both is harmless, since those primes split. ✓
* **Injectivity: `B^{o(1)}` pairs per s.**
  * I checked `g | s`, `s′ = s g₀/g²` integral, `v′` a unit mod `s′`, and that the slopes are roots of `−b`.
  * Determinant `≥ √b·s′` against the Hadamard bound `≤ 4MN·s′ = O(B^{15/32}s′)`, which is a contradiction for large B. ✓
  * Note that g₀ depends on D; the note's "g and g₀ have `B^{o(1)}` choices" covers this.
* **Count of distinct s.** `≫ B^{7/16+.97η−o(1)}/d³ ≥ B^{.4}`. ✓

### §3 Return to p: correct
* **Large b, `ℓ≡1 (8)`.** I re-derived every symbol:
  * `(p/b)=1` by minimality and reciprocity; `(ℓ/b)=(b/ℓ)=−1`; hence `(w/b)=−(−1/b)` and `w≡3 (4)`.
  * `(−bp/ℓ)=1`.
  * At each prime power of s, `−b` is a square by (2), and `p` is a square because every prime of s is `<ℓ`. `s<ℓ` holds since `(θ+η)(47/32+4η) ≈ .223`.
  * `bd | x` from `ℓs ≡ −p mod 4bd`.
  * The genus test follows from `−pG □ ⇒ −xG □ ⇒ −1 ∈ ⟨primes of x⟩·□`. ✓
* **Burgess/Vinogradov mass.** For `log Z/log y < √e` the negatives below Z leave reciprocal mass `≫_η 1` on negative primes `b ≤ ℓ^{θ+η}`. The exceptional mass on dyads `≥ ℓ^τ/2` is `≪ ℓ^{−τc₁}`. ✓ b is odd since `(2/ℓ)=1`.
* **Small b (`b<ℓ^τ`).** I checked `(−b/s)=1` from `(s/b)=−(−1/b)`, `s≡3 (4)`, for both residues of b mod 4.
  * Linnik modulus `≤ 16ℓ^{2τ+δ}`, so `s ≤ ℓ^{.02+H₀δ+o(1)} ≤ ℓ^{.04}` because `δ < τη/200`.
  * Each nonzero digit modulo an auxiliary prime gives distinct primes s, at least `ℓ^τ` after omitting `s ≤ ℓ^{τ/2}`. ✓
* **`ℓ≡3 (4)` (`G₀=1`, `s≡1 (4)`) and `ℓ≡5 (8)` (`G₀=2`, `p≡1 (8)`, `s≡3 (8)`).** The symbols check. ✓
* **Fallbacks.**
  * Bounded odd ℓ: a prime `k≡−p mod 4ℓ` gives `(ℓ/k)=−1` in both cases of ℓ mod 4, so `G∈{1,ℓ}` works.
  * `ℓ=2`: `k=3`, x even, `G∈{1,2}`.
  * The finitely many small p ≡ 1 (8): CRTWIND Lemma 4 gives `K_gen ≤ q < √p`, since `(−p/q)=1` at the least prime `q≡3 (4)` with `(q/p)=−1`.

  So the bound "for every p" is complete. ✓
* **The count of G's.** `D ↦` Legendre vector at the `ω(k) = O_ε(1)` primes of k has kernel of size `≥ 2^{ω(d)−1−ω(k)}`. `G₀D·(d/D) | x` from `G₀d | x`. ✓
* **The lift (1).**
  * With `Q=(x/G+u²)/k` an integer and `j=⌊Q/u⌋`, we get `e = Q − ju ∈ [0,u)`, `k | u+v`, `4G(uv+ke) = p+k`.
  * `A | e` because `A | x/G`, `A | u` and `(A,k)=1`.
  * `v > u` needs `x > Gu(u+k)`. The exponent of `Gu²` is `≈ θ(θ+2a) ≈ .394 < 1` by Burgess at p. ✓
  * Roughness of `r+ik` comes from a dimension-1 sieve, with no class removed at primes of k since `(r,k)=1`. `u ≤ ℓ^{δ+ε/2+a} ≤ ℓ^{a+ε}`. ✓
* **(5) and the §4 example.** (5) holds exactly. At `p=2521, k=11, x=633=3·211` I checked by hand:
  * G=1 has roots `±4`; G=3 has roots `±3`; G=211 and G=633 have no roots.
  * The divisors of `x/G` are ≡1,3,2,6 or 1,2 mod 11, so no root is paid. That matches the note. ✓

### Screens
* F1: at odd squares every `q|x` has `(q/k)=+1` by Jacobi reciprocity; when q=2, `k≡7 (8)` and `(2/k)=1`. So `K_gen=∞` there, and the proof correctly uses a nonresidue. ✓
* F2–F4: these are disclaimers, and the note draws no conclusions that would break them. ✓

## 2. Critique and challenges, none fatal
1. **What the result is worth.** The ℓ-form improves `53/36 → 47/32`. In p-form this is `θ+(47/32)θ² = 0.18540285` against `0.18548268`, and both are **weaker** than z127's `K_gen ≤ K_sub ≪ p^{θ+ε}` (0.1516). The ℓ-form beats z127 only when `ℓ < p^{θ/a+o(1)} ≈ p^{0.124}`. It is legitimately a RECORD of a quantity STATUS already quotes. But it does not pass the STATUS test on its own merit beyond a number swap. Do **not** add a row.
2. **The method is classical in kind.** Putting the frequency average inside the multiplicative energy is a standard device in the Bourgain–Garaev and Shkredov–Shparlinski line. "Repository comparison only, no priority claim" is the right scope. I did not search the literature for whether an ℓ-form `K_gen` result already exists externally.
3. **"Costing more than `ℓ^{a+ε}`"** (§1) is undefined in this note. It is unclear whether the cost is u, e, k, or REMDESC's state cost. As written, "strict decrease" cannot be checked.
4. **Hidden constraints.** (3) silently needs `HM ≤ B^{1/2}`, `H ≤ M` and `N ≤ B^{1/4}`, and the exponent comes from the binding `H⁷ ≈ M`. One sentence would let a reader see that 47/32 is this method's optimum, not an arbitrary choice.
5. **Notation.** c₁ is both the exceptional-set exponent and the roughness exponent; that is harmless since it can be shrunk, but say so. U and Y mean lists in §2 and integers in §4. "H" is the frequency cutoff and also appears in "H₀" for Linnik.
6. **Inputs.** The label omits linear independence of square roots of distinct primes (Besicovitch), which is classical and elementary. The K_gen bound does **not** need the fundamental lemma: drop roughness and use inclusion–exclusion, and use Linnik for small b. The STATUS delta gets this right.
7. **Effectiveness** holds throughout: Burgess and Linnik effective, the exceptional sets have explicit counts, and the finitely many small p are covered by CRTWIND L4. ✓
8. **No falsifier.** The construction gives no mark (`E=1` is untouched, §4). The note says so clearly. The "remaining minimum" in §4 is an open question, not a claim.

## 3. Required fixes, by location
* **R1 (§0 Review / STATUS delta).** Record this review. Mark the STATUS text "Opus-reviewed (REMAINDER B)". Until the fixes land, keep "cross-review owed".
* **R2 (§0 Result or §1, final paragraph).** Add the p-form `≪ p^{θ+(47/32)θ²+ε}`, with limiting exponent 0.1854028…. State that it is weaker than z127 `p^{θ+ε}` and is a gain only for `ℓ ≤ p^{≈0.124}`.
* **R3 (§1 "These are independent restarts").** Define "cost", or point to the REMDESC section that defines it.
* **R4 (§2.1, before (3)).** State the constraints `HM ≤ B^{1/2}`, `H ≤ M` and `N = B^{1/4}`, and the binding `H⁷ ≈ M` behind 47/32.
* **R5 (§0 Label).** Add square-root independence (classical).
* **Optional (§§2, 4).** Rename the reused symbols. Mention that the compact launch scale of REMDESC §19 improves to `u ≤ ℓ^{a+ε}`.

## 4. Independent replay (scratch only, EVIDENCE for the algebra, not for the asymptotics)
Run with `uv run --offline --no-project python`, `ulimit -v 2000000`, one process, under 60 s, in a `mktemp -d` directory.
* **Exponent arithmetic** in exact fractions: the optimiser `(1/32, 7/32, 15/32, 47/32)`, `R²/D = 47/32`, the (4) margin and the H-margin, and the p-exponents 0.18540285 and 0.18548268.
* **(2) algebra.** 300 random trials with prime b in `[10³, 2·10⁴]`, d ∈ {1,3,5,7,15,21,33,35}, random admissible w, and small split m,n. I built `r≡2x₀y₀ (b)` and `r≡r_d (d)` (r even), then v odd with digits; skipped v with common factors outside 2Dd; set `s=(r²+bv²)/D`. Asserted `s≡w mod 4bd` and `(−b/q)=1` at every prime q of s. **300/300 pass.**
* **§3 pipeline on actual primes.** 6 primes each (2 for ℓ=41) with least nonresidue ℓ ∈ {17,41} (1 mod 8), {11,19,23,31} (3 mod 4) and {13,29,37} (5 mod 8), all p < 3·10⁶. d ran over {1,3,5,15,7,21,105}, b was the least nonresidue mod ℓ (1 mod 8 class), and s was the least admissible value with all primes < ℓ. **245 (p,d) cases.** In each one I asserted:
  * `k≡3 (4)`, `G₀d | x`;
  * `−pG₀` square at all primes of k;
  * **an independent span test that −1 lies in the F₂-span of the primes of x modulo squares**;
  * the G count bound.

  There were **1740 algebraic lift checks** (`0≤e<u`, `k|u+v`, `4G(uv+ke)=p+k`, `A|e`). On the 52 cases where `v>u` also held at these small sizes, (5) held. All passed. Two marks appeared incidentally (`p=3049, k=11`; `p=1195489, k=111`), consistent with the note's claim that no marks are forced.
* **Energy sanity.** 150 primes `b≈10⁷`, `H=6`, 21 primes m in (100,203). `T₂(U)/|U|²` lay between 3.25 and 3.84 with `|U|≈128`, i.e. structural only. The random-model excess would be about 0.002.

**Not checked:** the fundamental-lemma constants; the effective Burgess and Linnik constants; any test of (4) at an asymptotic scale; the comparison claims in §1 (REMDESC §17, z120 LIULIFT §§10–12, z127 BANK §8) beyond the STATUS text; z81 CAP_ZERO §3 beyond the single 2521 example; and an external literature or priority search.
