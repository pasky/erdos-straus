## §0

Result: At a pinned prime p, deleting one reciprocal from a four-term expansion of a moving prime-denominator perturbation returns a paid ES triple for all but `p^{2+o(1)}` large auxiliary primes, uniformly in the multiplier (§2). Label: PROVED (elementary; §3 uses a named prime-distribution input).
Scope: Transfer, **not** existence of auxiliary expansions; no general implication to ES from a standard conjecture claimed.
Review: none
Triage: NULL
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

A is not zero: `4/p=1/x+1/y` would give `(4x−p)(4y−p)=p²`, impossible modulo 4. A may be **negative**. `B|pxy`, hence `Q∤B`, and `B,|A|≪p⁴`. At least one of the last denominators is divisible by Q since `Q` survives in the reduced denominator of T.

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

The two-Q contribution alone is `≪p^{o(1)}(p+p⁴/H)`: here `|R−1/y|≤2/H` and `R≥1/p²`, so `y` is in an interval of length `O(1/(H R²))` about `1/R`. Sum over x using `Σ_{u≥1} u^{-2}<∞`.

## 3. What the prime input gives

**Corollary (relative to Dirichlet GRH in the quantitative version, not an ES implication).** Fix `η>0`. In `[X,2X]`, `X=p^{3+η}`, the primes `Q≡−4^{-1} mod p` number `∼X/((p−1)log X)` by the usual GRH progression error `O(√X log² X)` (for the repo status of GRH see `STATUS` §0). All but a proportion `≤p^{−η+o(1)}` have the following property:

* Every four-unit expansion of `a/Q` for `a=(4Q+1)/p` includes denominator `pQ`; conversely every ES triple gives such an expansion.

This follows from (2) with `m=p`. In particular if ES fails then none of those good primes admits an expansion; if ES holds **all** primes in the progression admit one. For `m=1` take `X=p^{2+η}` with no progression and ordinary PNT for the analogous result. Qualitatively at fixed p the prime-denominator conclusion holds for all sufficiently large Q in the progression by (2), and infinitude uses only Dirichlet. No effectiveness in Q is needed for the latter conclusion. This is different from local admissibility or a near-solution transfer: deletion is exact even if Q was not a priori confined to a designated slot.

**Limit.** In the prime version `a` is of size `Q^{(2+η)/(3+η)}`. Neither distribution of primes nor existence for fixed numerators in almost all denominators gives four terms at those particular inputs. Even Schinzel H applied to `a` and Q would give primality, not a length bound. Demanding expansions *without* the deletion term to avoid circularity cannot give the needed quantity by (2), even when p is soluble. This is the first route's missing step, not a new lower-tail conjecture.

## 4. Falsifier tests, first pass (deductive)

| test (`data/z58/screens`) | behaviour |
|---|---|
| F1 odd squares | The proof works unchanged for odd square n in place of p when `4/n` has no two-unit solution, except that x,y cannot have `4/n=1/x+1/y` by the same restriction; it decodes an **ordinary** solution and not necessarily Type I/II. No odd-square Type I/II positivity asserted. |
| F2 8 vs 4 | At 131,241 with 8 in place of 4 the same spacing estimates apply (and no two units, since splitting one unit would give three); hence only boundedly many primes can yield the corresponding four-unit perturbations. The transfer is numerator-blind; the source must not be. Likewise no implication to the C-even line on the 12 R₈ controls. |
| F3 (★) / genus zeros | No restriction to (★) or the genus subset. At a soluble input such as 409 every Q gives an expansion by adding one term. |
| F4 composites | Only the exclusion of two-unit prefixes needs a new check. If `4/n` is already binary it splits to an ordinary triple but the strong literal-deletion assertion need not hold. No conclusion to R on the 285 zeros. |

No numerical inference; replay is the elementary derivation (3).
