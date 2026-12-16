## §0
Result: The two-band cyclotomic comparison forces an actual ES pair from low-norm representations of small primes, even by powers outside the paid ranges, and gives a log-squared-scale version of the z84 least-nonresidue count test; also mixed-order D/X and simultaneous one-layer target bounds.

Label: CONDITIONAL on the cited comparisons in the unverified manuscripts B/H (only H in §§3–6); also using classical PNT, Dirichlet, cyclotomic ramification and finite Fourier analysis. Local calculations elementary relative to their pivot and tame-lift rules.

Scope: Sufficient conditions on the factors of a prescribed integer, with asymptotic thresholds. No universal supply. The optimization in §2 is confined to the indicated profiles, targets and orders. No proof of ordinary ES.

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

## 4. Paying by characters without paying the supplied powers

This time use genuinely joint orders, not a radical bound. First a miss test, then a quantitative input from H (§5). At one x, let `t₁,…,t_J≥2` be packets with `∏ t_j | L`. The index j records multiplicity; primality and pairwise coprimality are unnecessary. Set `G=(ℤ/k)×`, `g=|G|`, `b=log k`. Work at `k→∞`. Fix `c>1`, `Y=c²b²`, and put

    W_r=log r · log(Y/r)        (r prime, r≤Y).

Choose **any** subset Q of these primes coprime to k. Suppose there is an integer matrix M (rows Q, columns the J packets) with

    r ≡ ∏_j t_j^{M_rj} (mod k),    ρ=‖Mᵀ diag(W_r) M‖op,        (5)

where the norm is the largest eigenvalue. In particular there is **no** demand that these exponents can be spent in a solution, even individually. They may also use a packet in multiple rows. This distinguishes (5) from covering the whole group with disjoint subboxes.

**Theorem (conditional on H:V and its local volume rules, plus PNT).** A miss at x implies

    2 Σ_{r∈Q} W_r ≤ Y + √Y b + 2ρ log(g/2) + o_c(Y).                (6)

The error is uniform in the integer p, the window at that modulus, Q and M. In particular if the left exceeds the displayed terms (without the error) by `εY`, for any fixed `ε>0`, there is a hit at every sufficiently large such k. In fact there are opposite products of **subsets of the packets**, with each packet used at most once on each side. This latter version holds for any `k≥3` tending to infinity and units `t_j`, with no L or p in the hypothesis.

**Proof.** Give each subproduct weight `2^{-J}` with repetitions. Its Fourier moduli squared are `Z_χ=∏_j |(1+χ(t_j))/2|²`. If there is no opposite pair, the correlation at `−1` is zero, so the sums of `Z_χ` over even and odd characters are equal. The principal character alone gives 1. Hence some **odd** character has `Z_χ≥2/g` and

    Σ_j θ_j² ≤ 4 log(g/2),      θ_j=Arg χ(t_j) ∈ (−π,π],         (7)

by `−2 log cos(θ/2) ≥ θ²/4` on the open interval (differentiate). This is a finite subproduct argument, related to `notes/z103/FOURIER.md` §1 (indicator rather than subproduct weights) and `notes/z84/WORD_SIGN.md` §4. Now `1−Re χ(r)≤(Mθ)_r²/2` for r in Q. Thus Q contributes at least `Σ_Q W_r − 2ρ log(g/2)` to the weighted real prime sum. The other primes cost at most `Y−Σ_Q W_r+o(Y)` by PNT. Apply (8) below. ∎

### 4.1 Nonvacuity, including long witnesses

Take arbitrarily large prime `k≡−1 (60)`, `c=4`, and all primes `Y/32<r≤Y`. Choose `a_r=3` or 5 in any pattern. Since `g=k−1` is prime to 15, one may take distinct rational primes `t_r>k` with `t_r^{a_r}≡r mod k`, by Dirichlet. Realize them at an actual window: choose p prime, `p≡1 (840)` and `p≡−k (4∏t_r)` by CRT and Dirichlet, p sufficiently large. Then `x=(p+k)/4` and `∏t_r | x`. The matrix in (5) is diagonal, `ρ≤25 log Y log 32=o(b)`. By PNT the Q share tends to `1−(1+log 32)/32>0.85`. This beats (6), and yields an actual ES completion. Yet the supplied powers are unavailable in the **selected** packet list. Further, any paid signed product of s packets equal to `−1 mod k`, raised to the 15th power, gives k dividing a strictly positive sum at most `2Y^{5s}`. Hence `s≥log(k/2)/(5 log Y)`. This is not a lower bound for solutions outside those packets or at other windows. In particular selecting the progression is not a prescription for an arbitrary p.

### 4.2 Cost of the proposed arithmetic input

A necessary condition to beat (6) by a positive fixed share is `log L ≫ b²`, in particular `k≤exp(O(√log p))`. This restricts **these certificates**, not all hits. To see it, `Σ_Q W_r>Y/2`, and `ρ≪Y/b` since `log φ(k)∼log k` (also immediate from the Euler product and `ω(k)=o(log k)`). The primes below `Y/16` have total weight `((1+log 16)/16+o(1))Y<Y/4`. Of the remaining Q mass, if at least `Y/8` has `r|L`, use `W_r≤(log 16)log r`. Otherwise mass at least `Y/8` has `r∤L`. For each such r write its representation as `N/D` by taking the positive and negative exponents separately, without cancelling. Then `N−rD` is a nonzero multiple of k. Hence

    Σ_j M_rj² log t_j ≥ log(ND) ≥ b−log Y.

Weight and sum, bounding each diagonal of `Mᵀ diag(W) M` by ρ, to get `ρ log L≥(Y/8)(b−log Y)`. This argument still applies if packets include p itself. The simpler trace check `ρJ≥Σ_Q W_r` (r is not 1 mod k) already requires `J≫log k`. Neither many late simple primes nor a large generated subgroup buys (5) at low norm. The sign constraints in `notes/z108/POWER.md` §7 at late x have no chance of giving a violation there.

## 5. How the H comparison sees the small primes

Here is the analytic input used in (6). It is essentially a smoothed least-character-deviation estimate. No priority claim is intended; one can expect related estimates from classical explicit formulae under Dirichlet GRH. We derive it directly from the independent orders of H:16138–16291. This will also indicate where the loss for large prime factors enters.

**Two-band estimate.** As `k→∞`, for **all** nonprincipal characters χ mod k (extended by zero at nonunits), `Y=c² log² k` with any fixed `c>0`,

    |Σ_{r≤Y prime} W_r Re χ(r)| ≤ √Y log k + o_c(Y).             (8)

In particular there is no average in the integer being tested. We give details also for composite k.

**Signed orders.** Take `E=ℚ(ζ_k)`; a Galois element h acts by its residue `h∈G`. This is a CM field. Write `R(f)=∫ f(z)dz/z²` for a single frequency profile, summing over h on vector profiles. Use a compactly supported real step function f on `(0,∞)`. For real numbers `v_h` of sum zero put `d_h(z)=v_h f(z)`. Take the order `|d_h|` at h, using the two coordinate marks according to sign (first assume integral values), the identity metric, zero weights. Each line receives half the total mass; the line before applying h is the same coordinate line. The envelope is the order itself. Use a class per sign in each pair `{h,−h}`: valid since each side contains a single automorphism (H:15602–15653). The corrected archimedean expression is exactly `A_Γ(d)` with signs, since pairs across the two signs reverse their coefficient. Locally the two independent columns give volume `C_v(d₊)+C_v(d₋)` by H:7699–7722, with `C_v` the quadratic scalar contact (H:7550–7565). Subtracting `C_v(|d|)/2` leaves `C_v(d)/2`; the different term is **not** zero. After multiplying H:V by `2g` the inequality is

    C(d) ≤ A_Γ(d) + D_E R(d²)/2,

with `C=Σ n_v C_v`, `D_E=log|disc E|/g`. Approximation by rationals maintaining `Σv_h=0`, scaling all orders by a common denominator and using homogeneity proves it also for real data. Only finitely many local terms occur for any fixed frequency support and k. Take `v_h=Re χ(h)` and `Im χ(h)` in turn, add the two inequalities and divide by g. The resulting label correlation for `h′=a h` is `Re χ(a)`.

**Finite terms.** We spell out the accounting using H:6174–6204, 14738–14842 (the latter's cyclotomic example has prime conductor). Write

    K_f(n) = ∫ f(z/n) f(z) dz/z².

For frequencies with ratio `n=r^j>1` (r prime), the common-component condition is `h′h⁻¹∈Frob_r^j I_r`, high frequency first, where `I_r` is inertia. It follows by restricting to the same local factor and comparing the two inverse Frobenius shifts on the residue field. The contact is `(log r) r^{-s}/|I_r|` with high slot s; `r^{-s}` changes the base measure to `dz/z²` at the high frequency. Thus the contribution is `log r · K_f(n)` times the mean of `Re χ` on the coset. This mean is `Re χ(n)` at `r∤k`, and has modulus at most one otherwise.

At equal frequencies, for `r^a∥k`, a pair differing by a nonidentity `σ∈I_r` has weight `ν(π−σπ)` after change of measure, with π a local uniformizer. These weights sum over σ to the log valuation of the different by the derivative formula over the maximal unramified subfield. Pairing unordered pairs divides by two. Thus after moving these terms to the right, the net cost at r is

    (R(f²)/2) Σ_{σ≠1 in I_r} ν(π−σπ)(1−Re χ(σ)).

Take `π=1−ζ_{r^a}` (the prime-to-r roots are unramified and the r-power cyclotomic part is totally ramified). Identify inertia with the units mod `r^a`. For `u≠1` in inertia, the weight is `log r / φ(r^{a−v_r(u−1)})` by the cyclotomic uniformizer formula. Equivalently it is `log r · Σ_{j=0}^{a−1} 1_{u∈I_j}/|I_j|`, `I_j={u≡1 mod r^j}` inside inertia. This follows by telescoping using `|I_0|=φ(r^a)`, `|I_j|=r^{a−j}` for `j≥1`, also at 2. Hence the sum costs at most `a log r`, since each subgroup average of `1−Re χ` is zero or one and the omitted identity contributes zero. The total net cost is at most `(log k)R(f²)/2`.

**Two pulses.** Fix `C>1`, `0<η<1`. For `Y>C²` take

    f(z) = 1 on [1,C],    ± z/√Y on [Y/C,Y],    zero elsewhere,

approximating the second pulse by a step function with relative error ≤η on a fixed finite partition in `z/Y`. Use both choices of sign in separate comparisons. Then `R(f²)=2(1−1/C)+O(η)` and the archimedean term after the label average is `O_{C,η}(1)` independently of k. Indeed H:3253–3276,12077–12097 has diagonal interval terms proportional to reciprocal length at fixed endpoint ratio. Within one pulse the homogeneous kernels in reciprocal frequency also scale as length, cancelling the squared amplitude scale Y of the upper pulse; across pulses the kernels are bounded for large Y and the integrals with amplitudes are `O_{C,η}(1/√Y)`. Each label interacts only with itself and its conjugate, with correlation of modulus at most one.

Same-pulse frequency ratios cost `O_{C,η}(1)` in total as they are ≤C. For ratios `n>1`, the cross-pulse part of `K_f(n)` before the step approximation is

    ± Y^{-1/2} ( log(min(Y,Cn)/max(Y/C,n)) )₊ .

Indeed integrate `dz/(√Y z)` on the intersection. Its unsigned value bounds the approximation error after multiplication by η. Ratios supported here lie in `[Y/C²,Y]`. Ramified prime powers thus cost `O_C((log k)/√Y)` since each prime has `O_C(1)` powers in the interval. Higher powers of unramified primes cost `O_C(1)` by `Σ_{r^j≤Y,j≥2} log r=O(√Y)`. The unramified prime weights, multiplied by `√Y`, agree with `W_r` on `Y/C≤r≤Y`, are no larger in modulus below, and have total approximation error `O(ηY)` by PNT. The omitted or changed low tail costs at most `((1+log C)/C+o_C(1))Y` by PNT and partial summation. Thus take `k→∞` with fixed C and mesh, then `η→0`, `C→∞`. The cost `(log k) R(f²)/2` yields (8). No null-profile truncation or assumption on shared measures across different k was used. ∎

The raw `K_f(r)` cannot by itself charge a large simple r at constant strength. Cauchy gives `|K_f(r)|≤R(f²)/√r`, independently of the shape, and likewise for any real vector of profiles with a permutation of labels on the lower slots. The exponent in (5) is used instead to bring an entire set of tests to small frequencies. This attenuation is **not** an estimate for general non-coordinate marks or ramified equal-frequency terms.

## 6. The least-nonresidue windows at log-squared scale

Here the same comparison can be used without representing **both** Jacobi signs. This gives a sufficient factor condition at one p, compare `notes/z84/WORD_SIGN.md` §§1,4, which tests the scale `(log q)^5`. We use no hypothesis about the distribution of factors of `p+q` or `p+4q` to verify the **implication**. The supply is a separate matter.

**Corollary (conditional as in §5).** Given `ε>0` there is `C_ε` such that the following holds for all sufficiently large least nonresidues q at primes `p≡1 (24)`. Set `Y=C_ε log² q`. Either of the applicable conditions suffices for ES at that p:

* `q≡3 (4)`: more than `(1/6+ε)π(Y)` distinct odd primes `≤Y` divide `p+q`;
* `q≡1 (4)`: more than `(1/4+ε)π(Y)` distinct odd primes `≤Y` divide `p+4q`.

There is also a version with integer representations as in (5) instead of literal divisibility, specified below.

**From the two bands to a count.** For any `δ>0`, by choosing `C_ε` sufficiently large in terms of δ, every nonprincipal character mod `u=q` or `4q` has

    |Σ_{r≤Y prime} Re χ(r)| ≤ δ π(Y).

Indeed difference the two log-weighted sums (8) at Y and `(1+h)Y`, divide by `log(1+h)` for fixed `0<h<1`, and allow the intervening primes at cost `(h+o(1))Y` in log weights by PNT. This bounds `|Σ_{r≤Y} (log r) Re χ(r)|/Y` by `O(1/(h√C_ε))+h+o(1)`. For `u=4q` use (8) with `Y/(log u)²→C_ε` instead of equality: the proof is unchanged, since it uses only the limiting ratio and estimates bounded on compact subintervals of positive ratios. Replacing `log r` by `log Y` costs `o(Y)` by PNT. Take h small first, then `C_ε` large.

For row one let `u=q` and let E be the squares in `(ℤ/q)×`; for row two let `u=4q` and let E be the kernel of `(·/q)(−1/·)` on `(ℤ/4q)×`. In both cases E has index two. Every selected odd prime r lies in E: `r<q`, `(r/p)=1`, and reciprocity at `p≡1 (4)` gives `(p/r)=(−q/r)=1` in the first case and `(p/r)=(−4q/r)=1` in the second. In the first row E has odd order, and in the second it is isomorphic by reduction to `(ℤ/q)×`.

Put `j=3,2` respectively. For any nonprincipal character λ of E the powers `λ^i`, `1≤i<j`, are nonprincipal. Extend each to the whole unit group and project onto E with its quadratic projector. Both characters in each projection are nonprincipal. Expanding the square therefore gives

    Σ_{r≤Y prime, r mod u ∈ E} |1+λ(r)+⋯+λ(r)^{j−1}|²
      ≤ (j/2 + O(δ) + o(1)) π(Y),                                (9)

using the projector also to count E-primes; the implied constant is absolute.

**Actual subproducts.** More generally choose any packets `t_i` in E whose product divides `(p+q)/4` or `p+4q` respectively. Suppose the selected primes Q counted in the condition, instead of themselves having to divide the shift, lie in E and have representations (5) modulo u on those packets, with

    ‖Mᵀ M‖op ≤ η_ε π(Y)/log q

for sufficiently small `η_ε>0`. For actual distinct odd prime factors use those very packets and the identity matrix (eventually admissible). Then the subproducts of packets attain every element of E. Otherwise Fourier inversion of the random subproduct distribution at a missing element gives a nonprincipal λ with Fourier modulus at least `1/(|E|−1)`. As in (7), the packet arguments have sum of squares `≤8 log |E|`. The deficit in (9) from the maximum `j²` at each prime in Q therefore totals `O(η_ε π(Y))`: use `1−cos z≤z²/2` for every cosine in the expansion, with arguments given by the rows of M times the packet arguments. Thus `j² |Q|≤(j/2+O(δ+η_ε)+o(1))π(Y)`, impossible by taking δ and `η_ε` small depending on ε. This use of Fourier inversion proves occurrence, not merely generation.

In row one take the subproduct `d≡−p mod q`, possible since `(p/q)=−1`. At `x=(p+q)/4` the divisors d and p of L are opposite. For row two use the same target `−p mod 4q`, in E because `−p≡3 (4)` and `(−p/q)=−1`. Write `p+4q=d a`; then `a≡−1 mod 4q`, so `a=4qm−1`, `m≥1`. With `x=(p+d)/4=q(md−1)` we have `k=d` and `md−1 | x` is opposite to 1 mod d. This gives positive denominators by §1 even without imposing a smallest-denominator ordering on this x. In both rows `4∤k`; replacing 4 by 8 would change the payment.

**Supply test.** For each sufficiently large fixed prime q, and ε below the difference between the applicable threshold without ε and `1/2`, these counts can be realized. At all eligible odd primes `7<r≤Y` impose `p≡−q` or `−4q mod r` respectively, a nonzero square by the definition of E. Use `p≡1` at the other primes below q (impose `1 (840)` too), and choose a nonsquare class mod q. CRT and Dirichlet give infinitely many p; the E count from the projector above suffices. But at **the same q** taking `p≡1` below q leaves at most `O(log q)` distinct small primes in the respective shift (they divide `1+q` or `1+4q`). This is below the required counts. It need not defeat the matrix variant, much less all other windows. Near-squares and late private primes are not ruled out as sources of other certificates. This test passes F1 via `(p/q)=−1`, F2 via the actual 4-windows (not necessarily valid for 8), F3 by the prime assumption and F4 without claiming any particular restricted solution. No averaging over p enters §§4–6.
