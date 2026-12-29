# Hostile cross-lab review: z132 HINGE at `4a3e5c3b1` (Opus)

Reviewer: Claude Opus (cross-lab vs the Astra author). Object: `git show 4a3e5c3b1:notes/z132/HINGE.md` (the only file in
`aaa59e166..4a3e5c3b1`; there are no lane scripts or data). Interface source: `EIGHTH.md` §5 at `aaa59e166`, `ISLAND.md` (1).

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof of ES, and no major flaw. §§2–4 are correct as written. I checked them
line by line and replayed them numerically. §1 is correct *relative to* EIGHTH §5, but EIGHTH §5 is itself unreviewed
(`Review: none`), and the label must say so. The §3 analytic argument (two applications of BV, the CRT model, conditional
independence, moments, Chebyshev) is sound. It is a standard Turán-type second-moment argument for a *classical*
two-divisor ES family, so its ES content is classical. The novelty is the lock (§2) and the identification with the
equality row. Triage NULL and STATUS delta none: **agreed**.

## 1. Section by section (all by hand)

### §1: classification relative to EIGHTH §5
* Interface: `n=4hGd−1`, so `nv=h(p+k)−v=hp+dY` ✓. (3) follows: `h·nk′=hp+4hR′=nv−dY+4hR′`, hence
  `4hR′=dY−nN=d(Y−4hGN)+N` ✓. The converse (2) holds by direct subtraction, since `x′=Ck′−R′≡Ck′ (mod R′)` and
  `R′|C²` give `R′|pCx′` ✓.
* Rows: `N=0` gives `R′=dY/(4h)` ✓. For `N>0` with `Y=4hGN`, `h|y²` and `(y,h)=1` (from `kh=v+dY` and `(y,v)=1`) force
  `h=1` ✓.
* Sparsity, branch `y>P^{1/6}`: `dY+N≡4hGNd (mod R′)`, hence `R′|16h²G²d²N²`, hence `R′|(dY+N)²` ✓. G is then recovered
  from (3), which needs `dhN≠0` ✓. `∑_{y>P^{1/6}}hP/y²=O(hP^{5/6})` ✓, and `∑_{hv≤Z}hv≪Z²log Z` bounds the sum of h over
  the triples (h,v,N) ✓.
* Sparsity, branch `y≤P^{1/6}`: positivity gives either `G<Y/(4hN)` or `4hGN−Y<N/d`. In both cases `G≪Y+1` ✓.
  `R′|h²G²N²` by squaring `d(Y−4hGN)≡−N` ✓, and d follows from (3) since `Y≠4hGN` ✓. Both totals
  (`P^{5/6+o(1)}Z²`, `P^{1/2+o(1)}Z²`) are dominated by EIGHTH (9) ✓.
* **Not checked by me:** the EIGHTH §5 theorem itself, i.e. `N≥0` outside (9), the larger-R′ count and the three-count
  dyadic argument. I checked only its reduction formulas. HINGE §1 inherits that dependence.

### §2: the lock
All congruences were re-derived: `pY≡4Gdv·Y≡−4Gv² (mod k)` and `xY≡−Gv² (mod k)` ✓. The test `k|V+p^δaz²` is ISLAND (1)
with `α=p` for I and `α=1` for II ✓.
* **I, equality:** `v²|V` forces `v|d`, hence `v|p` ✓.
* **Branch V large:** `Fa≤2GvY`, so `Fa²≤4p^.48`. I is impossible because `1+4Fa²z²=O(p^.60)<k`. In II, `k` odd gives
  `k|YFa²z²−Gv²`, and `4p^.72<k` forces equality, hence `Y|G` ✓.
* **Branch a large:** `FV≤8G²v³` (using `x/k<Gv/Y`) ✓. The dividends are `≤64p^.84+4p^.48` ✓. In II, `Y|Gz²` with G
  squarefree gives `2v_r(y)≤1+2v_r(z)`, hence `y|z` ✓. Odd y is **not** needed, which matters for §4's `y=4G`.
* The constants force "sufficiently large" to mean roughly `p^.04>256`, i.e. `p≳10^60`. The statement is qualitative only.

### §3: the equality row and the almost-all claim
* **Algebra.** `p=4ytm−v` and `k=4ty²+v≡3 (mod 4)` ✓. `(y,v)|(y,m)=1` uses m prime ✓. (1) holds with `x=4ytv, C=4yt` ✓.
  The new lift has `F=t, u=y, a=y, z=1, V=m, c=(m+y)/v=4` ✓. (5) holds ✓. `k′=(p+4ty²)/(16yt−1)=v` ✓, `R′=ty²|C²` ✓, and
  §1's equality row holds with h=1 ✓.
* **Equivalence of (4) and (7).** The condition `n′:=(4p+y)/m≡−1 (mod 16y)` is equivalent to `m≡−4p−y (mod 16y)`, given
  `(m,16y)=1` ✓. `n′>16y` forces `t≥1` ✓. Mod 16 the condition forces `m+y≡12`, so `v≡3 (mod 4)` ✓.
* **Sizes.** `y,G=y,v≤P^.04`, so the §2 hypotheses hold. `k≈py/m<p` ✓. `hv=v≤P^.06` ✓.
* **BV #1 (uniform S(p)).**
  * The moduli `16y≤16P^.004` are tiny against `U^{1/2}`, `U≥P^.03` ✓.
  * The class `−4p−y` is a unit mod 16y ✓.
  * Partial summation contributes `≪(log P)^{−A}` per dyad, and there are `O(log P)` dyads ✓.
  * The main term is `log(4/3)/φ(16y)` ✓, and the absolute error is `o(1)` uniformly in p ✓.
  * Odd squarefree y give `∑1/φ(y)≍log P`. The constant is 1/2: the Euler factor ratio is `∏_{r>2}1·(1−1/2)`.
* **Model / conditional independence.**
  * Uniform measure on the units of `L=4·lcm(𝒴)·∏m` with `p≡1 (4)`. The m-coordinates are independent of `p mod 4·lcm(𝒴)`
    because every prime factor of y is `≤P^.004<m` ✓.
  * For a fixed m the hit set is `{p≡−y/4 (mod m) : y∈𝒴_m(p)}`. These residues are distinct because `0<|y−y′|<m` ✓.
  * So the per-m indicators are independent Bernoulli variables, with conditional mean S and conditional variance `≤S` ✓.
  * `Var_model ≤ E[S]+Var(S) = μ+o(1)` ✓.
* **BV #2 (transfer to primes).**
  * A test is one reduced class mod `4ym` exactly when `m+y≡12 (16)` ✓.
  * A pair of tests gives one class mod `q=4·lcm(y,y′)·lcm(m,m′)≤4P^.088`, or none ✓.
  * The model probability `2/φ(q)` equals the normalized prime main term ✓.
  * Multiplicity is `≤τ(q)⁴` ✓. Cauchy–Schwarz with `∑τ(q)⁸/q≍(log)^{256}` (`2⁸=256`) ✓. Normalizing by `π(2P;4,1)−π(P;4,1)`
    costs `(log P)^{−A}` relative ✓.
  * The errors, `(log P)^{O(1)−A/2}`, are far below the needed `O(log P)` on a second moment of size `μ²≍(log P)²` ✓.
* **Chebyshev.** `#{X<μ/2}≪π_{4,1}·(log P)/μ² ≪ P/(log P)²` per dyad, so the exceptional set has density 0 among primes
  `≡1 (4)` ✓.
* **"Does almost all really follow?"** Yes, for the statement as scoped: almost every prime `p≡1 (mod 4)` has a hit
  (y,m) in (6). The supply constant is minute, though: `μ≈(log(4/3)/8)(1/2)(.002)log P≈3.6·10^{−5}log P`. The family
  needs `log P≳3·10^4` before μ≥1. This is fine as a qualitative theorem, but it is numerically vacuous.

### §4: the strict row
* `p=4Gk′d−v`, `k=v+16G²d<p` iff `k′>4G` ✓.
* `(v,4Gk′)=1`, `(N₀,4Gk′)=4`, and the residues agree mod 4 (mod 8 comes only from N₀) ✓.
* Unpaid: `16G²∤pGv` ✓. `N=4G`, `Y=4GN` ✓. `R′=G` ✓, `k′` recovered ✓, `x′=G(dk′−1)` ✓.
* The lift is `F=G, u=a=z=1, c=d`, with second denominator `pGd=pC` ✓. The credit G is not divisible by `y=4G` ✓.

## 2. Replays (scratch `mktemp -d`, uv/sympy, `ulimit -v 2e6`, one process, each under 90 s)
1. **(4),(5),(1),(3) and §1 equality-row identities:** 20000 random draws with y odd squarefree < 200 and m < 5000. Every
   failure (≈190) had m composite with `(y,v)>1`. That is outside the hypotheses (m prime); with `(m,y)=1` there were zero
   failures.
2. **§2-admissible lock:** `y=G=5, m=23, v=7` with `p≈1.3·10^14`, so `max(y,v)≤p^.06`. A brute-force enumeration of *all*
   lifts at k (both types, all `F|x`, `a|x/F`, `z≤y`, `(z,V)=1`) on 12 prime instances gave unrestricted minimum = 5 every
   time, with exactly one debt-5 lift. The explicit p-threshold from the constants is not met, so this is evidence only.
3. **Lock at sub-threshold sizes:** 12 random prime instances (y≤23, m<400). Minimum = y in all of them.
4. **§4 with `G=11, N₀=840, k′=47`:** 8 prime instances (`p≡1 mod 840`), all with exact identities, `R′|C²` and the
   retained pC. At d=1769 and 2819 the brute-force minimum debt was 44 = y (sizes not §2-admissible).
5. **CRT model sanity, scaled ranges:** y odd squarefree in [3,40], m prime in [200,2000], 20000 random primes
   `p≡1 (4)` in `[10⁸,2·10⁸]`. The model gave μ = 0.0713. Empirically, mean 0.074, variance 0.073, `P(X=0)=0.928` against
   `e^{−μ}=0.931`. This is consistent with the model; the moments were not checked at the true exponents, which is
   impossible.
6. **F1 at odd squares:** no odd square `n=s²`, `s<2000`, solves `4n+y+m≡0 (mod 16ym)` for any `y<60, m<400`. Hand proof:
   `n′=16yt−1≡−1 (mod 16y)` gives `(−y/n′)=−(y/n′)=−(n′/y)(−1)^{(y−1)/2}=−1`. But `(2s)²≡−y (mod n′)` with `(y,n′)=1`
   would force the Jacobi symbol to be +1. So the family is Mordell-obstructed at squares, as F1 requires.

**Not checked:** EIGHTH §5's theorem itself, as opposed to its interface; numerics at the true exponents (P^.002 > 3 needs
P > 10^{238}); priority against the literature beyond the remark below.

## 3. Critique and required fixes
1. **§0 Label.** "§1 relative to EIGHTH §5 at aaa59e166" should read **"relative to EIGHTH §5 (itself Review: none; cross-review
   owed)"**. §1's "PROVED" is only as strong as that unreviewed theorem.
2. **§0 Result.** The headline "direct Type II transfer from a power-sized unrestricted minimum…" reads like descent. The
   decisive caveat is now only in Scope; move it into the Result sentence. The transfer target is a debt-one ES solution
   of the classical shape `4p+y+m=16ytm`, i.e. `1/(abd)+1/(acdp)+1/(bcdp)` with `c=4`. The old minimum is manufactured
   from that same solution. Add a pointer that almost-all results for such families are classical, with far stronger
   exceptional sets: Vaughan 1970; Elsholtz–Tao for solution counts. HINGE's `O(P/(log P)²)` is weaker, and the new content
   is §2 plus the equality-row identification.
3. **§3, Cauchy–Schwarz step.** Replace "E(q)≪P/q" with **`E(q)≪P/φ(q)+1`**. The conclusion is unchanged, since
   `∑τ(q)⁸/φ(q)` is also `≪(log P)^{256}`.
4. **§4 / §1 strict row.** State that the row forces y even (`Y=4GN`, `4|N`, `GR′` square). §2 does not need odd y, so §4's
   `y=4G` is legitimate. Say this explicitly, because §3 uses odd y.
5. **F1.** Replace "signed congruence" with the explicit Jacobi obstruction in replay 6, which positively certifies the
   screen.

Recommended, not required:
* Note that both thresholds are astronomically large: §2 needs `p≳10^60`, and `μ≈3.6·10^{−5}log P`.
* Rephrase §1's "Fix h,v,N; there are at most `Z^{2+o(1)}` choices altogether" as "there are `≪Z²log Z` triples (h,v,N)".
* The Brun–Titchmarsh bound before (8) is superseded by (8); keep it or drop it, and the label can then drop BT.
* Note that "m>2y" is implied by (6) and is used only for `|y−y′|<m`.
* Update the Review line after the fixes.

**Triage:** NULL for STATUS, as proposed. If the orchestrator wants to keep §1 and §4 as a scoped exit classification, they
merge into EIGHTH's FRONTIER §6 line (same root cause), not a new line, and only after EIGHTH §5 is reviewed.
