# REVIEW_RADIAL_OPUSB — hostile cross-lab review of RADIAL (z135), §0, §1 (lower half + path interface), §§4–6

Reviewer: Claude Opus (side agent z135-rradialb). Target: `notes/z135/RADIAL.md` at `e464a87e8` (diff `f5a0ead89..e464a87e8`
touches only the note, so there are no lane scripts or data to replay). Author lab: Astra (GPT). §§2–3 (upper bounds) and §7
(repeats) belong to a separate reviewer. I read them only where §1/§§4–6 cite them, and I give no verdict on them.

**Verdict: ACCEPT-WITH-FIXES** for §0, §1's lower assertions and path interpretation, and §§4–6. All fixes are minor
(clarity and scope). I found no mathematical gap in the lower-bound second-moment argument or its transfer to primes.
No CLAIMED proof of ES. Triage BARRIER-SCOPED agreed. STATUS delta none agreed.

## 1. Coverage

**Checked by hand, line by line:**
* §0 Result, Label, Scope and the screens.
* §1: the exit (1), the payment, the lower-assertion list (2), and the path interpretation against VEER §1, §2 (test B),
  §4 (normalization and actual minima), HINGE §2 and PUSH §1 (hypotheses only; I did not re-audit those notes).
* §4: label counts (8), the caps, the tag construction and the tag mass (9).
* §5.1: (10)–(13). §5.2: the rank 2, 3 and 4 cases and (14).
* §6: the Bonferroni truncation, the moduli, the multiplicities, the BV transfer and the final Chebyshev step.

**Replayed** (uv/sympy, `mktemp -d` scratch, ulimit 2 GB, under 45 s each, one process):
* The color-pair bounds D_h, found by exhaustively enumerating spans of the 16 paired columns.
* κ₃ and κ₄, and the exponents `κ_h+3−3h`.
* The Bonferroni exponent `100 log(2e/100)`.
* The tag exponent budget.
* The `1−2/l` versus `(1−1/l)^k` comparison at l=3.

**Hand-verified:**
* Both Egyptian triples of VEER §1 used by the exit (X: `AUV, pAUt, pAVt`; Y: `AUt, pAUV, AVt`) give 4/p exactly.
* The opposite-divisor sums `rs+M≡0` (when s≡r) and `r+s≡0` (when s≡−r).

**Not checked:**
* §§2, 3 and 7.
* HINGE, PUSH and VEER internals.
* No numerical test of the scale theorem at all. One would be meaningless: the tags need `P^.001`-sized primes, and the
  constants come from Siegel–Walfisz, so they are ineffective.
* No priority check.

## 2. §1, lower assertions and path interpretation

* **Heuristic consistency.** The mean is μ ≍ J·F/Q² with F ≍ L³ and log Q ∼ 3w. This gives T = L³/w, L³ and L³w for
  J ≍ Q/log Q, Q and Q log Q, matching the table. With Q = T/K one gets μ ≍_{B,δ} K, as in (11).
* **(2) is delivered by the construction:**
  * r = a r₀ ∈ (P^.001, P^.0025], s = b s₀ ∈ (P^.004, P^.0055] and M = q M₀ ∈ (P^.02, P^.0305]. This uses r₀s₀M₀ ≤ P^.0005,
    and the I-used primes contribute ≤ P^{4.05/w}; see fix F2.
  * s ≡ σr holds by the class of a, and M ≡ −r² ≡ −s² by the class of q.
  * r^{2j} ≢ 1 holds via b and s^{2j} ≡ r^{2j}.
  * M ≡ 3 (8) and odd y give M+y² ≡ 4 (8), so G_y is odd.
  * The lift exclusions at l | R, the excluded classes mod l² for l ≤ B, the BT tail for B < l ≤ P^.004, and the
    integer count beyond P^.004 together give squarefree G_y coprime to R.
  * ν_l(N)=1 is the meaning of activity.
* **Path interface (VEER §4):**
  * Take m=M, d=4N/M, D=N/M, e=1 and (r₁,r₂)=(s,r).
  * Then r₁>r₂ and r₁²<M, since s² ≤ P^.011 < P^.02.
  * W₂ = rs | D, and cut j=1 is funded.
  * z₁ ≡ σ = 1 is trivial in H/⟨−1⟩, so test B holds at j=1. This gives T = rs, U/V = rs/M and credit N/M ∋ r.
  * σ = −1 would be test A.
  * d(M−s²) > 2v holds in both rows.
* **Minima:**
  * X: HINGE §2 needs h=1, v=R>1, G_y squarefree with (G_y,R)=1, and G,v,y ≤ p^.06. All hold.
  * Y: PUSH §1 needs (G_y,y)=1, which follows from (M,y)=1. S(G_y)=1 since G_y is squarefree. (y,S(d/4))=1 since
    ν_l(N)=1 for l | y. Hence W=y. The size inequality holds as in VEER §4 since m ≤ p^.0305.
  * I agree these are actual unrestricted minima at every large p of the event, deterministically. No averaging enters
    there.
* The note correctly says that the third line (σ ≠ ±1) is a count of candidates and does not pay.
* "Order" is used only in the stated in-probability sense with η-dependent K. The monotonicity remark ("any factor
  tending to ∞") follows from the fixed-K statement.

## 3. §4, tag mass (9)

All steps check:
* **b avoidance:** at most ∑_j (2j)^{ω(R)} = Q^{o(1)} bad classes, so the BT loss is Q^{o(1)}/φ(R) → 0.
* **a in one class:** Siegel–Walfisz (SW) gives mass ≍ 1/φ(R).
* **q:**
  * One class mod R, plus one class mod 8.
  * Each l^k ∥ R excludes ≤ 2 of the l lifts. Then ∏_{l|R}(1−2/l) ≥ (φ(R)/R)^{2.71} ≥ c^{2.71}, because at l=3,
    1/3 = (2/3)^{2.71}; it is absolute.
  * Each l ≤ B excludes ≤ 2 of the l(l−1) unit classes.
  * The combined modulus is O_B(R²) = L^{O(1)}, so SW applies.
* **The BT tail** for B < l ≤ P^.004 uses modulus R l² ≤ P^.0081 ≪ q^{1/2}, giving a loss ≪ 1/(B log B·φ(R)).
* **For l > P^.004**, we have l ≤ √V P^.00025, and the reciprocal-weighted count is ≪ P^{−.004} + V^{−1/2}P^{.00025}.
  This is negligible against 1/φ(R).

c₀ is absolute once B is large, as claimed.

## 4. §5, moments

* **(10)–(11).**
  * The coloring weighting makes activity independent with probability 4/(l+3).
  * Cap 1: mean 4w+O(log w), variance O(w), so Chebyshev gives loss O(1/w).
  * Cap 2: the use count is O(log w), so Markov gives O(log w/√w). The log-product bound ≤ 3δL+O(1) and Markov give
    ≤ 15000δ. So the "O(δ)" constant is about 1.5·10⁴, which is ≤ 0.15 at the note's δ < 10^{−5}. That is fine for
    "δ sufficiently small"; see fix F3.
* **(12).**
  * Tags cannot be shared between distinct shifts: l > 2Q > |R−S|.
  * At a shared preliminary prime with l | R−S: E[(1+3X)(1+3Y)] ≤ 1+15/l, and (1+15/l)/(1+3/l)² ≤ 1+9/l. Correct.
  * The tag factor is exactly c₀/φ(R)² per side, by definition of C. The correction for coinciding tags has the right
    sign (probability 0).
* **(13).** The average of the excess is checked: BT 1/φ(d) for primes, 1/d for line 2, τ(d)/d via the e ≤ √(2Q)
  divisor sum for line 3. Also ∏(1+9/(l(l−1))) − 1 and ∏(1+18/l²) − 1 are ≪ 1/B, and the d > Q^.25 tail is
  Q^{−.25+o(1)}. The step from the uncapped c₀F_R/φ(R)² to the capped μ_R costs (1−O(δ))^{−2}, as stated.
* **§5.2, rank 3/4.**
  * The exponent columns are correct.
  * The four points v₀, v_r, v_s, v_M have no three collinear. Both projections have rank 2 because of the tags.
  * D₄ = 16 holds. D₃ ≤ 8 is a valid bound. My enumeration gives max 8 over all hyperplanes, but that maximum is attained
    only with a rank-1 side, which the tags exclude. With both projections of rank 2 the maximum is **6**, so the
    note's bound is conservative (optional remark).
  * The pivot step works: an invertible h-minor, the adjugate giving x^{det} = c, and ≤ |det|^{ω(R)} = Q^{o(1)} roots
    using cyclicity at odd prime powers. It is valid only because pivots avoid I₀, where BT in classes mod R fails.
  * Class sums are ≪ w/φ(R) in I (since l > exp(w²) ≫ R), ≪ (1+log w)/φ(R) in I₂, and ≪ 1/φ(R) for the tags.
  * κ₃ = 5.8069 and κ₄ = 8.6142 replayed. So κ₃+3−9 = −0.193 and κ₄+3−12 = −0.386.
  * The cap is essential: uncapped, e^{(D−1)λ} gives L^{7} and L^{15}, which would make both exponents positive. The note
    says so.
  * Margin warning: the Q^{o(1)} root counts D^{ω(R)} and the w^{O(1)} factors decay only like L^{O(1/log w)} against
    L^{−0.19}. This is asymptotically correct, but "P sufficiently large" is beyond astronomical (see F4).
* **§5.2, rank 2.**
  * The graph-of-an-isomorphism argument holds.
  * The supports of used primes outside I₀ agree.
  * The tags coincide because of the disjoint tag intervals and because all preliminary primes are ≤ P^δ < P^.001.
    Hence φ = id.
  * The two I₀ congruences are forced (σ² = σ'² = 1). If both are rational identities, unique factorization makes the
    small colors equal; otherwise R | H ≠ 0 with log|H| ≪ w^{5/2}.
  * The divisor count gives Q^{.8}·exp(O(w^{1/2})) = Q^{.8}L^{o(1)}. The total is Q^{−1.2}L^{3+o(1)} → 0.
  * The diagonal is ≤ μ because the weights are ≤ 1. (14) follows.

## 5. §6, transfer to primes

* Enumerating full active sets only in I is legitimate. In I₀ ∪ I₂ a coloring is determined by its used primes, so no
  absence test is needed there.
* **Bonferroni.** The inequalities hold pointwise. The truncation gap is ≤ L^{22+o(1)}·(2λ)^{j}/j! at j ≈ 100w, which is
  L^{22−291} (100 log(2e/100) = −291.2 replayed). The bound L^{22} = label pairs L^{6+o(1)} times ∏(1+16/l) ≤ L^{16}.
  The 2λ is valid because joint activation at two shifts is impossible in I.
* **Moduli.** The product of tag and used primes is ≤ P^{.0375} per shift (.002+.005+.03+.0005 replayed). The I part is
  ≤ Z^{109w} = P^{109/w}. Squared, with the factor 8, this is < P^{.2}, well inside BV.
* **Multiplicity.** A modulus determines its prime set and exponents. Statuses per prime are bounded, so the multiplicity
  is C^{O(w)}·L^{6} = L^{O(1)}, with exponent independent of the BV saving A. Hence the total error is
  L^{O(1)−A}·P = o(P/L). The main terms are exactly the digit-model densities by CRT, including the mod-8 class.
* Cauchy–Schwarz then gives a miss fraction O(δ+1/B) + O_{B,δ}(1/K) + o(1) in the stated parameter order. Restricting
  to a hard class mod 840 is harmless, because primes ≤ B carry no p-conditions.
* **No p-correlation was missed.** The tag arithmetic, the G_y conditions and the l ≤ B conditions are p-independent.
  (N,R)=1 is automatic for actual primes p > R.

## 6. Required fixes (by location)

* **F1 (§1, (2), "neither can be spent twice").** Say precisely what the conditions r^{2j} ≢ 1 (R) for 2 ≤ j ≤ 4
  exclude, and what "spent twice" means. Only j=1 (M ≢ −1) is used or explained. Otherwise reduce to j=1. This is
  harmless to the proof either way: the b avoidance costs Q^{o(1)} classes for any fixed j-range.
* **F2 (§4, after the caps).** "Thus r₀s₀M₀ ≤ P^.0005" also uses the I-used primes, ≤ 4.05w primes each ≤ Z, so a
  product ≤ P^{4.05/w}. State it.
* **F3 (§5.1, (10)).** This is a one-sided lower bound, with the upper bound trivially ≤ 1. State that the Markov
  constant on δ is about 1.5·10⁴, so δ < 10^{−5} is only a ceiling and δ → 0 is what is used.
* **F4 (§0 or §6).** Add an explicit "numerically vacuous / ineffective" sentence, as in HINGE §0. The margins are
  κ_h+3−3h = −0.19 and −0.39 against L^{O(1/log w)} root-count losses. With P^.001 tags and SW constants, no finite
  range is implied.
* **F5 (§5.2, optional).** Under the tag projections the effective D₃ is 6, not 8, which gives extra margin. Mention it
  or leave the conservative 8.
* **F6 (§0 Review line).** Update it after the reviews. The Label should say the lower half depends on VEER §§1–4 (itself
  ACCEPT-WITH-FIXES) only for payment and minima, not for the counts.

## 7. Challenges considered and dismissed

* Correlation of the 4^{ω} coloring counts at the same shift (the τ₄-variance blow-up). This is handled exactly by cap 1
  plus the rank decomposition.
* Shared tags or I primes between shifts. Impossible, since l > 2Q.
* Pivot sums over primes below R. These are excluded, because I₀ is never used as a pivot. Rank 2 covers the case where
  only I₀ carries the independent congruence.
* BV multiplicity blow-up from the ~Z-sized absence sums. It is controlled per modulus, not per test.
* Payment for composite R (line 2). Test B at j=1 needs no sign-rank condition.
* Mixed-sign line 3. It is correctly not claimed to pay.

Triage: BARRIER-SCOPED (upper side) plus an almost-all lower test. Neither is an ES record. STATUS delta: none.
