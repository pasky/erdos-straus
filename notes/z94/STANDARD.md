## §0

Result: At a pinned prime p, deleting one reciprocal from a four-term expansion of a moving prime-denominator perturbation returns a paid ES triple for all but `p^{2+o(1)}` large auxiliary primes, uniformly in the multiplier (§2). Label: PROVED (elementary; §3 uses a named prime-distribution input).
Scope: Transfer, **not** existence of auxiliary expansions; no general implication to ES from a standard conjecture claimed.
Review: none
Triage: NULL
Secondary result: Binary + binary allocation for the prime-denominator input has at most `p^{1/2+o(1)}` auxiliary primes and a non-deletion payment on the `2 mod 3` branch (§5). Label: PROVED
STATUS delta: none

# STANDARD — use a fourth slot at the varying prime

## 1. Attack and screen

Keep a prime `p≡1 (4)` fixed. Instead of many objects encoding a solution in one lattice orbit, ask for a single four-unit sum at a **different numerator and denominator**. Look at

    T = 4/p + 1/(mQ),     1 ≤ m ≤ p,   Q a large prime.             (1)

Repetitions allowed. With `m=1` this is `(4Q+p)/(pQ)`. With `m=p, 4Q≡−1 mod p` it is the prime-denominator fraction `((4Q+1)/p)/Q`. The latter removes p from the denominator altogether. If a triple exists there are as many preimages as auxiliary primes; `CONDITIONAL_ES` §§2,7 and the bounded orbit weights of `LONGSHOT_FIBRED` do not forbid using a power-sized set. The test is whether **arbitrary** four-term expansions can be decoded, including those distributing Q over several slots, and whether such expansions can be forced. No averaging of the pinned p, class-symbol replacement, cap, or signed denominator is allowed (`Z53_HCHYP` §5, z90 `BRIDGE` §§15,28, z91 `HEIGHT` §§2,5). E.g. the well-known construction of a sum of `O(√log Q)` units, or even the conjectural `O(log log Q)` version (Erdős problem 304), does not permit deleting all but three terms.

## 2. Transfer with a polynomial exceptional set

**Theorem (elementary).** Fix m in the indicated range; let `H≥100p²`. Among **all** primes `Q>H` there are at most

    p^{2+o(1)}                                                    (2)

for which T has any positive four-unit expansion **omitting** the denominator mQ. Every expansion outside this exceptional set returns a triple by literal deletion. The exceptional set does not include Q with no four-unit expansion. In particular with m=1, `H=100p²`, even if ES(p) is true one cannot force many unrelated representations. The `o(1)` is uniform in m,H.

*Proof.* Sort the four denominators, keeping the two smallest x,y. Then `x≤p` and `1/x<4/p+1/(mQ)` force `x>p/4` by the spacing `1/(px)`. Put `R=4/p−1/x>0`. Then `y≤3/R=3px/(4x−p)`. Thus `x,y<Q`, and there are `O(p² log p)` possible ordered prefixes. Reduce

    A/B = R−1/y,     B>0,     (A,B)=1.

A is not zero: `4/p=1/x+1/y` would give `(4x−p)(4y−p)=p²`, impossible since both factors are positive and 3 mod 4, while every divisor of p² is 1 mod 4. A may be **negative**. `B|pxy`, hence `Q∤B`, and `B,|A|≪p⁴`. At least one of the last denominators is divisible by Q since `Q` survives in the reduced denominator of T.

**Exactly one.** Name the last denominators z, Qh with `Q∤z`; we do not require `z≤Qh`. Then

    D/(Bz) := 1/z−A/B = (h−m)/(mQh).

Since `Q∤Bz`, `h=m+kQ` for some integer k. As `Q>m`, omitting mQ forces `k≥1`. Thus `D=B−Az>0`. Put `g=gcd(D,Bz)`. Since `g|A B z=B²−BD`, `g|B²`. From `D/(Bz)=k/[m(m+kQ)]` in lowest terms on the left after dividing by g, obtain

    (Bz−mQD)/g = m²/gcd(k,m²) = c,      c|m².

Indeed `gcd(k,m(m+kQ))=gcd(k,m²)`. In particular

    D | B²−A c g,             Bz = m Q D + c g.                     (3)

If `B²=A c g` then positivity and coprimality give `A=1`, `c g=B²`, but `z=B−D<B` contradicts `Bz>c g`. Thus the right side in the divisibility test is nonzero. There are `p^{o(1)}` choices of g,c,D per prefix by the elementary divisor bound (all numbers are polynomial in p). Each determines `z=(B−D)/A` and then Q uniquely. In particular this counts exceptions even when Q is arbitrarily large.

**Both.** Write the last two denominators `Qj, Ql` with `j≤l`. Then

    A Q/B = 1/j+1/l−1/m.

If `A<0` it is unsafe to bound j in terms of m. Instead write `j=ad,l=bd` with `gcd(a,b)=1`. Then `abd | (a+b)mB`, so `ab|mB` and `d|(a+b)mB`. There are `p^{o(1)}` possibilities, each fixing Q because `A≠0`. This completes (2). ∎

Even the last exception is polynomially bounded: in (3) `Q<Bz/(mD)≤B²/m` as `z<B` for positive A and `z≤D` for negative A; with both slots divisible by Q, `Q≤2B`. Thus all exceptions have `Q≪p⁸/m`.

The two-Q contribution alone is `≪p^{o(1)}(p+p⁴/H)`: here `|R−1/y|≤2/H` and `R≥1/p²`, so `y` is in an interval of length `O(1/(H R²))` about `1/R`. Sum over x using `Σ_{u≥1} u^{-2}<∞`.

## 3. What the prime input gives

**Corollary (relative to Dirichlet GRH in the quantitative version, not an ES implication).** Fix `η>0`. In `[X,2X]`, `X=p^{3+η}`, the primes `Q≡−4^{-1} mod p` number `∼X/((p−1)log X)` by the usual GRH progression error `O(√X log² X)` (for the repo status of GRH see `STATUS` §0). All but a proportion `≤p^{−η+o(1)}` have the following property:

* Every four-unit expansion of `a/Q` for `a=(4Q+1)/p` includes denominator `pQ`; conversely every ES triple gives such an expansion.

This follows from (2) with `m=p`. In particular if ES fails then none of those good primes admits an expansion; if ES holds **all** primes in the progression admit one. For `m=1` take `X=p^{2+η}` with no progression and ordinary PNT for the analogous result. Qualitatively at fixed p the prime-denominator conclusion holds for all sufficiently large Q in the progression by (2), and infinitude uses only Dirichlet. No effectiveness in Q is needed for the latter conclusion. This is different from local admissibility or a near-solution transfer: deletion is exact even if Q was not a priori confined to a designated slot.

**Limit.** In the prime version `a` is of size `Q^{(2+η)/(3+η)}`. Neither distribution of primes nor existence for fixed numerators in almost all denominators gives four terms at those particular inputs. Even Schinzel H applied to `a` and Q would give primality, not a length bound. Demanding expansions *without* the deletion term to avoid circularity cannot give the needed quantity by (2), even when p is soluble. This is the first route's missing step, not a new lower-tail conjecture.

## 4. Falsifier tests, first pass (deductive)

| test (`data/z58/screens`) | behaviour |
|---|---|
| F1 odd squares | For odd square n in place of p having no two-unit solution, §2 decodes an **ordinary** solution and not necessarily Type I/II. No odd-square Type I/II positivity asserted. |
| F2 8 vs 4 | At 131,241 with 8 in place of 4 the same spacing estimates apply (and no two units, since splitting one unit would give three); hence only boundedly many primes can yield the corresponding four-unit perturbations. The transfer is numerator-blind; the source must not be. Likewise no implication to the C-even line on the 12 R₈ controls. |
| F3 (★) / genus zeros | No restriction to (★) or the genus subset. At a soluble input such as 409 every Q gives an expansion by adding one term. |
| F4 composites | Only the exclusion of two-unit prefixes needs a new check. If `4/n` is already binary it splits to an ordinary triple but the strong literal-deletion assertion need not hold. No conclusion to R on the 285 zeros. |

No numerical inference in §§1–4; replay is the elementary derivation (3).

## 5. Direct attack below the transfer scale — a fraction covered by two binary decompositions

Can we **construct** the expansions instead? At `m=p` try to allocate the numerator `a=(4Q+1)/p` between *two* binary fractions with denominator Q. There is a way to make this work below the deletion threshold without forcing the fourth denominator at all: impose `Q≡2 mod 3`. But then it requires a very sparse set of auxiliary primes. The following test works even when Q is composite as a sufficient construction. Take `p≡1 (4)`, prime, `p>3`.

**Proposition (elementary).** On primes `Q>3` with integral a, the number of Q at which `a/Q` can be split as `b/Q+c/Q`, `b,c>0`, **each** a sum of two unit fractions, is `≤p^{1/2+o(1)}`, and all have `Q≪p³`. For `Q≡2 mod 3` any such allocation gives an integral ES triple at p, not necessarily by deletion.

*Proof.* `a<Q`. The binary criterion is `b|Q+1`: indeed `(bu−Q)(bv−Q)=Q²` leaves only the factors 1 and Q to test after sorting, and factor Q requires `b|2` which also suffices. The construction when `b|Q+1` uses denominators `(Q+1)/b` and `Q(Q+1)/b`. Likewise for c. Write `b=g r,c=g s`, `r≤s`, `gcd(r,s)=1`. Then `Q+1=g r s t`, t integral. Consequently

    4 r s t−p(r+s)=3/g=:k.                                       (4)

Thus `g=1` or 3. If `Q≡2 mod 3` then `k|rst`, since for `g=1` we have `3|Q+1`. The denominators

    r t,   s t,   p r s t / k

are positive integers giving `4/p`. This last step works for every positive Q satisfying the divisor tests with `3|Q+1`. The use of 3 here is substantive: it is `4−1`, not a congruence automatically sufficient at numerator 8.

From (4), `0<4rt−p=(pr+k)/s≤p+k/r`, so `rt≪p` and `s≤pr+3`, giving the cubic bound. One of r,t is `≪√p`. Fixing r, `4rt−p|pr+k` gives `p^{o(1)}` possibilities for t,s. Fixing t, `(4rt−p)(4st−p)=p²+4kt` gives the same bound for r,s. This proves the count **even for composite Q under the divisor tests**. ∎

**Stress test (finite arithmetic, single check).** At `p=1009` take `(r,s,t)=(133,2440,2)` and `g=1`. Then `Q=649039` is prime, `Q≡1 mod 3`, `(4Q+1)/p=2573=r+s`, but `prst≡2 mod 3`. The third denominator in this non-deletion recipe is not integral, despite actual binary decompositions. This is not a failure of ES or of §2. Replay: `(ulimit -v 500000; timeout 12 uv run --offline --no-project python -B -c 'from math import isqrt; print(all(649039%d for d in range(2,isqrt(649039)+1)),1009*133*2440*2%3)')`.

**Decision.** This is too rare to exploit the high multiplicity of §3. Moreover when `k=3` and `3|rst`, (4) and coprimality force `3|t` (if 3 divides r it divides s, and conversely). On writing `t=k e`, (4) is `k(4ers−1)=p(r+s)`. Thus **all** the paid binary constructions here pass through Type I with the restricted d in `{1,3}` in z84 `GEOM_LATTICE` §2. They cannot be treated as a general source of expansions. A direction not addressed by these two arguments is a source using genuinely mixed denominator groups below `Q≈p²`, where Q may divide a small slot and the residual prime has to be decoded jointly rather than by deletion. No standard input found that forces it.
