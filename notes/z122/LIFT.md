# z122 LIFT — the rank left by changes of window

## §0

Result: At almost all primes, every first denominator outside a polylogarithmic gap has at most one unordered completion per type; the ones with both types are exactly the overlaps (2), and ≫log²p distinct least denominators exhibit this coincidence. This comes from a rank-at-most-one theorem on **all** bounded-charge relations after the intrinsic long column is removed.

Label: PROVED (§§1–3 elementary incl. the divisor bound and Mertens; §4 relative to Bombieri–Vinogradov, Brun–Titchmarsh, PNT and the same elementary inputs; §6 transfer elementary, sharpness also relative to PNT, Elsholtz–Tao Prop. 1.7 and Dirichlet GRH, Lean-checked as reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2, unrefereed, deduction not formalized).

Scope: Primes 1 mod 4, with exceptions as specified; both types of ordinary ES. Separately, a pointwise sufficient criterion is sharp at two projected directions (§6). No assertion that a large gap is necessary or that the criterion fires at any prescribed prime. No priority claim.

Review: none

Triage: HEADLINE candidate (§§1–4, subject to review and priority check); BARRIER-SCOPED / METHOD-CX for positive circuits.

STATUS delta: Proposed §1D, least denominator: “For some absolute C, outside O(X/log³X) primes p≡1 (4) per dyad, every p/4<x≤3p/4 with k=4x−p>log^C p has at most one unordered completion per type; both occur iff some d|x has 4|d, k|d+1. There are ≫log²p such common least denominators with k>p^.019 (`notes/z122/LIFT.md` §§1–4; BV, BT, PNT, Mertens and divisor estimates).”

## 1. The pivot at which both types actually agree

Take p prime 1 mod 4 and any integer `p/4<x≤3p/4`. Put `k=4x−p`, so `3≤k≤2p`, `(k,px)=1`. By completion at x I mean an unordered pair of positive integers y,z with `1/y+1/z=k/(px)`. No order relative to x is imposed. All solutions have their least denominator in the displayed interval; if `k<p` any completion has x least since `y,z>px/k`.

As in [BUDGET §1](../z121/BUDGET.md), the ratios `a/b≡−1 mod k, ab|px, (a,b)=1`, up to inversion, biject with completions by

    y=px(a+b)/(ka),   z=px(a+b)/(kb).

Indeed `y/z=b/a` and `k yz=px(y+z)` give the reverse implication by cancelling the common factor of y,z. If p does not occur in `ab` this is Type II. Otherwise orient `p|a`; this is Type I (write `a=p a₀`; then `p∤a+b`). Use only the projection on **this same k**

    π : p ↦ 4x,   r ↦ r for primes r|x,                             (1)

in positive rationals. It preserves residues mod k and removes the tautological relation `4x/p`. Always orient to make the projected ratio >1. For Type II the ratio is unchanged. For Type I the projection `4x a₀/b` is an integer divisible by 4, since `a₀b|x`. Thus this orientation agrees with `p|a`. Each type has at most one preimage of any projected ratio, simply by undoing (1).

**Pointwise implication.** The two types give the same projection if and only if that projection is a d as follows:

    d=4m,    d|x,    k|d+1.                                       (2)

Indeed the Type II ratio must be d itself, and the Type I ratio is `p/(x/m)`. Conversely these are both legal. With `x=4mZ` and `kj=4m+1` this is

    p = k j (4Z) − k − 4Z,     k≡j≡3 mod 4.                       (3)

The pairs are `pZj, 4m pZj` (II) and `x(4Zj−1), pm(4Zj−1)` (I). This is an old three-letter word shape (compare [DEDEKIND_ES](../../DEDEKIND_ES.md) §§1,4); I do not claim a new soluble slice. In particular (2) is not the twin-slice criterion in [O146 §3](../../BRAINSTORM/corr_typeI_typeII_joint.md), which keeps **ET slice indices** the same. Here we retain **x** and change the ratio. An example is `p=4201, k=23, x=1056, m=132, j=23, Z=2` (primality by trial division).

For H a fixed positive integer let `Λ_H(x,k)` be the list of positive rationals R with

    |v_r(R)| ≤ H v_r(4x)   at every prime r,    R≡±1 mod k.

Rank always means rational rank of valuation vectors. The projected hits lie in `Λ₂`, and give positive relations by squaring. If `rank Λ₂≤1` then **all** projected hits are positive powers of one primitive rational `U>1` (coprime integer exponents as a vector). Two different such powers reducing to −1 would include a power ≥3, as powers one and two are incompatible mod k. Consequently:

* At rank ≤1, with no projected hit a rational m-th power for `m≥3`, there is at most one completion per type, and both occur exactly in (2). The extra power proviso is part of the pointwise statement.
* Even without excluding powers, any contradiction by [BUDGET §§1,2B](../z121/BUDGET.md) whose positive columns project into `Λ_H` at rank ≤1 cannot require two **independent projected** columns. For the flow version use actual integer cycles: the unpaid labels telescope, and only the net paid word is projected. Include 2 as a formal extra axis if absent from x, and impose the long column `4x/p`. The Legendre bits at a prime pivot k descend through (1). An integer sign lift with this long column is exactly an integer sign lift on the projected axes. Annihilating a single nonzero projected column annihilates all its rational multiples. Thus even allowing all such cycles, lift failure here already occurs on the long column and at most one further column. This is a statement on equations, **not** a claim that rounding or locating the column is automatic. In particular the intrinsic relation does not furnish a freely chargeable second hit. For an original system not imposing the long column, infeasibility implies infeasibility of this augmented system, not conversely.

## 2. Rank across all late windows

**Theorem A.** Given fixed H and B>0, for some `C=C(H,B)` all but `O_{H,B}(X/log^B X)` primes `X<p≤2X`, `p≡1 (4)`, satisfy `rank Λ_H(x,k)≤1` simultaneously at **every** `x` of §1 with `k>(log X)^C`. No primality or squarefreeness of k is needed. This is not a rank bound on the subgroup generated modulo k: it bounds the dimension of the *short relations* over ℚ, even with either sign.

**Proof.** In fact count all offending pairs `(x,k)` with `4x≤6X` and `k>K≥3` odd, coprime to `4x`, dropping primality of `4x−k`. Suppose R,S are independent. Split the occurrences of primes in `4x` into `m=(2H+1)²` bins with labels `(a_i,b_i)∈[−H,H]²∩ℤ²`. Their products `n_i` satisfy

    4x=∏ n_i,   R=∏ n_i^{a_i},   S=∏ n_i^{b_i}.

Indeed each prime's two exponents can independently be split into bounded digits and then paired. Bins can share prime factors. Since `R≠1` and `R≡±1 mod k`, some bin j with `a_j≠0` has `n_j≥(k/2)^δ`, `δ=1/(Hm)`, by comparing numerator plus denominator with k. Eliminate it:

    T=S^{a_j} R^{−b_j}=∏_{i≠j} n_i^{c_i},    c_i=a_j b_i−b_j a_i.

This is not 1 by independence. Write `A=∏ n_i^{max(c_i,0)}`, `D=∏ n_i^{max(−c_i,0)}`. Now `k|A±D`, nonzero and independent of `n_j`. For fixed other bins and k the equation on R allows `O_H(k^{δ/2})` unit classes for `n_j mod k` by cyclicity at odd prime powers and the divisor bound. With `V=6X/∏_{i≠j} n_i` we have `V≥(k/2)^δ` when feasible. Thus the number of choices is

    ≪_H k^{δ/2}(V/k+1) ≪_H V K^{−δ/2}.

The following detail saves a **polylog**, rather than a subpower, cost for selecting composite k. For `M=|A±D|>0` let N be its largest divisor coprime to all the other bins. We claim

    ∑_{n_i≤6X, i≠j} τ(N) / ∏_{i≠j}n_i  ≪_H  (log X)^{O_H(1)},      (4)

omitting `T=1`. Pick a largest bin y among `c_i≠0` and put it in `Y≤y<2Y` dyadic. Then `N≤(2Y)^L`, L an integer depending only on H. For any such N,

    τ(N) ≪_L ∑_{d|N, d≤2Y} τ(d)^{2L+1}.

There are at most L prime occurrences above `2Y`; group the rest successively into products ≤`2Y`, starting a new group when the next occurrence would violate the bound. The product of successive groups exceeds `2Y`, so there are at most `2L+1` groups. Use submultiplicativity and take the largest group divisor count. For fixed remaining bins, `d|N` imposes a unit-power equation in y modulo d, with at most `O_H(1)^{ω(d)+1}` unit roots (at powers of two use the sign and cyclic factors). If any required coefficient is not a unit there are no eligible d of this kind. Hence the harmonic sum over y in the block costs at most

    ≪_H ∑_{d≤2Y} τ(d)^{2L+1} O_H(1)^{ω(d)+1}/d ≪_H log^{O_H(1)}(3Y)

by the Euler product and Mertens. Sum blocks and the remaining harmonic sums to prove (4). Since every possible k divides N, we have counted `≪_H X K^{−δ/2}(log X)^{O_H(1)}` pairs. The theorem follows. ∎

## 3. Powers and the rigidity theorem

**Theorem B.** The uniqueness and overlap conclusion of §1 holds for all the x of Theorem A after increasing `C=C(B)` and excluding `O_B(X/log^B X)` primes in total.

Indeed count even the possible projected hits of the form `(u/v)^l>1`, `l≥3`, `(u,v)=1`. Write `d=uv≥2`. Then `d^l|(4x)²`, so `4x` is a multiple of `∏_r r^{⌈l v_r(d)/2⌉}≥d^{l/2}`. There are at most `τ(d)` pairs u,v; `k|u^l+v^l` gives `O(d^{l/24})` choices for k by the divisor bound and `d^l>K/2` if `k>K`. Summing the resulting `O(X/d^{l/2})` choices for x over these possibilities gives

    ≪ X K^{−1/12} ∑_{d≥2} τ(d) ∑_{l≥3} d^{−3l/8} ≪ X K^{−1/12}.

Apply Theorem A with `H=2`. This proves B even for x not required to be least. ∎

## 4. Both types at many **distinct** common least denominators

**Theorem C.** Outside `O(X/log³ X)` primes of §1 in `(X,2X]`, there are `≫log² X` different x with `X^.02<k≤X^.04` and exactly one completion of each type. These are all least denominators, and both completions arise from the same d in (2).

**Proof.** Use small and prime factors as in the pinned-prime moment method (compare [z79 LOWER_TAIL](../z79/LOWER_TAIL.md) §§9–10). Take

    1≤s≤X^.01,   X^.02<k≤X^.04,   X^{1/8}<ℓ≤X^{1/6} prime,
    (k,16s)=1,   k|4sℓ+1.

A hit is `p≡−k mod 16sℓ`, giving (2) at `m=sℓ`. For each such triple form the two functions of a unit argument P

    N_{s,k,ℓ}=[P≡−k mod 16sℓ],    M_{s,k,ℓ}=[P≡−k mod 16s]/(ℓ−1).

Write N,M for their respective sums. First take P uniform on units of a common period. Conditional on the small coordinates (all `16s`), `E[N]=M` conditionally and the contributions at distinct ℓ are independent. For a fixed ℓ two simultaneous hits would have the same k since `k<ℓ`, then the same s since `s<k` and `4sℓ≡−1 mod k`. Hence the conditional variance of N is ≤M. Unconditionally

    E[(N−M)²] ≤ E M ≪ ∑_{s,k} 1/(φ(16s)φ(k)) ≪ log² X              (5)

by Brun–Titchmarsh and partial summation over ℓ (each s,k pins one reduced class and `k≤X^.04`), and the elementary harmonic totient bound.

**Transfer of (5).** Each term on expanding the square uses one unit class or is empty; its modulus q is an lcm `≤16X^{.02+1/3}`. The sum `b_q` of the absolute scalar weights at q satisfies

    b_q ≪ τ(q)^4 log^4 X · max_{n|q} τ(4n+1)².

In fact choose the two s and any explicitly present ℓ among divisors of q. Each N factor then has at most `τ(4sℓ+1)` choices for k. For M at fixed s, summing over all ℓ with weight `1/(ℓ−1)` and k costs `O(log² X)` by summing even over integers in the indicated progression modulo k. Consequently `∑ b_q²/q ≪ log^{O(1)} X`: use Cauchy to separate the divisor power of q, bound the maximum by summing over `n|q`, and use

    ∑_{q≤X} (1/q) ∑_{n|q} τ(4n+1)^8 ≪ log X ∑_{n≤X} τ(4n+1)^8/n ≪ log^{O(1)} X

by the divisor moments (or Euler products). For the maximum prime-class discrepancy `E_q` in `(X,2X]` from `I/φ(q)`, `I=li(2X)−li(X)`, use `E_q≪ X log X/q` and Bombieri–Vinogradov. Thus `∑ b_q E_q ≪_A X/log^A X` for every A by Cauchy applied to `b_q√E_q,√E_q`. We may average over **all** primes in the interval, without fixing their residue mod 4. This transfers (5) with multiplier I and the stated negligible error.

**The center at actual primes.** In M replace the reciprocal sum over ℓ by `log(4/3)/φ(k)`, writing the resulting function as `M₀`. For odd P prime in the dyad,

    M₀(P) ≥ log(4/3) ∑_s ∑_{k≡−P mod 16s} 1/k ≫ log² X,

since each progression in the indicated k interval has harmonic sum `≫(log X)/s` uniformly. Write `e_k` for the maximum absolute reciprocal-sum replacement error over reduced classes. Then `∑_{k≤X^.04} e_k≪_A (log X)^{−A}` by partial summation of Bombieri–Vinogradov through that level at every endpoint in `[X^{1/8},X^{1/6}]` (`.04<1/16`; changing `1/ℓ` to `1/(ℓ−1)` costs `O(X^{−1/8})` per class). By Brun–Titchmarsh at `16s`,

    ∑_{X<p≤2X} |M(p)−M₀(p)| ≪ (X/log X) ∑_s 1/φ(16s) ∑_k e_k ≪_A X/log^A X.

This and the transferred (5) give `N(p)≫log² X` outside `O(X/log³ X)` primes. For `p≡1 (4)`, each counted k is `3 mod 4`; Theorem B with `B=3` ensures that two counts at one x have identical d. Since `ℓ>X^.01≥s`, `m=sℓ` specifies s,ℓ uniquely. The distinctness and the claim follow. ∎

## 5. Screens and missing step

| Screen | Check |
|---|---|
| F1 odd squares | In (2), `(d/k)=(−1/k)=−1`. For an odd square input 1 mod 4 on a coprime window, every prime of x is Jacobi-positive at k by reciprocity and the supplement. No conclusion on mixed or scaled solutions. |
| F2 8/131, 8/241, C-even | The projection at eight would be `p↦8x`, with `8|d` in place of `4|d` in (2). Neither that extra bit nor C-even is imposed. The supply is asymptotic on primes for four only. |
| F3 composites | The hit-type classification and prime-frequency transfer are not used at composites, in particular 4545. |
| F4 restricted zeros, 3361 | No positivity at an individual prime and no (★) inference: (3) has middle digit 3 mod 4. At 3361 the Type II windows x=841,850 are not divisible by 4. |

**Assessment.** This does not turn almost-all information into pointwise supply (B6). At fixed p even the one-dimensional overlap requires the actual divisibilities (2). Theorem A rules out searching universally for two independent projected relations of bounded charge only at late windows. It says nothing about lifting across different moduli without a common pivot, unbounded cycle loads, earlier windows or the existence of even one hit at any prescribed p. Ordinary ES remains open.

## 6. A pointwise two-type rounding rule — and the first dimension where it fails

Now fix p, **even** x as in §1, and prime k. Put `v_r=v_r(x)`. In [BUDGET §§1,2B](../z121/BUDGET.md) keep the intrinsic long column and allow any number of positive relations

    p a/b ≡ 1 mod k,      ab | x.                                 (6)

These can be arbitrarily long. Equivalently after (1) use integers `A≡1 mod k`, `4|A`, `A/4|x²`; indeed `A=4x a/b`. These positive columns, unlike negative ratio hits, are **not** themselves solutions. A product along a directed cycle can supply A if labels off the paid list telescope exactly and its valuations are as stated. Here and below h lifts the bits `(-1)^{b_r}=(r/k)` at this one k, not digits at the constituent donor offsets.

**Theorem D (elementary).** Suppose every integer h on primes of x with `h_r≡b_r mod 2` fails at least one equation `∑ h_r v_r(A)=0`. If the displayed A have rank at most two then x has a completion. In rank one there is an exact description of when **some** such obstruction is available:

    k | 2u+1,     u | x.                                           (7)

For `x=uv`, (7) pays II at v even and I at u even. The two sides coincide in one projection precisely for u and v both even. In particular (2) is the interior of this test, not the whole test.

*Proof.* Take a rational basis of one or two of the displayed columns, and write A also for the matrix of their valuation vectors. The failure means that the saturated lattice in their span contains a vector with odd bit sum: otherwise extend its basis to an integral basis of the ambient lattice and set the integer lift to zero on it, respecting all bits. Multiply this vector by `(k−1)/2`. Its product is now −1 mod k by Euler's criterion. Write it as `A z` with rational z and take componentwise fractional parts: this preserves integrality of the output and its residue since each column is positive. We may instead negate z first, since `−1` is self-inverse. The two sums of fractional parts add to at most two, so we can arrange the sum λ in `(0,1]`.

The resulting integer-product witness W has `W≡−1 mod k` and

    2λ ≤ v₂(W) ≤ (2v₂+2)λ,       0 ≤ v_r(W) ≤ 2v_r λ    (odd r).

If `v₂(W)≥2`, then `4|W` and `W/4|x²`: writing `W=4x a/b`, `ab|x`, the Type I ratio is `p a/b`. Otherwise `v₂(W)=1`, so `λ≤1/2` and `W|x` since x is even. This gives Type II. This proof works in any dimension if there is such an output of fractional mass at most one; it does not round the long column independently on the two sides.

In rank one we get `λ≤1/2`, hence W even with `W|2x`, giving (7). Conversely take the single positive column `A=(2u)²` in (6). Its equation would force h to annihilate the valuation vector of `2u`, impossible by its odd bit sum. The two outputs follow from `2u|x` if v is even and `4|2u`, `(2u)/4|x²` if u is even. Necessity for the *same* projection follows from §1. ∎

**Application and limit at fixed p.** In particular one may try `x=uv` with `u,v` only known to satisfy the *unsigned* square coincidence `4u²≡1 mod k`; the lift uses the bit of `2u`, not just the fact that the product is 1. But (7) itself is `p=k j(2v)−k−2v` with `k j=2u+1`, and (2) implies the López Type A criterion [B1_LINE](../../B1_LINE.md) §0 (so cannot be forced at 193,2521,66529). For a near miss, given **any** D prime to p put `k=−p mod 4D`, `j=−1/p mod 4D` in `(0,4D)`, `c=(kj−1)/(4D)` and `t=(p+k)/(4D)`. In the range of §1 this gives two linked cells `x=Dt`, `(pj+1)/4=D(tj−c)`. The unprojected Type I test at x can use `4Dc≡−1` **exactly when** `c|Dt²`; the same projection is available to Type II exactly when `4c|t`. Thus along this common-factor descent it is not necessary to reduce c to 1, but replacing the first condition by `c<k,j` would lose the entire cost (it holds identically). Compare [BINOMIAL](../z106/BINOMIAL.md) §§1–2 for the small-c tests. The partner map `D↦(pj+1)/(4D)` on `1≤D<p` is the involution `D↦(4D)^{-1} mod p` in least representatives and preserves the Legendre sign. Hence merely alternating the two complete partners does not produce a continuing descent.

### 6.1. Three genuinely independent directions can fail at once

**Sharpness (relative inputs in §0).** There exist arbitrarily large hard primes `p≡1 mod 840` with a forced prime pivot `k≡7 mod 8`, `k→∞`, at which the full `px` box misses although **three** columns (6) obstruct an integer lift. The columns can also be supplied by three exact cycles of ordinary changes of denominator at this common reduction. This is not a counterexample to [BUDGET §2B](../z121/BUDGET.md), which checks a separate sparsity condition before rounding.

Use the following rows of the valuation matrix with three columns (the `e_i` are standard basis vectors in dimension three). Apart from 2 the rows denote distinct planted prime factors. The last column of this table specifies their residues mod k by rational numbers; take distinct ordinary primes `B₁₂,B₂₃,C₁₂,C₁₃,C₂₃,E` in `[k^.01,2k^.01]` by PNT. Use the indices of unordered pairs in the displayed ranges.

| row | entries | label |
|---|---|---|
| 2 | `(2,2,2)` | 2 |
| `a_i`, `1≤i≤3` | `2e_i` | `ε_i/(2E ∏_{ij∋i} C_{ij} ∏_{ij∋i} B_{ij})`, `ε=(−1,1,1)` |
| `b_{ij}`, `ij=12,23` | `e_i+e_j` | `B_{ij}²` |
| `c_{ij}`, `ij=12,13,23` | `2(e_i+e_j)` | `C_{ij}` |
| d | `(2,2,2)` | E |

Each product is 1 already on rational labels. The half-sum of the columns is integral, of product −1 by the single negative sign. Thus their equations admit no h. Each column has dyadic entry 2 and odd-prime entries in `[0,2]`, so these are positive projected relations of exactly the form (6) as soon as the nine odd primes divide x. The `a_i` rows ensure rank three.

Take k any sufficiently large prime `7 mod 8`. Realize the labels by distinct primes in `(k³,k⁴]` by the GRH prime number theorem in progressions and write R for their product. Set `P=k^400`, and take primes in `(P,2P]` with

    p≡1 mod 840,   p≡−1 mod 11,   p≡8R−k mod 16R,    (p/k)=−1.

The common factor 8 is compatible, all classes are reduced, and for each allowed digit at k the modulus is `O(k³⁷)`. GRH gives `≫P/(R log P)` primes after summing over the digits (per-class error `O(√P log² P)`). They are soluble elsewhere by `11|p+1`. Write `x=2RT` with T odd. No assumption of primality, squarefreeness or disjointness of T is needed.

**No payment.** Split any hypothetical hit into prime occurrences from `2R` and T, orienting the p digit to 0 or 1. At digit 0 the projected product has exponents on the table in `[−1,1]` and a tail factor `a/b`, `ab|T`. At digit 1 substitution (1) gives exponents in `[0,2]` on odd rows, dyadic exponent in `[2,4]`, and tail `a b²`, `ab|T` (split a divisor of `T²` by parity of each exponent).

First suppose `a,b≤k^.005`. The labeled product can be −1 mod k only if −1 over ℚ: after clearing denominators both sides have size at most `k^{.435+o(1)}` (21 occurrences of the six ordinary primes across the rational labels, counted with absolute exponent, at most doubled, and tail `≤k^.015`). Write the three exponents on `a_i` as `2z_i`. Unique factorization forces exponents `z_i+z_j` on `b_{ij}`, `2(z_i+z_j)` on `c_{ij}`, `2∑ z_i` on d. Since `2z₁` is odd for the negative sign, the two b rows force all `2z_i` odd. At digit 0 two have the same sign, violating a c row; at digit 1 all equal 1, violating d. This proves nonpayment even though the integral half-sum is negative.

For `max(a,b)>k^.005`, use the tail estimate of [SYNTHETIC §16](../z120/SYNTHETIC.md). Put `N=P/R` so `T≤N`. For a given exponent choice and smaller variable there are at most two possible unit classes for the larger mod k. Summing `N/(ab)` for multiples of `ab` therefore costs

    ≪ N log(2N) ( k^{−.005} + log(2N)/k )

by progression spacing. Even summed over all constantly many table choices this is `o(P/(R log P))`. As T determines p, some prime survives. ∎

**Realization by changes of denominator.** Write a column product as the ordinary integer `M≡1 mod k`, `M≤4 k^72`. Use a directed cycle with successive paid letters the prime occurrences of M, followed by `l=⌈log M/log(3/2)⌉` neutral edges. Start with vertex target size `k⁶` and residue 1. Multiply both by each paid letter, then on neutral edges multiply size by `M^{−1/l}` while keeping residue 1. This closes both data. Choose actual distinct auxiliary primes in the indicated classes within 1% of the target sizes, reusing the start at closure, avoiding all primes of x. The GRH prime theorem suffices uniformly from size `k⁶` up, even over `O(log k)` edges. For an edge `U→V` of paid letter r (possibly 1), `Ur≡V mod k` and `1/2<Ur/V<2`. There are `≫p/k^86` positive integers s with `Y=sUr, Z=sV` both in `(p/4,3p/4]` and `Y≡Z≡x mod k`: intersect the two intervals and take the required residue mod k. Indeed `Ur,V≤k^84` for large k. By Elsholtz–Tao Prop. 1.7 at most `p^{3/5+o(1)}` successful denominators occur at p, so we can even require each of these donors to miss. The ratios telescope around the cycle to M. These cycles give authentic positive relations at k, **not** compatible lifts at the different values of `4Y−p`. They are programmed obstructions, not supplies of a three-cycle at an arbitrary prime.

**Screens for D.** Its projected odd bit cannot occur on a unit row at an odd square with p treated as one block. The price `2λ` and the classification at dyadic exponent 2 use four; eight instead charges three, so the intermediate exponent 2 need not be affordable in either type. D is neither a composite nor a restricted-line positivity claim. No averaging in p enters D itself, and at an individual near-square it requires the same actual relations. A pointwise construction would have to select a pivot with an odd winding in the small fractional-mass range, **not** merely three funded positive cycles obstructing every lift.
