# Hostile cross-lab review B of z133 CUSP §§5–7 (Opus) at `656175cea`

Reviewed: `git show 656175cea:notes/z133/CUSP.md`. In `git diff 7c57852c3..656175cea` this is the only changed file (+110/−3). The commit adds §§5–7 and rewrites the §0 Result, Label and Scope. There are no lane scripts or data. §§1–4 were reviewed at `7c57852c3` (REVIEW_CUSP_OPUS.md). I re-read them only where §§5–7 use them: the proof of (4), as used for (14), and (5) for the hyperbola method.
Inputs read at the same pin, for their interfaces: COVER §1 (the hypotheses `C>2ρlog2+γ+2`, `γ<ρlog2`) and CHARGE §3 (the lock (2)). SEAM §0 was read only for comparison. I did not re-read DILATE, FLIP §2.1, MESH or LIT_SCOUT.
Reviewer: Claude Opus (Anthropic). The author is GPT Astra, so this is a cross-lab review. It is independent of review A: I did not read A's text beyond its header.

**Verdict: ACCEPT-WITH-FIXES.** I found no error that breaks the theorem.
* One displayed formula, (15), is false as written. Its main term omits the Euler factors at the primes of `B/D₀`. A replay reproduces the discrepancy. The missing factor is `1+O(√w·L^{−J})`, so nothing downstream changes.
* The other fixes concern the input list, the scope and the numerical caveat.

**Triage:** I agree with NULL (a partial-transfer position estimate about an internal, coefficient-restricted minimum; no ES or relaxation quantity). **STATUS delta:** none. **No CLAIMED proof. No ES conclusion is made or implied.**

## 1. What §§5–7 prove (restated, with my checks)

Fix a hard prime p, `L=log p`, `w=log L`, `X=p^.05`, `ρ=10^−12` and `δ≪ρ`. Fix `A>0` and `0<ε<A`. Then there are `X^{1−o(1)}` levels `k∈(X,2X]` with the following properties.
* Each level k comes from a CHARGE-locked launch `k₀=(p+4b²)/t`, where `b∈(Xp^ρ,Xp^{2ρ}]` is the unique unrestricted minimum.
* At k, the minimum debt over all lifts of both types with `x/G≤p^δ` lies in `(XL^{−A−ε}, XL^{−A+ε}]`.
* Every such lift is Type II, and its credit covers b.

The mechanism has four parts.
1. **Arithmetic.** A fixed marker product Q divides k exactly. Q consists of `m=⌊Aw/log2⌋` primes `q≡3 (4)` together with one prime `q_*≡1 (4)` with `(p/q_*)=−1`.
2. **Coefficient restriction.** A fixed `B=r₀·(n=⌈√w⌉ reserves)` divides x, and `b,v,k/Q` are `p^δ`-rough. Then every `de=x/G≤p^δ` divides B.
3. **Upper bound.** Full reserve rank plus COVER on the m marker orientations gives the upper bound.
4. **Lower bound.** Rivals are counted by the Gram-matrix count (14), with the `L^{−2}` roughness density kept through a Bonferroni majorant and the τ_χ-hyperbola (15).

The heuristic is consistent. Each rival class has `ρ_{D₀}(Q)≤2^{m+1}≈2L^A` roots, so the expected number of rivals per level is `≈3^{ω(B)}·2L^A·L^{−A−ε}=L^{−ε+o(1)}`. The upper bound has `≈L^A` well-spread points. Nothing here is too good to be true.

### §5: the theorem and its arithmetic, checked line by line
* **(9).** Write `x=Gde`, `u=dz`, `(z,e)=1`. Type II becomes `k|e+dz²` and Type I becomes `k|e+pdz²`, using `4Gde≡p (mod k)` and `(x,k)=1`. The debt is exactly z and the credit is `x/e`. The parametrisation reaches every lift, because `d=(u,x/G)` forces `(z,e)=1`. **Replayed:** 1,746,762 brute lift tests, 0 mismatches (§3, R1).
* **The `de|B` claim.** `de|x`, `de≤p^δ` and the `p^δ`-roughness of `bv` together give `de|B`. Only the converse, that every `de|B` is allowed, needs `B≤p^δ`. `log B=O_A(w^{1.5})=o(L)` ✓. The sentence "divides B if B≤p^δ" has the logic backwards (F4).
* **No Type I lift.** Every prime of B is a QR mod `q_*` (r₀ by choice, the reserves by choice). So every `de|B` is a square mod `q_*`, `−1` is a square, and `(p/q_*)=−1`. Hence `−pde` is a non-residue mod `q_*`, and Type I has no solution. The case `q_*|z` is impossible, since it forces `q_*|e|B`. ✓ **Replayed** (R6).
* **Credit covers b.** `x/e=(B/e)bv` ✓. The transfer is strict, since `h≤XL^{−A+ε}<b`. ✓
* **Third bullet.** A Type I lift with `(u,x/G)=1` and `G≤p^δ` gives `k|1+G(2u)²`. That is the full-credit II lift `G′=x/G`, `u′=2uG`, with `x/G′=G≤p^δ` (so `G|B`) and debt 2u. Hence `u>½·XL^{−A−ε}` ✓.
* **`(p/q)=1` for the m markers.** I can find no use of this condition in §§5–7. Type II at q needs `(−de/q)=1`, which depends only on whether `r₀|de`. The `q_*` argument does not use it, and neither does the reciprocity. The condition is harmless, costing a factor 2 in the prime supply, but it is unexplained (F5).
* **Existence of B and Q.** The GRH log-weighted count is valid. The main term is `≫L^{J}/(Jw·2^{m+2})≥L^{J−A−o(1)}`. The error is `O(L^{J/2+2})` for conductor `|4pQ`. `J=2C`, `C=100+10A>A+2` ✓. Every nonempty twist is nonprincipal through the separate ramified primes ✓.

### §6: supply, rank and the activation of the upper endpoint
* **(11).** There is at most one v per b, since `4Bb>2X`. The count over b is the difference of two floors, with phases `(p+iX)/(4Bjb)−v₀/j`. The main term `X log2/(4Baj)` is correct (harmonic sum).
  * **Exponents, by hand.** Over the stated ranges, `log_pF∈[.95−5ρ, .95+199ρ]` and `log_pN∈[.05−2ρ, .05+2ρ]`. So `logF/logN=19±5·10⁻⁹`, inside `(18.99, 19.01)` ✓.
  * After 18 positive shifts `h_i≤N^{.01}`, the second derivative is in `[N^{−1.00}, N^{−.82}]`. This is inside the stated `[N^{−1.02}, N^{−.80}]` ✓.
  * Weyl/vdC differencing gives a saving of `H^{−1/2^{18}}=N^{−.01/2^{18}}≥p^{−1.907·10⁻⁹}`. This beats `p^{1000ρ}=p^{10⁻⁹}` ✓, by a factor of only about 1.9 in the exponent. That is correct but tight, so any change in ρ or the range must re-check it.
  * Erdős–Turán with `H=p^{200ρ}` gives `O(p^{−100ρ})` ✓.
* **(12), local densities.** Checked against exact brute counts mod `l²` for `l=3,5,7,11` (R4).
  * For `l∤2BQ` the density is `3/l−2/l²` ✓.
  * For `l|2B` it is `2/l−1/l²` ✓.
  * For `l|Q`, conditional on `l|k` with b a unit, it is `1/l`: the bad second digit of v ✓.
  * The densities are below 1 at 2 and 3 ✓. The dimension-3 lower fundamental lemma at level `p^ρ` and cutoff `p^δ` with `δ≪ρ` is valid.
  * Error bookkeeping: `p^{3ρ+o(1)}(Dp^{−100ρ}+X/(BD))≤Xp^{−95ρ}+p^{2ρ}` ✓. The moduli `tQ²s≤p^{ρ+o(1)}` are below `p^{3ρ}` ✓.
  * The launch lock: CHARGE (2) with `g=1`, `R=b²`, `W=b`, `x₀/k₀=L^{O(1)}`. Its larger left side is `≤L^{O(1)}b⁸≤p^{.4+16ρ+o(1)}`, far below `k₀≥pL^{−16}` ✓. `D=(b,x₀)=1` follows from `tx₀=p(t+1)/4+b²` and the roughness ✓. `k₀≡3 (4)` follows from `t≡3 (8)` and `p≡1 (4)` ✓.
* **(13).** There are `≍L` dyads in `(Xp^ρ,Xp^{2ρ}]`, and at most `2^{1/δ}` values of b per k by roughness ✓. The implied constant depends only on ρ, δ and the t-supply, not on A. This matters, because the deletions carry A-dependent `L^{o(1)}` factors (F6, wording only).
* **Rank.** The reciprocity step is correct:
  * `(r/k)=(k/r)(−1)^{(r−1)/2}=(−p/r)(−1/r)=(p/r)=−1`, using `k≡3 (4)` and `k≡−p (mod r)`.
  * `(r/Q)=1`, so `(r/N)=−1`.
  * A dependency `H|rad N` with `(r/H)=1` for all r then gives `(r/(N/H))=−1`. Multiplicativity in the denominator holds even when N is not squarefree, so "no coprimality needed" is correct. H cannot equal N.
  * `f=min(H,N/H)` is `p^δ`-rough and `>p^δ` ✓.
  * Of the `(4B)²` class pairs, `O(B2^{−n})` remain, since `(r/f)` is fixed by `f mod 4r` ✓.
  * The joint density for the triple `(f, z, (p+Qfz)/4B)` is `3/l−2/l²` ✓ (R4).
  * `(log Z)^{−3}=w⁶/L³` with `Z=exp(L/w²)` ✓.
  * The Bonferroni tail at order `≈100w` is `(4e/100)^{100w}≈L^{−222}` ✓.
  * Rounding is power-small, since both side lengths are `≥p^{δ/2}` ✓.
  * Total `Xw⁶2^{−√w}/(BQL²)=o(X/(BQL²))` ✓. **Replayed** (R6): `(r/N)=−1` holds at all 144 (level, reserve) pairs. All 31 full-rank levels admit a `g=r₀·S` with `−g` a square at every prime of k.
* **Activation of the upper endpoint (COVER).**
  * The marker shifts are `s_q/q` with `s_q=±2z_q(k/q)^{−1} mod q`.
  * `k/q mod q` is an invertible affine function of v's second digit, given b. So the shifts are independent and uniform on the nonzero residues under the class model mod `Q²`, conditional on the exact first powers ✓.
  * The cover event depends only on these shifts. It is the full-circle statement, so the translate is irrelevant, as COVER §2 also notes.
  * COVER §1 applies with `ρ_COVER=A/log2`, `γ=A−ε/2<A`. It requires `C>2A+γ+2`, and `C=100+10A` satisfies this ✓.
  * The failure is charged by (11) over the class pairs mod Q². This gives `XL^{−10}/(BQ)·2^n·O(L)=o(X/(BQL²))` ✓.
  * The arc `(0, XL^{−A+ε}/k)` has length `≥L^{−A+ε}/2≫L^{−(A−ε/2)}` ✓.
  * The exhibited lift `G=x/g`, `u=gz` has `x/G=g≤B≤p^δ`, so it lies in the coefficient range ✓.

### §7: rivals, with (14) and (15) checked
* **(14).** The Gram matrix `[[k,dz],[dz,dH]]` has determinant `d(kH−dz²)=de` ✓. The off-diagonal condition `≡0 mod d` is equivalent to `k|e+dz²`, since `(k,d)=1` ✓. Root counts: `#{z mod k: k|e+dz²}=ρ_{de}(k)` via `z↦z/e` ✓. **Replayed:** 345 random cases, 0 mismatches (R3). The main term per root is `dZ₀/(dk)=Z₀/k` ✓. "Applies unchanged" is a slight compression: in the proof of (4), D becomes d and M becomes 1. I accept it, but recommend one sentence (F7). A toy of 12 k-classes was consistent at toy scale (R7). The asymptotic error was not tested.
* **Majorant step.** `M(k)≥0` pointwise, so `1/k≤1/X` can be applied after recombining ✓.
  * `ρ_{D₀}(QN)≤2^{m+1}ρ_{D₀}(N)` holds even when `q|N`, since prime powers have at most 2 roots ✓.
  * `ρ_{D₀}(N)≤τ_χ(N)`: equality for squarefree N, and the inequality at prime powers. **Replayed** (R3) ✓.
  * The modulus `4BQs` is `p^{o(1)}`, and the number of terms is `exp(100L/w)=p^{o(1)}` ✓.
* **(15): an error in the main term (F1).** The hyperbola runs over `N≡a (mod T)`, `T=4B`. Every divisor l of N is then a unit mod T. So the harmonic sums are those of χ induced modulo T (and modulo Tu), not of the primitive-modulus χ.
  * When `D₀≠B`, the main term therefore carries the extra factor `∏_{r|B, r∤D₀}(1−χ(r)/r)`. The proof text multiplies the L-value only by `∏_{r|u}`.
  * **Replayed** (R5) with `B=21`, `D₀=7`, `χ=(−28/·)`, `s=5·13`. The ratio of actual to displayed stays at 1.40, 1.37 and 1.36 for `W=1.5·10⁵`, `6·10⁵` and `1.2·10⁶`. A relative error that does not decay is not an `O(√W)` error. It matches the missing factor `1−χ(3)/3=4/3`, and after correction the residual is `≤0.01√W`.
  * With `D₀=B` (`21` and `33`), all 18 class tests agree within `0.05√W`. The `χ(a)=−1` classes give exactly 0 ✓.
  * Downstream nothing changes. Every prime of B exceeds `L^J`, so the factor is `1+O(√w·L^{−J})`.
  * The remaining steps all check: `β(r)=2/r+χ(r)/r−2χ(r)/r²∈[0,3/r]` ✓; the inclusion–exclusion over u ✓; and the error `Σ_u u·O(√W)=X^{.5+o(1)}` ✓.
* **Final count, by hand.**
  * `∏(1−2/r)=(L/w²)^{−2}=L^{−2+o(1)}` ✓.
  * `∏(1−χ(r)/r)≤L^{o(1)}`: GRH above `L^{20}`, with conductor `≤4B` and `log(4B)=O(w^{1.5})`. The trivial bound `exp(O(log w))` covers the range below ✓.
  * `L(1,χ)≪log log(4B)` ✓.
  * The rivals then number `≪Z₀·2^{m+1}·X^{−1}·X L^{−2+o(1)}/(BQ)·3^{ω(B)}=XL^{−2−ε+o(1)}/(BQ)`. This is `o(X/(BQL²))`, because ε is fixed and every `o(1)` is `O_A(log w/w + w^{−1/2})` ✓.
  * The superset, all class-k with N and U Z-rough, has size only `L^{o(1)}` times (13). So the ε margin is what carries the argument, as the note says.

## 2. Required fixes (by location)
* **F1, (15) and the proof below it.** Replace `L(1,χ)` with `L(1,χ_T)`, where χ_T is χ induced modulo `T=4B`. Equivalently, multiply by `∏_{r|B, r∤D₀}(1−χ(r)/r)`. In "the L-value multiplied by `∏_{r|u}(1−χ(r)/r)`", include the primes of `T` outside `4D₀`. Then note that this factor is `1+o(1)`, so "the L-value in (15) is `L^{o(1)}`" still holds.
* **F2, §0 Label.** For §§5–7, list the inputs that are used directly at new parameters:
  * iterated van der Corput differencing with the second-derivative test, in (11) at the 20th derivative, not only via FLIP;
  * Bonferroni / the Brun pure sieve;
  * the GRH prime-character estimate and `L(1,χ)≪loglog`, for characters modulo `4B`;
  * COVER §1 with `ρ_COVER=A/log2`, `γ=A−ε/2`;
  * CHARGE §3 at `b⁸≤p^{.4+16ρ}`.
* **F3, §0 Scope and Result.**
  * Say that the "(level, gcd, debt) triples" count belongs to §§1–4. §§5–7 give `X^{1−o(1)}` distinct levels.
  * Say explicitly that nothing is claimed about lifts with `x/G>p^δ`. These include all small-G lifts, so the unrestricted minimum at k may be far smaller, even 1.
  * Add a SEAM-style numerical caveat. `δ≪ρ=10^{−12}`, so `p^δ>2` already needs `log p>7·10^{11}`. The coefficient window is purely asymptotic.
* **F4, §5 "Arithmetic".** "Thus every `de=x/G≤p^δ` divides B if `B≤p^δ`" reverses the logic. Roughness alone gives `de|B`. `B≤p^δ` is needed only for the converse, that every `de|B` is in range.

Recommended, not required:
* **F5.** Either explain the role of `(p/q)=1` for the m markers or drop it. The same goes for `t∤vk` in §6. I find no use for either.
* **F6.** In (13), say that the implied constant does not depend on A, and that the deletions are `L^{−ε+O_A(log w/w)}` relative to it.
* **F7.** In §7, give one sentence on how the proof of (4) specialises: D becomes d, M becomes 1, and there is one compatible class.
* **F8.** Note that the vdC margin is only a factor of about 1.9 in the exponent (`1.9·10⁻⁹` against `10⁻⁹`).
* Update the §0 Review line after this round.

## 3. Replays (scratch `mktemp -d`, uv, `ulimit -v 2000000`, `timeout 45`, one process each)
* **R1, (9).** 150 random pairs (p, k), with `p≡1 (4)`, `p<3000` and `k≡3 (4)`. For every `G|x` and `u≤2k`, both types: 1,746,762 tests, 0 mismatches.
* **R2, `(r/k)=(p/r)`** for `k≡−p (mod r)`, `k≡3 (4)`: 19,954 tests, 0 failures.
* **R3, root-count bijection and `τ_χ≥ρ`.** 345 random cases with odd squarefree `D₀<200` and `k<3000`: 0 failures for each.
* **R4, local densities.** Exact brute counts mod `l²` for `l=3,5,7,11`, all three entries of (12): exact. The rank triple at `l=5,7,13`: exact.
* **R5, (15).** 24 class tests over `(B,D₀,s)∈{(21,21,5·11), (21,7,5·13), (33,33,5·7), (21,21,5·11·13)}`, `W=6·10⁵`, plus a W-scaling run for `D₀=7`. Results as in §1: F1 reproduced; the corrected formula matches.
* **R6, §§5–6 arithmetic toy.**
  * 6 primes `p∈(10⁹,10¹⁰)` with `p≡1 (24)`. Markers: 2 primes `q≡3 (4)` with `(p/q)=1`, plus `q_*`. Then r₀ and 2 reserves, all with the stated Legendre patterns.
  * This gives 72 levels `k=4Bbv−p` with `Q|k` exactly.
  * Type I was solvable mod `q_*` for no pair d, e with `de|B` (0 hits).
  * `(r/N)=−1` held at 144/144 pairs.
  * All 31 full-rank levels admitted a g, and at every prime power `<2·10⁴` there were exactly 2 roots.
* **R7, (14) toy.** 12 k-classes in `(3000,6000]` for `(d,e)∈{(3,5),(1,21),(7,3)}`. The counts were consistent with `Z₀Σρ/k` at toy scale.

**Not checked:** a fresh proof of (4)'s error analysis (accepted here at the interface; review A covered it); the constants in the vdC lemma and in the dimension-3 fundamental lemma; the GRH inputs; FLIP, DILATE and SEAM internals; any asymptotic-range replay; priority. §§1–4 were not re-reviewed.
