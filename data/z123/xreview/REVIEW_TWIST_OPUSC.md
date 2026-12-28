# REVIEW — `notes/z123/TWIST.md` second round (727e902cf..beae6876b), independent hostile, Opus 5.5

Reviewer: Opus 5.5 (Claude), cross-lab on Astra work. **Scope:** only the round-2 diff: the §0 changes, §5 (head test,
threshold (7), controls, the D=2 refutation), §6 (signed normal form, star, center factor), §7 (coarse chart, center,
preservation, explicit tiles), §8 (exact reachability, local impostor). §§1–4 are taken as stated in the first-round
review `REVIEW_TWIST_OPUS.md` (commit b204c3379, "R1"). I checked only their interface with §§5–8. R1 was committed
*after* beae6876b, so round 2 did not address R1. Interactions are in §4 below. No edits to the note, master files or
other agents' work.

## Verdict: **ACCEPT-WITH-FIXES**. The fixes are form, label and scope wording. I found no mathematical gap.

* §5's weakened threshold is correct line by line. Under the head test (and automatically for `p ≤ 8D²−11D`) the whole
  §§1–3 theorem goes through for `D≥2`. The six controls check by hand and by replay.
* The D=2 refutation at 3361 is exact. I replayed it independently: the word is in H, it is star-fixed, ν=−1, and 3361
  has no even multiplier. Without the tests, signed (even twisted-symmetric) winding does **not** descend to Type II.
* The §6 normal form, the uniqueness argument, the star action and the middle-factor parity argument all check. So does
  the §7 center algebra (symmetric, negative definite, (9), preservation, no portal, explicit tiles). §8's exact
  reachability criterion and the impostor check too; I found concrete impostor primes 4201 and 604801.
* **No CLAIMED proof of ES. No major flaw.** Triage BARRIER-SCOPED is acceptable. It should be one FRONTIER §6 line merged
  with R1's suggested line. STATUS delta: **none**, agreed.

## 1. Line-by-line checks

### §5 head test and threshold (7)
* `λ=(1−√(1−1/D))/2` solves `λ²−λ+1/(4D)=0` ✓. λ decreases in D, and λ(2)=0.14645<3/20 ✓.
* **Tail disks.** Write words in the scaled generators. Suppose a B-initial tail lies in `|1/x|≤2kλ`. Then
  `|1/A^{kl}(x)|=|2kl+1/x| ≥ 2k(1−λ)`, so `|A^{kl}(x)| ≤ 1/(2k(1−λ)) = 2mλ`. This uses `4kmλ(1−λ)=1` ✓.
  Symmetrically `|B^{ml}(x)| ≥ 2m(1−λ) = 1/(2kλ)` ✓. On imaginary inputs `|2kl+1/x| ≥ 2k` ✓. Hence |α|,|β|≤λ, with the
  empty-tail choices of z as in §2 ✓.
* **From (2).** `|e| ≤ (|a|+|b|)/(1−λ) + 1/(4D(1−λ)²) = (|a|+|b|+λ)/(1−λ)`, since `1/(4D)=λ(1−λ)` ✓. This is <3|ab|
  because it amounts to `|ab| > (1.15)/(1.55)` at λ<.15 ✓. So ab>0, and `(4D−3)ab < p` ✓, giving `p ≥ 5ab > 3ab` ✓.
  That is all §3's `e|p ⇒ e=−1` step needs.
* **Reflection.** Negating all exponents is conjugation by diag(−1,1), which commutes with Δ and Δ′. It leaves e and h
  fixed and negates C and F ✓.
* **(6) is necessary.** `h+1/(4D) = Cα+Fβ−eαβ`. With `|C|+|F| ≤ |CF|+1 = |ab+eh|+1` (C,F nonzero integers) this gives (6)
  ✓. The test quantifies over all nonzero integer h, independently of i,j. That makes it stronger than needed, which is
  fine.
* **(6) ⇒ ab ≥ 2D−2.**
  * `|h|−1/(4D) ≤ λ(ab+|e||h|+1)+λ²|e|`. Divide by λ|h| and use `1/(4Dλ)=1−λ`. This gives `1/λ ≤ ab+2−λ+(1+λ)|e|` ✓.
  * Substituting `|e| ≤ (ab+1+λ)/(1−λ)` gives exactly `(2ab+3−λ+2λ²)/(1−λ)` ✓ (I expanded it by hand).
  * `1/λ = 4D(1−λ) = 4D − 1/(1−λ)` gives `4D ≤ 2ab+4−λ+2λ²+1/(1−λ) < 2ab+5.18` ✓. So ab ≥ 2D−2 ✓.
* **Contradiction with (7).** `p ≥ 4Dab − (20/17)(ab+1.15) = (4D−20/17)ab − 23/17`, which at ab=2D−2 equals
  `8D² − (8+40/17)D + 1 > 8D²−11D` ✓. The bound is monotone in ab because 4D−20/17>0 ✓.
* **Single-row test.** If N ≥ 2D−2 then `p ≥ (4D−1)N−1 ≥ 8D²−10D+1`, so under (7) N ≤ 2D−3 ✓.
  * Rows N and N+1 are disjoint iff `2N+3 < 4D`, which holds for N ≤ 2D−3. The note's stated reason "since N+1<2D" is
    slightly off: the condition it needs is N ≤ 2D−2 (fix F6). The conclusion is right.
* **Is §3 really D-free under the head test?** Head compatibility needs `p·2m(1−λ) > 2mλ`, which is trivial ✓.
  * Rigidity in the positive-quotient and freeness paragraph comes from C,F>0 ⇒ CF≠0 ⇒ (head test) h=0 ✓.
  * Positivity (`qu−pt=kC`, `n≥kC`), the weights and the decode do not use D at all ✓.
  * The claim "the rest does not need p>3Dab" holds.
* **Grid replay (EVIDENCE, my float engine).** For every D in [2,39] and every prime p≡1 (4) with p ≤ 8D²−11D, both tests
  pass. There were 0 violations.

### §5 controls (hand plus replay)
* **Tuples.** 13:(1,2,1,2), 37:(1,2,1,5), 97:(1,5,2,5), 181:(1,2,1,23), 193:(2,5,1,5), 3361:(1,29,10,29). Each tuple is
  checked against `p=4Dab−(a+b)/d` ✓.
* **(7).** It holds for 37, 97, 181 and 3361 (3361 ≤ 6409) and fails for 13 (bound 10) and 193 (bound 145) ✓.
* **p=13, D=2.** The only surviving row is N=2 (`.854·3 ≤ 3.146`), with e=3.
  * The |h| bound is `(1−.439)|h| ≤ .629`, so |h|≤1.
  * h=1: 1.125 > .943. h=−1: .875 > .357 ✓.
* **p=193, D=5.** The only surviving row is N=10, with e=7 and λ=.052786.
  * h=1: 1.05 > .9697. This is the tightest margin in the note but holds.
  * h=−1: .95 > .231 ✓.
* **Single rows.** [2] and [10] ✓.
* My implementation of the full head test (all a,b and all h; `λ|e|≥1` treated as failure) passes at all six controls.
  It also passes at 409 (D=8). It fails at 241 (D=3).

### §5 "Why not all D?" — the D=2 refutation (replayed exactly)
* `X=(A²)¹B⁻²(A²)⁻⁴B⁻⁴(A²)¹B⁻³(A²)³⁹⁵` gives X = (−20349303, −12878, −86565916, −54783), with `X₂₁ = 2p·X₁₂` ✓.
* `Y = ΔXΔ⁻¹` has the reduced word `B⁻³⁹⁵ A⁶ B⁻¹ A⁸ B⁴ A⁴ B⁻¹`, which lies in L=⟨A²,B⟩ and is the reversed, negated,
  letter-swapped list ✓. X is star-fixed ✓.
* ν=−1 by Rademacher Φ through EISEN (5), using R1's Dedekind-sum engine; it agrees with the WINDSEMI count in the note.
  χ_p(X₁₁)=−1 and X₂₂<0, consistent with §7 ✓.
* The §2 data are (1,395,−201,−2,−3,602,7,−19) ✓. The 3361 tuples are exactly {(5,34,1,5),(1,29,10,29)}, so there is no
  even multiplier ✓.
* This one word refutes, at (p,D)=(3361,2), **both** 1⇒4 of §1 **and** the §6 theorem (odd star-fixed ⇒ D₀=D) once the
  tests are dropped. The note says the first. It should also say the second explicitly (fix F5).
* **Necessity controls.** In R1's strip harness, rigidity trips at (37,2), (97,2) and (181,2), where the head test fails.
  For example at 97, D=2: (a,b,i,j,e,h,C,F)=(−4,−3,2,−9,−1,−1,13,1). At head-passing pairs with D<√p it runs clean, with
  Σweights=ν on every element: (13,2) both splittings, (73,3), (97,4), (97,(2,2)), (181,5), (193,5), (157,4), (61,4).
  That is 600 random products each. The head test is therefore not vacuous and is close to the true edge.

### §6 normal form
* **Star.** From `PX=YQ` and `TPT⁻¹ ∝ P⁻¹` (checked: `TΔ⁻¹T⁻¹ = diag(1,1/p) = Δ/p`, same for Δ′) we get
  `Q·(TY⁻¹T⁻¹) = (TX⁻¹T⁻¹)·P`. So star is a leg Q→P, and it is involutive ✓.
* **Twisted symmetry.** With W=TΔ=[0,−m;kp,0], `tr(XW) = kp·X₁₂ − m·X₂₁`. So (8) ⇔ trace zero ⇔ (XW)² is scalar ✓.
* **Packets.** An I=J=1 packet `A^{ka}B^{md}A^{kb}` is star-fixed ✓.
* **S legs.** `S((a,b),(−C,−F))` reproduces (3) exactly. Conversely, two distinct labels with `ab=a′b′=N` and `z≡z′ (e)`
  give (1) with h=0, nonzero integral i and j, and the EISEN (7) relation `ej=a+C` ✓.
* **e=−1.** `L(z)L(z′)⁻¹ = S(z,z′)` ✓, and `T L(z) T⁻¹ = L(b,a)⁻¹` ✓. Both were multiplied out symbolically.
* **Same row.** From h=0, `e = a/j + b/i`, so `|e| ≤ |a|+|b| ≤ ab+1` ✓. Under the single-row test every non-parabolic leg
  therefore has the same N and the same e.
  * S needs e≠−1 and L needs e=−1, so the two never coexist.
  * When e≠−1 there is no portal, so all factors sit at Δ. This is what makes the label-cancellation argument complete.
    The note leaves the reason implicit (fix F7).
* **Nonemptiness and uniqueness.**
  * S∘S cancels iff `a₂=a₁′`, which forces `z₂=z₁′`, an allowed reduction ✓.
  * When the intervening parabolic uses the same letter, its scaled exponent is a multiple of p, while the outer
    magnitudes are ≤ 2N < p ✓. This needs N ≤ (p+1)/(4D−1) ≤ p/(4D−2), true for p ≥ 4D−2.
  * Each S has a nonzero interior run ✓.
  * In the comparison step, combining a first unequal pair keeps both outer labels, so no new edge reduction appears ✓.
* **Star on factors.** `S(z,z′)* = S(σz′,σz)`, checked entrywise (i\*=j, j\*=i) ✓. Parabolic kinds are exchanged ✓, and
  `L(z)* = L(σz)⁻¹` ✓.
* **Weights.** An S has nonzero weight iff its labels have opposite signs and e>0; the weight is then sgn a ✓. Star
  preserves it ✓.
* **Middle factor.** A star-fixed reduced list is palindromic under star (by uniqueness), so odd ν forces odd length and
  a star-fixed middle S of weight ±1. Then `a′=−b, b′=−a ⇒ i=j=(a+b)/e`, which is a D₀=D packet ✓.
* **Brute-force falsifier (EVIDENCE).** At (p,D)=(61,4) the tests pass and D | D₀=8 but D ∉ {D₀}. §6 predicts that H has
  odd ν while every star-fixed loop has even ν.
  * Search: all star-fixed words in (k,m)=(4,1) with ≤6 runs and |x|≤8 (12 found, all 5-run, ν∈{−2,0,2}); with ≤9 runs
    and |x|≤2; and in (2,2) with ≤8 runs and |x|≤2.
  * Result: **no odd ν**. Over a random sample of H elements, ν≠0 occurs on 1153 of 1660 ✓.
  * Positive controls (13 at (2,1), 13 at (1,2), 37, 181): every odd star-fixed word found by brute force (≤7–9 runs)
    passes the §7/§8 checks below.

### §7 center
* **Algebra.**
  * The fixed point of TM is `(2mz+i√(pm/k))/u` (re-derived) ✓.
  * C-membership ⇔ `2|z| < u` and `4Dz²+p > 2|z|u ⇔ v>2|z|` ✓.
  * `TV⁻¹T⁻¹ = diag(m,k)Vᵀdiag(m,k)⁻¹ ∝ J⁻¹VᵀJ` gives `ΔXJ⁻¹ = VMJ⁻¹Vᵀ` ✓.
  * `det(ΔXJ⁻¹) = pm/k > 0`, so the form is definite with the sign of X₂₂ ✓.
  * X₂₂ mod 4D is a homomorphism on Γ⁰(2m)∩Γ₀(2k), so X₂₂≡1 (4D) ✓.
  * χ_p(X₂₂) = (p|q) = (−D|q) = χ_{−4D}(q) = sgn X₂₂, by an odd Kronecker character mod 4D ✓.
* **Side avoidance.** The order-2 rotation fixes every geodesic through the center, and XW swaps the f-A and g-B side
  types. Colors mod 2 after conjugation by diag(1,m) separate the side types, and Δ and Γ(2) preserve colors ✓
  (hand-checked).
* **Preservation.** `XW = U₀(S₁TP)U₀⁻¹` and `M_S = V⁻¹V₀PU₀⁻¹U = V⁻¹ΔU` ✓ (derived independently).
  "No portal" follows from single-row e>0 vs e=−1 ✓.
* **Explicit tiles.** `UTV⁻¹T⁻¹ = A^{ka}B^{md}A^{kb}` ✓. Rounding never ties, since e is odd ✓. `ab ≥ |z|(e−|z|)` ✓, which
  gives `v ≥ 4D|z|−1 > 2|z|` ✓.
* **3361, (29,1) replay.**
  * `U=A²⁹B¹⁰`, `V=B⁻²⁹` and `UTV⁻¹T⁻¹/km` is exactly the packet `A²⁹B¹⁰A⁸⁴¹` ✓.
  * `M=[−3,2;58,−1159]` ✓.
  * My independent exact tile algorithm returns the same tiles and the same M ✓. `|y|²/|Re y| = 3/58 ∈ (1/29, 1)` ✓.
* **Exact independent replay of the center geometry (EVIDENCE).** My engine computes the fixed point of XW in exact
  quadratic arithmetic and runs the tile reduction into C on both charts. It found no mismatch on:
  * all odd star-fixed brute-force words above. Each M has form (9) and satisfies §8's factorization criterion.
  * 649 random odd loops `G·c·G*` (G a random signed product of H generators, c a packet) at 13, 37 and 181. Each
    center M equals the packet's M.

  The second item mostly tests equivariance of my tile algorithm. The substantive "every odd star-fixed loop is R S R\*"
  rests on the §6 proof, which I checked by hand.

### §8
* **Reachability ⇔ marked factorization.** Necessity runs (9) ⇒ X=UTV⁻¹T⁻¹ odd star-fixed ⇒ §6 R S R\* ⇒ M=M_S ⇒
  `u=e`, `N=(p+u)/(4D)`, `a≡z`, `b≡−z (u)`. Sufficiency goes through the explicit packet; z is fixed by |z|<u/2 ✓.
  Necessity uses both tests; sufficiency uses neither.
* **Impostor algebra.**
  * det M = 11(8D−1)−36D = 52D−11 = p ✓, and u=11, z=3, N=13 ✓.
  * The positive factorizations of 13 sum to 14, which 11 does not divide ✓. Residues mod 11: (1,2),(2,1) against the
    negatives (10,9),(9,10), so no mixed congruent pair ✓.
  * In V, p | nK+3 and p | 12Dn+11 (since −36D+11K = p) ✓. V₁₁ = 1−8D and V₂₂ ≡ (−11)/(−11) ≡ 1 (4D), using gcd(D,11)=1
    ✓.
  * The prime-power closure argument (clear the column and row with shears, realize diag(t,1/t) through `B⁻¹A^{Dr}`,
    preliminary shear at ℓ∤4D, CRT with zero exponents) is hand-checked ✓.
* **Replay.**
  * CRT class 4201 mod 120120. The first primes are **4201** (D=81) and **604801** (D=11631).
  * At both: (7) holds, the single row is [13], V is integral with det 1 and diagonals ≡1 (4D).
  * The reduced Γ(2)-word of V has A-exponents ≢0 mod D, so V∉L exactly. There is no Type II multiplier divisible by D,
    and no mixed congruent label pair ✓.
* I did **not** numerically exhibit words of L congruent to V mod N.

## 2. Substance critique

* **What is new and real.** The descent now reaches `D ≈ √(p/8)` instead of √p. At every II₁ zero p≡1 (4) below 3400 (16
  primes, 3361 included) some actual multiplier D₀ passes both tests (EVIDENCE, my replay). Among the 147 primes p≡1 (4)
  below 2000, testing at D=D₀ fails only at 5, 17, 41, 73, 241, 1201 and 1321. Each of these has II₁, against R1's 38
  misses under √p.
* **The supply direction is unchanged.** Applicability is checkable only by already knowing a Type II tuple with a large
  enough D₀. Everything in §§5–7 is an exact re-encoding: signed or twisted-symmetric odd winding at D ⇔ Type II with
  D₀=D, under the tests. The note says so.
* **Sharpest structural point (worth one sentence in §0 or §5).** The D=2 word shows that H does carry winding beyond
  Type II where D is small. The tests fail in exactly that regime, so descent fails exactly where signed supply might be
  cheap. Where descent works, the H-supply problem is Type II supply. So no "find signed winding first, descend later"
  strategy survives inside this frame without a new input bridging the two regimes. §8 adds that congruence (profinite)
  data cannot detect reachability even at one prescribed center.
* **Barrier status.** §8 is a correct METHOD-CX/BARRIER-SCOPED. Its root cause is that thin free subgroups are not
  congruence-closed: you need actual membership, not membership mod every N. That is the same root as §4's last
  paragraph and should be merged with it, not presented as a new broad barrier.

## 3. Required fixes (by location)

* **F1 (§1 Theorem and §2 first line; form, carried over from R1-F5).** Both still state the hypothesis as `D≥√p`. Add
  "(or the §5 head test)" or a forward pointer. Otherwise §1 and §0 disagree.
* **F2 (§4 ¶1).** "Neither multiplier reaches √p, so **all** the groups of the theorem have zero winding there" now
  reads as contradicting §5, which applies at D=29 with winding one. Qualify it as "the D≥√p groups" and point to §5.
* **F3 (§4 ¶2 and §8 ¶3; carried over from R1-F2).**
  * "hard primes": both families are ★/Type-II-soluble (§4 through (1,13,2,D); §8 through ★). Say "primes ≡1 (840)".
  * In §4, rename the clashing `e` in `p=4D₀a₀b₀−e`, and use `D₀ ≤ (p+2)/4`.
* **F4 (§0 Label and §5; carried over from R1-F1).** The D=2 refutation word and the §4 lists are finite exact
  computations with no committed script. Do one of:
  * commit a short replay script; or
  * label them CERTIFIED with "two engines (lane plus `REVIEW_TWIST_OPUSC.md`)" for the D=2 word, keeping EVIDENCE for
    the §4 list.
* **F5 (§5 "Why not all D?").** State that the same word also refutes the §6 theorem without the tests: X₂₁=2pX₁₂ is
  exactly (8) at k=2, m=1, ν is odd, and there is no D₀=2. Right now only the §2/§§1–3 failure is spelled out.
* **F6 (§5 last line of "Improvement").** Disjointness of adjacent rows needs `2N+3<4D`, i.e. N≤2D−2. Here it holds
  since N≤2D−3. Fix the stated reason.
* **F7 (§6 nonemptiness).** Say explicitly that, under the single-row test, S-factors (e≠−1) and portal factors (e=−1)
  never coexist. So when e≠−1 all factors sit at Δ, and when e=−1 the only non-parabolic factors are L^{±1}. The
  label-equality argument is complete only because of this.
* **F8 (§5 heading and §0 F4 row).** "All six small II₁ controls" should say "the six II₁ zeros among the standard
  controls {13,37,97,181,193,241,409,3361}". The II₁ zeros 541,…,2473 lie between them. Optionally add the reviewer
  datum: all 16 II₁ zeros ≤3400 pass at some D₀ (EVIDENCE).

**Triage:** BARRIER-SCOPED / METHOD-CX, as one FRONTIER §6 line. Suggested wording: "TWIST: signed periods on the
two-tape tilt-D subgroups ≡ Type II with D|D₀ (and twisted-symmetric odd ⇔ D₀=D) under `p≤8D²−11D`/head test; fails
below (3361, D=2); congruence closure does not detect reachability (§8)". **STATUS delta:** none.

## 4. Interaction with R1
* R1-F1, F2 and F5 are still open, now joined by new instances (F1–F4 above).
* R1-F3, the quantitative scope under √p (38/147 misses), is **superseded** by §5: the miss count is 7/147 testing at
  D=D₀.
* R1's observation "no failure for 1<D<√p in a small search" is now explained, because those pairs pass the head test.
  The head-failing pairs (37,2), (97,2) and (181,2) do trip rigidity.
* Nothing in §§5–8 contradicts R1's checks of §§1–3. The proof of §§1–3 is reused verbatim with ρ replaced by λ.

## 5. Coverage and what was not checked
* **Hand-checked.** All of §5's algebra. The §6 identities (S, L, star, weights, cancellation, uniqueness). The §7
  formulas, the definiteness/reciprocity step and the color argument. §8's matrices and the closure argument.
* **Replayed** (my code; `uv run --offline --no-project python`, `/tmp`, each run under 15 s, under 200 MB). It reuses
  R1's Φ/ν/decomp engine (Opus-authored, independent of the lane). Covered: the D=2 word; head and single-row tests at
  the controls, on the (7) grid D<40, and over the coverage sets; the R1 strip harness on 13 (p,D) pairs; the brute-force
  star-fixed searches; the exact-arithmetic center tiles; the §8 impostor at 4201 and 604801.
* **Not checked.**
  * EISEN (5) itself.
  * The WINDSEMI hand count of ν (replaced by the Rademacher computation).
  * The ORBIT comparison sentence.
  * A numerical approximation of V by L-words mod N.
  * Star-fixed words beyond ≤9 runs and small exponents. The §6 "every odd star-fixed loop is R S R\*" is
    proof-checked, not exhaustively tested.
  * The F1–F3 screen rows.
  * Anything at composites.

## Appendix: key replay code (beyond R1's `strip.py`, `run.py` and `t2.py` appendix, reused unchanged)

<details><summary>head test (c2.py core)</summary>

```python
import math
def lam(D): return (1-math.sqrt(1-1/D))/2
def head(p,D):                      # returns list of violations; [] = head test passes
    l=lam(D); bad=[]
    for a in range(1,p+1):
        if (4*D-3)*a>p+3: break
        for b in range(1,p+1):
            e=4*D*a*b-p
            if e>0 and (1-l)*e>a+b+l: break
            if (1-l)*abs(e)>a+b+l: continue
            if l*abs(e)>=1: bad.append((a,b,e,'unbounded')); continue
            H=int((l*(a*b+1)+l*l*abs(e)+1/(4*D))/(1-l*abs(e)))+2
            for h in range(-H,H+1):
                if h and abs(h+1/(4*D))<=l*(abs(a*b+e*h)+1)+l*l*abs(e)+1e-12: bad.append((a,b,e,h))
    return bad
def single(p,D): return [N for N in range(1,p+1) if abs(4*D*N-p)<=N+1]
```
</details>
<details><summary>exact center tiles (c4b.py) and star-fixed search (c4.py search)</summary>

```python
def center_tiles(X,p,k,m):          # needs strip.py: wmat, mul, inv, red
    a,b,c,d=mul(wmat(X),(0,-m,k*p,0)); assert a+d==0
    disc=(a-d)**2+4*b*c; r=Fr(a-d,2*c); s2=Fr(-disc,4*c*c)   # center = r + i*sqrt(s2)
    def tile(r,s2):
        w=[]
        while True:
            if abs(r)>=m: n=round(r/(2*m)); r-=2*m*n; w.append(('B',m*n))
            elif r*r+s2<=abs(r)/k:
                q=r*r+s2; yr=r/q; ys2=s2/(q*q); n=round(yr/(2*k)); yr-=2*k*n
                q2=yr*yr+ys2; r=yr/q2; s2=ys2/(q2*q2); w.append(('A',-k*n))
            else: return inv(red(list(reversed(w))))
    U=tile(r,s2); V=tile(p*r,p*p*s2)
    return U,V,mul(mul(wmat(inv(V)),(p,0,0,1)),wmat(U))
def search(p,k,m,R,E):               # all words <=R runs, |x|<=E with X21=(pk/m)X12 and ΔXΔ^-1 in L
    found=[]; exps=[x for x in range(-E,E+1) if x]
    def dfs(M,w,last,depth):
        if w and M[2]*m==p*k*M[1] and M[2]%p==0:
            Y=decomp(conj(M,p))
            if inL(Y,k,m): found.append((list(w),M,Y))
        if depth==R: return
        for l in 'AB':
            if l==last: continue
            for x in exps:
                n=(k if l=='A' else m)*x; w.append((l,n))
                dfs(mul(M,Apow(n) if l=='A' else Bpow(n)),w,l,depth+1); w.pop()
    dfs(I,[],None,0); return found
```
</details>
<details><summary>§8 impostor (c10.py core)</summary>

```python
Mod=120120; r=4201                  # p≡1 (840), ≡−11 (52), ≡−1 (11)
for p in (4201,604801):
    D=(p+11)//52; K=8*D-1; n=(-3*pow(K,-1,p))%p
    num=mul(mul((p,0,0,1),(1,0,2*D*n,1)),(-K,-6,-6*D,-11)); V=tuple(x//p for x in num)
    assert all(x%p==0 for x in num) and V[0]*V[3]-V[1]*V[2]==1
    print(p,D,V,V[0]%(4*D),V[3]%(4*D),inL(decomp(V),D,1))   # -> 1 1 False
```
</details>
