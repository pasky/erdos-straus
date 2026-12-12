# z90 BRIDGE R2a: hostile cross-lab review by Opus

**Assigned range: `f1b05e8f0..018ee817f`** (one commit, `018ee817f`). I reviewed the exact blobs via `git show 018ee817f:…`:
* `notes/z90/BRIDGE.md`: §0 and new §§10–13;
* `scripts/z90_bridge_spectrum.py` (both modes);
* `scripts/z90_bridge_pool.py`.

No master file is touched. Reviewer: Claude Opus (author lane: Astra). Single pass, no descendants.

Dependencies as labelled:
* PNT (prime weights), divisor bound, Pólya–Vinogradov (sign count in §11);
* Dirichlet GRH, only for the small-conductor eigenvalues in §10;
* elementary partial fractions for cot;
* `Z52D_FOURIER.md` §1 for the Type II miss criterion. I checked that criterion directly: if a, b | X_k and k | a+b with
  a+b = km, then k/(pX_k) = 1/(m·pX_k/a) + 1/(m·pX_k/b).

## Verdict

**ACCEPT §§10–12 as labelled (PROVED), and §13 as EVIDENCE. One required replay fix (RS1) and minor optional wording.**

I found no mathematical error in:
* the common phase;
* the cross-term formula;
* the rectangle lemma (10.1);
* the unconditional sparsity estimate (10.2);
* the GRH small-conductor bound;
* the packet lemma;
* the cotangent law and (12.1).

All of these are statements that a putative failure *cannot* exploit in the indicated way. The note scopes them that way
("no Rayleigh lower bound from full failure"; "about the indicated vector strategy only"; "not created by simultaneous
misses"). Triage NULL is right. **There is no ES advance and no STATUS promotion.**

**RC1 (from R1c) is resolved.** The §0 Result now reads: actual q ∈ (p^{.49}, 2p^{.49}], (p/q) = −1, qR | p+4eb², the
A-class imposed only mod 4bW ≤ 4T¹³, and e/W ≥ p^{.49}/T²⁴ unpaid. "Hard" and "complementary" are gone. I checked the
numbers against §7: e > Q/T²⁰ and W ≤ T⁴. ✓

## Required fix

**RS1. The replay command for `z90_bridge_spectrum.py` does not run as written.** In a clean `uv run --offline
--no-project` environment, numpy is absent (`ModuleNotFoundError`). Add `--with numpy` to both §13 commands. With that
flag, both modes run in ≤ 5 s and ≤ 60 MB, and every number reproduces (see the replay section).

## Optional

* **§10, the GRH paragraph.** "Rayleigh quotients … tend uniformly to zero relative to GRH" is not by itself a limitation:
  any strategy aiming to contradict GRH has a target that is false under GRH. The informative content is the
  *unconditional* (10.2) together with its corollary. The corollary is: when log M/(log p/log log p) → ∞, every
  conductor d ≥ M^δ is dead unconditionally, because |V_k| ≤ τ(X_k) = M^{o(1)}. A contradiction would then have to arise
  at conductors < M^δ, from the miss structure alone. The note says "The structural restriction here is (10.2)"; putting
  that sentence first would make the point clearer.
* **§11 proof, mixed case 1.** State why j ≥ 0: la ≤ L√p < d ≤ x′ + d, so x′ − σla can never be a negative multiple of d.
  The note uses this silently.
* **§12 constant.** The ℓ¹ error divided by d/√p grows with d in the data: 0.62 → 1.86 in the note. My independent runs
  give 0.024 → 1.0 at p ≈ 10¹² for d = 43 … 43207, and up to 3.2 at p ≈ 10¹⁰, d = 43207 ≈ p^{.46}. This is consistent with
  the worst-case constant from the proof: rounding is ≤ 1 per (a, entry), 4 entries per a, a ≤ √(p/2), so about
  16√2·d/√p plus the O(d/√p) summation-by-parts term. In the tested range the dependence is not the cancelling
  square-root kind. A sentence with the explicit constant would prevent misreading the table.
* **§13 packet, "full odd operator maximum .28811".** This is the largest signed odd eigenvalue. The most negative is
  −.2957. For an upper bound on the Rayleigh quotient the signed maximum is the right comparison, so this is fine, but
  name it as such.

## Line-by-line checks

### §10: correct

* **Common phase.**
  * Units: gcd(X_k, k) | gcd(p, k) = 1, so V_k consists of units.
  * Complementary divisors give X_k/a ≡ c/a (mod k), with c = p/4.
  * Hence f_k(c/x) = f_k(x), and f̂_k(χ) = χ̄(c)·conj(f̂_k(χ)).
  * A real χ with χ(c) = −1 vanishes. At a forced k the Jacobi character mod k has χ(c) = (p/k) = −1.
  * The coefficients are collinear over ℝ at each χ.
* **Cross term.**
  * (ℤ/[k,k′])^× is the fibre product of (ℤ/k)^× and (ℤ/k′)^× over (ℤ/g)^×. So given x mod g the two digits are
    independent.
  * The conditional means are (φ(g)/φ(k))·n_{k,g}, and similarly for k′. The identity follows, with
    φ(g)/(φ(k)φ(k′)) = 1/φ([k,k′]).
  * Coprime rows: n_{k,1} = |V_k| − |V_k| = 0.
  * The pulled-back fraction ≤ 2|V_k|φ(c)/φ(k) follows from Σn² ≤ (Σ|n|)².
* **Rectangle lemma (10.1).**
  * Π_d = ∏_{r|d}(I − P_{d/r}). The r-top digits are independent coordinates of G_d.
  * Δ kills every function independent of some top digit, so Δh = Δg_d.
  * E[Δg_d | first corner] = g_d, because primitivity kills every corner with a resampled coordinate.
  * Cross terms between different corners vanish, so E|Δg_d|² = 2^ω·||g_d||².
  * P(Δh ≠ 0) ≤ 2^ω·s_d/φ(d), since every corner is marginally uniform.
  * Jensen, then Cauchy–Schwarz, gives the bound. ✓
* **(10.2).**
  * The products of j < log d/log Y test primes are below d/2, so a congruence mod d is an integer equality, and only
    permutations count. The 2j-th moment is ≤ j!·(max weight)^j ≤ d^{−1/2+o(1)}, uniformly for d ≥ M^δ.
  * So the number of χ with |λ| ≥ ε is ≤ d^{1/2+o(1)}, because ε^{−2j} = d^{o(1)}.
  * Their energy is ≤ d^{1/2+o(1)}·4^ω·(s_d/φ(d)) = d^{−η+o(1)}.
  * Only PNT is used, for the normalisation of the weights and the max weight O(log Y/Y). Excluded l | M cost ≤ log M = o(Y).
  * It holds for arbitrary signed combinations, because (10.1) is relative to the projected norm. ✓
* **GRH for d < M^δ.**
  * The smoothed explicit formula at the conductor d gives O(log d/√Y) = O(δ/√C).
  * Deleted l | M add O(log M/Y) = o(1).
  * Only odd characters occur, since F is odd, so the d = 1 sector is zero. ✓
* **Escape condition.** s_d ≤ 2·#{k : d|k}·max|V_k| ≤ 2τ(M)·max|V_k|. So escaping (10.2) at d ≥ M^δ needs one row with
  |V_k| ≥ d^{1/2−η}/(2τ(M)), as stated. ✓

### §11 packet lemma: correct

* **Sizes.** k = dh ≤ 2p^{3/4} log p < p, and log M ≍ log p (Chebyshev).
* **Signs.** (p/d) = −1 on half of the d, by Pólya–Vinogradov for the primitive character mod 4p of length p^{3/4}.
  Square h are then forced. ✓
* **Exceptional set, both small.** |x′ − σlx| ≤ (L+1)√p ≪ d, so the congruence is an equality, and σ = −1 is
  impossible. ✓
* **Both large.** Through the complementary involution, a ≡ σla′ (mod d) with a, a′ small, which again forces equality.
  ✓
* **Mixed case 1.**
  * p = 4σlab + d(4bj − h′), and a | 4bj − h′ + h, using (a, d) = 1.
  * The coefficient 4bj − h′ is nonzero (p is prime).
  * If the right side of the divisibility is zero, then X(h) = lab with b ≤ H/4. This contradicts a ≤ √X for large p
    (needs √p ≲ LH, false). ✓
* **Mixed case 2.** lp = 4σab + d(4aj − lh) and b | 4aj − lh + lh′. The same three checks pass. ✓
* **Total.** The count is p^{1/4+o(1)} = o(D). ✓
* **Formula.**
  * X(h) ≡ X(h′) (mod g = d·(h,h′)), so exact equalities lift to the congruence mod g, and conversely through mod d.
  * Both alternatives hold together only when h = h′, where they are equivalent; this justifies 1[h≠h′] and the factor 2.
  * A direct match needs a | h − h′.
  * A prime l contributes only if l | X(h)X(h′). ✓
* **Final Markov step.** The mean bad weight is O(H log L + HL/D) = o(log²p), against a total weight ≍ Y ≍ log²p.
  For good l, ⟨F, T_l F⟩ = 0 exactly, for arbitrary complex α. For bad l, |⟨F, T_l F⟩| ≤ ‖F‖². ✓ The lemma is
  unconditional, as labelled.

### §12 cotangent law and (12.1): correct

* **The count.** a | X_k ⇔ h ≡ −p·d⁻¹ (mod 4a), which already forces h ≡ 1 (mod 4). The count is H·W(a)/a + O(1).
* **Rounding.** The total rounding cost is O(√p/H) = O(d/√p).
* **The series.** Σ_{a≡x}1/a − Σ_{a≡−x}1/a = (π/d)cot(πx/d), by the symmetric partial fractions.
* **Truncation by W.** Summation by parts against the bounded signed partial sums costs O(1/√p) per x. ✓
* **Lower bound.** On a miss at d, c ≠ −1. b(1) = 1 + O(d⁻²). b(x) ≥ b(d−2) = −1/2 + 2π²/(3d²) for x ≠ d−1. So |F(1)| ≥
  1/2 − o(1). ✓
* **(12.1).**
  * Cut at Y² in each argument: the deleted ℓ² norm is O(1/Y) and the retained ℓ¹ norm O(log Y).
  * For l < Y < d, the residue l ≡ y/x (mod d) is unique, so ⟨B_ret, P·B_ret⟩ ≤ max w·‖B_ret‖₁² = O(log³Y/Y).
  * The ℓ¹/ℓ∞ transfer of the F − B error, using ‖·‖_∞ = O(1) and P as an ℓ∞ contraction, costs O(d/√p). ✓
* The interpretation is correct: the pooled first moment erases the upstairs miss distinction. Pooling over h gives a
  p-determined kernel whatever the misses.

## Replay and independent coverage

**Author scripts.** I ran them with `--with numpy`, under `ulimit -v 2500000` and single-threaded BLAS.
* **Default mode** reproduces every median in the §13 table:
  * star 14 rows: 1.962 / .750 / −.0068 / −.0085 / .0510;
  * G-star 38: 1.982 / .735 / −.0055 / −.0061 / .0425;
  * R₈ 12: 1.646 / .679 / −.0028 / −.0053 / .0409;
  * composite 271: 1.293 / .889 / −.0107 / −.0145 / .0219;
  * near squares 64: 1.991 / .785 / −.0085 / −.0121 / .0584;
  * forced-only 10/14, 27/38 and 9/12 with medians −.0066 / −.0049 / −.0060;
  * 31121 with large k: 11 rows, span .0211.
* **`--packet` mode** reproduces:
  * M = 20295, Y = 393, odd maximum .28811;
  * at 3153419441929: all 12 rows miss, forced rows [123, 451, 615, 2255, 4059, 20295];
  * G 1.41086, low .65367, the six conductor masses, sum −.00761, forced .00223, spans .06450 / .02069;
  * the near square 3153426572521: 12 misses, low .65888, sum −.01329, span .05922.
* **`z90_bridge_pool.py`** reproduces the ratios .625 / .835 / 1.617 / 1.860 and the packet count 397 / 3.

**Independent engine 1** (SymPy, exact arithmetic, no FFT; `/tmp/xrb/r2/indep.py`). I tested
(p, M) = (3361, 1155), (1201, 315), (8813281, 1155), (409, 1365), with all missed rows k | M, k ≡ 3 (4).
* The common phase f_k(x) = f_k(c/x) holds on every unit.
* The §10 cross-term identity holds exactly (to 10⁻¹²) for all row pairs, at l = 1 and at every prime l < 60 with l ∤ M.
* (10.1) was tested by direct Möbius projection of 5 random Gaussian combinations at every d | M. The worst ratio
  LHS/RHS is 0.60, never above 1.
* At 332929, V₆₃ is exactly the preimage of V₇, so the claimed coincidence of rows holds.
* There are 24 divisors k ≡ 3 (4) of 45045.

**Independent engine 2** (`/tmp/xrb/r2/indep2.py`) checks the §12 law.
* At p = 20000033, d = 43, 107, 211: direct factoring of every row agrees entrywise with my own hyperbola count, which
  handles the half weight at squares.
* At p ≈ 10¹⁰ and 10¹², with d up to 43207, the ℓ¹ error stays within the proof's worst-case constant (see Optional).

**Independent engine 3** (`/tmp/xrb/r2/indep3.py`) checks the §11 exactness claim at a 10⁴× larger p than the author.
* Setup: p = 100000000057, D = p^{3/4}, H = 25, 150 consecutive d ≡ 3 (4). Translations tested: l = 1, every prime < 60,
  and every prime in [1500, 1600), which is in P's actual range, since Y ≍ log²M ≈ 2000.
* Result: **150/150 good**. Every residue coincidence mod d, for either sign, is one of the two exact equalities.
* The mean fraction of [1500, 1600) primes dividing some X(h) is 0.0067, consistent with the o(1) Markov step.

## What I did NOT check

* The floating FFT and Gram-pencil internals of `z90_bridge_spectrum.py`, beyond replaying them and spot-checking against
  my exact cross terms.
* The `Z52D_FOURIER.md` §§1, 3.2 comparisons, beyond the miss criterion itself.
* Explicit constants in (10.2) and (12.1).
* The "What survives" proposal in §13, which is a research direction, not a claim.
* Literature priority. The (10.2) moment trick is the standard large-sieve or least-character argument; no novelty is
  claimed.

## Promotion recommendation

* **STATUS:** none.
* **WAVES:** one NULL line. For example: "BRIDGE R2a: for common-conductor odd vectors from missed rows, large conductors
  d ≥ M^δ carry o(1) prime-translation energy unconditionally once s_d ≤ d^{1/2−η} (automatic when
  log M ≫ log p/log log p). Packets at d ≈ p^{3/4} have nonnegative exact cross terms and o(1) quotient unconditionally.
  The pooled small-d first moment is the cotangent kernel independent of misses. The R2 GRH-contradiction target is
  confined to small conductors and to rows with |V_k| ≥ d^{1/2−η}/(2τ(M))."
* **FRONTIER §6:** optionally one line recording (10.2) and its |V_k| corollary as a scoped barrier for the
  common-conductor Rayleigh strategy.
