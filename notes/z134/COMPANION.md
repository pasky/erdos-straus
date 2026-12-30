# COMPANION — paying from the opposite shift while retaining the whole original shift

## §0

Result: For `V=4t²` we can sometimes pay using `p−V` even when **no divisor** of `p+V` hits either `−1` or `−p mod 4t`. The entire `p+V` survives in the denominator lcm. This occurs on an infinite family with growing t (§5).

Classification (§§2–4): If one retains `(p+V)/m` anywhere across a paid triple, for subpower m and V, these companion tests and the two original classes suffice to detect a payment at the given p, except possibly via Type I at `k≥p^{2/3−o(1)}`. The residual branch occurs at most at `P^{1/2+o(1)}` primes per dyad.

Label: PROVED elementary §§1–3. §4 counting additionally relative to the divisor bound and basic quadratic ideal factorization and units. §5 relative to Siegel–Walfisz, PNT in fixed progressions and Brun–Titchmarsh. Finite illustration EVIDENCE.

Scope: §1's positive test and the reduction in §§2–3 fix p. No claim that a solution must retain any such cofactor. The examples select p last. No improvement to the exceptional set for ES.

Extension (§§6–7): For all even `2≤V≤P^δ` and `m≤P^δ` at once, with an absolute `δ>0` (δ and onset ineffective here), there is an exact detection theorem for retention of `D=(p+V)/m`, with at most `O(P^.51)` exceptional primes `p≡1 (4)` per dyad. For retention of the entire `p+V` over dyadic primes `p≡1 (840)` this gives a limiting finite-set law with a positive probability of **no such V**, even though almost all these primes are soluble. Nothing inferred for larger m or V. Label: PROVED relative to §§1–4, the §5 congruences, PNT in fixed progressions, Brun–Titchmarsh, CRT, quadratic reciprocity, divisor bounds and imaginary quadratic ideal factorization; the almost-all solubility comparison also uses Vaughan's exceptional-set estimate. No new ES exceptional-set estimate.

Review: Independent hostile cross-lab Opus. [A](../../data/z134/xreview/REVIEW_COMPANION_OPUS.md) `0ac7594eb` ACCEPT-WITH-FIXES on §§1–5 at `cfe8ded5f`: proof, prime family and toy, including a counterexample to an intermediate divisibility in §3 and the repair below. [B](../../data/z134/xreview/REVIEW_COMPANION_OPUSB.md) `4029f608d` ACCEPT-WITH-FIXES on §§6–7 at `ed93d6340`, including rechecking the interfaces. [C](../../data/z134/xreview/REVIEW_COMPANION_OPUSC.md) `12998ca0a` ACCEPT on the §3 valuation repair at `27142a2c7`, including replay on A’s counterexample and implications in §6. Remaining wording and scope fixes not separately re-audited. No external validation or priority claim.

Triage: METHOD-CX (releasing the cofactor from the first slot need not release it from the lcm); §7 BARRIER-SCOPED (whole-shift retention).

STATUS delta: none.

## 1. A fixed-prime test

Let p be prime `1 mod 4`. Take `V=4t²` with positive t, `V<p`, `mD=p+V`, all positive integers. The two usual targets are a divisor of `p+V` equal to `−1` or `−p mod 4t`; these are equivalent by complementation. Either pays by [ROUTE](../z133/ROUTE.md) §1: if the `−p` divisor k is below p, then `t|(p+k)/4` and `k|p+4t²`, giving a direct Type II payment. For `V=p^o(1)` and p large, `k<p` is automatic: k cannot be the whole shift since `4t∤2p`, and every proper divisor is at most `(p+V)/2`.

**Companion.** Independently try `V<k<p`, `k≡3 mod 4`, with

    k | p²−V²,     k | m(p−V),     4V(k−V) | (p+k)².               (1)

Thus when `m=1` take k simply from the divisors of `p−V`. Put `x=(p+k)/4`. Factor `V(k−V)/4=F b²` with F squarefree. The last condition is `F b²|x²`, so `F b|x`. Set `a=x/(F b)`. We have `k|p²+4F b²`, and `(k,Fb)=1` since a common prime would divide p yet `k<p`. Multiplying `p a+b` by the unit `4F b` proves `h=(p a+b)/k` integral. This gives

    4/p = 1/(Fab) + 1/(Fbh) + 1/(pFah).                            (2)

The second test of (1) is for retention, not needed for this identity. If `(a,b)=1`, the lcm of (2) is `p x h` and is a multiple of D, as shown below. With an unreduced split the lcm may be smaller than `p x h`. Section 6 shows how to choose F (not necessarily squarefree) and b to ensure retention.

For orientation, here is the full inverse statement. Let m and V be `p^o(1)` (uniformly, say bounded by any fixed subpower function). Suppose an ES payment has D dividing its **denominator lcm**, not necessarily any one slot. Then:

* In Type II there is a divisor `4FV−1` of m for a positive F. In particular the `−1` target is hit.
* In Type I take x the smaller p-free denominator, `k=4x−p`. For any fixed `ε>0`, at sufficiently large p, if `k≤p^{2/3−ε}` then either an original target is hit or (1) holds at **that k**.
* For Type I beyond this cutoff we have the exact conic restriction of §4. In particular, off at most `P^{1/2+o(1)}` primes `P<p≤2P` both tests missing rules out retention, simultaneously over these m and V. This is a count of **primes with a particular kind of solution**, not of primes without solutions.

Compare the single-slot bounds of [CROSS](../z133/CROSS.md) §2 and the same-wave [OPPOSITE](OPPOSITE.md) §§1–2, the two-shift question in [STITCH](STITCH.md), and the broader almost-all tests of [CLASP](CLASP.md). We study just one very large cofactor of this special shift, without a primality or roughness condition on it. The Type II split was also suggested independently by STITCH. No other lane's new proof is an input.

|Screen|Where|
|---|---|
|F1 odd squares|At (1), `−1` must be a square times `F` modulo k by `k|1+4F a²`. That congruence alone is insufficient; the full unit test also uses `F|x` as below.|
|F2 numerator eight|The numerator 4 and factorization `4V(k−V)` are literal; no extra even coefficient is supplied for 8/131 or 8/241.|
|F3 composites|Primality fixes the two types and unit cancellations. No prediction for 4545.|
|F4 restricted|Neither a universal hit nor a restricted-family result at 409, 2521 or 3361.|

More precisely the unit version of (1) cannot work at an odd square p: `F|x` gives `k≡−p mod F`. Every odd prime `r|F` is a unit at p when `(p,k)=1`, so by reciprocity `(r/k)=(−k/r)=(p/r)=1`. If `2|F` then `k≡−p≡7 mod 8`. This contradicts `k|1+4F a²` and `k≡3 mod 4`. The first Jacobi symbol uses `k≡3 mod 4`. The same argument applies arbitrarily close to squares only if all the indicated local signs persist.

## 2. Reduction and Type II

Clearing denominators gives one or two p-multiples. In Type II take x the sole p-free denominator; in Type I take the smaller p-free denominator. In either case `p/4<x<p/2`. For Type II use that the two p-multiples contribute at most `2/p`; for Type I the p-slot `pA` has `p|4A−1`, hence `A≥(3p+1)/4`, and `x≤2p/(4−1/A)<(p+1)/2`. Thus `0<k=4x−p<p`, `k≡3 mod 4`, `(k,px)=1`.

Write `x=F a b`, `(a,b)=1`. As in [LEVEL](../z133/LEVEL.md) §1 the possible splits are

    II: k h=a+b,       x, pFah, pFbh,     a≤b;
    I:  k h=p a+b,     x, pFah, Fbh,      h≥a.                       (3)

Indeed reduce the ratio of the two remaining denominators to coprime legs; their product divides px by `k/(px)=1/y+1/z`. The common multiplier is prime to p in I, and in II is divisible by p with both reduced legs prime to p by the same equation. This yields (3). The pairs among `a,b,h` are coprime by (3), so in either case the lcm is `pxh`. Since D is odd and prime to p, the retention test is

    D | xh    iff    D | (k−V)h.                                    (4)

**Type II.** Write `u=k−V≠0`. Since `h|u|≥D` and `k≥3`, we have `2b≥kh≥D/(1+V)`, so `C=4Fa=p^o(1)`. Also

    mD=C h k−u−C a,       D | C V h−u−C a.

If both k and h grow by fixed powers of p then each is `≪p^{1−δ}` for some δ>0 and the second dividend must vanish. This would give `u=C(Vh−a)` despite u odd. If k is subpower then `D|u(u+C a)` by the first identity and (4), again impossible by oddness. If h is subpower then `D|C h(Vh−a)`, so `a=Vh` and coprimality gives `h=1`. Thus `b=k−V`, `p+V=(4FV−1)b` and `D|b` by (4). This proves the assertion. These cases are exhaustive on taking a subsequence where the log sizes divided by `log p` converge, as also in §3.

## 3. Type I: the integer forcing a second level

Now `h=(p a+b)/k`. Write `u=k−V` again and `M=m V`. We have `k|1+4F a²` by (3). Retention implies the following integers:

    r=(V(a+h)−b)/D > 0,          s=(V a−b)u/D,
    k r=M a+s,                  k | 4F s²+M².                       (5)

Here `a+h=b(4F a²+1)/k` is a positive multiple of b, so `V(a+h)>b`. Since `k h=p a+b`, reducing `u h` modulo D gives `b−V(a+h)`; also `u(Va−b)≡−u k h mod D`. Thus (4) gives both integrality assertions without cancelling k. In fact (4) is equivalent to r integral. Two exact identities will be useful:

    z=4F b s−M u,         a z=u(s−m b),        W= M k−4F b s=M V−z. (6)

They follow by substituting `mD=4F a b−u`.

If `s=0` then `b=V a`, so `a=1`, `b=V` by reduction. Then `k|m` by (5) since `(k,b)=1`. Thus `k|p+V` and `4V|p+k`, an original hit. If `s=m b`, (6) gives `4F b²=V u`. Hence `k|p²−V²` and `4F b(Va+b)=V(p−V+2k)`. Since `(k,4F b V)=1`, (5) gives `k|m(p−V)`. Thus (1) holds. This calculation also proves the retention assertion for the constructed (2): directly

    k(V(a+h)−b)=mD Va+u(Va−b)=mD(Va+b)

using `V u=4F b²` in the last equality. Consequently `r=m(Va+b)/k` is integral by (1).

Exclude both special s values now. First, if `b>Va` then `s<0` for `k>V` and `k≤Ma` by (5); for `k<V` the latter bound also holds. Thus `1≤|s|≪p^{o(1)} k/(Fa)≪p^{o(1)}/F`. By the divisibility in (5), k is subpower, then also Fa is subpower. But

    b(4F a s+m u)=u(s+m V a)=u k r

has nonzero right side of subpower magnitude whereas `b=p^{1−o(1)}`. So `b<Va`.

Now `|s|≪p^{o(1)}k/(F b)` from its definition. A subpower k would force Fb subpower, `a=p^{1−o(1)}` and `z=0` by (6), excluded. We may suppose `k=p^{α+o(1)}` with `0<α≤2/3−ε`. Then `4F s²+M²≥k` by (5), `M²=o(k)` and `|s|≪p^{o(1)}k/(F b)`. Thus `F b²≤k p^o(1)`, and (6) gives

    |z|≤ p^{o(1)} k²/p,          |W|≤p^{o(1)}(1+k²/p)=o(√k).

But `k|W²+4F b² M²` by (5), so `F b²≥k p^{-o(1)}` too. Write `j=(4F s²+M²)/k`; this positive integer is now subpower. The identity

    4F s(Ms−j b)=j W−M³

forces `Ms=j b`, since `F|s|≫√k` (here `F|s|` denotes the product F times the absolute value of s) and the right side is `o(√k)`. Set `A=M²/j`. Then `W=M A`, `s=M b/A`, and

    A(k−A)=4F b²,        (V−A)(V a A−b u)=0.                       (7)

The first identity follows from (6), the second by substituting into `sD=(Va−b)u`. Thus A is a positive integer by the monic quadratic. Since `A=V` would give `s=m b`, necessarily `a=b u/(V A)`.

Set `d=(VA,u)`. Since `(a,b)=1`, `b=V A/d`, `a=u/d`. If a prime divides both A and V it divides k or b: indeed it divides b unless it divides u, in which case it divides k. The latter is impossible by `(k,4F b)=1` and (7). In the former case the prime cannot divide u, so its valuation on the right of `A(k−A)=4F b²` exceeds its valuation on the left. This proves `(V,A)=1`. In particular `A|m²` since `A|M²`. We must **not** infer `d|A`: see [review A](../../data/z134/xreview/REVIEW_COMPANION_OPUS.md) at `p=94321289`, `V=36`, `A=7`, `d=63`. Use its repair. Write `d=d_V d_A`, `d_V=(V,u)`, `d_A=(A,u)`, both odd. Since `k−A=4F V² A/d²` and `(k,A)=1`, we have `d_A²|F A` and `A|d_A²`. In particular

    p+V=u(u−A)/V,        A | p+V,

because `d_A` divides both numerator factors and `(A,V)=1`. At an odd prime dividing `d_V` let e be its valuation in V. The prime divides k, hence neither a nor b; from `a=u/d, b=VA/d` the valuations in u and `d_V` both equal e. We have

    V² A (4F a²+1) = k [u²+A(V−u)],

by (7). Since `k|4F a²+1`, the bracket is divisible by the prime to exponent `2e`, and hence so is `u−V`. Thus `d_V²|u−V`, giving

    p+A=4F V A(u−V)/d² = 4V · (F A/d_A²) · ((u−V)/d_V²).

This proves `4V|p+A`, again an original hit. ∎

## 4. The remaining large levels

Write `C=4F b r`, `H=C V+4F m b²`. From `rD=b(V(4F a²+1)/k−1)` we have the conic

    M(p+k)²−C p k−H k+4F b² M=0.                                   (8)

Always `C≪M p/k` by (5) or the formula for r. Count for `P<p≤2P`, with m,V bounded by any common `P^o(1)`. For any fixed small `ε>0`, in the range `k≥P^{2/3−ε}` there are at most `P^{1/3+ε+o(1)}` choices of `(F,b,r,m,V)` by the divisor bound. Indeed `Fb≤Fbr=C/4≪Mp/k≤P^{1/3+ε+o(1)}`; hence also `4F b²≤P^{2/3+2ε+o(1)}`. Dividing (8) by `M p k` thus gives `C/M≥4−O(P^{−1/3+2ε+o(1)})`, so `C≥4M` by integrality.

If `C=4M`, the parameters are all subpower, `(p−k)²=H k/M−4F b²` and the difference determines k. This costs `P^{1/2+o(1)}`. Otherwise set `E=C−2M`, `Δ=E²−4M²>0`. Then

    (Δ k+2M H)²−Δ(2M p−E k)² = 4M²(H²+4Δ F b²)>0.

This costs `P^o(1)` per parameter set. For square Δ factor the left side. Otherwise in the real quadratic field the principal ideals divide the ideal generated by the nonzero right side, of polynomial norm, so their number is subpower by the ordinary divisor bound with at most two primes per rational prime. Generators of each differ by units with both embeddings of polynomial magnitude and at least inverse polynomial magnitude. There are `O(log P)` choices by the absolute lower bound on the size of a real quadratic unit greater than one (at least the golden ratio). This proves the count. ∎

## 5. A companion hit without either original class

For every large P choose a prime `τ≍(log P)^10` with `t=4τ≡2 (5)`, `t≡1 (7)` by fixed-AP PNT. Set

    q=79,    l=17,    n=q l²=22831,    V=4t²,    k=V+n,    F=q,    b=t l.

Use the following congruences at `P<p≤2P`:

    p≡1 (105),    p≡16−k (32),    p≡4q l t−k (τ²),
    p≡q−V (q²),   p≡l−V (l²),     p≡V (k).

They form one reduced class modulo `Q=105·32·τ² q² l² k`. Indeed `k≡2 (3), 2 (5), 1 (7)` and k is prime to `2τ q l`; also `n≡15 (16)`. Thus `p≡1 (840)`. We have `4q b|p+k` and `a=(p+k)/(4q b)` coprime to b, including exact valuation two of t at 2 in `x=(p+k)/4` and valuation one of l since `l²|n`. Now (1) and (2) apply with `m=1`, and the lcm contains the entire `p+V`.

Write `p+V=q l T`. The construction gives `(T,Q)=1`: check 3, 5 and 7 using `1+V`, and at k use `2V`. Suppose an original class hits. By complementation some `w≤√(p+V)` dividing `p+V` equals `−1` or `n mod τ`. Write `w=e d` with `e|q l`, `d|T`. Since `(T,q l)=1`, `e d` equals neither −1 nor n as integers, so `d≫τ` for large P. Also `(d,Q)=1`. For fixed e, d is in one of two classes modulo τ. By Brun–Titchmarsh imposing `p≡−V (d)` costs `O(P/(φ(Q)φ(d) log P))` primes for each d, since `Qd≤P^{1/2+o(1)}` and any nonreduced condition contributes nothing. Summing `1/φ(d)≪log log(3d)/d` in these classes for `τ≪d≤2√P` costs `O(log P log log P/τ)=o(1)`. Siegel–Walfisz gives `∼P/(φ(Q) log P)` primes before deletion, so the claimed family exists. Its relative density tends to zero; no uniform supply at p follows.

**Finite illustration.** With `τ=23`, `t=92`, `V=33856`, `k=56687`, `p=2975076315407303521` use `a=6019692114117`, `b=1564`, `h=315928580357993995665157583` in (2). Here `p+V=17·79·3547·696107·897191`. Review A also checked the auxiliary congruences, the transfer and both misses. Reproducible by trial division on the five factors, testing their 32 divisor products modulo 368, the integer equations (3) and a primality test on p (author used python-flint via uv, not a prime certificate in this note).

## 6. An exact retention test over all small even shifts

Here **drop the square assumption**: V is any positive even integer. Still `mD=p+V`. Use these two tests:

* **Local on m:** there is `d|m` with `4V|d+1` or `4V|d+p`.
* **Companion:** `4|V` and (1), with `V<k<p`, `k≡3 mod 4`.

For some absolute `0<δ<.001`, outside `O(P^.51)` primes `P<p≤2P`, `p≡1 (4)`, the following equivalence holds **simultaneously** for all `m,V≤P^δ` as above:

    D divides the denominator lcm of some ES solution  iff  at least one test holds.     (9)

This is asymptotic only, with no numerical δ or onset supplied. Both tests can miss a retention at finite parameters, e.g. `p=7253,V=10,m=1,k=91` ([review B](../../data/z134/xreview/REVIEW_COMPANION_OPUSB.md) §4). For subpower ranges the exceptional count is `P^{1/2+o(1)}`. Note `4V` in the local test, not the weaker `4t` target of §1. The latter suffices at `V=4t²` if we forget retention. For `m=1` the local test never holds: both `1+1` and `1+p` have exact 2-valuation one.

**Sufficiency, no exceptions.** If `d=4FV−1` take (3) in II with `a=V`, `b=(p+V)/d`, `h=1`, `k=a+b`. Indeed `(b,V)=1`, `4Fab=p+k`, and `D|b` (the ordering of a,b is dispensable here). If `4V|p+d`, use (3) in I with `k=d`, `a=1`, `b=V`, `F=(p+d)/(4V)` and `h=(p+V)/d`, so `D|h`.

For the generalized companion test we explicitly require `4|V` since (1) alone need not ensure integrality of `E=V(k−V)/4`. Then (1) gives `E|x²`. Always choose a primitive representation `E=F b²`, `x=F a b`, `(a,b)=1`: put `b=E/(E,x)`, so at each prime of valuations e in E and f in x the exponents in b and a are `(e−f)₊` and `(f−e)₊`. This can use a nonsquarefree F. The proof of (2) and the `s=m b` calculation in §3 now give a payment with the required lcm. In (9) the companion branch is understood to include `4|V`.

**Necessity.** The Type II proof in §2 only needed even V, and forces the first local test. In I with `k≤p^.6`, (5)–(7) also need only even V, up to and including the formula for `p+V` following (7). The case `s=0` gives `d=k` in the second local test, and `s=m b` gives the companion test including `4|V` because `4F b²=V(k−V)` with `k−V` odd. The extra possibility with `A≠V` costs at most `P^{1/2+o(1)}` in the subpower range: here

    A≤(mV)²,      V(p+V)=(k−V)(k−V−A),      k≤ V+A+√(V(p+V)),

where `u>0` by `a=u/d>0`, and `V,A,k` already determine p. The pointwise conclusion separating these three possibilities at `k≤p^.6`, and the pointwise Type II conclusion, hold uniformly for `m,V≤P^δ` for some sufficiently small fixed δ. Indeed, otherwise take failures with exponent `1/i` and `P_i→∞`, contradicting the subpower proofs along this sequence. The displayed count for the A-branch then costs `≪P^(.5+7δ)`.

At `k>p^.6` use (8); we do **not** substitute .6 in the `2/3` argument for (7). Here `C≪P^(.4+2δ)`, `F b²≪C²` and `C/M≥4−O(P^{−.2+4δ})` by (8), using `p≥k` and `H/(Mp)≪(C+C²)/P`. Thus `C≥4M` again. The indefinite conics cost `P^(.4+4δ+o(1))` by §4, and at `C=4M` there are `P^{2δ+o(1)}` parameter choices since m,V determine C. Now `H/M≪P^{4δ}` and `p−k≪P^(.5+2δ)`. This proves (9) with the two claimed exception counts. ∎

## 7. A simultaneous obstruction, not just a failed test at one V

Take uniform primes `P<p≤2P`, `p≡1 mod 840`. Keep the δ of §6. The random set of even `V≤P^δ` for which the **entire** `p+V` divides the lcm of some solution converges in total variation to a random finite set. Its probability of being empty is strictly between zero and one. These statements also hold if only `V=4t²` are counted. The witness triple may depend on V.

**Limiting law.** Sample a compatible system of uniform unit residues p, conditioned on `p≡1 mod 840` (CRT measure). For each pair `V,n>0` with `4|V`, `k=V+n≡3 mod 4`, `(V,n)=1`, include V if

    p≡V mod k,          p≡−k mod 2C(V)C(n),                     (10)

where `C(a)=∏_{r^e∥a} r^⌈e/2⌉` over prime powers. This is just the companion test for `m=1` since `k|p−V` and `4Vn|(p+k)²`; for actual primes with `k<p` this forces `(V,n)=1`. We show tightness in **k**, not only in V.

For `K<k≤2K` the sum of the probabilities in (10) is `≪ K^{−1+o(1)}`. The two moduli are coprime, conditioning costs at most `φ(840)`, and `q/φ(q)≪q^o(1)`; also

    ∑_{a≤2K} 1/C(a) ≤ ∑_{d u²≤2K} 1/(du) ≪ log²(2K),

by writing a as a square times a squarefree number. For actual primes the same upper bound, up to an absolute factor, holds when `2K≤P^.2` by Brun–Titchmarsh at modulus `≤2·840·(2K)³` and fixed-AP PNT. For bounded k the limiting law is exact in the limit by the same PNT and CRT.

**Large k.** Even over all V, the number of primes in the dyad with a companion test at any `P^.19<k<p` is `≪P^{.96+o(1)}`. For the upper bound allow either ordering of the two summands of k, using only `k|p²+Vn` and the second congruence in (10). Write

    k=g t²+f u²,       f u²≥k/2,       p+k=2g f t u a,

where g,f are the two squarefree parts. All of `2g f t u` is prime to k. Hence `k|4g f a²+1` and, on multiplying by `u²`,

    k | u²−4g²t²a².

The latter integer cannot vanish since `u=2gta` would give `p+k=fu²<k`. But `g t a≪P/(f u)≪P^.905`. Thus there are `P^{.905+o(1)}` choices for `(g,t,a)`. For each such choice `u` is **not yet fixed**. To avoid a free u in the divisor bound, split as follows. If `t u>P^.04`, first fix `g,f,a` in at most `P^{.96+o(1)}` ways, then take `k|4g f a²+1`, and represent `g t²+f u²=k`. The number of representations is `P^o(1)`, by counting principal ideals of norm `g k` for `g t+u√(−g f)` in the imaginary quadratic field, whose unit group has at most six elements. If `t u≤P^.04`, include u in the first list, costing `P^{.945+o(1)}` choices, and use the nonzero divisor bound above. In either list the data now determine p (in the second list f is recovered from k), giving the stated power saving.

The dyadic sums and the power saving show that the contribution of k above a fixed cutoff T has limiting upper probability `≪T^{−1+o(1)}`, both for (10) and for the prime model by (9). The limiting set is almost surely finite. For any fixed cutoff the test involves only finitely many residues; eventually every such V satisfies the size limit in (9). This proves total variation convergence by truncation.

**Both outcomes.** Nonemptiness has positive probability: freeze any single progression in §5, using only the congruences giving (1). For emptiness condition the limiting system further on p being a square modulo each prime through a large fixed T. This event has positive probability. If `k≤T` all tests fail by the §1 Jacobi argument: the squarefree part F of `Vn/4` is supported at primes through T and `F|x` for every integral representative of the congruences, so `(F/k)=1` (if `2|F` then `k≡7 mod 8` since `p≡1 mod 8`), contrary to `k|p²+Vn` and `k≡3 mod 4`. For larger k each pair's probability increases by a factor at most `2^{ω(2kVn)}=k^{o(1)}`: by CRT independence only primes dividing its modulus matter, and each new odd-prime sign costs two. Thus the tail still tends to zero as T increases, even with this conditioning. This proves positive probability of emptiness, including for the larger test over all even shifts. ∎

So a fixed-p argument may benefit from switching between the two shifts. Requiring retention of one *entire* even shift with `V≤P^δ`, however, cannot by itself give a universal strategy, even allowing unrelated payments at distinct shifts.
