# REVIEW_PACK_OPUS2: hostile cross-lab audit of `notes/z121/PACK.md` §§6–8 and the matching §0 change

* **Under review:** author pin `ead385c24` ("Pool factor occurrences with a total-phase inverse theorem and lift the
  scattered losses"), diff `11bdbc0f9..ead385c24 -- notes/z121/PACK.md`. Astra (GPT) research lane. Read via `git show`;
  the lane was not checked out or merged.
* **Reviewer:** Claude Opus (side agent z121-rpack2), 2026-12-28. The review is independent and hostile, and comes from
  the other lab.
* **Scope (director's clarification):** §§6–8 and the §0 "Second result" line only. §§1–5 have their own first reviewer.
  Their stated results are treated as **inputs**. I checked only the interface that §8 uses.
* **Lane scripts and data:** none. Both commits touch only `notes/z121/PACK.md`, and the note cites no script or data file.

## Verdict: **ACCEPT-WITH-FIXES**

I found no mathematical error in §§6–8. Every required fix is about form, scope or labelling, and none changes a
conclusion. The strongest new claim is the §6 Lemma, an inverse theorem in absolute phase rather than squared phase. I
tried to break it and could not; it survived a line-by-line check. The §7 Theorem is correct given the standard GRH
explicit formula, and so is the §8 Claim given §§1–5. The triage METHOD-CX with "STATUS delta: none" is appropriate.
Nothing here is a claim about ES at a prescribed prime, and the note says so itself (§7, last paragraph; the §8 "Gap").

## 1. §6 Lemma: missing subproduct ⇒ a character with `Σ|θ| ≤ 10⁶ log²(2g)`

I checked every step:

* **Inversion.** The construction gives every nonprincipal coefficient `≤ (2g)^−6 < 1/(g−1)`, so every element has
  positive probability. ✓
* **Fair-coin branch.** `|cos πx| ≤ exp(−2x²)` on `|x| ≤ 1/2` holds because `log cos y ≤ −y²/2` and `π²/2 > 2`. ✓
* **Dissociated basis.** The list gives `r ≤ log₂ g`, and maximality gives `χ = ∏ψ_j^{c_j}` with `c ∈ {−1,0,1}^r`.
  (Of two colliding subsets, exactly one contains χ; cancel the common part.) ✓
* **Exceptional indices.** Their number is `≤ 32lr·9r = 288r²l`. By Cauchy the absolute phase lost is
  `≤ √(288r²l·32l) = 96rl`. On the other indices `|c·z_i| ≤ √r·‖z_i‖ < 1/3`, so `θ_χi = c·z_i` holds as an equality of
  reals. ✓
* **Assignment.** The bounds use `B = ⌈256l⌉ ≤ 257l` and `r ≤ 1.443l`. The per-block mean is
  `≥ (10⁶−139)l²/(514l) ≈ 1945l > 1900l`, and `mean/2 ≥ 950l ≥ 16r`. The Chernoff bound `P(X < μ/2) ≤ exp(−μ/8)` holds
  for independent summands in `[0,1]`. Union bound: `g(2g)^−8 + g·257l·(2g)^−237 < 1`. On the reserve the threshold is
  `4·8l = 32l = μ/2`. ✓
* **Zonotope step.** The lift is valid: a triangulation by vertices with cube-vertex lifts interpolates inside the cube.
  The conditional mean is `Σθ/2 + c·U`, and `max_K c·v = s/4`. The translate by `(2/s)v` flips the sign of `e(c·U)`. The
  overlap `(1−λ)K + λv ⊂ K ∩ (K+λv)` needs only that K is convex and `0 ∈ K`. That gives
  `|E e(c·U)| ≤ 1−(1−λ)^k ≤ 2r/s ≤ 1/8`. ✓
* **Small D.** The Taylor error is `≤ 2π²·Var ≤ 2π²D/4`. With `D < 1/64` the coefficient is `≤ 0.125 + 0.077 < e^{−3/128}`.
  ✓
* **Large D.** The coin bound `1 − 4q(1−q)sin²πθ ≤ 1 − 3θ²` uses `4q(1−q) ≥ 3/4` and `|sin πθ| ≥ 2|θ|`. ✓
* **Totals.** `B` blocks give weak characters at most `exp(−3B/128) ≤ (2g)^−6`, and the reserve gives the others at most
  `exp(−16l)`. ✓

**Replays** (`uv`, `ulimit -v 1 GB`, one process, under a minute):

* **Numeric inequalities.** I checked the two scalar inequalities on a grid of `|x| ≤ 1/2`. I also checked the Chernoff
  and union arithmetic and the `D < 1/64` margin, at `g = 2, 3, 10, 10², 10⁶, 10¹², 10³⁰`. The minimum of `mean/l` is
  1951.6.
* **Exhaustive sanity check in ℤ/n, `n ≤ 11`.** I took every non-covering multiset of length at most 8 and computed the
  maximum over them of `min_χ Σ|θ|`. It is at most 1, about `0.1·log²(2n)`. This does not contradict the Lemma, but with
  the constant `10⁶` such small cases cannot falsify it either.

**Consistency with known sharp results.** For distinct elements of ℤ/p the Lemma yields coverage once `|A| ≫ √p log p`.
That is weaker than the √(4p) threshold of Olson and Dias da Silva–Hamidoune, so there is no contradiction. The Lemma is
a strict strengthening of the repository's squared-phase tool (`notes/z112/GAIN2.md` (7)).

**Priority was not checked.** Statements close to this may exist in the literature on inverse theorems for subset sums
(Olson, Szemerédi–Vu, Balandraud and others). The note's "No priority claim" sits only on the first result's Scope line.

## 2. §7 small-quotient Theorem, Use paragraph and prime-factor cover criterion

**Theorem.**

* (14) follows from orthogonality plus the GRH bound `≪ √Y log²(2HY)` for the prime count of each nonprincipal
  character. ✓
* (15) uses the Fejér kernel with `L = min(m, ⌊1/(4δ)⌋)`. The modes `|k| < L ≤ m` are nonprincipal for `k ≠ 0`, and
  `1/L ≪ δ + 1/m`. ✓
* **Induction.** With at least `M/2` primes in J:
  * at least `M/4` primes have `|θ| ≤ δ = 4·10⁶log²(2H)/M`;
  * the bound `m ≪ Y/(M log Y)` needs `M² ≫ Y log²(2H)/log Y`, which (13) supplies, together with `√Y log² < M/8`;
  * the step loss is `≤ 10⁶ r log²(2H) ≤ M/4`, and the cumulative index after the step is `j ≪ Y/(M log Y)` by (14);
  * the total loss is `≤ 10⁶ j log² < M/2`, since the sum of the step indices is at most their product.

  This closes the induction. ✓
* **Lifting.** Remove all retained primes from the witness, then correct by a subset product of `S∩J`. The result is a
  positive divisor and no prime is reused. The ratio version works the same way. ✓

**Use paragraph.**

* The triple `(P, paDE, pbDE)` satisfies `4/p = 1/P + H/(pP)`. ✓
* F1 control: `(q/H) = (−H/q) = +1` for odd `q | s²+H` when `H ≡ 3 (4)`, and `(2/H) = +1` when `H ≡ 7 (8)`. So −1 is
  unreachable. ✓
* `(t/H) = +1` for `t | (H+1)/4` (the 2-part requires `H ≡ 7 (8)`), so `d/w ≡ −4t` has Jacobi symbol −1. In a cyclic
  group, ⟨nonsquare⟩ ∋ −1. A prime-power `H ≡ 3 (4)` has odd exponent, so the Jacobi symbol detects nonsquares. ✓
* Growth argument for `j−1` multipliers: a stabilized set containing 1 contains ⟨x⟩. ✓
* Prime-H, index-≤2 alternative: since `(H−1)/2` is odd, `j | 2`, and `(P/H) = (p/H)`. ✓

**Cover criterion.**

* Some prime of each `dw` is a nonsquare, because `d/w` is a nonsquare. So the distinct nonsquare incident primes form a
  cover, which by hypothesis has size at least (13). ✓
* The conclusion holds. The "j−1 multipliers" justification is muddled, though: see fix R2.
* The fractional-packing corollary follows by LP weak duality. ✓

## 3. §8 Claim: prime H, and covers of every large subfamily

**Interface with §§1–5 (inputs).**

* t = b divides `h = (H+1)/4`, because `H ≡ −1 (4b)`. `H ≡ 3 (8)` and `p ≡ 1 (8)`.
* Q is odd and `Q | p+H`, so `dw | Q | P`. All primes of dw lie in `(Y, 2Y]`.
* H is prime and `< p`, so `gcd(P, H) = 1`.
* The planted cells are distinct (different `bw`).
* All §§1–5 averages are over admissible H divided by R. Restricting to prime H only lowers the U side, (5). ✓

**§8.1, choice of classes.** At `l = 3, 5, 7, 11`, `d ≡ 2r` and `w ≡ −r/(4b)`, so `H ≡ r` and `r+H ≡ 2r` are units. At
`l = 2` and `l = b` nothing changes, and `H ≡ −1 (4b)` still holds. I found no use in §§2–5 of the old choice `w ≡ 1`. ✓

**§8.1, minor arcs.**

* With Dirichlet approximation at `R/F`, the minor arcs have `F < q ≤ R/F`.
* The Type II bound after Cauchy over the prime variable gives `|D|² ≪ R²(log R/F + o(1/F))`.
* By Parseval the minor-arc contribution is `≪ R²(log R)/√F = o(R²/(log Y)^{2n+1})`, since `F = (log R)^{10n+20}`. ✓
* The major arcs are disjoint because `R > 4F³`. ✓

**§8.1, singular series and integral.**

* For `l ∤ M` the local factor is `(l−1)·(−1/(l−1))³ = −1/(l−1)²`, giving `1 − 1/(l−1)²`.
* For `l | M` the Ramanujan sum at the unit `H₀` gives `1 + 1/(l−1)`.
* Only squarefree q contribute (`μ(q)` in T), and the tail is `≪ Σ 1/φ(q)²`.
* The singular integral is the mass of the convolution on `[0, C]`, which tends to 1. ✓

**§8.2, overlap count.**

* For distinct pairs, `d−d′ = 4b(w′−w)` and `gcd(g, 4bf) = 1`, so `gf | w′−w`. That leaves `≤ 2CR/Y^s` nonzero choices.
* Retention is `Y^{−.499(4n−s)}`, so `(1/R)·R³Y^{−s}·Y^{−.499(4n−s)} = R^{.004}Y^{−.501s}`. ✓
* The diagonal term `O(R^{.002})` is absorbed, since `n > 10⁵`. ✓
* Jensen over the H average gives `Y^{.2504}·E√A ≪ R^{.002}Y^{−.0001}`. This beats the `(log Y)^{2n+1}` loss in (4). ✓
* The load argument gives `Σ L_q² ≤ A` (diagonal included), and Cauchy gives a cover of size
  `≥ B₀²Y^{−.0002}/A ≥ Y^{.5006}`. That is more than `C√Y log²(2HY)` with `H ≤ CYⁿ`. ✓

**Sizes.** Per H, `B₀ ≈ R^{.002}`, `A ≈ R^{.004}Y^{−.501}`, and `B₀²/A ≈ Y^{.501}` matches the count of primes in Q. The
claimed cover therefore uses a positive power share of Q's primes, so the claim has content and there is no hidden
contradiction.

**What the §8 Claim does not show.** P is divisible by all of Q, about `Y^{.501}/log Y` band primes. So at this
constructed p, §7 already applies to Q itself. The new content of §8 is the statement about **every** large subfamily of
losses; ES is not new at this p, which is soluble anyway. The note's own scope (a joint decoder at the new shift, not
the old digit test, and no supply at a prescribed p) is accurate.

## 4. Required fixes

* **R1 (§0, line 8).**
  * Extend "No priority claim; literature not checked" to the second result, especially the §6 Lemma.
  * Label GRH by the campaign convention: "rel. Lean-checked Dirichlet GRH (unrefereed, z84 `LIT_SCOUT` §2;
    deduction not formalized)".
  * State that §7 needs only GRH, and §8 needs GRH (through §7) plus the first result's inputs.
  * Optionally give §§6–8 their own triage, since they are a positive method tool rather than a counterexample. For
    example: "§§6–8: METHOD tool, WAVES line only; STATUS delta none".
* **R2 (§7, "Prime-factor cover criterion", line 260).**
  * The sentence "use j−1 of them as optional multipliers (each generates −1); there are enough by (13) with C enlarged"
    is unjustified as written. Retained primes map to the identity in G/J, and the number of *non*-retained primes can be
    smaller than j−1.
  * Replace it with the direct argument. J contains at least `M/2 ≥ 1` retained primes, all nonsquares. G is cyclic, so
    J contains −1. By the Theorem, −1 is then a subset product of distinct retained primes, with no multipliers needed.
  * If the multiplier wording is kept, correct "(each generates −1)" to "(each generates a subgroup containing −1)".
    The Use paragraph already says this correctly.
* **R3 (§8 Claim, line 266).**
  * "an ES solution at P" should read "an ES solution of 4/p with first denominator P (D, E as in §7)".
  * Add one sentence on the interface used: b | h, `H ≡ 3 (8)` prime, `p ≡ 1 (8)`, `dw | Q | P` (Q odd), and
    `gcd(P, H) = 1`.
* **R4 (§8.1, line 281).**
  * "(GRH)" on the major arcs overstates the dependence. All moduli are `≤ M·F = (log Y)^{O(1)}`, so Siegel–Walfisz
    suffices, and GRH enters §8 only through §7. Say so, or write "(Siegel–Walfisz; GRH also suffices)".
  * Also state the variation loss as `O(1+|β|R) = O(F)`.
* **R5 (§6, line 197; minor).** "It also works without K₄" is unexplained in §6. Either say what it means (the Lemma
  makes no use of the K₄ support or the six-key structure) or drop it.

## 5. What was and was not independently checked

* **Checked:**
  * the §6 proof, line by line, with its constants replayed numerically, plus a small exhaustive sanity check;
  * the §7 Theorem induction, constants and lifting; the Use paragraph's Jacobi and reciprocity steps and the F1
    control; the cover criterion's logic;
  * the §8.1 classes, minor-arc bound, local factors and singular-integral positivity;
  * the §8.2 overlap exponent arithmetic, the Jensen and selection step, and the cover bound;
  * the §8 interface with the stated §§2–5 results.
* **Not checked:**
  * §§1–5 themselves, out of scope;
  * the GRH explicit-formula bound `√Y log²(2HY)` for prime counts, a standard input not re-derived;
  * Vaughan's `Σ min(U, 1/‖αh‖)` lemma, standard;
  * the full details of the major-arc partial summation (accepted at sketch level; the structure is standard);
  * the literature, for priority of the §6 Lemma.
* **No Lean.**
