# FAN — early exits from an opposite-diagonal chain

## §0

Result: At relative density one in each hard prime class, **no site on any full simultaneous CRT schedule of z121 PIVOT §7** pays by a fan (7), even with arbitrary re-splittings, a growing number of extra steps and both product cuts of §2 (one is Type I).

Label: PROVED (elementary divisor moments, Chebyshev and Mertens; fixed-AP PNT for the density reading). Nonvacuity of the scheduled sources relative to [PIVOT §7](../z121/PIVOT.md), with the dependencies and two sign options there.

Scope: All starts and all adaptive choices within that particular construction; **not** arbitrary paths obeying its reset, or a deadline for all descents. No conclusion that ES fails, no proof at a prescribed prime.

Review: none

Triage: BARRIER-SCOPED

STATUS delta: none

|Screen|Check|
|---|---|
|F1 odd squares|The signed source is unavailable. The II cut below requires a negative modulus by [Z57_BFII §2](../../Z57_BFII.md); no unconditional positivity is inferred from a sign.|
|F2 numerator 8|The II multiplier in §2 need not be even. No universe of successes is claimed for either numerator at 131 or 241.|
|F3 composite zeros|The count discards primality only for upper bounds. It gives no implication at 4545.|
|F4 restricted zeros|Neither the ★ line, a López line, nor a prime diagonal is required. No claim of success on control primes, including 3361.|

**Screening.** The count over inputs below is used only to *disprove* universal success within the specified architecture. The loss is on the population of inputs reachable by **any** choices, not a small fraction of good starts at a prescribed input. The missing lower bound is an actual divisor in a moving class; no appeal to reciprocity beyond parity, BM sufficiency, unbounded shots, power-sized main terms, polynomial menus or signed reflection.

## 1. What a fan can change

Write `q=4st−1, Q=4uv−1, w=qu−pt, r=4vw−q` with positive integral parameters and `w,r>0`. For the reset [PIVOT §7 (7)](../z121/PIVOT.md) put

    x=qu,   a=q/v,   c=uv,   g=4t,   W=4w−a=r/v,   N=aQ=gp+W.

Require `v|q`. Each `δ|a` with `m=δQ≡−1 mod 4g` gives `q'=m, u'=b=a/δ, t'=g, w'=W`. Thus even **the entire next product**, not just the error, is independent of the branch:

    x'=q'u'=N=4x−a,                a|x.                               (1)

In particular after arbitrary re-splitting at fixed product there is no δ-fan left. Over *all* re-splittings, (1) with arbitrary `a|x` is an upper envelope, not necessarily attainable.

A child can pay `r'=1` iff `4W|m+1`. Since `m b=gp+W` implies `(W,g)=1` whenever `m≡−1 mod 4g` and `b` is prime to g (indeed `b|q`), this is exactly

    m≡−1 mod 4gW,     equivalently   b≡−(gp+W) mod 4gW                (2)

for these branches: `b` is coprime to W as well when `p∤q` (assume this for the equivalence with the b-test). The one-level search is the Type II `(W,g)` slice of [Z57_BFII §1](../../Z57_BFII.md), with the extra restriction `b|a`. In particular `g` is a multiple of four. Success at (2) need not be positivity on the ★ line.

## 2. Two exits and the counting statement

Allow **any** `E D=N` and test

    II: E≡−1 mod 4gW;          I: E≡−p mod 4gW.                        (3)

In II take `C=(E+1)/(4gW)`; then `p=4CWD−(W+D)/g`, with denominators `CWD,pgCW,pgCD`. In I put `Z=(p+E)/4`; the denominators are `Z,pDZ/W,DZ/g`. This is [ESCAPE §1 (2)](../z121/ESCAPE.md) on the **reduced** inventory. It includes both original cuts there on `qQ=vN` for `v<p` prime-to-p: each successful E is prime to v by its congruence, so divides N and satisfies (3). The II cut includes all the paying children from §1, even if `p|q`.

**Theorem.** Write `L=log X, y=log L`, `X<p≤2X`. Use any full z121 PIVOT §7 simultaneous schedule before the final choice of signs, at **any site** `i=0,…,J`, including both ends. Retain only `x=q_i u_i` (unchanged by the sign adjustment). Now:

* Allow `0≤k≤⌊(log y)²/20⌋` further maps (1), with **arbitrary** divisor `a|x` at every step. Ignore every geometric, congruence and sign restriction.
* At the resulting x allow **any positive t** with `w=x−pt>0`. Test either `r=1` at any split `x=qu` with `q=4st−1`, or form `W=4w−a, N=4x−a` with **any** `a|x` and `0<W<p` and test both cuts (3) at `g=4t`.

The number of primes passing even one of these tests is `≪X exp(−c y^(3/2))` for some absolute `c>0`. The bound `W<p` in the last test is automatic on actual continuations at `t=4^k t_i`, since initially `w_i≪√p` and each positive error grows by at most four. The statement includes an immediate departure at `i=0` **if the full scheduled divisibilities are present**. It does not impose them on starts outside that supply theorem.

### 2.1. Sparsity in both directions

Here are the exact hypotheses used from PIVOT's proof, even dispensing with the final rounding prescription. Put `H=log p`, `E_j=100·20^j`, `J` the largest even integer with `20^J≤H^(1/4)`. For `0≤j<J` take

    V_j prime in [H^(E_j),2H^(E_j)],     D_j a power of a prime ≤H (1 allowed),
    d_j=V_j D_j,     q_{j+1}=4d_j u_j−D_j,     u_{j+1}=q_j/d_j.        (4)

The `d_j` are pairwise coprime, and `∏d_j=X^o(1)` (uniformly, use `D_j≤H^(E_j/5)` as there). All variables in (4) are integral. Require `q_i,u_i=X^(.5+o(1))` and `x=q_i u_i≤X L²` at the chosen site. These estimates follow there from the bounds in “Signs, sizes and strictness” and `x=pt_i+w_i`; there are no conditions here on the extra `h_j` or on the twist.

At fixed `i` and fixed parameters (4), the integral pairs `q_i,u_i` lie in one product of progressions with modulus product `∏d_j`, or the set is empty. Indeed for `j≥i` use `q_j≡0 mod d_j`. Express `q_j` as an affine function of one of `q_i,u_i` by the steps preceding j starting at i: all intervening denominators and slopes are units modulo the fresh odd `d_j`. For `j<i` use `q_{j+1}≡−D_j mod d_j`, running backwards by `q_l=d_l u_{l+1}, u_l=(q_{l+1}+D_l)/(4d_l)` for `l>j`. The same unit assertion holds. CRT proves the necessary restriction. Both coordinates exceed every modulus here. In dyadic boxes of product `≪X L²` the pair count altogether is thus `≪X L⁴/∏d_j`.

Over the entire input interval the possible V's at j lie in `[L^(E_j),3L^(E_j)]` for large X, since `E_j≪L^(1/4)`. Their reciprocal sum is `≪1/(E_j y)` by Chebyshev; the allowed D's have reciprocal sum `≪1+log y` by Mertens. After applying CRT we may ignore coprimality in summing these weights. Since `J≍y`, summing over **all** choices, including i and J, gives for the set of possible initial products

    |S₀| ≪ X L⁴ (J+1)² ∏_{0≤j<J} O((1+log y)/(E_j y))
         ≪ X exp(−c₀ y²).                                           (5)

Here one may take the maximum over eligible J in the first bound. No primality or congruence of p was used to count these pairs. The backward conditions are needed at the last site and the forward ones at the first.

### 2.2. Growing continuation

All products through the allowed depth are `≤Y=X L³` since (1) costs at most a factor four. Let `S_k` denote the possible products after k maps. Then `|S_{k+1}|≤∑_{x∈S_k}τ(x)`. For positive integers n,

    ∑_{x≤Y}τ(x)^n ≤ ∑_{x≤Y}τ_{2^n}(x) ≤ Y(1+log Y)^(2^n−1).

The first inequality assigns the prime-power exponents of n selected divisors to nested threshold subsets of the n indices (each level of a prime goes to the subset using it); this is an injection into ordered factorizations. The second follows by harmonic summation in all but one factor. With `n=⌊log y⌋`, Hölder shows that `B_k=log(Y/|S_k|)` satisfies

    B_{k+1} ≥ (1−1/n) B_k − (2^n/n) log(1+log Y).

Empty sets may be dropped. By (5), `B₀≫y²`; the total loss term is `O(2^n y)=O(y^1.7)`, whereas `(1−1/n)^k≥y^(−.1)` for all the stated k. Thus `B_k≫y^1.9`.

### 2.3. Paying on a sparse product set

All admissible t are at most `L³`. For fixed t,x, an immediate `r=1` requires `w|(q+1)` for some `q|x`, so costs at most `∑_{q|x}τ(q+1)` choices of p. In (3) we have `x=ac`, `N=a(4c−1)`. Necessarily

    II: W|E+1;              I: W|D+g.

For I use `W|E+p`, `W|ED−gp`, and `(E,W)=1` because `0<W<p` and p is prime. Once a and W are chosen, `p=(4x−a−W)/g` is determined. Thus each cut costs at most

    F_h(x)=∑_{ac=x} ∑_{z|a(4c−1)} τ(z+h),        h=1 or g.

Uniformly for `1≤h≤4L³`,

    ∑_{x≤Y} F_h(x)² ≪ Y L^O(1).                                      (6)

Indeed the number of summands `K(x)` is at most `∑_{ac=x}τ(a)τ(4c−1)`; `∑K(x)^3≪Y L^O(1)` by Hölder inside the sum (`τ(x)²≤τ(a)²τ(c)²` as a moment factor), then dyadic boxes and the fixed divisor moments of §2.2 on `a,c,4c−1`. For the fourth powers of the individual summands, split `z=d f, d|a, f|4c−1` and overcount by all splits. At `c∈[C,2C)`, `f≤8C` is odd and leaves `O(C/f)` choices of c, while `d≤Y/C` costs `O(Y/(Cd))` choices of a. Thus their fourth-power sum is

    ≪ Y log(2Y) ∑_{z≤8Y} τ(z)τ(z+h)^4/z ≪ Y L^O(1)

by dyadic Cauchy and fixed divisor moments (the initial `z≤4L³` may be bounded trivially). Cauchy applied to `F_h(x)²≤K(x)^(3/2)(∑τ(z+h)^4)^(1/2)` gives (6). The immediate count is included in `F₁` by `c=1`. Now apply Cauchy on each `S_k` and sum the logarithmic costs of k and t. This proves the theorem, with room in the exponent. ∎

**Gap.** None of this prevents one from generating outside (5), or from switching to a fresh product unrelated by (1). In particular only the **specific prime bands and small-prime-power corrections** in z121's proof, not the length of the chain alone, gave (5).
