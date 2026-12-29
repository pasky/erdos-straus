# REVIEW_SIGN_OPUSD — hostile cross-lab review of SIGN §5 at `caf8aa316`

Reviewer: Opus (Claude), independent of the Astra author. Object: `git show caf8aa316:notes/z129/SIGN.md`, i.e. the diff
`d7d5ef947..caf8aa316` restricted to the lane note: new §5 and the new §0 "Result (§5)" line. There are no lane scripts or
data in that range; the other files in the diff are FLAT reviews and are out of scope. Dependencies read at their pins:
CHARGE §3 (`8c30c331b`) and RELAY §3 (`a25cbebb2`).

**Verdict: ACCEPT-WITH-FIXES.** The mathematics of §5 is correct as far as I could check it by hand. Every fix below is
about form or scope, and none of them changes the theorem. **No CLAIMED proof or disproof of ES, and no major flaw.**
Triage NULL is correct (positive almost-all partial descent, no terminal debt 1). STATUS delta: none, agreed.

## 1. Coverage

Hand-checked line by line:
* the §5 arithmetic (6): integrality, k ≡ 3 mod 4, 0 < k < p, x = b_i V_i, the gcds, and the lift's credit and debt;
* the χ(m_i) = −1 bit;
* the CHARGE §3 lock in full: both cases, both types, and the nonzero-dividend step;
* applicability of CHARGE (2) at the §5 sizes;
* disjointness and uniqueness of successors, the Bernoulli structure, the means μ_i, the recursion (7) and its induction;
* the interval transfer, including its r-dependence;
* the quantifier ranges of r, J, δ and c_β;
* the simultaneity across r;
* the sharpness obstruction.

Replayed in a `mktemp -d` scratch (uv + sympy, ulimit 2 GB, under 150 s, one process; script not committed):
* **Exact-minimum links.** Toy bands r = 2, T = 2, so b₀ ∈ (128,256], b₁ ∈ (16,32], b₂ ∈ (2,4]. Five chains at random
  primes p ≡ 1 (4) near 10³⁰, two levels each (10 levels):
  * all the arithmetic asserts pass, and χ(m_i) = −1 at every level;
  * CHARGE (2) holds numerically;
  * a **brute-force search over all lifts** (both T, every G | x, every d | x/G, every h < W) finds no competitor below
    W. The exact minimum is confirmed independently of CHARGE §3.
* **Falsifier.** At small p (10⁷–10⁹, where (2) fails), 1 of 18 chain levels has a cheaper lift: p = 555237997, chain
  [182,32,3], level 0, G = 5, u = 32674, h = 17 < 32. So the "sufficiently large" in the lock is substantive, not
  decorative.
* **Independence model.** The rate of P(chain exists) on 3000 primes near 10³⁰ is 0.0087. A uniform-digit Monte Carlo
  (20000 draws) gives 0.0081. They agree.
* **Obstruction toy.** For p ≡ 1 mod 840·∏_{l ≤ 200} l, there is no negative label in the last band, as claimed.

Not checked:
* §§1–4 were not re-audited. They are covered by REVIEW_SIGN_OPUS and REVIEW_SIGN_OPUSB at `d7d5ef947`. I only
  spot-checked the integrality of (4).
* The rest of RELAY, beyond the moment and transfer template that §5 borrows.
* Asymptotic constants, and anything at a genuinely asymptotic size: the toy is far from U^β·8^r.
* Priority and literature.

## 2. Line-by-line audit of §5

**Arithmetic (6).** These all hold:
* With m = 4b_i − 1 we have 4b_i ≡ 1, so 4(p + b_i b_{i+1}²) ≡ 4p + b_{i+1}² ≡ 0. Since m is odd, m | p + b_i b_{i+1}²,
  which is equivalent to m | p + 4b_i²b_{i+1}².
* k ≡ 1·3⁻¹ ≡ 3 (4).
* 4x = (4b_i p + 4b_i²b_{i+1}²)/m, so x = b_i V_i.
* A common prime of b_{i+1} and V_i would divide p. So d = (b_i b_{i+1}, b_i V_i) = b_i, with credit b_i and debt
  b_{i+1}.
* t = (p + 4u²)/k = m_i, so the complementary label is m_i.
* (−4p/m) = 1, and m ≡ 3 (4) with reciprocity gives χ(m_i) = −1.

**The CHARGE §3 lock**, with R = b_i²b_{i+1}², g = 1, D = b_i, W = b_{i+1} > T > 1. I re-derived the whole proof:
* x ≡ −R (k) and (R,k) = 1, because R < p;
* the dividends in (3), and the nonzero case of I (otherwise R | x forces W = 1);
* case v ≥ k/2: use d ≤ 2x/k;
* case d ≥ k/(8RW²): use Gv² ≤ x²/d²;
* the conclusion G = gb², bd | D.

It is correct. The sizes: x/k ≈ b_i, R, W ≤ U^{β+o(1)} and k ≥ H^{.5−o(1)}, so (2) holds by size, uniformly over the
location of the interval.
* **Uniformity in r** holds because 8^r = U^{O(1/log log U)} = U^{o(1)} on the stated range of r.
* **Minimizers.** The lock does not make the minimizer unique. Credits b·b_i with b² | x are possible. "The credit is
  b_i" refers to the exhibited lift, which is all the theorem needs.

**Disjoint conditional moments.**
* The bands (4·8^{r−i}T − 1, 8·8^{r−i}T − 1] are pairwise disjoint, so the digits are independent across layers.
* Successors satisfy b_{i+1} ≤ 2·8^{r−i−1}T < m_i/16, so distinct successors have distinct squares mod the prime m_i.
  Hence the events are mutually exclusive.
* There is at most one forward continuation per vertex. Therefore N_{i+1}(b) ∈ {0,1}, and each vertex variable at layer
  i is Bernoulli with mean N_{i+1}/m. "Sum of independent Bernoulli variables of mean a_i N_{i+1}" is therefore
  **correct**. It does depend on the {0,1} remark, which the text states only implicitly (fix F5).
* μ_i = N_r ∏_{j ≥ i} a_j.
* a_i ~ log 2/(2 log X_i) with X_i ∈ [U^β, U^{β+o(1)}], so a_i ≍_β 1/log U, uniformly.
* Then μ₀ ≥ (T/3)·exp(−r(log log U + O_β(1))) ≥ U^{1+3(β−1)/4−o(1)}, which beats the stated U^{1+(β−1)/2}.
* (7) checks:
  * the split N_i − μ_i = (N_i − a_iN_{i+1}) + a_i(N_{i+1} − μ_{i+1});
  * the conditional Bernstein/Latała bound ‖S − λ‖_{2J} ≤ C(√(Jλ) + J);
  * Minkowski, and ‖λ‖_J ≤ a_i‖N_{i+1}‖_{2J} ≤ μ_i(1 + D_{i+1}).
* The increments are ≤ C(√(2J/μ₀) + J/μ₀) ≤ C′U^{−(β−1)/4}, because J ≤ U/log U. Summed over r ≤ log U steps they stay
  ≤ U^{−(β−1)/5} ≤ 1, so the induction closes.
* The centring is at the **constant** μ₀. That is cleaner than RELAY's random Λ.

**Transfer for growing r.** This is where I pushed hardest.
* #paths ≤ (2T)^{r+1}·8^{r(r+1)/2}. Since r ≤ log U, this is U^{O_β(r)}. The quadratic exponent is harmless only
  because of that range; worth one clause.
* A product of 2J path indicators is empty or a single class mod the lcm. Its interval error is therefore ≤ 1/H, which
  is even better than the note's period bound.
* The binomial expansion gives total error ≤ (2·#paths/μ₀)^{2J}/H = exp(O_β(rJ log U))/H = H^{O_β(δ)−1}, because
  rJ log U ≤ δU. **This is independent of r**, since J ∝ 1/r. So H^{−.8} holds for small δ(β).
* Markov at N₀ = 0 gives exp(−2δ(β−1)U/(5r)) + H^{−.8}, plus the discarded p ≤ H^{.5}. With c_β ≤ min(1, 2δ(β−1)/5)
  and r ≥ 2, every term is O(H exp(−c_βU/r)).

**Quantifiers.**
* δ and c_β depend on β only, and the threshold H₀(β) does not depend on where the interval sits.
* J ≥ δU/(log U)² − 1 ≥ 1.
* The range of r is nonempty only for H ≥ H₀(β). That is implicit and harmless.
* Truncating a longest chain from the front reproduces (5) exactly for every shorter length. But see F4 on the bound.

**The sharpness obstruction.**
* Q = 840·∏_{l ≤ 100T} l = exp((100 + o(1))U^β) = H^{o(1)} for β < 1.
* p ≡ 1 (Q) makes (m/p) = (p/m) = 1 for every prime m ≤ 100T. Every last label m_{r−1} ≤ 64T is among them, so the
  link bit fails.
* p ≡ 1 (840) is a Mordell class, so the claim "even on hard primes" holds.
* The H^{1−o(1)} count is correct under GRH. It is also available **unconditionally** from the quantitative Linnik bound
  π(x;q,a) ≫ x/(φ(q)√q log x) for x ≥ q^L, because Q = H^{o(1)} (optional relabel).
* The boundary β = 1 is not covered by either side, and the note correctly says "below".

## 3. Debate points (no fix needed unless noted)

* **Is "power saving per interval" fair?** The count is relative to H, not to the primes in the interval. At height N
  with log N ≳ H^{c/r}, the bound exceeds π in the interval and says nothing (F2). For (H,2H] it is a genuine
  H^{1−c/r}.
* **"Stronger exception estimate than RELAY".** The statements are not comparable: RELAY reaches debt 1, §5 does not.
  The note says this itself ("most importantly no terminal debt 1"). It is acceptable as worded.
* **Novelty and weight.** §5 is a survival count for a random layered graph. It is honest that the endpoint debt is
  (log H)^β and that a fixed terminal (debt 1) gives mean ∏a_i < 1. The "free terminal band" remark correctly
  identifies why adding steps cannot reach 1. This is a real limitation and the note already states it, so it is not a
  flaw.
* **Sterility.** "Each x is sterile" is CHARGE §3's no-ES-completion statement at one x with W > 1. It is scoped to one
  x and never to p. Fine.

## 4. Required fixes (by location)

* **F1, §0.** The second "Result (§5…)" line sits between Scope and Review, outside the AGENTS §0 format. Do one of the
  following:
  * fold it into Result/Label/Scope;
  * keep it as an explicitly labelled §5 sub-block, and give §5 its own Scope: almost all p ≡ 1 (4) per interval of
    length H, terminal debt ≍ (log H)^β rather than 1, no pointwise claim.

  In either case, add the standard Bernoulli moment inequality and the CRT to the §5 inputs, and update "Review:
  pending" to cite this review and the other §5 reviews.
* **F2, §0 Result (§5) and the §5 Theorem.** State that the exceptional count is relative to H, and that it is
  non-vacuous only when the interval's prime count exceeds it, e.g. for (H,2H]. Replace "logarithmic-scale debts" with
  "debts ≍ (log H)^β, β > 1".
* **F3, §5 Proof, "the same calculation as CHARGE §6 gives multiplier 1".** CHARGE §6 does not exist at the pinned
  `8c30c331b` and is not an ancestor of `caf8aa316`; it appears only from `ffbe2958f`. Either pin `ffbe2958f`, or inline
  the one line: t = 4Aλ − 1 with A = b_i gives λ = 1 < b_{i+1}, whereas compact II needs λ ≥ b.
* **F4, §5 Theorem, "simultaneously for all the indicated lengths".** State the bound: all r ≤ R hold simultaneously
  outside O_β(H exp(−c_βU/R)), by truncation or a union bound.
* **F5, §5 Proof.** Say explicitly that the uniqueness of continuation makes N_{i+1}(b) ∈ {0,1}, which is why each
  vertex variable is Bernoulli. Add "#paths ≤ (2T)^{r+1}8^{r(r+1)/2} = U^{O_β(r)} since r ≤ log U".
* **F6, optional, §5 "Scope of the logarithmic threshold".** The GRH dependence can be dropped via quantitative Linnik.
  Note that β = 1 is open on both sides.

Triage: **NULL** (agreed). STATUS delta: none. Not FRONTIER material, beyond at most an optional §6 merge on "free
terminal band ⇒ no fixed-terminal iteration" if the orchestrator wants it.
