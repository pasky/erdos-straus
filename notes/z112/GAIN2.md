## §0
Result: An explicit mixed-order calculation on both Beal covers, and a simultaneous bound on the leading slope available from **all** primitive rational targets for a one-layer profile.

Label: CONDITIONAL on the cited comparisons in the unverified manuscripts B/H; local calculations elementary relative to their pivot and tame-lift rules.

Scope: Lower bounds on gains and an exact isolated optimization in specified cases. Not an exclusion of other flags, higher orders or joint tests. No proof of ordinary ES.

Review: internal hostile Astra, `data/z112/xreview/REVIEW_GAIN2.md`, same model, cross-lab review owed.

Triage: NULL

STATUS delta: none

# Testing the class at one integer with spectral height comparisons

## 1. What the local information must buy

Fix a prime `p≥5`, in the hard case `p≡1 (24)`. Set

    p/4 < x ≤ 3p/4,    k=4x−p,    L=px,    S={d mod k : d|L, d>0}.

Here `(k,L)=1`. A failure of ES at p implies **at every such integer x**

    S ∩ (−S) = ∅.                                                   (1)

Conversely that family of misses suffices for failure. Indeed the smallest denominator belongs to this range. After subtracting `1/x`, use `(ky−L)(kz−L)=L²`. If `a,b|L` and `a≡−b (k)`, the positive factors `La/b,Lb/a` are both `−L mod k`, giving integral positive y,z. Conversely if `D|L²` is `−L mod k`, the numerator and denominator of `D/L` in lowest terms divide L and are opposite. Equivalently `−1` is wanted as a product of the primes r of L with signed exponents in `[-v_r(L),v_r(L)]`. This includes the prime p. The modulus 1 is an automatic hit. For a prime `k≡3 (4)` with `(p/k)=−1`, Euler already puts `−1` in the subgroup, not necessarily in the box.

References for the decoder and pitfalls: `notes/z80/ES_JUGULAR.md` §11, `notes/z84/SUMPROD_EXPAND.md` §§1–3, `notes/z91/HEIGHT.md` §§10–11, `notes/z108/POWER.md` §§3–7. In particular even whole lists of simple primes with many distinct signed products and at least one generator of negative sign do not in themselves suffice. The following are the preliminary screens (`FRONTIER.md` §§2–4,7; `data/z58/screens/README.md`):

| Screen | Boundary |
|---|---|
| F1 odd squares | At `p=m²`, `(x,m)=1`, every divisor of x and p **itself** has positive Jacobi sign mod k by reciprocity; proper divisors of p may escape. No two-layer solution from `{1,p}·Div(x)`. In contrast at our prime p the sign on `d|x` is `(d/p)` and on p is `(x/p)`. |
| F2 numerator 8 | (1) would require **different** windows `k=8x−p`; `8/131,8/241` really fail. A test just on the divisor box is numerator-blind. No all-input hit inferred; no restriction to C-even (★). |
| F3 composite zeros | p prime is used, including for the exact box and coprimality. No prediction of (★) on the 285 composites or of Type II at 4545. |
| F4 restricted zeros | No conclusion about a restricted line at the 14 (★) or 38 G-star zeros, or a prime-modulus certificate at 3361. |

**Source convention.** The line references B, H, A are to the public `build/main.tex` files at openai/math `d8a83e95f278…` in `notes/z108/FAMILY.md` §1 (Beal, Absolute spectral height inequalities, Simultaneous adelic comparison respectively). The cached source git blobs match `45b9668f2eb9f6341586a3dc16d1b65d7ddaf8f5`, `35e2df39e877a246ec713b755ec3d49077cfd6c3`, `440a38e44279db31aef0cc1d03dd94debf1e7a81`. No external code or verification used. Comparisons cited from this family are conditional even where not repeated.

## 2. Spending the two-layer gains at mixed orders

Take a primitive sum `A=B+C` of nonzero rational integers and `M=max(|A|,|B|,|C|)`. For D take `|A|≤min(|B|,|C|)`. On D put `r²=−B/C, U³=(1+r)/(1−r)`, and on X put `t⁴=−B/C, U³=i(1+t)/(1−t)`. Use all 6 or 12 marks `[1−U : ζ−ζ²U]` with `ζ` primitive cubic, and B's metric. The six target lines are the marks at `U³=1` (short, height `S₀=½log(2/√3)`) and `U³=−1` (long, `S₁=S₀+½log 3`). Write `u_j=exp(−S_j)`. These are **rational** flags; the marks over the sum are nonrational (B:711–934). Use the profiles

    a_D = 2 on [1,2), 1 on [2,5);     a_X = 2 on [1,4),

zero elsewhere; `R=∫a(z) dz/z²` is `13/10,3/2` respectively. At a finite place over ℓ use units `v(ℓ)=1`, and let `m` be the positive order of the unique divisible term if any. Write `g` for the integrated pivot sum in these units less the flag charge, divided by R (scalar contact accounted separately, B:1235–1309). A bar denotes mean over the fibre. For clarity the global comparison for these choices is

    Σ_ℓ Σ_{v|ℓ} n_v (ḡ_v + δ̄_v) log ℓ
      < log M / deg + 𝓡 + (log 3)/4 + f,                          (2)

where `n_v` is the local degree divided by the global degree in a common Galois field, `deg=6,12`, `𝓡=R_D,R_X*` evaluated at `(|A|,|B|,|C|)/M` (B:935–1004), `f=−.256040,−.31891`, respectively. `δ` is B's finite height saving at 2 and 3, zero elsewhere. Use (2) with the actual contributions at 2 and 3; no extension of B's 3-full small-prime constants to arbitrary orders is presumed.

**Mixed-order lemma.** For `ℓ>3`, the following are available values of `ḡ`, and in fact maxima for these profiles with the six flags, a single nonnegative weight per mark and place, in the indicated low orders:

| cover | divisible term | m | value |
|---|---|---:|---|
| D | B (`j=0`) or C (`j=1`) | 1,2 | `(5/13)(m/2−1) + (5m/13)(u_j/√10−1/5)₊` |
| D | A | 1,2 | `−(5/13)(1−m/3)` |
| X | A | 1 | `−1/6` |
| X | A | 2 | `(√(3u₀)−1+u₁−1/4)/6 − 1/12` |
| X | B or C | 1,2,3 | `−(4−m)/8` |

These complement B:2021–2131; that argument already gives a coarser low-order estimate on D for C, and the last row for `m=3` (extension to 1,2 suggested in `notes/z108/FAMILY.md` §5.3). If all three terms are units take zero gain. For higher orders B's **lower bounds**, not maxima, continue to apply at this place independently of the orders at the other places, by the local proof there.

**Proof.** Each ℓ-orbit meets the frequency support at most once. In a unimodular flag chart `α+sβ` put `c=v(s)≥0`, `d=min(c,v(∂s))`. When the mark does not reduce to the flag we may change β by a multiple of α so that the coefficient of α is a unit; then `c=0`. This preserves the shifted lattice. In the units chosen, with weight `w log ℓ`, H:1120–1187 gives *exactly*

    Rg = ∫ I_{a(z)}(wz) dz/z² − S_j w,
    I₁(b)=min(b/2,c−b/2),    I₂(b)=min(b,d,2c−b).                (3)

Here `∂` is the first lift coefficient with `ξ=ℓ−⟨ℓ⟩`, as in B:1399–1577. To check equality rather than pricing a lower bound: for `s` of positive order `m/e` in a tame extension with `ℓ∤me`, write `s^e=ℓ^m a`, a unit a after removing `ℓ^m`. Then `v(∂log a)>−1` by the tame bound, and `e ∂log s = m/ℓ + ∂log a` modulo integral error by the product rule. Hence `v(∂s)=m/e−1`. A negative derivative valuation is unchanged by an integral fractional linear change over unramified coefficients with unit determinant and denominator: the quotient rule modulo integral error has unit derivative. The same holds for taking cube roots of units here (`3U²` a unit). In particular when `c=0` and a negative valuation occurs, the best weight is zero. With `c=0` and nonnegative derivative take zero as well.

On D over B or C every mark has contact `c=m/2` at its unique vertex, with `d=c−1`; over A, `U` or its reciprocal has order `m/3` and reduces to zero, not a vertex. On X over B or C start with `t` or its reciprocal of order `m/4`; the transformed cube has unit derivative and reduces to `±i`, not `±1`. On X over A the four fourth roots reduce separately to `±1,±i`. Over `±1`, `U` or its reciprocal has order `m/3`; over `±i` we have three short and three long contacts of order m, `d=m−1`. These statements follow by the factorization of `1−r²` or `1−t⁴` as in B:2050–2124. The reduction of the row map in U is invertible. Thus the nonvertex contributions follow from (3) at zero weight, with the two nonvertex quarters on X over A contributing together `−(1−m/3)/4`. At a vertex no other flag improves on zero weight in its chart. At a place where all three terms are units the roots are unramified.

On D with `c=m/2≤1`, `I₂≤d`; equality throughout the first interval is possible at the optimizer on the second interval. That second integral less charge is maximized at `w=c u_j/√10` if `√10/u_j≤5`, with value `c(u_j/√10−1/5)`, and otherwise at zero with value zero. Indeed its derivative for `2<c/w<5` is `log(c/(w√10))−S_j` and the integral is concave. Both choices have `2w≤2c−d`, as required. On X at `c=1` we have `I₂≤0` with equality at zero weight. At `c=2`, `I₂=min(b,1,4−b)`. Put `z₁=1/w`, `z₂=min(4,3/w)` at the optimizers. The derivative of the integral less charge is `log(z₁z₂/4)−S_j` when `1<z₁<z₂`. Its zero is `w=√(3u₀)/2` for the short flag (`z₂<4`) and `w=u₁` for the long (`z₂=4`). Integration gives `Rg=√(3u₀)−1` and `Rg=u₁−1/4`, respectively. Taking the two quarters and the nonvertex half gives the row. ∎

For the actual sum `k=4x−p` in a window with `k≤p`, at primes `ℓ>3` use D with `B=4x, C=−p` or the reversed ordering. The input prime itself contributes the low-order `m=1` value. On X, **whichever term is measured**, that prime contributes negatively with these profiles. In particular on either cover treating a simple factor as a cost-free second-order test is wrong. More importantly the table at these primes is identical for opposed and unopposed *residue patterns* with the same orders: no factor in it identifies a paid class. An extra implication from simultaneous misses would be needed. This is not a claim that the actual logarithms of all prime factors can be held fixed while changing their residues.

## 3. Recovering simple contacts and testing all rational targets

The preceding negative signs are not compulsory losses. In H take a single constant nonrational mark P, a nonempty finite union of frequency intervals with profile a of order **one** there, and zero otherwise. Use the independent weights of H:1580–1595 and discard all overlap improvements (not the scalar correction). Write `B=∫a(z)dz/z`, `R=∫a(z)dz/z²`, and `s(z)=∫₀ᶻ a(t)dt/t`. Fix a metric `L∞∈SL₂(ℝ)`. For a primitive integral target α up to sign put

    S=max(log ‖α L∞‖₂, −B/2),
    F(α)=R⁻¹∫_{s(z)>B/2+S} a(z) dz/z².

**Target lemma.** A positive contact c (now in natural log units) with α gives an optimized isolated gain **exactly** `c F(α)` after this charge and division by R. Moreover

    Σ_{primitive rays α} F(α) ≤ 1.                                 (4)

The sum is finite after omitting zero coefficients. Among all order-one profiles of the same B, a single interval maximizes **every** coefficient. For `[1,K²)` the coefficients are

    F(α)=(K exp(−S)−1)₊/(K²−1).

**Proof.** Maximize `∫a(z) min(zw/2,c−zw/2) dz/z² − S w`. The derivative for `w>0` is `s(c/w)−B/2−S`. At an interior cutoff use this zero to cancel the terms linear in w. At `S=−B/2` take the cutoff below all frequencies; at `S≥B/2` take zero weight. For `s∈(0,B)` the inverse `z(s)` off finitely many endpoints is `exp(s)` times a nondecreasing function, from the gaps in the support. The law `ds/z(s)` after normalization has no larger upper tails than normalized `exp(−s)ds` (compare the ratios above and below each cutoff). This proves the interval assertion and its evaluation.

For (4) use the comparison itself with fixed profile and metric, not a conjecture about prime factors. Let `P_n=[n+i:1]` in `ℚ(i)` for positive integers `n→∞`. Its height is `log n+O(1)`. For each of the finitely many active `α=(a,b)` with `b≠0`, the total contact is `log|a−b(n+i)|=log n+O(1)` by the product formula. To include the target with `b=0` if active, instead take `P_n=[cn+i:n+1]` with fixed integer c distinct from all active finite slopes `a/b`. Each determinant then has modulus `≍ n`, and common factors of the two coordinates divide `i−c`, so the same contact and height estimates apply to **every** target. If two targets have positive contact at the same place, the lesser contact is at most the valuation of their fixed nonzero determinant, by using a primitive local row for the mark. Thus choosing just the deepest target per place loses `O(1)` in total. The profile-dependent archimedean and scalar terms in H are bounded independently of n; weights have finite support for each n. Apply H with these optimizing weights, divide by `log n` and pass to the limit. No passage uniform in the profile or set of targets is needed. ∎

For the six B targets in their metric, `K≥1/u₁` gives total coefficient `3((u₀+u₁)K−2)/(K²−1)`. Its maximum is strictly less than 1: the quadratic `K²−3(u₀+u₁)K+5` has negative discriminant. For `1<K<1/u₁` the analogous quadratic `K²−3u₀K+2` is also strictly positive. On D, for `ℓ>3`, the two measured terms thus have combined rate strictly below `1/6` per log of height (contact half the order, three flags over each); on X, the measured rate is strictly below `1/12` (one quarter per flag type). **Both are positive even on simple primes** for large enough K, with zero unmeasured loss. This uses the isolated gains only and the capped charge. In particular replacing the targets or optimizing the metric asks one to reckon with (4), not merely to add putative spare contacts. Equation (4) by itself does not control additive constants, coefficients tending to equality, or contributions from genuine joint pivots.

All calculations in §§1–3 are analytic; replay by the displayed formulas. The general simultaneous comparison for placed tensors (A:187–240) supplies a common law, not permission to maximize the laws separately at different primes or scales. The local freedoms used here are those of H itself.
