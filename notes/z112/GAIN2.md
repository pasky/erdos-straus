## §0
Result: Two sufficient tests force actual opposite divisors at a fixed window, one by two-band Frobenius comparison even from unpaid powers (§§4–6), one by cyclotomic norms of coordinate grids (§§13–14); also mixed-order D/X, simultaneous one-layer and moving-flag bounds, and a profinite ET-avoiding law matching tensor comparisons up to interval deformation and `o(λd)`.

Label: CONDITIONAL on the cited comparisons in the unverified manuscripts B/H (only H in §§3–6); also using classical PNT, Dirichlet, cyclotomic ramification and finite Fourier analysis. Local calculations elementary relative to their pivot and tame-lift rules. §7.1 and tensor applications CONDITIONAL on A's Gauss extension and functional rules, §9 also on A's comparison with Newton cuts and the inputs for (14). §7.2 (14), §§8,10 PROVED relative to z111 `BLIND` §§1–3, Mertens, PNT and for signed (17),(21) only Dirichlet GRH; (18) elementary. §11 PROVED for the isolated functional, §12 CONDITIONAL on the cited H rules and relative to Brun–Titchmarsh and Mertens. §15.1 CONDITIONAL as in §5. Remaining §§13–16 PROVED relative to elementary Kummer ramification for the interpretation only, the divisor bound for the size restriction, Dirichlet for realizing a progression and Linnik for §15's example; §14 example CERTIFIED (Python and independent same-model checks, including CRT norm reconstruction, per review).

Scope: Sufficient conditions on the factors of a prescribed integer, with asymptotic thresholds. No universal supply. The optimization in §2 is confined to the indicated profiles, targets and orders. §§7–10 concern one-parameter tensor loss and laws on profinite avoiders only. Expected inequalities, not realization at any prescribed integer or all tests pointwise on a single profile. §§11–12 use fixed choices of profile type, flag menu and metric. §§13–15 need actual factor packets, with no universal supply. No proof of ordinary ES.

Review: internal hostile Astra, `data/z112/xreview/REVIEW_GAIN2.md`, same model, cross-lab review owed.

Triage: BARRIER-SCOPED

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

## 7. A different spending rule: placed tensors on the *allowed* residue classes

For a prime `r≡3 (4)`, a hypothetical failure at p requires `p≠−u mod r` for **every** `u|(r+1)/4`. Otherwise `C=(r+1)/(4u)` and `B=(p+u)/r` give `4uBC−u−B=p`, hence (★). This is only one part of the forbidden list. A possible use of A:187–240 is to make the value of one polynomial tensor `T(X)` drop at a finite place whenever its input satisfies all the *allowed* conditions there. If `T(p)` is nonzero and integral, the total expected drop from geometric value is bounded by the scale λ times the mean archimedean log Frobenius norm. One would like many independent drops per prime, paid for by a single copy of the input height. Which drops can one force this way? This section is about **one polynomial parameter**, with arbitrary tensor formats, placements, and local scales. The true residue of p is not replaced by a random one in any ES inference.

### 7.1 Local degree theorem

Use A's tensor functional axioms (A:121–186), ordinary sum inequality (A:295–311) and Gauss extension (A:1045–1218). A nonzero placed polynomial tensor T of degree at most d has coefficients over the algebraic closure of the rationals. Work at a fixed place over a prime r with any local tensor functional Π of scale λ, so the scalar valuation of r is `l=λ log r`. Write `Π_t(U)` for the value with variable of Gauss weight t. In particular **`Π₀(T)` is the local Gauss value, not the geometric value**.

There is a nonnegative function `D_T` on the ordinary r-adic integers, with possible infinite values on a Haar null set, such that at every ordinary integer z

    D_T(z) = Π₀(T) − Π(T(z)).

It has a fractional scalar-divisor description. Assign a nonnegative number `m_I` to each non-root ball I of the ordinary digit tree (a residue class modulo `r^j`, `j≥1`). Then

    D_T(z) = l Σ_{I∋z} m_I,    Σ_{children J of I} m_J ≤ m_I,      (10)

where the whole root ball has budget d and is not included in the sum. In particular the mean drop on any set of Haar probability μ, with normalized conditional measure, is at most

    d λ log r / (μ(r−1)).                                          (11)

The formula with μ=1 is sharp by `X^d`. For a set consisting of m first digits, even the conditional mean bound is sharp if at least one of the selected digits supports that scalar root (translate the root if necessary). No independent charge of this size is available for each prime-label test applied to the **same** parameter. A constant tensor has zero drop.

**Proof.** By A's Gauss formula,

    n Π_t(T) = max_j ( Π([X^j]T^{⊗n}) − jt ) + O(W log(nd+1)),     (12)

where W is the fixed placement width and both error directions hold. This gives convexity and slopes in `[−d,0]`. The value at weight 0 is unchanged by integral translation: expand the translated power by binomial coefficients and use the ordinary sum inequality, which costs at most `W log(nd+1)` in the value of the power. Translate back for equality. More generally the value at weight t is invariant under translation by an element of valuation at least t, by the same coefficient argument with the weights. Substituting `rX` adds l to t.

Here is the key branching estimate for the Gauss values `B(t)=Π_t(T)`, `B_a(t)=Π_t(T(a+X))` for `0≤a<r`:

    Σ_a (−B_a′(0+)) ≤ −B′(0−).                                    (13)

Indeed if the sum on the left were larger, choose `D>−B′(0−)` and `0≤d_a≤−B_a′(0+)`, strictly smaller when the latter bound is positive, with `Σ d_a>D`. If necessary take `D<d`; if `−B′(0−)=d`, take `D>d`. For fixed sufficiently small positive t, (12) at `−t` makes every coefficient above `nD` in `T^{⊗n}` have value `≤n(B(0)−δ)` for some fixed `δ>0` and large n. Likewise (12) at `+t` on the translated powers gives that upper bound for every initial coefficient of index `<nd_a` at a. These are Hasse coefficients: no factorial denominator. Subtract the high terms (cost `O(log n)` in value) and interpolate the remaining polynomial of degree `≤⌊nD⌋` using `⌊nD⌋+1` such initial coefficients, taking prefixes at the nodes. The inverse interpolation matrix is integral: the mod-r evaluation on jets is injective by divisibility by the product of the distinct linear factors to the prescribed multiplicities, and dimensions agree. Thus every coefficient has value `≤n(B(0)−δ)+O(log n)`. This contradicts (12) at zero. The reasoning also works for tensors: the linear combinations are ordinary sums of scalar multiples of tensors in a fixed placement set, with at most polynomially many summands.

At a ball `c+r^h ℤ_r`, use the polynomial `T(c+r^h X)`. The Gauss-value drop from this ball to its child a is `B_a(0)−B_a(l)` in that polynomial's notation. Divide by l to define `m_child`. Convexity puts it between `−B_a′(l−)` and `−B_a′(0+)`. Thus (13) gives the claimed branching at every node. The series in (10) is measurable and its Haar mean is at most `l d Σ_{j≥1} r^{−j}`. This proves (11). At a fixed integer z, the Gauss value down its branch is `Π_{hl}(T(z+X))` at depth h. By (12) at each fixed n, first letting h grow and then n grow, it tends to `Π(T(z))` (to `−∞` if the constant tensor is zero). The series itself defines the extension to general r-adic z; no tensor functional on transcendental inputs is assumed. ∎

At an integer argument on the support of A's comparison law, `H(T(p))≤H₀(T)` by the geometric version of (12) at zero and the ordinary sum inequality. Thus the loss in A3 is at most `H₀(T)−Π₀(T)+D_T(p)`. The first difference does not depend on the input. The following test concerns the second part only. It also applies after averaging over the local laws by nonnegativity and measurability in (12).

### 7.2 Almost unchanged single-prime marginals on simultaneous avoiders

Let U be the set of unit profiles avoiding **all** the ET atoms of `notes/z111/BLIND.md` §1 (not an assertion that any ordinary prime avoids them). Write `H_r` for normalized Haar on the r-adic units. Fix B sufficiently large. At each prime `r>B` prescribe in advance any measurable subset `V_r` of unit mass `H_r(V_r)≥1/4`. There is a probability law supported in U in the sense of full measure, taking square units through B and lying in the prescribed sets thereafter, whose marginal at every `r>B` is dominated by

    (1+O(r^{−1/2+o(1)})) H_r(· | V_r).                            (14)

The early marginals have bounded density relative to Haar units. This is domination for the **marginal**, not for all conditioned histories. It improves the density factor for averaging nonnegative losses compared with directly conditioning on the surviving sets of the BLIND tree. It does not improve the worst-history branching bound there.

**Proof (relative to the ET atom bounds in BLIND §§1–3).** Draw the initial coordinates independently from square units. No atom ending at these primes can hold. At r let w be the sum of the unit probabilities `1/φ(r^a)` over atoms ending at r with r-part `r^a` whose earlier prescriptions hold. If `w>1/8` kill this history. Otherwise draw uniformly in `V_r` minus all these current exclusions. Each step, including the early ones, has density at most 8 relative to unit Haar. In particular the subprobability of being alive just before r and matching any fixed earlier class modulo m is at most `8^{ω(m)}/φ(m)`, counting only primes dividing m; no factor for skipped coordinates is needed.

Put `I_r=1` if alive just before r and 0 otherwise, with w set to zero on dead paths. The old-prescriptions pair estimate of BLIND §3 gives

    Σ_{r>Z} 𝔼(I_r w²) ≤ Z^{−1+o(1)}        (Z≥B).                 (15)

Explicitly expand the square: incompatible earlier assignments contribute zero, and for compatible ones the old modulus is the lcm m of the two old parts. Use the preceding `8^{ω(m)}/φ(m)` bound and the two new-part factors. This is termwise bounded by the empty-history tail in BLIND (2), where every `D_ℓ≥8` and the extra new-prime multiplier `D_r²` is unnecessary here. Tests are measurable by countable summation. The killing probability after Z is therefore `≤64 Z^{−1+o(1)}`. Let S be the event of eternal survival, of probability at least `1/2` for B sufficiently large. Every path in S avoids all the atoms, since each ends at a finite step.

For an event at r, before conditioning on S the mass of its surviving occurrences is at most its `H_r(·|V_r)` probability times `𝔼(I_r(1+8w))`: on continuing, the density inflation is at most `1/(1−4w)≤1+8w`. Divide by `Pr(S)`. Now `𝔼 I_r−Pr(S)≤r^{−1+o(1)}` by (15) starting just before r, with a harmless absolute constant at the boundary, and `𝔼(I_r w)≤r^{−1/2+o(1)}` by Cauchy. This proves (14). ∎

For the resulting law, the **total excess of the mean drops** on any set of late primes over the corresponding prescribed Haar means is at most `O(dλ)` for a degree-d tensor: apply (11), (14), and `Σ_r r^{−1/2+o(1)} log r/r<∞`. This bounds even the sum of the positive parts of the individual mean differences, not a difference of two infinite sums. In fact one may use different local functionals and tensors at each prime if degrees and scales are bounded by d and λ. The same law works for every such test. With `V_r` the full units and including the bounded early cost, this gives

    Σ_{r≤Y} 𝔼 D_{T,r}(z_r) ≤ d λ (log Y + O(1))                    (16)

by Mertens. Thus a bound claimed for **every** local avoider cannot manufacture `≫dλ log²Y` sensitivity to one input by multiplying the number of skipped classes at each prime into the gain. If instead prescribing one quadratic sign, (14) compares with that restricted Haar measure, not with unrestricted Haar; the leading upper bound from (11) then doubles. No control of the realized `D_T(p)` at an arbitrary prime follows from (16).

## 8. Comparison with the actual archimedean size, and exact rigidity

How far is an allowed profile from satisfying the product formula at p, not just per-prime density constraints? We can force an upper bound close to the right scale for **every** shifted linear factor simultaneously, even keeping the actual quadratic signs. The following bound is on expectations under a common law. It does not say that one profile satisfies every inequality pointwise.

**Simultaneous estimate.** Suppose `p>B` is prime, `p≡1 (8)` and a square modulo all odd primes through the fixed B of §7.2. There is a law on U matching `(p/r)` at every odd prime `r≠p` such that, for every integer `a≠p`,

    𝔼 Σ_{r≠p} v_r(z_r−a) log r ≤ log |p−a| + O(log log(3p|p−a|)). (17)

Here `v_r(r)=1`. We use the Dirichlet GRH prime estimate as in `STATUS.md` §1B (reported Lean verification, unrefereed; no local replay). Without requiring any signs beyond the initial square prefix, one can take **any** integer p and replace the error by `O(1+log log(3|p−a|))`, also summing at p when p is prime, without GRH. Constants may depend on fixed B.

**Proof.** For `r>B`, `r≠p` use the prescribed sign and additionally omit the residues

    p+j  (|j|≤r/log² r),    p s²  (1≤s≤r/log² r).

At p take all units. The omissions cost `O(1/log² r)`; take B large enough that the remaining mass is at least `1/4`. Use (14). At primes through B the expected log loss is `O_B(1)` in total from bounded densities. If `a=0` the left side vanishes. Otherwise put `h=|p−a|`. A late prime contributing satisfies `r/log² r<h`, hence `r≤R(h)=C h log²(3h)` for an absolute C. For such a prime r not dividing a, the probability of agreement modulo `r^j` is at most

    (1+O(1/log² r)) (1+(pa/r)) / φ(r^j),

by the prescribed sign and (14). At nonunits agreement is impossible. After summing on j and multiplying by `log r`, replacing `r/(r−1)²` by `1/r` and dropping the density error costs `O(1)` summed over r. Thus the ordinary part is at most `log h + O(1+log log(3h))` by Mertens. If `pa` is not a square, the remaining character sum is bounded above by `O(1+log log(3|pa|))`. Indeed up to `log⁶(3|pa|)` use Mertens; beyond this use partial summation of the GRH log-weighted prime bound `O(√t log²(4|pa|t))` for the nonprincipal Kronecker character on odd primes. One may use the inducing primitive character and allow `O(log(4|pa|))` in the prime sum for omitted Euler factors. This proves (17) in that case. If `pa` is a square then `a=p s²` with positive integer `s≥2`. Now the second omission gives `r≤R(s)` and even twice the Mertens bound is at most `2 log s+O(1+log log(3s))`, as needed. For the unsigned version take just the first omission at **every** late prime with the remaining units as prescribed set; the character term is absent. ∎

For instance with `F(X)=∏_{i=1}^d(X−a_i)`, `a_i≠p`, `|a_i|≤p^A` for fixed A, the left side of (17) for F is at most `log|F(p)|+O_A(d log log(3p))`. This comparison uses the value at p even for roots very close to p. A scalar is a tensor in A3. This is not a bound of that precision for arbitrary placed tensors.

**Sharp boundary of this relaxation.** Dropping the additive allowance altogether on all linear factors forces exact digits. Let `z_r` have any joint probability law on ordinary r-adic integers (units not required). For integer p and `1≤H<p` one always has

    Σ_{1≤|h|≤H} (𝔼 Σ_{r≠p} v_r(z_r−p−h) log r − log |h|)
       ≥ Σ_{H<r≤2H, r≠p} (log r) Pr(z_r≠p mod r),                (18)

where p is prime and r runs over primes. In fact for each prime power `m=r^j≠1` with `r≠p`, the count of h in the summation congruent to `z_r−p mod m` is at least `2⌊H/m⌋` (one floor from each sign). If `m/2≤H<m` and this residue is nonzero it is at least one greater. The floors sum with the indicated log weights to `2 log(H!)`. This proves (18) and the analogous detection at every power in `(H,2H]`. Thus exact upper bounds with no error for the individual shifts through H would force concentration at the true digits for every `r^j≤2H`, `r≠p`, by using all shorter intervals too. Under the law constructed for (17), `z_r≠p mod r` for every late `r≠p`. Hence for `H→∞`, `H<p`, the mean excess per shift in (18) is at least `1/2−o(1)` by PNT. This obstruction is about the artificial law, not about ES: the true tuple `z_r=p` has zero excess. A successful comparison still needs to leverage actual size or higher interactions at the precision where the two laws part company. There is no contradiction from inserting the artificial tuple into A3, whose tensor must be the same global tensor at every place.

**Screens for §§7–8.** F1: a square prefix is built into the auxiliary law, not a prime-square discrimination argument. F2: the displayed forbidden classes use numerator 4; neither local degree nor the scalar product formula supplies a class for 8. F3/F4: no recovery of the prime-line (★) test is inferred from density losses; real solutions at composites and at restricted zeros may use other classes. `FRONTIER.md` B1/B6: the restrictions on what can be forced by *every* profinite avoider do not transfer these results to an ordinary size-bounded input.

## 9. Simultaneous adelic comparison on an avoiding law

The degree test (16) ignores the generic losses, the cost of representing T at infinity, and the rank of the tensor. We now keep them. The issue is whether an auxiliary tensor can force an ET hit by showing that *every* profinite avoider incurs more loss than a height budget computed near the input p. Here the references for A's law, Gauss extension and height with cuts are A:187–240,1045–1218,1222–1272,1322–1415.

### 9.1 The test

Let `η,ζ>0`, `η+ζ<1`, and let `p→∞` be positive integers, for instance the prescribed hard primes. Put `Y=p^η`, `Z=ζ log p`. Through B as in §7.2 start with square units, then at each prime `B<r≤Z` allow **any prescribed measurable set** of unit probability at least `1/4` under `H_r`. For example one can match all quadratic signs of p through Z if p is square through B. After Z there is no prescription other than ET avoidance. Pick `η<η′<1−ζ`, and put

    M=lcm(1,…,⌊Z⌋),   N=⌈p^{η′}⌉,   I=[p,p+MN),   t=λ log N.

Thus `MN=p^{ζ+η′+o(1)}=o(p)` by PNT. Consider the following tests:

* Any nonzero placed polynomial tensor `T(X,U)` with algebraic-integer coefficients and degree ≤d in X. U is any finite list of additional formal variables with arbitrary Gauss weights w, or empty. The scale λ is any positive real number. Use the same placements and test data at all places. The tensor and all these quantities can depend on p.
* Put `C=H_{0,w}(T)` (geometric value), and for ordinary r-adic `z_r` use `Π_{λ,r;w}(T(z_r,U))` for the specialization of a realization of A's local functional in the sense of (10), retaining U. Explicitly it is the local Gauss value at `(0,w)` less the digit loss. Take the local expectation of A independently of the test input law.
* One archimedean cost `ℳ` is the maximum over integers `n∈I` of the mean over complex embeddings of

      log sup_{|V|=|U₁|=⋯=1} ‖T(n+V,U)‖_F .

  Alternatively, at each such n use **any** valid right side in A:1403–1415 divided by λ, with polynomial `T(n+V,U)` and weights `(t,w)`, taking precisely the infinite places for the places of deformation. Take the maximum of these costs. In particular any proposed archimedean improvement must respect the hypotheses of A's cuts at the shifted tests used, not just at p.

**Theorem (conditional on A as above and relative to the inputs of (14)).** One law with the stated prescriptions on U's **avoiding profiles** (in this paragraph U for the set in §7.2, not the formal variables) gives for **every** test

    Σ_{r≤Y} 𝔼 [ C − Π_{λ,r;w}(T(z_r,U)) ] ≤ λ ℳ + o(λd).           (19)

The `o(1)` multiplier depends only on the fixed cutoff parameters and the bounds of §7.2, not on the tensor data or prescribed sets. For `d=0` the error is zero. When there are no extra variables and coefficients are nonnegative rational integers, one may take `ℳ=log ‖T(p)‖_F` in (19): by positivity the circle supremum exceeds that norm by a factor at most `(1+(MN+1)/p)^d`. Also `H(T(p))≤C`; that replacement on the left is allowed for nonzero `T(p)`.

This is a scoped barrier. For example, on a nonnegative test, a lower bound for the displayed left-side costs **at every avoiding profile** greater than `λ log ‖T(p)‖_F + ελd` with fixed `ε>0` and `d>0` is impossible for large p. A positive linear combination with external nonnegative weights likewise pays at most the sum of the errors in expectation. This does **not** preclude a proof requiring only the actual p-specific tuples, additional sign data at larger primes, lack of stability under archimedean displacement, a smaller strict margin, or nonlinearly combining the losses. The law is on profinite data, not a supply of integers of bounded size. In particular the geometric value at a hypothetical global tensor is not asserted to exist on a varying tuple.

### 9.2 Proof

The proof uses the law (14) with all-unit prescriptions after Z. We give details of both the passage to extra formal parameters and the comparison of small and large primes.

First, (12) and (13) still apply to the variable X alone with U retained throughout. For clarity write `Π` for either a local functional or H. For `A_j(U)=[X^j]T^{⊗m}`, the weighted coefficient estimate is

    m Π_{s,w}(T) = max_j {Π_w(A_j) − sj} + O_T(log(m+1)).

The upper bound follows by the ordinary sum inequality and the restriction of the joint Gauss extension to U (unchanged by (12)'s coefficient formula, A:1209–1218). For the reverse bound apply A:1091–1118 to each `A_j` with exponent one: its weighted value is bounded by the maximum over its U coefficients plus `O_T(log(m+1))`, as its degree is `O_T(m)`. Apply the joint coefficient estimate to T at power m. Thus §7.1 works for `Π_w` also. The constants here need not be uniform: they disappear at fixed data as m tends to infinity, leaving an **exact** degree rule. For H, use the same proof at trivial valuation, so any finite list of distinct rational centers has distinct residues and admits integral Hermite interpolation.

Draw the prefix of z modulo M. Given this prefix, choose n uniformly among the N integers in I congruent to it modulo M. These are only auxiliary sampling centers, not extensions of the profile at all primes. Write `T_n=T(n+V,U)`, `C_n=H_{t,w}(T_n)` and `B_r=Π_{λ,r;0,w}(T)` for an individual local realization. For each fixed prefix, by (13) for H and convexity,

    0 ≤ 𝔼_n(C−C_n) ≤ td/N.

Indeed the N centers have sum of outgoing slopes at most d and translation does not change `H_{0,w}`. For the finite terms compare the two nonnegative drops from `B_r`: the full specialization drop of z and `B_r−Π_{λ,r;t,w}(T_n)`. The latter contains at least the first `⌊log N/log r⌋` levels of n's ordinary digit path by monotonicity in t.

For `r≤Z` the first `j_r=⌊log Z/log r⌋` levels agree exactly by construction. The remaining mean loss at z is at most

    O_B(d λ log r / (r^{j_r}(r−1)))

by (10) and the bounded **marginal** densities from §7.2. The sum is `o(dλ)`: split at `√Z`, using `r^{j_r}>Z/r` below and `j_r≥1` above. There is no need to identify the two local functionals on different inputs: use the **same** realization in these comparisons, and only then average.

At `Z<r≤Y`, (14) with unrestricted units compares z to full additive Haar on the ordinary r-adic integers up to density `≤1+O(r^{−1/2+o(1)})`. By (11) this costs `o(λd)` summed over all such r. For each fixed prefix the N centers form a progression with step M prime to r. At each of the first `j=⌊log N/log r⌋` levels, each residue has probability differing from Haar by at most `1/N`. The weights on that level sum to at most d. Including the Haar tail beyond j, the excess over the sampled drop at r is therefore at most

    d λ log r · ( j/N + 1/(r^j(r−1)) ) ≤ (d λ/N)(log N+2 log r).

Its sum is `o(λd)`. We used no bound for the density of `z_r` *conditional* on the sampled prefix: we compare the full z marginal to Haar, then Haar to the centers for any prefix.

Finally for each n apply A's Newton-cut inequality (or its unit-circle case) to `T_n`, **including the generic losses** `C_n−Π_{λ,r;t,w}(T_n)`. These are nonnegative on the support by A's polynomial domination (A:1260–1272), so take just `r≤Y`. Their sum of expectations is at most `λℳ`. Replacing `C_n` by C after averaging costs `≤π(Y)td/N=o(λd)`. The two finite-place comparisons replace the local term by the specialization at z, with the errors proved above. This gives (19). ∎

## 10. A direction where the interval deformation really matters

The proposed escape from (19) was to invert a small shift without paying for the large coefficients of the numerator and denominator separately. First test the linear forms `F_a(X)=1+a(X−p)`. For any law on ordinary r-adic integers and `1≤A<p`,

    (1/A) Σ_{1≤a≤A} 𝔼 Σ_{r≤A} v_r(F_a(z_r)) log r
      ≥ (1/A) Σ_{r≤A} ⌊A/r⌋ log r · Pr(z_r≠p mod r).              (20)

Indeed at a displacement the equation `F_a(z_r)=0 mod r` picks one unit residue of a. Yet `F_a(p)=1`. With the law of §8 the right hand side is `log A−O_B(1)` by Mertens and the prime number theorem. The same holds for the unrestricted late primes under (14), since `Pr(z_r=p mod r)≪1/r` there. Thus for rational-slope tests the near-product error of (17) cannot generally omit the slope cost: no `o(log A)` uniform error at the actual norm 1 is possible for these laws. Each coefficient vector has a large cancellation at p, not controlled by the unit-circle example after (19).

**Complementary bound at the actual norm (relative to the signed inputs of (17)).** Still matching all the signs there, one law on ET avoiders gives simultaneously for coprime integers `a>0,b`, `h=|ap−b|>0`,

    𝔼 Σ_{r≠p} v_r(a z_r−b) log r ≤ log h + log a
                                  + O(1+log log(3pah)).            (21)

To see this, enlarge the omissions of (17) at `r>B`, `r≠p`. With `L=r/log³r` remove all `b/a mod r` with `r∤a` and `a|ap−b|≤L` (here juxtaposition means multiplication). There are `O(L log(2L))` such choices by summing the number of signed differences over a. For the exceptional squareclass also remove `p(s/t)²` for coprime positive s,t with `r∤t`, `s≠t`, `t|s−t|/g≤L`, where `g=(p,t²)` is 1 or p. Again the bars mean absolute value. Count by the positive integers `t/g` and `|s−t|`: at most two t and two signs per pair. This still costs `O(1/log² r)` of the unit mass, uniformly in p. As in §8 increase B if necessary.

At a prime dividing a or b there is no agreement; `b=0` is trivial. Otherwise use the argument of (17) with character `(pab/r)` through `R(ah)` with `R(u)=C u log³(3u)`. This suffices since `|b|≤ap+h` and the nonprincipal character costs `O(1+log log(3pah))`. If `pab` is a square then `b/a=p(s/t)²`, with `a=t²/g` and `h=p|t²−s²|/g`. The second omission cuts off at `R(t|s−t|/g)`. Twice the Mertens log has the claimed size since `(t|s−t|/g)²≤ah`. ∎

**Attempt to spend the displacement.** For an actual prime `r≡3 (4)` and `u|(r+1)/4`, absence of the corresponding hit makes `p+u` a unit at r. Thus evaluating `F_a` at the forbidden center `−u` gives compulsory losses, exactly one residue a mod r. But this changes the global argument. In the normalized product

    ∏_{a=1}^A (a−1/(p+u)) / A!

at every `r∤p+u` one gets nonnegative valuation by counting one residue mod each prime power, *whether or not r is a target*. At every `r|p+u` the exact valuation is `−A v_r(p+u)−v_r(A!)`. Thus normalizing to save at infinity brings the whole pole back at finite places. To share the cost across reciprocal shifts I tried `X_u=p+u, Y_t=4pt+1, D=4ut−1`. Since `4tX_u=Y_t+D`, `gcd(X_u,Y_t)=gcd(X_u,D)`. Only equality to D pays this (★) test. A proper common divisor m can correlate two losses without giving the payment: it can have `D/m≥3`. I did not force equality by the simultaneous comparison.

These distinctions are at the given p; no averaging in p is invoked. The screens of §8 still apply. In particular (20) cannot show displacement at the actual input, for which the right hand side vanishes. The signed law in (21) is a separate choice from the law of (19).

## 11. Moving flags on a high-degree cover of the actual window

A direct way to try to recover the class, with **no** `1/√r` factor on a large simple prime r, is to weight a moving algebraic flag, not just correlate two rational lines. At `k=4x−p` take the k-th root of `−p/k`. At every prime of x it reduces to a k-th root of unity. A different flag can be chosen for each place. The catch is that all embeddings of the flag field have to use that choice together; rotating the marks to agree with the flag at many embeddings spends height. Here is a quantitative tradeoff, including the other rational primes at which taking powers can produce agreement, then a joint test in §12. In particular these estimates allow the flag choices to be designed **after** reading the actual divisors and the set of occupied classes.

### 11.1 Model

Restrict to prime `k≥3` in §1. Thus `k≠p`, `k≤2p`. Put `N=k−1`, `F=ℚ(ω)` for a primitive k-th root ω, `U^k=−p/k`. The splitting field `E=F(U)` has degree k over F by the valuation at p. At each embedding `h∈𝔽_k^×` of F, `ω↦ω^h`, take evaluated mark

    P_h=[1:ω^{j_h} U^{e_h}],   e_h,j_h∈ℤ,   k∤e_h,   D=N⁻¹ Σ_h |e_h|.

Take the identity metric, common order one on `[1,T)`, `T>1`, and among the flags over F use `[1:ω^a]` with **any** `a∈𝔽_k` and any nonnegative weight, possibly different at every finite place v of E, finitely supported. Use H:16313–16386,16483–16494,16862–16926 (`V-relative`, common factors one). In the h evaluation, the flag is `[1:ω^{ha}]`, not `[1:ω^a]`. Its global charge is `S=log√2`. For H's actual conclusion impose its stability as well. In bounding what can be gained we allow all these weights even without stability. Divide by `R=1−1/T`. The mean height on the right is at least

    D log(max(k,p))/k,                                             (22)

by the ordinary sup height and the power rule. This is a lower bound before the archimedean comparison term.

Let `J_iso` denote the sum of the **isolated** first-layer gains: at `v|r` write the weight as `w log r`, `c_h` the contact of the evaluated mark with the evaluated flag, in units `v(r)=1` after primitive normalization. The summand, with local weight `n_v`, is

    (log r)/R · ( N⁻¹ Σ_h ∫₁ᵀ min(wz/2, c_h−wz/2) dz/z² − S w ).

Here and in §12, `n_v` is the normalized local degree. This formula includes the flag charge but **not** the scalar contact subtraction, the different or the change from isolated to joint pivots.

**Power-height bound (elementary in this model).** Uniformly in T, the exponents and the choices at finite places,

    J_iso ≤ (D/k) [ .16 (4k/N+2) log(3p) + O(log log(3p)) ].        (23)

In particular the leading ratio to (22) is at most `.96+o(1)` when `p,k→∞`. This is not a bound for unrestricted covers, metrics, profiles, or for all joint gains.

### 11.2 What has to match

At p and k every mark has zero contact with these flags, by the valuation of U. Elsewhere let t be the multiplicative order of `−p/k` modulo r. Match is impossible if `k|t`: the reduction of `U^{e_h}` must have k-th power one. Otherwise, at each place write the reduction of U as `ω^d V`, where V has order t. This is unique since `k∤t` and the k-th power has order t. In the average over v above r, d is uniform in `𝔽_k`: applying the group `U↦ω^b U` over F permutes the places with their weights and translates the label. For any intercept a, a match at h requires exactly

    t | e_h,     f_h(d)=a,     f_h(d)=(j_h+e_h d)/h   in 𝔽_k.     (24)

In that case `c_h=m_r+v_r(e_h)`, with `m_r=v_r((−p/k)^t−1)`. Raise the quotient of the two second coordinates to the k-th power (k is a unit) and use ordinary lifting of the exponent, also for negative powers. At 2, `t=1` and `−p/k≡1 mod 4` by the window identity; the same formula holds. Denote by `n_q(d)` the **largest fraction** of the N labels satisfying `q|e_h` and `f_h(d)=a` over all a, and put `y_q(d)=(2 n_q(d)−1)₊`. For upper bounds the intercept may even be reoptimized at each q.

First count only the contact `m_r` at matched slots. Reserve `S₀=.34` of S for this part. If the matching fraction is n, the optimized isolated gain divided by `m_r` and in units of `log r` is

    F(n) = n (T exp(−(B/2+S₀)/n)−1)₊ / (T−1),   B=log T,

with `F(0)=0`. Indeed differentiate in w, using the threshold `m_r/w` as in §3. For `y=(2n−1)₊`,

    F(n) ≤ .16 y².                                                 (25)

If `y=0` the gain vanishes. Otherwise use `exp(αs)−1≤α(exp(s)−1)`, `α=2y/(1+y)`, `s=B/2−S₀/y`. This gives the bound `y (√T exp(−S₀/y)−1)₊/(T−1)`. Its maximum over T is `y(1−√(1−exp(−2S₀/y)))/2`, by differentiation. Rationalize and use `exp(−2S₀/y)/y ≤1/(2 exp(1) S₀)`. The coefficient of `y²` is at most `1/(4 exp(1) S₀ (1+√(1−exp(−2S₀))))<.16` (already `exp(1)>2.718`, `exp(.68)>1.973`).

For the remaining contacts use `ε=S−S₀>0` and

    g(s)=R⁻¹ ∫_{1≤z<T, wz≥s} dz/z²,    ∫₀^∞ g(s)² ds ≤ 2w/R,

by `g(s)≤min(1,w/(Rs))`. Since the minimum in the isolated gain is `min(wz,c_h)−wz/2`, the increment above the base term is bounded, after its remaining charge, by

    Σ_{j≥1} n_{tr^j}(d) ∫_{m_r+j−1}^{m_r+j} g(s) ds − ε w/R
      ≤ (2ε)⁻¹ Σ_{j≥1} n_{tr^j}(d)².                              (26)

Use Cauchy and complete the square. Crucially this is `n²`, **not** the squared positive majority y². Even a minority can relieve a negative tail. The same-model reviewer caught that error in an uncommitted proposal: at `p=337,k=3,x=85,r=5`, take `e₁=1,e₂=5,j_h=0,a=d`, giving contacts 1 and 2, `n₅=1/2`.

### 11.3 Price the simultaneous choices

Sort the signed integers `e_h` nondecreasingly, retaining the affine functions of the corresponding slots. Give adjacent positions `i,i+1` weight `w_i=min(i,N−i)`. A subset of m positions with `m>N/2` has at least `2m−N−1` internal adjacent edges, since each missing position can destroy at most two. The smallest `2m−N−1` weights sum to `(m−N/2)²`. Thus

    Σ_{q≥1} φ(q) Σ_{d∈𝔽_k} y_q(d)² ≤ (4k/N+2) D.                 (27)

In detail, for each q and d take the subset attaining `n_q(d)` in (24). Bound `N² y_q(d)²/4` by the internal edge weight. For each adjacent pair i the q-sum costs at most `gcd(|e_i|,|e_{i+1}|)` by `Σ_{q|g} φ(q)=g`. For unequal neighbors this is at most the gap, and there are at most k labels d. The weighted gaps sum to at most `Σ|e_i|` by telescoping the two halves. For equal neighbors the two affine slopes differ since the indices h differ and `k∤e_h`, so at most one d works. Use `w_i≤N/2` and sum `|e_i|` there. Dividing by `N²/4` gives (27).

For each t, `Σ_{ord=t} m_r log r≤φ(t) log(3p)`. Indeed the powers at these primes divide the absolute value of the homogeneous cyclotomic polynomial `Φ_t(−p,k)`, since no proper divisor of t gives this order. Each complex factor has modulus at most `p+k`. Equations (25),(27) and uniformity in d give the leading term of (23).

For (26) put `q=tr^j`, `j≥1`. The prime r is the largest prime divisor of q since `t|r−1`, so this representation is unique when it occurs. For a pair of labels h,h′ the sum of `log r` over all these q dividing both exponents is at most `log gcd(|e_h|,|e_{h′}|)`: each r occurs at most its valuation in that gcd. Bound `N² n_q(d)²` by the number of ordered pairs with `q|e_h,e_{h′}` whose affine functions agree at d. Different functions agree at most once. Their normalized contribution before dividing by k is at most `N⁻¹Σ log|e_h|≤D`. Within a group of identical functions the signed exponents are distinct. Charge an ordered pair to the larger magnitude `m=|e_h|`, allowing both orientations. For `m≤p²`, the sum of the gcd logs against all smaller or equal distinct signed exponents is at most

    2 Σ_{j=1}^m log gcd(m,j) ≤ 2m Σ_{r|m prime} log r/(r−1)
                             ≪ m log log(3p).

For the final bound split at `log(3p)` and use Mertens below, `Σ_{r|m} log r≤log m` above. For `m>p²`, `N log m≪m` suffices. There are k possible agreements for identical functions. With the `N⁻²` normalization and `k/N≤3/2` this costs `O(D log log(3p))` in total before division by k. This proves (23). ∎

## 12. Keeping the genuine joint pivots

In the same model let `J` use the actual `G_v^F` of H:16313–16386 in place of the isolated readings, still subtracting the flag charge and dividing by R. Then, for sufficiently large k,

    J ≤ J_iso^max + O(log(2kD log(3p))),                             (28)

where `J_iso^max` denotes the supremum of the isolated score over flags and finite weights **without** imposing stability. It can be replaced simply by the right side of (23). This uses the pivot and contact rules of H and Brun–Titchmarsh; there is no restriction on the bandwidth T. In particular, if `k→∞`, `k log log p=o(log p)`, then **even this joint score** is at most `(.96+o(1))D log p/k` for arbitrary exponents. The H:V-relative archimedean correction divided by R is bounded below by an absolute negative constant: for each h the mark is constant on one interval, `C_{P_h}/R≥−(γ+log(2π))/2` and the indicated reflection term is nonnegative. Thus in this range the test stays strictly below the height comparison, even if one attempts to route the marked directions using the miss. This is not a statement at all k.

**General bound.** For any slot read its better isolated column multiplied by the product of the generators `ξ_τ` at all earlier slots. The column is admissible and kills the earlier readings. The added cost summed over pivots is at most the scalar pair contact `C_v^F` by H:6174–6204,7550–7565,16313–16386. This is the single-column upper argument of H:1523–1578, here taking the minimum separately for each slot. In the common-order profile, counting the equal-frequency contacts gives `N R δ_v/2` for the different of the completion of F (as in §5); the others give `N C_r^0` by the Frobenius coset sum. The scalar subtraction and different in `G_v^F` therefore leave at most the following addition to the isolated bound at r after normalization:

    C_r^0/(2R) = (log r)/(2R) Σ_{j≥1} (r^{−j}−1/T)₊.

Used indiscriminately this would grow with T.

**Pair improvement.** Exclude `r|pk`, `r≡1 (k)` and primes for which `s=−p/k mod r` satisfies `s^b=1` for any nonzero b among the `e_h` or their pairwise differences. At a remaining prime there is **no** contact with a weighted flag. For each unramified component (H:16483–16494), consider the first two slots when they occur, at frequencies `u,ru` for `1≤u<min(r,T/r)`. Their evaluated marks are `P_h,P_{rh}`. If the second reduction is not the r-th power of the first, the sum of their weighted pivots against `du/u²` is at most zero, **for every flag weight**.

Indeed in the common component the flag is a fixed integral basis whose evaluations on the residue field change by Frobenius. Write the two rows in that basis as `(A_i,B_i)` with `B_i` units by absence of contact. Put `x=u w_v/2` in log units. The first pivot is `−x`. For the next use in the unshifted input coordinates the column `(1,−T_{2x} L)` with `L` an integral lift under `θ₀` of `A₀/B₀` and `T_{2x}` the ratio of the two shift brackets. It kills the first reading. Under `θ₁` the reduction of L is the r-th power of its earlier reduction. Thus the remaining difference of ratios is a unit, giving output valuation `rx`, hence weighted cost x. Use value-group shifts first, then continuity. Compare at this prime to the general upper bound with **isolated weights reset to zero**, not to the isolated terms at the original positive weight (their pair sum would be `−2x`). Every isolated pivot here is nonpositive, and so is the signed flag charge. Process these slots first on each component and bound the remaining slots by their nonpositive isolated terms plus the usual earlier-slot contacts. Thus we save the pair contact over the zero-weight upper bound. The reset is just in the majorant `J_iso^max`, where stability is not required.

Raising an alignment of the two reductions to the k-th power shows it is impossible if `e_{rh}≠e_h` at this prime. In the equal case, varying the place by `U↦ω^j U` changes the quotient of the compared reductions by `ω^{j(1−r)e_h}`. This ranges over all k phases because `r≠1 (k)`. Thus alignment has weighted probability at most `1/k`, also if some places repeat under this action. The saving over the general bound at a remaining prime is at least

    (1−1/k)(log r)/(rR) · (1−1/min(r,T/r))₊ .

**Summation.** For `T<2` there are no pairs. Otherwise `R≥1/2`. Terms of order `O((log r)/r²)` cost `O(1)` in total, so the net addition is at most

    R⁻¹ [ −(1/2−1/k) log T + Σ_{excluded r<T} (log r)/r ] + O(1),

using Mertens and `Σ_{r<T} log r=O(T)`. The excluded primes other than the progression divide a nonzero integer of log size `O(k²D log(3p))`: take pk and the products `|(−p)^{|b|}−k^{|b|}|` for the listed exponents b. Splitting at this log-size bound as in §11.3 costs `O(log(2kD log(3p)))`. For the progression use Mertens up to `k²`; above that, Brun–Titchmarsh gives `π(z;k,1)≤4z/((k−1)log z)`. Partial summation costs at most `4(1+log T)/(k−1)` above `k²`. The log T coefficient is negative for large k, proving (28). ∎

For (23) and (28) there is no assertion of a sign-specific transfer for `k=3` or any other fixed modulus. These are local calculations on the proposed cover, not proofs that the global ES failure would be possible. They leave open changing the profile or the metric, and, in (28), making k large compared with `log p / log log p`.

## 13. A different interaction: turn the prime label into an inertia direction

Here is the part of the Kummer approach that survives independently of the height conjectures. Work first with prime k as in §11. Isolate a squarefree product of odd primes r of L (using the selected occurrences only); suppose there are at least two distinct residues among them modulo k. Form

    A₀=∏ r,    B₀=∏ r^{c_r},   c_r≡r mod k,   1≤c_r<k.

Over `F=ℚ(ω)` adjoin k-th roots of both. The two classes are independent modulo k-th powers, by looking at valuations over the two distinct slopes. Thus the group over F is `𝔽_k²` in the coordinates multiplying the roots by powers of ω. At r the inertia group is **the line generated by `(1,c_r)`**. Indeed the first radical has valuation `1/k`; the second divided by the `c_r`-th power of the first is a k-th root of a unit, unramified by simple-root lifting. This uses `r≠k` and unramifiedness of F at r. The line can encode a large simple r without the frequency attenuation after (8).

One scalar use of this was to try to collect all the resulting equal-frequency contacts. On functions of the two radical indices, inertia averaging projects onto the additive characters indexed by `(i,j)` with `i+rj=0 in 𝔽_k`. On the mean-zero space the images for distinct slopes are orthogonal. In particular for the line projections `P_r`,

    Σ_r log r · ‖P_r f‖² ≤ max_c (Σ_{r≡c (k)} log r) · ‖f‖²

for every mean-zero f. This follows by Parseval. In H's scalar contact rule the equal-frequency part at each such tame prime indeed involves an average over inertia: each nonidentity weight is `(log r)/k` when the ramification index is k, since the uniformizer of order `1/k` is multiplied by a nontrivial k-th root of unity and the difference of this root from 1 is a unit. Thus the log valuation of the different here is `(k−1)(log r)/k` (correction to `aa33eaa7b`, same-model reviewer). The different minus the contact makes a penalty for the part *outside* that invariant space as in §5. This observation is not an application of the CM envelope simplification to the generally non-CM radical extension. Nor is the upper bound a lower bound for any overlap.

Instead use the **exact coincidence** of the restrictions of two additive characters to one inertia line. If the character indices are `(i,j)` and `(i′,j′)`, this asks for

    i−i′ + r(j−j′) = 0 mod k.                                    (29)

There is a sign problem even with short vectors: a collision can mean equality rather than opposition of two paid ratios. A common reserve and a negative slope fix the orientation. The next test also works for a single slope or for a signed product q in place of r; the latter is just a linear projection, not an assertion that the product itself defines an inertia group.

## 14. Forcing a simultaneous coincidence by a cyclotomic norm

Return to `p≡1 (4)` prime and `k=4x−p` in §1. Allow **composite** k too (`k≡3 (4)`). Write `χ=(·/k)`; “positive” means `χ=1`. For an integer `D|L`, a ratio on D means `u/v mod k` for actual divisors `u,v|D`. It need not use distinct prime factors on the two sides. Take

    D₀ D₁ D₂ D₃ | L.

Let `Q` be any nonempty set of **distinct negative residues** that are ratios on `D₃`. Let `A,B ⊂ ℤ/k`, `a=|A|≥2, b=|B|≥2`. Impose these two conditions:

* Every difference of distinct elements of A is, up to sign, a positive unit of the form `d₁ t₁`, with `d₁|D₀` and `t₁` a ratio on `D₁`.
* Likewise for B with `d₂|D₀` and `t₂` a ratio on `D₂`.

The two occurrences of `D₀` are the **same reserve**. It is not assumed that `D₀²|L`. Put `ω=exp(2πi/k)`, `P_A(X)=Σ_{i∈A}X^i` with least nonnegative exponents, and

    N(A)=|∏_{h=1}^{k−1} P_A(ω^h)|^{2/(k−1)}.

At prime k this uses one cyclotomic norm; otherwise keep all the orders, including the imprimitive ones.

**Grid theorem.** Each of the following suffices for a full ES completion at x:

1. `ab≥k`;
2. `ab<k` and `N(A)N(B)> ab(k−ab)/(k−1)`;
3. k prime, `ab<k` and `2|Q|>k−ab+min(a,b)−1`.

**Proof.** Any collision in `A+qB` for `q∈Q` is (29), and both differences are nonzero. Taking their positive lifts gives `d₁t₁/(d₂t₂)=±q`. The left side is positive, `χ(q)=χ(−1)=−1`, so it is **`−q`**. Divide by the actual ratio q and use the four disjoint costs: `d₁/d₂` is one ratio on `D₀`. Thus we have paid `−1` on L. Changing q to `−q` in the projection also works by reversing the two B indices. The `2|Q|` tested slopes are distinct. Neither positivity of the support size alone nor membership in a generated subgroup is being used.

If `ab>k` use pigeonhole. Equality is impossible here: because all differences in each set are units, its size is at most the smallest prime divisor of k. For prime k neither a nor b is 1, and for composite k that prime squared is strictly less than k since `k≡3 (4)` is not a square.

If `ab<k` and there is no collision, let C be the complement of `A+qB`. At every nonidentity k-th root one has `P_A(ω^h)P_B(ω^{qh})=−P_C(ω^h)`. Multiplication by q permutes the nonzero indices, so `N(A)N(B)=N(C)`. Parseval and AM–GM give

    N(C) ≤ (k|C|−|C|²)/(k−1)=ab(k−ab)/(k−1).

This proves 2. In particular the norm can be used without knowing which negative slope in the reserve will be used.

For 3 use the Rédei direction argument, included here to make the price exact. Exchange A,B if necessary to have `a≤b` (invert the nonzero tested slopes). In `𝔽_k[X,Y]` divide `X^k−X` by `R=∏_{i∈A,j∈B}(X−i−Yj)` in X, and let F be R times the quotient. It is monic of degree k in X and total degree at most k by long division. At each injective slope Y one has `F=X^k−X`. But `F(X,0)` has each element of A as a root of multiplicity at least b. Its derivative in X is not zero, since a monic degree k polynomial of derivative zero over `𝔽_k` has only one distinct root. The derivative has degree at least `a(b−1)`. Hence some coefficient of `X^l` in F with `a(b−1)+1≤l<k` is a nonzero polynomial in Y of degree at most `k−ab+a−1`. It must vanish at every injective slope. This proves 3. ∎

**Arithmetic check, including the common reserve.** At `p=679415689`, `k=67`, `D₀=19·83·37·71=4142779`, `x=41D₀`, take `D₁=D₂=1`, `D₃=p`, `Q={p mod k}`. Its single element is negative; all four prime letters of `D₀` are positive. Take

    A=B={0,1,2,3,4,34,35,36}.

The positive lifts required for either difference set are `1,4,33,35,36,37,64,65`, all among the 16 actual divisor classes of `D₀`. Even `2·16<33` in the group of squares, so there is no half-group pigeonhole there. Here `ab=64<67` and test 3 does not apply. The integer norm product before the fractional power is `67840874791`; its square times `66^33` exceeds `(64·3)^33`. Thus 2 applies. Direct replay after the test uses `1,5893p` opposite. The same norm inference works for every `p≡1 (840)` with `p≡−67 (4D₀)` and `χ(p)=−1`, infinitely many primes by CRT and Dirichlet. This is a programmed example, not a new unconditional prime range and not a claim that the full signed ratio set at the window fails to cover. One exact Python engine (trial division, fraction-free integer determinant of the circulant with first column the indicator of A, divide absolute value by a for the trivial eigenvalue, then check one cleared solution):

```
(ulimit -v 450000; timeout 12 uv run --offline --no-project python -B scripts/z112_gain2_grid.py)
```

**Supply pressure.** All three tests need `k=p^{o(1)}` along any unbounded sequence of successful primes. Indeed put `m=max(a,b)`. By fixing one vertex we have `m≤1+2τ(L²)` and `|Q|≤τ(L²)` (each ratio on L is a divisor of `L²` divided by L). This suffices for 1,3. For 2 let h be uniform on `1,…,k−1` and `V=|P_A(ω^h)|²`. If `a²≤k/8`, then

    𝔼 V=a(k−a)/(k−1)≤a,     𝔼 V² ≥ (k(2a²−a)−a⁴)/(k−1).

The second inequality counts even just the diagonal and transposed additive pairs. Thus `Var(V)≥3a²/8`. For a positive variable bounded by `a²`, `log 𝔼 V−𝔼 log V≥Var(V)/(2a² 𝔼 V)` by `z−1−log z≥(z−1)²/(2 max(1,z))`. A zero value makes test 2 impossible. So `N(A)≤a exp(−3/(16a))`, and `N(B)≤b`. Test 2 forces `ab/k≫1/a`. Otherwise `a²>k/8` already suffices for `k≪m³`. Apply the ordinary divisor bound with `L≤p²`. This pressure tests the **actual** price of using the grid, not a size bound on the solution set. Short integer differences with just one opaque cofactor also risk the transparent-cover barrier `FRONTIER.md` §3 B4; the theorem allows arbitrary large prime factors of the stated packets.

**Screens.** F1: without proper factors of a square input the negative ratio is unavailable in the coprime two-layer test (§1). F2: the orientation argument is abstract; the placement `k=4x−p` is not invariant under replacing 4 by 8. F3/F4: no claim about the composite or restricted zeros; both sides of the actual price use L, not a restricted (★) line. The proof does not get the packet hypotheses from sign supply alone.

## 15. Testing a sparse direction beyond the size barrier

The norm bound loses the specific value of q in taking the product over embeddings. To try to spend that information, keep the same hypotheses on A,B and the packets, take **one** negative q from Q and any unit s mod k. Lift `s A` and `s q B` to sets of ordinary integers, one lift per element, with uniform variances `V₁,V₂`. Then

    V₁+V₂ < ((ab)²−1)/12                                          (30)

suffices for a paid pair. In fact if the projection is injective, the `ab` ordinary sums are distinct; a uniform variable on m distinct integers has variance at least `(m²−1)/12` by summing squared pair differences in sorted order. The variance of the sum of the two independent uniform lifts is `V₁+V₂`.

This test has **no** `k=p^{o(1)}` restriction. To check the actual price, for any large integer J put `m=2^J`, `D=lcm(1,…,m)`. Choose a prime `k>4D²`, `k≡−1 mod 4D`; then every positive integer through m has positive Jacobi sign at k by reciprocity and the supplement at 2. Choose a prime `r≡−m mod k`, and a prime `p≡−k mod 4rD`. Both can be taken polynomial in k, by Linnik (D is smaller than k). Indeed `k−m` is even and greater than 2, so `r>k`; then `p≥4rD−k>k`. The classes are reduced, and `p≡1 (840)` for large J. This gives an actual window `x=(p+k)/4`, `rD|x`, `k≥p^δ` for some absolute `δ>0` and all large J.

Take `D₀=D`, `D₁=D₂=1`, `D₃=r`, `A={0,…,m}`, `B={0,1}`, `q=r mod k`, `s=1`. For the ordinary lifts A and `{0,−m}` the variance sum is `m(m+2)/12+m²/4`, strictly below the threshold with `ab=2(m+1)`. A hit in **the selected subbox** actually needs at least `J+1` prime occurrences: without r all signs are positive; with r to exponent ±1 the remaining ratio or its inverse must be m mod k. It is a ratio of divisors of D, so the equality holds in the rationals by `mD<k`; it needs J twos. This construction deliberately programs `r≡−m`, so there is also a direct proof. It is a price check, not a way to choose the prime input.

**Correction to `59d522029` (same-model reviewer).** The sparse alternative constrains **scaled differences**, not q alone. For any two nonzero differences `ΔA,ΔB` of the original sets, the lifted differences in the test are integers representing `s ΔA` and `s q ΔB` modulo k. Each is `O(ab√(a+b))` by the variance bound, so `q ΔB/ΔA` has that rational height bound modulo k (the denominator is a unit). To deduce it for q itself one can for example require that both original sets contain a difference 1.

Without this extra condition even actual packets can give (30) for q of unbounded rational height with `a=b=2`. Indeed take large prime `k≡3 (4)` and a negative q not represented by any ratio of integers of magnitudes `≤k^{1/3}` (discard `O(k^{2/3})` classes). Use `A={0,1}`, `B={0,q⁻¹}`, `s=1`, so both lift sets can be `{0,1}` and the total variance is `1/2<15/12`. Choose distinct primes `b₀≡−q⁻¹, r≡q (k)`, both larger than k, then a large prime `p≡−k (4b₀r)`, `p≡1 (840)` by CRT and Dirichlet. Now `D₀=D₁=1`, `D₂=b₀`, `D₃=r`, `Q={q}` work, since `−q⁻¹` is positive. This example was supplied by the reviewer.

In the unit-step case a specific trial I tried is `D₀=D|x`, `D₁=D₂=1`, `D₃=x/D`, `q=x/D` negative. To get the additional orientation `t q≡−u mod k` with short **positive** t,u one must have

    t(x/D)+u=h k,       (4Dh−t)(x/D)=p h+u.

In particular `4Dh−t` is positive and divides the specific integer `ph+u`. Taking `h=t=1` and `u|D` is already the (★) test with modulus `4D−1`. This is a cost for this attempt; not a claim that the variance test is equivalent to that special case. Near-axis concentration, not the sign or the raw number of simple primes, is what remains to be supplied for (30).

### 15.1 Actual height pressure on a smooth reserve

There is a second test on this escape from the cardinality threshold. It uses H on the **opposite** side, to control heights needed even to try a concentrated slope. Suppose `m→∞` is below the least nonresidue at p, `p≡1 (8)`. Suppose `x` is divisible by every prime `≤m`. Write `k=4x−p` as in §1; primality of k is not needed. For **any** positive integers a,b with `pa+b≡0 mod k`, one has, conditionally as in (8),

    log(4b(a+(pa+b)/k)) ≥ (1−o(1))√m.                             (31)

In particular at `log(p/k)≤o(√m)` neither a paid nor an unpaid such pair can have both members `≤exp((1/2−ε)√m)` for fixed `ε>0`. This is not a bound for ratios represented with the other sign. These are populated windows: for example at **each** hard prime along which the least nonresidue tends to infinity, take m the smaller of one less than that nonresidue and `⌊(log p)/3⌋`. Even `D=lcm(1,…,m)≤p^{1/3+o(1)}` by PNT, so there is a multiple of D in `(p/3,p/2]`.

Indeed with `h=(pa+b)/k`, `p(a+h)+b=4xh`. Put `W=b(a+h)`; every odd prime `ℓ≤m` not dividing W satisfies `(−W/ℓ)=(p/ℓ)=1`. We record the uniform deduction: any positive integer W with these signs has `log(4W)≥(1−o(1))√m`. For the nonprincipal character of discriminant `−4W` (the Kronecker character modulo `4W`, possibly imprimitive), `4W→∞` by Dirichlet: any fixed such character takes value −1 at some prime. If the asserted lower bound on `log(4W)` failed, on a subsequence one could take a fixed `c>1` such that `Y=c² log²(4W)≤m`. At that cutoff the weighted real prime sum of §5 is `Y+o(Y)`: the primes dividing `4W` cost at most `log(4W) log Y`. This contradicts (8). This proves (31).

**Actual packet version.** Now take the stronger reserve `D=lcm(1,…,m)|x` and `A=B={0,…,m}`, and suppose a negative ratio q on `px/D` gives a collision as in (29), for example by (30). Every integer through m has positive sign at k by §1, so the two differences must have the same ordinary sign and `t q≡−u mod k` with `1≤t,u≤m`. Use a reduced representation of q as the ratio of two divisors of `px/D`; the product of the coprime numerator and denominator divides `px/D`.

* Without a p factor one has `k≤2mx/D`. Thus at `log(p/k)≤o(√m)` this option is impossible by PNT.
* Otherwise invert the ratio and interchange the two differences if necessary, so `q=pR/S` with `RS|x/D`. Put `h=(ptR+uS)/k`. Then `p(tR+h)+uS=4xh`, so `S|tR+h` since `p∤S`. With `w=(tR+h)/S`, the identity `pw+u=4(x/S)h` has right side divisible by D. The sign deduction for W now applies with `W=uw`, and

      w=(tR/S)(1+p/k)+u/k.

  Thus at `log(p/k)≤o(√m)` one must actually have `R/S ≥ exp((1−o(1))√m)` after the indicated orientation. This is stronger than just excluding two small coefficients: S cannot mask the size by making both coefficients large and comparable.

The input to this argument is a particular orbit of smooth denominators, not an assertion that all x are smooth. In particular the programmed example of §15 with `q=r` belongs to the first option, which allows `k≥p^δ` without `k` being near-linear in the stated sense. No inference to arbitrary noninterval grids is made.

## 16. Orientation inventory and remaining gap

A separate cyclotomic version of the miss, for prime k, uses the real units `s_d=(ω^d−ω^{−d})/(ω−ω^{−1})`, for d a nonzero residue. They reduce to d at `1−ω` and `σ_r(s_d)=s_{rd}/s_r` for `r∤k`. Also

    s_d+s_e=(ω^d+ω^e)(1−ω^{−d−e})/(ω−ω^{−1}).

Thus on a miss all these sums for **distinct** d,e in S are units. Indeed any two nontrivial differences from 1 of k-th roots have unit ratio and `1+ω^j` is a unit for `k∤j` by the cyclotomic polynomial at `−1`. At equal indices the sum is `2s_d`, not a unit at 2. Conversely a pair of opposite residues gives zero. This uses all actual factors but taking individual norms of the nonzero sums only returns 1 for every distinct nonopposite pair. That is why the successful *implication* in §14 instead takes a norm of a whole additive grid and uses information on the complement.

The other exploratory routes survive as follows: Kummer inertia orthogonality and its exact collision are §13; the k-th-root cover with twisted marks is §§11–12; the allowed-class tensor comparison and the rational-slope instability are §§7–10. None of the four supplies either the matrix of (5) or one of the paid grids at **every** prescribed hard p. In particular (19) is not a general impossibility theorem for the tensor machinery; (20) shows how the interval displacement hypothesis can matter. No claim is made against other angular, multivariate or prime-dependent comparisons. Ordinary ES remains open here.
