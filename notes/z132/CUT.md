# CUT — turn repeated large-prime incidences into a much larger opening debt

## §0

Result (§1): At fixed hard p, sufficiently many **distinct large prime divisors at the same b** permit a whole-price drop between unrestricted level minima by a factor exceeding **every fixed power of b**. The first minimum costs at least `exp((log X)^8/4)` and the next is `X<b<2X`, `X=(log p)^1000`. This is a sufficient condition, not a claim that such concentrations occur.

Label: PROVED relative to Dirichlet GRH (external Lean verification reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed; deductions not formalized), the classical GRH prime-character estimate, Mertens, lower fundamental lemma in dimension one, Kneser's addition theorem for finite abelian groups and [z129 CHARGE](../z129/CHARGE.md) §3 at `a0563abc2` (elementary unrestricted lock). No effective onset or priority claim.

Scope: Only a local minimum over both types, all lifts and all credits at **each chosen direct level**, never a minimum over levels. No compactness, iteration from an arbitrary input, reduction of price or ES conclusion. The large-prime condition uses actual divisors; the auxiliary modulus t is chosen **after** those primes and remains far below them.

Review: none.

Triage: NULL (pointwise partial transfer).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No split launch prime t of class 3 mod 4 at an odd unit square.|
|F2 numerator eight|The `4H−1` label, square 4 and corresponding lift are used. No even-factor assertion or prediction at 131,241.|
|F3 composites|Primality in character independence, gcds and locks; no claim at 4545.|
|F4 restricted|Not an integral triple, much less ★, López or II₁. No restricted prediction at 409,2521,3361.|

All sampling, also near squares, holds p fixed. In §1 even complete coverage in an auxiliary group is **not** coverage in the tied payment group at b.

## 1. Selecting the launch prime last

Put `L=log p`, `X=L^1000`, `l=log X`. Take p a sufficiently large prime in `{1,121,169,289,361,529} mod 840`. At each direct `0<k<p`, `k≡3 mod 4`, `x=(p+k)/4`, minimize over positive integers

    T=1 (I) or p (II),     G|x,   u>0,     k|T+4Gu²,
    d=(u,x/G),   debt u/d,   credit Gd,   price Gu.

**Large-multiplicity lemma.** Let `X<b<2X`, `g∈{1,2}` and `1≤P≤X^.1` odd with `P|F=b²+4pg`. Suppose there are at least `⌈l^7⌉` distinct primes q in `(32X/P,64X/P]` with

    q|F,        Pq≡−1 mod 4g.                                        (1)

Then for some prime `t∈(L^80,2L^80]` and some product m of P and an odd subset of these primes, putting `H=(m+1)/4`, there are two Type II minimizers

    k₀=(p+4H²)/t,        G=1,   u=H,          (credit,debt)=(d₀,H/d₀),
    k₁=(p+4H² b²/g)/m,   G=g,   u=(H/g)b,     (credit,debt)=(H,b),     (2)

with `H≤exp(2l^8)`, `d₀≤(t+1)/4`, `H/d₀≥exp(l^8/4)`. Even the **price** H enters the next credit, but the new price is **Hb**, not b. Relative to p both debts remain subpower.

**Proof.** Retain `⌈l^7⌉` primes. Reserve two, `q₁,q₂`. Make `⌈l^5⌉` disjoint blocks of `⌈2l⌉` primes from the others. Also fix a disjoint initial group of the largest odd number of primes not exceeding `l^7/2` in cardinality. Only this cardinality, not the magnitudes within the dyad, matters. Every odd product of these q has the same residue modulo `4g` as one q, since every unit has square one there.

Set `T₀=L^80`. Use primes `T₀<t≤2T₀` satisfying

    t≡3 mod 4,    (−p/t)=1,     (q₁q₂/t)=−1,
    (t−1)/2 free of primes ≤l^5,   t∤P.                              (3)

There are `≫ T₀/(l log l)` such primes. Indeed for any odd squarefree `a≤L` the count with the first three conditions and `a|t−1` is

    (Li(2T₀)−Li(T₀))/(8 φ(a)) + O(√T₀ L²).

Project the residue condition and signs by characters; the three square classes `−1,−p,q₁q₂` remain independent modulo twists at a since its prime factors are odd and smaller than `q₁,q₂,p`. Apply the GRH prime-character bound as in [z131 RANK](../z131/RANK.md) §2 (the log of the modulus is `O(L)`). The summed error is negligible. The odd-prime densities `1/(r−1)` have dimension one and lower product `≫1/log l` by Mertens; the lower fundamental lemma applies since `log L/log(l^5)→∞`. The 2-condition is automatic and deleting prime factors of P costs `O(l)`.

For one block consider the N integer products of **even** subsets, including 1. They are distinct by unique factorization, `N=2^(⌈2l⌉−1)>T₀²`, and their logs are `O(l²)`. For distinct products A,B at most `O(l)` possible t divide `A−B`, by size. Thus over the primes (3) the expected number of ordered collisions modulo t, diagonals included, is

    ≤ N + O(N² l² log l / T₀).

By Cauchy, fewer than `T₀/l^4` distinct residues would cost more than `N² l^4/T₀` collisions. Hence the expected fraction of blocks with fewer residues is `o(1)`. Choose t with at least half the blocks good. This does **not** require a simultaneous upper bound for every block or independence among them.

In the unit group mod t take products of one available residue per good block. The product set has stabilizer J. If its index exceeds 2 it must exceed `l^5` by (3). But then Kneser's theorem gives size at least

    |J| + ∑_{good blocks} (T₀/l^4 − |J|) > t−1,

because `|J|<2T₀/l^5`. Thus J has index at most two. The additional choice of 1 or `q₁ q₂` supplies **every unit** by (3), since the index-two subgroup of the cyclic unit group consists of the squares. Multiply also by P and by every prime in the initial group, all units. The resulting m satisfy (1)'s residue requirement `m≡−1 mod 4g`, divide F, and can be prescribed in **any** unit class mod t. Choose `m≡−1±2√(−p) mod t`, using either unit orientation. Then `t|p+4H²`. We have `g|H` and `l^8/3≤log H≤2l^8` for large p from the number of initial primes, each exceeding `X^.9`.

Both levels in (2) are now integral and `3 mod 4` (at m use `4H≡1`, hence `4g(p+4H² b²/g)≡F`). They are direct since the numerators are `p+p^o(1)` and both t,m are `p^o(1)` and grow. At the first level `t x₀=p(t+1)/4+H²`, so `d₀=(H,x₀)≤(t+1)/4` since `H<p`. At the second `x₁=H V`, `mV=p+(H/g)b²`, hence `(V,b)=1`. This gives the displayed pairs. Both locks follow from CHARGE §3 (2): `R=Gu²`, `x/k`, and both debts are `p^o(1)`, whereas `k=p^{1−o(1)}`, with squarefree displayed coefficients and debts greater than one. ∎

Condition (1) is about distinct q **at one fixed P**, unlike [z131 MICRO](../z131/MICRO.md) §2. For `g=1` and `4|b`, a product divisor `m|F` with `m≡−1 mod b` would already be enough for ES by MICRO §5. The proof varies t, not b. It cannot replace t by that prescribed modulus. In particular removing all but small-index stabilizers used a sieve on `t−1`, not just the sizes of the products.
