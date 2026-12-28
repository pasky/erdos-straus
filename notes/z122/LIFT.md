# z122 LIFT — the rank left by changes of window

## §0

Result: At one even-x prime pivot two independent positive directions suffice to round a failed lift, three can fail at constructed primes (rel. GRH, PNT and ET); all forced pivots at some hard primes have projected rank at most one on bounded-length relations. §§1–4 independently derive cases of Liu I §9: at almost all primes 1 mod 4, every `p/4<x≤3p/4` (least or not) with `k=4x−p>(log p)^C`, C effective but huge, has at most one unordered completion per type, with both exactly at (2) (Theorems A–B); ≫log²p distinct least denominators exhibit this coincidence (Theorem C, ineffective).

Label: PROVED (§§1–3 elementary incl. the divisor bound and Mertens; §4 relative to Bombieri–Vinogradov, Brun–Titchmarsh, PNT and the same elementary inputs; §6 Theorem D elementary, sharpness also relative to PNT, Elsholtz–Tao Prop. 1.7 and Dirichlet GRH; §7 relative to Mertens, Brun–Titchmarsh, the upper-bound sieve, PNT in progressions and Dirichlet GRH. GRH Lean-checked as reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2, unrefereed, deductions not formalized).

R2 result: Every two-direction obstruction reduces on the full §6 list to depth at most four (sharp); a common odd valuation allows three directions. For **any** dyadic denominator `4n≥8`, two selected cycles of divisors of earlier, fully missing windows can first obstruct **on that pair** at denominator `4n`, giving exactly n completions per type at a later pivot.

R2 label: PROVED (§8 and §9 algebra elementary, §8 example direct finite check by trial division and exhaustive divisor enumeration below; §10 relative to PNT, Lean-checked Dirichlet GRH (unrefereed, [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2) and its standard prime-sum bounds, plus the elementary tail argument given there).

R2 review: cross-model [Opus §§8–11](../../data/z122/xreview/REVIEW_LIFT_OPUSC.md), `1520dd11b` on `6a366d505..e47925dba`, ACCEPT-WITH-FIXES, items 1–6 applied. R2 §0 and §§8–11 only, earlier sections as interfaces. Checked deductions in §§8–10 line by line, independent F census at `p<9000`, full replay of the sharpness example and G exponent models for `n=2,4,8,16`. No concrete G instance, audit of GRH inputs or priority search; §11 F2 and F4 read only.

Scope: Primes 1 mod 4, with exceptions as specified; both types of ordinary ES. §§1,3,4 anticipated by Liu I as detailed below. Separately, a pointwise sufficient criterion is sharp at two projected directions (§6); for arbitrarily large hard primes, all forced windows have rank at most one on the projected bounded-length relations (§7). R2 §§9–10 vary p; the donor graph is selected, not the set of all earlier pivots. No assertion that the criterion fires at any prescribed prime. No priority claim.

Review: cross-model [Opus §§0–5](../../data/z122/xreview/REVIEW_LIFT_OPUS.md), `34d7caef1`, and [Opus second audit and priority](../../data/z122/xreview/REVIEW_LIFT_OPUSP.md), `2b0e22f5d`, both on `b457328c1`, ACCEPT-WITH-FIXES on mathematics. R1–5 and F1–7 incorporated with priority review superseding the initial triage. Theorems A–C line by line, independent finite §1 checks (including the 4201 example), not the amplified flow lemma, new 13397 illustration, or Liu's proofs. [Opus §§6–7](../../data/z122/xreview/REVIEW_LIFT_OPUSB.md), `d2f7d64e4`, ACCEPT-WITH-FIXES on §6 pin `0be2ef082`, §7 pin `527dbfd62` through `43984d2b8`, F1–7 applied. Hand check of the displayed arguments (analytic inputs not independently audited), exhaustive small-scale D replay, table and selected other checks, no large instance or priority audit of §§6–7.

Triage: BARRIER-SCOPED / METHOD-CX for positive circuits, including the method lemma A and R2 method lemmas. NULL / rediscovery for (2)–(3), B and the main content of C.

STATUS delta: none

**Prior work (identified by the priority reviewer after the initial pins).** Lijia Liu, [*Heights and the Distribution of Successful Denominators in the Erdős–Straus Equation*](https://doi.org/10.5281/zenodo.25677126), v1, 2026-12-27, unrefereed (Liu I), Theorem 9.1 bullets 1 and 3, §§9.1–3,9.5 explicitly anticipate the coincidence, classification and abundance. In Liu's notation `(t,d,h,k)=(k,m,j,Z)` here. Liu (9.3) is exactly the projected pair list, (9.1),(9.4),(9.5) give our (2),(3) and both triples, and (9.6) gives a prescribed-prime divisor criterion. Theorem A extends the §9.3 grouping and elimination idea from pairs of actual completions to **all** bounded-charge rational monomials with either sign, at much worse quantitative cost; on completions Liu's (9.7) already controls total nondiagonal pairs with multiplicity by `≪X log⁹(2X) S^{−1/10}` on `S<t≤2S`. Theorem B rederives part of the first bullet. Liu also gives a mean constant on short logarithmic windows and a density-one lower bound in polynomial bands below every `p^ε`. Our §4 uses the same pinned-prime Bernoulli construction as Liu §9.5 in one concrete band, transferring the second moment directly to primes by BV (`O(X/log³X)` exceptions versus `O_δ(X/log²X)` in the interval transfer there); no claim of novelty even for the rate. Both are below the separate `f_I,f_II≫log³p` almost-all lower bounds ([STATUS](../../STATUS.md) §1A, also Liu I §8); the statistic is coincidence at one x. The §6 transfer uses Liu's two projected **target boxes** but asks about saturation of positive, not negative, relations.

Also see Liu [*Local Certificates, Prime Powers, and Norm Obstructions for the Erdős–Straus Equation*](https://doi.org/10.5281/zenodo.25677214) (Liu II, unrefereed). Theorem 9.2 bullet 3, §9.3 row C uses the same `16a,ℓ` certificate for common offsets on polynomial sequences at a different scale (for the stated rough inputs, `≫L²` common offsets when `L≤c(log H)^{1/3}`, with `O_F(H exp(−c′L²))` exceptional indices and its stated progression hypotheses). Liu II §8.1 and Thm 8.1 give the **opposite regime** to B: on its sparse sample of order `X/log^{3/2} X` (fixed `840|M`, primes `1 mod M` in `(X/2,X]` with no `3 mod 4` prime dividing `p+1`), both types have growing multiplicity simultaneously at every admissible offset through `log^κ X` for sufficiently small κ, with a power-of-log saving relative to that sample. This requires a growing cutoff for a result with B's arbitrary log saving. Liu I §9.6 also exhibits exceptional primes at polynomial offsets. These comparisons are to the manuscripts as stated, not audits or dependencies of the proofs here. The campaign had already cited Liu I in [z119 SWEEP](../z119/SWEEP.md) and adapted §9.3 in [z120 LIULIFT §12.1, Thm H](../z120/LIULIFT.md).

## 1. The pivot at which both types actually agree

Take p prime 1 mod 4 and any integer `p/4<x≤3p/4`. Put `k=4x−p`, so `3≤k≤2p`, `(k,px)=1`. By completion at x I mean an unordered pair of positive integers y,z with `1/y+1/z=k/(px)`. No order relative to x is imposed. All solutions have their least denominator in the displayed interval; if `k<p` any completion has x least since `y,z>px/k`.

Use Elsholtz–Tao (J. Aust. Math. Soc. 94 (2013), §2) for the Type I/II convention. As in [BUDGET §1](../z121/BUDGET.md) and Liu I §9.1, the ratios `a/b≡−1 mod k, ab|px, (a,b)=1`, up to inversion, biject with completions by

    y=px(a+b)/(ka),   z=px(a+b)/(kb).

Indeed `y/z=b/a` and `k yz=px(y+z)` give the reverse implication by cancelling the common factor of y,z. If p does not occur in `ab` this is Type II. Otherwise orient `p|a`; this is Type I (write `a=p a₀`; then `p∤a+b`). Use only the projection on **this same k**

    π : p ↦ 4x,   r ↦ r for primes r|x,                             (1)

in positive rationals. It preserves residues mod k and removes the tautological relation `4x/p`. Always orient to make the projected ratio >1. For Type II the ratio is unchanged. For Type I the projection `4x a₀/b` is an integer divisible by 4, since `a₀b|x`. Thus this orientation agrees with `p|a`. Each type has at most one preimage of any projected ratio, simply by undoing (1).

**Pointwise implication (Liu I (9.1),(9.3)–(9.5)).** The two types give the same projection if and only if that projection is a d as follows:

    d=4m,    d|x,    k|d+1.                                       (2)

Indeed the Type II ratio must be d itself, and the Type I ratio is `p/(x/m)`. Conversely these are both legal. With `x=4mZ` and `kj=4m+1` this is

    p = k j (4Z) − k − 4Z,     k≡j≡3 mod 4.                       (3)

The pairs are `pZj, 4m pZj` (II) and `x(4Zj−1), pm(4Zj−1)` (I). This is the `4|c` subfamily of the Type I `a=1` shape `p=cef−c−f`, `ef≡1 mod 4`, with `(c,e,f)=(4Z,j,k)`: [Elsholtz–Tao Remark 2.5](../../sources/elsholtz-tao-1107.1010.pdf), crediting Bello-Hernández–Benito–Fernández [5] (arXiv:1010.2035); compare [DEDEKIND_ES](../../DEDEKIND_ES.md) §§1,4. In particular (2) is not the twin-slice criterion in [O146 §3](../../BRAINSTORM/corr_typeI_typeII_joint.md), which keeps **ET slice indices** the same. Here we retain **x** and change the ratio. An example is `p=4201, k=23, x=1056, m=132, j=23, Z=2` (primality by trial division). This illustrates (2), **not** late-window uniqueness. There are three completions per type: enumerating the coprime ratios above from `x=2⁵·3·11` gives `12/11,22,528` in II and `p/8,3p,32p/3` in I.

For H a fixed positive integer let `Λ_H(x,k)` be the list of positive rationals R with

    |v_r(R)| ≤ H v_r(4x)   at every prime r,    R≡±1 mod k.

Rank always means rational rank of valuation vectors. The projected hits lie in `Λ₂`, and give positive relations by squaring. If `rank Λ₂≤1` then **all** projected hits are positive powers of one primitive rational `U>1` (coprime integer exponents as a vector). Two different such powers reducing to −1 would include a power ≥3, as powers one and two are incompatible mod k. Consequently:

At rank ≤1, with no projected hit a rational m-th power for `m≥3`, there is at most one completion per type, and both occur exactly in (2). The extra power proviso matters. For example `p=13397, x=58², k=59` (primes by trial division), `Λ₂` has rank one: `29≡−1/2` and the powers of 2 at exponents 1 to 12 are `2,4,8,16,32,5,10,20,40,21,42,25` mod 59, so `2^a 29^b≡±1`, `|a|≤8, |b|≤4`, forces `a=b`. Yet Type II projects to 58, and the Type I ratio `p·29/2` projects to `58³`. Neither common image (2) nor any other d in (2) exists: only 58 among the positive powers dividing x reduces to −1, and 4 does not divide 58.

**Flow lemma.** Let k be prime. Use positive kernel columns on primes of `2px`, including the long column `4x/p`. For [BUDGET §2B](../z121/BUDGET.md) use the net paid columns of an integral cycle basis: the unpaid labels telescope at the common k; integer vertex potentials exist exactly when every cycle sum is zero, by integration on a spanning forest. Assume the projected columns have rank ≤1 and lie in `Λ_H` (for example it suffices for membership to have `|C_p|≤H/2` and `|C_r|≤(H/2)v_r(4x)` for other rows). If the equations on integer lifts of the Legendre bits fail jointly, they already fail on the long column and at most one additional column.

*Proof.* The long equation gives `h_p=∑_{r|4x} v_r(4x) h_r`, with the prescribed parity since `p≡4x mod k`. Hence lifts satisfying it correspond exactly to arbitrary integer lifts on the projected axes (including 2 if absent from x), and substitution gives precisely the projected column equations. At rank zero all hold automatically; at rank one any lift annihilating one nonzero projection annihilates all its rational multiples. ∎

This is a statement on equations, **not** a claim that rounding or locating the column is automatic. For an original system not imposing the long column, infeasibility implies infeasibility of this augmented system, not conversely.

## 2. Rank across all late windows

**Theorem A (method extension of Liu I §9.3 (9.7), [LIULIFT Thm H](../z120/LIULIFT.md) §12.1).** Given fixed H and B>0, for some effective (astronomically large) `C=C(H,B)` all but `O_{H,B}(X/log^B X)` primes `X<p≤2X`, `p≡1 (4)`, satisfy `rank Λ_H(x,k)≤1` simultaneously at **every** `x` of §1 with `k>(log X)^C`. No primality or squarefreeness of k is needed. This is not a rank bound on the subgroup generated modulo k: it bounds the dimension of the *short relations* over ℚ, even with either sign.

**Proof.** In fact count all offending pairs `(x,k)` with `4x≤6X` and `k>K≥3` odd, coprime to `4x`, dropping primality of `4x−k`. Suppose R,S are independent. Split the occurrences of primes in `4x` into `m=(2H+1)²` bins with labels `(a_i,b_i)∈[−H,H]²∩ℤ²`. Their products `n_i` satisfy

    4x=∏ n_i,   R=∏ n_i^{a_i},   S=∏ n_i^{b_i}.

Indeed each prime's two exponents can independently be split into bounded digits and then paired. Bins can share prime factors. Since `R≠1` and `R≡±1 mod k`, some bin j with `a_j≠0` has `n_j≥(k/2)^δ`, `δ=1/(Hm)`, by comparing numerator plus denominator with k. Eliminate it:

    T=S^{a_j} R^{−b_j}=∏_{i≠j} n_i^{c_i},    c_i=a_j b_i−b_j a_i.

This is not 1 by independence. Write `A=∏ n_i^{max(c_i,0)}`, `D=∏ n_i^{max(−c_i,0)}`. Now `k|A±D`, nonzero and independent of `n_j`. For fixed other bins and k the equation on R allows `O_H(k^{δ/2})` unit classes for `n_j mod k` by cyclicity at odd prime powers and the divisor bound. With `V=6X/∏_{i≠j} n_i` we have `V≥(k/2)^δ` when feasible. Thus the number of choices is

    ≪_H k^{δ/2}(V/k+1) ≪_H V K^{−δ/2}.

The following detail saves a **polylog**, rather than a subpower, cost for selecting composite k. Compare the logarithmic divisor-moment estimate following [LIULIFT](../z120/LIULIFT.md) (25), which also allows partial matches, not covered here. For `M=|A±D|>0` let N be its largest divisor coprime to all bins except j, **including** the bin y about to be varied. For each sign choice there are at most `τ(N)` possible k (sum the two bounds for the two signs). We claim

    ∑_{n_i≤6X, i≠j} τ(N) / ∏_{i≠j}n_i  ≪_H  (log X)^{O_H(1)},      (4)

omitting `T=1`. Pick a largest bin y among `c_i≠0` and put it in `Y≤y<2Y` dyadic. Then `N≤(2Y)^L`, L an integer depending only on H. For any such N,

    τ(N) ≪_L ∑_{d|N, d≤2Y} τ(d)^{2L+1}.

There are at most L prime occurrences above `2Y`; group the rest successively into products ≤`2Y`, starting a new group when the next occurrence would violate the bound. The product of successive groups exceeds `2Y`, so there are at most `2L+1` groups. Use submultiplicativity and take the largest group divisor count. For fixed remaining bins, `d|N` imposes a unit-power equation in y modulo d, with at most `O_H(1)^{ω(d)+1}` unit roots (at powers of two use the sign and cyclic factors). If any required coefficient is not a unit there are no eligible d of this kind. Hence the harmonic sum over y in the block costs at most

    ≪_H ∑_{d≤2Y} τ(d)^{2L+1} O_H(1)^{ω(d)+1}/d ≪_H log^{O_H(1)}(3Y)

by the Euler product and Mertens. Sum blocks and the remaining harmonic sums to prove (4). Since every possible k divides N, we have counted `≪_H X K^{−δ/2}(log X)^{O_H(1)}` pairs. The theorem follows. ∎

## 3. Powers and the rigidity theorem

**Theorem B (Liu I Thm 9.1, bullet 1; compare §9.6).** The uniqueness and overlap conclusion of §1 holds for all the x of Theorem A after increasing `C=C(B)` and excluding `O_B(X/log^B X)` primes in total.

Indeed count even the possible projected hits of the form `(u/v)^l>1`, `l≥3`, `(u,v)=1`. Write `d=uv≥2`. Then `d^l|(4x)²`, so `4x` is a multiple of `∏_r r^{⌈l v_r(d)/2⌉}≥d^{l/2}`. There are at most `τ(d)` pairs u,v; `k|u^l+v^l` gives `O(d^{l/24})` choices for k by the divisor bound and `d^l>K/2` if `k>K`. Summing the resulting `O(X/d^{l/2})` choices for x over these possibilities gives

    ≪ X K^{−1/12} ∑_{d≥2} τ(d) ∑_{l≥3} d^{−3l/8} ≪ X K^{−1/12}.

Apply Theorem A with `H=2`. This proves B even for x not required to be least. ∎

## 4. Both types at many **distinct** common least denominators

**Theorem C (Liu I Thm 9.1, bullet 3 and §9.5; also Liu II Thm 9.2, row C; see §0 for differing scopes).** Outside `O(X/log³ X)` primes of §1 in `(X,2X]`, there are `≫log² X` different x with `X^.02<k≤X^.04` and exactly one completion of each type. These are all least denominators, and both completions arise from the same d in (2). Ineffective via BV, and numerically vacuous below an astronomical scale (even `X^.04≥3` needs `X≥3²⁵`, and the invocation of Theorem B needs a vastly larger scale).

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

Now fix a prime `p≡1 mod 4` and **even** x as in §1, and assume `k=4x−p` is prime (so `k≡3 mod 4`). Put `v_r=v_r(x)`. In [BUDGET §§1,2B](../z121/BUDGET.md) keep the intrinsic long column and allow any number of positive relations

    p a/b ≡ 1 mod k,      ab | x.                                 (6)

These can be arbitrarily long. Equivalently after (1) use integers `A≡1 mod k`, `4|A`, `A/4|x²`; indeed `A=4x a/b`. These positive columns, unlike negative ratio hits, are **not** themselves solutions. A product along a directed cycle can supply A if labels off the paid list telescope exactly and its valuations are as stated. Here and below h lifts the bits `(-1)^{b_r}=(r/k)` at this one k, not digits at the constituent donor offsets.

**Theorem D (elementary).** Suppose some subfamily of the displayed A has rank at most two and every integer h on primes of x with `h_r≡b_r mod 2` fails at least one equation `∑ h_r v_r(A)=0` in that subfamily. Then x has a completion. In rank one there is an exact description of when **some** such obstruction is available:

    k | 2u+1,     u | x.                                           (7)

For `x=uv`, (7) pays II at v even and I at u even. The two sides coincide in one projection precisely for u and v both even. In particular Liu I (9.1), our (2), is the interior of this test, not the whole test.

*Proof.* Take a rational basis of one or two columns of the obstructing subfamily, and write A also for the matrix of their valuation vectors. The failure means that the saturated lattice in their span contains a vector with odd bit sum: otherwise extend its basis to an integral basis of the ambient lattice and set the integer lift to zero on it, respecting all bits. Multiply this vector by `(k−1)/2`. Its product is now −1 mod k by Euler's criterion. Write it as `A z` with rational z and take componentwise fractional parts: this preserves integrality of the output and its residue since each column is positive. We may instead negate z first, since `−1` is self-inverse. The two sums of fractional parts add to at most two, so we can arrange the sum λ in `(0,1]`.

The resulting integer-product witness W has `W≡−1 mod k` and

    2λ ≤ v₂(W) ≤ (2v₂+2)λ,       0 ≤ v_r(W) ≤ 2v_r λ    (odd r).

If `v₂(W)≥2`, then `4|W` and `W/4|x²`: writing `W=4x a/b`, `ab|x`, the Type I ratio is `p a/b`. Otherwise `v₂(W)=1`, so `λ≤1/2` and `W|x` since x is even. This gives Type II. This proof works in any dimension if there is such an output of fractional mass at most one; it does not round the long column independently on the two sides.

In rank one we get `λ≤1/2`, hence W even with `W|2x`, giving (7). Conversely take the single positive column `A=(2u)²` in (6). Its equation would force h to annihilate the valuation vector of `2u`, impossible by its odd bit sum since `(−1/k)=−1`. The two outputs follow from `2u|x` if v is even and `4|2u`, `(2u)/4|x²` if u is even. Necessity for the *same* projection follows from §1. ∎

**Application and limit at fixed p.** In particular one may try `x=uv` with `u,v` only known to satisfy the *unsigned* square coincidence `4u²≡1 mod k`; the lift uses the bit of `2u`, not just the fact that the product is 1. But (7) itself is `p=k j(2v)−k−2v` with `k j=2u+1`, classical at both parities: ET Remark 2.5 / Bello-Hernández–Benito–Fernández with `(c,e,f)=(2v,j,k)` for even u; López Type A [B1_LINE](../../B1_LINE.md) §0 for even v. Thus (2), **not** unrestricted (7), cannot occur at the Type A exceptions 193,2521,66529. Indeed (7) fires at all three: `(x,k,u)=(50,7,10),(652,87,652),(16646,55,82)` respectively; only the first of these pivots is prime, but (7)'s direct decoding works also for composite k.

For a near miss, given **any** D prime to p put `k=−p mod 4D`, `j=−1/p mod 4D` in `(0,4D)`, `c=(kj−1)/(4D)` and `t=(p+k)/(4D)`. In the range of §1 this gives two linked cells `x=Dt`, `(pj+1)/4=D(tj−c)`. The unprojected Type I test at x can use `4Dc≡−1` **exactly when** `c|Dt²`; the same projection is available to Type II exactly when `4c|t`. Thus along this common-factor descent it is not necessary to reduce c to 1, but replacing the first condition by `c<k,j` would lose the entire cost (it holds identically). Compare [BINOMIAL](../z106/BINOMIAL.md) §§1–2 for the small-c tests. The partner map `D↦(pj+1)/(4D)` on `1≤D<p` is the involution `D↦(4D)^{-1} mod p` in least representatives and preserves the Legendre sign. Hence merely alternating the two complete partners does not produce a continuing descent.

### 6.1. Three genuinely independent directions can fail at once

**Sharpness (relative inputs in §0).** There exist arbitrarily large primes in the Mordell-hard class `p≡1 mod 840` (ES-soluble via offset 11) with a forced prime pivot `k≡7 mod 8`, `k→∞`, at which the full `px` box misses although **three** columns (6) obstruct an integer lift. The columns can also be supplied by three exact cycles of ordinary changes of denominator at this common reduction. This is not a counterexample to [BUDGET §2B](../z121/BUDGET.md), which checks a separate sparsity condition before rounding.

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

The common factor 8 is compatible, all classes are reduced, and for each allowed digit at k the modulus is `O(k³⁷)`. GRH gives `≫P/(R log P)` primes after summing over the digits (per-class error `O(√P log² P)`). They are soluble elsewhere by `11|p+1`. The sign `(p/k)=−1` makes k forced and ensures `k∤x`. Write `x=2RT` with T odd. No primality or squarefreeness of T is needed. For the sparsity check below we can and do remove `(T,R)>1`, costing `O(P/(R k³))` even over integers T.

**No payment.** Split any hypothetical hit into prime occurrences from `2R` and T, orienting the p digit to 0 or 1. At digit 0 the projected product has exponents on the table in `[−1,1]` and a tail factor `a/b`, `ab|T`. At digit 1 substitution (1) gives exponents in `[0,2]` on odd rows, dyadic exponent in `[2,4]`, and tail `a b²`, `ab|T` (split a divisor of `T²` by parity of each exponent).

First suppose `a,b≤k^.005`. The labeled product can be −1 mod k only if −1 over ℚ: after clearing denominators both sides have size at most `k^{.435+o(1)}` (21 occurrences of the six ordinary primes across the rational labels, counted with absolute exponent, at most doubled, and tail `≤k^.015`). Write the three exponents on `a_i` as `2z_i`. Unique factorization forces exponents `z_i+z_j` on `b_{ij}`, `2(z_i+z_j)` on `c_{ij}`, `2∑ z_i` on d. Since `2z₁` is odd for the negative sign, the two b rows force all `2z_i` odd. At digit 0 two have the same sign, violating a c row; at digit 1 all equal 1, violating d. This proves nonpayment even though the integral half-sum is negative.

For `max(a,b)>k^.005`, use the tail estimate of [SYNTHETIC §16](../z120/SYNTHETIC.md). Put `N=P/R` so `T≤N`. For a given exponent choice and smaller variable there are at most two possible unit classes for the larger mod k. Summing `N/(ab)` for multiples of `ab` therefore costs

    ≪ N log(2N) ( k^{−.005} + log(2N)/k )

by progression spacing. Even summed over all constantly many table choices this is `o(P/(R log P))`. As T determines p, some prime survives. ∎

**Realization by changes of denominator.** Write a column product as the ordinary integer `M≡1 mod k`, `M≤4 k^72`. Use a directed cycle with successive paid letters the prime occurrences of M, followed by `l=⌈log M/log(3/2)⌉` neutral edges. Start with vertex target size `k⁶` and residue 1. Multiply both by each paid letter, then on neutral edges multiply size by `M^{−1/l}` while keeping residue 1. This closes both data. Choose actual distinct auxiliary primes in the indicated classes within 1% of the target sizes, reusing the start at closure, avoiding all primes of x. The GRH prime theorem suffices uniformly from size `k⁶` up, even over `O(log k)` edges. For an edge `U→V` of paid letter r (possibly 1), `Ur≡V mod k` and `1/2<Ur/V<2`. There are `≫p/k^86` positive integers s with `Y=sUr, Z=sV` both in `(p/4,3p/4]` and `Y≡Z≡x mod k`: intersect the two intervals and take the required residue mod k. Indeed `Ur,V≤k^84` for large k. By Elsholtz–Tao Prop. 1.7 at most `p^{3/5+o(1)}` successful denominators occur at p, so we can even require each of these donors to miss. The ratios telescope around the cycle to M. The union of the three vertex-disjoint cycles has cycle rank 3 but five rows of occurrence count at least `v_r+2=3` (2 and d have six occurrences each, the three c rows four each); [BUDGET §2B](../z121/BUDGET.md) (5) fails. These cycles give authentic positive relations at k, **not** compatible lifts at the different values of `4Y−p`. They are programmed obstructions, not supplies of a three-cycle at an arbitrary prime.

**Screens for D.** At a coprime window with odd square input in place of p, every prime of x is Jacobi-positive at k by §5, so the zero h solves the projected equations. At numerator eight one would have `p↦8x`, with `3λ≤v₂(W)` and a Type I output requiring `v₂(W)≥3`. For `v₂(W)=2`, the resulting `λ≤2/3` no longer ensures the Type II odd-prime bounds `v_r(W)≤v_r(x)`; x need not even contain two twos. Thus D does not imply anything at `8/131,8/241`. D is neither a composite nor a restricted-line positivity claim. No averaging in p enters D itself, and at an individual near-square it requires the same actual relations. A pointwise construction using this argument would have to select a pivot with an odd bit in the small fractional-mass range, **not** merely three funded positive cycles obstructing every lift.

## 7. Can a genuinely multidirectional short circuit be forced by taking an earlier pivot?

**Theorem E (relative inputs in §0).** Fix a length bound L≥2. There are arbitrarily large primes `p≡1 mod 840` with the following simultaneous properties:

* At **every forced pivot** of §1 (`(p/k)=−1`, Jacobi), project all rational words on primes of `px` of ℓ¹ length ≤L and residue ±1, including repeated letters **without** checking their budgets. Their rank after (1) is at most one. This includes composite k as a rank statement.
* There are `≫log log p` different forced prime pivots k with x even and a prime `r|x` of residue −1. Thus this happens at primes where the rank-one direction actually pays many times over different pivots, not through exclusion of all forced hits.

This limits using genuinely different short projected relations as the source of §6's fractional output. It does **not** bar long cycle products even with a single letter per edge, or searches on unforced pivots. The distinction between a bounded-length word and one with bounded charge per occurrence is important here.

**Proof.** Set `T=(log X)^{1/4}`, `W=840 ∏_{7<r≤T} r` with prime factors r. Restrict the input prime `X<p≤2X` to `1 mod 840` and arbitrary nonzero square digits at the other primes of W. Write ρ for the proportion of allowed units mod W, `ρ=exp(−O(T/log T))`. By GRH for primes in progressions there are `∼ρ X/log X` such primes. No `k≤T` is forced. For `k>exp(T)` use the pair bound in §2 with `H=2L`: every projected word lies in this digit box, and the bound there is `o(ρ X/log X)`. We show that even in `T<k≤exp(T)` two independent projections are negligible on this population. Prescribing **only squares**, not the particular residue 1 at the entire prefix, allows the upper bounds below to charge divisibility at a small prime r essentially `1/r`.

Work in a dyad `Q<k≤2Q`, `Q≥T`, shortening the top block if needed. Put `J=log log X`; constants may depend on L. The two words use distinct odd primes `r_i|x` besides p (at most `2L` in their union) and possibly 2. For each of the boundedly many exponent patterns their equations have the form

    2^a p^b ∏ r_i^{e_i} ≡ ±1 mod k,                                (8)

and a second such equation. Write `g=∏r_i`, `x=g h`. Count with weight normalized by `ρ X/log X`.

**Costs when `h≥X^.1`.** Keep p as a variable. For fixed k and prime letters the mass is at most `J^{O(1)}/g`, with an additional factor `Q^{−1+o(1)}` if p is pinned to one unit class mod k. Indeed apply Brun–Titchmarsh to `p≡−k mod 4g`, the W restrictions and the possible extra class, at combined modulus `≤X^{.9+o(1)}`. Each distinct odd letter costs `O(1/r_i)` even at W (at most twofold loss for the square restriction beyond 7); `g` is coprime to k. The extra class costs `O(2^{ω(k)}/φ(k))` even at primes dividing W, by CRT. The actual words before projection are multiplicatively independent because their projections are.

**Costs when `h<X^.1`.** Some prime letter t is `≥X^{.4/L}` by size. Take it out of g, put `u=h g/t`, substitute `p=4ut−k` and in (8) use `p→4ut`, exactly (1). The two new monomials in h and the prime letters are independent as rational numbers for any assignment being counted. Fix h and all letters except t. The normalized mass, counting t prime with p prime, is at most

    J^{O(1)} · 2^{ω((h,W))}/(h log X) · ∏_{r_i≠t} 1/r_i,           (9)

again with an extra `Q^{−1+o(1)}` if t is pinned mod k. Here `(h,W)` denotes gcd. To see this take t in the interval of length `X/(4u)` given by p. Of residue classes modulo W the fraction allowed by the restrictions on `4ut−k` is `≪ρ 2^{ω((u,W))}`: at primes above 7 of W not dividing u count by the invertible affine map, and elsewhere allow every class (absorbing 840 into the constant). Pinning t mod k changes the density upper bound by at most `O(2^{ω(k)}/φ(k))` as a multiplicative factor, by doing the same count off the primes of k. Also `2^{ω((u,W))}≪_L 2^{ω((h,W))}`. In each progression, of step `≤W k=X^{o(1)}`, sieve t and `4ut−k` simultaneously for primality. The progression length Y is `≥X^{.3/L}` for large X. Outside primes dividing `2ukW` there are two distinct forbidden classes. The ordinary dimension-two upper-bound sieve through `Y^{1/20}` costs

    ≪ Y ( (2ukW)/φ(2ukW) )² / log² Y ≪_L Y J² / log² X.

Indeed omit exceptional primes, use Mertens and level `Y^{1/2}` (the interval remainder is `O(2^{ω(d)})` per squarefree d); both required primes exceed the sieving range. This proves (9). The second primality saves the factor `log X` needed to sum over h.

**Summing k.** Use the large-coordinate rank split as in Liu I §9.3, now with the preceding weighted prime restrictions. In either cost rule call a variable large if `>4Q²`, including p or t when present; 2 is a constant. Every variable has total weight at most `J^{O(1)}` after unrestricted summation. A prescribed reduced class modulo k on a large variable costs `J^{O(1)}Q^{−1+o(1)}` except for h, where we use `J^{O(1)}Q^{−1/2}`. For the uneliminated prime letters use Brun–Titchmarsh and partial summation with reciprocal weights. For h use Cauchy with

    ∑_{h≤X} 4^{ω((h,W))}/h ≪ log X (log T)³,

by expanding over squarefree divisors of W, and the single-progression harmonic sum `≪(log X)/Q` above `4Q²`. These are upper bounds after dropping range restrictions other than the stated size cuts; the t or p count is always applied for fixed values of the other variables. Only variables with nonzero exponent in the two equations affect the next rank test.

* At rank two of the exponent matrix restricted to large variables, solve for two of them modulo k. A nonzero bounded determinant pins each to `Q^{o(1)}` possible classes by raising to that determinant. This saves at least `Q^{−3/2+o(1)}` before summing over k.
* At rank one on large variables eliminate all of them by a nonzero bounded combination. The remaining small-variable rational is **not 1** by independence, and is ±1 mod k. Its height is `Q^{O_L(1)}`. Thus the small variables specify at most `Q^{o(1)}` possible k by the divisor bound. Recover one active large variable in `Q^{o(1)}` classes, saving at least `Q^{−1/2+o(1)}`.
* At rank zero on large variables, a nonconstant active small variable must be at least `Q^δ` for some `0<δ<1` depending only on L, by the magnitude of a nonidentity relation. Eliminate that variable as in §2, again leaving `Q^{o(1)}` possible k. Recover the variable in `Q^{o(1)}` classes. Its reciprocal sum from `Q^δ` to `4Q²` in each class is `≪Q^{−δ}+(log Q)/Q`, even over integers. If it is h then `2^{ω((h,W))}≤Q^{o(1)}` in this range.

The `o(1)` exponents here are as `Q→∞`, uniformly for `Q≥T`; possible coincidences among prime factors of h and the letters do not invalidate elimination, which only discards assignments with a rational dependence. The dyadic bounds sum to `≪ J^{O(1)} T^{−δ'}` for some `δ'>0`. This is o(1) and proves the first assertion for relative density one in the chosen population; the rank bound holds there at every `k>T`, forced or not.

**Visible exits in that same population.** Take primes `T²<k≤X^.02`, `k≡7 mod 8`, and primes `X^.07<r≤X^.1`, `r≡−1 mod k`. Count pairs with `(p/k)=−1` and `p≡−k mod r`. Under uniform unit digits conditioned on W, the expected count is

    μ = ∑_{k,r} 1/(2(r−1)) ≍ log log X,

since for each k the reciprocal r sum is `∼log(.1/.07)/φ(k)` uniformly by GRH and partial summation; use Mertens in the fixed class for k. Different r,k are independent when both coordinates differ; at the same r different k are incompatible. The total expected number of ordered distinct pairs of hits with repeated k is `O(∑ k^{−2})=o(1)` by conditioning on the k digit. Hence the variance is `≤μ+o(1)`. These first and second moments transfer to actual primes in the population with negligible error: at most `X^.24` ordered tests, each using modulus `≤W X^.24`, at most `W X^.04` reduced classes, and per-class prime error `O(√X log² X)` by GRH. The total is `o(ρ X/log^A X)` for any fixed A. Chebyshev and the repeated-k bound prove the second assertion, since `r|x` and each k pins x. ∎

**Bridge for a different attack (Assessment).** On an even-x prime pivot one can seek *long* positive cycle products with a **higher-depth** obstruction on a pair. The first-depth test `A=4D₁`, `B=4D₂`, `D₁D₂` square, `(√(D₁D₂)/k)=−1` already hides a visible Type II hit: write `D_i=s u_i²` with the same squarefree s. Then `u_i|x` and `(u₁/u₂)²≡1`; the character condition forces `u₁/u₂≡−1` since `4s u₂²≡1`. On a **selected pair** the first odd bit can require arbitrarily high dyadic denominator (§§9–10). This is not a new depth requirement on the full list: §8 Theorem F reduces any rank ≤2 failure there to denominator ≤4, and the `A/B³` eighth-root instance even to denominator 2. These are selection diagnostics, not a supply theorem. The obstruction in §6.1 applies to mere rank-three incompatibility, and Theorems A and E warn against demanding independent projected relations at every p. A viable forcing step would need to exploit the one-direction case (7), exceptionally rich early unforced rows, or another selector; no such step has been established.

## 8. R2: higher saturation is real on a chosen pair but collapses on the full list

Throughout R2 use §6's `p≡1 (4)` prime, even x, `k=4x−p` prime, `p/4<x≤3p/4`. Work at the **one** reduction k. A positive column is an ordinary integer in

    C = { A : 4|A, A|4x², A≡1 mod k }.

A literal positive column has valuation vector α. Its equation is `α·h=0` for an integer lift h of the Legendre bits on the prime factors of x, **after** imposing the intrinsic `4x/p`. Call `m≥1` a witnessing denominator for a list if an integer combination of its valuation vectors divided by m is integral and has odd bit sum. This implies lift failure and conversely some such m exists by saturation. At dyadic m the corresponding positive rational number is necessarily −1 mod k: its m-th power is 1, the 2-part of the group has order two, and its bit sum is odd. The question is whether it can be paid.

**Theorem F (pointwise).** Given a failing lift on any rank ≤2 sublist of C, by iterated bisection one obtains a failing sublist of size ≤2 **in the full C**, with witnessing denominator 2 or 4. Either (7) holds, or x has both a Type I and a Type II completion with **different projections**. In particular (2) is not the only way the two types enter the lift. The bound 4 concerns the enlarged list, not the original pair.

For **three** directions the following suffices: every column of the obstructing sublist has the **same odd valuation** at a fixed prime r. Then one gets a denominator-2 obstruction on the full list and both types with different projections. The Type II ratio omits r entirely, hence

    k ≤ x / r^{v_r(x)} + 1.                                       (10)

For instance, on (6) leaving an entire simple prime r of x out of `a,b` retains the marker `v_r(A)=1`. This gives the extra rounding but constrains the pivot size. There is no assumption of independence of the large-prime residues. Compare [PHASE §§1–3](PHASE.md) for a different proposed selection with private factors; F does not use any of that note's conclusions.

**Proof.** Include as possible intermediate positive labels

    E = C ∪ {2u : u|x, 2u≡1 mod k} ∪ {1}.

All nonidentity labels are even; their odd-prime exponents are in `[0,2v_l(x)]`, the 2-exponent is at most `2v₂(x)+2`. At 2-exponent 1 they divide `2x`. If `U,V∈E` have valuation vectors equal modulo two, their geometric midpoint `W=√(UV)` is integral with residue ±1. The bounds still hold: at 2-exponent 1, either both endpoints have 2-exponent 1, or one endpoint is the label 1 and the other has 2-exponent 2. In both cases `W|2x`. Thus a positive midpoint stays in E. A **negative** midpoint gives Type I when `4|W`; otherwise it gives (7), indeed W is then even and divides `2x`. Also a negative midpoint from the identity gives (7) since then `W²|4x²`.

When both endpoints exceed 1, the additional negative ratio `√(U/V)` pays Type II. Its exponents have magnitude at most `v_l(x)` on odd primes by the bounds, and at most `v₂(x)` since the endpoint 2-exponents differ by an even number of magnitude ≤`2v₂(x)+1`. The residue is negative by dividing W by V. This ratio and its inverse are strictly smaller than W. So if (7) is unavailable we necessarily get different projections and simultaneous completions. A negative midpoint exhibits an obstructing pair with denominator two on E. Each nonidentity E label outside C has its **square** in C; replacing these endpoints and discarding the identity gives the denominator ≤4 assertion.

To obtain the midpoint, start with a basis chosen from the sublist. Every label in E has even bit sum because it has residue +1 mod k. If the columns are independent mod 2, the bits annihilate their saturated span mod 2: in any rational presentation of an integral vector in the span one can clear denominators by an odd full-rank minor. This would give a lift. At rank ≤2 there is therefore an even column (take the midpoint with 1) or two columns of the same parity. If the midpoint is not negative, replace a participating column by the midpoint vector. This preserves rank and rational span, hence lift failure, and halves the absolute value of every nonzero full-rank minor. The process terminates. At rank ≤3 with the fixed odd marker, every binary dependence has even weight, hence one can always use two columns, both in C. Their midpoint retains the same marker and has 2-exponent ≥2, so if positive stays in C. Thus the negative step uses two nonidentity endpoints and gives I and II. The latter ratio `a/b` in lowest terms has `ab|x/r^{v_r(x)}` and `k|a+b`, giving (10). ∎

**Sharpness on the full list.** Take `p=130751638369249≡289 (840)`, `k=3623` forced, `x=2a²b²ct` with `(a,b,c,t)=(3,3617,12619,11)`. Put `U=x/t`, `V=8a⁴c`. Exactly `U²,V` are in C. Here `U≡V≡1`, `2a/b≡−1`, `V/U=(2a/b)²`. Thus `√(UV)≡−1` gives denominator four on C. There is no denominator two: the two columns have parities zero and nonzero (look at c), and the half of the first gives U of positive sign. For the finite checks:

```python
from math import isqrt, prod
from itertools import product
p,k,a,b,c,t=130751638369249,3623,3,3617,12619,11
x=(p+k)//4; U=x//t; V=8*a**4*c
for n in [p,k,a,b,c,t]: assert all(n%d for d in range(2,isqrt(n)+1))
assert p%840==289 and 4*x==p+k and x==2*a*a*b*b*c*t
assert pow(p,(k-1)//2,k)==k-1 and U%k==V%k==1 and (2*a+b)%k==0
D=[prod(r**e for r,e in zip([2,a,b,c,t],w))
   for w in product(range(3),range(5),range(5),range(3),range(3))]
assert sorted(4*d for d in D if (4*d-1)%k==0)==[V,U*U]
```

**The suggested eighth root.** If `A,B∈C` and `A/B³=R⁸` with R nonsquare mod k, then `R≡−1`. On each odd prime occurring once in x, both exponents of A,B vanish: `α−3β=0 mod 8` with `0≤α,β≤2` requires this. In particular the unprojected p-words must each cancel any such private prime. The two bisections `√(AB)=R⁴B²` and `W=(AB)^{1/4}=R²B` are positive. W belongs to C since its 2-exponent could be 1 only if both initial exponents were 2, contrary to `α−3β≡0 mod 8`. Then `√(WB)=RB` is negative. Thus this instance of depth eight on a pair always reduces even to depth two on C.

## 9. R2: a pair of arbitrary dyadic depth made out of earlier misses

**Theorem G (construction with p varying, analytic inputs in §10).** For every power of two `n≥2`, there are arbitrarily large prime inputs `p≡1 (840)` with a forced prime pivot `k≡7 (8)` tending to infinity such that:

* Two columns `A,B∈C` have smallest witnessing denominator **4n** on this pair. At n=2 this is exactly an `A/B³` eighth-root obstruction. At x there are exactly n unordered completions **of each type**, with neither (7) nor (2) available.
* A and B are each products around a cycle using **divisors** of earlier actual windows `X_i=(p+i)/4`, with distinct forced prime offsets `k/2<i<k`. Every displayed earlier window misses its entire `pX_i` box. At a vertex use a paid prime `r|x` and auxiliary prime L, with `rL|X_i`, and on the next vertex with label L′ use the positive edge `rL/L′≡1 mod k`. The L's, distinct and larger than k, are unpaid at x and cancel exactly. No assumption is made on unselected windows.

Using divisors matters: two distinct *whole* earlier `X_i` cannot have ratio 1 mod k since their difference has size less than k. Nor are we using the freedom to rewrite a word using arbitrary residue representatives alone: every auxiliary vertex has a prescribed occurrence on an earlier ordinary failed row. This is not an ES proof at prescribed p: the signs are programmed before p is selected.

### 9.1. The two cycles' net charges

Write `m=n−1`, `s=n+1`. Let a,b,e,f be pairwise coprime odd squarefree products of eight primes each. Put

    R = a^m/(2e b^s),    S = b^m/(2f a^s),
    A = R^{−m} S^{−s} = 2^{2n} a^{4n} e^m f^s,
    B = R^{−s} S^{−m} = 2^{2n} b^{4n} e^s f^m,
    x₀ = 2^{n−1} (ab)^{2n} (ef)^{n/2+1}.

We arrange `R≡S≡−1 mod k`, `x=x₀ T` with `(T,x₀)=1`. Thus A and B lie in C, and `A^m/B^s=R^{4n}`. The witnessing denominator cannot be smaller. Indeed the e and f coordinates of a rational combination with coefficients `i/d,j/d`, written in lowest common terms, force d to divide `s²−m²=4n`. If `d>1` then `i+j` is even (m,s odd). For `d<4n` the sum of exponents on R,S is `−2n(i+j)/d`, an even integer, including when `d=1`. Both exponents are integral by the e,f rows, so there is no odd bit. The two disjoint cycles generate only integer combinations of A and B as integral flows on the **chosen edges**, in valuation notation. No depth lower bound is asserted once arbitrary labels of C are inspected; F gives the contrary conclusion.

### 9.2. Exact intended hits

We arrange in §10 that every projected negative hit has no net contribution from the tail T and is of the form `R^{−i}S^{−j}` for integers i,j. Its exponents on `(2,a,b,e,f)` are

    (h, h−nδ, h+nδ, i, j),          h=i+j odd,    δ=i−j.             (11)

Conversely these exponents always give residue −1. Type II requires `|h|≤n−1`, `|h|+n|δ|≤2n`, so `δ=±1`. Orient by `h>0`, not by size. Every odd `1≤h≤n−1` and either δ works: `|i|,|j|≤n/2`. This gives n ratios up to inversion. For Type I, `2≤h≤2n`, `h≥n|δ|`, so `δ=±1` and the odd h range from `n+1` through `2n−1`. All work since `h+n|δ|<4n` and `0≤i,j≤n`. There are n such projections. None equals a Type II image, as each Type II ratio has both a positive and a negative odd-prime exponent. In particular (7) is unavailable: it would give a negative integer dividing `2x` with `h≤n`, which neither list contains. All denominators x here are least since `k<p`.

## 10. R2: realization at a common pivot, keeping *all* factors

Fix n and take k sufficiently large prime `7 mod 8, 1 mod 105` by PNT in progressions. Throughout, prime counts in reduced classes mod q use the standard GRH error `O(√Y log²(qY))` up to Y; the corresponding nonprincipal prime character sum has the same bound. Set `δ₀=1/(100n²)`, `η=δ₀/4`. Choose two distinct ordinary primes `a₀,b₀` in `[k^{δ₀},2k^{δ₀}]`. Give the four products a,b,e,f the rational residue labels

    a₀,  b₀,  −a₀^m/(2 b₀^s),  −b₀^m/(2 a₀^s)                     (12)

mod k. This makes R,S negative as required. We must allow a hit to use any subset of primes in these products, not just whole products.

### 10.1. Splitting a label into small, reusable primes

For each target λ of (12) choose an ordered octuple of primes in `[Y,2Y]`, `Y=k^{1/3}`, of product λ mod k. We show choices exist with all 32 primes distinct and with the following property. For the two boxes

    II: signed exponents bounded by the valuations of x₀, tail c/d;
    I:  4 times any divisor of x₀², tail c d²,

with `1≤c,d≤k^η` odd, a product equal to −1 mod k has constant exponents within each octuple.

Indeed, writing N for the number of primes in the interval, there are `∼N⁸/(k−1)` choices per target by character orthogonality: the error is bounded by the eighth power of `O(√Y log² k)` from GRH, smaller than the main term. Under uniform choice the chance of any additional specified monomial congruence with **nonconstant** exponent list `w₁,…,w₈` of size `O_n(1)` is `≪_n k^{−1/6+o(1)}`. To see it apply orthogonality to both equations. For the character pair χ,ψ each position uses `χ ψ^{w_j}`. If two unequal exponents give principal characters there are `O_n(1)` possible pairs, contributing `O_n(N⁸/(k−1)²)`. If only one exponent value gives a principal character there are `O(k)` pairs and at least one nonprincipal factor, giving `O(N⁷√Y log² k/k)`; if none, use the preceding eighth-power error. Divide by the single-target count.

Choose the four octuples independently. Conditioning on the others, this estimate excludes repeats within or between octuples (test a ratio or a single coordinate). It also excludes every nonconstant match in the two boxes, by a union bound over `O_n(k^{2η})` trials. Fix such a choice. On constant exponents substitute (12). Clearing denominators now turns any small-tail match into equality with −1 **over ℚ**: the two sides have size at most `k^{12n² δ₀+3η+o(1)}` by counting `≤8n+4n(n+2)≤12n²` occurrences of `a₀,b₀`. Comparison at these primes and 2, all coprime to the odd tail, forces (11) and the tail value 1; take i,j to be the e,f exponents. The negative sign forces h odd. This explains the two lists of §9.2 without assuming any private factor is absent.

### 10.2. Genuine earlier pivots

Use one vertex per prime occurrence in A and B in any cyclic order on each of two disjoint cycles. This is `50n` vertices per cycle, counting twos. For a vertex with paid prime r choose a distinct prime i in `(k/2,k)` of the form

    i=k−4r z,    (z,abef)=1,    i≡1 mod 105,

where z is odd except when `r=2, n=2`, in which case z is even. Since `i≡k≡1 mod 105`, we have `105|z`; this is compatible with `(z,abef)=1` because the packet primes exceed 7. The class modulo `8r·105` before the odd coprimality exclusions is reduced, and the GRH lower count is `≫k/(r log k)` even at `r≍k^{1/3}`. Excluding multiples of any of the 32 primes from z costs `O(k/(rY)+1)` choices, negligible. Each i is `3 mod 4`. With x as prescribed and `X_i=x−rz`, these choices give `(X_i,x₀)=r` and `v_r(X_i)=1`: for odd r the valuation in x is ≥2; for r=2 use the chosen parity of z. All odd packet primes other than r and, for odd r, the prime 2 are excluded.

Choose the auxiliary prime L at each vertex from `(k⁵,k⁶]` as follows. Its class mod k starts at 1 on each cycle and advances by the paid prime r at each step. This closes since A,B are positive relations. Modulo the vertex's own prime i choose a unit class **avoiding** every small-tail hit in the two boxes of §10.1 with `x₀` replaced by `rL`, k as modulus replaced by i, and `c,d≤k^η`. With nonzero L exponent there are only `O(k^{2η})` forbidden classes (at most two roots per equation). With zero L exponent no class is forbidden by magnitude: `4r² k^{3η}=o(k)`, and in the ratio case both numerator and denominator are small. GRH in the joint progression mod `ki` supplies distinct L's. These are primes larger than every offset here.

### 10.3. Choosing p, and protecting every tail

Take `P=k^{10000n}`. Require `P<p≤2P` prime and

    p≡1 mod 840,     p≡4x₀−k mod 4x₀ rad(x₀),     p≡−i mod L at every vertex.

This specifies one reduced class modulo the lcm M, `M≤k^{650n}` for large k (`a,b,e,f≤k³`). The common 8 is compatible and the other parts are coprime. Impose in addition `(p/k)=−1` and `(p/i)=−1` at every earlier pivot, all prime to M and distinct. The combined modulus is at most `k^{760n}`. The GRH error is negligible even in each class separately, giving `≫_n P/(M log P)` primes. We have `x=x₀ T` with `T≡1 mod rad(x₀)`, and `X_i=r L T_i`. In particular `L∤x` since `0<k−i<L` and no other vertex's L divides `X_i`.

For either `κ=k,G=x₀` or `κ=i,G=rL`, the tail `H=(p+κ)/(4G)` lies in one **reduced** class mod `Q=M/(4G)` with `(Q,κ)=1`. Indeed the valuations just established handle 2 and the packet primes, `p+κ≡2` at 3,5,7 and the other vertex primes are excluded by distinct offsets. At an earlier pivot the vertex's own L has been divided out of M. For upper bounds drop the Legendre prescriptions, so no digit at κ itself is frozen.

It remains to exclude hits using larger factors of H. Any projected hit uses the displayed box on G and a tail factor `c/d` or `c d²` with `cd|H`, by allocating prime occurrences as in §6.1. Put `N=P/G`. Count `H≤N` in its progression with `max(c,d)>k^η`. For fixed G-box digits and the smaller of c,d, the larger is in at most two unit classes mod κ. Writing `H=c d w`, the total cost per digit choice is

    ≪ (N/Q) [ log(2N) k^{−η} + log²(2N)/k ].                      (12a)

In fact if w is largest it is pinned mod Q, and `N/(cd)≥N^{1/3}` for feasible c,d with w largest. Counting `≪N/(Qcd)` choices and summing reciprocals of the larger of c,d by spacing gives (12a). If c or d is largest, fix the other two factors: the largest is pinned mod Q and has at most two classes mod κ. The same size bound absorbs the floor since `Qκ≪N^{1/3}`. Sum reciprocals of the other two factors. This proves (12a), an AP version of the tail step in §6.1. Here `N/Q=4P/M`. Summing the boundedly many choices and all `100n+1` rows costs `o_n(P/(M log P))`.

Thus some p survives. On the earlier rows no hit is left, on the target row exactly (11) remains, and `rL|X_i` literally, proving G. No omitted cofactor or imaginary transfer of a primality assumption is used. ∎

## 11. R2 screens and remaining gap

| Screen | Check |
|---|---|
| F1 odd squares | In a coprime window of a square input the bits on x vanish by §5; F's hypothesis and G's forced pivots are impossible. |
| F2 numerator eight | The extended list E and the dyadic boundary at exponent one use `p↦4x` and the two-step cost in §6. Exponent two at numerator eight is not automatically payable. No assertion at `8/131,8/241` or C-even zeros. |
| F3 composites | The full-pivot type split and G's prime selection concern primes, not the composite zero lists. |
| F4 restricted zeros | F imposes no claim of success on any subline at a given p. G prescribes distinct projections, not the diagonal (2) or (★). |

**Gap (Assessment).** The direction count is not a way to evade the tied divisor event. For example, on any proposed family of earlier cycles with an untouched simple marker in the p-words, (10) can already exclude a rank-three extraction when that marker is too large. For the eighth-root mechanism even both projected inputs must omit all simple odd axes. G shows exact transfers with genuine private factors and unbounded depth on a selected graph, but imposes a modulus containing `4x₀` and all the private vertex primes **before choosing p**. There is no reverse implication from many missing earlier rows at one p to either their required label intersections or the product equations at k. A remaining test would use actual earlier factors not just as witnesses of the label classes but to choose k so that their shared powers divide `(p+k)/4`; this last step is not supplied. No conditional or unconditional proof of ordinary ES is claimed.
