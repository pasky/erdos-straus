# Opus final hostile cross-lab review: z104 COMPLEMENT R2c (5455c767f..1a9f47931)

Reviewer: Claude Opus (author Astra). Scope: `git diff 5455c767f 1a9f47931`, which covers:
- the §0 relabel and triage;
- the R2b optional edits (§17 superset wording; the §18 band statement in the effort bound);
- the new §19 (mixed coordinate, pinned/fixed-sum dichotomy, release line (23), two-shot selector), §20 (two-exit
  example) and §21 (wide-line theorem with log-power loss);
- `scripts/z104_complement_mixed.py`.

**Verdict.** No mathematical error found and no required fixes. The §19 algebra, the two-shots-per-content lemma, the
§20 example and the §21 wide-line counting proof (main N^{1+o(1)}/J version) were all checked line by line. The
log-power refinement was checked at sketch level only (see §4).

Scope lines are accurate:
- §21 covers only square-ratio lines b²X + c²Y = C, the central band p/3 < D < p/2, and non-ratio points bX ≠ cY, with
  "wide" meaning ≥ J raw positions with 0 < F ≤ 10N;
- it does not exclude narrow lines, ratio points, or §19's arbitrary affine slopes, and the note says so.

Triage METHOD-CX, with §§14–15, 18 and 21 as BARRIER-SCOPED (one merged FRONTIER §6 root cause), is appropriate.
No CLAIMED content; the "Final bridge" is a correct triviality, not a claim.

## 1. Prior fixes

* The R2b optional items were applied: "superset of this range (3m ≤ 5b, mu < 3b)", and the band
  3/7 < D/p < 12/25 is stated in the effort bound. The added note that c/b < 5/11 is correct, since c/b < 1.25/2.75.
* The §0 Review line cites `dcc687a28`.

## 2. §19

**Mixed form.**
* R M Rᵀ with rows (d,c), (a,b) gives D = md² + 2jcd + nc², p = mad + j(ac+bd) + nbc, E = ma² + 2jab + nb² ✓.
  DE − p² = h²(mn − j²) ✓.
* F = 4XY − p(X+Y) = (DE − p²)/4 ✓. Payment needs F > 0 and F | XY ✓.

**Pinned/free dichotomy.** With ac + bd = 0 and rows (−A,B), (A,B):
* p = nB² − mA², S = nB², X − Y = −jAB, h = −2AB, F = A²B²(mn − j²) ✓.
* F | S forces A² | n, hence A² | p, hence A = 1 ✓.
* Grouped split at fixed D: 0 < F ≤ X+Y gives a bounded-length Y-window ✓.

**Line (23).** (b,−c)[D p; p E](b,−c)ᵀ = m (h=1) ✓. Substituting D = 4X−p and E = 4Y−p gives
b²X + c²Y = (m + p(b+c)²)/4 ✓. The step (c², −b²) changes j by 4bc ✓. This is consistent with §20: the two j values differ by
866823540 = 4bc·856545 = 17·4bc·50385, and X differs by 17c²·50385. The two exits are therefore 50385 steps apart on
the g=17 sub-lattice.

**Two shots per content.**
* F | XY and p ∤ XY give F | S, F | X² = XS − XY and F | Y², hence F ≤ g² ✓.
* On the sub-lattice g | X, Y the step is (sg, −rg) and the quadratic coefficient is −4rsg² ✓.
* Three positive values are impossible: the middle point exceeds an outer one by ≥ 4rsg² > g², contradicting
  0 < F ≤ g². So there are ≤ 2 shots per g | C, and ≤ 2τ(C) overall ✓.
* The signed-side statement is also correct.

## 3. §21 wide-line theorem (main version)

* **Datum and derivative.** m₀ = b²D + c²E − 2bcp ✓. F′ = c²E − b²D ✓.
  (F′)² = (m₀ + 2bcp)² − 4b²c²(p² + 4F) = m₀² + 4bcpm₀ − 16b²c²F ✓.
* **Shape near the root.** F = R₀t − 4b²c²t². The farthest same-side point before the vertex has t ≥ J/2 − 1 and
  F ≥ tR₀/2, so R₀ ≪ N/J (using F ≤ 10N) ✓. Hence m₀ ≤ R₀²/(4bcp) ≪ N/(bcJ²) and |c²E − b²D| ≤ R₀ ✓.
* **Sizes.** X > p/3 and 4XY ≤ (p+1)(X+Y) give Y ≪ p and E ≍ p, hence b ≍ c ✓.
* **Content variables.** g | F; F | g² gives e = g²/F integral; U+V = lk; 4eUV = 4XY/F = pk + 1 ✓.
  C(X+Y) − (bX−cY)² = B²XY ✓ leads to m₀k = B² + 4eT² ✓. el²k = X+Y gives (24) ✓.
* **Counting.** T ≠ 0 (the non-ratio condition). m₀ | B² + 4eT² gives N^{o(1)} choices.
  - BU = clk + T, and solubility gives ≤ gcd(B,T) choices of c.
  - b, U, V and p are then determined ✓.
  - Σ_t gcd(B,t)/t ≤ τ(B)·log ✓; summing over B is harmonic ✓.
  - Total N^{1+o(1)}/J ✓.
* **"Two exact central points on a wide line ⇒ power-sparse for J ≥ N^δ".** This follows because at most one point
  per line is a ratio point ✓.

## 4. §21 log-power refinement: checked at sketch level only

* The (d,u,v) decomposition with τ(d²) weights is plausible.
* The block-packing argument: primes > M number at most four since w ≤ 5M³ < M⁴; greedy blocks number ≤ 9; so
  τ(w) ≪ Σ_{h|w,h≤M} τ(h)^9 ✓.
* The root count is ≤ 2τ(h)·√gcd(h,A₂).
* The final moment bounds are standard but compressed.

I did not verify the uniformity bookkeeping (content and A₂ divisor powers summed over the other two variables) line by
line within the time budget. **Recommendation:** label the log-power clause "PROVED (sketch; cross-review of moment
bookkeeping owed)". Alternatively, cite only the N^{1+o(1)}/J version as fully reviewed. This is a scope/label note, not
an error.

## 5. §20 example and replays (≈ 1 s total)

* **Author script** (0.37 s) reproduces both exits.
* **Independent check (sympy).**
  - p = 9936826189441 is prime and ≡ 361 (mod 840).
  - C = 2871742769944127 = 17·168926045290831.
  - Both rows satisfy p = mad + nbc + 45j, p+D = 4X, p+E = 4Y, b²X + c²Y = C, F = 17 | XY, p ∤ XY and DE − p² = 4F.
  - D/p ≈ .478 ∈ (1/3, 1/2), and 4/p is exact (Fraction).
  - gcd(X,Y) = 17 for both.
* **Independent two-shot selector** (my own code: ternary search for the vertex and bisection for the first interior
  integer on each side, over every divisor g of C). On the whole line it finds exactly the two §20 exits (each found at
  g = 1 and at g = 17) and no others ✓.
* The selection caveat (reverse-selected via the r/s swap) is correctly disclosed.

## 6. Optional edits

1. §21 label: see §4 (split the fully reviewed N^{1+o(1)}/J bound from the log-power sketch).
2. §20: state that the two exits are 50385 content-17 steps apart (Δj = 17·4bc·50385). This makes "j genuinely
   free" concrete.
3. FRONTIER §6 (at export): merge §§14–15, 18 and 21 into one root-cause line: "central-factor/diagonal-cone exits:
   small Q, power labels and wide non-ratio lines pay only density-zero or power-sparse sets".

## 7. Not checked

* The §21 log-power bookkeeping in full (§4).
* §19's adaptive-frame reduction ("common factors of b,c removed") was checked by algebra only.
* No literature search.

## Addendum (22:3x UTC): by-hand check of the §21 log-power bookkeeping

Done by hand, with no replays. **Result: the log-power clause is correct. The §4 "sketch-level" caveat and optional
edit 1 are withdrawn.**

* **Population bound.** For fixed (B, e, l, T):
  - m₀ | B² + 4eT² gives ≤ τ(d²)·τ(u²+4ev²) choices (with B = du, |T| = dv, d = gcd(B,|T|), τ submultiplicative);
  - c has ≤ gcd(B,T) = d choices;
  - (24) gives l ≤ R/(d²uve), which also forces d ≤ √R and u, v, e ≤ R;
  - the product reproduces R·Σ_d τ(d²)/d · Σ τ(u²+4ev²)/(uve), with a factor 2 for the sign of T ✓.
  Σ_{d≤√R} τ(d)²/d is a log-power ✓.
* **Dyadic boxes.**
  - There are O(log³R) boxes. The long variable is the one with the largest endpoint, and its range [M/2, M] has
    length ≍ M ✓.
  - w ≤ M² + 4M³ ≤ 5M³ ✓.
  - Content: 1 for long u; gcd(4e, u²) for long v; gcd(4v², u²) for long e. Each has τ bounded by powers of the τ of
    the short variables ✓.
  - For each h ≤ M, #{t ≤ M : h | P(t)} ≤ 2Mρ(h)/h ✓.
* **Block packing.** Since 5M³ < M⁴ for M ≥ 5, at most 3 prime factors exceed M (the note says "four"; harmless).
  Greedy blocks of small primes, with adjacent pairs of product > M, number ≤ 7 (the note says nine; harmless).
  Submultiplicativity needs no coprimality. Hence τ(w) ≤ 8·max τ(block)^9 ≤ 8·Σ_{h|w,h≤M} τ(h)^9 ✓.
* **Root count.**
  - If a prime of h divides A₁, then primitivity gives no root ✓.
  - Otherwise the square roots of a = −A₂/A₁ mod ℓ^k number ≤ 2 (≤ 4 at ℓ = 2) when ℓ ∤ a, and ≤ 2·ℓ^{⌊s/2⌋} when
    ℓ^s ‖ a.
  - Hence ρ(h) ≤ 2τ(h)·√gcd(h, A₂), with the gcd unchanged because A₁ is a unit ✓.
* **Moment bound.**
  Σ_{h≤M} τ(h)^10·√gcd(h,A₂)/h ≤ Σ_{r|A₂} τ(r)^10·r^{−1/2}·Σ_{j≤M} τ(j)^10/j ≪ τ(A₂)^{11}·log^{O(1)}(2M) ✓.
  Averaging τ(A₂)^{O(1)} and τ(content)^{O(1)} over the two short variables uses Σ_{n≤H} τ(n)^K ≪ H·log^{O(1)}H ✓.
  The harmonic box weight 1/(uve) ≍ 1/(U·V·E′) then gives O(log^{O(1)}) per box ✓.
* **Conclusion.** The bound ≪ (N/J)·log^A(2N) holds with an absolute A (enormous, as is standard: of order 2^{10}).

**Remaining gaps:** none substantive. The cosmetic edits are: "at most three" large primes, "≤ 7 blocks", and the
sentence "the divisor count of the content and of A₂ are bounded …" should read "is". The §21 label "PROVED
(elementary)" is warranted.
