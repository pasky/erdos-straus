# Hostile cross-lab review D of z133 CUSP §8 (Opus) at `454ed1ff6`

Reviewed: `git show 454ed1ff6:notes/z133/CUSP.md`. `git diff 656175cea..454ed1ff6` touches only that note (+104/−1): the
§0 "Extension (§8)" paragraph, the Scope line (§§5–7 → §§5–8), and the new §8 (§§8.1–8.4). There are no lane scripts or data.
Interfaces read: STABLE at `6a5185798` (the pin cited by CUSP) §§1–4, §8 (statement (15), §8.2 ranges), §9 (uniformity
constants, inverse count), and `git diff 6a5185798 dab8415db -- notes/z133/STABLE.md`; CUSP §2 (4), §5 (9)–(10), §6 (11),
rank and endpoint arguments, and §7 (14), at the pin. I did not use the earlier review `REVIEW_CUSP_OPUS.md` (of §§1–4 at
`7c57852c3`) except to establish what is already reviewed.
Reviewer: Claude Opus. The author is GPT Astra, so this is a cross-lab review.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical gap in §8. The fixes concern the label and its dependence on an
unreviewed input, the §0 scope of the companion, the pin, and wording.
**Triage:** NULL agreed. **STATUS delta:** none agreed. This is not a CLAIMED proof of ES or of any listed relaxation, and
nothing in it implies one. There is no payment and no ES statement: all debts are ≥ `p^{.048}`.

## 1. What §8 proves (restated)

* **Prefix.** Take STABLE's adaptive path (§§1–4, 8–9) with `a=.05` and `e_R ≥ L^{−.005}`. It has R strict exhibited
  full-credit drops. The final debt `b ∈ (X_R, 2X_R]` is chosen in a root class `z₀ mod q₀`, where `q₀ = k_{R−1}`. b is
  rough through `p^ξ`, and STABLE's last bank divisibility is dropped.
* **Terminal level.** `k = 4Bbv − p ∈ (K_R, 2K_R]` with `Q ∥ k`, and `b`, `v`, `k/Q` all rough through `p^ξ`. Here B and Q
  are CUSP's own marker and bank products, not STABLE's.
* **Minimum.** At `≥ K^{1−o(1)}` such k, the minimum debt over **all** lifts with `x/G ≤ P = X p^{10^{−12}}` lies in
  `(Z_−, Z_+]`, where `Z_± = K 2^{−m} e^{±30m/√w}` and `m = ⌊L^{.8}⌋`. Every such lift is Type II and covers b. A
  full-credit II lift attains the upper bound.
* **Companion.** For `G ≤ P` with `d ≤ p^ξ`, every lift is Type I and the minimum lies in the same window. Without the
  restriction on d there is only a raw-root lower bound.

## 2. Line-by-line checks (all pass unless flagged)

### Parameters and quantifiers, (16)

* **The recurrence `e_{i+1} = e_i^{12}/(2·10^{12})`.** For `a = .05` this gives
  `log(1/e_R) = 12^R ln 20 + ((12^R − 1)/11) ln(2·10^{12})`.
  * With `R = ⌊log w/(2 log 12)⌋` we have `12^R ≤ √w`, so `log(1/e_R) ≤ 5.6√w ≤ .005w` eventually.
  * Numerically this holds from `w ≈ 10^6` on: R=2 at w=10^6 gives 800 ≤ 5000. ✓ (replayed)
* **Derived bounds.**
  * `η_R = e_R^6/10^6 ≥ L^{−.031}` needs `L^{.001} ≥ 10^6`, i.e. `w ≥ 1.4·10^4`. So "eventually" is honest and vacuous.
  * `ξ ≥ L^{−.032}`. ✓
  * `a_R > .99a` gives `K ≥ p^{.049}`. ✓
* **Sizes of the products.**
  * `log Q = (m+1)(30w + O(1)) = O(wL^{.8})`. ✓
  * `log B = (n+1)(10m + O(1)) ≈ 10 L^{.94}`. This is `o(η_R L)` because `η_R L ≥ L^{.969}`. Hence `B, Q < p^ξ`. ✓
* **Requiring (15) through index R.** This is stronger than STABLE's `e_{R−1} ≥ L^{−.005}`. It is exactly what applying
  STABLE (6) at stage R needs.
  * `d ≤ 3/e_R ≤ L^{.006}`. ✓
  * `H = N^{.4} ≥ exp(L^{.98})`. ✓
  * `N ≥ p^{e_R − 1.1η_R}`, since `X/q₀ ≥ p^{e_R}/2` and `A ≤ p^{.11η_R}`. ✓

### §8.1, the block-reserve cover lemma (independent hand proof; this is new and is the crux)

* **The Fourier bound.** For q ∤ j and a uniform nonzero shift a/q, `E cos²(πja/q) = 1/2 − 1/(2(q−1)) ≤ 1/2`.
  * Replayed numerically: 0.495 at q=101.
  * For `|j| ≤ e^{5m}`, at most `m/(6w)` orders `q > L^{30}` divide j. Hence `E|μ̂(j)|² ≤ 2^{−m′+m/(6w)}`. ✓
* **Parseval on the missed set** `E = {t₀ : μ(t₀, t₀+λ/4) = 0}`.
  * We have `|E|(λ/4)² ≤ Σ_{j≠0} |μ̂(j)|² min(λ/4, 1/|j|)²`.
  * The low frequencies give `≪ λ·2^{−m′+m/(6w)}` and the tail gives `≪ e^{−5m}`. This yields the displayed bound.
  * The exponent works out as `ln2·(m − m′) − 20m/√w + O(m/w) ≤ (1.39 − 20)m/√w`, which is `≤ −16m/√w`. This uses
    `m′ ≥ m − 2m/√w`: we have `m₀ = m − ⌈10w⌉`, and the reserve is `⌈√w⌉·⌈m/w⌉ = m/√w + O(m/w + √w)`. ✓
* **Markov.** `P(|E| > e^{−8m/√w}) ≤ e^{−8m/√w}`. ✓
* **Each full block sum.** By CRT it is uniform on the reduced residues `A/D`, `(A, D) = 1`, with `D > e^{30m}` and
  `D/φ(D) = 1 + o(1)`.
  * E has measure `≤ e^{−8m/√w}` and is a union of at most `#atoms ≤ 2^{m′}` intervals.
  * So `P(block sum ∈ y − E) ≤ (1+o(1))(e^{−8m/√w} + 2^{m′}/D) ≤ e^{−7m/√w}`. ✓
* **Independence and the mesh.** The `t ≥ √w` independent blocks give `e^{−7m}` per test point. A mesh of `O(1/λ)` points
  then costs `2^m e^{−7m}`.
  * The logic is correct: use exactly one block and a μ-atom, so that `y − β ∉ E` gives an atom in `(y − β, y − β + λ/4)`.
  * The total failure is `≤ e^{−6m/√w}`. ✓
* **Translation invariance.** "Meets every arc" is translation invariant, so the event depends only on the shifts. This
  justifies "no conditioning on a translating root". ✓

### §8.2, markers, prefix counts and the STABLE join

* **Signs on bank primes in `(e^{10m}, 2e^{10m}]`.**
  * There are at most m+2 prescribed characters (at the q's, at `q_*`, and `(p/r) = (r/p)`). All nonempty products are
    nonprincipal with conductor | 4pQ.
  * Under GRH the error is `O(√U L²) = e^{5m}L²` against a main term of `e^{10m}2^{−m−2}`. ✓
* **Type exclusions.**
  * `(de/q_*) = +1` for every `de | B`, and `(−p/q_*) = −1`. So I is excluded for `de | B`, and II is excluded for
    `G | B`. ✓
* **(18).** The product of the per-state child counts telescopes to `K_{R−1}/(∏B_i · L^{4(R−1)})`. It is then divided by
  the preimage multiplicity `e^{(R−1)L^{.04}}` and the launch loss `e^{L^{.05}}`.
  * `Σ log B_i ≤ R L^{.12} = o(L^{.13})`, since `R = O(log w)`. ✓
  * The thinning at stages ≤ R−2 depends only on the retained set at R−1, which is all full-span states. Changing the
    last step therefore does not disturb STABLE's viability. ✓
* **Applying STABLE (6) at index R with bank 1.**
  * `V = Bv` puts CUSP's B into the V-modulus `J = B Q² l ≤ p^{.11η_R}`.
  * `(q₀, A) = 1`: Q's primes are about `L^{30}`, and `l ≤ p^{η_R/10} < p^{η_{R−1}/s}` because `η_R ≪ η_{R−1}`.
  * The F-range in STABLE §8.2 holds because `J ≤ p^{η}`. ✓
* **Error summation.**
  * Summed over class pairs and l, the error is `≤ (Σ_l u)·(X/q₀)p^{−18η} ≤ p^{.2η}(X/q₀)p^{−18η}`. The note's `.34` is
    generous.
  * The main-term loss `K/X = p^{−η²}` is negligible. ✓
* **Local densities.**
  * At `l | B`: 2/l − 1/l² (k ≡ −p mod l).
  * At `q | Q`: the density is 1/q, giving exact first power with b a unit.
  * The dimension-three lower sieve with level `(p^ξ)^s` is then fine, and `(ξL)^{−3} ≥ L^{−3}`. ✓
* **(19).**
  * There are `≤ 2^{1/ξ}` values of b per k (`bv < p` and rough).
  * For each b there are `≤ e^{L^{.04}}` previous states, by STABLE §3/§9 with `q₀ | 1 + αgb²`. Bank divisibility of b is
    not needed there.
  * The note's losses `L^3, 2^{1/ξ}, e^{L^{.04}}, e^{L^{.13}}` are all `≤ e^{L^{.135}}`. ✓
* **Step validity.** Every `b ≡ z₀ mod q₀` is the exhibited debt of STABLE (3): `G = x_{R−1}/g`, `d = g`, `b > q₀`, and
  `b ≤ 2X_R < X_{R−1}` (a strict drop). ✓

### §8.3, extending the coefficient range (independently re-derived)

* **The tests on F.**
  * F as coefficient: I requires −F to be a square and II requires −pF.
  * F as complement `x/G`: since `x ≡ p/4` and x is a unit, the two tests swap. ✓
  * At each q: `(−1/q) = −1` and `(p/q) = 1`. So `(U/q) = −(T/q)` is prescribed in both types. ✓
* **Small dyads `2D ≤ K/(BQ)`.**
  * There are `O(D2^{−m})` such U, using periods mod `∏q`; note `D ≥ p^ξ/2 ≫ Q`.
  * Each U allows `O(K/(BQU))` values of k.
  * This gives `O(K2^{−m}/(BQ))` per dyad. ✓
* **Large dyads up to P.**
  * The phase is `u(p+iK)/(4BQ(U₀+Qt))`. Its r-th derivative is comparable to `F_* N_*^{−r}`. ✓
  * `log F_*/log N_* = (1−a)/a + o(1)` with `a ∈ [a_R − δ_R, a_R + ρ]`, which lies in `[19.0, 19.21] ⊂ (18.9, 19.3)`.
    (replayed)
  * After 18 shifts of size ≤ `N^{.01}`, f″ lies in `[N^{−1.1}, N^{−.52}] ⊂ [N^{−1.11}, N^{−.50}]`.
  * The second-derivative test then saves ≥ .25. The 18 Weyl–van der Corput steps save `N_*^{.01/2^{18}}`.
* **The margin is thin but valid.** With `N_* ≥ p^{.049}`, the saving is `.049 × .01/2^{18} = 1.87·10^{−9}`, which exceeds
  the required `10^{−9}`. (replayed; §6's analogue is `1.91·10^{−9}`)
* **Error totals.**
  * Summed over Q classes the error is `D p^{−100ρ} ≤ K p^{−99ρ+δ_R}`. Here `δ_R ≤ 10^{−36} ≪ ρ`. Also
    `Q·K/(BD) ≤ 2Q²`.
  * Both are negligible against `K2^{−m}/(BQ)`. ✓
* **Totals and consequences.**
  * The deletion totals `L·2^{n+2}·2^{−m}·K/(BQ)`. ✓
  * Every rival with `x/G ≤ P` has `x/G | B`.
  * Every lift with `G ≤ P` has `G | B`, and then `d ≤ p^ξ` forces `Gd | B`, since `(B, bv) = 1` and bv is rough. ✓
  * No independence assumption about the large primes of x is used: all these deletions are absolute counts over k. ✓

### §8.4, the endpoints

* **Rank.**
  * By reciprocity `(r/k) = (p/r) = −1`. This was replayed on 20000 random cases with k ≡ 3 mod 4 and k ≡ −p mod r, with
    0 failures.
  * Since `(r/Q) = 1`, we get `(r/N) = −1` for every reserve r. So an annihilator H ≠ N, and f = min(H, N/H) has constant
    sign. ✓
  * The deletion is `O(KL2^{−n}/(BQ))`. It is negligible against `e^{−L^{.135}}` because `.69L^{.14} − w ≫ L^{.135}`.
    This is why n = L^{.14} suffices without §6's sieve. ✓
* **Upper endpoint.**
  * With g = r₀·(reserves), −g is a square at the q's, at `q_*` and, by full rank, at the primes of N. ✓
  * The shifts are `−2z_q (k/q)^{−1}_q/q`. They are independent and uniform over a full period mod `4BQ²`, with rounding
    `≤ Q² = p^{o(1)}`. ✓
  * The deletion `2^n e^{−6m/√w}` is negligible. ✓
  * `λk ≤ 2K2^{−m}e^{20m/√w} < Z_+/2`. ✓
* **Distinctness and coprimality.**
  * The `2^{10w}` fixed orientations at the omitted q's give distinct z.
  * Two such z differ by `(k/∏q)·t` with `0 < |t| < ∏q < p^ξ`, and `(k, x) = 1`. So each prime of bv divides at most one
    z. Since `2^{10w} > 1/ξ`, some z is coprime to bv. ✓
* **The resulting lifts.**
  * II: `G = x/g`, `u = 2gz`. Then `p + 4Gu² ≡ p(1+4gz²)`, d = g, and the debt is 2z ≤ Z_+. ✓
  * I: `G = g`, `u = z`, and `d = (z, B/g) | B`. ✓
* **Lower endpoint.**
  * (14) applies with `D₀ = de | B` in one class mod 4BQ.
  * `ρ_{D₀}(QN) ≤ 2^{m+1}τ(N)`, and `Στ(N) ≪ (K/(BQ))L` on the class.
  * This totals `3^{n+1}(K/(BQ))L·2e^{−30m/√w} + 3^{n+1}K^{.995}`, which is negligible. ✓
* **Extending (4) to g = 4Gd².** The correspondence uses only `det = g(kh − gc²) = g` and `g | B ⇒ g | Z^tFZ` for a unit k,
  so it works for even or non-squarefree g. I checked this by hand. ✓
* **Raw-root remark.** An I lift `(G, u)` with `G ≤ P` maps to the II test `k | 1 + G(2u)²` with `de = G | B` and debt 2u.
  It is already counted, so `2u > Z_−`. ✓

### Dependence on the STABLE pin

* **What CUSP pins.** CUSP cites `6a5185798`. Between that and `dab8415db`, STABLE changes:
  * §0 wording;
  * §1: "**distinct** bank primes" and a payment remark;
  * §5: an orientation clarification;
  * a new §13.
* **Effect on §8.** §§2–4 and §§8–9 are unchanged. The "distinct" clarification only tightens the menu used in the inverse
  count. §8 is therefore unaffected by the move to `dab8415db`.
* **One divergence.** The new STABLE §1 remark says "the next debt is a multiple of Q", but CUSP's terminal-prefix b is not.
  CUSP makes no payment claim that would need this.

## 3. Stress points that I pressed and that held

1. **Could U = b itself be a coefficient?** Yes, and it is then in the §8.3 deletion. b lies in `(X, 2X] ⊂ (K/(2BQ), P]`.
   The bound is an absolute count over all k in the class, so no independence of b's signs from the construction is needed.
2. **Prefix repricing.** Dropping STABLE's last bank divisibility on b does not affect thinning at stages ≤ R−2. The
   inverse count does not use it either.
3. **Sieve versus STABLE's ranges.** CUSP's B (`log ≈ 10L^{.94}`) is put into the V-modulus, which is within
   `J ≤ p^{η_R}`. It is not put into the reciprocal length. STABLE §8's claim covers banks up to `L^{.12}` only in the
   b-variable, and the note respects this.
4. **The van der Corput margin** in §8.3 holds with less than a factor 2 to spare (point 8 of §4).
5. **The window.** `Z_+/Z_− = e^{60m/√w}` is huge in absolute terms. Only the drop exponent is resolved to `1 + O(1/√w)`.

## 4. Required fixes (by location)

1. **§0 Review line.** "Review: none" is stale. §§1–4 have `data/z133/xreview/REVIEW_CUSP_OPUS.md` (at `7c57852c3`).
   §§5–7 (`656175cea`) and §8 are covered by this file and any others. Label §§5–7 "cross-review owed" if they have no review.
2. **§0 Extension label.** The theorem is "PROVED relative to" STABLE §§8–9, whose Vinogradov-type mean value (16) and
   Taylor-shift spacing (17) I find **no hostile review of on file** (`data/z133/xreview/REVIEW_STABLE_OPUS{,B,C,D}.md`
   cover §§1–4 and §§5–7 only).
   * Either cite a review or state "relative to the unreviewed STABLE §§8–9 (cross-review owed)".
   * Without the growing-R version, fixed-R STABLE §§1–4 suffices only if (6) is used at stage R with the
     fixed-exponent differencing of §2. §8 as written uses the §8 bound (15).
3. **§0 Extension scope.** "A separate opposite-coefficient companion has the same scale" omits the restriction. It must
   read "over Type I lifts with `G ≤ P` and `d ≤ p^ξ`", noting that without `d ≤ p^ξ` only a raw-root bound holds.
4. **Pin.** The note cites STABLE at `6a5185798`. Add "unchanged in §§1–4, 8–9 at `dab8415db`", or re-pin. Also note that
   the terminal b is not a Q-multiple, unlike the new STABLE §1 remark; it is harmless here.
5. **§8 heading, "much finer resolution".** Clarify that the position arcs are finer (`2^{−m}`) and the drop exponent is
   resolved to relative `O(1/√w)`. The absolute window `e^{60m/√w}` is far wider than §5's `L^{2ε}`.
6. **§8.4, "(4) with g = 4Gd², possibly even or nonsquarefree".** Promote this to an explicit remark after (4) in §2,
   since (4) is stated only for "odd squarefree g". The proof is fine: only `det = g` and the g-divisibility step are used.
7. **§8.3.** State the van der Corput margin explicitly (`.049·.01/2^{18} ≈ 1.87·10^{−9} > 10^{−9}`), because it is
   tight.
8. **Wording.**
   * §8 opening: "the last label is itself short" is opaque.
   * §8.2: "STABLE (6),(15) at index R" should say that this is the stage-R instance, valid because (15) is imposed through
     index R.

## 5. Coverage

* **Checked by hand:**
  * all of §8 (§§8.1–8.4), including every exponent comparison and deletion total;
  * the interfaces §5 (9), (10) and the signs; §6's (11) template; §7 (14);
  * the extension of (4) to general g;
  * STABLE (3), (6), (15), the §8.2 ranges, the §9 constants and the §3 inverse count;
  * the STABLE `6a5185798 → dab8415db` diff.
* **Replayed numerically** (one scratch dir `mktemp -d`, uv + sympy, `ulimit -v 2GB`, under 40 s): the van der Corput
  margins, the ratio range for `log F_*/log N_*`, the recursion threshold for `R = ⌊log w/(2 log 12)⌋`, the reciprocity
  sign `(r/k) = (p/r)` (20000 random cases), and `E cos² ≤ 1/2`. No sweeps.
* **Not checked:**
  * §§5–7 in full: §6's sieved rank deletion and §7's (15) hyperbola. These are used by Theorem §5, not §8.
  * STABLE §8.1's congruencing proof of (16) and §8.2's (17).
  * The GRH / Weil / Erdős–Turán / fundamental-lemma inputs.
  * §§1–4 beyond the prior review.
  * No Lean.

## 6. Bottom line

* The §8 join is sound as far as checked: STABLE's prefix with the last debt re-chosen, then the marker/bank level with
  §8.1's block-reserve cover and §8.3's sign deletion.
* It yields, at `K^{1−o(1)}` levels, a minimum among all lifts with `x/G ≤ X_R p^{10^{−12}}`, at scale `K2^{−(1+o(1))L^{.8}}`.
* The rivals that remain uncontrolled are those with `P < G < x/P`, or with `G ≤ P` and `d > p^ξ`. The note states this
  correctly.
* NULL triage. No STATUS change.
