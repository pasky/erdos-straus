# REVIEW_PUSH_OPUSE — hostile cross-lab review of z132 PUSH at `cf719fe83`

Reviewer: Claude Opus (side agent z132-rpushe), reviewing Astra-authored work. Object:
`git show cf719fe83:notes/z132/PUSH.md`, i.e. the diff `f4b35986b..cf719fe83`: the new §0 Result (§5), the Label/Scope edits
and the new §5 (5.1–5.3). The diff contains no scripts or data. §1 (the Lemma, unchanged and unreviewed until now) was
re-checked because §5 rests on it entirely. §§2–4 were read only where §5 attaches to them.

**Verdict: ACCEPT-WITH-FIXES** (minor fixes only; nothing below changes a claim). **Triage NULL agreed.** I find no CLAIMED
proof and no major flaw.

## 1. What was checked and how

### 1.1 Lemma §1, line by line (the W=y case used by §5, plus the general statement)
* Competitor congruences. From `4Fav=4x≡p (k)`, multiplying `k|T+4Fa²z²` by v gives `vT+paz²≡0`. So II gives `k|v+az²`. In I
  use `py²≡4Gdy²≡−4G` (from `dy²≡−1`), which gives `k|y²v−4Gaz²`. ✓
* I equality: `y²Gd/(Fa)=4Gaz²` ⇒ `dy²=4Fa²z²` ⇒ `4|d` (y odd). So it is impossible when `4∤d`, the only case §5 uses. ✓
* Large a, `a≥k/(4GW²)`: then `Fv≤4CGW²` and `xy²≡−G (k)`. This gives I: `k|Fv²y⁴+4G²z²` (positive and below k by (2),
  excluded) and II: `k|Fv²y²−Gz²` (equality). Then `y'²|G` with `y'=y/(y,z)`, so `z≥W₂`. ✓
* **Large v, write-up gap (minor, F1).** In II the text uses `v≥k/(2y²)`, hence `Fa²≤4C²y⁴`, and then asserts that (2)
  forces equality in `k|Fa²z²y²−G`. That needs `4C²W²y⁶+G<k`. (2) gives this only when `y≤2GW`. That holds if `W=W₂`
  (`G≥s²`, so `4G²W₂²≥4s²y²`), but it can fail when `W=W₁<W₂`, e.g. at G=1 with `(y,t)≥3`. **The statement is still true.**
  In II, `v+az²≥k` gives `v≥k/2` or `a≥k/(2W²)≥k/(4GW²)`. In the first case `Fa²≤4C²` and (2) suffices. The I case is
  fine as written: there `|y²v−4Gaz²|≥k` even gives `v≥k/y²`.
* The minimizer exists: `F=G/s²`, `a=ds²`, `u=dsy` has `(u,x/F)=ds·(y,s)=ds²`, credit `Gd=x` and debt `y/s`. ✓
* Parametrization (3) at h=5 was re-derived: `k=4Gd−p=(5py²+m+y²)/(5m)=(py²+4G)/m` and `5k=1+dy²`. Also `k<p`, because
  `(m+y²)(5p+1)≤(2m−1)(5p+1)<10pm`. And `k≡3 (8)`, from `8|4Gd` and `p≡1 (8)`. ✓

### 1.2 §5.1 deterministic criterion: every line checked
* Every hard class is ≡1 mod 24, so `5p+1≡6 (24)`, `6|d`, `4∤d`, and `d/6` is odd. Also `y=3a` with `a≡1 (5)` odd gives
  `y²≡9 (20)`, so `G_y∈ℤ`. ✓
* `(G_y,y)=1`: a common prime divides `20G_y−y²=m`, and `m∤y` since `y<√m`. Note that `3|a` (e.g. a=21) is allowed and
  harmless. `3a|d` follows from `6a|d`. ✓
* Uniform (2): `C≤m/(2y²)` (from `x<p/2`, `k>py²/m`) and `G_y<m/10`. So LHS ≤ `.04m⁴y⁴+.04m²y²`. The ratio to k is at
  most `.04m⁵y²/p+.04m³/p<.08m⁶/p`. This is o(1) for `m≤p^.124`; it holds in fact for every `m≤p^{1/6−ε}`. ✓
* `a=(dy,d)=d`, so the gcd is exactly d. The k_y increase with y. `y|d` gives `y|x_{y′}` for every y′, so the arrows form a
  complete decreasing graph ending at 3 (a=1). ✓ The y=3 remark (`3∤G_3`, `4∤d`) is correct. ✓
* Tail option: `H≤16X+¼<17X<y` gives a strict decrease, the credit at `k₁` is `G_H d` with the same d, and `y|d` pays.
  `(H,G)=1` follows from `(H,m)=1` even for composite m. ✓ The §3 tail is pointwise at each large p satisfying (4), as
  THREE §0 claims, and it carries §§2–3's CONDITIONAL label. **I did not re-check §§2–3 themselves.**

### 1.3 §5.2: density, power gaps, exponent bookkeeping
* The modulus is `840·m·r₀·∏r_i ≤ 840Y^{.12+.053+j·.003/j}=840Y^.176`, inside the BV range. The prime ranges are
  disjoint (`r_i≤Y^.003<Y^.052<r₀≤Y^.053<Y^.119<m`), so each modulus determines its tuple once, given unordered sets. ✓
* The masses are `(1/8)log(.12/.119)`, `(1/4)log(.053/.052)` and `((1/4)log 1.5)^j/j!`, all positive constants. Repeats
  cost `O(Y^{−.002/j})`. Each p has `O_j(1)` tuples, because at most about 500j prime factors of `5p+1` exceed
  `Y^{.002/j}`. So incidences are `≫_j π_class` and the proportion is positive. ✓
* Small primes. The mean of `#{r|5p+1: 7<r≤Z₈}` is `log log Z₈+O(1)=w₀−8log w₀+O(1)`. For `r≡2 (5)` it is about `w₀/4`.
  The variance is `Σ1/(r−1)−Σ1/(r−1)²+o(1)=O(w₀)`: the moduli `840rs≤840Z₈²=Y^{o(1)}` are within BV, with two copies
  each. The mean of `Σlog r` is `≍log Z₈`, so Markov gives `P(>log Z₇)=O(1/w₀)`. ✓ The excluded r≤7 are exactly the primes
  fixed by the class mod 840. ✓
* Correction trick. The powers `2^c` for c=0..3 are `1,2,4,3 (5)`, so the correction exists and is unique. B determines
  its subset by factorization, which gives `2^{(1+o(1))w₀}` distinct B, each `≤Z₇`. ✓ The `Z_i` lie below `r_i`, r₀ and m,
  so the sets are disjoint and `a|d/6`. ✓
* Ranges. `y≥3Y^.052>p^.051` and `y≤3Y^{.056}Z₇<p^.057`. Also `y<√m` (`√m>Y^.0595`) and `y>17X`. (4) holds automatically,
  since `1024(2Y)^.1<Y^.119` and `m≤p^.124`. Gaps: `min(group i+1)/max(group i) ≥ r_{i+1}/Z₇ ≥ Y^{.002/j−o(1)} ≥ p^{.001/j}`. ✓
* "This count of debts": each group has `2^{(1+o(1))w₀}` debts, and the total is (j+1) times that. ✓ (wording, F4)
* "Imposed with probability → 1": the density is at least `c_j−o(1)`. ✓

### 1.4 §5.3: almost all
* The mean for m in `(Z₃,Z₂]` with `m≡11 (20)` is `(1/8)log(w₀³/w₀²)=(1/8)log w₀→∞`. For `r₀` in `(2Z₅,Z₄]` with
  `r₀≡1 (5)` it is `≈(1/4)log w₀`. The variance is ≍ mean, so Chebyshev gives `P(none)=O(1/log w₀)→0`. ✓
* `3Z₄Z₇<√Z₃` ✓. `m≤Z₂≪p^.124` and `m>11` ✓.
* The p-lower bound: `f(t)=t/(log t)⁵` has `f′≤1`, so `exp f(log p)≤exp(f(U)+log2)=2Z₅<y`. ✓
* The count is `2^{(1+o(1))w₀}=(log p)^{log2+o(1)}`, so the stated lower bound `(log p)^{log 2−o(1)}` holds. ✓

### 1.5 Comparison and priority sentences (§5 intro)
RELAY §0: on almost all `p≡1 (4)`, every arrow `D→h` on `[1,(log H)^α]`, α<3, including h=1. RANK §0 (§§4–7): any fixed
number of power drops with a power-saving exceptional set. PUSH's description of both is accurate, and the claimed
distinctions are honest and modest: a common actual gcd, and debts beyond every polylog. External priority was not checked.

## 2. Replays (scratch `mktemp -d`, one process, ≤1 GB, <90 s each; pure Python, no scripts committed)
Brute force of the unrestricted minimum over **all** `F|x`, `a|x/F`, `z≤y` with `(z,v)=1`, both T:
* **§5.1 family:** 110 instances with m∈{11,31,71,131}, y=3, p from 10⁴ to 2·10¹⁰. 60 of them satisfy (2), with **0
  violations**. In every instance, including the 50 where (2) fails, the minimum is y and is attained at full credit by II.
* **y=33 (a=11, m=1091):** 6 instances at p≈10¹⁶ (where (2) fails) and 4 at p≈10¹⁹ (where (2) holds). The minimum is 33
  with a full-credit II witness in all of them, so 0 violations.
* **Generic Lemma via (3):** 1,633 instances satisfying (2), with random h<40, G≤5, odd y≤15 and composite m allowed.
  They include 410 with `4|d` and 88 with `W<y`. **0 violations.**
* **Gap case of F1:** 22 instances with `W=W₁<W₂` and `y>2GW` under (2). **0 violations**, as the repaired proof predicts.
* Identities asserted per instance: `x=G_y d`, `k≡3 (4)`, `0<k<p`, `k|1+dy²`, `6|d`, `4∤d`.

**Not checked:** §§2–3 (MESH/THREE/SIDESTEP stack, the GRH supply in (5)) and §4 beyond what §5 reuses. The asymptotic
§§5.2–5.3 statements cannot be tested numerically, because `Z₈≈1` at any reachable Y; they were checked by hand only.
Novelty against external literature was not checked.

## 3. Required fixes (by location)
* **F1 (§1 proof, "Otherwise in I, and always in II…", the large-v paragraph):** in II use `v≥k/2` or `a≥k/(2W²)`. That
  gives `Fa²≤4C²`, which (2) covers. As written, the II large-v step needs `y≤2GW`, which can fail when `W=W₁<W₂`. The
  statement is unaffected, and so are §§2,5, where `4∤d`.
* **F2 (§0 Label, §5):** name what is actually used: the §1 Lemma (elementary), Mertens in fixed progressions,
  Chebyshev/Markov, and the explicit level `≤840Y^.176` for BV. Also add "ineffective; constant depends on j" for §5.2.
* **F3 (§5.1, "sterile by the debt-one test"):** spell this out. The minimum at `x_y` is y≥3, so there is no debt-one lift
  and no ES solution at `x_y` via CHARGE §3. Optional: the restriction `11<m` is unnecessary (m=11 also works), so drop it
  or justify it.
* **F4 (§5.2, "while keeping this count of debts"):** say "each of the j+1 groups has `2^{(1+o(1))log log p}` debts".
* **F5 (§0 Review line):** record this review.

## 4. Assessment
§5 is correct. It is a clean elementary observation: a single prime `m|5p+1`, `m≡11 (20)`, locks every `y=3a`, `a|d/6`,
`a≡1 (5)`, `y<√m`, as a full-credit II minimum with common gcd d. The density statements are routine BV/second-moment
bookkeeping, and I found them correct. The result is weaker in scope than RELAY (fewer debts) and in strength than RANK
(multiple rather than exact credit, positive proportion only), as the note itself says. It gives no descent, no payment
of the terminal debt and nothing about ES. Triage NULL; STATUS delta none.
