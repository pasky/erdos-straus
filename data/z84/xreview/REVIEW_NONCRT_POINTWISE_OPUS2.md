# Independent hostile audit (Claude Opus, second independent) — `notes/z84/NONCRT_POINTWISE.md` @ 917d59f80

Reviewer: Claude Opus (side agent `z84-noncrt-audit`), 2026-12-05.
Object: `git show 917d59f80:notes/z84/NONCRT_POINTWISE.md` (356 lines; line numbers below refer to that file),
`scripts/z84_noncrt_pointwise_{panel,high,checks,cells,spike,r2}.py` and `data/z84/noncrt_pointwise/*` at the same commit.
Sources consulted: `notes/z80/R_BELOW_619.md` §§3, 4, 4.1, 5.1–5.6 (at 917d59f80), `notes/z83/BEYOND34_MOMENTS.md` §11,
`data/z84/noncrt_pointwise/pascadi_v1_excerpt.txt`, the Elsholtz–Tao arXiv:1107.1010 abstract.
**Independence:** the verdict and all findings in §§0–8 were written *before* opening
`REVIEW_NONCRT_POINTWISE_R1_OPUS.md` / `REVIEW_NONCRT_POINTWISE_R2_OPUS.md`. A clearly separated post-verdict note is in §9.

## 0. Verdict

**ACCEPT-WITH-FIXES.** No mathematical error found in Theorems W, F, U, T, T′, T₂, Proposition Q, or the coefficient
arithmetic. I rederived the load-bearing steps (§§1–4 below) and they check. The fixes are about labels, dependency
wording and pointers (§6). None changes a number or a scope. The record label stays **PROVED relative to the
internal, unrefereed z80 inputs**. That is a correct scoping, but the export wording should name all of those inputs
(finding M1).

ES in ℕ remains open. None of this is a claim of ES for any family of primes beyond the stated almost-all coefficients.

## 1. Theorem W (§§3–4, lines 125–216)

Each item below was rederived by hand, not just read.

* **Charts (table, line 145).** O: `N+a=b(4aC−1)` ⇒ `N≡−a mod q`. D: `(4Ca−1)(4Cb−1)=4CN+1`, so `N≡−(free outer) mod
  4C·(free outer)−1`. The table's `(D,S,B)=(4a,−1,−1)` gives `r=(−1−q)/(4a)=−b` ✓. P: `N+a+b=4abC`, and `C≡i (2)` ⇔
  `N≡−a−b+4iab mod 8ab` ✓. `(D,S,B)=(8a,−8a²,−1+4ia)` reproduces `r` ✓. O and D use the same z80 atom family
  `(4ad−1,−a)` on different rectangles, and P is z80's pair chart with the §5.2 parity lift. So the z80 §4.1 Haar
  lemma applies verbatim, because it has no size-ordering hypothesis. The parity predicate is always on the middle
  letter C ("C-parity" = z80/STATUS "d-parity") ✓.
* **CRT phase (4) (line 151).** `N=r+qj`. Compatibility gives `j≡J·m̄ (n)` with `J=(r′−r)/g`, and `t|N` gives
  `j≡−r q̄ (t)`. Then `qj/(tl)=j/(tn)≡J·overline(tm)/n − r·overline(qn)/t` ✓. Independently machine-checked:
  1696 random O/D/P cells, CRT solution vs formula, exact (`/tmp/noncrt_audit/indep_check.py`, not committed).
* **Completion lemma, gcd identities (lines 155–170).** `D r=S+Bgm` gives `(r′−r)/g=(K−Bm)/D` with
  `K=(Dr′−S)/g`, and non-integral K gives no compatible m ✓. `B` is a unit mod D on D and P ✓. On `n₀`, the identity
  `DJ=K−Bm` gives phase `kK·overline(tDh)·m̄` + const ✓. Machine-checked on 1689 cells.
  Also `D′K=Δ/g+DB′n`, hence `(kK,n₀) | (kΔ/g,n₀)` on O and D (D′ is a unit mod n there) ✓, and `Δ≠0` for `a≠a′` ✓.
  Nonunit steps `c=(v,b₀)`: the class detection by c additive characters gives a mean of c Kloosterman sums
  `S(c₀,w+hb₀/c;b₀)`. Each is `≤τ(b₀)(c₀,b₀)^{1/2}√b₀` by Estermann ✓. The number of index periods is
  `≈Y(n₀,d)/(dn)≤Y/n=X^{O(w)}` ✓ (used silently, see M4). Splitting into h classes at modulus `n/h` gives
  `√(Yh)` ✓. Result: (6).
* **P-chart factor sum (7) (line 178).** `b′=b₀j`, `n=s₀j` ✓. `(s₀)_g` and `j_g` are coprime because `(a′,b′)=1`
  and 2 is a D-prime ✓. If `e|(K,(s₀)_g)` then `e|a−a′−b₀j` via `gK=8a(r′+a)` and `e|a′` ✓. If `(b₀,e)>1` the class
  is empty, otherwise there is one unit class. Either way "≤ one unit class" holds without inverting g ✓.
  `(kK,j_g)|(kΔ/g,j_g)` because D′ is a unit mod `j_g` ✓. The endpoint `√Y·√(ev)≤Y` holds since `ev≤Y` ✓.
  Also `∑_{k≤U}(k,S)^{1/2}≤Uτ(S)` ✓, and `∑_{a′}√((8a′,D^∞))≪A X^{o(1)}` ✓.
  Degenerate case `K=0` (`r′+a=0`): (6)–(7) stay valid. It forces `j_g|Δ/g` and is paid by the endpoint term (see M5).
* **Exponents (8).** Per `(a,a′,g,t)`, after the k-envelope (≪1 for every H, including H<1): `F^{3/2}/A+F`.
  Summing over a and a′ gives `x+3y/2` and `2x+y` ✓. Same-letter pairs cost `X^{2y−x}`, and `2y−x<1` ⇔ `x>2s` ✓.
  The n-count in its class mod `4a′` (resp. `s₀≥8a′/g`) is what supplies `1/A`. This is the real source of the gain
  over z80's arbitrary-coefficient BC step. The Weil saving `√Y` vs the trivial `Y/A` needs `x<y/2`, which holds.
* **Area and coefficient.** In `(x,s)`: tile `s>0, 2s<x<1/4−3s/2`, apex `(1/7,1/14)`, area `(1/4)(1/14)/2=1/112` ✓.
  The whole central triangle per ordering has area 1/48, and 6·2/48=1/4 ✓, so the uncovered remainder is
  `1/4−3/28=1/7` ✓. Normalization: per parity `(12/π²)/8·area·L²`, against `M₀=3L²/(2π²)`, gives 2·area for both
  parities ✓. Therefore `3/4+6·2/112=6/7`, and the per-parity value `3/8+3/56=3/7` ✓. The corner `3/8` per parity is
  z80 §5.2 at v=2, `(9/(16π²))/(3/(2π²))`.
* **BC dependency can be dropped.** I checked that every z80 §5.5 BC tile (O: `34x+66s<1`; P: `156x−78s<1`;
  D: `78x+66s<1`) lies inside the W union in the corresponding largest-omitted chart. For example, O-tile points with
  `s>x/2` become W/P points with `5x/2−3s/2<1/4` ✓. So replacing BC by Weil–Estermann loses no area ✓.
* **z80 inputs actually used:** §3 enveloping-sieve upper transfer. §4.1 Haar lemma, which gives the v=2 unweighted
  variance for both trial families and the pair chart, off the tie. §5.2 parity lift. §5.3 smooth sieve majorant with
  modulus beyond X (still O(L) prime factors). §§4/4.1/5.2 corner theorem at 3/4 with parity halves.
  §5.1 BT strip estimate for the boundary strips and upper means. All of these are internal, Opus-reviewed and
  unrefereed. The §0 label says so; the STATUS delta names only part of them (M1).
* **Two-sided budget (line 200).** The integrand width is `(3b−1)/2` on `[1/3,3/7]` and `1−2b` on `[3/7,1/2]` ✓.
  `24∫width/b = 24 log(7√7/18) = 0.683843` (quadrature agrees to 10⁻¹²), giving a total of 1.5410 ✓.
  This is superseded by U (M7).

## 2. Theorem F (§6, lines 239–275)

* **Strip (9).** At all four vertices: `x<y−x<1−y<1/2`, `2y−x≤.82`, `max(2x+y)=.97336<.981`, `y≤.52003` ✓.
  It is disjoint from W for this ordering (`x+3y/2>1`), from the corners (all letters below 1/2), and between the
  two C-largest orientations ✓.
* **Constant.** `4·.01·(2/3)·(1/25000)=1/937500` exactly. Marked fraction `∑_{X^.14≤r≤X^.15}1/r→log(15/14)`, at most
  one mark since `2·.14>.23` ✓. Increment `7.3592396·10⁻⁸` ✓. Parity: P-chart parity atoms, so `C₂/2` each ✓.
* **Marked Haar variance.** Conditional weight `φ((q,q₁))1_{R≡R₁}/φ(q)`, which equals the sum over primitive
  characters of conductor `d|(q,q₁)` ✓. Eligible targets are units, because `(a,b)=1` with opposite parity.
  Large `d>T`: the Möbius bound `|∑_{χ prim}χ(x)|≤∑_{h|d}φ(h)1_{x≡1(h)}` reduces exactly to z80's `B(j,h)` with
  `h|q₁`, `Pr(i|n≡x_j (h))=φ(h)/φ(f_i)` ✓, and the mark only deletes terms ✓.
  Small d: unit dilation by odd z mod `P=8dej`. `R(za,zb)=zR+4iab·z(z−1)≡zR mod 8ab`, since `z−1` is even ✓.
  All tests (`d|8ab`, `e|8ab`, `j|(a,b)`, `a+b` odd) are dilation-invariant, so the complete mean of a nonprincipal χ
  vanishes ✓. Completion error `T^{14}X^{-.069}` gives power saving for `η<.001` ✓. The principal term is exactly
  `μ²−∑φ(q)^{-2}`, so no completion is needed there ✓.
* **Bad-set cutoffs under (7).** `g>X^κ` saves κ/2. Any of the three factors `>X^{κ/3}` saves κ/6.
  `P₂(n)≤16P₂(a′)P₂(j)` holds because the squarefull part of a divisor divides the squarefull part, with the 2-adic
  fudge ✓. The count `#{j≤U: P₂(j)>V}≪UV^{-1/2}` saves `λ/4−κ/2`. All exceed `ξ=4·10⁻⁵`
  (2·10⁻⁴, 6.7·10⁻⁵, 8·10⁻⁴) ✓. The endpoint terms stay at exponent `2x+y<.981` ✓.
* **Survival of the mark.** If `r|g` then `g>X^κ`. If `r|a` then `r|g`. If `r²|n` then `P₂>X^λ`. If `r|kK` then
  `(kK,n₀)>X^κ`. So r survives exactly once in the squarefree modulus `rv₀` ✓. Also `v₀≥FX^{−2κ−λ}/r`, so
  `U/v₀≪rX^{2κ+λ}/A≪1` needs `ν<x−2κ−λ`, and `.15<.2152` ✓.
* **q-van der Corput and (10).** Shifting the index by `rj` leaves the r-factor (and its unit filter) invariant, so it
  cancels in `f(i+rj₁)f̄(i+rj₂)` ✓. The diagonal gives `U²/J=Ur`. At `s|v₀, s∤j`, the phase is
  `c(1/m−1/(m+δ))` with `δ=d′rj≢0`: two distinct finite simple poles with residues `±c≠0`.
  **Artin–Schreier is excluded:** `g^s−g+(linear)` has every finite pole of order divisible by s, while these poles
  are simple; a linear twist only adds a pole at ∞ ✓. s is odd because 2 divides the step. The rational Weil bound
  is `O(√s)`, and `s|j` costs s ✓. Result: `|S|≪X^{κ+λ}[√(Ur)+√U(F/r)^{1/4}]` ✓.
  Savings against `√F`: `(x−ν)/2≥.035` and `(2x+ν−y)/4≥.01475`, both above `κ+λ+ξ=.00444` ✓.
  Summing the trivial `O(F/A)` n's and `A²` letters gives total exponent `≤1+ξ−.0103<1` ✓.
* **Verdict on F:** correct. The gain is tiny (≈7.4·10⁻⁸) and honestly labelled as such.

## 3. Theorem U (§8, lines 300–329)

* **Local densities.** `g_H(r)=(r−1)/r²` at `r∤2H` (hyperbola) and `1/r` at `r|2H` (line), for both polynomials ✓.
  Machine-checked for r ≤ 13 and several H, together with the complete-sum Weil size `≤2√r` at good primes
  (`indep_check.py`).
* **(13).** Good primes give Kloosterman sums. Bad primes give the trivial r: the line `b≡0` with `j≠0, k=0` gives
  exactly r, which is the reason for the `(d,2H)` factor. With one zero frequency at good primes you get Ramanujan
  sums `≤(k,r)` ✓. The Poisson prefactor `BC/d²` against dual lengths `d/B, d/C` gives `√d√(d,2H)` and
  `(B+C)(d,2H)/d` ✓. Summing over `d≤D` gives `X^{o(1)}(D^{3/2}+B+C)`, so the level is `D^{3/2}<X^{1−x}`, i.e.
  `θ<(2/3)(1−x)` ✓.
* **Sieve constant.** At good primes `(1−1/r)/(1−g)` is the inverse of `1+1/(r(r−1))` ✓. The Euler-factor
  coefficients after removing ζ(1+s) are `O(r^{-2})` at good primes (in fact `−1/(r(r²−r+1))`) and at bad primes
  (`1/(r(r−1))`), so `G_H=log z/𝔖(H)+O(1)` holds uniformly in H ✓. The mean of 𝔖 is `∏_{r odd}(1+1/r²)=12/π²=K₂` ✓,
  which matches z80's Haar density. The upper factor is `log X/log z=2/θ=3/(1−x)` ✓.
* **Residual geometry.** u runs from `(1−x)/2` up to `min(1−2x,(1+2x)/3)`. The latter is ≤1/2 automatically.
  Widths are `(7x−1)/6` and `(1−3x)/2` ✓, and the leftover mass is exactly 1/7 ✓.
  `36∫width/(1−x)=36 log(64/63)=0.566941`, total `1.4240837<1.425` ✓.
* **Label omission (M2):** the boundary strips are removed "by z80's BT strip estimate" (§5.1). That should appear in
  the U label.

## 4. Proposition Q and the Pascadi/KSWX comparisons (§7)

* **Q.** The exceptional C′ (shared divisor ≥`U^{1/2}` with `4a` or `|a−a′|`) number `U^{1/2+o(1)}`, each costing
  `U^{1+o(1)}`. The Dirichlet lift multiplies (11) by u and gives `(vC−u)b=u(a−a′)+q′j` with `O(U^{1/2})` values of j.
  The degenerate cases `v=0` and `vC=u` are correctly routed to the exceptional set (`(q′,|a−a′|)≥q′/u`) ✓.
  Total `U^{7/2}=X^{7/6}` ✓. It is correctly scoped as a recombined-mode budget above X, not an area gain.
* **Pascadi.** The quoted Thms 1.1 and 1.2, Cor. 4.8 and Cor. 4.10 agree with the archived excerpt (11/12,
  `|a|≪N^{4/3}`, `A^{1/6}` for `A≪N^{1/14}`). The test exponent `AF^{23/12}H^{-1/3}` and its ratio
  `F^{5/12}H^{-1/3}` to `AF^{3/2}` are reproduced, and `H=F^{1/2}` lies outside `A≪N^{1/14}` ✓.
  This is an Assessment and is labelled as such.
* **KSWX** (Thm 2.4 (2.2a)): **not verified against the source by me.** No archived copy is at the commit. It is
  presented as a subcase and Assessment, and no record depends on it.

## 5. Theorems T, T′, T₂, S, M; spike; F1–F4; label scope

* **T (lines 43–65).** Reciprocity gives `χ_t(d)=(−4C/d)=(p̄/d)=(p/d)=(d/p)=−1`, using `p≡1 (4)` and Jacobi for
  odd composite d ✓. Shiu applies with `q=4p≤y^{.95}`, `y≈pV/d≥p^{1.11}` ✓. `(g+1,4p)≤4` ✓.
  With `max≤L^{2log2+2δ}` and `≫L²` dyad pairs, the exponent is `2−2log2` ✓.
  The signed gap `B≤p^{1/3−.43+o(1)}` ✓.
* **T₂.** `2−4I(z)−2z log2` is maximized at `z=1/√2`, value `2√2−2=.82843` ✓. Two samples times two colours, each
  colour with cost `L^{-I(z)}`, is correct.
* **T′.** The O-rectangle `.085<x<.095`, `.435<log C/L<.442` satisfies (3) with slack: `x+3y/2≤.9005`,
  `s<.037<x/2` ✓. The weight factors are `4Cp+1=fg`, `p+a=bf`, `p+b=ag` ✓.
* **S, M.** Word identities `4Cp+1=fw`, `p+1=Qv` ✓. The odd-subset sum is
  `((1+2^{-s})^k−(1−2^{-s})^k)/2` ✓. M's exponent is `(3/2)^6−1−6log2=6.23174>6`, and `.0386` per norm ✓.
  I checked the reductions and exponents, not every constant in the Thorner–Zaman application.
* **§2.2.** The FHRSS endpoint deduction is correct: `p+2=3f`, and all prime factors of f are `≡1,3 (8)`, while
  `8C−1≡7`. `a+b` odd forces an even endpoint ✓. The GRH explicit-formula range `b>4` is correct ✓.
* **Spike.** I read the N+1 certificate logic: one quadratic, `F>√N+1`, and the norm-unit test covers the split,
  inert and ramified cases. So `ℓ≥F−1>√N` ✓. `U=72` matches `Mw<(e^{1/2}/2)(1+log√p)<1+log√p` ✓.
  `18433/128>2·72` ✓. On T's weight the contribution is `≤27110/2^{28}` (`Q|p+1` in both orientations) ✓.
* **F1–F4 (table, lines 20–25).** F1: `tm²+1≡0` ⇒ `−t≡m̄²` ⇒ `P_C(χ_t)=1` ⇒ `Mw=0` ✓. W, F and U are almost-all
  statements with exceptional sets, and T₂ is a main-term (shadow) bound that does not assert `R₃>0`. So no
  statement forces a word on any F2/F3/F4 row ✓. "C-parity" (body) and "d-parity" (STATUS delta) name the same
  letter; the delta glosses this ✓. **GRH scope:** only §2.2's short-panel lower bound. W, F, U and T₂ are
  unconditional ✓. **Weil–Estermann vs BC:** W and F use only classical complete-sum bounds (Estermann, Weil for
  rational functions). BC is not needed (§1, last bullets) ✓.

## 6. Findings (all minor; requested fixes)

| # | where | finding | fix |
|---|---|---|---|
| M1 | line 5 (STATUS delta) | The dependency list "z80 §4.1 Step 1 and §3/§5.3" omits the z80 corner theorem (§4/§4.1 Haar lemma; §5.2 parity halves) used by the §4 Corollary (line 194), and the §5.1 BT strip estimate used by U (line 318). The §0 Label (line 1) does name the "corner transfer". | Read "PROVED rel. z80 §§3, 4–4.1 (Haar lemma incl. Step 1), 5.1 (BT strips), 5.2–5.3; Weil–Estermann, rational-function Weil, Mertens; Selberg upper sieve for the mean". |
| M2 | line 302 (U label) | "rel. the §4 transfer, Selberg upper sieve and Weil–Estermann" omits z80 §5.1 BT for the boundary strips (line 318, "remove omitted boundary strips by z80's BT strip estimate"). | Add "and z80 §5.1 Brun–Titchmarsh strips". |
| M3 | lines 1, 119, 351 | `notes/z84/LIT_SCOUT.md` §2 and `data/z84/lit_scout/src/drew_grh.md` **do not exist in the tree at 917d59f80**. They exist on the merged z84 trunk (`04a4aec8d`). | The orchestrator must merge after LIT_SCOUT, or the pointers dangle. No math impact, because §2.2 stays CONDITIONAL. |
| M4 | lines 160–166 | "The number of successive index periods … is O(1+X^{O(w)})" silently uses `(n₀,d)≤d` for nonunit steps on O (step `8a`, which may share primes with n). | One sentence: "#periods ≍ Y(n₀,d)/(dn) ≤ Y/n". |
| M5 | lines 172–184 | The degenerate P-chart case `K=0` (`r′+a=0`) is covered by (6)–(7), but this is not said. | One sentence: then `j_g|Δ/g`, paid by the endpoint term. In §6 it falls into the bad case `h(kK,n₀)>X^κ`. |
| M6 | line 271 ff. | The second saving `(2·.22+.14−.521)/4` uses `y≤.521` without saying so. The actual maximum is `.52003`. | State `y≤.521` on (9). |
| M7 | line 200 | The "Two-sided budget" mean `≈1.54` is superseded by Theorem U (1.4241). Exporting both would show two upper means. | Tag line 200 "superseded by §8 (U)". Export only (12). |

No finding requires a change of coefficient, scope or label class. The triage RECORD is appropriate. It is the
internal almost-all coefficient record, previously `C=238447111/317627388≈.7507` (z80) and now `C₂≈.857143`.

## 7. Replay (pinned commit, `/tmp/noncrt_audit/`, `ulimit -v 6000000`)

Files were extracted with `git show 917d59f80:…`, including the `data/z58/screens/star_prime_zeros.txt` input:

| script | wall | result |
|---|---|---|
| r2 | <1 s | byte-identical to `r2.txt` |
| checks | 1 s | byte-identical to `checks.txt` |
| cells | <1 s | byte-identical to `cells.txt` |
| panel (GNU `factor`) | 4 s | byte-identical to `panel.txt` |
| high | 46 s | byte-identical to `high.txt` |
| spike (default verify mode) | 12 s | exit 0; prints the stored trailer `levels=13555 ordered_Rw_at_least=18433/128 BM_at_most=72 p_bits=202`; every p and w ring-certified |

Total is about 65 s, within the 15-minute cap. There was also an auditor-written check (`/tmp/noncrt_audit/indep_check.py`,
not committed): (4) on 1696 and (5) on 1689 random O/D/P cells by CRT, plus U's local densities and Weil sizes. All pass.
Independent numerics: `1/937500`, `7.3592396·10⁻⁸`, `36log(64/63)=0.5669409` (quadrature agrees to 10⁻¹³),
`24log(7√7/18)=0.6838432`, leftover mass `1/7`, `2√2−2`, `6.23174`.

## 8. Priority / literature

Elsholtz–Tao (arXiv:1107.1010) give mean-value bounds `N log²N ≪ ∑f(p) ≪ N log²N loglogN` and density-close-to-1
*upper* bounds. They give no almost-all lower coefficient for this (★) count. Two quick web searches found nothing
closer. The improvement is over the internal z80/z83 records only, and the note says exactly that (line 216). No
external priority claim is made, and none should be.

**Final verdict: ACCEPT-WITH-FIXES** (M1–M7, all editorial/label/pointer). W (6/7), F (`C₂=6/7+log(15/14)/937500`,
`C₂/2` per C-parity), U (`6/7+36log(64/63)<1.425`), Q (`X^{7/6+o(1)}`) and T₂ (`2√2−2−ε`) are mathematically
verified at the stated scopes, relative to the internal unrefereed z80 inputs.

## 9. Post-verdict note (written after §§0–8 were complete; verdict unchanged)

After committing §§0–8 (commit `5ab7abf7f`), I read R1 and R2 (both Claude Opus, archived at 917d59f80). Both
approve with minor fixes, and so does this audit. There is no substantive disagreement: all three audits independently
rederive (4), the gcd identities, the 1/112 area, the 6/7 total, the marked dilation, the (10) margins and the U constant.

Overlap with R1/R2:
* M1 coincides with R1 fix 1 and R2 fix 7, which ask that the delta and labels name the z80 inputs. At 917d59f80
  the delta still names only §4.1 Step 1 and §3/§5.3, so M1 remains open.
* The R2 items already fixed at 917d59f80 check out:
  - §2.2 is back to CONDITIONAL;
  - line 289 now says "already matches 4/3";
  - Q is scoped to chart O;
  - the Pascadi excerpt is archived;
  - the delta shows ≈7.4·10⁻⁸.

New in this audit (not raised by R1/R2):
* M2: the U label omits z80 §5.1 BT.
* M3: the LIT_SCOUT/drew_grh pointers are absent from the pinned tree. R1 and R2 noted only that the lit_scout diff
  "deletions" were spurious.
* M4: the index-period count for nonunit steps is used without justification.
* M5: the `K=0` case on P is not mentioned.
* M6: `y≤.521` is used without being stated.
* M7: the superseded 1.54 mean should be tagged.

R2's remark that the U factor `2/θ` holds pointwise in H (exact Haar density `𝔖(H)/(4H)`) is consistent with my §3
and only strengthens it. **Verdict unchanged: ACCEPT-WITH-FIXES.**
