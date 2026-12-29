# REVIEW_THIRD_OPUSB — hostile cross-lab review of z131 THIRD at `a6b426195`

Reviewer: Claude (Opus, "B"), independent. Author lane: Astra. Object: `git show a6b426195:notes/z131/THIRD.md`
(the only lane file in `a0563abc2..a6b426195` belonging to THIRD; no scripts or data were added by THIRD).

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in the deductions of §§2–5, and the result is not a
CLAIMED proof of ES. The fixes concern scope and precision: drop sizes are missing from §0, pins point to pre-review
inputs, the note does not say it is numerically vacuous, and a few interface parameters are left implicit.
**Triage NULL agreed; STATUS delta none agreed.**

## 1. What the note claims, restated

The setting is a hard p, `L=log p`, `X=p^.05`. Fix a<1 with `δ=D(a)<min(ε/2,10⁻⁵)`. Then at least `X L^{−ε}` distinct b in
(1.6X,1.9X) are the debt at an unrestricted direct minimum (k₁, credit H, debt b). That minimum is reached by a
**rise** from (k₀, credit 1, debt H), with `X^α<H<X^β<X^{1/2}`, and is followed by two locked whole-debt drops:
`(bs,c)`, G=1, c∈(X,1.25X), and `(cj,h)`, G=g|c, h∈(Y,2Y), `Y=XL^{−.02}`. All levels are jointly selected.

The structure of the proof:
* §2 is a **raw** lower bound on pairs (b,s): `≥XL^{−2η−τδ}`.
* §3 (5) is a k-th moment bound that gives distinct b; (6) bounds the raw pairs per c by `L^{o(1)}W(c)`.
* §4 deletes the bad c at W-weighted (ν) cost `O(L^{−1.11δ})`. This is below the raw supply `L^{−1.02δ}` because of the
  `(1−2δ)` entropy comparison.
* §5 checks the locks.

## 2. Line-by-line checks (all by hand unless marked)

**§2, supply (4).**
* **Count.** For each (s,P,m) the q lie in one reduced class mod 4sm (b₀ is a unit root mod m, and `4b₀s≢1` for one of
  ±b₀), in an interval of length 1.2Xs/P. φ(4s)≤2s gives `≫X/(PmL)` split primes.
* **GRH relative error.** Against main ≥ `X/(4LmP²)` it is `≪L³mP^{3/2}s^{1/2}X^{−1/2}=X^{β−1/2+o(1)}`, so this is the
  real use of β<1/2. The split twist (q/p) stays nonprincipal modulo 4smP·p. ✓
* **Random translation.** The c-arc has length `X/(4n)≥1/(60.8S)=L^{−τaℓ+η}/60.8`. DENSE §4 applies with `C log 2=τaℓ`,
  J=Cw+O(1) and ε=η/2 (see R4). It is translation-invariant, so the orientation at q is irrelevant. It depends only on
  q mod P, which is equidistributed in the class because (P,4sm)=1. ✓
* **Uniqueness.** P is the full M-part of n because q≍XS/P ≫ exp(L^τ). At most `O(1/α)` launch m≥X^α divide b²+4p.
  So (s,P,m,q)→(b,s) is O(1)-to-1. ✓
* **Exponent.** `∑_P 1/P=L^{τa(1−log a)−τaℓ}=L^{τ(1−δ−aℓ)}`, using `a(1−log a)=1−D(a)`. With `σ=τaℓ−η` the total is
  `L^{−2η−τδ}`. ✓
* **Launch primes.** The DENSE §2 t-argument with P=1 and m prime: m>t, so the orientation class is automatically a
  unit; `(H,(t+1)/4)=1` ⇔ `m≢−1` mod each r|(t+1)/4. The moduli are `L^{O(1)}` at sizes ≥X^α. Dyadic summation gives
  `∑1/m≍log(β/α)`. ✓ (This is a sketch, but adequate.)

**§3 (5).**
* At l∈M (l>2S) the k classes `4bs_i≡1` are disjoint. ✓
* The no-other-hit factor is `exp(−kτw)=L^{−kτ}`. Per multiplier and block, the list sums are
  `((r/2)w)^{⌊arw⌋}/⌊arw⌋!`, and Stirling gives `L^{τ(1−δ−aℓ)}`. `S^k` tuples then give `L^{−k(η+τδ)}`. ✓
* Bonferroni at order >10⁴kw: tail `(2kw e/u)^u≤L^{−8·10⁴k}`. CRT moduli are `exp(O(wL^{1−η}))=p^{o(1)}`. ✓
* Sanity check: k=1 gives pairs `≤XL^{−η−τδ}`, consistent with the lower bound `XL^{−2η−τδ}`. The extra `L^{−η}` is the
  q-primality cost `L^τ/L`.
* Deleting b with ≥k choices costs ≤ `S·XL^{−4}≤XL^{−3}`. ✓

**§3 (6).**
* O(1) primes q≥X^{1−o(1)} divide F(c)≤5p. P lies in ≤2 dyads, so there are ≤2W(c) values of P per q.
* s|n+1 with s≤L: after deleting n with ≥t₁ small primes in n+1 (count `XS·L^{−(1−o(1))√log w}`), the number of s is
  `binom(t₁+w/ℓ,t₁)=exp(O(w log log w/√log w))=L^{o(1)}`.
* Hence raw pairs at E ≤ `L^{o(1)}Xν(E)`. **The direction is correct: the raw supply is compared with an upper bound on
  the weighted deletion, never the reverse.** ✓
* The G=1 at the first drop is exactly what makes (6) a statement about the single polynomial c²+4p.

**§4, small sets.**
* The identity `H_a(z)−1=D(z)−D(a)−D(z−a)` was verified symbolically and numerically (residue <10⁻⁴⁰).
* The inequality `≤(1−2δ)D(z)` for z≥a:
  * The [a,2.1] case uses `D(2.1)=.45807<.5`.
  * For z≥2.1 I computed `inf D(z−1)/D(z)=.010569` (attained at z=2.1; scan to 10⁶). So the case holds for every δ<.005.
  * A grid check at a=.995,.996,.999 gives max of `H_a−1−(1−2δ)D<0`.
* Δ≤(1−2δ)I uses the nonnegativity of `(1−2δ)D` over prefixes. ✓
* The saving `max(.56,I)−(1−2δ)I≥1.12δ` is correct in both cases (I≤.56 and I≥.56). Minus δ/1000 this gives 1.119δ. ✓
* `D_τ(v)≥D(v)−η(1−v)+O(η²)`; D(.95)=.0012714. ✓
* COUNT §2 (4) applies verbatim with c for b and S=τ. The FLIP §3.1 F-only variant needs `h_i≤ε/2`; here
  `r≤δ/4000≤(δ/1000)/2`. ✓ (This should be stated; see R6.)

**§4, exit.**
* **CORREL.** CORREL §1 profile theorem with A=B=1, S=[1,L^.57]: S, the signs (all −) and F are fixed before c, as the
  reviewed CORREL demands. μ=L^{−D_τ(.9)+o(1)}≥L^{−1}. The exceptional fraction is `L^{−.57+D_τ(.9)}≤L^{−.5648}`.
  The count is `≫L^{.57−D_τ(.9)}≥2L^{.57−D(.9)−.0002}`, using `D(.9)=.0051755` and `D_τ(.9)<D(.9)`. ✓
* **DUAL (2) at u=⌊.9w⌋/w, v∈[.95,100].** The exponent is `≤−D(.9)−(.05ℓ−.0011−2η)=−D(.9)−.03356`. ✓ The Markov
  step costs `L^{−.0298}`, and the additive `L^{−2}` in (2) is harmless. What remains is ≥`L^{.5646}≥L^{.55}` admissible
  j. ✓
* **DUAL hyperplane.** I re-derived the hyperplane argument. The rows run over all primes of N, including those
  outside M and those of even valuation. `(g/N)=1` for odd g|c, and `(−4p/N)=−(N/p)=1`. Hensel applies since N is odd
  and coprime to 4pg. ✓
* **COVER §§2–3.** ρ=.9, γ=.615<.9ℓ=.62383, K=2≥.57, α=.57<γ. `N L^{−.615}≤5XL^{−.045}<Y` for large L. The interval
  (Y,2Y) lies inside (1,c). ✓
* **Budget.** ν(E) is dominated by `L^{−1.11δ}`, since `L^{−.001}`, `L^{−.0298}` and `L^{−1}` are all smaller for
  δ<10⁻⁵. The survivors are `≥XL^{−1.02δ}−XL^{−1.11δ+o(1)}−O(XL^{−3})`. So there are ≥XL^{−1.03δ} pairs, and hence
  `≥XL^{−1.03δ}/k≥XL^{−ε}` distinct b. ✓

**§5, locks.**
* For each of the four levels I checked integrality, k≡3 mod 4, `x=FV` with `RV=p+(F/G)z²` and `(V,z)|p`, and the
  credit `G·(F/G)=F`. The first level has `t x₀=p(t+1)/4+H²`, so (H,x₀)=1.
* CHARGE §3 (2) with lock-R `=Gu²≤p^{.2+o(1)}`, W=debt≤p^{.05+o(1)}, x/k≤p^{.05+o(1)}: the left sides are
  ≤p^{.7+o(1)}<k. g is squarefree, g|c|x, W>1. ✓ So "unrestricted" (both types, all G, all credits, at that level) is
  correctly inherited. No price is paid for it: the lock is pointwise.

**§0 / screens / labels.**
* F1–F4 are correct. The F1 remark holds: at a square p, (−p/m)=(−1/m)=−1 for m≡3 mod 4.
* The label scope is honest ("not over levels", "not three drops", "no net fall").

## 3. Replays (scratch `mktemp -d`, uv, ulimit -v 2 GB, timeout ≤85 s, one process)

* **mpmath, 40 digits.** All numerical constants of §4 were replayed: D(.95), D(.9), D(2.1), .05ℓ−.0011, .57−D(.9)−.0002,
  −.57+D(.9), .9ℓ. I also scanned the D(z−1)/D(z) infimum and checked the identity and the `(1−2δ)` inequality on grids
  for three a. All agree with the note.
* **Toy chain algebra (sympy).** 80 random chains `(1,H)→(H,b)→(bs,c)→(cj,h)` on primes 2·10⁴–10⁵ in the six Mordell
  classes. They use real t≡3 mod 8 split, prime split m=4H−1, random s, n with all prime factors split, j≤7, and
  squarefree odd g|c with N|h²+4pg. All 80 satisfy integrality, k≡3 mod 4 and the exhibited (credit, debt) at all four
  levels.
  * As expected, **none** meets the asymptotic size condition k<p at this scale. Brute-force minima matched the
    exhibited debt only sporadically (5/8, 1/8, 0/8, 1/8 by level).
  * This is uninformative about the lock, which is asymptotic only. It is recorded so that nobody reads the toy run as
    evidence for the lock.

## 4. Stress points and challenges

1. **The headline hides how small the drops are.**
   * b/c>1.28 and c/h>L^{.02}/2, so the combined log gain is `.02 log L+O(1)`. This is preceded by a rise by a factor
     `>1.6X^{1−β}`.
   * DUAL §5 has `XL^{−.30}` middle debts with factors `4L^.58` and `L^.35/2` (gain .93 log L).
   * THIRD trades drop size for start density. §0 must say so, or a reader of the Result line will over-read
     "two-drop tails".
2. **Pins.** THIRD pins DUAL `08b2b42d6`, CORREL `48288297a`, FLIP `5adf09fca` and TWO `1f084f40f`. These predate the
   reviewed integrations `dc66d2426`, `5b03c1cca`, `a1ebe043f` and `086e59e55`.
   * I read the diffs. For the cited sections they are clarifications only: CORREL "fix S, ε_s, F before b"; DUAL O(L/w)
     common primes and squares only over r²≤8XL; FLIP's variant relabelled as a Remark.
   * None of them invalidates THIRD, which already complies.
   * FLIP, DUAL, CORREL and HARMONIC do not exist in THIRD's branch tree, so their links resolve only on integration.
     HARMONIC `52c05848a` is not on main either. It is cited only as "related" and not used.
3. **Numerical vacuity.** The decisive margin is `1.11δ−1.02δ≈.09δ<10⁻⁶` of a power of L. It must beat `L^{o(1)}`
   losses, including (6)'s `exp(O(w log log w/√log w))` and the first-block `w^{O(1)}`. That needs roughly
   `log w≳10¹⁴`, which is absurdly beyond any computation. The note says only "No effective onset". DENSE and DUAL
   explicitly say "numerically vacuous"; THIRD should too.
4. **Could (6) be the weak link?** I tried to break it with a c that has many n|F(c) of the right size from different
   s with the same n. That is bounded by the s-count `L^{o(1)}`. Many q is impossible by size; many P is bounded by W
   by definition. No gap.
5. **Could the selected c be atypically heavy in W?** The selection can be adversarial, but (6)+small sets bound
   ν(E) for *every* E of μ-mass ≤L^{−.56}, so the selection is irrelevant. This is the right design.
6. **Is δ>0 genuinely necessary?** Yes, as the note says: at a=1 the comparison gives Δ≤I and no saving. The claim
   "for every fixed ε" is then correctly quantified, with a=a(ε) and k=k(δ).
7. **Not checked independently.** The internals of DENSE §4's random-translation lemma, the FLIP §3.1 pivot moment,
   the COUNT §2 Bonferroni proof, DUAL §§2–3, the CORREL/Hughes adaptation, COVER §1, CHARGE §3's proof, and GRH. These
   were all used at their stated interfaces only. Priority was not checked.

## 5. Required fixes (by location)

* **R1 §0 Result + §1 Theorem.**
  * State the drop factors (`b/c>1.28`, `c/h>L^{.02}/2`), the rise `b/H>1.6X^{1−β}`, and the comparison with DUAL §5
    (`XL^{−.30}`, factors 4L^.58, L^.35/2).
  * Clarify that "starting debt" means the debt at the second (rise-reached) level.
  * Put "levels jointly selected; minimum not over levels" inside the Theorem, not only in Scope.
* **R2 §0 Label / §1 Inputs.**
  * Re-pin to the reviewed versions (DUAL `dc66d2426`, CORREL `5b03c1cca`, FLIP `a1ebe043f`, TWO `086e59e55`) after
    confirming the cited sections are unchanged in substance (I found them so).
  * Add "links resolve on integration".
  * Mark HARMONIC as unused or off-main.
  * List the inputs' review status, as DUAL's reviewed §0 does.
* **R3 §0 Scope.** Add "numerically vacuous: final margin ≈.09δ<10⁻⁶ of a power of L against L^{o(1)} losses".
* **R4 §2 random translation.** Name the DENSE §4 parameter `ε=η/2`. The arc is `≥L^{−τaℓ+η}/61`, so `BZ=61L^{τaℓ−η}`
  needs ε<η.
* **R5 §4 prime squares.** Sum only over `l²≤N` (plus rounding), matching DUAL's reviewed text.
* **R6 §4 small sets.** State explicitly that `r≤δ/4000` meets FLIP's `h_i≤ε/2` at ε=δ/1000, and DUAL's `h_i≤.0005`,
  `η≤.001`.

Optional:
* O1. Give the explicit constant `inf_{z≥2.1}D(z−1)/D(z)≈.0106` in the (1−2δ) proof.
* O2. Spell out in "Launch primes" that P=1 makes the "P-primes exceed t" condition vacuous, and that m prime is
  automatically a unit mod t.

## 6. Triage

* NULL for STATUS, as proposed. This is a pointwise partial transfer with tiny drop factors and a vacuous onset.
* If it is mentioned in FRONTIER §7, merge it into DUAL §5's line as "start density `XL^{−ε}` at the cost of drop
  factors `1.28, L^{.02}/2`". It should not be a separate item.
* No CLAIMED proof, no refutation, no master-file error found.
