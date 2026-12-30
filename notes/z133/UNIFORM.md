# UNIFORM — the varying-numerator transfer, with two distinct spectral inputs

## §0

Result: The level-average argument of HN §9 transfers to `4≤m≤(log N)^5`; in particular its internal (EFF) theorem suffices for MN4's sharp-order density transition without any new Selberg input. The older (SEL_m) route is separate.

Label: PROVED relative to HN's internal (EFF), regular spectral and arithmetic inputs below; alternatively CONDITIONAL on (SEL_m) in place of (EFF). No adoption of an external result here.

Scope: Dyadic **prime densities** for varying numerators, not an individual prime, a threshold constant, a limiting profile, or an exceptional-set improvement for ES. Internal comparison only.

Review: none (new transfer); `reviews/exceptional-mn4-review.md` (R117) and `reviews/es-mn-short-note-referee-r3.md` (R120) concern the older conditional argument.

Triage: RECORD candidate (cross-review owed; no automatic promotion).

STATUS delta: keep §1A pending review. Candidate replacement for the matching-lower-side clause: “Matching order PROVED rel. internal HN (EFF), its regular spectral inputs and MN4 arithmetic (`notes/z133/UNIFORM.md`, unrefereed; expert scrutiny needed). Separate route via (SEL_m).”

[HN](../../paper/es-typei-heegner-note.tex) = the **v3** Heegner note; [TTL](../../EXCEPTIONAL_TYPEI_LOGLOG.md) = its original conditional source. [MN4](../../EXCEPTIONAL_MN4.md) = varying-numerator working proof, [density paper](../../paper/es-mn-short-note.tex) §§8–9 = statements and sketch. The narrow point left unchecked at [HN:2128](../../paper/es-typei-heegner-note.tex#L2128) is an average over the **subset** `M=mdq²` of levels, not the fixed-4 conclusion of HN. Only the remainders can pay for enlarging that subset.

## 1. Input and output of the level average

Write `L=log N`, `4≤m≤L⁵`, `mCAD≍N`, `c≍C≤N^η`, `a≍A`, `D<d≤2D`. In the spectral cells of MN4 §2.7 (b2),(b3),(b5), `D<A`, `δ=log(A/D)/L>0`, `A≥N^.30` for small fixed `η,η₁`, and the selected divisor scale `F'` satisfies

```
1 ≤ F' ≪ A√(mD),                 (1 + A/F')^(1/2) ≪ N^(δ/4).
```

Indeed in (b2) take `F'=E` only for `k=⌊δL⌋≥2j`, `C=2^j`, so `A/E≪c≪exp(k/2)`; in (b5) take `F'=F` only for `k'=⌊(β−1)L⌋≤k/2`, so `A/F≪exp(k/2)`; in (b3) take `min(E,F)≫A` and use `ef=ma²d+1`. The factors implicit in these scale inequalities are absolute; `E≍N^β/C`, `F≍N^(1+α−β)`, `A=N^α`, `b≍N^β`.

Fix squarefree `q≤N^(1/50)` with `(q,2mc)=1`, restrict `d` to `(q,d)=1`. Write

```
T=mD,  t=md,   M=tq²,  M₀=2Tq²,
λ≍A/(qF'),    Y_d=1/(qF'√t),   Y₀=1/(qF'√T),   λ₋=min(1,λ).
```

Use the boxes `ψ_d=φ(x/λ)W(y/Y_d)` of MN4 §2.4 in `u=(-a+i/√t)/(qf')`, `f'=e` or `f`. Choose common λ and fixed smooth weights across d: they cut `a/f'` and `1/f'` at fixed scales, independently of q,d. A bounded number of overlapping boxes majorizes any dyadic rectangle in `(a,f')`; for each chosen cusp, each tuple is in boundedly many enlarged cells. This is because `f'` and `a/f'` recover `a`, and at fixed `(a,d)` the complementary divisor is determined. In particular one need not cut `n` or `b` by a d-dependent weight. Here `Y_d/λ≍1/(A√t)`, and all logarithmic factors in HN §§5,9, including `log(2+1/(λ₋Y₀))`, are `O(L)`.

**Averaged error.** Let `E_d(q)` be MN4 §2.4's left-hand difference (box count less local density times model mass). For `0<ε≤1/4`, with `C_ε≥1` as in [HN §9, prefix sums](../../paper/es-typei-heegner-note.tex#L1781),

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

for **any subset** `𝓜⊂{M≤M₀:q|M}`. Use the distinct levels `M=mdq²`, not `4dq²` and not `4⌊md/4⌋q²`. No divisibility by 4, density of this subset or lower bound for its size is required: the summands are nonnegative. At infinity the character, cusp width and Fourier normalization are unchanged. The averaged exceptional variance proposition of HN §9 therefore gives for either of its two differentiated boxes

```
Σ_d ℰ_d ≪ L^B C_ε (M₀/λ₋)^ε Y₀^(−1) [λ₋M₀ + 1 + λ₋ Y₀^(−1/2)].   (3)
```

For clarity, the proof uses the levels only in the prefix bound: `Y_d∈[Y₀/√2,Y₀]`, `σ_j≤1/4` by Selberg 3/16, and the shifted Mellin line `Re s=σ_j+1/(C L)` permits the common weight `Y=w(u)=max(1,1/(πuY₀))` **inside** Abel summation. With `Φ(u)=max_±(λ²|φ̂'(±λu)|+λ|φ̂(±λu)|/u)` the derivative is bounded by `O((2+|Im s|) Φ(u) w(u)^σ_j)`. Cauchy–Schwarz then costs `∫₁^∞Φ≪Lλ₋` times the integral against `Φ(u)du` of the prefix bound. Use `√(uw(u))≤√u+Y₀^(−1/2)` and `∫₁^∞Φ(u)u^(1+a+ε)log²(2u)du≪L² λ₋^(−a−ε)` for `a=0,1`, uniformly in ε by Schwartz decay. Reflection preserves the multiplier and exchanges signs, averaging over χ costs nothing, and the second differentiated box's factor `(Y_d/λ)²≤1` can be dropped. This proves (3), including for `λ>1`. Using constant `w=1/Y₀` instead is not justified at the required strength.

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

Take as a black box the **internal** [HN (EFF), Appendix A](../../paper/es-typei-heegner-note.tex#L2340): `C_ε≤exp(exp(A₀/ε))` for an absolute `A₀≥1`, uniform in the character and its modulus. This is relative to HN (B1)–(B5) (trace formulae, Weil and twisted Weil, Selberg 3/16 and the full-level gap) and the [TTL3](../../EXCEPTIONAL_TYPEI_LOGLOG3.md) derivations; **not** a claim that the published `≪_ε` alone has this dependence. I am not re-auditing those derivations. This is the same input as in the repository's `m=4` mean theorem.

In the spectral cells set `z=N^(δ/128)`, `Q=z²=N^(δ/64)` (so `Q≤N^(1/50)`), `w=128A₀/log L`, `ε=w/64`. For sufficiently large N, `w≤1/4`. On `δ≥w` sum (1) with Selberg weights, `Σ_{q≤Q}3^ω(q)q²≪L^B Q³`, using `m≤L⁵`. The result, normalized by `AD`, including polylogarithmic losses at `q=1`, is

```
≪ L^B exp(√L/2) N^(−11δ/64) ≪ 1/(δL).
```

Indeed `2ε≤δ/32` and `δL≫L/log L`. The sieve main-term saving `1/log z≍1/(δL)` is unchanged up to absolute factors. On the entire `D<A` side with `δ<w`, use instead the whole-layer Brun–Titchmarsh alternative of MN4 §4 (b4), valid for `k≤L/3`; `j=0` uses the trivial c-count. These `O(wL+1)` layers per c-block cost in total

```
≪ (N/m) L (wL+1) log L ≪ (N/m) L².
```

Thus (1) replaces all uses of (SEL_m) in MN4 §4. In particular one must **not** enlarge the main-term prime counts or their weighted masses from `d` to all `t`; the harmless m-loss pertains to the variance only.
