# UNIFORM — the varying-numerator transfer, with two distinct spectral inputs

## §0

Result: The level-average argument of HN §9 transfers to `4≤m≤(log N)^5`; in particular its internal (EFF) theorem suffices for MN4's sharp-order density transition without any new Selberg input. The older (SEL_m) route is separate.

Label: PROVED relative to the internal, unrefereed HN (EFF) chain and the following inputs. **Independent of (SEL_m) and GLN.** §3 also gives the older route, CONDITIONAL on (SEL_m) in place of the exceptional-spectrum argument. No external Selberg verification is adopted or validated here.

* Spectral: HN §4 Sobolev duality with orbifold weights and MN4 §2.1 separation, HN §5 Prop. 5.1's ordinary variance argument transferred as in MN4 §2.2 (without its (SEL) step), Drappeau Prop. 4.7 at fixed `ε₁=1/100`, and congruence spectral decomposition including unitary scattering and only residual constants (HN:1923–31, Iwaniec §11 and Huxley, locators not independently reverified here). HN §9 Cor. `E:DI7`, proof of Prop. `E:var`, Selberg 3/16, and Appendix A Thm `A:eff` relative to (B1)–(B5) and TTL3 as scoped in §2 below.
* Arithmetic: MN4 §§1–3 (R117) and the inputs of TTL Thm 8.1/HN §8, including Elsholtz–Tao (ET) reduction and Thm 7.1, MN3 Prop. 2.3, Pólya–Vinogradov, Weil, Brun–Titchmarsh, Selberg's upper sieve, Mertens, standard class-number and divisor bounds. For (6) also MN2 Prop. 3.2 and Lemma 3.5 as corrected in §5, density paper §8.3 (including Shiu), MN3 Prop. 2.5/Thm L′ and PNT. The upper half uses MN2 Thm U (ineffective; inputs in §5).

Scope: Dyadic **prime densities** for varying numerators, not an individual prime, a threshold constant, a limiting profile, or an exceptional-set improvement for ES. Internal comparison only.

Review: four cross-lab hostile Opus reviews, all ACCEPT-WITH-FIXES. Links resolve on integration; fixes in this revision not separately re-audited.

* At `21e9cf5a8`, [A](../../data/z133/xreview/REVIEW_UNIFORM_OPUS.md) `bbe0ef2fc` and [B](../../data/z133/xreview/REVIEW_UNIFORM_OPUSB.md) `a0571981d` checked §§0–2 against HN §9 and MN4, including (EFF)'s scope, the level and character changes, shifted Mellin weight and strip accounting. A also inspected the appendix induction/conversion. Numeric checks of the exponent algebra: 20,000 and 200,000 samples respectively.
* At `def434d3b`, [C](../../data/z133/xreview/REVIEW_UNIFORM_OPUSC.md) `f39c233f9` checked §§3–6 and their interfaces to §§1–2, including Drappeau Prop. 4.7, PW v2, (5), and the reductions (`4≤m≤24`, primes `p≤43`); [D](../../data/z133/xreview/REVIEW_UNIFORM_OPUSD.md) `14b009179` checked §§0–6, including symbolic exponents, both spectral routes, assembly, thresholds and the dichotomy/Type II parametrization (`4≤m≤13`, primes `p<60`). No independent full reproof of the inherited HN/TTL3 estimates, MN4 mass lemmas or Thm U, external priority search, review of the Math Notes comparison or Lean replay. [R117](../../reviews/exceptional-mn4-review.md) and [R120](../../reviews/es-mn-short-note-referee-r3.md) concern the older conditional argument only.

Triage: RECORD (internal; proposed upgrade of the matching lower side).

STATUS delta: proposed §1A replacement: “Matching **lower side** `ρ_rep≪L³/m` for `4≤m≤L⁵`, `L=log N`, PROVED rel. the fixed-4 mean row's HN (EFF)/(B1)–(B5)/TTL3 chain, Drappeau Prop. 4.7, MN4 §§1–3/MN3 arithmetic and MN2 Prop. 3.2 (`notes/z133/UNIFORM.md`, internally Opus-reviewed, unrefereed; expert scrutiny needed). For `m>L⁵`, `≪m^(−.35)` without spectral input. With Thm U (ineffective), sharp order `log N≍m^(1/3)`. Independent of GLN; (SEL_m) is a separate route.”

[HN](../../paper/es-typei-heegner-note.tex) = the **v3** Heegner note; [TTL](../../EXCEPTIONAL_TYPEI_LOGLOG.md) = its original conditional source. [MN4](../../EXCEPTIONAL_MN4.md) = varying-numerator working proof, [density paper](../../paper/es-mn-short-note.tex) §§8–9 = statements and sketch. The narrow point left unchecked at [HN:2128](../../paper/es-typei-heegner-note.tex#L2128) is an average over the **subset** `M=mdq²` of levels, not the fixed-4 conclusion of HN. Only the remainders can pay for enlarging that subset.

**What changes.**
* (1) applies HN §9 at `M=mdq²`, keeping track of the m-loss.
* (4) and (6) retain the stronger `NL²/m` and `L³/m` bounds from the unconditional large-c estimate.
* §5 corrects the missing coprimality qualification in the historical count.

## 1. Input and output of the level average

Write `L=log N`, `4≤m≤L⁵`, `mCAD≍N`, `c≍C≤N^η`, `a≍A`, `D<d≤2D`. Set `δ=|log(A/D)|/L`. In the spectral cells of MN4 §2.7 (b2),(b3),(b5), `D<A`, so `δ=log(A/D)/L>0`, `A≥N^.30` for small fixed `η,η₁`, and the selected divisor scale `F'` satisfies

```
1 ≤ F' ≪ A√(mD),                 (1 + A/F')^(1/2) ≪ N^(δ/4).
```

Indeed in (b2) take `F'=E` only for `k=⌊δL⌋≥2j`, `C=2^j`, so `A/E≪c≪exp(k/2)`; in (b5) take `F'=F` only for `k'=⌊(β−1)L⌋≤k/2`, so `A/F≪exp(k/2)`; in (b3) take `min(E,F)≫A` and use `ef=ma²d+1`. The factors implicit in these scale inequalities are absolute; `E≍N^β/C`, `F≍N^(1+α−β)`, `A=N^α`, `b≍N^β`.

Fix odd squarefree `q≤N^(1/50)` with `(q,2mc)=1`. Restrict d to `(q,d)=1`, so `(q,2mcd)=1`: the fixed-d Selberg weights vanish on q divisible by any `ℓ|2mcd`, and we sum absolute errors, so interchanging the sums does not impose any independence of the weights from d. Write (`T=mD` here, **not** MN4's low-D cutoff `T₀=L^100`)

```
T=mD,  t=md,   M=tq²,  M₀=2Tq²,
λ≍A/(qF'),    Y_d=1/(qF'√t),   Y₀=1/(qF'√T),   λ₋=min(1,λ).
```

Use the boxes `ψ_d=φ(x/λ)W(y/Y_d)` of MN4 §2.4 in `u=(-a+i/√t)/(qf')`, `f'=e` or `f`. Choose common `λ=λ₁/q` and fixed smooth weights across d: they cut `a/f'` and `1/f'` at fixed scales, independently of q,d. A bounded number of overlapping boxes majorizes any dyadic rectangle in `(a,f')`; for each chosen cusp, each tuple is in boundedly many enlarged cells. This is because `f'` and `a/f'` recover `a`, and at fixed `(a,d)` the complementary divisor is determined. In particular one need not cut `n` or `b` by a d-dependent weight. Here `M₀≥q`, `0<Y₀≤1` and `Y₀/√2≤Y_d≤Y₀`. Choose `𝓛=C_*L` with an absolute constant large enough to dominate both `log(2+1/(λ₋Y₀))` and `log(2+1/(λY_d)+1/Y_d+M)`, possible by the polynomial ranges. Then `Y_d≤λ𝓛^(−3)` for large N since `λ/Y_d≍A√t≥N^.30` up to an absolute factor. These are the box hypotheses of HN Prop. 5.1 and §9.

**Averaged error.** Let `E_d(q)` be MN4 §2.4's left-hand difference (box count less local density times model mass). For `0<ε≤1/4`, with `C_ε≥1` as in [HN §9, prefix sums](../../paper/es-typei-heegner-note.tex#L1784),

```
Σ_d |E_d(q)|/(AD) ≪ L^B C_ε^(1/2) N^(2ε) m q² N^(−δ/4).           (1)
```

`B` and the implied constant are independent of ε,m. This step uses no (SEL_m).

*Proof.* The separated-packet bound of MN4 §§2.1–2.5 **before** its variance estimate reads `|E_d(q)|≪q #Λ_{d,m}(1)^(1/2) V_d^(1/2)`, where `V_d=‖(1−Δ)(P_ψ−⟨P_ψ⟩)‖₂²`. Thus

```
Σ_d |E_d(q)| ≪ L^B q D^(1/2) T^(1/4) (Σ_d V_d)^(1/2)             (2)
```

by `Σ_d #Λ_{d,m}(1)≪D√T L`. The ordinary real-parameter and continuous contribution from HN §5, with fixed large-sieve exponent `ε₁=1/100`, satisfies

```
Σ_d V_d^gen ≪ L^B [ D A√T(1+λ) + m^(−1) N^ε₁ q^(−3/2) Y₀^(−1) ].
```

Indeed `λ/Y₀≍A√T`, `D q^(1/2)/M≪1/(m q^(3/2))` and `1/λ≪q√T≤N` for large N. We use HN's standard congruence spectral decomposition (in particular residual constants only), not absence of exceptional cusp forms.

**Change in the exceptional estimate** [HN:1824–1922](../../paper/es-typei-heegner-note.tex#L1824). For each even χ modulo q the input bounds

```
Σ_{M∈𝓜} Σ_{j exc(M,χ)} Y^(2σ_j) |Σ_{1≤n≤u} ρ_{j∞}(n)|²
  ≤ C_ε (M₀u)^ε log²(2u) (M₀+u+√(uY)) u,       u,Y≥1,
```

for **any subset** `𝓜⊂{M≤M₀:q|M}`. HN Cor. `E:DI7` (lines 1784–90) is already stated this way: the transfer is the substitution `4d→md`, `8Dq²→2mDq²` in the level and its upper bound. Use the distinct levels `M=mdq²=q·(mdq)` with character modulus `q₀=q`. No divisibility by 4, density of this subset or lower bound for its size is required: the summands are nonnegative. At infinity the character, cusp width and Fourier normalization are unchanged. Write `ℰ_d` for the even-character average of the squared exceptional projections of the periodized box series (at each χ sum over an orthonormal exceptional basis). The **proof** of the averaged exceptional variance proposition of HN §9 gives for either of its two differentiated boxes

```
Σ_d ℰ_d ≪ L^B C_ε (M₀/λ₋)^ε Y₀^(−1) [λ₋M₀ + 1 + λ₋ Y₀^(−1/2)].   (3)
```

For clarity, the proof uses the levels only in the prefix bound: `Y_d∈[Y₀/√2,Y₀]`, `σ_j≤1/4` by Selberg 3/16, and the shifted Mellin line `Re s=σ_j+1/𝓛` permits the common weight `Y=w(u)=max(1,1/(πuY₀))` **inside** Abel summation. With `Φ(u)=max_±(λ²|φ̂'(±λu)|+λ|φ̂(±λu)|/u)` the derivative is bounded by `O((2+|Im s|) Φ(u) w(u)^σ_j)`. Cauchy–Schwarz then costs `∫₁^∞Φ≪Lλ₋` times the integral against `Φ(u)du` of the prefix bound. Use `√(uw(u))≤√u+Y₀^(−1/2)` and `∫₁^∞Φ(u)u^(1+a+ε)log²(2u)du≪L² λ₋^(−a−ε)` for `a=0,1`, uniformly in ε by Schwartz decay. Reflection preserves the multiplier and exchanges signs, averaging over χ costs nothing, and the second differentiated box's factor `(Y_d/λ)²≤1` can be dropped. This proves (3), including for `λ>1`. Using constant `w=1/Y₀` instead is not justified at the required strength.

Now `M₀/λ₋≤N³`, `λ₋/Y₀≪A√T`, so the bracket in (3) including `Y₀^(−1)` costs at most

```
q²T A√T + qF'√T + A√T(qF'√T)^(1/2)
```

up to an absolute factor. Combining with the ordinary variance in (2), and dividing by `AD`, leaves, up to `L^B C_ε^(1/2) N^(2ε)`,

```
m q² (D/A)^(1/2) (1+λ)^(1/2)
  + m^(1/2) q^(3/2) N^(ε₁/2) F'^(1/2)/A
  + m^(5/8) q^(5/4) F'^(1/4) D^(1/8)/A^(1/2).
```

The first term is `≪m q² N^(−δ/4)` by the cusp choice. The last two are together `≪ m^(3/4) q² (D/A)^(1/4) (1+N^(ε₁/2) A^(−1/4))`, proving (1). In particular no `N^ε₁` sits on the degenerating first term.

## 2. Paying for the subset

Take as a black box the **internal** [HN (EFF), Appendix A](../../paper/es-typei-heegner-note.tex#L2340): `C_ε≤exp(exp(A₀/ε))` for an absolute `A₀≥1`, uniform in the character and its modulus. This is relative to HN (B1)–(B5) (trace formulae, Weil and twisted Weil, Selberg 3/16 and the full-level gap) and the [TTL3](../../EXCEPTIONAL_TYPEI_LOGLOG3.md) derivations; **not** a claim that the published `≪_ε` alone has this dependence. This is the same input as in the repository's `m=4` mean theorem, not re-audited here. In particular HN:2586–2602 notes that some fixed absolute majorants were only shape-checked. (B3) invokes Drappeau Lemma 4.2 (proof sketch); neither its constants `C_W,B_W` nor a numerical `A₀` are certified here.

In the spectral cells set `z=N^(δ/128)`, `Q=z²=N^(δ/64)` (so `Q≤N^(1/50)`), `w=128A₀/log L`, `ε=w/64`. Take an absolute onset `N₀` large enough that in particular `log log N₀≥512A₀` (thus `N₀≥exp(exp(512A₀))`), ensuring `w≤1/4`. On `δ≥w` sum (1) with Selberg weights, `Σ_{q≤Q}3^ω(q)q²≪L^B Q³`, using `m≤L⁵`. The result, normalized by `AD`, including polylogarithmic losses at `q=1`, is

```
≪ L^B exp(√L/2) N^(−11δ/64) ≪ 1/(δL).
```

Indeed `2ε≤δ/32` and `δL≫L/log L`. This includes the model-mass remainder `|r_σ(1)|` in MN4 §3.5 by (1) at `q=1`, even with weight `g(2mcd)≪(log L)³`, `g(x)=x/φ(x)`. The denominator bound in that section is uniform in z, so changing `κ=1/4→1/16` leaves the main-term saving `1/log z≍1/(δL)` up to an absolute factor.

The low-D range `D≤T₀`, the bands, (b1) and the Brun–Titchmarsh alternatives in (b2) `k<2j` and (b5) `k'>k/2` need no (SEL_m) and retain their original bounds. For the remaining `D<A` strip `δ<w`, `D>T₀`, use the whole-layer alternative MN4 §4 (b4): `δ≤1/3` and `mCAD≍N` imply `A,D≥N^(1/4)` for large N as required by MN4 §3.3(a2). There are `O(wL+1)` possible k. Each costs `≪(N/m)L(1+Σ_{1≤j≪ηL}1/j)` over all c-blocks, including `j=0` by the trivial c-count (MN4 (2b-0)). The total is

```
≪ (N/m) L (wL+1) log L ≪ A₀ (N/m) L².
```

**Corollary.** (1) replaces all uses of (SEL_m) in MN4 §4. Thus MN4 Thm 4.1 (`4≤m≤L⁵`), Thm 5.1 and the lower half of Thm 5.2 hold with the stated bounds relative to §0, with at most an absolute multiple of `A₀` as extra factor in the large-N estimate. For `m>L⁵` only the density claims apply, already unconditional by MN4 Lemma 0.1 and §5 below. One must **not** enlarge the main-term prime counts or their weighted masses from `d` to all `t`; the harmless m-loss pertains to the variance only.

## 3. Spectral interface checks and the alternative without (EFF)

The first two checks restate R117-reviewed MN4 §§2.1–2.5 at the parameters used here; they are not new lemmas.

* For fixed `t=md` the forms are `[f,2ta,te]`, `ef−ta²=1`, and in the other cusp `[e,2ta,tf]` (all integral `a`, positive e,f). In coordinates `[U,B,V]` the two functionals are `cB/2−U` and `cB/2−V/t` respectively. The **uncut** sets are stable under `Γ⁰(t)`, and reduction by `Γ(q)` preserves the functionals modulo q since `(q,2t)=1`. Scaling roots by `1/(tq)` gives the effective subgroup of `Γ₀(M)` with both diagonals `≡±1 (q)` with the same sign. The index is `h_q=φ(q)/2` for `q>1`, `h₁=1`. Orthogonality gives a norm **average** `h_q⁻¹ Σ_χ` over even χ (q). No extra factor φ(q) or φ(m). Use unnormalized hyperbolic `L²` norms on the two quotients (index `h_q`); for the mean divide the **unperiodized** seed integral over `ℍ` (equivalently the periodized integral over the width-one strip) by volume. At a cusp `a/r`, `w=M/(M,r²)` has `q|rw` since `q²|r²w`; the multiplier at the stabilizing translation is `χ(1+arw)=1`. In particular infinity has width one. The ordinary spectral input is the standard congruence decomposition with residual constants only, continuous spectrum starting at `1/4` and unitary scattering, as in HN §§5,9. The squared norm of the scattering column is one, so even the zero mode costs only `O(λ²/Y_d)` per χ.
* `4t|disc(Q−Q')` gives separation `cosh dist≥3/2` by HN Lemma 3.1. In `𝓕_t` the Gram matrix modulo t has unit upper left entry, vanishing second column. A change to another such form must therefore have upper right entry `0 mod t`, giving at most one orbit per integral class. Since `(f,ta)=1` the content is 1 or 2, the latter forcing `t≡3 (4)` and hence `t≥7`. Thus charge both primitive class numbers `h(−4t)` and, when needed, `h(−t)`, together `≪√t log(2t)`. There is no elliptic stabilizer issue even when the group has torsion (HN §4 uses orbifold weights). For `ℓ∤2mcd` put `χ_t=(−t/ℓ)`. The orbit modulo ℓ consists of `ℓ²+χ_tℓ` forms by the special-orthogonal stabilizer order `ℓ−χ_t`; either functional vanishes on exactly `ℓ−1`. Thus the local density `ν=(ℓ−1)/(ℓ²+χ_tℓ)` satisfies `|SL₂(𝔽_ℓ)|ν≤ℓ²`. By CRT and effective orbit-stabilizer, `#Λ(q)≤q²#Λ(1)` and its ratio to volume gains exactly `∏_{ℓ|q}ν(ℓ)`. This supplies (2) by HN §4. Neither the positivity cuts nor the cells are asserted invariant.
* I checked the statement of [Drappeau](../../sources/o116/drappeau-1504.05549.pdf), §§4.1.2, 4.2.2 Prop. 4.7 (4.24)–(4.25) and §4.2.3 Lemma 4.10. The regular sieve, at infinity with `μ(∞)=1/M` and multiplier mod q, gives `≪_{ε₁}(K²+q^(1/2)H^(1+ε₁)/M)‖b‖²` for a dyadic block of scale H, both signs and the full continuous integral, uniformly. The conversion is `ρ_HN(±n)=2√n ρ_Dr(±n)` (`W_{0,it}(4πny)=2√(ny)K_{it}(2πny)`, `n>0`), weight zero. This is the required large sieve in the proof of HN Prop. 5.1; the Mellin, tail and unit-interval steps there depend on the level only through the displayed parameters. Lemma 4.10 concerns interval coefficients at infinity with a common scaling; it does **not** quantify `C_ε` for (1)–(3). Use the same identity scaling at infinity on every level, including for the Abel step.

> **Erratum (z133), [TTL:243–244](../../EXCEPTIONAL_TYPEI_LOGLOG.md#L243) and [HN:1061–62](../../paper/es-typei-heegner-note.tex#L1061):** Replace “reflection and replacement of χ by χ̄” by “reflection with χ unchanged”. Reflection `f(z)↦f(−z̄)` **preserves χ**, since conjugating the matrix by `diag(1,−1)` fixes its lower right entry. It swaps Fourier signs and acts unitarily on each eigenspace; prefix norms summed over that space are basis independent. Complex conjugation, a different operation, would change χ to `χ̄`. HN:1872 already has the correct reflection, and Drappeau directly treats both signs in the regular sieve. Also use HN's `q=1` convention and periodized unfolding instead of the shorthand at TTL:173,217–219,260. The wrong shortcut `λ^(−ε)≤F'^ε` at TTL:300 is unnecessary: `q^(−1/2)λ^(−ε)≪F'^ε` for `ε≤1/2`; see MN4 §2.4. Use the corrected `N^(−δ/4)` rather than the old `N^(−δ/2)` in (b3), as in R117 D1.

**Alternative.** Assume (SEL_m) exactly as in MN4 §2.2, for all required `m,d,q,χ`. No `>1/4` is required: `t_j=0` is in the small-real-parameter argument, not (3). Then (3) vanishes, and (2) with the ordinary variance alone gives `≪ L^B q√m N^(−δ/4)` after division by `AD`: the second ordinary term gives `≪L^B q^(3/4) N^(ε₁/2) F'^(1/2)/A`. Here the ordinary bound in §1 extends unchanged to `q≤N^(1/16)` since `q√T≤N`; (1) is not used. Thus one can use MN4's `Q=N^(δ/16)` for these cells and only set aside `k≤C₁ log L` for Brun–Titchmarsh. This verifies the downstream use of the input in [z132 GLN §2](../z132/GLN.md); the precise projection from the external formal statement is a different audit. Neither the HN (EFF) route nor this one needs an m-dependent bound for the *number* of eigenvalues at `1/4`.

## 4. Arithmetic assembly

**Conclusion.** With either spectral input above and the arithmetic inputs of MN4 §§1–3 (including [MN3](../../EXCEPTIONAL_MN3.md) Prop. 2.3 rel. Elsholtz–Tao Thm 7.1, Pólya–Vinogradov, Weil, Selberg's upper sieve, Mertens, Brun–Titchmarsh and standard divisor bounds), for absolute `N₀`, `N≥N₀`, `4≤m≤L⁵`,

```
Σ_{N/2<p≤N} f_{I,m}(p) ≪ NL²/m.                                     (4)
```

This slightly strengthens MN4 Thm 4.1 in the top part of its range: `L log²m≪L²` throughout, but the discarded term `Nm^(−.35)/L` is larger than `NL²/m` for `m>L^(3/.65)` (in particular `L^4.62<m≤L⁵`). The gain comes solely from retaining the earlier, unconditional large-c estimate of MN4 §3.4, or from (5) below; it is independent of the spectral improvement. No use is made of the fixed-4 mean bound as a black box for varying m.

**Before averaging.** At `p∤m` some denominator is divisible by p and not all three are (`m≥4`). Type I fixes this position as x and counts ordered `y,z`. Remove p from x, then the common gcd d, leaving `(ab,ac,bc)` with pairwise coprime `a,b,c`: each remaining coordinate divides the product of the other two by the equation and `p∤yz`, so each prime occurs in precisely two with equal valuation. Thus `mabcd=c+p(a+b)`, `e=(a+b)/c` is integral, and `f=macd−p` satisfies `bf=pa+c`, `ef=ma²d+1`, `mabd=pe+1`. Orienting `a≤b` gives `0<f≤2p`. The original triple is recovered as `(pdab,dac,dbc)`. Hence majorize the sum by twice the number of `(a,c,d,f)` with

```
f | ma²d+1,     p=macd−f ∈ (N/2,N] prime,     0<f≤2p.
```

Here `e=(ma²d+1)/f`, `b=ce−a=(pa+c)/f≥a/2`; `m` and `d` are both coprime to p. This is an upper bound, not a way of forcing divisors.

**Large c (simplified bound).** Write `g(x)=x/φ(x)`, `h=1/g(m)`. For `c>N^η`, `mad≤3N^(1−η)` and `(mad,f)=1`. Fix `a,d,f` and apply Brun–Titchmarsh in c. The count is at most a constant times `N/(Lφ(m))` times

```
Σ_{a,d≤3N} g(a)g(d) τ(ma²d+1)/(ad) ≪ h L³.                        (5)
```

To see (5), expand `g(a)=Σ_{r|a} μ²(r)/φ(r)` and similarly `s|d`; put `a=ru,d=sv,K=mr²s`. This leaves weights `≤1/(rsφ(r)φ(s))` times the sum of `τ(Ku²v+1)/(uv)` for `u,v≤3N`. Split by dyadic upper endpoints `U,V≥2` (include 1 in the first block). If `max(U,V)≥max(K_*,K^(1/28))` for a sufficiently large absolute `K_*`, apply MN3 Prop. 2.3 with exponent 30, linear variable v and quadratic variable u. The longer side satisfies its ω-condition; `KU²≤V^30` for `V≥U` or `KV≤U^30` otherwise. Each box costs `≪h L` except possibly where `V<K^(1/3) log²(12KN)` in the quadratic case: there the same bound times `1+log(2K)` suffices. For each U there are `O(log(2K)+log L)` exceptional V. Hence the regular total is

```
≪ h Σ_{r,s} [L³+L²(log(2K)+log L)²]/(rsφ(r)φ(s)) ≪ h L³
```

since `log m≤5 log L` and both squared logarithmic moments converge. In **all** remaining boxes together `u,v≪K^(1/28)` so `τ(Ku²v+1)≪K^(1/20)` by the divisor bound. Harmonic summation gives `≪K^(1/10)`, whose weighted sum is `≪m^(1/10)≤√L≪h L³`. This proves (5). Equivalently, MN4 §3.4's tiny estimate `Nm^.014/(Lφ(m))` already fits (4); it need not be weakened to `Nm^(−.35)/L`.

**Other ranges and main terms.** Items 1–6 restate the assembly of R117-reviewed MN4 §§3–4 with the parameter checks for (1) and the strip above. Work with fixed small `0<η≤η₁` (e.g. `.001`), `T₀=L^100`, `j=0` for `c=1`, `2^(j−1)<c≤2^j` otherwise.

1. For `c≤N^η`, remove all tuples with one of `mab,macf,mcdf≤N^(1−η₁)` by MN4 §3.1, costing `≪NL²/m`. The fixed data are respectively `(a,b,c)`, `(a,c,f)`, `(c,d,f)`; harmonic gains come from divisors `e|a+b` prime to m, `f` prime to m, and the averaged roots of `mdx²+1≡0 (f)`. In the first sum one pairs divisors of the m-coprime part of `a+b`, not of `a+b` blindly. The last uses §3.2(c) only at `D,F≥T₀`; smaller F uses `ρ_{md}(f)≤4τ(f)`, smaller D the pointwise dyadic bound `≪log(2md)` for `Σ_f ρ_{md}(f)/φ(f)`. Those ranges cost `O(L(log L)²)=o(hL²)` before the c harmonic sum.
2. In the rest `mCAD≍N`, `α+β≥1−2η₁`, `β≤2α+γ+2η₁`, `β≤1+2η₁`, `β≥α−O(1/L)`, with `γ=log c/L`. The inequalities follow from the three cut moduli, `macd=p+f`, `bf=pa+c`, `b≥a/2`, absorbing `log m/L`; they give `E,F≫N^(1/2−3η₁)` and `A≥N^.30`. For `D≤T₀` aggregate all divisors before using Brun–Titchmarsh in c (trivial for `c=1`); MN4 §3.3(a3) gives `≪(N/m)L log(2m)/(1+j)` per `(C,D)` block, `≪NL(log L)³/m` in total. For `D>T₀`, set aside the bounded-width bands in `log(E/A)` or `log(F/A)` about 0. By MN4 §3.3(b) each such cell has `O(hCAD)` tuples without primality, and there are `O(L²)` cells over all c-blocks.
3. For the weighted mass at fixed d one needs MN4 §3.3(a1) `Σ_{a,d} g(d) τ(ma²d+1)≪hADL` on `T₀<D<A`, and §3.3(b) `≪hAD` with only divisors of scale `T₀≤F'≪A`. The latter follows since there are `≪ Aρ_{md}(f')/f'` choices of a and §3.2(c) gives `Σ_{d≍D}g(d)Σ_{f'≍F'}ρ_{md}(f')/φ(f')≪ hD`. In that lemma the direct congruence bound has errors `O(2^ω(m)/F'+F'log(2D)/D)` after division by D for `F'≤D/L^20`; otherwise the character bound has error `O(L^14 D^(−1/4))`, both `o(h)`. Its Pólya–Vinogradov tail at `D/log²(2D)` is `O(√(mD) log(2mD) log²(2D)/D)=o(1)` here. In (a1) the extra factor beyond 1 is at most `O(m^(1/6)log(2mD)/√D)=o(1)`. These are **not** all-D gain estimates.
4. In a fixed-d sequence sieve only at primes `ℓ>3`, `ℓ∤2mcd`. The density of §3 lies between `1/ℓ−2/ℓ²` and `1/ℓ`. For a fixed-a sequence use `ℓ∤2mca`; the density is `(ℓ−1)/ℓ²` since `ap=f(ce−a)−c` and `ef≡1 (ma²)` is a separate CRT condition. Thus the Selberg cost is `≪g(2mcs)/log z` per model unit for `s=d` or `a` (MN4 §3.5's Euler product/Markov bound). All primes sought exceed z. For fixed d the model mass is at most the enlarged tuple count plus the absolute `q=1` error; the latter tolerates polylog losses. `Σ_{c≍C}g(c)≪C`, so item 3 cancels `g(m)` and gives `≪(N/m)L` weighted mass per layer, or `≪N/m` per cell in (b2),(b5). For fixed a the Poisson model mass is `≪Dφ(ma²)/(ma²)`, cancelling `g(ma)` directly. This proves the required **main-term** gains, with `O(L)` divisor cells per layer and no use of spectral cancellation to recover a missing `h`.
5. For `D≥A`, `δ=log(D/A)/L`, take `Q=z²=N^(δ/4)`. MN4 §2.6 is TTL Prop. 7.1's Poisson argument with modulus `ma²`; its axes cost `D/E+D/F` and off-axis Weil costs `q√m a`, apart from the stated divisor factors. After summing a and sieve weights the relative error is `≪ L^B[Q²√m A/D+QN^(−1/2+3η₁)]` (`δ≤1/3+4η₁+O(log L/L)`), sufficient for `1/k` when `k=⌊δL⌋≥C₁log L`. On `D<A` use §§1–2 (or §3's alternative) where indicated. In (b5) with `k'>k/2` use Brun–Titchmarsh on `mcdf≍N exp(−k')` outside the band; `log(N/(mcdf))≫k'`, and item 3's root sum gives `≪N/(mk')` per cell. Any nonreduced class contributes at most one, absorbed since `N/(φ(mcdf)k')≫1`.
6. For `k≤L/3`, `A,D≥N^(1/4)`. The whole-layer alternative (b4) used in §2 costs `≪(N/m)L/(1+j)` by Brun–Titchmarsh on `mad` in c, since MN4 §3.3(a2) bounds the doubly weighted divisor mass by `≪hADL`. This handles the small-k strip of either argument (on `D≥A`, at most `O(log L)` layers) and (b2) with `k<2j`. Elsewhere take the better of this and `≪(N/m)L/k` when both apply; for `k>L/3`, the latter suffices. Each `(j,k)` has boundedly many A-blocks by `mCAD≍N`. Since `Σ_{1≤j,k≪L}1/max(j,k)≪L`, these costs sum to `≪ NL²/m`; the same sum over `(k,k')` for (b5) costs `≪(N/m)L` per c-block. `j=0` needs at most one harmonic sum `≪log L` on the `1/k` layers. This proves (4).

## 5. From the mean to the density

Let `ρ=ρ_rep(m,N)` count the fraction of primes in `(N/2,N]` for which `m/p` is a sum of three positive unit fractions. Under the inputs of (4), additionally using the density paper §8.3 (Shiu and the inputs there) and `π(N)−π(N/2)≫N/L`,

```
ρ ≪ L³/m        (4≤m≤L⁵),       ρ ≪ m^(−.35)       (m>L⁵),          N≥16.    (6)
```

As in (4), for `L^4.62<m≤L⁵` this retains a slightly stronger bound than MN4 Thm 5.1 by avoiding the `m^(−.35)` term. For `m≤L⁵` we have `p>N/2>m` for large N. The first bound then follows by dividing (4) and the Type II count `≪(N/L)(L³+m^.02)/m` by the prime population (`m^.02≤L^.1`); bounded N gives bounded m here. In the Type II reduction, after relabeling, `(x,y,z)=(dab,pdac,pdbc)` by the same prime-valuation argument as for Type I. Thus `p+e=mabd`, `a+b=ce`, `(a,b)=1`. This gives the three moduli `made,macd−1,mab` of [the density paper, Prop. 8.5](../../paper/es-mn-short-note.tex#L1381) and [MN2 Prop. 3.2](../../EXCEPTIONAL_MN2.md#L236); their hypothesis `log m≤L/10` holds eventually, and they do **not** require `L≤√m`. For the harmonic sum over `e|a+b`, use R120's repaired `e≤2Y` when `a,b≤Y`.

For `m>L⁵`, `log m≤L/10`, the earlier Theorem L′ applies directly: `L≤m^(1/5)≤√m`, and its two log-loss terms are `O(m^(−.4)log m + m^(−.6)log³m)`. For `log m>L/10` use [MN2 Lemma 3.5](../../EXCEPTIONAL_MN2.md#L290) with the following clarification.

> **Erratum (z133), [density paper:1329–34](../../paper/es-mn-short-note.tex#L1329):** impose `p∤m` in the Type I/II dichotomy, up to relabeling. For example `m=3p` permits `(1,1,1)`.
>
> **Erratum (z133), density paper:1520–29 (`lem:hugem`, invoked at 1782), [MN2:290–93](../../EXCEPTIONAL_MN2.md#L290) Lemma 3.5 and [MN4:565–67](../../EXCEPTIONAL_MN4.md#L565) Thm 5.1(i):** count represented primes dividing m separately before using the congruence counts. Since `m/p∈{1,2,3}`, there are at most two: the candidate `p=m` cannot coexist with a proper prime divisor, leaving only `m/2,m/3` otherwise. If there are any in the window, `m≤3N`, so they cost `O(N/m)`.

For `p∤m`, Type I has `mad≤3N`, one class per `f|ma²d+1`; Type II has `mab≤2N` since `e≤a+b≤2ab≤mab/2`, one class per `e|a+b`. Summing the trivial progression bound `1+N/modulus` with the divisor bound gives `≪ exp(O(L/log L))(N/m)L²` in total, including these extra primes. Thus `ρ≤exp(O(L/log L))/m≪m^(−.35)` for `log m>L/10` (use `m≤3N` for bounded N if `ρ>0`). The correction changes no density bound; the numerical test in R120 A and the paper's §8.5 already impose `p∤m`. The ordinary-ES statement in `FRONTIER.md:55–56` concerns **4** only; even `p=2` has only `(1,2,2)` up to permutation, so no master classification is contradicted.

In particular (6) implies the bound in MN4 Thm 5.1. On the (EFF) route (4) and (6) are effective relative to the stated inputs, with an enormous absolute onset for (4) (§2) and the corresponding bounded-range allowance in (6); no numerical onset is certified. For each `0<ε<1` there exist `c_ε,A_ε>0` and `m_ε` such that for every `m≥m_ε`, `N≥16`,

* `log N≤c_ε m^(1/3)` implies `ρ≤ε` (choose the constant first in (6), then the onset), and
* `log N≥A_ε m^(1/3)` implies `ρ≥1−ε` by the **existing** [Theorem U](../../paper/es-mn-short-note.tex#L1182), relative to the internal 3/4 note, Bombieri–Vinogradov, Brun–Titchmarsh, PNT and Shiu, ineffective. No spectral input is involved. Fix the Bonferroni parameter `s_ε` before N. The uniform statement needs `A_ε m_ε^(1/3)≥log N₀(s_ε)` as well as `A_ε≥C₁s_ε^(4/3)`; one may enlarge the common `m_ε` ineffectively to ensure this. Equivalently, [density paper:1308–16](../../paper/es-mn-short-note.tex#L1308) already takes `A_ε=max(C₁s_ε^(4/3),log N₀(s_ε))`, placing the ineffectivity entirely in `A_ε` and making the upper implication valid even for all `m≥4`. This is the convention in density paper:1758–69 (Cor. 9.4(b)) and MN4:573–82 (Thm 5.2); no effective joint choice is claimed.

This is the sharp **order** of the transition. The fixed-4 HN conclusion `Σ_{p≤N} f_I(p)≪NL²` already has its own proof relative to the same (EFF) input, not a consequence newly requiring GLN. Conversely that fixed-numerator conclusion alone supplies neither (4) nor (6).

## 6. Comparisons, labels and screens (Assessment)

* [Pomerance–Weingartner, cited v2](../../sources/pomerance-weingartner-2511.16817/pomerance-weingartner-2511.16817v2.pdf), pp. 2–3, 6–8: their Theorem 3.1 gives more than `exp(c(φ(m)/log²m)^(1/3))` exceptional primes for `m≥8`; p. 3 discusses the `log³p/m` heuristic, **not** a uniform dyadic prime bound with that order. Their p. 3 classification just after (2.1) correctly includes `p∤m`. **Archival count caveat:** the proof of Thm 3.1 on p. 6 abbreviates this to all primes. Its two congruence counts up to N need the same `p∤m` qualification or the `O(1)` addition in §5. At its chosen `N=exp((φ(m)/(C log²m))^(1/3))`, `N/2>m` for sufficiently large m, so the final dyadic count on p. 8 is unaffected. That proof works at a chosen scale, not a stated uniform theorem for every dyad; the wider range in density paper:1587–1604 is the campaign's reading of the argument.
* [Math Notes 1729, v2.3.1-rc.4](https://github.com/math-notes-1729/mean-counts/blob/f99b0c6cbc8dad12c48e27f0271f0871e71e915b/averages.tex#L93-L123), Thms 1.1–1.2: I rechecked the statements (the raw `HEAD/averages.tex` matched that pin on 2026-12-30). `Σ_{p≤X} max_m F_I(m,p)≪X log²X` would cover the fixed-4 result and allow a different numerator at each prime, but **does not give a factor `1/m`**. The second theorem with a `1/m` factor is an asymptotic over **integers** for **fixed** m and progression. Our (4) fixes m throughout each sum and is uniform for `4≤m≤L⁵`; it does not put a weighted maximum inside the sum. No proof audit; see also [z125 NEWS §1](../z125/NEWS.md).
* The initial-segment 3/4 priority caveat in [z81 LIT §§0.3–0.4](../z81/LIT.md) and [z99 LIT_UPDATE §2](../z99/LIT_UPDATE.md) is unchanged. For example `N exp(−c(L³/m)^(1/4))` for exceptional integers, even where available, divided by `π*(N)` loses a factor of order L, and says nothing about rarity of **representability** at small `L/m^(1/3)`. These are comparisons to selected statements, not an exhaustive search, a check of their method's possible extensions, or an external priority claim.
* **Consistency targets for the director** (historical line numbers at `64dabdfcc`): `STATUS.md:62–65`, `FRONTIER.md:1173–76` (§5; keep §7's pointwise question separate), `paper/README.md:5,39–42`, MN4 §§0,4–6 (particularly line 596), and the follow-up to `notes/z132/GLN.md` §2. Distinguish the paper's original conditional proof from this (EFF) transfer. No change to the fixed-4 theorem or the external GLN verification follows.
* **On revision:** besides the errata in §§3,5, flag HN:2128–39 (`E:mn4`) and 2284–94 (general-numerators problem), and the [density paper](../../paper/es-mn-short-note.tex) abstract/intro (esp. 232–54), §§8.3–4, Thms 9.2–3/Cor. 9.4(a) (1733–69), Remark 9.5 (1857–79, `rem:seluncond`) and Problem 2(i) (2044–58). Problem 2(i) is answered relative to (EFF), **not** by the published unquantified `≪_ε` alone; 2(ii) remains separate. The old §9 is a sketch of the (SEL_m) route, not a proof of (1). R117 and R120 did not audit this transfer or HN Appendix A.

**F1–4.** Only a prime average: no lower bound for solutions at odd squares or near-squares (F1), at `8/131,8/241` (F2), at composites such as `4545` (F3) or on restricted lines at `409,2521,3361` (F4). The weighted level average prices an upper-sieve error *after* admitting a varying prime. Nothing recovers a point or a divisor in a tied class at one prescribed prime (`FRONTIER.md` B2, B6).
