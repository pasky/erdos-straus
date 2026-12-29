# Hostile cross-lab review E (Claude Opus) of `notes/z131/WILD.md` at `f6c790e39`

Reviewer: Claude Opus (side agent z131-rwilde), independent of the A–D reviews. Author: GPT Astra.
Object: `git show f6c790e39:notes/z131/WILD.md`; diff `41333c8d9..f6c790e39` touches only that note (adds §5, splits the §0
label, extends the STATUS delta). There are no lane scripts or data in the diff.
Focus as commissioned: §5 (34.4/π²) in both regimes, i.e. arbitrary q relative to Dirichlet GRH and unconditional
`q≥(log p)^19`; compatibility of technical inputs; proof boundaries. §§1–4 (36/π², unconditional) checked as far as §5
relies on them, which is most of them.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error. The fixes are editorial and scoping only (F1–F6 below).
No ES claim, no CLAIMED proof, no major flaw. Triage RECORD (repository q-coefficient only) is correct.

## 1. Coverage

* **Checked line by line:** §0; §1, (1) and (2) with the Cauchy bookkeeping; §2, small k, the Poisson identity (7), the
  zero mode and cell sums, the axes, the application of (1) and all three exponents of (8); §3, slope uniqueness, signs,
  supply sizes and band disjointness; §4, the join, the signs and bounded multiplicity; §5, every numerical constant, both
  separation tests, the interface with z128 §§2–5, the order of choices and the final accounting.
* **Interface-checked only, not re-audited:**
  * the small-k per-k lattice/area argument of GLUE §9.1 and z128 §1;
  * the GLUE §10 lower linear sieve;
  * the GLUE §9.3 mixed-prefix transfer and the harmonic second moment;
  * the z86 WILD §2 / Z68_SIGN join;
  * the z128 §2 concentration lemma (internally §2.1–2.3), and the z128 §3 GRH form;
  * ABH and Barkan–Hickerson;
  * the Lean GRH status in z84 LIT_SCOUT §2.

  For each of these I checked only that the hypotheses quoted in z131 match the hypotheses those sources state at this
  pin.
* **Not done:**
  * no asymptotic numerical verification (the power savings in §5 are about `Q^−.00012`, untestable);
  * no priority or literature check of (1), which resembles known bilinear Kloosterman estimates for factorable moduli;
  * no Lean.

## 2. Replays

All replays ran in `mktemp -d` scratch (`/tmp/z131wildE.*`) under `uv`, `ulimit -v ≤3 GB`, one process, each under 90 s.
The scripts are not committed, because this review may write only this file. Every replay below was exact or exhaustive
over the stated samples.

| # | what | result |
|---|---|---|
| R1 | exponents of (8) at δ=.004, τ=δ/100 | −.00188 (bound −δ/2+3τ ✓), −.50287 (≤−.49 ✓), −.00093 (bound −δ/4+2τ ✓) |
| R2 | §5 constants | Q=q^.946; δ=.0005/.946=.000529; .946·δ/100=.000005; log_q Y≤2.4199; .955·2.4199=2.3110045<2.3115; Y/U≤q^.1084; needed S≥q^.10845, given .1085 ✓; √S=q^.05425<q^.0543 ✓; ξ_max(10)=.00423 ✓; z∈(q^.972998,q^.983002) ✓; zD≤q^1.503 ✓; w scale q^.808 ✓; 1/19=.05263<.0543 ✓ (1/18 fails, so 19 is the least integer exponent); coefficient 6·5.7314=34.3884 ✓ |
| R3 | optimum of the §5 architecture (constraints v≥(5/7)(1+x), x≥.955(r+v), r≥v−x) | total exponent 5.72793 → 34.368/π², so the note's 34.3884 is essentially optimal for this architecture and rounding to 34.4 is sound |
| R4 | CRT factorisation `K_X(Az,j)=K_R(A M̄² z,j)K_M(A R̄² z,j)` | 160 random cases, X∈{35,33,91,210}, 0 mismatches |
| R5 | local correlation in (2): `Σ_t e_r(c(j/t−j′/(t+v)))`, r∤j−j′ | 28,849 cases, primes r<62: max \|S\|/√r=2.10 (r=53), within 2√r+O(1) (two poles, omitted points); v=0 max .58 ✓ |
| R6 | (2) in full: z-correlation over 0<\|z\|≤Z of K_M K̄_M against √M(1+Z/M)log M·(j−j′,M)^½ | 75 cases, M∈{77,65,231}: max ratio .146 ✓ |
| R7 | exact discrete-Fourier form of (7) (sharp intervals, unit Y, Kloosterman over units) | 9 cases, X∈{35,33,30}, 0 mismatches |
| R8 | join: reversed HJ(X/X′)+[(p+X′Y+XY′)/XY]+HJ(Y/Y′)=p/A, XA≡Y (p), lengths add; inversion invariance of L | 1810/1810 ✓ |
| R9 | (10)-type slope sign: c≡(p/r)l mod q, \|cl\|≤q^.95 ⇒ (rcl/q)=−1 when (q/p)=−1, p≡1 (4) | 4482 pairs, 400 (p,q,r), 0 bad |
| R10 | falsifier for (6) at d=1: X=41·u=220703 (R=7\|u), U=41^2.5, mean triple count per unit Y for a separated g (min\|cl\|=884≥q^1.05) vs a resonant g=2/3 | separated: 12.82 at T=1 and 3.02 at T=4, vs naive (log(X/T)+γ)/T = 12.88 and 2.87; resonant: 14.86 and 4.46 (inflated). This matches the role of (3) |

## 3. Line-by-line findings

### §1, estimate (1)
* **CRT.** The CRT step is correct (R4).
* **First Cauchy factor.** Weil gives `|K_R(x,a)|≤τ(R)(x,R)^½`. For a≡0 the Ramanujan sum gives
  `(x,R)/√R≤(x,R)^½`. So the first factor is `≤X^o(1)RZ` ✓.
* **Second Cauchy factor.** The diagonal is `X^o(1)JZ` ✓. The off-diagonal has `≪J²/R` pairs `j≡j′ (R)`, and
  `∑_n(n,M)^½≪(J/R)τ(M)` ✓.
* **Square root.** Taking the square root gives exactly `(R/J)^½+M^{1/4}Z^{−1/2}(1+(Z/M)^½)`, which is (1) ✓.
* **(2).** Completion costs `(Z/M+log M)`. At r∤j−j′ the phase is a nonconstant rational function in all cases (v≠0 or
  v=0). At r\|j−j′ the note uses the trivial bound r. That is valid, though weaker than needed, since for v≠0, r∤j the
  phase `cjv/(t(t+v))` is still nonconstant. No issue.

### §2
* **Labels and inclusion–exclusion.** The congruence `kY≡gl` follows from `a≡−Y/g` ✓. The d-division is exact even at
  `(d,X)>1`, because `l′=Xn′−ak′` directly ✓.
* **Poisson.** The normalisation in (7) is `KU/X^{3/2}` ✓ (R7).
* **Zero mode.** The zero mode summed over cells is `ρU/(Td²)log(P/k₀)(1+O(η))`. The floor errors are `O(ρUP/X)` ✓.
* **Truncations.** `|j|≤2q^{1+τ}` suffices because `X/U∈(q/2,q]` ✓.
* **Axes.** The axes are `≪U q^{−2.4}` ✓.
* **Pooling.** In the pooled coefficients, `|α_z|≤2τ(|z|)` ✓. `R≤J` holds ✓. The hypothesis `l≤P/K≤H` gives `|z|≤Z` ✓.
* **(8).** All three exponents are correct (R1).
* **Uniformity in H.** Term 3 is independent of H, and terms 1 and 2 grow with H. So the worst cell is `K≈k₀`, and the
  bound is uniform over all cells ✓. This was my main suspected failure point, and it is fine.
* **Small k.** `J≪√(UX/q^{1+ξ})` comes from `|c₀l₀|≤2UX/J²` ✓. The k-axis terms cost `Σ_k(k,X)U/X=o(U)`, and there are
  no l-axis points ✓.
* **Finish.** The finish is GLUE §9.1's argument ✓. The `(log log X)²` side term holds ✓, and the T₀ tail is
  `O(ρU/log log X)` ✓.

### §3
* **Slopes and signs.**
  * Slope uniqueness: `|cl′−c′l|≤2S²` with S=q^1.01, `2q^2.02<qz` ✓.
  * q∤c,l ✓.
  * `(t/q)=(p/q)=−1` ✓.
  * D \| μ, and `|μ|≤q^.505<D` ✓.
* **Sizes.** z=Rz′∈[q^{1.12−τ},q^{1.14+τ}] ✓ and zD≤q^{2.44+τ} ✓.
* **Distinct primes.** The sieve and stopped-product supply is GLUE §10 with distinct primes, as in GLUE §11.3, so X is
  squarefree, which (1) needs ✓.
* **Reciprocal sum.** The Cauchy argument for the negative reciprocal sum is correct.

### §4
* **Second wing.** ABH on the second wing with bounded multiplicity holds because q∤Y and Y≥cU ✓.
* **Signs.** χ(X)=−1 and χ(Y)=+1 give χ(A)=−1 ✓.
* **Join.** p>2XY is assumed ✓ (R8).
* **Coefficient.** 6(1+2b)→36 ✓.

### §5 (the commissioned focus)
* **Architecture.**
  * The long modulus X=qu≈q^3.3115 uses z131 §2 with list variable v, g=p/r and scale Q=q^.946 ✓.
  * The short modulus Y=rv≈q^2.4199 uses the z128 §2 lemma with list u and g=p/q ✓.
  * Signs: X is negative (χ(u)=+1) and Y is positive (χ(r)=χ(v)=+1) ✓.
* **§2 transplant.**
  * The only uses of `X=qu` in §2 are (i) `X/list≍scale`, for the j cutoff and for J in the small-k range, and (ii) the
    exponent bookkeeping. Both survive with `X/V∈(Q/2,Q](1+o(1))` ✓.
  * The R-band q^{.473±.000002} lies inside Q^{.5±τ}, where Q·τ=.000005 ✓, also after the fixed rescalings `V/d`,
    `V/(2d)` ✓.
  * (10) gives (3) with ξ≤.00423 ✓, losing only a fixed factor d for `g/d` ✓.
  * The unit fraction on the (v,F)=1 sieved list is ≥φ(X)/X. The leading constant carries the same factor in numerator
    and denominator ✓.
* **Separation (9).**
  * Slopes: `2S²<v` ✓, `S<q` gives q∤AB ✓, and `√S<r` excludes the common multiplier ✓.
  * Heavy slopes: (qAB/r)=−1 together with χ(r)=+1 contradicts `qA≡pB (r)` via (p/r)=(r/p) ✓.
  * Light slopes: the cross determinants have ≤4 prime factors in the r-band ✓.
  * (9) implies the z128 (1) hypothesis at m=Y with ξ=.00002 ✓ (R2).
* **Supply (10).** qz>2q^1.90 gives a unique slope ✓. `(rAB/q)=−1` holds ✓ (R9). D∈(q^.51,q^.52) and |μ|≤q^.475 ✓. The
  bands of R, z′, D and r are pairwise disjoint ✓.
* **Order of choices.** The order is ε→c₀→(τ_screen, ε′, ξ)→κ→B→V₀→r→u-set. c₀ is independent of B and r because §2 is
  uniform in g subject to (3), and the supply is uniform in r ✓.
* **Losses.** The losses are c₀/8 (screen), c₀/8 (squarefree and κ rows) and c₀/8 (lemma). Total ≤3c₀/8<c₀, so a pair
  survives ✓.
* **p size.** p≥q^{34.4/6}=q^5.7333>2XY=2q^5.7314 (margin q^.0019) ✓. The mixed prefix through q^2.5 needs p>2q^5 and
  has coefficient 30<34.4 ✓.
* **GRH boundary.** In the GRH version, p is unrestricted.
  * All characters used have conductor polynomial in q: `(qAB/·)`, |qAB|≤q^1.1085, and `(rAB/·)`, |rAB|≤q^1.0044.
  * The bands q^{.0543..0544} and q^{.51..52} are fixed power bands, so z128 §3's GRH form applies. The partial-summation
    error is `≪q^{−.027}log²q` at the lower band.
  * χ(r)=χ(D)=+1 comes from the o(1) negative reciprocal mass, not from GRH, which is correct because χ has conductor p.
* **Unconditional boundary.** |pB−qA| and |pB−rA| are nonzero because p>q^5.7. The excluded reciprocal mass is
  `≤q^{1/19−.0543}/(.0543 log q)→0`. That is very slow (q^{−.0017}) but valid. The D side is `q^{1/19−.51}` ✓.
  Elsewhere the unconditional range uses no p-size, and §§1–4 cover q<(log p)^19 at 36 ✓.
* **Crossover formulas.** t<21/(8√e·34.4)≈.04628 against GLUE (11), and t<21/34.4≈.6105 against GLUE (12) under GRH.
  Both are correct, and both compare leading bounds only, as stated.

### Debate points (not defects)
* **D1. GRH need.** GRH is genuinely needed only for the r-screen, where the band q^.054 lies far below the conductor
  q^1.11. The X-side D could be supplied unconditionally by the §3/GLUE §10 sieve route, since a product D≤q^1.3 still
  gives zD≤q^2.283<q^2.3115. This changes nothing in the claimed results; it only sharpens the stated proof boundary.
  Optional remark.
* **D2. Threshold 19.** Any exponent >1/.0543≈18.42 works. 19 is fine.
* **D3. Novelty of (1).** (1) is a factorable-modulus bilinear Kloosterman estimate of a familiar shape. The note claims
  no external priority, which is correct. A literature pointer would help a referee.
* **D4. Onset.** The §5 power saving in §2 is about Q^{−.00012}. The onset is astronomically large, and the note
  correctly disclaims any effective onset.

## 4. Required fixes (all editorial or scoping)

* **F1 (§0, Result).** The Result line states only 36/π². Add the scoped §5 clause:
  "34.4/π²+o(1) without GRH for q≥(log p)^19, and for arbitrary q rel. Dirichlet GRH". This makes Result, Label and
  STATUS delta agree.
* **F2 (§0, STATUS delta).** Give explicit replacement text. It should:
  * supersede both the z93 `165/(4π²)` clause and the z128 `39.954/π²` clause, keeping the z86 order statement;
  * keep the z128 wording "Lean-checked Dirichlet GRH for auxiliary characters (unrefereed; deduction not formalized)";
  * list the main inputs (ABH, Weil, lower linear sieve, z128 §2 lemma) and mark the review state ("cross-review owed",
    or this review);
  * note that GLUE (11)/(12) still win above the crossovers.
* **F3 (§5 and §3, notation clashes).**
  * τ means both δ/100 and the screening weight in the same §5 paragraph.
  * D means both the displayed reciprocal sum (§3) and the appended product or prime.
  * d means both the primitivity divisor and the (v,F) divisor.
  * Y means both the list variable (§§2–4) and the modulus rv (§5).

  Rename the screening weight (e.g. τ_s) and the §3 displayed sum, at minimum.
* **F4 (§5, first paragraph).** "pooling on the long modulus… short modulus estimate from its §2" should say explicitly
  which modulus uses which estimate: X=qu uses z131 §2 with Q=q^.946, list v, g=p/r; Y=rv uses the z128 §2 lemma, list
  u, g=p/q.
* **F5 (§5, GRH boundary).** State, as z128 does, that:
  * in the GRH version p is unrestricted;
  * the conductors are ≤4q^1.11;
  * χ(r)=χ(D)=+1 come from the negative reciprocal mass and not from GRH.

  Optionally add D1.
* **F6 (§0, inputs for §5).** List z131 §§1–3 (including the §3 mixed-prefix and reciprocal-sum consequences) and z128
  §2.1's metrical inputs (Dirichlet approximation, Erdős–Turán) explicitly, not just "and cited inputs".

Optional:
* add the numeric crossovers .0463 and .6105;
* in (2), note that the r\|j−j′ case is bounded trivially by choice.

## 5. Triage and gate

* **Triage:** RECORD (repository q-coefficient only). There is no p-only gain, no change of order and no ES consequence.
  The F1–F4 screens in the note are adequate.
* **Gate:** This is one independent other-lab hostile review of an Astra result. It is not an improvement of a published
  record, so per AGENTS §3 one such review meets the gate once F1–F2 are applied.
* **Labels:**
  * §§1–4 is PROVED rel. the listed inputs.
  * §5 is PROVED (a) unconditionally for q≥(log p)^19, and (b) relative to Dirichlet GRH, whose status is external,
    Lean-checked and unrefereed, as quoted from z84.
