# REVIEW_WILD3_OPUSD — specialist hostile recheck of `notes/z126/WILD3.md` §§1–2 and §4 (analytic core of Theorem A)

Reviewer: Opus (Claude), cross-lab of the Astra author. Object: `afd05443d:notes/z126/WILD3.md` (the only file changed in
`c284767f2..afd05443d`; the lane committed no scripts or data). Read against `notes/z111/BLIND.md` §§1–3,
`notes/z78/WILD_ES.md` §6 (Lemma E, §§6.1–6.2) and the coverage sections of reviews A/B/C. I did not coordinate with
other reviewers. No changes to the work.

## Verdict

**ACCEPT-WITH-FIXES (form only).** For the scope I was asked to settle, I found **no gap**: the moment (3), the
constant-D potential and its tail, the persistence step, the law bound (5), Lemma B (6) in both u-ranges including the
`u>R⁴` tail, and the §4 planting, re-bounding and compactness argument all check line by line. No dependency beyond what
§0 already lists is needed. The analytic inputs are elementary: Euler products/Mertens, Rankin's trick, and the
Landreau-type divisor bound for a polynomial with at most two roots mod each prime power. That bound is proved in the
note (§2) as in BLIND §2 and z78 §6.2. Shiu, Nair–Tenenbaum, Bombieri–Vinogradov, GRH and ET Thm 7.1 are **not** needed
for §§1–2, 4. From the analytic side Theorem A, and hence the B1 sub-bullet, can be promoted. No CLAIMED proof of ES, no
major flaw, no service issue. Triage **BARRIER-BROAD (narrow B1 extension)**, STATUS delta **none**: I agree with both.

## 1. The moment (3)

`Σ_{P⁺(n)≤Y} N_n^j τ(n)^k/n ≪ log^{O(1)}(3Y)`.
* Up to `n≤exp(log³(3Y))`: this is BLIND §2's unrestricted moment `Σ_{m≤T}N_m^j/m ≪ (log 3T)^{O(1)}` at
  `T=exp(log³Y)`, which gives `(log Y)^{O(1)}`. I re-derived BLIND's row majorants: I1 `Σ_{ad=h}τ(4a²d+1)`; I4/II1
  `Σ_{ab=h}τ(a+b)`; I2/II3 `τ₃(h)`; I3 `τ₃(h)2^{ω(h)}`; II2 `τ₃((m+1)/4)`. I also re-derived the j-th power reduction
  `(Σ_i z_i)^j≤(#i)^{j−1}Σz_i^j` with `#i≤τ(h)`, followed by Cauchy. The step that matters, the larger-variable average
  via the Landreau grouping, is correct. ✓
* Beyond it, on blocks `t<log n≤2t`: Cauchy with the 2j-moment `(2t)^{O(1)}` against Rankin. Rankin gives
  `Σ_{P⁺≤Y,log n>t}1/n ≤ e^{−t/log Y}∏_{q≤Y}(1−q^{−1+1/log Y})^{−1} ≪ e^{−t/log Y}(log Y)^{e}`, because
  `q^{1/log Y}≤e`. For `t≥log³Y` the factor `t^{O(1)}e^{−t/(2log Y)}` sums to `o(1)`. ✓ Fixed τ-powers are handled by
  Hölder. ✓

## 2. §1 potential and law (5)

* **Tail at empty history.** The Euler factor at `l^a∥u` is `Σ_{j≥0}W(l^{max(a,j)})=W(l^a)(a+1+1/(l−1))`. I checked it
  exactly with rationals for `l≤7`, `a≤4`. This gives `∏≤τ(u)2^{ω(u)}≤τ(u)²`. The factor for `l∤u` is
  `∏_{l<q}(1+Dl/(l−1)²)≪(log q)^{O(D)}`, and `Σ_k1/φ(q^k)=q/(q−1)²`. Writing `n=q^iu` and `φ(n)=φ(q^i)φ(u)`, the
  q-block is `≤(log)^{O(1)}/q·Σ_{P⁺(n)≤2Y'}N_n²τ(n)^{O(1)}(n/φ(n))/n`. This uses `D^{ω}≤τ^5` and `n/φ(n)≪log Y'` on
  smooth n. With (3) and dyadic summation this gives `≪log^K(3Y)/Y`. ✓
* **Persistence.** The q-part equals exactly `D²w_q²`: E=F diagonal, both orders, and pairs with both `E⁻,F⁻` true are
  automatically consistent. So `w_q≤1/D`. The later q-dependent part J has Haar mean `J/D` after the draw, because a
  compatible unit removes `D/φ(q^j)` and is hit with probability `1/φ(q^j)`. Markov gives an exceptional set of measure
  ≤1/D, off which `V_new≤V_old−D²w_q²≤1` deterministically. ✓ The good set is `≥1/2−1/32−1/32−1/8=5/16` (replayed), so
  the conditional density is ≤16/5<D at every history. Hence (5) propagates **multiplicatively with unchanged C₀**. ✓
* **Start.** Under square units with 1 mod 840, every revealed factor has probability ≤(2 or 4)/φ, up to the fixed 840
  factor. So `E[V]≪log^K b/b`, and Markov plus conditioning cost a factor 2 in C₀. All atoms with periods ≤b-smooth are
  false because the history is a unit square at each of their primes. ✓
* **Observation (not a fix).** α is a unit square at every prime except L: at the donor primes the digits are chosen
  square, and 1 mod 8 is a 2-adic square. So only atoms with `L | period` can ever fire. The note says so in §2. The
  general argument is therefore stronger than needed, which is a robustness margin rather than a weakness.

## 3. Lemma B (6)

* **Row forms (7).** I re-derived them from the z78 table with `r∥m`. II2: `m=ru`, majorant
  `τ₃((ru+1)/4)≤τ(ru+1)²`. I4/II1: `r` in one factor, giving `rA+b` with `(A,b)=1`, `r∤b`; `A=b` forces `u=4`. I1:
  `r|d` gives `4rA²d+1` and `r|a` gives `4r²A²d+1`. I2/II3/I3 have pure `τ₃(ru)` and `τ₃(ru)2^{ω}` costs. ✓
* **The coprime-pair reduction is essential, not cosmetic.** Without it, `A=b>1` would give `F=A(r+1)` with `F(−1)=0`.
  The factor `τ(r+1)≥τ(M)=(k+1)^J`, which is of size `k^J`, would then not be removable, and that is exactly the
  danger the note warns about. The justification checks: `(e,ab)=1` implies `e | (a+b)/gcd`, and the reduced class mod
  `4a′b′` contains the original one. A brute force for a,b<40, e<80 found 0 failures. ✓
* **Exponent ≥2.** The term is `≤2R·N_nD^{ω(n)}/φ(n)` with `r²|n`. The subfamily harmonic mass is
  `≪Σ_{R<r≤2R}r^{−2}·log R≍1/R`; the note's `(log R)/R` is weaker but harmless. Cauchy gives `≪√R log^{O(1)}R`, which
  is `≤(R/M)log^KR` because `M≤R^{o(1)}`. ✓
* **u≤R⁴, the key progression step.** For `l∤M` the substitution `t↦Mt−1` is a bijection mod `l^e`. For `l|M`
  (`v_l(M)=k`) there are two cases, which I verified by hand:
  * `v_l(F(−1))<k`: `G≡F(−1)/g` is a unit, so G has no roots;
  * `v_l(F(−1))≥k`: `v_l(g)=k`. A linear F has unit slope because the slope is coprime to `F(−1)` in all three linear
    shapes. For the quadratic, the `t²`-coefficient `cM²/g≡0` and the `t`-coefficient `−2cM/g` is a unit since `c≡−1`
    and l is odd. So Hensel gives exactly one root.

  The cost of g is `τ(g)≤τ(F(−1))`, with `F(−1)∈{1−u, b−A, 1−4A²d, 1+4A²d}`, all nonzero for `u∉{1,4}`. The Landreau
  bound applies with `T=R/M`, values `≪R^{11}≪T^{12}`, and `ρ(d)≤2^{ω(d)}`, uniformly in M. The weighted sums of
  `τ(F(−1))^{O(1)}` are polylog by Cauchy and the same root bound on dyadic rectangles. ✓ I replayed the root counts in
  1434 random cases, **70% of them forced into the critical case `l^k|F(−1)`**, mod `l^e` (l≤13, k,e≤3) and mod
  2,4,8,17,289: the maximum is 2. A toy run (`M=3³5²7·11`, R=10⁶) shows the mechanism. At `u=1+M`, `avg τ(ru+1)=246`
  but `avg τ(G)=8.6`, and `τ(u−1)=48` pays the difference, while u=2,3 are unaffected.
* **`u>R⁴` tail, the point left open by A/B/C.** With r fixed, every split has its larger variable `≥R²/2`, so
  `r≤(scale)^{1/2}`. The values are therefore `≤(scale)^{4}`: `rA+b≪Y^{3/2}`, `4rA²d+1≪Y^{3.5}`, `4r²A²d+1≪Y⁴`,
  `ru+1≪u^{5/4}`. The root bounds hold uniformly in r:
  * slope r in A with `r∤b`, or slope 1 in b;
  * slope `4rA²` or `4r²A²` in d;
  * quadratic coefficient `4rd` or `4r²d` in A, which has no roots at `l|4rd` and ≤2 elsewhere;
  * slope r in u for II2, with no root at r.

  So `Σ_{R⁴<u≤U}W(u)N_{ru}^{s}τ(u)^{c}≪log^{O(1)}(3U)` uniformly in r; the squared count costs `≤τ(u)Σ_{splits}`. The
  restoration then works on blocks `t<log u≤2t`, `t≥4log R` (or ≥log³R after a direct range): Cauchy with this second
  moment, `t^{O(1)}`, against Rankin at `Y=2R`, `e^{−t/(2log 2R)}(log R)^{O(1)}`, sums to `log^{O(1)}R` per prime r.
  No decay is needed, only polylog. Multiplying by `#{r≡−1 (M)}≪R/M+1` gives (6). **Complete; no gap.** The one
  wording point is F2.
* **Uniformity of K.** Every exponent depends only on D=32, the fixed τ-powers and the value exponent (≤12). None
  depends on M, J, h or the l_i, so `J>4(K+3)` chosen afterwards is legitimate. ✓

## 4. §4 planting and limit

* **Hit at r.** Pr ≤ `Pr(E⁻)·Pr(α_r∈E_r) ≤ C₀W(u)·O(r^{1−i}/k^J)`. This uses independence: the rule at r is
  history-independent because the digits (9), their squareness and the active-polynomial exclusions depend only on fixed
  integers and r. Co-periods `u=1,4` cannot fire, since α is a square at 2 and at r. Averaging over the good r: the
  count is `≫R/(φ(M₀M)log R)` and `φ(M)/M≥∏(1−1/l_i)`, so the average of H is `≪_{M₀,l_i}log^{K+1}R`. ✓
* **Re-bounding the later potential from (5)**, not from the old `V`: `E[V_new]≤C₀·O(R/k^J)·V_empty(q>r)≪C₀log^KR/k^J`.
  This is correct because W is multiplicative and (5) is a product bound. ✓ The total is `≪C₀/log²R→0` with R chosen
  after C₀. After conditioning, C₀ is multiplied by `O(R/k^J)` and a factor 2; it is finite and fixed before the next R. ✓
* **Donor side conditions needed by §4.** I checked these: `mhM|r+1` (coprime factors), `(Q,u)=(Q,d)=1`, `(Q,v)=1` from
  `rv=Q+u`, `r∤Q` since `A·digit+B=−Cu≢0`, the parity exception, and identity (2) with `mr|Qe+1`. ✓
* **Compactness.** Supports shrink, since each stage is an extension followed by conditioning. Every retained
  requirement is clopen (atom failures, digit lists, finite-valuation choices, conditioned T-digits) or an intersection
  of clopen sets (nonvanishing of active polynomials mod all future l). So nested nonempty closed sets have nonempty
  intersection. The finite-valuation trick at activation is needed and correct: the law is absolutely continuous w.r.t.
  Haar by (5) together with Haar-within-digit, so `F(α_l)=0` is null. ✓

## 5. Scope cross-check (z111 BLIND, z78)

* WILD3 is the **constant-D** version of BLIND §§2–3, giving `log^K/Y` tails in place of `B^{−1+o(1)}`. The
  intervention law (5) and Lemma B are **new** relative to BLIND, so the §0 citation of BLIND should read "method and
  row moment", not "the theorem used". It already says "recalled below"; that is acceptable (fix F3 is optional).
* The atoms are exactly the z78 §6 Lemma E rows with both orientations and reduced classes, and BLIND's U uses the same
  menu. WILD3 additionally restricts I4/II1 to coprime pairs, which is a subset with the same union (§3 above).
  Consistent.
* The scope statements agree with BLIND's "not ES, no failing integer" and z78's "avoidance at selected primes": the
  infinite claims of Theorem A concern **profiles**, and every ordinary-prime statement passes through finite moduli. ✓

## 6. Required fixes (all form; none affect the proof)

* **F1 (§0, Label/Review).** Replace "none fully re-audited (3) or the `u>R⁴` tail" and "Theorem A's proof is
  condensed; §2 outlines…" with: "(3), Lemma B (both u-ranges, incl. the `u>R⁴` tail) and §4 rechecked line by line
  in [D](../../data/z126/xreview/REVIEW_WILD3_OPUSD.md); written at proof-sketch density, no gap". In the label, name
  the analytic inputs precisely: "Mertens/Rankin and the elementary Landreau divisor bound for polynomials with ≤2 roots
  per prime power (§2)".
* **F2 (§2, `u>R⁴` paragraph).** Say explicitly that the Rankin/Cauchy blocks are taken **inside** `u>R⁴` (`t≥4log R`),
  so that the first Cauchy factor stays in the range where the moment is uniform in r. Also correct "Σ1/n≪(log R)/R" to
  "≪1/R"; the stronger bound is not needed.
* **F3 (optional, §0/§1).** Write "BLIND §§2–3 (method and row moment; the intervention law (5) and Lemma B are new
  here)".
* **F4 (notation).** k is used both as the `q^k` exponent in (4) and as `⌊(log R)^{1/4}⌋` in (8), and j both as the
  moment exponent in (3) and as the prime-power exponent in (4). Rename one of each.

## 7. Coverage and what was not checked

* **Line by line:** §1 in full, i.e. (3), (4), the tail, persistence, the start, the density 16/5 and (5); §2 in full,
  i.e. the row forms (7), the coprime reduction, the exponent ≥2 bound, both u-ranges, the root counts and uniformity
  of K; §4 in full, i.e. scheduling, activation, the hit bound, the re-bound, the choice of J, compactness and the
  valuation trick. §3 only for the donor identities and side conditions that §4 uses.
* **Not checked:**
  * §3's clean-scale PNT/Landau–Page paragraph, the squareness-fraction count and "Why the intercept matters"
    (reviewed by A/B/C);
  * §5 (by others, as instructed) and §6;
  * ET Prop 1.6/1.9 themselves, and the correspondence of the seven ET families with the z78 rows (Opus C checked it);
  * the BLIND §2 row counts for periods with `r^{≥2}`, beyond the generic moment;
  * any explicit constant or the size of K. K is absolute but astronomically large, which is harmless.
* **Replays.** Scratch `mktemp -d` (`/tmp/tmp.ILIyv1MYlZ/chk.py`), `ulimit -v 1000000`, `timeout 90`, one process,
  <10 s, `uv run --offline --no-project python`. The script checks:
  1. adversarial root counts of `F(Mt−1)/(M,F(−1))` in the four shapes (7): 1434 cases, max 2;
  2. the Euler-factor identity, exactly;
  3. the good-set arithmetic 5/16;
  4. the toy g-division mechanism;
  5. the coprime-pair reduction: 0 failures.

  These are sanity checks of algebra, not of the asymptotics.
