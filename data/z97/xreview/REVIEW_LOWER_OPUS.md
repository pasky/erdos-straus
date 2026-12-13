# REVIEW_LOWER_OPUS — cross-lab hostile review of z97 LOWER (Astra) at c6105601a

Reviewer: Claude Opus (cross-lab for Astra-authored work). Assigned commit: **c6105601aa2a059abf9a322e09aebe40cc0ceb19**
(`notes/z97/LOWER.md`, `scripts/z97_lower.py`, `data/z97/lower/panel.txt`; read via `git show c6105601a:<path>`).
Dependencies quoted by the note and checked here: FRONTIER §2.1 ((★) definition, the 14 (★)-zero primes,
`data/z58/screens/star_prime_zeros.txt`), `Z57_BFII.md` Lemma 1.1 (Elsholtz–Tao Type II forms), `Z60_DYNAMICS.md` Lemma 1
(the inverse-pair encoding of (★)). Classical inputs used: the Weil bound for Kloosterman sums, Salié/Gauss sums, the
Beurling–Selberg majorant and minorant (Erdős–Turán–Selberg), the Kusmin–Landau first-derivative test, Parseval, and
τ(n)=n^{o(1)}.

## Verdict (summary)

* **§2 central-atom dictionary: CORRECT** (PROVED, elementary). One optional wording fix (O1).
* **§3 Proposition: CORRECT** as stated, relative to the classical inputs. I re-derived every exponent condition.
* **§4 Corollary (3), both signs: CORRECT.** The box exists exactly when b>2/3.
* **§4.1 squarefree-h strengthening, which counts distinct pairs: CORRECT.**
* **§5 finite statements and §6 (5): CORRECT.** All 33 panel rows were reproduced exactly by independent code.
* **No required fixes.** Five optional fixes, O1–O5 below.
* **Label and scope are appropriate:** "PROVED rel. Weil, Salié, Selberg + divisor bound (internal)"; "pointwise auxiliary
  count, not a lower bound for ES or (★)"; Triage NULL; STATUS delta none. I agree that it should **not** be promoted
  to STATUS. A WAVES line is enough. The result is a standard modular-hyperbola equidistribution count at window scale
  ≥ p^{−β}. It is consistent with the FRONTIER B3 scale barrier and does not approach the central atom r=0, as the note
  itself says. No ES claim is made, and none is warranted. Nothing here is CLAIMED-level.

## 1. §2 Type II dictionary (checked by hand, then numerically)

* C ∈ ℤ: since d≡g≡−1 (mod 4), dg≡1 (mod 4), and dg≡1 (mod p). Hence 4p | dg−1. ✓
* dg−1 = 4A(4Aab−a−b) and C = A(4Aab−a−b)/p. Since p∤A (A ≤ (d+1)/4 < p), A²|C ⟺ A | 4Aab−a−b ⟺ A | a+b. ✓
  4ab−(a+b)/A = ph and T = (d+g+2)/(4C) = (a+b)/(Ah). ✓
* (1): hp/4 = ab−(a+b)/(4A), so ab−h(p+j)/4 = (a+b)/(4A)−hj/4 = h(T−j)/4. This is an integer for j≡−p (mod 4). ✓
* Central atom: r=0 gives h|ab and h|a+b. At each prime, min(v(a),v(b)) ≥ ⌈v(h)/2⌉ = v(sv), so sv | gcd(a,b). Then
  4vuw = p+j and u+w = cj, so 4/p = 1/(uvw)+1/(cvwp)+1/(cvup). p∤uvw, since 4uvw = p+j = 2p is impossible. So this
  is Type II. ✓
* Converse: cp+u = w(4cuv−1) = wd. (−1/d) = −1. For odd q | uc, d≡−1 (mod q) together with reciprocity gives
  (q/d) = +1. If uc is even, d≡7 (mod 8). Hence (p/d) = −1, which equals (d/p) because p≡1 (mod 4). This matches
  `Z57_BFII` Lemma 1.1(c) with (a,b,c,d)_ET = (u,w,c,v). ✓
* Square divisibility: C | ((d+1)/4)² ⟺ T ∈ ℤ, T≡−p (mod 4). I re-derived it from (d+1)(g+1) = 4Cp+d+g+2 and
  d(d+1)(g+1) ≡ (d+1)² (mod 16C), where gcd(d,16C) = 1. ✓
* (2): expand using dg = 1+4pA²h and d+g = 4A²hT−2. ✓ (also checked numerically, §R3.)
* §4.1 canonical A: if C = A²h with h squarefree and C | x², then v(x) ≥ v(A)+v(h)/2. Hence A | x and A | y, and A is
  determined by C. ✓

## 2. §3 Proposition: completion, shrinking ranges, exponents

Re-derived as follows. L = D/(4A) < p, so each letter interval embeds injectively mod p, and d = 4Aa−1 is an invertible
affine map mod p. Write φ(a) = ta/A + kp/(4(4Aa−1)). Then φ′ = t/A − kpA/d², and the range of φ′ has length
≍ (kp/D)/L.
* **Near frequencies.** There are O(1+p(1+kp/D)/L) of them. Cauchy–Schwarz with Parseval (Σ|f̂|² = L/p) gives
  √(1+kp/D). ✓
* **Far frequencies.** φ″>0, so φ′ is monotone. Kusmin–Landau gives 1/dist, and the harmonic sum gives log p. ✓
  Kusmin–Landau needs the φ′ range to be shorter than 1, i.e. kpA/D² < 1 for k ≤ p^{β+η}. That holds:
  β+α+2δ < 1 follows from the hypothesis, though the note does not say so explicitly (O4).
* **Complete sum.** (1/2)[Kl − Salié]. The (0,0) term is (p−1)/2. The other terms are O(√p): the one-zero-frequency
  cases are −1 and a Gauss sum. ✓ The error after completion is √p·ℓ¹·ℓ¹ ≪ √p(log²p + kp/D). ✓
* **Model.** At k=0 it is (p−1)/(2p²)·L²/A·(1+O(A/L)) = (1+o(1))L²/(2pA). This equals D²/(32pA³). ✓
  For k>0: fix b, so a runs with step A. The derivative per step is kpA²/D², which is o(1) because
  β+2α+2δ < 1. Kusmin–Landau gives D²/(kpA²) per b, so the relative contribution is p^{−δ}/k. ✓
* **Beurling–Selberg.** The coefficients are ≤ min(|I|+1/K, 2/k). The (K|I|)^{−1} = p^{−η} loss is o(1). The model modes
  cost relative O(p^{−δ}log p), and the completion errors cost √p(log³p + Kp^δ). Comparing
  p^{1/2+β+η+δ} with p^{1−β−2δ−3α} gives **exactly 3δ+3α+2β+η < 1/2**. ✓
  The reciprocal replacement error O(p/D²) is o(p^{−β}). ✓
* **Numerical spot check of the main-term constant 1/32** (§R4): at p = 999 999 937, five (A,D) choices with
  D = p^{0.82…0.92} give ratio count/prediction = 1.002, 0.980, 1.015, 0.996, 1.048. A|a+b ⟺ A²|C is asserted on every
  record. The octile bins of (T+p)/4 are flat for δ ≥ 0.13. At δ = 0.08, A = 8 they are visibly skewed, as expected
  outside the asymptotic regime.

## 3. §4 Corollary (3) and §4.1

* **(4).** I re-derived it with ℓ¹ factors bounded via min(D,G). The error √p·K·p^{max δ} must be smaller than the main
  term p^{1−β−δ₁−δ₂−3α}, which is exactly (4). ✓
* **The two derivative conditions β+2δᵢ+2α < 1** follow from (4), since 2maxδ+3α+2β < 1/2. ✓
* **The box.** Take δ₁=δ₂ with α+δ ↑ (1−b)/2. Then the left side of (4) tends to 3(1−b)/2, which is < 1/2 iff b > 2/3. ✓
* **Shells.** On the 1% subrectangles, h ∈ (0.99H, 1.0201H], and θ ∈ [.65,.8]·B/H gives r ∈ [.6435B, .824B] ⊂ (B/2,B].
  The same holds for the reflection. The interval length is ≍ p^{−β}. ✓
  The nearest j is positive and unique, with no tie, because |θ| ≪ p^{−β} < 1/2. The note writes T ≫ p^{min δ}; the
  stronger T ≫ p^{max δ} also holds (harmless).
* **Count.** Per A it is ≫ (B/H)·DG/(pA³) = 4B/A. Summing over the A-dyad gives ≫ B. There are ≍ log³p disjoint
  (d,g,A)-dyad triples in a box of positive volume with uniform constants, so the total is ≫_b B log³p. ✓
* **§4.1.** For q ≠ p, q²|h with A|a+b ⟺ Aq² | 4Aab−a−b, i.e. (4Aa−1)b ≡ a (mod Aq²). There is at most one b-class
  per a-class: gcd(4Aa−1, a) = 1, so there is no solution when q | 4Aa−1. ✓ The relative density is therefore ≤ 1/q². ✓
  Per class pair, the linear frequency disappears and the ℓ¹ bound and Kusmin–Landau carry over under the third margin.
  ✓ There are ≤ Aq² class pairs, so Σ_{q≤Q} gives an extra error factor AQ³. That error is small iff α+3ρ < γ. ✓
  For large q, the excluded part is ≪ (H/Q)·p^{o(1)} per A, against B/A. This needs α+β < ρ. ✓
  The margins are compatible. For example, at b = .75 take α = β = .005, δ = .1175 and ρ = .03: then γ = .1225,
  α+3ρ = .095, and β+2δ+2α+2ρ = .31. ✓
  Remaining fraction ≥ 1 − .645 − o(1) > 0. ✓
* **Central test with h squarefree.** It is h | a: r ≡ ab (mod h) and |r| < h/2. ✓
* **The finite data agree with the shape of the result.** Fraction of squarefree h in the shell: 0.64 (pos) and 0.64
  (neg) at 17 401 609; 0.64 and 0.65 at 8 813 281. Both signed shells are nonempty from 102 001 on (§R1).
* **Heuristic consistency.** The log-box available at finite p has volume ≈ (1−b)³/12 in (log d, log g, log A) units.
  At 17 401 609 this predicts a "broad" count of order B. The panel has 1.8B. So the asymptotic ≫ B log³p carries a very
  small constant, and the panel does not exhibit the log³ growth. This is not a defect: the note does not extrapolate.

## 4. §5–§6 finite claims and (5)

* **(5).** Re-derived. ab ≡ r and a+b ≡ 4Ar (mod h). db−a = pAh gives (p/d) = −(h/d), so (h/d) = 1 and
  (−d/H) = (2/d)^e. Then dr ≡ a² and d(4A²r−1) ≡ (2Aa−1)² (mod h). gcd(z,H) = 1 implies the needed coprimality of a,
  resp. 2Aa−1. ✓
* **Odd h.** The claim that r = +1 forces h ≡ 1 (mod 4) for odd h is checked numerically (§R3).
* **§5 statements: all verified against the independent replay.**
  * Equalities 2 = 4/2 at 3361 and 4 = 8/2 at 5569.
  * 577: central 0 against 2 records at |r| = 1; 577 is outside 𝔐.
  * 1724209: raw 14 against shell1 56.
  * (4a) at B = ⌊p^{.75}⌋ holds on 13 of the 14 (★)-zero primes and fails at 577.
  * A central witness exists at 13 of the 14.
* **F1–F3 values: verified.**
  * F1: odd squares give 0.
  * F2 (m = 8): 131 gives (7,75,21) at m = 4 and 0 at m = 8; 241 gives shell16 = 2 at m = 8.
  * F3: 4545 and 105 (71,71,3).

## 5. Optional fixes (no required fixes)

* **O1 (§2, "The test allows more than (★)").** The divisibility test is weaker than (★)'s. But the *family*
  (d,g < p) contains only the (★) solutions with u,B ≥ 2 (`Z60_DYNAMICS` Lemma 1), not the boundary solutions. Concrete
  example at a hard prime: p = 4201 ∈ 𝔐 has the (★) triple (u,B,C) = (382,1,3) with factors 4583·11 = 12p+1 and
  4583 > p. Suggested wording: "contains every (★) solution with u,B ≥ 2".
* **O2 (§0/§3 label).** Name the Kusmin–Landau first-derivative test (it is elementary) and "Beurling–Selberg" next to
  Weil/Salié/Selberg.
* **O3 (F4, panel).** 17401609 = 47·370247 is the last *composite* (★)-zero in 𝔐 (FRONTIER §2.1). Its row tests the
  Jacobi version and is not a prime row. Say so in F4.
* **O4 (§3).** State explicitly that kpA/D² < 1 for k ≤ K, which Kusmin–Landau needs in the ℓ¹ bound. It follows from
  the displayed inequality.
* **O5 (§5 replay text).** "no independent check" can now cite this review's replay.

## 6. Independent replays (all bounded: `ulimit -v 6000000`, `timeout 90`, one process; each run < 15 s)

Scratch code is in `/tmp/z97x_opus/` (not committed). It is written from scratch and does not import `scripts/z97_lower.py`.
* **R1. Panel.** `replay.py` enumerates all ordered pairs directly (no g ≥ d doubling). It uses its own textbook Jacobi
  symbol. The nearest j comes from t = round((d+1)(g+1)/(m²C)) with an exact tie test. r comes from m·ab − h(n+j), and
  is cross-checked against h(T−j)/m with Fractions. A runs over all divisors of gcd(x,y) with A²|C.
  * **Result: all 33 rows identical** to `panel.txt` in columns n, m, raw, central, shell1/4/16, broad, distinct_broad
    and B (`diff`).
  * **Every central pair (m = 4) was turned into an explicit ES identity via §2 and verified with Fractions.** This
    covers all raw central pairs on all rows (e.g. 28 at 17401609).
  * Extra per-sign shell (B/2,B] counts at b = .75 (pos/neg; squarefree h pos/neg):
    * 102001: 12/138; 10/110
    * 712321: 2850/2104; 1804/1318
    * 8813281: 37742/29514; 24046/19052
    * 17401609: 58978/53842; 37786/34452
    * 17401609 at b = .8: 60944/46658
  * Both shells are 0 for p ≤ 9601, because h ≤ C < p/4 clips them. This is expected; the note makes no finite-B claim.
* **R2. Type II cross-check.** The raw central count was compared with an independent Elsholtz–Tao Lemma 1.1(c)
  enumeration (f = 4acd−1 | cn+a, both factors < n), for all n ≡ 1 (mod 4), 5 ≤ n < 2000: **0 mismatches**. The
  original's `check_small()` was also run separately (dependent replay): passes.
* **R3. Identities.** (2), (5) and the r = +1 ⇒ h ≡ 1 (mod 4) remark were checked on all 1636 records with 0 < |r| ≤ 16
  at 409, 577, 2521, 3361, 5569, 9601, 23929, 83449, 102001, 329617 and 1000033: no failure (24 records with r = +1 and
  odd h).
* **R4. Main-term constant.** See §2 above.

## 7. Not checked

* The citations and readings of earlier notes in §1 (NONCRT_POINTWISE, Z53_GENUSX, Z54_EXACTSUM, z79 LOWER_TAIL,
  LOWER_TAIL_ASTRA, LOWERTAIL_DEEP_FABLE) and the B1–B6 screen semantics.
* The F2 remark on `data/z58/screens/r8_zeros_1e10.txt`.
* The original script's full `main()` was not rerun: every row was reproduced independently instead.
* No literature priority search. The proposition is a standard Kloosterman/modular-hyperbola equidistribution count, and
  the note does not claim novelty.
* Explicit constants in the Beurling–Selberg/Kusmin–Landau steps (only exponents and uniformity were checked).
* Lean: none.

**Recommendation:** accept the scoped labels as written (PROVED rel. the classical inputs; §5 EVIDENCE). Record it at
export as a WAVES line (NULL/auxiliary). No STATUS or FRONTIER promotion. The optional fixes can be made at export.
