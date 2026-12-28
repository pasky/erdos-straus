# z122 LIFT — the rank left by changes of window

## §0

Result: At almost all primes, every first denominator outside a polylogarithmic gap has at most one unordered completion per type; the ones with both types are exactly the overlaps (2), and ≫log²p distinct least denominators exhibit this coincidence. This comes from a rank-at-most-one theorem on **all** bounded-charge relations after the intrinsic long column is removed.

Label: PROVED (§§1–3 elementary incl. the divisor bound and Mertens; §4 relative to Bombieri–Vinogradov, Brun–Titchmarsh, PNT and the same elementary inputs).

Scope: Primes 1 mod 4, with exceptions as specified; both types of ordinary ES, not a payment at a prescribed prime. No assertion that a large gap is necessary. No priority claim.

Review: none

Triage: HEADLINE candidate (§§1–4, subject to review and priority check); BARRIER-SCOPED for positive circuits.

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
