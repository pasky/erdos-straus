# REVIEW_SIGNED_OPUSC — hostile cross-lab review of z133 SIGNED (§§7–9 focus)

Reviewer: Claude Opus (Pi side agent z133-rsignedc), reviewing Astra-authored work.
Target: `notes/z133/SIGNED.md` at `7689cef79` (the diff `344fddd8c..7689cef79` touches only this note: commits
`c99b180a9` §7 band sieve, `572916a3b` §9 MESH arrivals, `7689cef79` §6 multi-d signs and §0 labels). No scripts or data in the diff.

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof of ES, no major flaw found. §§7–9 are coherent deductions *relative to*
INTERSECT (1) (unmasked for §7, masked for §9), MANY §2's separation, MESH/COLLISION §4.2's transfer and TAIL §7. All fixes
below are about labels, pins and wording, plus two clarifications. **Triage: NULL (conditional analytic reduction and model
control).** I agree with STATUS delta: none.

## 1. Coverage

I checked these line by line by hand:
* **§7.1 band sieve.** Bonferroni at even `r_j` and the telescoping `H≤∏2^{−b_j}≤U`. The monomial support (9):
  `∑(41+2j)2^{−j}=86`, so `X^.0086`. The second-moment bound for `e_j` and the private/common-set count. `∑‖e_j‖₂`, the
  `≤.02` relative loss, `𝔼H≍𝔼U≍1/w` from reciprocal mass `log(δw²)`, and `𝔼H²≪w^{−3/2}` from `∏(1−3/(4l))`. The lower
  bound `C≥2^{−2/δ}C_H` (valid since `W≥0` and H is pointwise at most `∏2^{−b_j}`, even when `H<0`). The CRT budget
  `X^{−1+.76+.0172}`. That the anchor range is disjoint from the bands. The anchor count `ω_𝒬≤5`, and its mean
  `log(.19/.18)²/2≈.00146>0`. The Chebyshev ratio `(M/w+M²L^{−.6})/(M/w)²≪w/M` given `M≤2T=L^{o(1)}`. Why the absolute
  `O(1/S)` two-label error is useless (`S≫T²`) and why the rough part still factorises relatively (CRT independence of
  digits across ranges).
* **§7.2 bounded signed variable.** The identity `b_{sg}=2^{−h}∏(1+(−pg/l))` holds even on squares, since h counts
  distinct primes and `p∤n_s`. The share coefficient `2^{−1−ω}C_g≤1/2`, using MANY's `C_g(t)=∑λ(e)/(1+ω(e))`, so α is a
  function of `m=u n_s/k′` alone. The anchor guarantees `M≥X^.18/2`. I compared the fit with INTERSECT §1 (1) and found it
  matches:
  * `x≍Xsu∈[p^.049,p^.051]`, with `M,N′≥x^{1/(2w²)}` since `Z₀=x^{≈1/w²}`;
  * `0<|ν|=|u−s|≤L`, `g≤L^{10}`, class `4suD≤L³`;
  * the u side is 1-bounded γ, with multiplicative ξ on exactly one prime per K band.

  I checked the bootstrap `𝔼R²≤K(𝔼C+√𝔼R²)+L^{−30}` and found it closes.
* **§7.3.** `N≤2(N−M)²/M` on `N>2M`. The `O(w)` charges for C failure and for `|R|` large (`w^{2+d₀}R²/T` against
  (11)). `B≥Z/10` off double splits. `τB≫w^{6−d₀}` beats `log T=O(w/(log w)²)`. The conclusion (7), and the corollary
  `Pr(B≤T/w⁷)≪w^{d₀+1}/T+L^{−.55}`.
* **§§6, 8 model.**
  * The multi-d sign rule added in `7689cef79`: `(−pg/l)=(−pg_s/l)(gg_s/l)`, with `(gg_s/Q_s)=(gg_s/n_s)/(gg_s/hits)=1`
    by reciprocity (odd g dividing as) and splitting of the hits for both corrections. It is consistent.
  * §8's two-round construction keeps exact pairwise independence of complete labels, because the round-2 field signs are
    pairwise fair conditional on round 1. `𝔼F=2𝔼∑Y_s2^{−h_s}`. `Pr(B=0)≥1/(4max(1,F))` gives `J≫w`. The §2 negative-part
    bounds also hold in the model.
  * The §8 claim that "(7) is sharp for pairwise sign laws" is correctly scoped to the model.
* **§9.**
  * The Φ-relative transfer. TV between Φ and the label hits is `O(∑_{l≥L^{10⁹}}l^{−2})`, because label hit classes and Φ
    marks are disjoint after deleting `1+64ps²`.
  * Masked INTERSECT (1): at most 2 marks per prime, avoiding `0` and `s−u` by the same deletions, as in MANY (H).
  * The `𝔼1_ΦR²` bootstrap via `|𝔼1_ΦR|≤(Pr(Φ)𝔼1_ΦR²)^{1/2}`.
  * Chebyshev at `T/w³` gives `πw³/T`. The W-loss `exp(O(w^.9+w^.1log w))/T=exp(−Ω(m))`, and `exp(10w)L^{−20}=L^{−10}`.
  * TAIL §7 (11)–(12) applies to same-b collisions: `a=s,b=u,h=u−s≠0`, `A=B=1,c₀=0`, labels in `[X/L,8XL]`, `z≤2X`, with
    at most L parent recoveries per label.
  * The α window: `S/r≥L^{.233}≥S^{.32}` at `α=.46`. The `α=.113` margin `.3869−θ₀=.00061>0`. The parent-selection trick
    for "any bad c" against COLLISION §5's one-unit cap.
* **§§1–5 spot checks only.** `log T`. The moment exponent `4·(2/3)log2=1.848>1.8`. The spacing order
  `k m log w≈8w log w`. The §4 Cauchy exponent `−.13−.22546=−.48546`. The positive-part algebra in §5.

I also replayed three things (scratch `mktemp -d`, uv, under 40 s each, under 1 GB):
* Bonferroni for `r∈{2,4,40,42}` and `b<120`: OK.
* The `e_j` second-moment bound against exact binomial models (μ=.3, .69, 1): OK.
* The §6 field construction over GF(16), with ℓ the lowest bit: all 105 pairs (h=1) and all 1,365 quadruples (h=2) of
  distinct nonzero points give exactly uniform bits, and z=0 gives all inert.

Not checked:
* INTERSECT (1) itself, Hughes internals, GRH, CORREL Perron.
* MESH (the bounds `W≤e^{wI+O(w^.9)}`, `π≤e^{−wI+O(w^.4)}` and the second-moment tail are taken at COLLISION §4.2's
  interface).
* HUB §6 (6), i.e. the source of the relative `L^{−.6}` in (3).
* MANY §§4–5. TAIL §7's proof. COLLISION §5's (9) and its TAIL inputs.
* §§1–4 beyond the spot checks.
* Priority, and any asymptotic-scale test.

## 2. Challenges raised and their resolution

1. **Is H's possible negativity a problem for the lower tail?** No. Only `C≥2^{−2/δ}C_H` and the concentration of `C_H`
   around a positive mean `≍M/w` are used.
2. **Does (11) need period conditioning, while (8) and §7.3 use it?** No. R is centred at the deterministic `2^{−h}`, so
   its off-diagonal is a pure character-sum statement. §7.3 only uses the unconditional `𝔼R²` after bounding `1/M` on good
   residues.
3. **Does §7 silently give the second drop at the HUB arrivals?** No. The exception `w³/T=L^{−o(1)}` is far above the
   needed `L^{−.13}`, and the note says so. §9 reaches arrivals only through MESH's profile-relative weights. This is
   honest scoping.
4. **Masked INTERSECT and rare cells.** INTERSECT's scope says the errors are absolute, not relative to rare masks. §9
   respects this: `π≥L^{−10−o(1)}` on `I≤10`, the absolute errors are `L^{−20…−30}`, and the `I>10` tail comes from MESH.
5. **Is §8's "sharpness" overstated?** It is a model floor for methods that use only exact pairwise sign laws plus actual
   unsigned data. The text says "cannot be improved using only the two-label sign laws of this model". Acceptable, though
   the §7 heading "sharp" should point to §8 (fix 6).

## 3. Required fixes (by location)

1. **§0 Label / pins (COLLISION).** SIGNED cites COLLISION `959d362a8` (§4.1) and `c94688a63` (§§6–7). COLLISION was
   repaired at `4fee831dd`, two minutes after this pin, after five Opus reviews. That repair:
   * fixed the §6.1 row-1 factorial-order error, which SIGNED §4's "Exact compatibility" paragraph uses;
   * relabelled COLLISION §4 as CONDITIONAL on MANY's (H);
   * states that the §4.2 and §6.1 adaptations are *sketches* whose full independent review is owed.

   Repin to `4fee831dd`. Carry that caveat into SIGNED's §0 for §4's compatibility variant and for §9, which uses COLLISION
   §§4.1–4.2 and §5.
2. **§0 "Additional result" for §7.** List the inputs that §7.2 actually uses: the MANY §2 separation argument (the
   `mk′=u n_s` coefficient placement, `4suD` classes and the C_g share formula) and CORREL §3's truncated Perron, as adapted
   with `2^{−h}` weights. Name the adaptation (bounded `2^{−h}`-weighted coefficients replacing MANY's `L⁵` truncation and
   (4)) as a sketch not independently reviewed.
3. **§0 "Additional result" for §9.** Add COLLISION §§4.1–4.2 (sieve (8), MESH transfer), MANY §6 and MESH §5
   (`I≤θ₀+o(1)` from surviving weight) to the explicit input list, next to "full INTERSECT (1), §7 inputs, MESH, TAIL §7".
4. **§7.2, first bullet.** The bound "Even on squares the expanded sum is bounded by O(w²)" is loose and unexplained.
   With the `2^{−h}` factor, MANY's absolute bound `2^{1+a_s}` gives O(1). Either state that or justify the `w²`. This is
   harmless either way.
5. **§0 Result.** Per AGENTS §2 this should be one sentence. Compress it, keeping (A) explicit, or move detail to §1.
6. **§7 heading.** Change "A sharp two-point scale" to "…(sharp for the pairwise sign model of §8)". Otherwise a reader of
   the heading alone may take "sharp" as a statement about the actual integers.
7. **Screen table F1 (optional but recommended).** Add one clause for §§7–9: at odd squares the INTERSECT twist is not
   ramified, and on unit labels `Z=0` while `C≍M/w`, so (11) fails. The §9 count has no square analogue.

## 4. Assessment of significance

§§7–9 are a genuine technical refinement:
* bounded `2^{−h}` weights with band-wise Bonferroni lower polynomials remove MANY's high cofactor moments;
* the result is `𝔼N e^{−τB}≪w`;
* the model in §8 matches it at exactly the pairwise scale;
* the per-parent count rises from "≥1" (COLLISION §4.2) to "≫T/w³ distinct c" at `X L^{−θ₀−o(1)}` MESH arrivals.

None of this changes a distinct-global-receiver exponent. It does not supply (A) at strength `L^{−A}`, and it does not give
a fourth drop, an iteration or ES. The note says all this correctly. NULL triage is right; nothing for STATUS.
