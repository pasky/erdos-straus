# Hostile cross-lab review (Opus) — z132 SMOOTH at `e93a0524a`

Reviewed object: `git show e93a0524a:notes/z132/SMOOTH.md`. The diff `54da75e07..e93a0524a` contains only this note: no scripts or data. The inputs were read at the note's pin `471e59584`: MESH §§1–5, MANY §§1–6, SIDESTEP §§1–7, the INTERSECT §0 and (9) window plus corollary, THREE, the CHARGE §3 lock statement, THIRD §9 and HARMONIC §6.

**Verdict: ACCEPT-WITH-FIXES.** The label CONDITIONAL on (Q) and the z131 estimates is correct. I found no gap in the deduction (Q) ⇒ (13) ⇒ (18)–(20) ⇒ induction. I also found none in the unconditional §3 AP-inverse bound or the §4 forward-supply adaptation, at the level of detail checked (see coverage). The required fixes concern quantifiers, scope wording, notation and triage. None changes a conclusion. **No CLAIMED proof of ES. No major flaw.**

## 1. What the note actually proves (restated adversarially)

At one large hard prime p, assume (Q), INTERSECT (9), SIDESTEP (4) and the standard inputs. Then for each fixed r there is a chain of r+1 selected levels whose unrestricted minima form the chain (credit, debt) `(1,H)→(H,b₁)→(b₁s₂,b₂)→…`. Each later correction g divides a pre-chosen bank `D_{i−1}` with `2^{d_{i−1}}=L^{o(1)}` divisors. Every drop is **by a bounded factor**: `b_{i−1}/b_i∈(2,8)` because `V_i=(X/4^{i−1},2X/4^{i−1})`. The last debt is still `p^{.05+o(1)}`, so in log scale the descent makes no progress. What is new is that this works with fixed menus for any fixed r, conditionally. The unconditional §3 lemma, a class-restricted inverse bound that saves `φ(D)`, is the reusable part.

## 2. Line-by-line checks of the main deductions

**§1–2 parameters and (4).** I checked every comparison in (4) as power or log-power relations:
* `w^{α_{i−1}}=o(σ_i)=o(w^{α_i})`.
* `w^{α_i}+log E=o(d_{i−1})`: the power gap is .001 against `(log w)^{2i−2}`, and `log E/d_{i−1}≍2/log w`.
* `log D_{i−1}≍2d_{i−1}log w=o(wδ_i)`, using `(1+α₂)/2=.9925>.991`.
* `δ_{i−1}=o(δ_i)`, with ratio `w^{.005/2^{i−1}}`.

The scales also check:
* (5): the bottom of the last block is `≥L/exp(w^.98+hw)≥L/exp(2w^.98)`.
* `S=L^{λ(1−η)(1+δ)+o(1)}<L`.
* The (Q) dyad range is `X/Z≤Q≍XS/P≤XL^{−20000}`, using `2w≤e^{.1w^.98}`.
* All moduli stay `≤Z` even with Bonferroni order `10⁴w`.

The launch reading of MESH also checks:
* `I−Δ≪w^{−.02}` follows from ν-mass `e^{−O(w^.98)}`, (2) and (3).
* MESH §5 then gives `I≤I₀+O(w^{−.01})=I₀+O(δ₁)`.
* 𝓜 is an admissible MESH M: the omissions have mass `O(w^.3)` plus `O(L^{3−10⁹})`.

**§3 (unconditional, model).** This is correct. The key step is the image bound. Let `Ψ:((ℤ/D)^×)^{cols}→((ℤ/D)^×)^{n−1}` be given by the integer matrix A. Then `|imΨ|≥φ(D)^k` with `k=min_{ℓ|φ(D)} rank_ℓ A`: on each primary cyclic factor, the Smith form over `ℤ_ℓ` has at least k unit invariant factors. Using F_{l₀}-tail spaces is legitimate for three reasons:
* Binary columns inject into `F_{l₀}^n`, including at `l₀=2`.
* The (d_v+1)-row entropy count only needs that injectivity.
* F_{l₀}-independent pivots have a nonzero integer minor, so the real cofactor/interval argument of MESH §4 applies.

The order of summation (pivots for fixed actual nonpivots, then nonpivots in their classes) avoids circularity. Brun–Titchmarsh per class costs `C^{#cols}=e^{O(w)}`. After the n-th root this is `e^{O(w^.9)}` with `n=⌈w^.1⌉`. The bookkeeping is `φ(D)^{#cols−k}·∏(C·mass/φ(D))=φ(D)^{−k}C^{#cols}∏mass`, and there is no hidden determinant loss. Markov at `e^{Cw^.9}` gives exception mass `e^{−(C−O(1))w}`.

**§4 forward supply.** I checked:
* m_g: no-hit `−w+O(log w)`, and per-block `hw(1−𝒟(a))−λj` give `−λJ−B_i−ηw`.
* m_{gg′}: here `gg′` is nonsquare.
* The diagonal: `2^d e^{−λJ}→0`.
* Chebyshev: the exception is `π E2^{−d}e^{B+σ+O(w^.98)}`, which by (4) is `≤e^{−wI−c₀σ}`.

The interfaces with SIDESTEP §§6–7 and INTERSECT (9) match:
* `m=uP` lies in (9)'s window `[exp(L/e^{3w^.98}),exp(L/e^{.5w^.98})]`.
* The upper-subinterval prime is supplied by (5).
* `|ν|<S<L`.
* The class modulus is `4suD≤L³`.
* The marks are two classes avoiding `0,s−u` by the omission of `1+64pfs²`.
* `b≡0 mod D` becomes `mk≡−u mod 4suD`.

Spacing with slack `3σ_i` is also fine:
* `δ_sp/ξ=33w^{.9}/σ≤w^{−.04}` because `σ≥w^{.9825}`.
* At least `≈.375σ` failures are needed, and the note's `d/20=.15σ` is conservative.
* The binomial cost is `e^{−Ω(σ log w)}`.
* The arc fits since `nλ≍4Xe^{−σ/2}/E<|V_i|/E`.

**§5 (13) from (Q).** This is sound.
* Expected count per label: `XΛ(R)/(ELφ(k₀))`, matching my independent heuristic.
* Bonferroni is used only pointwise. (13) is an upper bound, but it has signed terms, so two-sided (Q) is needed exactly as stated.
* The absolute term sum is `≤∏(1+2p_v)=e^{O(w)}≤L^{30}`, against `L^{−1000}`.
* The main term ρ_g(q) has a nonprincipal (·/p) part since `p∤K`.
* q-classes for the b-tests are units because `1+64pfs²≢0`.
* TV: per-prime marginals differ by `ρ/(v−1)−ρ/v` and joint hits are `O(1/v²)`. The resultant primes and primes of PP′ give `O(L^{1−10⁹})`.
* No common complex root: q has real part `−1/P` and imaginary part `±8s√(pf)/P`, both checked.

**§6 (14)–(18).** I verified (15) by hand: Jensen gives `ȳ≥1−.0447δ`, and the tangent at 2 gives `≥(1−η)(I₀+.6585δ−o(δ))`. Numerically, random admissible profiles gave `(I−I₀)/δ∈[.68,.78]` and `Δ≥.39` (δ=.3…​.01). (16)–(18) follow, using `.0009w^{α_i}≫w^.98` for `i≥2`.

**§7 (19)–(20) and the induction.** I checked:
* Same-q reduction: `O(1)` prime factors of size `p^{.05−o(1)}` in `F_g(c)≪pL`.
* Diagonal: `De^{w(I−I′)}≤e^{O(w^.98)}` from `I′−I≥.55δ_i−O(δ_{i−1})` and `log D=o(wδ_i)`.
* Off-diagonal: one factor `1/D` from `φ(k₀)` and one from `P′≡P mod D` (a genuine compatibility consequence of (12)), then `Σ1/[s,s′]≪(log S)³`.
* (20) factorization: band and medium parts are independent, P′_med lies in one class and O(1) dyads, and `Δ(u)≥.3` makes `max(1,·)` the second branch.
* The exception branch: `𝔼A⁴≤L^{30}`.
* Cauchy gives `(X/E)e^{−wI′−2B_i−O(σ)}`. Both D's cancel and `2B_i≈w^{α_i}`, which is (2) at i.

The loss constants do not compound, since each new loss `O(w^{α_{i−1}})` is `o(σ_i)`. Self-consistency also holds: arrivals per c of profile u are `≈e^{w(I′−I)−B}/D≫1`, and the second moment is the square of that, so near-full reach of profile-u c's is the expected outcome, not an artefact.

**Lift and lock.** The lift satisfies `(4A−1)k=p+4A²c²/g` with `k=4AV−p≡3 (4)`, and `(U,x/g)=A/g`. The lock ranges in CHARGE §3 (2) give `p^{.2},p^{.7},p^{.5}<p^{.95}`.

## 3. Challenges and debate

1. **How strong is (Q)?** Each pair (q,c) gives a reduced-type form `[q,2c,(c²+4pg)/q]` of discriminant `−16pg`, i.e. a CM point at height `≈2√(pg)/q≈p^{.45}`. (Q) asks for equidistribution of these points in a very deep cusp under level-M congruences, with relative error `L^{−999}`. Duke-type theorems with any known subconvexity say nothing at that height, since the cusp measure is `p^{−.45}`. So (Q) is far beyond current technology. It is still not obviously false: I found no local or Archimedean obstruction, and the random model has ample headroom.
2. **§8 understates the scale.** One label already needs `MQ/X≫S`. Two labels have `M≥[P,P′]≈P²`, so `MQ/X≈PS` with `P=exp(L/e^{2w^.98})`: super-polylogarithmic, `X^{o(1)}` but not a log power. Bonferroni marks push this up to `≈ZS/P`. State this explicitly.
3. **Value of the conditional result.** The drops are bounded-factor and cannot be iterated with r→∞ at fixed p: δ_i must increase, α_i→.99 saturates the tilt, and d_i shrinks by `(log w)^{2i}`. The note says so in §8. The Result line should not let "any fixed number of strict whole-debt decreases" read as log-scale progress.
4. **Barrier compatibility.** This is not stated sharply enough in the note.
   * THIRD §9 excludes small global Γ only at entropy-qualified labels, `2^{ω(n)}≥sL^{.30}`. SMOOTH's labels have `2^{ω(n)}/s≈2^{K₀+1}e^{σ_i}E=L^{o(1)}`, so they fail that test, and the population differs (MESH rather than DENSE §4).
   * HARMONIC §6 restricts g to products of M′-primes of b in the COSINE profile. SMOOTH plants bank primes `≤2w²` at cost `1/D`, which the tilt repays.
   * So there is no conflict, but the note should say why.
5. **Square falsifier.** (Q) is plausibly true for p a square too, and §§5–7 would survive. The square falsifier is passed only through §4's sign (SIDESTEP's nonprincipal twist), as the F1 row says. That is acceptable.

## 4. Required fixes (by location)

* **F1 (§1, (Q) and the theorem quantifier).** State that the implied constant in (Q) is absolute, or bounded by an explicit `L^{c}` with `c≤400`. The theorem should read "for every sufficiently large p (depending on r and that constant) in the six classes for which (Q) holds". (Q) is a per-p hypothesis, and the threshold must not depend on p through (Q).
* **F2 (§0 Scope/Result).** Add two points:
  * Each drop is by a factor in `(2,8)`.
  * The argument is numerically vacuous. For example, (4)'s `w^{α_r}=o(d_{r−1})` needs roughly `w^{.001}≫(log w)^{2r−2}`. My replay of the (4) margins puts this at `log₁₀w≳10⁴` for r=3, and around `3·10⁴` to `10⁵` for r=6. The spacing alone needs `w^{.0425}>33`.
* **F3 (notation).** Remove these clashes:
  * λ=log 2 vs λ_v (§5–7).
  * K (q-modulus) vs K(c) vs K₀.
  * A: product count in (20) vs A=bs in the lift (same §7) vs A_{sg}.
  * H: first debt vs band count vs H_a.
  * E=D_i vs E_{sg}.
  * U: profile set vs lift root.
  * l: label count vs prime l vs l₀.
  * v: unit class, block index and prime.
  * u: second multiplier in (10), output profile and lift variable.
  * k: level, cofactor n/P, rank in §3 and k₀.
  * The spacing paragraph's undefined "d" should be written as `d_sp:=⌊3σ_i⌋`.
* **F4 (§3, after (6)).** The claim that (6) also holds "for actual c in V_i, even within E|c" is asserted without proof. It is not used in §§5–7, so either prove it or mark it as an unused remark.
* **F5 (§8).** The one-sided and averaged sufficiency claims are implications given as sketches. Label them as sketches. For the one-sided variant, note that the complement trick gives the lower bound only over c-classes, using actual `N_q` for the q-classes, and needs `M≤Z`. Fix the scale statement as in §3.2 above.
* **F6 (§0 Triage and §1 references).**
  * Triage should read: NULL for STATUS; (Q) at most a FRONTIER §7 open sub-problem with its scale barrier, not a STATUS §2 TARGET (no proposed proof, and no progress below `p^{.05}`); the §3 AP-inverse lemma noted as a reusable method.
  * Add the THIRD §9 and HARMONIC §6 compatibility sentence from §3.4 above.
* **F7 (pins).** CHARGE is z129, so "all z131 references use 471e59584" should cover it explicitly. In §4, cite (9)'s M-window by number.
* **F8.** Update the Review line with this report.

## 5. Independent replays

All replays used scratch directory `/tmp/smoothrev.uH4PCL` (mktemp). Each ran as one process with `uv run --offline --no-project`, `ulimit -v ≤3GB` and under 90 s, except one image run of about 100 s. No files were kept in the repo.

* **Identities and inequalities:**
  * `H_a(z)−1=𝒟(z)−𝒟(a)−𝒟(z−a)`: maximum error 1.8e−15 over 20,000 random points.
  * `𝒟(1−x)≥x²/2` on [0,1]: minimum 0, at x=0.
  * Binary-entropy bound `binom(zN,aN)≤e^{NH_a(z)}`: 0 violations in 251,930 cases.
* **(15) constants:** 4,000 random admissible profiles per δ∈{.3,.1,.03,.01} (N=50 blocks). Minimum `(I−I₀)/δ` was .681 (≥.55 claimed), and minimum Δ was .393 (≥.3 claimed).
* **Reciprocity:** `(g/n)=1` for `n=4bs−1, g|b`: 0 violations in 20,000 cases. `(−p/n)=−(n/p)` for p≡1 (4): 0 violations in 20,000 cases.
* **§3 image bound:** 280 random {−1,0,1} matrices (≤3×4) for D∈{15,21,35,105,77,221,195}, by brute-force subgroup closure. `|imΨ|≥φ(D)^k` held with 0 violations, and equality held in 261 cases.
* **Lift algebra (outside the asymptotic lock ranges):** 1,884 toy cases with p≈10^{15–16} in the Mordell classes, prime n=4bs−1, g|D|b. Integrality, k≡3 (4), x=AV, `(V,c)=1`, `(U,x/g)=A/g`, credit A and debt c all held in 1,884/1,884 cases. 1,583 had 0<k<p. The lock minima were not tested.
* **(Q) toy at the right discriminant shape:** random prime p≈10^{120}≈Q^{20} (Q=10⁶, X=10⁸, primes q∈(Q,2Q]). Class counts `#{c≤2X: c≡a (M), q|c²+4pg}`:
  * MQ/X≈10, four (g,M,K,v) settings, 24 classes: χ²≈30.5/24, maximum deviation 3.1σ.
  * MQ/X≈100, 40 classes: χ²/dof .56, maximum deviation 2.2σ.

  This shows no gross bias, but it says nothing about `L^{−999}` uniformity or `MQ/X≈PS`.
* **(4) margin replay:** symbolic or log₁₀ check for r=3,4,6, as in F2.

## 6. Coverage and what was not checked

Checked by hand: all of §§0–8 of SMOOTH, at line and exponent level, and its interfaces with MESH (launch), MANY §§3–5, SIDESTEP §§1–3,5–7, INTERSECT (9) and its corollary (statement and window), CHARGE §3 (statement only), THIRD §9 and HARMONIC §6 (conflict check).

**Not checked:**
* the proofs of INTERSECT (9) and SIDESTEP (4), the Hughes internals, GRH, or the CHARGE §3 proof;
* the truth of (Q) in any regime beyond the toy;
* MANY §5's spacing lemma beyond the parameter substitution;
* the inclusion–exclusion transfer constants beyond order of magnitude;
* the Bonferroni bookkeeping of MESH §3 as reused here;
* priority or literature on root equidistribution with discriminant `≫q^{20}`;
* numerical realization of any asymptotic statement.

**Triage:** I concur with NULL; STATUS delta none.
