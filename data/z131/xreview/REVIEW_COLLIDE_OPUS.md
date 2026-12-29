# Hostile cross-lab review: z131 COLLIDE at `3bea408ac` (Opus)

Reviewer: Claude Opus (Pi side agent `z131-rcollide`), independent of the Astra author. Object: `notes/z131/COLLIDE.md` at
`3bea408ac`. The commit range `a0563abc2..3bea408ac` adds only this note to the lane: no COLLIDE scripts or data. Inputs read
at their pins: COSINE `daab2c924` (all of it), HARMONIC `e42962d7c` (all of it), WIDE `643c46606` §§0–3, 7 (and §§4–8 for
context), CORREL `48288297a` §§1–5. I also read the post-review diffs COSINE `daab2c924..590036b7c`, HARMONIC
`e42962d7c..282c544aa` and CORREL `48288297a..5b03c1cca`, and WIDE `643c46606..a772426e7`, which adds only §§10–12.

**Verdict: ACCEPT-WITH-FIXES.** Triage **NULL (partial descent)** as proposed, STATUS delta none. There is no CLAIMED proof
and no major flaw. There is one local mathematical error, in §1.3: the test used in the mesh does not bound T from above
when `t>τ`. It is fixed by capping `t≤τ`, which leaves every claimed exponent unchanged (F1). The other fixes are about rigour,
dependencies and notation. The main residual risk is the input, not the note: the sign lemma rests on the **new and
unreviewed** WIDE §7 determinant variant, precisely its relaxation of the length to `x^{1/(2w²)}` (F3).

## 1. What the note claims, restated

At fixed large hard p (`p≡1,121,169,289,361,529 mod 840`), on COSINE's selected profile and dyad `S=(L^σ/2,L^σ]`, the note
proves the following outside `o(XL^{−β})` values of b: at least `2JL^{−D−.00005}` values s have `χ(n_s)=−1`, `ω_M(n_s)=⌊ρw⌋`
and a prime `q>Q=√X L^{100}` dividing `n_s`. Such a q is unique and has exponent 1, so `n=Pq` with `P≤8√X L^{−99}`. Feeding
this into COSINE §3, HARMONIC §6 (to force `g>exp(L^.515)`) and HARMONIC §3 gives at least `XL^{κ−.0003}` distinct pairs
`(c,g)`. Each has such a private prime, and labels with different g at a common c have distinct q. The note correctly
disclaims any collision bound, third drop or ES consequence.

The obstruction it addresses is real. Marking `q>√X` on both shifts of an unsigned second moment needs CRT modulo `qq′>X`, which
is beyond the interval of b. The device is to mark by the log weight `∑_{r>R} log r/log X` and to expand it in opposite
directions in the two moments:
* in the signed moment, extract the large prime as the rough variable k;
* in the unsigned lower bound, use `log n − log(smooth part)` and keep only primes up to `R=X^{.5−3/w²}`, inside CRT range.

The thin layer `(R,Q]` is then bridged. This is sound in design. The choice of `R` close to √X is forced: the gap layer must
have reciprocal mass `o(1)`. That forces the small mark B at `X^{≍1/w²}`, which in turn forces the `x^{1/(2w²)}` length
regime of WIDE §7.

## 2. Line-by-line checks (✓ means verified by hand unless noted)

### §1 setup and sign lemma
* The relations `κ=σ−D−β`, `β≤.278` and `σ<.534` hold. COSINE (4) gives `β≤A_W/(1−r)=.27733` (replayed). The cap
  `σ≤.77·log 2−.002=.5317` holds. `J a=L^{σ−D+o(1)}=L^{κ+β+o(1)}` ✓.
* Uniqueness of q: `q²>XL^{200}>8XL^σ>n` ✓. The bound `P≤8√X L^{σ−100}≤8√X L^{−99}` ✓.
* `a=E T=L^{−D_τ(ρ)+o(1)}`. The no-hit product over M is `L^{−τ}·20w`. The K bands cost `exp(O(K))=L^{o(1)}` in the
  Stirling ratio. The remaining `ρw−K` choices from mass `τw−O(K)` give `L^{−(τ−ρ+ρlog(ρ/τ))}` ✓. Also
  `h∼a·log(.8/.65)=.2076a` ✓ and `E H²≪a` ✓.
* Pointwise bounds `ω_B≤(1+o(1))w²/.65` and `∑_{r>R}log r/log X≤1+o(1)` give `H,W≪w²` ✓.

### §1.1 signed moment (2)
* The identity `mk+(u−s)=u n_s+u−s=s(4bu−1)=s n_u` ✓.
* `k>R>X^{.8/w²}` exceeds every tested prime, so all H-tests at `n_s` live on `m/u` ✓. A B-prime of `n_s` forces
  `m/u≥X^{.65/w²}>x^{1/(2w²)}`, since `x≍XL^{2σ}`. This is what WIDE §7 needs ✓.
* `χ(k)=(p/k)=(−1/k)λ(k)` holds because `p≡1 mod 8` in all six classes (checked residues mod 8). The class mod `4su` fixes
  `(−1/k)` ✓.
* The log weight is removed by partial summation with bounded variation ✓. On the u side, the band product is unique once
  no band prime is allowed in `h′/s`, and the M-count is reduced by K ✓. Both coefficients are `≪w²` ✓.
* Diagonal: `∑_b W²≪Xw⁴a` by the transferred `E T` ✓. Second moment over the threshold `.1Jh`:
  `w⁴/(Ja)+L^{−20+2D}=o(L^{−β})` ✓, with `2D≤2D(.42)=.43`.
* **Dependency:** this step is only as good as WIDE §7: `x^{1/(2w²)}` lengths, β a twisted prime in one class mod `d≤U⁴`,
  arbitrary `|ξ|≤1` on bands, and the major-arc saving from the large prime under GRH. I did not re-derive the Hughes
  internals (see §4).

### §1.2 unsigned moment and CRT rule
* The pointwise lower bound `W≥H(.99−∑_{exp(L^τ)<r≤R}log r/log X)` ✓. It holds off b where the smooth part exceeds `X^{.01}`
  or a large square divides n. In that case the right side may be negative, which is harmless.
* Smooth-part Markov: `E A^{L^{−τ}}≪1` because `∑_{r≤exp(L^τ)} L^{−τ}log r/r=O(1)` ✓. The saving is
  `exp(−.0005L^{1−τ})=exp(−.0005e^{10^{−7}w})`, below `L^{−10}` only for `w>2.9·10⁸` (replayed). This is legitimate under "no
  effective onset", but see F7.
* Mean of the subtracted sum: `log R/log X→.5`. Its overlap with B shifts the mean by `O(1/w²)` (B mass `.15/w²`) ✓.
  Model mean `.49h` ✓.
* CRT moduli:
  * B case: `(X^{.8/w²}R)²=X^{1−4.4/w²}`, giving rounding `exp(O(w^{3/2}L^τ)−.22L/w²)`, negligible since
    `L^{1−τ}≫w^{3.5}` ✓.
  * Second case: `X·exp(−2L^d)` against `exp(O(w^{3/2}L^τ))` requires `d>τ` ✓.
  * Third case: needs `t<d` ✓.
* Subset inversion at size `⌈w^{3/2}⌉`: the error is `(9e/√w)^{w^{3/2}}`, below every log power ✓. Disjoint classes at a
  common prime, since `r>|s−u|`, and the total-variation bound `O(L^{−20})` ✓.
* Thresholds: `∑W≥.4Jh` (mean `.49h`, Chebyshev at `.09Jh`) and `|∑χW|≤.1Jh` together give `≥.15Jh` for each sign ✓.

### §1.3 the gap `(R,Q]`
* **Range 1**, `(R,√X e^{−L^{d₀}}]`: the mass is `≈6/w²`, since `L^{d₀−1}=e^{−5·10^{−8}w}≪w^{−2}` eventually ✓. The ω_B>w
  discard via `H1_{ω_B>w}≤Tω_B²/w` uses four B primes, modulus `X^{3.2/w²}` ✓. Chebyshev at `Ja/w^{3/2}` with variance
  `O(Ja+J²L^{−10})`, then a factor w, gives `Ja/√w=o(Jh)` ✓. Exceptions `w³/(Ja)=o(L^{−β})` ✓. Note that the range is
  nonempty below R only for `w>9·10⁸` (replayed).
* **Range 2**, the mesh: **error, F1.** For `d>τ` the note takes the test exponent t close to d, hence `t>τ`. Its minimisation
  "at `z=d₀>τ`" uses `I_{d₀}=D_{d₀}(ρ)`. But T fixes only `ω_M` with `M=[L²⁰,exp(L^τ)]`. For `t>τ` the test
  `ω_{[L²⁰,exp(L^t)]}≤⌊ρw⌋` fails whenever T=1 and n has any prime in `(exp(L^τ),exp(L^t)]`. So `H≪w²·test` is not a
  majorant there.

  **Repair:** use `t=τ` whenever `d>τ` (then `t<d` still holds for CRT). The test is then implied by T, `I_τ=D` and the
  margin is `1−e≥1−d₀=5·10^{−8}>0`. For `d≤τ`, keep `t<d≤τ`; the margin is `1−τ+ρlog(τ/z)>0`, or `1−z−D>.20` when `z≤ρ`.
  I replayed the margin on a grid of 2·10⁵ points in `z∈[.01,d₀]` for `ρ∈{.42,.5,.6,.77}`. The note's uncapped formula gives
  minima of `6.2–7.9·10^{−8}`. The capped version gives `5.0·10^{−8}` throughout, still positive. No claimed exponent changes.
* Range 2, Chebyshev: this must be **centred**. The uncentred second moment contains `J²a²L^{−2δ}`, and with `δ≈10^{−8}` that
  is not `o(L^{−β})` (F6). Centred, the bound `w⁸/(Ja)` holds ✓.
* **Range 3**, `(√X e^{−L^{.01}},Q]`: mass `O(L^{−.99})`. The pair count is `XJL^{−.99}` with rounding `JL^{100}/√X`.
  Markov at `εJh` gives exceptions `XL^{−.99+D+o(1)}`, and this is `o(XL^{−β})` since `D+β=σ−κ<.534` ✓.
* Conclusion: `∑_{χ=−1}H·∑_{r>Q}≥.14Jh`, and with pointwise weight `≤1.6w²` this yields `≥.018Ja/w²≥2JL^{−D−.00005}`
  eventually ✓.

### §2 application
* Pair supply: `XL^{−β}` values of b, each with `JL^{−D−.00005}` values of s after rank deletion. This gives
  `XL^{κ−.00005}/2≥XL^{κ−.0002}` ✓. The rank, square and COVER deletions need only the M-count ✓.
* HARMONIC §6 with `Γ={1,…,⌊exp(L^.515)⌋}`: it counts pairs with *some* compatible `g∈Γ`, so `≪XL^{κ−.003}` pairs are deleted.
  After deletion, every compatible g exceeds `exp(L^.515)`, which is `≥H₀`. Existence of a g comes from span plus the
  negative bit ✓. The bound is unchanged in the reviewed `282c544aa` ✓.
* **Replacing HARMONIC's `ω(n)=(ρ+o(1))w` by `ω≤2w`** is legitimate and in fact necessary. HARMONIC forbids all `P₀` primes
  outside M, which would forbid B. It used that restriction for two things:
  * the `≥L^{.0004}` correction count used to pick `g≥H₀`, now superseded by the §6 deletion;
  * `ω(A_s)≤2w` in its (2), now supplied directly.

  The note does not say this (F5).
* The `ω(n)>2w` exception. The count needs `≥1.23w` primes outside M, of mass `10^{−7}w+O(log w)`. The heuristic exponent is
  `L^{−15}` per `⌊w⌋` primes (replayed), so `O(XL^{−2})` after charging L multipliers per integer. But products of `⌊w⌋`
  such primes can exceed `8XL`, because there can be `≍L^{10^{−7}}` primes above `exp(L^τ)`. The bare "count divisibility by
  products … using the factorial denominator" then has an uncontrolled rounding term (F2).

  **Repair:** take the `m−1` smallest of `m` primes outside M (product `≤n^{1−1/m}`, rounding `X^{−1/w}`-small) or the CORREL §5
  device. Either gives `≈L^{−8.7}` per integer, so the claim stands.
* `n=Pq` and the q's are distinct across different g at a common c: HARMONIC §4 gives `gcd(n₁,n₂)|g₁−g₂≤G_*<q` ✓.

## 3. Required fixes, by location

* **F1 (§1.3 mesh, math).** Cap the test exponent at `t≤τ`, using `t=τ` for `d>τ`. Replace the minimisation at `z=d₀` by the
  margins `1−e≥1−d₀` (for `d>τ`) and `1−τ+ρlog(τ/z)` (for `d≤τ`). State this cap in §1.2's third CRT bullet whenever the test
  is to majorise T.
* **F2 (§2, ω≤2w exception).** Give the subproduct argument (`m−1` smallest primes outside M, or CORREL §5). The bare
  product count has an unbounded rounding term. State the mass as `10^{−7}w+O(log w)`.
* **F3 (§0 Label/Review).**
  * State that WIDE (`643c46606`, also `a772426e7`) is unmerged with `Review: none`. Its §7, including the `x^{1/(2w²)}`
    lengths used here, is the load-bearing input.
  * Promotion of COLLIDE should wait for a cross-lab review of WIDE §§1–3, 7.
  * Re-pin, or at least cross-reference, the reviewed versions of the other inputs: COSINE `590036b7c`, HARMONIC `282c544aa`,
    CORREL `5b03c1cca`. I checked that the cited statements are unchanged in substance.
  * The links `HARMONIC.md` and `WIDE.md` do not resolve in the tree at `3bea408ac`; say that the pins govern.
* **F4 (notation, form).** Rename to avoid these collisions:
  * the weight `H(n)` collides with the launch credit H in `(1,H)→(H,b)`;
  * `a` is used both as `E T` and as the band product;
  * `h` is used both as `E H` and in the cofactor `h′`;
  * `t` is the test exponent here and `.599` in the inherited COSINE profile;
  * `T` is the indicator here and the type `T=1` or p in the lift;
  * σ and τ also appear in WIDE §7 as the Perron variables;
  * Q, M and d are also reused.
* **F5 (§2).** Say explicitly why HARMONIC §3's "no `P₀` primes outside M" restriction is dropped (it excludes B). Say that its
  `L^{.0004}` correction count and `g≥H₀` selection are superseded by the HARMONIC §6 deletion, which subsumes `g≥H₀`.
* **F6 (§1.3, range 2).** Say "centred Chebyshev". Record that the model second moment is per-shift `O(aL^{−δ})`, and that the
  cross term transfers with `O(L^{−10})` error, not that the uncentred square is small.
* **F7 (§0 Scope).** As in reviewed HARMONIC, add that the onsets are astronomical. Several steps need `log log p≳10⁹`: for
  example B lying above `exp(L^τ)` needs `w>4.3·10⁸`, and range 1 lying below R needs `w>9.2·10⁸` (replayed).

## 4. Coverage, and what was not checked

**Checked:**
* every display and exponent in §§1–2;
* the CRT moduli and rounding budgets of all four statistic types;
* every exceptional-set exponent against `o(L^{−β})`;
* the input interfaces to COSINE §3, HARMONIC §§3, 4, 6, CORREL §§3–5 and WIDE §§1, 3, 7 (statement level);
* the F-screen table.

**Replayed** (`uv`, one process each, under 1 GB, under 1 s):
* the β cap, σ cap and `log(.8/.65)`;
* the mesh margins, capped and uncapped, on a 2·10⁵-point grid for four values of ρ;
* the Poisson tail exponents for the `ω>2w` exception;
* three onset thresholds in w.

**Not checked:**
* WIDE §2 and §7 against the Hughes internals: the determinant/trace arguments, the `x^{−1/(200w²)}` root-box saving and the
  GRH large-prime major-arc bound;
* the CORREL §4 subset-inversion transfer beyond the statement level;
* COVER, DUAL rank and CHARGE minimality, beyond their use through the reviewed COSINE;
* HARMONIC §§2–3, beyond the replacement of ω.

There are no data or scripts to replay, and asymptotic-scale numerics are infeasible.
