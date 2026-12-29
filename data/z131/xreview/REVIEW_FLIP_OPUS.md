# Hostile cross-lab review of z131 FLIP (Opus), at `c34429bf1`

Reviewer: Claude Opus (side agent z131-rflip). Author: Astra. Object: `notes/z131/FLIP.md` at `c34429bf1`. I also read
`notes/z131/DENSE.md` at `76f61b8d4`, SWAP §3 for the arc template, and spot-read DENSE §§2–3.
`git diff a0563abc2..c34429bf1` touches only `notes/z131/FLIP.md`, so there are no scripts or data to replay.

**Verdict: ACCEPT-WITH-FIXES.** I found no substantive gap in §§1–5 at the level of detail of the note. All the fixes
are about form, label or scope. **No CLAIMED proof. ES is not affected.** I agree with triage NULL and STATUS delta none.

## 1. What was checked, and how

| part | method | outcome |
|---|---|---|
| §1 lift construction (g, g₁, g₂, z, Dirichlet a, c, G, d₀, u, d, credit, debt, `Gu²` size) | by hand, line by line, plus a toy replay (§4 below) | correct |
| §1 Consequence (B ≤ L^.15, DENSE (1) minus the bad mass, X^{1−o(1)} distinct b) | by hand | correct, given DENSE |
| §2.1 arc equidistribution | by hand: the phase ratio log Y/log Z ∈ (18.99, 19.01) uniformly for m ≤ p^{2σ} and j ≤ p^{10⁻⁹}; the 20th-derivative window; 18 Weyl–vdC steps; the second-derivative test; Erdős–Turán; summing the errors over f and residue pairs | correct (§2.1 below) |
| §2.2 profiles, deletions, Bonferroni counting rule, (3) | by hand | correct as a sketch |
| §3.1 near-subset moment (6), Markov | by hand: the row-determination, pivot, summation-by-parts and Markov exponents | correct |
| §3.2 outside-M divisor moment | by hand: the block packing, `τ(d)/d`, the Euler product and the size of η | correct, with η astronomically small (fix F6) |
| §4 flip, (7), §4.1 (8), §4.2 (9) | by hand: I re-derived both Stirling exponents and the identity `R = Δ_x − ∑h(a_iℓ−1)`; flip identity checked numerically | correct |
| §5 margins and the bound for H − .7D₁ | numerically (§4 below) and by hand | correct; the .1443 margin is tight (true value .144351) |
| F1 screen (odd squares) | toy replay | confirmed |

**Not checked:** CHARGE §3 (the unrestricted lock), BIT §2, the SIGN lift dictionary ("debt one suffices for ES"), the
GRH prime-character estimate as stated, the full DENSE §2 root-interval argument (spot read only), effective onsets,
priority, and the side remark "Uniform variant for DENSE" in §3.1 (checked only that ∑e_i ≤ 100ℓ is unchanged). I also
did not check in detail that every Bonferroni/CRT expansion actually stays inside the moduli covered by §2.1.

## 2. Hand checks of the sharpest points

### 2.1 Arc equidistribution (priority item)
* `V ≡ v mod m` holds exactly when `{p/(4Bmt)}` lies in an interval of length 1/m. Correct.
* On the progression t = t₀ + ms, the phase `φ(s) = jp/(4Bm(t₀+ms))` has `|φ^{(i)}| ≍_i Y Z^{−i}`, each with constant sign.
  Take Y ≈ jp/(4mX) and Z ≈ X/(Bm). For m ≤ p^{2·10⁻¹⁴}, j ≤ p^{10⁻⁹} and B ≤ L, the ratio is
  (.95 ± 10⁻⁹ ± 2σ)/(.05 − 2σ − o(1)) ∈ (18.99, 19.01). Correct.
* After 18 differencings with shifts h ≤ Z^{.01}, the second derivative is `∏h · φ^{(20)}` averaged, so it lies in
  (Z^{−1.01}, Z^{−.81}) up to constants. The note's window (Z^{−1.02}, Z^{−.80}) is correct. The second-derivative test
  gives a normalized bound `λ^{1/2} + (Zλ^{1/2})^{−1} ≤ Z^{−.4} + Z^{−.49}`, which is O(Z^{−.3}). Undoing the squaring
  gives `Z^{−.01/2^{18}}`.
* Z ≥ p^{.0499} eventually, so this saving is ≥ p^{−1.9·10⁻⁹}. Erdős–Turán with K = p^{10⁻⁹} then gives discrepancy
  ≪ L p^{−10⁻⁹}. The normalized error per pair is ≲ p^{−10⁻⁹}/m, which is better than the stated O(p^{−10⁻¹⁰}).
* The extra divisor f: the total error over all f ≤ p^σ and all φ(f)·p^{o(1)} pairs is p^{σ+o(1)−10⁻¹⁰}, which is
  power-small. Correct.

This is the same template as SWAP §3, which earlier Opus reviews accepted (ratio 13.28, 12 steps). Nothing new can go
wrong here.

### 2.2 Profiles and the counting rule
* Local probabilities in the arc model: x = BtV gives (2r−1)/r²; k = 4BtV − p gives (r−1)/r²; F gives (1+(−p/r))/r.
  These agree with the note.
* Deletions:
  * squares and overlaps: ≪ L^{−19};
  * more than 100w M-primes: `(5w)^{100w}/(100w)! ≈ L^{−199.6}`;
  * second moment E W² ≤ ∏(1+6/r) = L^{6S}.

  Cauchy–Schwarz then gives W-cost ≤ L^{−6}. Correct.
* Bonferroni through even order d > 10⁴w: the independent-model tail `(6w)^d/d!` is negligible against e^{−6w}. The
  term count and the moduli are exp(O(w)L^S) = p^{o(1)}. Correct.

### 2.3 Multiplicity moment (6)
* The block columns lie in span(𝟙, 0⊕V_i), of dimension ≤ d_i+1. So d_i+1 coordinate rows determine the block, and the
  number of matrices is ≤ ∏R_i^{d_i+1}. This uses the per-block profile, which matters for F: R_i = binom(m_i, ⌊.6hw⌋).
* Pivots: inverting a nonsingular integral (−1,0,1) minor confines each pivot log to an O_q(1) interval. That interval
  sits at log-height ≥ L^{(i−1)h} because the pivot stays in its block. Chebyshev's bound then gives O_q(L^{−(i−1)h}).
* Summation by parts: `∑ d_i c_i ≤ d_1 · max(0, max_s ∑_{i≤s} c_i) ≤ qΔ`.
* Total exponent: ≤ 100ℓ + 2 + qh + qΔ < 200 + q(Δ+h).
* Markov at q = 10⁶, h ≤ .0005: L^{200−1500}. Correct.
* Heuristic check: for typical a = 2, Δ_x = (2ℓ−1)S = .386S, which matches 2^{2w}/L divisors per dyad. Good.

### 2.4 Rank detection, the flip, and (8)/(9)
* Rank failure after deletion gives a nonzero F₂-functional, that is a squarefree d | k, which annihilates all but
  ≤10⁻⁶w columns.
* The flip `(r/k) = (−k/r) = (p/r) = χ(r)` uses k ≡ 3 mod 4, k ≡ −p mod r and p ≡ 1 mod 4. Multiplicativity in the
  denominator handles non-squarefree k/d.
* The tested characters are nonprincipal: `(·/f)` for squarefree f > 1, and `(·/f)χ` ramified at p, including f = 1.
* §4.1: the f-sum convolution `∑_s (hw)^s/s!·(hw)^{m−s}/(m−s)! = (2hw)^m/m!` and the off-M Euler product L^{η+o(1)}.
  The resulting exponent reproduces E exactly; I re-derived it.
* §4.2: per dyad the exponent is ∑h[a − a log a − aℓ + j − j log j + jℓ] − 3S. Adding 1 for the O(L) dyads gives
  −∑h[D₁(a)+D₁(j)+(a−j)ℓ] + η. Multiplying by L^{Δ_x+.003}, via D₁ = D₂ + aℓ − 1, gives (9) with R ≥ 0. Correct.
* The multiplicity bound is pointwise in x, applied only to x of retained b, so there is no change of measure. I agree.
* ε₀: `∑_{i≤10⁻⁶w} binom(100w,i) ≤ L^{1.95·10⁻⁵}`, which is below L^{.0001}.

### 2.5 §5
* The two minima are `2(1−2^{−.3}) + 1 − 2^{.3} = .144351` and `2(1−2^{−.6}) + 1 − 2^{.3} − .3 = .149348`. Grid
  minimisation agrees.
* `max_{t≥.6}(H − .7D₁) = .965141` at t ≈ 1.7911. H′ − .7D₁′ is +.00071 at 1.79 and −.0060 at 1.80. The stated
  concavity argument therefore gives < .966.
* Final margin: .1443·.999 − (.002 + .3·.0041) = .1409 > .13.
* **Consistency cross-check (worth adding to the note):** (3) and (5) without the rank test bound the *total* W-mass by
  `L^{max_t[H(t)−D₁(t)]−1} = L^{−D(.6)}` per unit S, with the maximum at t = 1.6. This matches DENSE's lower bound
  `L^{−η−SD(.6)}`. So DENSE's supply is essentially sharp, and FLIP's bad-mass bound L^{−.13} sits strictly between the
  two. There is no contradiction.

### 2.6 §1 algebra
* g₂ | V because g is squarefree and g₁ = (b,g).
* The target `−Tg₁²/(4gb²) = −Tg·(g₁/(2gb))²` is a square mod k exactly when −Tg is a square at every prime of k
  (Hensel, k odd).
* c > 0 because a | B | b and (b,k) = 1.
* g₁a² | b since (g,B) = 1.
* Gd₀ = bg₂ | x.
* `4Gu² ≡ 4gb²z²/g₁² ≡ −T`.
* d = d₀(c, V/g₂).
* Debt c/(c,V/g₂) ≤ k/(A+1) < 4b/(A+1). This is < b once A ≥ 4, i.e. w ≥ 100.

## 3. Required fixes

* **F1 (§0 Result), form.** "`10⁻⁶ log₂p` columns" is ambiguous: it reads as 10⁻⁶·log p/log 2, which exceeds the
  number of columns (≤ 100w). Write `10⁻⁶ log log p` (= 10⁻⁶w) as in §1.
* **F2 (§0 Label), label/dependency.**
  * DENSE at `76f61b8d4` has **Review: none** and is *not an ancestor* of `c34429bf1`. The link `DENSE.md` dangles at
    this commit (sibling branches `side-agent/z131-dense` and `-flip`).
  * The label must say that the §1 Consequence is relative to the **unreviewed** DENSE (1). Both notes must land
    together.
  * State that the Weighted rank theorem (1) itself does not depend on DENSE.
  * Add the tools used but not listed: Markov, Cauchy–Schwarz, Chebyshev/Brun–Titchmarsh for primes in log-intervals
    of bounded length, the Weyl–van der Corput inequality, and summation by parts.
* **F3 (§1 last paragraph; §0 Scope), scope wording.**
  * "There is no assertion of a second drop between unrestricted minimizing lifts" reads as false: the note *does*
    prove that the third-level unrestricted minimum is ≤ 4b/(A+1) < b, so minimum *values* fall H → b → O(b/w).
  * Reword. What is not claimed is a strict whole-debt *transfer* into a third-level minimizer: its credit need not
    contain b, and its debt need not be the constructed one.
  * Likewise, "not … a decrease of the minimum over levels" should say "not a decrease of min_k (minimum debt at k)
    below what is already available, nor debt 1".
* **F4 (§5, first sentence).** "It is an upper bound since the smaller bound is one" is garbled. Replace with "since
  min(U,V) ≤ U^{.7}V^{.3}".
* **F5 (notation).** R denotes both the near-subset count (§3.1) and the tail term in (9). Rename one.
* **F6 (§1 / §3.2), constants.** Make the order of choices explicit:
  * σ = 10⁻¹⁴, then C = ⌈10/σ⌉ and Q = 10⁵;
  * then η < 2^{−(CQ+1)} (astronomically small, still fixed) and η ≤ .001;
  * then N ≥ 2000 (h ≤ .0005), using the same partition and η as in DENSE, whose η ≤ .005 is then satisfied;
  * then p sufficiently large.
* **F7.** Update the Review line to cite this file.

Optional:
* §3.1: say explicitly that P′^{−1}(box) lies in a box of side O_q(1).
* §4: note that for non-squarefree k the annihilating set may be the odd-exponent primes.
* Add the sharpness check from §2.5 above.

## 4. Replays (all in `mktemp -d` scratch, `ulimit -v 2000000`, `timeout ≤ 120`, one process, < 5 s each)

* **Constants** (`uv run --offline --no-project python`): the values in §2.5; D(.6) = .093505; `(5e/100)^{100}` ⇒
  −199.57 w; ε₀ exponent 1.94·10⁻⁵ w; 2^{−J/2} ⇒ L^{−.208} in DENSE.
* **§1 toy algebra** (sympy 1.14).
  * Setup: 25 primes p > 10¹¹ in the six Mordell classes; 40 random b = 36·[10³, 10⁴) each; A = 3, B = 36. Columns are
    all primes > 3 dividing x; rows are the distinct primes of k.
  * Asserted at every step: k ≡ 3 mod 4, 0 < k < 4b, (k,x) = 1, the square condition, the existence of z, c > 0,
    g₁a² | b, G | x, k | T+4Gu², d = d₀(c,V/g₂), credit = bg₂(c,V/g₂) ≡ 0 mod b, and (A+1)·debt ≤ k < 4b.
  * Result: **1000 levels, 1479 lifts (T = 1 and p), 0 failures.**
  * Flip identity (r/k) = (r/p) for r | x: **3552/3552**.
  * At this toy size 346/1000 matrices are rank-deficient (expected; asymptotics are not tested). 160 of these come
    from χ(r) = +1 on every column, which is the f = 1 test.
* **F1 screen**: at p = n² (n = 10⁵+7, 10⁵+13, 10⁵+19, 10⁵+31), the odd-exponent row set of k annihilates every column
  in **194/194** levels. Rank therefore always fails at odd squares, as the F1 line says.

## 5. Triage

NULL (pointwise partial descent), STATUS delta none: agreed. It is a positive partial step of the SWAP/DENSE kind. It
neither proves a third lock nor reaches debt 1. After F1–F7 the note can record "cross-lab Opus ACCEPT-WITH-FIXES". It
inherits DENSE's open review status until DENSE itself is cross-reviewed.
