# Hostile cross-lab review: z136 LENS (Opus, second reviewer "B")

Target: `notes/z136/LENS.md` at `9718ff758` (diff `fe0055107..9718ff758` adds only the note; there are no scripts or data).
Author: Astra. Reviewer: Opus 5.5 (other lab). I focused on §§0–1 and 5–8 (upper supply and overdraft, all heights, saddle and
degeneracies, the STEEP interface) and also hand-checked §§2–4.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in what I checked. The fixes concern form and scope (F1–F5
below). Nothing here is a CLAIMED proof of ES. The positive statements are solubility for most primes inside a population or
progression, and the negative statements are method no-gos. **Triage: agree with BARRIER-SCOPED.** STATUS delta: none. For
FRONTIER §6, merge it as one line with the STEEP/VEER linked-prime line.

## 1. What I checked and how

### §1: exit, linkage and payment (hand)
* **Face arithmetic.**
  * X: `4/p − 1/N = R/(pN)`.
  * Y: `4/p − 1/(pN) = R/N`.
  * Both N are integers because `p≡1, R≡3 (4)`.
  * `gcd(R,Z)=1` on both faces, using `R<p` on X.
* **Payment.** `R/Z = 1/a+1/b` with `a=(u+v)Z/(uR)` and `b=(u+v)Z/(vR)` is integral when u,v are coprime, `uv|Z` and
  `u≡−v (R)`. The ratio `r/s` (for `r≡−s`) or `rs/M` (for `r≡s`) has `B` dividing `B(r)B(s)B(M)`, and `u/v=1` is impossible.
* **Linkage forces a square.**
  * X: `R≡−p (ℓ)`, so `(−R/ℓ)=(p/ℓ)=−1`.
  * Y: `R≡−1/p (ℓ)` gives the same value.
  * Reciprocity gives `(ℓ/R)=(−R/ℓ)` for a base prime ≡3 (4) with odd exponent. So `(−ℓ/R)=+1`, and Hensel lifts the root.
* **Coverage implies (1) at `M=ℓ`.** The primes are `>exp(w²)` and occur exactly once in `N/ℓ`, so `ℓ·B(r)B(s)|N`.
* **Privacy of the primes.** A prime shared between labels divides `R−R′`, `S−S′` or `RS−1`, all of which are `L^{O(1)} < q`.

### §2: five-colour Fourier argument (hand plus replay)
* **Character values.** The multiset is `{1,χ,χ̄,ψ,ψ̄}`.
  * Generic pairs give mean square 5/25.
  * The exceptions are 7, 9, 11, 13 and 17 (over 25), with 11 for "one trivial, the other of order >2".
  * Replay over all pairs of the cyclic group of order 102 gives the histogram {5: 9800, 7: 200, 9: 200, 11: 200, 13: 2,
    17: 1}. This is exactly the claimed classification: the counts O(g) and O(1) and the maxima 11/25 and 17/25.
* **The bound `11/25 < 5^{−1/2}` (0.44 < 0.4472) is necessary and sufficient here.** It gives
  `g(11/25)^{n₀} = L^{a−1.0202a+o(1)}`.
* **Markov, Cauchy and total variation step:** fine.
* **Translation trick with J reserved pairs:** fine. The translations are independent of the stage-1 set, and each target
  uses one pair.
* **Union bound over deletion patterns:** fine. For each fixed pattern the survivors are i.i.d. The count of patterns,
  `exp(c log(1/c)·w)`, is beaten by `L^{−d₀}` for small c, which needs `cw ≤ (x−x₀)w/2 − 2J`.

### §3: digit model and transfer (hand, order of magnitude)
* **Mark probability.** For p uniform on units mod `q²`, `P(q∥N)` is exactly `(q−1)/(q(q−1)) = 1/q`.
  * Marks at different labels are mutually exclusive.
  * `λ = τw − 2log w + o(1)`.
  * (7) gives `L^{−D_τ(x)}`.
* **Negative dependence by exclusivity.** I verified the comparison `1+Σu_i ≤ ∏(1+u_i)` and `1−Σu_i ≤ ∏(1−u_i)` at a single
  q, with marginals preserved. This gives `E(1−v)^T ≤ exp(−vμ)` and `E binom(T,j) ≤ μ^j/j!`.
* **Bonferroni.** Even truncations are upper bounds for any events, and the excess is at most `S_{h+1}`. With
  `h ≈ 10L^{β′}` this is `≈ exp(−13L^{β′})`.
* **Möbius truncation.** The bound `(1+3^m)binom(|S|,m)` is correct. The stated inequality
  `binom(|S|,i) ≤ binom(|S|,m)binom(m,i)` holds for `i ≤ m ≤ |S|`, so it bounds the *kept* part, not the tail. See F4.
* **Term and class counts.** These are `exp(O(wh + mL^τ))`, which is `P^{o(1)}` exactly when `τ+β′<1`. The GRH error is
  `P^{−η+o(1)}` relative to the progression of modulus `W ≤ P^{1/2−η}`.
* **Conclusion.** The final Markov step `T ≥ μ/4` off `exp(−L^{β′}/3)` is fine.
* **Not checked line by line:** the GRH partial-summation error for `1/q` in a class mod R (order of magnitude only), and the
  uniformity of the Möbius expansion's coefficients in the label sublist.

### §4: label supply and numerics (hand plus replay)
* **Theorem A** (`a=2`, `J ≍ Lw⁷`):
  * `√Q log²Q ≍ Lw⁶ = o(Lw⁷)`.
  * `1−D_{1−β}(h) > β ⟺ h < e(1−β)`, verified algebraically.
  * `h = 4/log5 = 2.48534`, `1−h/e = .08569 > .085`, `1−D₁(h) = .22266 > .222`.
* **Theorem B** (`α = √5·log5/2 = 1.79941`): the lower exponent `α−1−D₁(√5)` equals `√5−2 = .236068` to 1e−15.
* **Mean-square class count (Theorem B):** `ℓ²w^{O(1)}/Q = L^{.2+o(1)} = o(ℓ)`. Fine.
* **STEEP population and pins:** the population is equidistributed over the nonsquare classes mod ℓ for
  `W = 840∏q ≤ P^{.00003}`. Fine.

### §§5–7: upper counts, overdraft, Hölder and degeneracies (focus)
* **Slot model (8).** I checked that the 15 columns (7 pure, 8 mixed) are exhaustive.
  * r and s are disjoint.
  * t never uses an occurrence twice, because `B(t)|Z`.
  * "Free occurrences first" makes mixed occurrences at a prime exactly equivalent to overdraft at that prime.
  * Small reserves contain no prime above `exp(L^{.1})`, so the λ-weight lower bound `λ^{8δw}` is valid: each overdraft prime
    lies in at most 8 mixed slots.
* **Factoring out `D = lcm(ℓ,B(M),B(V))`.** It divides N because `B(M),B(V) ≤ L^b < p`, so `p ∤` either.
* **X translation.** The linear rank of `{c_i+z}` equals the affine dimension of `{c_i} ∪ {−z}`.
* **Short relation (E=1).** The coordinate's value is a fixed rational, and the relation is nonzero:
  * `r² + M > 0`;
  * `t^j ≠ ±V` by (4);
  * it gives `O_b(j)` prime powers in the dyad.
* **Derivation of (11).**
  * H has size `≥ (N/D)^{1/15} ≫ P^{.066}`.
  * CRT period `≤ RP^{.00003}`.
  * Dimension-2 Selberg sieve through `P^{.0001}` at level `P^{.01}`.
  * `∏(1−(2−θλ_q)/q) = L^{−2+θc_H+o(1)}`, with mixed coefficient `c = .1+.9λ = .109` (from `log log Y = .1w`).
  * The `2^{ω_{≤ℓ}}` loss costs only `exp(O(Σ_{q≤ℓ}1/q)) = w^{O(1)}`, since `ℓ ≍ L`. This is admissible because, unlike
    STEEP's four-slot tie, every exponent used here has a fixed margin or is an upper bound with `o(1)`.
  * Shiu applies with `R ≤ L³ ≤ V^{3/16}` and weights ≤ 2.
  * Mixed-slot harmonic integral: `L^{.1θ}·L^{.9θλ}`. Fine.
* **Weight consistency.** The global weight `θ^{ω(N)}` (one factor per distinct prime) matches the sieve on H (weight only
  at `q∤F`) and Shiu's local values (1 on primes already used). Hence the hit lower bound `θ^{ω(N)}λ^{8δw}` is
  consistent with (11).
* **Hölder (14).** I re-derived `Σ_R P(hit) ≤ λ^{−8δw}(ΣEW)^u(ΣE v^ω)^{1−u}` with `θ = C^{u−1}` and `v = C^u`. This
  gives `L^{C^u−2}Q^{1−u(k+E)}`. The E-saving enters only the first factor, which is fine.
* **(13).** It needs `v ≤ 3`: `√5`, `7.88^{1/3}` and `√3.88` all qualify.
* **Numerics.**
  * `7.88^{1/3} = 1.98995`.
  * `√3.88 = 1.96977`.
  * `8·.109 = .872 ≤ .88`.
  * Loss `8δ·log100 + .003 = .006684 < .0067`.
  * Hence every overdraft exponent is `≤ −.0033`.
* **Degeneracy tables: exhaustive replay (main independent check).**
  * Overdraft case: every nonempty subset S of the 15 columns, on Y and on X with every `z` in (8), for 524,272
    configurations. For each I computed the rank k exactly as defined (translated columns on X, appended 1 on Y), m and h,
    and whether a short relation is genuinely available (some coordinate zero on all of S, and on z in X).
  * Pair case: the same over the 5 planar columns.
  * Assertion: the note's table row satisfies `C ≥ C₀`, `u(k+E) = 1`, and `E=1` only when it is available.
  * **0 violations in either table**, and `max C^u = 1.98995`.
  * This confirms the geometric lemmas: no line has more than three pure points; two pure points in 3D force a coordinate
    plane; at rank 2, four pure points force a coordinate plane; rank 0 always has a short relation.
* **Sharpness cross-check (new, recommended for the note).** In each dyad `Q = L^a`, the pair upper exponent
  `min_u[5^u−2+a(1−2u)]` equals the lower exponent `a−1−D₁(2a/log5)` identically (Legendre duality). Replayed values:

  | a | 1.03 | 1.5 | α | 2 | 2.7 |
  |---|---|---|---|---|---|
  | both exponents | −.00597 | .20324 | .23607 | .22266 | −.00632 |

  Both cross zero exactly near STEEP's window endpoints `L^{1.03}` and `L^{2.7}`. This is strong internal consistency
  between LENS §§3–4, LENS §7 and STEEP §§1, 5.

### Consequences in B.2 (hand)
* **No third disjoint root.** Take `j=2, V=M`, negative sign, so `t² ≠ −M`.
* **Each root uses large primes.** Take `t=r`: an overdraft at q forces `q | B(r)`.
* **Any separate `−1` ratio overdraws.** Take `j=1, V=1`.
* **Injectivity up to sign.** For divisors `d₁≠d₂` of `Z/(B(r)B(s))`, set `t = d₁/d₂`. Then `B(t) = d₁d₂/g² | Z/(B(r)B(s))`
  because the reduced parts are coprime, and `t ≠ ±1`.
* All four deductions are valid.

### STEEP interface
* LENS uses STEEP §1(2) with the same b and the same population: for `B(M) ≤ L^b`, linked (1) occurs only for
  `L^{1.03} < R < L^{2.7}`, with probability 1−o(1). Linked labels `R ≤ ℓ` are absent with probability 1−o(1) by STEEP §2.
* With this, all-height coverage of the overdraft follows from §§5–7 on `L < R ≤ L³`.
* Every exponent in (14) has a zero power of Q, so the window enters only through Shiu (`R ≤ V^{.3}`) and through the
  `O_b(j)` divisor count.
* Correctly scoped: "B's upper statements not asserted in every pin of A".

## 2. Required fixes

* **F1 (§0, Result).**
  * Make it one sentence, or split it into clearly separate claims.
  * Attach the population qualifier to the overdraft sentence ("in the same population, with proportion 1−o(1), at every
    linked paired label …"). As written, "At every paired label" can be read universally.
  * Define "short power relation" as (4): `B(V) ≤ L^b`, `1 ≤ j ≤ L^{.001}`, t of arbitrary height.
  * Define "large primes" as `q > exp(L^{.1})`, `q ≠ p`.
  * State the constant: "≫ log L" means `≥ 10^{−4} log L`.
* **F2 (Label/Review).** State that Theorem B (both the upper half of B.1 and all of B.2) inherits STEEP's review state.
  That review was ACCEPT-WITH-FIXES, and its §6 fixes and scope fixes were not separately reviewed.
* **F3 (notation, throughout).** Remove these collisions:
  * h has three meanings: `4/log5` (§1, Theorem A's "(h/5±ε)w"), the Bonferroni order (§3), and the long-mixed count (§§5–7,
    including `C₀ = m+…h`).
  * λ: the Poisson mean (§3) and the mixed weight .01 (§6).
  * Y: the face, and `exp(L^{.1})`.
  * D: `D_τ`, and the lcm.
  * J: the candidate-label count, and the reserved pairs (§2).
  * U: the interval length, and `U_i`.
  * τ: the band exponent, and `τ₀`.
  * v: the Bonferroni parameter, and the moment base.
* **F4 (§3, Möbius sentence).** Say that the bound applies to the retained part `Σ_{|T|<m}|f̂(T)| ≤ 3^m binom(|S|,m)` for
  `|S| ≥ m`, and that the error is `≤ |F| +` that.
* **F5 (Scope).**
  * Theorem A is a GRH-conditional statement: solubility for almost all primes in every pinned progression of modulus
    `≤ P^{1/2−η}`, with relative exceptions `exp(−L^β)`, `β < .0857`. Say that it has not been compared with the known
    almost-all literature (no priority check) and is not a STATUS item.
  * B.2 is purely asymptotic, with exponent margin ≈ .0033, so the decay is about `L^{−.0033}` per dyad.

Recommended, not required: add the per-dyad duality remark from §1 above to §7.

## 3. Exact coverage and what was not checked
* **Checked:**
  * by hand: §§0–8 at the level described above;
  * exhaustive replay: both degeneracy tables;
  * replay: the character mean-square classification (g=102) and all of the note's numerical constants and exponent
    identities.
* **Not checked:**
  * Shiu, Selberg and GRH error terms beyond hypothesis and order-of-magnitude level;
  * STEEP §§1–6 itself (taken from its review);
  * the z84 Lean-GRH provenance;
  * any priority or literature comparison;
  * no simulation of the digit model or of the coverage probability;
  * no finite-range numerics (the note claims none);
  * the uniformity of the §3 transfer in the growing Bonferroni order beyond counting logarithms of terms, classes and
    coefficients.
* **Replay setup:** one Python process (uv with numpy, `ulimit -v 2000000`, under 2 minutes) in a mktemp scratch directory.
  The script is not committed (single-file brief).
