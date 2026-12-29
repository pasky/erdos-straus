# Hostile cross-lab review E of z132 SMOOTH at `e93a0524a`

Reviewer: Claude Opus (cross-lab relative to the Astra author). Reviewed object: `git show e93a0524a:notes/z132/SMOOTH.md`. §§0–4 were present at checkpoint `54da75e07`, and §§5–8 (100 lines) are new in `e93a0524a`. The diff `54da75e07..e93a0524a` touches only the note: there are no lane scripts or data. z131 and z129 references were read at `471e59584`, as the note pins them.

**Verdict: ACCEPT-WITH-FIXES** as a CONDITIONAL partial-descent note. I found no CLAIMED proof of ES and no major flaw. The main deduction (§§5–7 ⇒ (1)) checks out line by line at the exponent level, conditional on (Q) and the inherited inputs. **Triage: NULL** (agreed). STATUS delta: none.

## 1. What was checked by hand

### 1.1 Exponent ledger (§2 (3)–(4)), all i ≥ 2
The exponents below are powers of w, ignoring log factors:

| i | α_{i−1} | σ_i | α_i (≈ 2B_i) | d_{i−1}, log D | wδ_i |
|---|---|---|---|---|---|
| 2 | .98 | .9825 | .985 | .991 (÷ (log w)^{1 or 2}) | .9925 |
| 3 | .985 | .98625 | .9875 | .991 | .99375 |
| 4 | .9875 | .988125 | .98875 | .991 | .994375 |

Every comparison in (4) holds for fixed i as w → ∞: `α_{i−1} < σ_i < α_i < .991 < (1+α_i)/2`. The margins are about `10^{−3}·2^{−i}` in the exponent, so the result is ineffective (see fix F5). `B_i=(1−η)w𝒟(a)` with `a=1+δ_i−O(1/hw)`, so `2B_i≈w^{α_i}`. This is exactly the loss that (2) absorbs.

### 1.2 Normalisations of the supply (§4) vs. the counting rule (§5)
I recomputed the per-b heuristics independently.
* With `S=2^J e^{−σ_i}/E` (note: **E**, not D; I first misread this, and the note is right): labels per b ≈ `2^{d_{i−1}} S 2^{−J} e^{−B_i}/log S ≈ 2^{d}e^{−B−σ}/E`. This matches `Sm` in §4.
* Each label carries about `2^J X/(E n) ≈ e^{σ_i}` roots c with `E|c` in V_i. This is consistent with the spacing arc `2^{−J}e^{σ/2}`.
* The total tuple count from (13), (17) and `∑_s 1/φ(4Ds) ≍ 1/D` is `X/(DE)e^{−wI−B}`. This agrees with (#b)·(labels per b)·(roots per label). The upper and lower bounds are therefore consistent; there is no hidden D/E mismatch.

### 1.3 Induction / Cauchy step (§7)
Pigeonholing over the `2^{d}` keys gives `T_g ≥ X/(DE)e^{−wI−B−O(σ)}`. The bound (18) is smaller by `e^{−.0008w^{α_i}+O(σ)}`, and σ_i = o(w^{α_i}). Cauchy against (19) gives `(X/E)e^{−wI′−2B−O(σ+w^.98)}`; the D² cancels exactly. Two cross-checks:
* The result never exceeds the trivial total `(X/E)e^{−wI′}`.
* The 2B loss comes only from (20), which drops `e^{−B}` from both `𝔼A` and `W_D`. If those factors were kept, the heuristic `∑K² ≈ X/(ED²)e^{wI′−2wI−2B}` would make the loss cancel. The note's version is lossy but valid.

The diagonal fits iff `log D ≤ w(I′−I)+B`. This holds by (15) together with `I ≤ I₀+O(δ_{i−1})` (the uniform constant in (15), or the launch) and `log D = o(wδ_i)`.

### 1.4 Off-diagonal at giant q (§5 (13), §7 (19)–(20))
* **Same-q reduction.** Every q here has `q ≥ p^{.05−o(1)}` and `F_g(c) ≤ 4pL+4X²`, so at most about 21 giant q per c.
* **Labels at one q.** The labels (P,s) and (P′,s′) at one q give `P≡P′ mod D` (from (12) mod D) and `P′/P∈(1/4,4)`.
* **Distinct labels give distinct b.** `b=b′` would force `q | s−s′` with `|s−s′|<S<q`, hence `s=s′` and then `P=P′`.
* **Common roots.** I checked by hand that the two quadratics `(Pq+1)²+64pfs²` and `(P′q+1)²+64pfs′²` have no common complex root.
* **Multiplier sum.** `∑_{s,s′}1/φ(4D[s,s′]) ≪ w^{O(1)}/D` via `∑ gcd/(ss′)`.
* **(20) bookkeeping.**
  * #pairs ≤ (A·H)·H·O(W_D): one class mod D, ≤5 dyads.
  * Bands and medium primes are independent in the model, and `𝔼H²=e^{O(K₀)}`.
  * Off the exceptional set, `W_D ≤ e^{wI′+O(w^.9)}/φ(D)` needs `wΔ(u) ≥ log φ(D)`, which holds since `Δ≥.3`.
  * On the exceptional set, Cauchy gives `L^{−50}·L^{15}`, which is negligible.
* **Additive remainders.** `L^{−500}` times `∏(1+3λ_v)≤L^{6+o(1)}` stays far below `X/(ED²)e^{wI′−2wI}≥X L^{−2}/(ED²)`.
* **Tiny-error scale in (13).**
  * Bonferroni at order ≈10⁴w with remaining mass ≤10w gives relative error ≤(e/1000)^{10⁴w}=L^{−5.9·10⁴}.
  * The absolute term sum `e^{30w}=L^{30}` against the (Q) error `L^{−1000}` per unit model probability leaves `L^{−969}`. Both fit in `L^{−500}`.
  * The TV replacement costs `O(L^{1−10⁹})`.
  * The GRH main term for `∑ρ_g(q)/q` has relative error `p^{−.025+o(1)} ≪ L^{−1100}`.
  * The (Q) ranges are respected: `M ≤ P²·e^{O(10⁴wL e^{−w^.98})} ≤ Z` since `4w e^{−.1w^.98}→0`, and `X/Z ≤ Q ≍ XS/P ≤ XL^{−20000}`.
* **Model independence of q-digits and c-digits at a common medium prime.** This is precisely the content of (Q). It is not an extra assumption hidden in §5.

### 1.5 Profile bookkeeping (§6)
* **(15) lower bound.** Jensen plus `𝒟(1−x)≥x²/2` gives `ȳ≥1−.047δ`. The tangent at 2 gives `(I−I₀)/δ ≥ .658(1−o(1))`.
  * Numerically, the worst case found was .663–.728 for δ∈[.003,.3] (uniform profiles, and random 20-block perturbations never did better). That leaves a margin of ≥.11 over the claimed .55 before the η = o(δ) correction.
  * The full-prefix Δ came out as .388–.563, which is ≥.3 ✓.
* **(16).** Forced hits give u_j ≥ a, the excess has rate 𝒟(u−a), and `.001w^{α_i} ≫ w^.6 + w^.1 log w`.
* **(17).** Recomputed `j log(hw)−log j! = hw(1−𝒟(a))+O(log)`, which sums to `(1−η)w−B_i`.
* **(18).** Mertens gives `∑1/φ(4Ds) ≪ 1/D`, and `L^{−500}=e^{−500w}` is absorbed since I<1.
* **Launch (§2).** I checked that MESH (1)–(3) apply:
  * the band and `1+64pfs²` omissions fall within MESH's `w^.4` reciprocal allowance;
  * `log D₁≈2w^.991/log w≤.01w`;
  * `I−Δ≪w^{−.02}` follows from `ν(t)≥e^{−O(w^.98)}`;
  * MESH §5's Cauchy then gives `I≤I₀+O(w^{−.01})=I₀+O(δ₁)`.
  * MESH (4) is not used, as the note says.

### 1.6 §3 AP refinement (claimed not to need (Q))
I reconstructed the argument and it is sound relative to MESH §4:
* The binary column vectors in a (d_v+1)-dimensional F_{l₀}-space are fixed by d_v+1 coordinates, since 0≠1.
* Pivots that are independent mod l₀ are independent over ℚ, and the integer minor has |det|≥1.
* The image of the integer matrix on (ℤ/D)^× has size ≥φ(D)^k when k is the minimum rank mod each prime dividing φ(D). This follows from Smith normal form on every primary cyclic factor. Brute force agreed on 150 random {−1,0,1} matrices over D∈{15,21,35,45,63,105}, with 0 violations.
* Brun–Titchmarsh at `l≥L^{10⁹}≫D²` costs a constant per column. There are ≤100w columns, so the cost is `e^{O(w)}`, which becomes `e^{O(w^.9)}` after the n-th root. This was the step I most suspected, and it is fine.
* The summation order (fix assignment, then nonpivots, then pivots) is legitimate.
* The geometric sum over k gives `max(1,(e^{w(Δ+h)}/φ(D))^n)`.

### 1.7 Supply spacing and the lock
**MANY §5 at slack d=⌊3σ_i⌋:**
* `δ/ξ=100w^{.9}/d≤34w^{−.08}<w^{−.04}`.
* Initial successes needed: `≤J−d/6+d/139 < J−d/8`, so at least d/20 failures are needed.
* `log(20J/d)≤.018 log w` against `.04 log w` gives `exp(−Ω(σ log w))`.
* The near-period error `4^J/L^{10⁹}` is negligible.
* The arc `e^{σ/2}2^{−J}` is at least `2^{−J+σ/2}`.

**SIDESTEP/INTERSECT compatibility of (10):** `x≍Xsu∈[p^{.049},p^{.051}]`; P within `[e^{L/e^{3w^.98}},e^{L/e^{.5w^.98}}]` by (5); the unit class modulus `4suD≤L³≤L^{10}` is allowed by SIDESTEP §5.

**CHARGE lock:**
* Reciprocity gives `(g/n)=1` for odd g and n≡3 (4).
* k is integral and k≡3 (4); `x=AV`, `(V,c)=1`, `d=A/g`, credit A, debt c.
* The CHARGE (2) left sides are ≤`p^{.7+o(1)}` (`x²W²/k²≈p^{.2}`, `R≈p^{.2}`, `x²R²W⁴/k²≈p^{.7}`).
* Replay: 300 random instances (p~10⁷–10⁸ in Mordell classes, D|b, g|D, actual roots c) satisfied every identity.

### 1.8 Plausibility of (Q): a falsifier search (EVIDENCE only)
I looked for obvious obstructions and found none. Genus characters do not couple q to c, because the cofactor `m=F_g(c)/q` absorbs them: `(q/p)=(m/p)` and `(q/l)=(m/l)`. When primes of M and K overlap, nothing is forced either.

**Toy replay** (pure Python, 1 process, <90 s, `ulimit -v 2000000`, mktemp scratch):
* Setup: p≈10¹⁸ in a Mordell class, X=10⁶, q∈(10⁵,2·10⁵], in the hard regime `MQ/X≈100–1040`.
* Moduli: M∈{1009, 10403, 1001, 1013}, K∈{1,8,4,24,56,91,9} (including M,K sharing 7 and 13), g∈{1,15,105}.
* Result: χ²/dof = 0.94–1.06 per class. The observed totals match `∑2Xρ_g(q)/q` to within 0.1%.

This only says there is no gross local bias at a toy scale where q≈p^{.28}. It says nothing at `q=p^{.05}` or at the precision `L^{−1000}` that (Q) requires. §8's "scale barrier" assessment is fair: the trivial count needs `MQ≤XL^{−1100}`, the application has `MQ/X≫S`, and no fixed-discriminant root-equidistribution theorem (Hooley, DFI, Tóth type) reaches discriminant ≈q²⁰. (Q) is an honest open hypothesis.

## 2. Required fixes (by location)

* **F1 (§0 Label).** "the applicable inputs in §§1–7" is too vague for a note whose §4 and launch inherit large stacks. Name each dependency with its pin:
  * MESH §§1–5 (launch and §3);
  * MANY §§3–5 (unsigned/diagonal moments, lower sieve, spacing);
  * SIDESTEP §§1–3, 6–7, plus §5 (4) with its own inputs (INTERSECT §2 unmasked, REGISTER §2, WIDE §§2,7, CORREL, SIEVE §2.1, Hughes internals);
  * INTERSECT §6 (9);
  * CHARGE §3.

  Also state whether INTERSECT §1 (1) is used. I believe it is not, because the signed part goes through SIDESTEP §§6–7. Relatedly, the sentence "Unlike the two z131 estimates" should say that those estimates have proposed (internally reviewed, unrefereed) proofs.
* **F2 (§0 Result; §1 after (1)).** The word "correction" is ambiguous. Only the coefficient G=g∣D_{i−1} comes from a fixed menu of `2^{d_{i−1}}=(log p)^{o(1)}` integers. The multiplier s_i ranges over about `L^{log 2}` integers in (S/2,S]. Say "coefficient G" explicitly, to avoid a reader inferring an L^{o(1)} credit menu.
* **F3 (§7 first paragraph).** "q=p^{.05+o(1)}" should read `q=p^{.05−o(1)}` (q≍XS/P with P superpolylogarithmic). State the explicit bound: at most about 21 such q per c.
* **F4 (§5 before (13)).** Say explicitly that the enlargement of the c-interval to (0,2X] and of q to dyads is a pointwise upper bound applied **before** the signed Bonferroni expansion, so that it is monotone.
* **F5 (§0 Scope).** Add the standard "no effective onset; numerically vacuous" sentence. The comparisons in (4) have exponent gaps of about 10⁻³·2^{−i} and log-power factors, and they inherit MANY's `w>exp(600)`-type spacing requirement.
* **F6 (§7 diagonal sentence).** Write the inequality out, `w(I′−I) ≥ .55wδ_i − Cwδ_{i−1} ≥ log D`. Note that C is the absolute constant of (15) (or of the launch), so it does not accumulate along the chain.
* **F7 (§4 after (9)).** `Sm` omits the `1/log S` factor from `∑I_s≫S/log S`. It is harmless inside `O(σ_i)`, but say so.
* **F8 (§0 Review).** Update it to cite this review, and record the review state of the inherited inputs it relies on.

There are no required changes to the mathematics.

## 3. Coverage: what was not checked
* I did not re-prove INTERSECT (9), SIDESTEP (4)/§§6–7, MANY §§3–4 moments, MESH §4, Hughes internals, GRH or the CHARGE §3 proof. For SIDESTEP and INTERSECT I checked only range and length compatibility of (10).
* I did not do a line-by-line audit of the §4 Chebyshev and CRT transfer constants beyond the exponent comparison `log(Sm) ≫ c₀σ_i`. That comparison needs `w^{α_i}+log E = o(d_{i−1})`, which holds.
* (Q) is unverified, of course; the toy replay is not evidence at the relevant scale.
* No Lean. No priority check. Toy checks are listed in §1, and their scripts were not committed, per the review instructions.

**Scope agreed:** the result covers a fixed large hard prime and individually selected levels. It does not cover minima over levels, debt one, ES or an effective onset. The chain ends at debt `p^{.05+o(1)}`. Nothing in the note forces (Q).
