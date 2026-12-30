# Hostile cross-lab review: z133 DIFFERENCE (Opus, of Astra work)

Object: `notes/z133/DIFFERENCE.md` at `44a4ed011`. The diff `64dabdfcc..44a4ed011` is that one file (139 lines). It has no
scripts or data.
Reviewer: Claude Opus (side agent z133-rdifference). Independent of the author's lab.

**Verdict: ACCEPT-WITH-FIXES.** The fixes are minor and concern form and labels. I found no mathematical error in §§1–3. This is
**not** a claimed proof of ES and does not need an alert. Triage: **BARRIER-SCOPED** (agree), one line in FRONTIER §6. STATUS
delta: none (agree).

## 1. What was checked, and how

### Symbolic replay (sympy, scratch dir from `mktemp -d`, under 10 s)
I treated `V_i=(p+D_i c²)/n_i` as rational functions and verified that each of the following is identically zero:
* `k_i=V_i+D_ic²` and `n_ik_i=p+4e_iD_i²c²` (§1);
* identity (2);
* both forms of `k*` in (3), and `4/p=1/x*+k*/(px*)`;
* all three identities of (4): `Qk*=bp+A`, `Q+b=4S`, `bx*=Sk*−A/4`;
* `n₂−n₁=4jH`;
* `b−dn₁=4d₂jH` and `W−(e₁−e₂)n₁=4e₁jH`, which give the reductions modulo H used for (9);
* the exact formula (10), `T=W₀+hc²/(n₁n₂)` with `n₁=jt−1`, `n₂=j(t+h)−1`;
* `M_i=4e_iV_i−c²`.

### Numerical replay of the split criterion (§1, last bullet)
I compared a brute-force search for `k/(px)=1/y+1/z` against the I/II divisor criterion (`k|a+v` or `k|pa+v`, `av|x`).
* Range: all primes `p≡1 mod 4` below 400, and 60 values of x above `(p+1)/4` for each, kept when `(px,k)=1`.
* Result: 2157 instances, 319 of them splittable, **0 mismatches**.

### Hand checks, line by line
**§1.**
* `0<k_i<p`.
* `(n_i,c)=(V_i,c)=1`.
* The Type II reading `gcd(u_i,x_i/G_i)=D_i`.
* The non-unit-fraction claim from squarefree e.
* The weights are unique up to scaling.
* The degenerate case `D₁=D₂` collapses to a single term.
* `g=(n₁,n₂)|e₁−e₂`, and hence `H≠0`.
* The `b≠0` argument, including the derived equation `(16j²e₁e₂−g²)d₁=4je₂+g`. Both signs of the bracket lead to contradictions.
* The size bounds `|A|≤X^{5+o(1)}`, `|b|≤X^{2+o(1)}`, `|Q|≤X^{3+o(1)}`.
* `k*,x*≠0`, because `p∤A`.
* `e₁V₁=e₂V₂` is impossible, since it would force `x*=0`.
* "Keep second summand" is impossible: `(bp+A,p)=1` and `|bp+A|≥p/2>|Q|`.
* "Keep first summand": `p∤x*` and `(px*,k*)=1`. The split cases are exactly I and II, because `p²∤px*`.

**§2.**
* b and Q have the same sign. `k≥X^{17−o(1)}`. `|b|x/k≤|S|+|A|/4k≪|b|+|Q|`.
* **II:** `k|p+4Fv²` follows from `p≡4Fav` and `a≡−v (mod k)`. Then `k|A−4bFv²`, with
  `|·|≤X^{6+o(1)}<k`, which gives (5). `R|x²`, `(R,k)=1` and `b(x+R)=Sk` give `R|S²`, and then (7).
* **I:**
  * `k|bv−Aa` holds.
  * In the branch `v≥k/2|b|`: `k|1+4Fa²≤X^{6+o(1)}`.
  * In the branch `a≥k/2|A|`: `k|p²+4Fv²`, then `k|A²+4b²Fv²≤X^{16+o(1)}<X^{17−o(1)}`. The margin is thin but valid.
  * Together these give (6). `(A/g,k)=1` then gives (8).
* **(9):**
  * `(H,n₁)|g|Δ`.
  * `(H,d)|Δ`, because d has no common prime with d₁.
  * `(H,d₁)|e₂` and `(H,d₂)|e₁`.
  * `(H,b)` and `(H,W)` both divide `Δ²`.
  * Hence (7) gives `|H|≤Δ²·e₁e₂·Δ⁴` and (8) gives `|H|≤Δ³`. Both are `≤E⁸`. Correct.
* Necessity never divides by b modulo k. This is correct, and the note says so.

**§3 (square sieve and van der Corput).**
* **The variables.** The reparametrisation `t=4e₁d₁`, `h=4H` is correct. T is integral because `n_i≡−1 mod j`. Fixing `(e,h,u)` determines c from `(j,t)`, so (11) is a correct necessary condition. The right-hand side of (11) is integral. The longer variable satisfies `M≥X^{.49}`.
* **The derivative formulas.** The formulas in t and in j are correct; I re-derived them from `e₁t/(jt−1)=e₁/j+e₁/(j²(t−1/j))` and `=e₁/(j−1/t)`.
* **Leading term of the brackets.** Both brackets are `(e₁−e₂)/y^{m+1}(1+O(E⁹/y))`. This needs `e₁≠e₂`, which is correctly put in scope. In the j-variable the bracket would degenerate if `e₁=e₂`. Over a dyad the extreme magnitudes have ratio at most `2^{43}`.
* **The choice of m.** It puts `f^{(m)}` in `[M^{−1.55},M^{−.45}]`. The `i D^{m−1}` and `X^{o(1)}` factors are absorbed because `a≥.49`.
* **Differencing and the second derivative test.** After `m−2≤40` differencings with shifts `≤M^{.002}`, the second derivative lies in `[M^{−1.55},M^{−.37}]`. The second-derivative test then saves `M^{.18}`. Since `λ^{−1/2}≤M^{.775}`, the term `1/√λ` is harmless.
* **Iteration and Erdős–Turán.** The iterated Weyl–vdC bound gives `M^{1−.002/2^{40}}`. Erdős–Turán then works because `.49·.002/2^{40}≈8.9·10^{−16}>ν=10^{−18}`.
* **Units and correlations.** `n₁n₂` is a unit off `O(M/r+1)` values of y: each linear factor is either nonconstant or ≡−1 when r divides its coefficient. CRT makes the mean of the centred product zero under uniform floor residues. The cost of approximation is `D²MX^{−ν}=MX^{4β−ν}≤MX^{−β}`.
* **The diagonal and the final count.** The diagonal costs `M/P`. Each square contributes `≥((r−1)/2r)²≥1/9`. Factors of h in the band are `O(1)` primes; in fact none once `log h=o(β log X)`. The total is `X^{1−β+o(1)}`, so `X^{1−10^{−21}}` is correct.

**§4 inputs (spot check of HUB §5 only).**
* HUB primes lie in the classes `{1,121,…} mod 840`, so `p≡1 mod 4` holds.
* `b∈(X,2X)`, `s≤L^{.362}` and `n=4bs−1` give `X/L≤n≤8XL`.
* `c∈(XL^{−.0002},2XL^{−.0002})` gives `1<c≤2X`.
* The lift `G=e`, `u=(bs/e)c`, `k=(p+4Gu²)/n_s` matches (1) with `D=bs/e`. V is then automatically integral.
* The bound `E=exp(O(L^τ log L))=X^{o(1)}` holds.
* **Cauchy–Schwarz.** `Σm_c(m_c−1)≥(XL^{.09})²/(XL^{−.0002})−XL^{.09}` matches the stated pair count.
* **One realisation per `(c,e)`.** This forces `e₁≠e₂` within each pair, and the projection is injective.

### Not checked
* HUB §5's count `≥XL^{.09}` and its inputs: GRH, CORREL/Hughes, COVER, CHARGE §3 minimality. I did not check FREE §2, TAIL §7 or PAIR as sources; I only checked them for consistency of attribution.
* Numerical onset. With `τ=1−10^{−7}`, the `X^{o(1)}` losses from `E^{O(1)}` beat `X^{10^{−20}}` only for astronomically large p. The scope already disclaims any onset.
* Priority.
* There was no numeric test of §3 at scale, which is infeasible since `X=p^{.05}`.

## 2. Challenges and debate

1. **Is the lock genuine, or vacuous?** It is genuine. `H=(B₂−B₁)/(D₁,D₂)` is typically of order X, and (9) forces it below `E⁸`.
   The heuristic true count of tuples meeting (1) and (9) is `X^{o(1)}`: per `(j,t)` the chance of a c is about `X/(n₁n₂)`. So
   the lemma's `X^{1−10^{−21}}` is far from the truth but correct, and the note calls it intentionally small. The trivial
   bound is `X^{1+o(1)}`, so the saving is real.
2. **There is a stronger, elementary consequence the note omits (optional improvement, not an error).**
   * Claim: `W≠0`. If `e₁n₂=e₂n₁`, write `n_i=gm_i` with `(m₁,m₂)=1`. Then `m₁|e₁`, so `n₁≤gE≤E²<X/L`.
   * Hence (8), `jc²H|gW`, gives `c²≤g|W|≤X^{1+o(1)}`. So **case I is empty unless `c≤X^{1/2+o(1)}`**.
   * In the HUB population (`c≍XL^{−.0002}`) only case II can occur.
   * The factor `c²` in (7) is also discarded in (9). `c²|bd₁d₂W²` is a further strong restriction, which might allow a sharper or more elementary count.
   * Worth one sentence; it does not change the triage.
3. **The degenerate cases (identity exceptions).** All are handled or impossible:
   * `D₁=D₂`: collapses to one term.
   * `e₁=e₂`: out of scope. HUB pairs avoid it by having one realisation per `(c,e)`.
   * `e₁V₁=e₂V₂`, `b=0`, `H=0`, `A=0`, and `W=0` (see item 2): all impossible.
   * `k*≤0`: excluded by hypothesis.
   * `x*∉ℤ`: kills the "keep first summand" route.
   * "Keep second summand": always impossible.

   Nothing in the scope hides an exception.
4. **What "saves a power" is measured against.** In §0 and §3 the saving is relative to the trivial `X^{1+o(1)}` and is
   unconditional. The barrier reading in §4 ("negligible deletion") needs the population lower bound `XL^{.18}`. That bound comes
   from HUB and is **conditional** on Dirichlet GRH and the Hughes adaptation. The §0 Label says "relative to HUB §5 and its §0
   inputs, including Dirichlet GRH", which is honest but buried.
5. **The concluding sentence of §4.** It is correctly scoped: a sparsity result for one construction's necessary condition, not
   a statement that the pairs fail. It is consistent with the B2/B3 framing. It is fair that the note does not claim that
   discarded pairs fail to pay.
6. **The falsifier screens F1–F4.** They are adequate. §§1–3 are a non-positivity counting statement. Primality is used only
   for the units at p, and the split type is used in §4.

## 3. Required fixes, by location

1. **§0, Label.** Use AGENTS labels per part. §§1–3: PROVED, relative only to the classical vdC, Erdős–Turán and PNT; §§1–2 are
   elementary. §4: **CONDITIONAL** on HUB §5, that is on Dirichlet GRH, the CORREL/Hughes adaptation (unrefereed) and HUB's other
   inputs. Also state in Result that the "power saving" is measured against the trivial `X^{1+o(1)}`.
2. **§2, the sufficiency paragraph** ("In II put `v=(R,x)` … only when integral; more generally …"). Rewrite it cleanly:
   * Prime by prime, take `ν=max(0,ρ−ξ)` and `f=ρ−2ν`, which gives `R=Fv²` with `Fv|x`.
   * The test is `k|p+4R` (resp. `k|pa+v`). It reduces to (5)/(6) only when `(b,k)=1`.

   The current text proposes two decompositions in a row and is confusing. The math (`v=R/(R,x)`) is correct.
3. **§3.**
   * "`3≤m≤42`": the actual range is `19≤m≤41`. Harmless, but tidy it.
   * State that the progressions have length about `M/D`. The bound `≪M^{1−.002/2^{40}}`, normalised by `2M`, still saves
     `M^{−.002/2^{40}}D≪X^{−8.8·10^{−16}}` against that length.
4. **§4, "The hypotheses (1) hold."** Add the one-line justification:
   * HUB `b∈(X,2X)`, `s≤L^{.362}`, `n=4bs−1`, `D=bs/e`;
   * HUB's classes mod 840 give `p≡1 mod 4`;
   * `c<2XL^{−.0002}`.
5. **Optional, recommended.** Add item 2 of §2 above: case I is empty for `c>X^{1/2+o(1)}`, and the `c²` factor is unused. Add
   that the true count is heuristically `X^{o(1)}`.

## 4. Triage recommendation
* **BARRIER-SCOPED.** Add one FRONTIER §6 line: the same-debt signed cancellation, completed by keeping a summand, needs
  `|B₂−B₁|/(D₁,D₂)≤E⁸`. Such pairs are `O(X^{1−10^{−21}})` at each p (PROVED, unconditional). They are negligible against HUB's
  conditional `XL^{.18}` pairs.
* WAVES line only otherwise. STATUS: none.
