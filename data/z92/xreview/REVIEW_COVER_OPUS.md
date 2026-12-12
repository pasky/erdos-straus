# REVIEW_COVER_OPUS — cross-lab hostile review of z92 COVER R1a (Astra)

Reviewer: Claude Opus (cross-lab), independent of the author. Assigned diff: **exactly `282fc806a..e4d858249`**,
a single commit `e4d858249` that adds only `notes/z92/COVER.md` (97 lines). I did not review uncommitted changes.
I have no descendants. I made no edits outside this report.

**Overall verdict: ACCEPT WITH MINOR FIXES.** I found no mathematical error in §1, §2 or §3. Two required fixes concern
labelling and priority. Scoped promotion as **METHOD-CX** is warranted: one FRONTIER §6 line, merged with the
z86 `WILD` §4 sterile-profile line, and **STATUS delta none**. Nothing here bears on ES itself, and there is no CLAIMED item.

## 1. Dependencies and what I checked

| input | used for | my check |
|---|---|---|
| Elsholtz–Tao Prop 1.9 (`sources/elsholtz-tao-1107.1010.pdf`) | a primitive class solvable by polynomials lies, for large primes, in finitely many family classes | I re-read the statement and ET's definition: polynomials with rational coefficients, positive integer values for large n in the class. All of COVER's unmixed triples meet this definition (§3.3 below). ET's proof is not re-verified. |
| `Z66_UCOVER.md` Thm T (rel. ET §3 counting) | the profile line `e_{q,g}` meets U (avoids all 7 families) with positive measure for large q | I checked the statement: μ(C_q) ≤ q^{−2/5+o(1)} < 1/2, so the non-squares outside C_q have positive measure. The proof is not re-verified. q is ineffective. |
| z86 `WILD.md` §4 "Construction" | no positive polynomial triple on a progression through π | I read it. The z86 Opus erratum withdraws only the single-coordinate claim in B, not this profile property. |
| Dickson (finite linear tuples), Dirichlet | §2 realization | admissibility audited by hand (§3.4 below) |
| Mertens, divisor bound | §3 | proof re-derived (§4 below) |
| `notes/z84/SUMPROD_EXPAND.md` §1 | the claim that "−1 ∈ B(pX;k)" is **equivalent** to a solution containing X | **not checked.** It is used only as motivation. The sufficient direction that COVER actually needs is verified symbolically below. |

**Independent replays** (all bounded, each < 90 s, `ulimit -v` ≤ 3 GB):
* **R1.** The note's own §1 script, extracted verbatim from `e4d858249`, runs and passes (0.13 s).
* **R2.** A separate sympy `factorint` engine, at p = 908041:
  * p is prime and p ≡ 1 (mod 840);
  * the least nonresidue is 11;
  * the word 7·11·11948 − 7 − 11948 = p holds, with 4 ∥ 11948.
  * For every primitive pair with ts ≤ 10, it lists the factorization, the negative-sign factors, all Type II f ≡ −1 (mod 4ts) and all Type I f ≡ −p (mod 4ts):
    * Layers 1–4: every factor is positive and there are no f hits of either type.
    * Layer 5 is the first negative layer. Row (5,1) has 5p+1 = 2·3·11·68791 with 11 and 68791 negative, and there are no hits of either type in either row.
    * The first f hit is at k = 6, row (3,2): f = 95 ≡ −1 (mod 24), which is also a Type I hit.

  This matches every claim in §1. It also confirms the note's remark that the test "does not use all layers": the next layer already pays.
* **R3.** Symbolic sympy checks of every identity used, all of which reduce to 0:
  * the §1 certificate for general j, i.e. 4/p = 1/(sbd) + 1/(ptbd) + j/(ptsd) when fb = tp + s and f = 4tsd − j;
  * the X-box triple X, Wa(a+b)/k, Wb(a+b)/k;
  * the Y-box triple acd, bcd, pabd;
  * p + z = x(yz − 1), yp + 1 = (xy − 1)(yz − 1) and kp + 1 = (kx − 1)(kz − 1) for words;
  * the exit word (u, (r+1)/u, (p+u)/r).
* **R4.** A numerical check of the §3 spacing lemma at p = 1000000038241 ≡ 1 (mod 840), with rectangles (A,B) = (100,100), (1,10⁴), (10⁴,1) and (20,500):
  * For all d < 3000, the number of primitive rows with d | tp + s stayed ≤ 1 + 8K/d. The maximum ratio count/bound was 0.34. There were no violations.
  * The median log box size was 3.8–4.4 and the 90th percentile 6.0–6.8, against log K = 9.21. This is consistent with §3, though at this scale it is not a test of the o(log K) term.

**Not checked:**
* the proofs of ET Prop 1.9 and of Thm T;
* the SUMPROD equivalence;
* z86's derivation from Prop 1.9 to "no triple on any progression through π", beyond reading it;
* any numerical simulation of the §2 packet model, which is purely asymptotic: at accessible k, η = (log log k)^{−1/2} is ≈ 0.6 and the bounds are vacuous;
* the "Next attack" paragraph, which is not a claim.

## 2. §1 — first obstruction (PROVED, elementary; the example is CERTIFIED)

* **Certificate.** With fb = tp + s and f = 4tsd − j, we get 4tsbd = tp + s + jb, and the three fractions sum to 4/p (R3). Both j = 1 and j = p give integral denominators, and d ≥ 1 because f > 0. ✓
* **Sign.**
  * (p/f) = (−s t^{-1}/f) = (−st/f).
  * f ≡ 3 (mod 4) gives (−1/f) = −1.
  * For odd s, Jacobi reciprocity with f ≡ −1 (mod s) gives (s/f) = 1.
  * For even s, f ≡ −1 (mod 8) gives (2/f) = 1.
  * Likewise (t/f) = 1. Reciprocity then gives (f/p) = −1, because p ≡ 1 (mod 4) for the hard primes in question. ✓
* **First layer.** A negative prime r divides p + s with s ≡ −p (mod r) and s ≤ r − 1. So the first negative layer is < q. In it, s and t have only residue prime factors, since all are < q. Hence (N/p) = (s/p) = 1, and the negative factors in the offending row number at least 2, counted with multiplicity. ✓
* **Example.** Every assertion was replayed (R1, R2). One label nit: this is a finite computation, so by AGENTS §3 it is **CERTIFIED** (engine: Python trial division plus Euler's criterion; independent sympy replay here), not "PROVED (example)".
* **The F1 screen** is correct: at n = m², every Jacobi symbol (f/n) is 1.

## 3. §2 — simultaneous high-resolution test (CONDITIONAL on Dickson; correct as stated)

### 3.1 Profile
* **The line exists.** Thm T gives a positive-measure set of non-square g with e_{q,g} ∈ U.
* **Irrationality** of π_q is a null condition.
* **Bounded q-part of D.**
  * For a pair (t,s), v_q(tπ_q + s) ≥ j means π_q ≡ −s/t (mod q^j), which has measure ≍ q^{−j}. Taking the least j with q^j > (k+1)^4 bounds the exceedance probability by O((k+1)^{−4}).
  * Summing over pairs gives Σ_k 2^{ω(k)}(k+1)^{−4} < ∞. By Borel–Cantelli, almost surely only finitely many pairs exceed this bound, and each such pair has finite valuation by irrationality.
  * Hence D = (t+s)_{q′}·q^{v_q} ≤ C_π(t+s)(k+1)^4. The constant C_π depends on π; the note correctly says K is "an absolute cutoff for the chosen profile". ✓
* **Least nonresidue.** π_ℓ = 1 at every pinned ℓ ≠ q, so p ≡ 1 (mod ℓ) for all ℓ ≤ bound other than q, and p ≡ 1 (mod 8). Thus every prime < q is a residue, q is a nonresidue, and p ≡ 1 (mod 840) is hard. ✓
* **Forced windows.** (X/p) = (k/p) = −1 holds whenever q ∥_{odd} k, because the other prime factors of k are pinned primes with p ≡ 1. ✓

### 3.2 Mixed case
* **Tested quantity.** A tested ratio or divisor has the form const · (N/D)^{e₀} · ∏ g_i^{e_i−e₀}, with the private residues g_i independent and uniform.
* **Probability bound.**
  * If some difference is ±1, the residue is uniform: probability 1/|G|.
  * If every nonzero difference is ±2, the probability is ≤ |G[2]|/|G|.
* **Counting.**
  * There are 3^{m+1}·∏(2v+1)·3 choices (D-part times the optional p). The D-part factor is exp(O(log k/log log k)) = k^{o(η)}, since η = (log log k)^{−1/2} ≫ 1/log log k.
  * There are at most about 10 tests per row.
  * The per-row bad mass is therefore ≤ k^{−η+o(η)} → 0. ✓
* **Fixing −1 mod k.**
  * "Discard the mod-4 part": the condition f ≡ −1 (mod k) is necessary for a hit. ✓
  * The Type I target −p mod k is fixed by pinning. ✓
  * For k = 1 or 2 every odd divisor is ≡ −1 (mod k), so the mixed estimate would be useless there. This is harmless, because packets are empty for k < K. ✓
* **Coverage of words** (checked against the `Z60_LOPEZ` Lemma 7 definition of U₇):
  * An outer letter k gives p + k = (ky − 1)z, in row (1,k).
  * A middle letter k gives kp + 1 = (kx − 1)(kz − 1), in row (k,1).
  * Since 8 | xy forces 4 | x or 4 | y, "every U₇ word with a letter ≤ T" is indeed contained in the five-slot test. ✓

### 3.3 Unmixed case
* **Polynomial triples.** All divisors in an unmixed allocation are products of fixed constants, an optional p and an optional (N/D)^{±1}. The resulting triples are:
  * §1 certificates;
  * the X-box and Y-box triples;
  * the word conversions via (★), X′ = (p+z)/4 and Y′ = (yp+1)/4 (R3).

  Each of these is a triple of rational-coefficient polynomials in p, positive for large p.
* **Integrality on the progression.**
  * D | tp + s holds on the pinned progression.
  * The congruence k | a + b depends only on p mod kD·(the pinned modulus).
  * So if the allocation succeeds at the actual p, the triple is positive-integer-valued on the entire progression through π cut out by the small-prime pins.
* **Order of pinning.** That progression is fixed "before adding any private primes", so it is an open neighbourhood of π in Ẑ. This is exactly ET's notion of "solvable by polynomials" on a primitive class, which contradicts the profile via Prop 1.9 and Dirichlet, as in z86. The order of quantifiers is right: there are finitely many allocations for fixed T, and the pinning precision is chosen after them. ✓
* **The letter-1 case.** I checked by hand that at a profile point (p + 1)/2 prime, p ≡ 1 (mod 8) admits no 4-slot word with letter 1. This is consistent with the claim.

### 3.4 Size, projection, generation and realization
* **Collision bound.** The bound 3^L + 9^L/|H| + 5^L|H[2]|/|H| is correct: a ±1 difference gives a uniform product; otherwise there are ≤ 5^L ordered pairs, and the ±2 case is bounded via H[2].
  * h = k: the off-diagonal term is o(3^L), since 3^L/|G| ≤ k^{−2η+o(η)} and (5/3)^L|G[2]|/|G| ≤ k^{−0.53}. Cauchy–Schwarz plus Markov then give support ≥ 3^L/2 ≥ k^{1−3η}. ✓
  * h ≤ k^{1−3η}: the missing fraction is ≤ |H|/3^L + (5/9)^L|H[2]| ≤ k^{−η+o(η)}. A union over τ(k) = k^{o(η)} moduli, Markov, then m − L fresh translates give failure probability ≤ k^{1+o(1)−η(m−L)/2} → 0, because η(m−L) ≍ log k/log log k → ∞. Each translate is a ternary word, so it lies in the actual box. ✓
* **Generation.** The containment bound is Σ_ℓ ℓ^{ω(k)+1−m} → 0. The rank of G/G^ℓ is ≤ ω(k)+1, including ℓ = 2. ✓
* **Realization (Dickson admissibility).**
  * At pinned primes, the exact valuations make every residual form a unit.
  * At each private prime r_i (pinned mod r_i², valuation exactly one), the other rows are nonzero because |ts′ − t′s| ≤ T² < r_i, and p ≢ 0.
  * At the exit prime r, tu − s ∈ (0, r) for every strip row.
  * At unpinned primes ℓ the number of forms is < ℓ, and every leading coefficient tM/(D∏r_i) is prime to ℓ.
  * The forms are pairwise non-proportional, since the slopes s/t are distinct.
  * The residuals are distinct from each other, by the determinant bound once they exceed T², and from the prescribed primes, since they are chosen larger.
  * The exit word has 8u | r + 1, so it is a U₇/(★) word with all letters > T. It creates no hit in the strip. ✓

**Verdict §2: correct, CONDITIONAL on Dickson** (rel. Dirichlet, Thm T, ET Prop 1.9 via z86). As stated, the Proposition does not assert that −1 ∉ B(N(t,s);k) for general rows. It asserts only the listed tests. Optional: say this explicitly so that "projects onto all units mod h ≤ k^{1−δ}" is not misread as including h = k.

## 4. §3 — endpoint scarcity (PROVED rel. Mertens; correct)

* **Spacing.** d | ts′ − t′s ≠ 0, the slopes lie in an interval of length < 2B/A, and the gaps are ≥ d/(4A²). This gives ≤ 1 + 8K/d rows, also confirmed numerically (R4). ✓
* **Small primes ℓ ≤ K^{1−η}.**
  * The truncated valuation sum is Σ_ℓ(log K/log ℓ + 8K/(ℓ−1)) = O(K^{1−η}) + O(K log log K). ✓
  * Rows reaching the first power ℓ^{j₀} > K number ≤ 8 per ℓ. Each costs O(log log K), because log N = O(log² K). The total over ℓ is O(K^{1−η} log log K). ✓
  * By Markov, the cost is o(log K) off o(K) rows. ✓
* **Large primes.** Σ v ≤ log N/((1−η)log K). Then log 3 · log p · η/log K = O(η log K) = o(log K) under log p = O(log² K). ✓
* **Consequences.**
  * Full projection needs log K ≲ √(log 3 · log p). ✓
  * In the construction, log(Tp+1) ≥ m·log T² with m ≈ log T/log 3, so log p ≥ (2/log 3 − o(1))log² T at k = T. ✓
  * This is consistent with §2; it is not a contradiction.
* **Wording.** The "Interpretation" correctly disclaims the direction "failure ⇒ large boxes" and any sharp cutoff for ES.

## 5. Priority, labels and scope

* **Scope and triage.** The §0 scope is honest: no prime failure of ES, U₇ or 𝔊*, and no height bound. METHOD-CX with STATUS delta none is the right triage.
* **Priority omission (required).** The Interpretation positions §2 only against Z62_INVERSE Prop 4, Z68_U7O Prop K and z84 BUDGET_MULTI. Closer repository predecessors exist:
  * **`notes/z90/BRIDGE.md` §17** (PROVED rel. Dirichlet GRH, PNT and the divisor bound). At a fixed large p ≡ 1 (8), ≥ p^{.75} forced rows have X-divisors that equidistribute, *with Jacobi tag*, in every unit class mod every d | k with d ≤ Z. Yet these rows have no opposite pair for any d | k with d ≥ p^{.26}. This already shows, unconditionally, that projected coverage modulo divisors of k does not force the exact hit. The difference is that it holds row by row, at small d.
  * **`notes/z84/CAP_TO_ZERO.md` §6** and **`notes/z86/PAYMENT.md` A**, in its full-box version CONDITIONAL on Dickson: whole initial ranges miss with the actual factors.
  * **`notes/z91/HEIGHT.md` §10/§16**: under Dickson, the four local tests miss together.

  COVER's genuine increment is that, conditional on Dickson, *every* row of an initial strip has near-full projection (h ≤ k^{1−δ}) and generation at once. This is simultaneous across both orientations, both f types and all five word slots. The sentence "Thus coverage in all those projections does not suffice" should be qualified to this simultaneous, every-row statement, and BRIDGE §17 should be cited.
* **Labels.**
  * §1's example should be **CERTIFIED** (fix R1 below).
  * §2's CONDITIONAL label is correct. It could add "q ineffective (Thm T threshold not computed)". z86 used the explicit sterile primes q ≥ 83 or q = 73 of `notes/z80/R17_WALK.md`. That reference would make q explicit, if "sterile" there means the same seven-family avoidance on the line, which z86 asserts.
  * §3's PROVED rel. Mertens is correct.
* **Hygiene.** The commit touches only the lane note. There are no master-file edits. The replay is inline and bounded. The note lacks a title line (cosmetic).

## 6. Fixes

**Required:**
1. **§0 label.** Change "PROVED (example …)" to "CERTIFIED (§1 example; Python trial division + Euler's criterion, independent sympy replay in this review); PROVED (§1 lemmas, elementary; §3 rel. Mertens); CONDITIONAL on Dickson (§2)".
2. **Priority.** Cite z90 `BRIDGE.md` §17 (and briefly z84 `CAP_TO_ZERO` §6 and z86 `PAYMENT` A) in the §3 Interpretation. Qualify "coverage in all those projections does not suffice" to the simultaneous every-row, near-full-modulus version. The single-row, small-modulus version predates COVER.

**Optional:**
* State that q comes from Thm T and is ineffective, or switch to the explicit R17_WALK sterile q's as in z86.
* Say that K depends on π through C_π.
* Say explicitly that h = k is excluded from the projection claim.
* In the replay, restrict to gcd(t,s) = 1. It currently also prints the non-primitive pair (2,2), which is harmless.
* "At most nine rows" can be "at most eight".
* Clarify or drop the "mark (−1−f)/4 mod ts" sentence in "Next attack".
* Add a title line.

**Promotion.** Promote as one FRONTIER §6 METHOD-CX line, merged with the z86 `WILD` §4 / z90 `BRIDGE` §17 root cause ("sterile profile plus Dickson private packets: projected and generated boxes in every row of a finite strip, with no hit"). Optionally add §3 as a half-sentence. No STATUS change. No WAVES content beyond the export line.
