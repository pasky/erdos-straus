# Hostile cross-lab review: z133 REFRESH (Opus, independent)

Object: `notes/z133/REFRESH.md` at `d1473cfc5` (diff `64dabdfcc..d1473cfc5`: only this 178-line note; no scripts or data).
Base for inherited inputs: `64dabdfcc` (z132 SMOOTH, QUADRATIC; z131 MESH, MANY §5, INTERSECT §6, SIDESTEP §5).
Reviewer: Claude Opus (cross-lab, the author is Astra). Scope of the review: §§0–4 line by line, with emphasis on growing r,
hidden fixed-r constants, the induction and the cut rule.

**Verdict: ACCEPT-WITH-FIXES** (as a CONDITIONAL result; Triage NULL and STATUS delta none confirmed). I found no
mathematical error in the deduction at the level of a careful sketch. The required fixes are about framing and wording,
not substance: (R1) the diagonal baseline is missing, (R2) one §0 phrase overclaims, (R3) the cut rule's list is ambiguous.
No CLAIMED proof, and no major flaw.

## 1. What the note claims, restated

The note's conditional inputs are (Q) or (A′)+(B), plus the inherited z131/z132 stack. Under these, at every sufficiently
large prescribed prime p (with w=log log p, τ=log log w, and no effective onset) there is a chain of r=⌊.009 log w/τ⌋ strict
drops between unrestricted Type II minima. The first drop is by a factor >4; every later one is by a factor
>exp(w^.98)/2. At each step any fraction ≥exp(−T_i) of parents and of offers may be discarded adversarially. The total log
decrease is r·w^.98=o(w), so there is no payment, no debt one and no ES. The note says all of this, except as noted in R1–R2.

## 2. Line-by-line checks

### §1 Arithmetic
* **Lift (2).** Multiplying the numerator by 4g gives `4gp+16A²c²≡F_g(c)≡0 mod n`, and `(4g,n)=1` because g|A. Then
  `p+k=4A(p+(A/g)c²)/n`, which gives `x=AV` and `D₀=(A/g)(c,V)=A/g`, since a common prime of c and V would have to divide
  p. Credit A and debt c follow, and `k≡3 mod 4` holds because p≡1 mod 8. **Hand-checked, and replayed:** 754 random toy
  lifts at 40 primes p≡{1,121,…} mod 840 near 10⁷ all satisfy integrality, k≡3 (4), g|x, credit = A and debt = c. All
  failures occurred only when k≥p, which is outside the regime `Gu²≤p^{.2+o(1)}` that the note uses. The launch identity
  `t x₀=p(t+1)/4+H²` and `(H,x₀)=1` are correct.
* **Size bounds.** `8X<H≤16X` (from m=4H−1∈(32X,64X]), `H/b₁>4`, `k≥p^{.95−o(1)}`, `x/k≤p^{.05+o(1)}`, `Gu²≤p^{.2+o(1)}`.
  These are correct. The CHARGE §3 lock is inherited and was not re-audited.

### §2 Scales (all checked; uniform in 2≤i≤r)
* `T_{i−1}=σ_i/τ`, `σ_i=o(T_i)` (ratio 1/τ), `δ_{i−1}=δ_i/τ`, `(i−1)w^.98=o(σ_i)` (ratio ≤(i−1)/τ^{2i−3}), and
  `σ_i≥τw^.98` for i≥2. All are correct.
* `τ^{2r}=w^{.018 log τ/τ}=w^{o(1)}` and `(100 log w)^r=w^{.009(1+log 100/τ)}`, so `d_{i−1}≥w^{.9808−o(1)}` and
  `T_r=w^{.98+o(1)}`. These are correct asymptotically. **Replayed (log-space script):** the asymptotic margin is
  w^{.0008}, but the o(1) losses are ≈`(.041+.018 log τ)/τ` in the exponent. So `d_{r−1}>T_r` first holds only at
  τ=log log w ≳170. At log w=10⁸ the ratio is still `w^{−.0043}`. This is not an error, because the note asserts no
  effective onset and only ratios →∞. It does mean that "eventually" here is a quadruple exponential (see S2).
* `log E≤d_i(2 log w+log 2)≤.021 d_{i−1}`: correct. `log D≪w^.9898 log w=o(wδ_i)` has margin w^{.0002}.
  **Replayed:** (12) at i=2 needs log w≳5·10⁴.
* `S=L^{log 2+o(1)}<L`, `B_i≈wδ_i²/2≤T_i`, and `η,1/(hw)=o(δ_i)`: correct.
* **(Q)⇒(A′),(B).** `log P∈[L e^{−2w^.98}, 2wL e^{−w^.98}]`, so `Q≍X_{i−1}S/P∈[X/Z, X L^{−20000}]`. K (k₀≤4DS^n plus
  ≤100nw marks, with `log k₀≲.7w^{1.1}`) and EW (≤2w^.985 primes) are ≤Z. Summing (Q) over the WΛ(W) classes gives a
  relative error of O(L^{−999}) in (A′), where the main terms cancel. This is correct. (A′) is formally **weaker** than
  QUADRATIC (A): fewer primes (2w^.985 instead of 2w^.99) and a larger error (exp(−w^.985) instead of exp(−w^.99)). It is
  still open, and the note labels it so.
* **H(P)≪M(P) via the grid lemma.** `2^J δ_arc≍exp(σ_i)X/X_{i−1}∈[exp(σ_i),exp(σ_i+o(σ_i))]`, which is ≥exp(.7σ_i)
  after rounding. `m=2⌈Cw/σ_i⌉` has m²=o(w) because σ_i≫w^.5. The d≥1000w/σ_i branch gives exp(−700w), the Sperner
  branch is unchanged, and `mσ_i/C≤3w`. All of this is correct. Centring the dyad at X_{i−1} makes the dyad count and the
  P-ratios absolute.

### §3 Concentration (the new ingredient)
* `z(y−1)≥𝒟(y)` for z=log y (y≥1) and for z=y−1 (y<1): proved by hand. **Replayed** on [0,200]: min difference = 0
  (equality at y=0,1). `z²e^{|z|/2}≪𝒟(y)` holds with sup ratio ≈2.09 (grid on [0,200] plus large-y spot values). The
  note's justification ("Taylor at 1, comparison at infinity") omits the y∈[0,1) piece. That piece is true by continuity
  with 𝒟(0)=1 (minor fix, S3).
* `Z_c≥G_*−O(w^.4 log w)≥G_*/2` since `G_*≥.001w^.98`. The MGF is `log 𝔼e^{sZ}≤∑θ(sz)²e^{s|z|}/2≤Cs²G_*`, and the
  cosh/power-series step gives `𝔼Z^{2k}≤(C′kG)^k` at `s=√(k/G)≤1/2`, because `k_*/G_*≤1000/√τ`. Markov then gives
  `(4000C′/√τ)^{k_*}=exp(−Ω(k_* log τ))`. The tail convention z≡1, G_*=90w works because #hits off P minus mass is ≥97w.
  All correct.
* **(A′) expansion.** U has ≤2k_*≤w^{.98+o(1)}≤2w^.985 primes, and the absolute-coefficient sum is exp(O(k_* log w)) with
  `k_* log w≤.5w^.985`. **Replayed:** this holds from log w≳10⁴. The model expectation equals ∑coef·Λ(U) because the
  Bernoulli laws are independent and Λ is multiplicative. Correct.
* `k_* log τ/σ_i=√τ log τ→∞`. The bad count therefore beats (11)'s −O(σ_i) and +O(w^.98). Correct.
* (5) lower bound: Jensen gives `|ȳ−1|≤√(.002)δ≈.045δ`, and the tangent at 2 gives coefficient ≈.662>.55. The upper
  bound has an absolute constant. Correct, and this is what lets C₀ stay fixed.
* The design point checks out: QUADRATIC's regular-profile test needs `σ_i/log w≪k≪T_i/(log w)^4`, which is impossible
  when T_i/σ_i=τ. The log-weighted one-sided test removes the (log w)^4 loss. This is the genuine technical content.

### §4 Induction and growing r
* **Reset invariant.** The inverse step produces a lower bound `(X_i/E)exp(−wI′−3T_i)` whose deficit is independent of the
  incoming deficit, which enters only once as `(C₁+2)T_{i−1}=o(σ_i)`. I checked the Hölder algebra: `M^{n−1}≥N_u^n/∑K^n`
  gives `M≥(X/E)exp(−(n/(n−1))(wI′+B_i+O(σ_i+w^.96)))`, where D^n cancels. The low-multiplicity branch uses
  `w(I′−I)≥.5wδ_i>log D`, which needs `C₀/τ<.05`. C₀ comes from launch and (5) and is absolute; C₁≥3. **No accumulation
  over steps:** all estimates are deterministic at the fixed p, and every "eventually" is a condition on τ or w alone.
* **Hidden fixed-r constants.** I traced every `O_r` / `≍_r` in the inherited proofs:
  * SMOOTH (2) O(w^{α_i}) is replaced by the explicit C₁T_i.
  * The QUADRATIC dyad count O_r(1), `≍_r` in the grid lemma, P-ratios and pivot intervals O_r(1+n!) are made absolute by
    centring at X_{i−1}.
  * SMOOTH §4 `n<32X_iS` is replaced by `X_i/(En)≫2^{−J}e^{σ_i−w^.98}`.
  * SMOOTH §5 r-dependent constants are not used on the (A′)/(B) route.
  * The INTERSECT (9)/SIDESTEP (4) applications sit in fixed windows: x∈[p^.049,p^.051], modulus 4suD≤L³, and the P window
    from SMOOTH (5) is unchanged.

  None of these depends on i, so I found no hidden fixed-r dependence. Hughes/INTERSECT uniformity is used only at these
  fixed scales, once per step. No uniformity in r of the Hughes internals is claimed or needed, and the note does not
  invoke CM packets.
* **Spacing at σ_i<w^.982.** SMOOTH assumed σ_i≥w^.982, whereas here σ_2=τw^.98. I re-derived MANY §5:
  * `δ/ξ≈33w^{−.08}/τ≤w^{−.04}`;
  * the initial successes needed are ≤J−d_sp/8;
  * `log(m′/l)≤.02 log w+O(1)`.

  The binomial bound therefore still gives `exp(−Ω(σ_i log w))`, and the note's ".02" claim is correct.
  Fit: `X_i/(En)≥2^{−J}e^{σ_i−w^.98}/8≥2^{−J}e^{σ_i/2}`.
* **Cut robustness.** This is sound because (9) is an exception bound over the whole profile population for each fixed
  (t,f,D,E), and the inverse bounds (6) and (13) are upper bounds over all tuples. Adversarial cuts, and choosing D_{i+1}
  after the cut, therefore change only the lower bound, by `exp(−2T_{i−1})`. An adversary cannot steer the kept c into
  nongood profiles or crowding, since both are bounded over all c.

## 3. Required fixes
* **R1 (§0 Result/Scope; framing; required).** State the diagonal baseline. SMOOTH and QUADRATIC already give r drops for
  each fixed r at all p≥p₀(r) under the same kind of hypothesis. Taking r(p)=max{r: p₀(r)≤p} therefore already yields
  *some* unbounded number of drops, at an unspecified rate. REFRESH's actual additions are:
  * an explicit growth rate ⌊.009 log w/τ⌋, still with an ineffective onset;
  * constants uniform in i;
  * drops by a factor of exp(w^.98)/2 instead of 2–8;
  * robustness to exp(−T_i) cuts;
  * the log-weighted §3 test.

  Without this, "the number of drops can be taken to grow" reads as new by itself.
* **R2 (§0 Result).** "an arbitrarily small specified fraction" is false as written. The allowed fraction is ≥exp(−T_i),
  with T_i=w^{.98+o(1)}. Replace the phrase with that bound.
* **R3 (§1 cut rule).** "a list of … offers (s,g) satisfying (2)" must mean the **structured** offers of §4:
  * S/2<s≤S with ω(s)≤w^.7;
  * g|D_i;
  * 4bs−1=Pq with P profiled at quota j and q prime >X^{1/w²};
  * at least one c∈V_{i+1} with D_{i+1}|c.

  If the cut ranged over all (s,g) satisfying (2), the kept tuples could fall outside the class counted in the inverse step.

## 4. Recommended (non-blocking)
* **S1 (§2).** Replace "marking at most 100w per tag in total on average" with "at most 100w marks for one tag, 100n_*w in
  total for n_* tags" (as in QUADRATIC §1). Also say that (A′) is weaker than QUADRATIC (A).
* **S2 (§0 Scope or §2).** Record the onset scale. `d_{i−1}≫T_i` has margin w^{.0008} against o(1) losses of
  ≈(.041+.018 log τ)/τ, so it takes effect only for log log w≳170. (12) needs log w≳5·10⁴, and r≥3 needs log w≳3·10³.
  Optionally use a smaller constant than .009, or shrink the bank by (log w)^{1+ε}, to get clean margins.
* **S3 (§3).** Add the y∈[0,1) case to "z²e^{|z|/2}≪𝒟(y)".

## 5. Coverage and what was not checked
* **Checked:**
  * §§0–4 line by line, and the §2 scale display;
  * the §3 moment/Markov chain;
  * §4 forward/inverse bookkeeping, Hölder exponents, the reset of C₀ and C₁, cut robustness and adaptive bank choice;
  * the spacing re-derivation at the new σ range;
  * (Q)⇒(A′),(B) ranges;
  * the lift arithmetic.
* **Replayed** (uv, ulimit, <90 s, mktemp dir): the pointwise inequalities in §3, the Jensen constant, log-space onsets of
  the scale comparisons, and 754 toy lifts.
* **Not checked:**
  * the internals of MESH launch, MANY §§3–4, SIDESTEP/INTERSECT, Hughes, GRH inputs, the CHARGE lock, the QUADRATIC §3
    positive q-mark expansion and the §5 matrix bound (7). These were taken at their interfaces after confirming that
    their parameters sit in the stated windows;
  * any proof of (Q), (A′) or (B);
  * priority.
* **Falsifier screens F1–F4:** inherited and consistent. No prediction at the listed integers.

Triage: NULL agreed. STATUS delta none agreed. At most a one-line FRONTIER §7 note on the iteration question, and only
after R1.
