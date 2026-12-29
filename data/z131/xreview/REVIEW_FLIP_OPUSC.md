# REVIEW_FLIP_OPUSC — hostile cross-lab review of z131 FLIP (and its DENSE input)

Reviewer: Opus 5.5 (Claude), independent of the Astra author. Objects: `notes/z131/FLIP.md` at `c34429bf1`
(diff `a0563abc2..c34429bf1` is just this note, 216 lines; no scripts or data), and `notes/z131/DENSE.md` at `76f61b8d4`.
No changes to the work were made.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in FLIP §§1–5 or DENSE §§1–3 within the coverage stated
in §4 below. The fixes are about form, labels and compressed proof steps. **No CLAIMED proof of ES.** Triage **NULL**
(WAVES line only) is correct: the third step gives a lift of debt `≤4b/(A+1)` with `b | credit` at a level where that lift
is not shown to be minimal. It is not a third lock and does not iterate.

## 1. What FLIP proves, restated

Take the DENSE arrivals `b` (`X<b<2X`, `B|b`) carrying the strict drop `(1,H)→(H,b)` between unrestricted minima. Let
`V=⌈p/4b⌉`, `k=4bV−p<4b` and `x=bV`. Call b *good* if the F₂ matrix of signs `(r/l)` (columns: M-primes r of x, at
most 100w of them; rows: all distinct primes l of k) is still surjective after deleting any `≤10⁻⁶w` columns. Then:

* **(1)** The W-weighted number of bad b is `≪X/(BL^.13)`.
* **DENSE (1)** The W-weighted number of arrivals is `≥X/(BL^.10)`.

So the good arrivals carry W-mass `≥X/(2BL^.10)`, and there are `X^{1−o(1)}` of them. For each one, §1 constructs
lifts of both types with `b | credit` and `debt ≤ c/(c,V/g₂) ≤ k/(A+1) < 4b/(A+1)`. The comparison is made at the same
weight W over **all** b, not only arrivals, so there is no hidden correlation between arrivals and badness. This is the
right design, and it is sound.

## 2. Line-by-line findings

### §1, the construction (hand-checked in full and replayed)
* `k≡3 (4)` because p≡1 (4) in the Mordell classes. `0<k<4b`. `(k,x)=1` because `k=4x−p`, `0<k<p` and p is prime.
* g is a squarefree product of columns with `−Tg` a square at each prime of k, which surjectivity gives. Odd prime
  powers of k lift by Hensel. `g₂=g/g₁ | V` holds because the M-primes of b and V are disjoint (M-squares and double
  hits were deleted in §2.2).
* For the congruence, `T+4Gu² = T+4gb²c²/(g₁²a²) ≡ T+4gb²z²/g₁² ≡ 0 (mod k)` ✓. `c>0` because `(a,k)=1` (a|B|b) and
  `k≥3` ✓. `g₁a² | b` because the M-primes exceed A ✓. `x/G = d₀·V/g₂`, so `d=d₀(c,V/g₂)`,
  `credit = b g₂(c,V/g₂)` and `debt = c/(c,V/g₂)` ✓. `Gu² ≤ g·16b⁴ = p^{.2+o(1)}` ✓.
* `B=lcm(1..A)² = L^{.1+o(1)} ≤ L^.15` by PNT, so DENSE (1) applies. `H>4b` because `H≥8X>4b` ✓.
* **Replay** (`toy.py`, §4): 2,400 random `(p,b)` with p in the Mordell classes, `p∈[10⁹,10¹⁰]`, `A=4`, `B=144`. It
  covered 3,072 solvable `(b,T)` instances, both types. Every instance satisfied `G|x`, `k|T+4Gu²`, the `d`, credit and
  debt formulas, `b|credit`, `(A+1)·debt≤k` and `debt<b`. There were 0 failures.

### §2.1, the arc lemma (checked at sketch level)
* "V mod m" corresponds to `{p/(4Bmt)}` lying in an interval of length 1/m ✓.
* The exponent window holds: `log Y/log Z = 19 ± O(10⁻⁶)` for `j≤p^{10⁻⁹}`, `m≤p^{2σ}`, `B≤L` ✓.
* After 18 Weyl–vdC steps with `H=Z^{.01}`, the second derivative has size `YZ^{−20}∏hᵢ ∈ [Z^{−1.02},Z^{−.80}]`. It
  stays comparable on the interval because t varies by a factor at most 2 and φ⁽²⁰⁾ has constant sign ✓. The second
  derivative test gives a normalised `Z^{−.4}+Z^{−.49}` ✓.
* The final saving is `Z^{−.01/2¹⁸} ≈ p^{−1.9·10⁻⁹}`. Erdős–Turán with `K=p^{10⁻⁹}` then gives a per-pair error of
  `disc/m`, which comfortably meets the stated `p^{−10⁻¹⁰}` ✓.
* Summed over `≤Q²` residue pairs at modulus Q, the error is `Q·disc`, still power-small for `Q≤p^{2σ}` ✓.
* This is compressed but standard. See fix 7.

### §2.2, profiles (hand-checked)
* Local probabilities: `P(r|tV)=(2r−1)/r²`, `P(r|4BtV−p)=(r−1)/r²`, `P(r|F)=(1+(−p/r))/r` ✓. `r|x` together with
  `r|k` is impossible, and the other pairs are O(1/r²) ✓.
* The Bonferroni cut at even order about 10⁴w has tail `(6w)^d/d! ≈ L^{−6·10⁴} ≪ e^{−μ} ≥ L^{−6}` ✓.
* The moduli and term counts are `exp(O(wL^S)) = p^{o(1)}` ✓.
* (3) by Stirling: `L^{4S−∑h[...]}·L^{−4S}` ✓.
* `E[W²] ≤ ∏(1+6/r) = L^{6S}` ✓.
* The ">100w" tail is `(e/20)^{100w} = L^{−199.6}` ✓.

### §3, multiplicities (hand-checked)
* (6): `R^q` is at most the number of near q-tuples ✓. The column space for block i has dimension `≤d_i+1`, so
  `d_i+1` rows determine the block once the (finitely many) spaces are fixed ✓. The count is `∏R_i^{d_i+1}` ✓.
* Pivot logs lie in O_q(1) intervals by a nonsingular minor. The harmonic cost is `≪1/log r ≤ L^{−(i−1)h}` by the
  Chebyshev upper bound ✓. Nonpivots contribute `≤e^{∑max(μ_i,1)} = L^{2+o(1)}` ✓. Abel summation gives
  `∑d_i(e_i−h) ≤ qΔ` ✓.
* The Markov step at q=10⁶, `h≤.0005` leaves `L^{200−1500}` ✓.
* §3.2 packing: the number of blocks is `≤6/σ+1 ≤ C`, and τ is submultiplicative ✓. `P(d | tV) ≤ τ(d)/d` ✓.
* The Euler product gives `L^{2^{CQ+1}η+o(1)}`. This forces `η < 2^{−(10^{20}+1)}`: legitimate, but see fix 6.
* The Cauchy–Schwarz W-cost is `√(L⁶·L^{−10}) = L^{−2}` ✓.

### §4, the rank test (hand-checked, plus a replay of the flip)
* Failure after a permitted deletion means some nonzero row-parity `d|k` (squarefree, `d>1`) has `(r/d)=1` on all
  retained columns ✓.
* The flip `(r/k) = (−k/r) = (p/r) = (r/p)` uses `k≡3 (4)`, `k≡−p (r)` and `p≡1 (4)` ✓. **Replay** (`flip.py`): 3,002
  pairs `(r|x, k)` gave 0 mismatches.
* `f=min(d,k/d) ≤ √k`. The two tests in (7) are exhaustive, including `k/d` square or 1 (the test then becomes χ=1,
  and χ is still nonprincipal) ✓.
* §4.1: `P(f|k) = φ(f)/f² ≤ 1/f` ✓. Both signs have mass hw by GRH for `(·/f)` or `(·/f)χ`, which are nonprincipal with
  modulus `≤p²` ✓. The off-M Euler product is `≈20e^γ w·σL^η = L^{η+o(1)}` ✓. The convolution `s_i→2hw` ✓. Exponent
  algebra: `−∑h[D₁(a)+D₂(j)] = −E` ✓.
* §4.2: with f a unit mod r and f mod 4 fixed, `(r/f) = ±(f/r)`, so each sign gets `(r−1)/2` units and mass hw/2 ✓.
  The k-mass is `2hw` and the no-hit mass is `3S` ✓. There are O(L) dyads, and the `L = L^{S+η}` bookkeeping is right ✓.
* The residue-count errors are `Q(Y+X/Y)/X + Q²/X ≤ p^{−σ+o(1)}` relative ✓.
* Converting the bound to b uses only the multiplicity at retained b, and the x-profile depends on k alone. There is no
  change of measure ✓.
* `R = Δ_x − ∑h(a_iℓ−1) ≥ 0` ✓, and the identity `D₁(a) = D₂(a)+aℓ−1` ✓.
* The slack ε₀ is legitimate only because both signs have equal masses, which holds in both 4.1 and 4.2. The real
  slack is `L^{2·10⁻⁵}`.

### §5, the convex optimisation (replayed with mpmath, 30 digits)
* The weighted geometric mean `min(U,V) ≤ U^{.7}V^{.3}` reproduces (10) exactly ✓.
* Block minima: `2(1−2^{−.3})+1−2^{.3} = 0.1443508`; after the cutoff, `2(1−2^{−.6})+1−2^{.3}−.3 = 0.1493477` ✓. A brute
  force over a grid agrees.
* `φ(t) = H(t)−.7D₁(t)` is strictly concave (`φ'' = .3/t − 1/(t−.6) < 0`). Its argmax is `t*=1.79106` and
  `max φ = 0.9651411 < .966` ✓. The stated derivative signs at 1.79 and 1.8 and `φ(1.79) = .965141` agree.
* So `Δ_F ≤ .7∑hD₁(t_i)` for every cutoff ✓, and (10) ≥ `.1443S`.
* At η=.001 the loss is .00323, leaving a saving of `.14098 > .13` ✓. The margin is thin (about .011) but real.

### DENSE at `76f61b8d4` (main deductions inspected)
* §2 Minima integrality: `4x₁m = 4H(p+Hb²)`, so `x₁ = HI` with `(I,b) | p`, giving credit H and debt b. Also
  `(H,x₀)=1` from (2) ✓.
* Root interval: under the q-average the CRT cosine product is independent, with `E cos² = ½ − 1/(2(r−1))` ✓. The
  mean discrepancy is `L^{−1}+wL^{−.208}`. Markov then leaves `o(1)` bad q ✓.
* The window `1/(64B) ≥ L^{−.15}/64 ≫ L^{−.17}` ✓.
* The pooling multiplicity, at most `O(1)` values of q per b times W(b), is correct and correctly oriented ✓.
* The entropy exponent is `−1 + S·.6(1−log .6) = −η−S·D(.6)`, with `D(.6) = .0935046`. At η=.005 this gives
  `−.0980 ≥ −.10` ✓.
* The equidistribution of split q mod P (relative error `φ(P)p^{−.025+o(1)}`, with `φ(P) = p^{o(1)}`) is ✓.
* The W definitions and parameters of DENSE and FLIP agree: same M, h, N, profile count and B range ✓.
* **Inherited and not re-checked:** the BIT §2 old-lock interface beyond the density bookkeeping, and the CHARGE §3 lock
  inequality (2).

### Signs, quantifiers and repeated prime controls
* Sign conventions are consistent throughout: Jacobi symbols with odd positive denominators (k, d, f | k are odd and
  positive), `χ=(·/p)`, `T∈{1,p}`.
* The order of constants is acyclic: σ, then ε₀, then η (both §3.2 and DENSE), then N (`h≤.0005`), then p large
  depending on (η,N).
* Repeated-prime controls are all present:
  * M-squares and double hits are deleted (§2.2).
  * The divisor count of the non-M part is handled in §3.2.
  * Prime powers in k are handled by Hensel, and rows are distinct primes.
  * τ is submultiplicative across packed blocks.
  * DENSE's repeated primes inside a profiled P cost `o(1)`.
* The F1 screen is substantive. At a unit square every column has `(r/k)=1`, rank fails, and `(−T/k) = −1` blocks both
  types. FLIP thus fails exactly where it must.

## 3. Required fixes, by location
1. **§0 Result:** "10⁻⁶ log₂p columns" can be read as log base 2 of p, which would be false, since there are at most
   100w columns. Write `10⁻⁶ log log p`.
2. **§0 Label:**
   * DENSE is itself "Review: none". State "rel. DENSE (unreviewed at `76f61b8d4`; this review inspected it, §2)".
     Until then FLIP's PROVED is only as strong as DENSE's.
   * Also list Chebyshev's upper bound for primes in short log-intervals, Jacobi reciprocity, Cauchy–Schwarz and Markov
     among the inputs.
3. **Title / §0:** "two strict whole-debt transfers" suggests that the second one is between minima. Add "the second to
   an exhibited, not necessarily minimal, lift".
4. **Notation:**
   * R means three things: the window count in §3.1, the tail maximum in (9), and CHARGE's R. Rename the one in (9).
   * Q (§3.2) clashes with DENSE's Q.
   * The §4.2 cofactor g is already flagged; prefer a new letter.
5. **§5, first sentence:** "it is an upper bound since the smaller bound is one" is garbled. Replace it with
   `min(U,V) ≤ U^{.7}V^{.3}`.
6. **§2.2 / §3.2, the deletions:**
   * State the conversion once: an exceptional set of normalised measure ε costs W-mass `≤ L^{3+o(1)}√ε`, so FLIP needs
     `ε ≤ L^{−8}`.
   * Make explicit that §3.2 forces `η < 2^{−(CQ+1)}`, with `C = 10^{15}` and `Q = 10⁵` (fixed but astronomically small;
     harmless for "sufficiently small η", but it should be visible).
7. **§2.1:** name the tools (iterated Weyl–van der Corput inequality and the second derivative test), and give the
   resulting discrepancy `p^{−10⁻⁹+o(1)}` and the per-pair error `disc/m`. At present the reader must reconstruct the
   1/2¹⁸ bookkeeping.
8. **§3.1 "Uniform variant for DENSE":** FLIP does not use it. Move it to DENSE or mark it as an unused remark.
9. **§4.2:** add one line saying that reciprocity is applied with f odd and positive and f mod 4 fixed, so that
   `(r/f) = ε(f₀,r)(f/r)`.
10. **Review line:** update it to cite this file.

## 4. Coverage and what was not checked
* **Hand-checked:**
  * every algebraic deduction of FLIP §1, §4 (the dichotomy), the exponent algebra in (3), (8) and (9), and §5;
  * the combinatorics of §3.1 (rank and pivot, Abel summation) and §3.2 (packing);
  * the integrality, Fourier, pooling and entropy steps of DENSE §§1–3.
* **Replayed** (one process each, under 90 s, `ulimit -v 2GB`, scratch `/tmp/flipxr.QVawfu`):
  * `consts.py` (mpmath): every decimal constant in §5, `D(.6)`, the DENSE exponent, the binomial slack and the final
    margin;
  * `toy.py` (sympy): the §1 construction, 3,072/3,072 ✓;
  * `flip.py`: the reciprocity flip, 3,002/3,002 ✓.
* **Not checked, or checked only at sketch level:**
  * the full vdC exponent bookkeeping in §2.1;
  * the GRH prime-character inputs (assumed);
  * a written-out error accounting of the CRT/Bonferroni transfer in §4.2 (scaling checked only);
  * the uniformity of every `o(1)`;
  * the BIT §2 and CHARGE §3 interfaces used by DENSE (previously reviewed in z129, not re-reviewed here).
* The toy replays test identities, not asymptotics, since `w = log log p ≈ 3`.
* No priority search was done.

## 5. Triage
NULL for STATUS, with a WAVES line only; I agree with the note. No FRONTIER barrier. An optional FRONTIER §7 remark: the
next step needs a lock at small levels, or control of `(c,V/g₂)`, as stated in the Limit paragraph. This is not ES and
not a decrease of the minimum over levels in any sense that iterates.
