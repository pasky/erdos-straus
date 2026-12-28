# REVIEW_BACK_OPUS — hostile cross-model review of z122 BACK at `d8566614b`

Reviewer: Claude Opus (cross-lab; the author is Astra). Object: `notes/z122/BACK.md` at `d8566614b`. The diff `b417d43b5..d8566614b`
touches only that note: no scripts or data were committed, so there was no author engine to replay. The inputs cited from PIVOT §7,
REM §1 and ESCAPE §1 were taken as cited. Only the identities BACK actually uses were re-derived here.

**Verdict: ACCEPT-WITH-FIXES.** §§1–5 check out line by line, and the main theorem (§2) is PROVED as stated, as an almost-all
statement with unspecified constants. There is one false intermediate assertion in §6. The result (14) survives it, but the proof
must be repaired (fix R1). The §0 wording also needs quantifiers (R2). No CLAIMED proof of ES. No major flaw.
**Triage:** BARRIER-SCOPED, agreed. STATUS delta: none. One FRONTIER §6 line, merged into the existing REM/PIVOT reset line.

## 1. Line-by-line checks (all PASS unless stated)

**§1 reverse test.**
* The step identity holds: `q′u′=4qu−q/v=pt′+w′`.
* The forward direction holds. `aj=q≡−1 (g)` and `Nj≡k (g)` with `N≡−1 (g)` give `ak≡1 (g)`, hence `(k,g)=1`. So
  lcm`(4g,4k)=4gk`.
* `N=4ua−δ` gives the last class.
* Converse: `w=qu−pt=(jN+jδ−gp)/4=(δj+k)/4`, `r=vk`, `v′=(N+1)/(4k)=gD`, `s′=kD`, `r′=1`. So
  `p=4Djk−(j+k)/g` and the Type II identity follows.
* The least-v test `(v−1)k<δj` and the identity `16w²=(δj+k)²` hold.
* Cheap overlap: the intersection modulus `4(a,gk)=4d` (since `(a,g)=1`) holds, and so does the compatibility `δ≡1 (4d)`.
  After one step `u` and `v` are odd (`u=q_{i−1}/a_{i−1}`, `v|q`). Then `N≡4−δ (8)` forces `δ≡5 (8)`, hence `δ≥4d+1` and
  `a/d>4v`.
* The asymmetric Type I variant holds: `aj≡−1 (g)` from `ak≡p`, `pj≡−k`. The 4/p identity holds, and `(N,k)|(k,gp)=1` gives
  `k|j+g` when `k<p`.
* F1 Jacobi: `(p/N)=−(gk/N)` and `(ℓ/N)=+1` for every prime `ℓ|gk`, using `N≡−1` mod `4ℓ` and mod 16.

**§3 growth.** I re-derived each inequality, including the ones the note leaves implicit:
* `Z_{i+1}>v_iZ_i/4` from `r_i<4w_i`;
* `4u_iv_i−1>pt_i/w_i` from `q_i<4v_iw_i`;
* `v_{i+1}>4t_iZ_iZ_{i+1}` and `Z_{i+2}>t_iZ_iZ_{i+1}²`;
* `Z_3>4t₀` and `log Z_i≥2^{i−3}log(4t₀)`;
* (5) via `u_iv_i/w_i>4t_iZ_i²` and `q_{i+1}≥3a_iu_i` (`δ_i≤a_i`);
* `a_{i+1}≥v_{i+1}>a_i`, which is what "a_i≥a_{i−1}" in (6) needs (`t_i≥4` for `i≥1`);
* the product bound by telescoping `v_j<4Z_{j+1}/Z_j`;
* (6), which in fact holds with an extra factor `t_i`.

The progression recursion holds. `q_{i+1}=4a_iu_i−δ_i` depends only on `u_i`, and `u_{i+1}=q_i/a_i` only on `q_i`, so independence
is exact. This gives `P_{i+1}Q_{i+1}=4n_iP_iQ_i` and `b_i|S_i` (odd `a_i`). For (6), `a_{i+1}=b_{i+1}n_{i+1}≤S_in_in_{i+1}`. The
inherited part is genuinely paid for: carrying a large factor through a reset does not escape (6).

For (7), `Z_{J−4}≤Z_J^{1/16}`, `S_m<(16/3)^mZ_{m+1}` (sharper than written), `u_m>√p/(4X^{1/32})`, and both moduli are
`≤4^mS_m=X^{.1+o(1)}`. The hyperbola count gives `O(Xt_m log X/(P_mQ_m))=O(Xt₀log X/S_m)`.

**§4 weighted sum (the "dyadic pin").**
* (9) is correct: multiply `4a_iu_i≡δ_i−1 (64t_{i−1})` by `a_{i−1}` and use `a_{i−1}u_i≡−1 (4t_{i−1})`.
* For `l` in `v_i`, the congruence is linear in `l` with unit coefficient mod `4t_{i−1}`. For `l` in `δ_i`, `a_{i−1}` is a unit mod
  `16t_{i−1}` (same primes as `4t_{i−1}`), so `δ_i`, and hence `l`, is pinned mod `16t_{i−1}`.
* Marks: there are `≈J/4−3≥J/6` disjoint pairs in `[⌈J/2⌉,J−6]`. The largest prime power is `≥n_i^{1/M}`, which beats `d⁸`
  because `2^{J/2}` dominates `L²·J` once `J≥C√L`.
* The bounds are B–T with `l>d⁸`, the Mertens slot weight `≪L`, the `e≥2` tail `≪d^{−2}`, and the `B=L⁶` / crude-`B`
  dichotomy (`J(J+log t₀)≤2L⁴≪L⁵` when `log t₀≤L³`).
* Overhead: `M log L≤ηJ²` is exactly why the budget is `ηJ²/log L`. The `(M+1)` prime choices add `log M=O(log L)`, which is
  absorbed but not written in (10).
* The saving per mark is `log(4t_{i−1})−O(log L)`, not `log n_i`, so the total is `≍J(J+log t₀)`. Successive summation is
  legitimate because each bound is uniform in the earlier choices, and the gcd conditions are dropped only on the
  upper-bound side.
* The union over all chains per `p` is correct: every bad `p` has at least one tuple (t₀, prefix, pair, last five pairs,
  `E,R`, coefficients, `z`, width), so the count is unscheduled, as claimed.

**§5.**
* Each step has at most `τ₃(q)≤τ(q)²` images.
* Five Cauchy–Schwarz steps give `|S_J|≤|S_m|^{1/32}(Y·polylog)^{31/32}`, so `c₅≈c₄/32`. This is valid but unstated (R3).
* REM's `4z≡−p (E)` and `z|((E+1)/4)((E+R)/4)` re-derived. So `w_J` is pinned mod `E`, giving `O(H)` widths because
  `E≥√p/H`. Then `p=(qu−w)/t_J`.
* (12) holds via `τ(Ef)≤τ(E)τ(f)` and Hölder on dyads (`R<E`).
* (13): the `A≠0` factorisation `(Aq+C′)(Au+B)=An+BC′−AD` holds. Its zero case has `|n|≤2H²<√X/H`, so `F=0` there. For
  `A=0`, one variable is `≤3HY/|n|` and determines the other.
* Total: `H·H·H⁵=H⁷`, as written.
* The constant order is not circular: fix η₀, then c₁ (uniform for η≤η₀), then c₅, then shrink η, then C.
* The sum over `t₀` converges.

**The reach of (4).** A direct terminal step `J→J+1` is not of form (4) (coefficient `4a`), but it is covered by applying the
theorem at `J+1` with `E=q_{J+1}`. The theorem is not vacuous. Pairs at `m` number `≪Xe^{−cJ²}`, yet each pair is compatible with
up to `√X/t_m` primes, so PIVOT §7's chains at every `p` cause no contradiction. All of the content comes from the
large-diagonal width pin. Without (4) there would be nothing.

**§6.** The identities check: `r=d(4mw−δj)`, `Nj=Tp+k`, `j(p+N)=p(j+T)+k`, `δ(j+T)=4m(w+δt)−k`, and the 4/p identity.
`gcd(q/d,m)=1` holds by valuations, and `gcd(q,wt)=1` holds since `p∤q`.

* **FAIL (proof step):** "k is prime to 4mtδj" is false in general. `k` is coprime to `4mδjp`, but **not necessarily to `t`**.
  Counterexample: `p=10009`, `(s,t,u,v)=(1,3,2731,1)`, `q=11`, `w=14`, `r=45`, `d=1`, `k=45`, `(k,t)=3`.
  In the §6 replay below, 46/708, 144/1323, 232/3043 and 761/7563 of the tested `(site,δ)` pairs had `(k,t)>1`.
* (14) itself survives. If a prime `ℓ|(k,t)`, then `ℓ|Nj` with `ℓ∤j`, so `ℓ|N`. Then `ℓ∤p+N`, and by the two identities
  `k∤w+δt`, so both sides of (14) are false. The replay found no mismatch in either direction.

The worked example `p=161569` holds:
* the denominators are `145600, 202310239040, 55900`;
* `v∤q`; `7∤p−1`; `p≡289 (840)`; primality by trial division to 401 is adequate;
* `1935^{(p−1)/2}≡−1`;
* the progression modulus `840·1935·2240=3640896000` is reduced;
* `u=(4p+14)/1935`, and both `u` and `(p−9)/28` move by multiples of 16.

## 2. Challenges and debate

* **Schedule quantifiers.** The theorem is genuinely ∀-chains, because the union bound runs over all prefixes, splits, `t₀`
  and the last five steps. Chains are allowed to depend on `p`. However, the statement is purely asymptotic. `c,η,C` are
  effective but unspecified, and the hypothesis `C√L≤J≲1.13L` is non-empty only for `log log p≳C²`. **Nothing is asserted at
  any computable p**. §0 should say so.
* **What "small defect" means.** The excluded defects are `≤H=exp(ηJ²)`. That is ≥ a fixed power of `log p` (since `J≥C√L`)
  and `p^{o(1)}`. It is far from PIVOT §7's `p^{.4}`, which the note honestly says.
* **What is not covered.** Fresh sites with `E<√p/H` are not covered. This includes every small-diagonal Type II terminal,
  e.g. `q=3` at `r=5`, where the width pin fails. Links with coefficients `>H` are not covered either. Scope says only "exits
  not in §2"; name these two explicitly.
* **Factor budget.** PIVOT §7 has `ω(a_i)≤2`, which is within "≤4". The budget `ηJ²/log L` allows an average `ω(a_i)` of
  about `ηJ/log L→∞`, so the phrase "high factor counts open" in Scope is correctly placed.
* **"Size-free".** This is confirmed: nothing bounds `v_i,δ_i`, exponents, or `t₀`.
* **§6 scope.** §6 is a single Type I identity on one reduced residue class mod 3640896000 (Dirichlet gives infinitely many
  primes). Classes like this are routine. It is not new coverage, and the note does not claim any. Its only use is to show that
  shared `v|q` is not forced at an exit. "Gap and next bridge" is an Assessment and should be labelled as one.

## 3. Required fixes (by location)

* **R1 (§6, after (14)).** Replace "k is prime to `4mtδj`" with "k is prime to `4mδjp`". Add: "if a prime ℓ divides (k,t), then
  ℓ|N by `Nj=Tp+k`, so neither side of (14) holds". Optionally cite the `p=10009` instance.
* **R2 (§0 Result/Scope).** Quantify the claim:
  * `J≥C√(log log p)`, with defect and coefficients `≤exp(ηJ²)` and `E≥√p/H`;
  * the exceptional set is `≪X(log X)^{−2}`;
  * the constants are unspecified, so the result is vacuous below `log log p≍C²`;
  * fresh sites with `E<√p/H` and large-coefficient links are not covered.
* **R3 (§5, after (11)).** State the `2^{−5}` exponent loss (`c₅≍c₄/32`) and the order in which the constants are chosen
  (η₀→c₁→c₅→η→C).
* **R4 (labels).** Label "cheap overlap is not an iterable replacement" (§1) and "Gap and next bridge" (§6) as Assessment.
  Label the §6 example as a finite check (direct substitution, trial division). Update the Review line to point here.
* **Minor (optional).**
  * §3: justify `q_mu_m≤3Xt_m` (`pt+w≤2Xt+√p`).
  * (10): include `log M`.
  * §2: PIVOT §7 actually has `ω(a_i)≤2`.

## 4. Independent replay (my engine; not committed per task scope)

All runs used `uv run --offline --no-project python -B`, `ulimit -v 2000000`, `timeout ≤1700`, one process, under 200 MB. The
engine was a pure-Python site enumerator: all `(t,q≡−1 mod 4t)` with `q≤qmax`, all `w≡−pt (q)` with `16w²<p`, and the least `v`.
1. **§1 iff (2).**
   * Forward: for every site and every `δ|q/v` with a valid PIVOT step and `r′=1`, (2) holds.
   * Reverse: every solution of (2) with `g≤32`, `k≤24` was enumerated directly via `N|gp+k`. The site was recovered and each
     integrality condition, the step and the Type II identity were checked exactly.
   * Coverage: 182 primes in `[1000,12000]` (every 7th), plus 1009, 4001, 10009 with `g≤64`, `k≤40`, plus forward runs at 10009,
     40009, 161569. Result: the reverse set equals the forward set at all 182 primes, with 269 terminal hits, 0 bad, and 0 F1
     Jacobi failures (`(p/N)=−1` throughout).
2. **§6 (14).** All width-guarded sites with `q≤4000` and all `δ|q/d` at `p=10009, 40009, 161569, 1000033` (12 637 pairs).
   Result: 0 mismatches between `4Tk|p+N` and the right side of (14), the Type I identity holds at every hit, and there are
   1183 instances with `(k,t)>1`. On those `k|w+δt` never holds, which confirms R1's diagnosis.
3. **§6 example.** `p=161569` was checked in full, together with all 56 primes `p≡161569 mod 3640896000` among the first 400 terms.
   Every one passes: site guards, (14), the 4/p identity, `χ_p(1935)=−1`, `v∤q`, `7∤p−1`.
4. **§3 inequalities and (9).** I tested 20 786 transitions along actual (1)-chains at 300 primes near `10⁶` (`qmax=3000`), plus
   chains at `10⁵, 10⁶, 10⁷`. The checks were `Z_{i+1}>v_iZ_i/4`, `q_{i+1}≥4u_iv_i−1>pt_i/w_i`, `v_{i+1}>4t_iZ_iZ_{i+1}`, (5),
   `Z_{i+2}>…` and (9). Result: 0 violations. Chains reached length 2 at 4 primes, so (9) was exercised only there.
5. **Progression recursion.** 300 random 4-step multiplier lists over all `(q₀,u₀)` in a 399×59 box. The images always fell in a
   single class mod `P_m` and mod `Q_m`, and `P_mQ_m=4^mS_m` held.

**Not checked.** I did not replay the analytic estimates (7), (8), (12), (13) numerically; they are asymptotic and were verified
by derivation only. I did not check the cited inputs (PIVOT §7 existence, REM (1)) or the "★" family remark beyond the
one-line identity (`D=3`, `j=(p+1)/11`, `k=1`, `g=1`). No long chains (`J≥3`) were available to test against.
