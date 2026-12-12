## §0

Result: At a pinned prime p, deleting one reciprocal from a four-term expansion of a moving prime-denominator perturbation returns a paid ES triple for all but `p^{2+o(1)}` large auxiliary primes, uniformly in the multiplier (§2). Label: PROVED (§2 elementary, no exceptions for `Q>9p⁸/m`; §3 prime-denominator window density relative to Dirichlet GRH, Lean-checked unrefereed per `STATUS.md` §0, qualitative transfer unconditional).
Scope: Transfer, **not** existence of auxiliary expansions; no general implication to ES from a standard conjecture claimed.
Review: cross-model §§1–5 (`data/z94/xreview/REVIEW_STANDARD_OPUS.md`, reviewed at `290d51193`, R1/R2 wording fixed); later work unreviewed.
Triage: NULL
Secondary result: Binary + binary allocation for the prime-denominator input has at most `p^{1/2+o(1)}` auxiliary primes and a non-deletion payment on the `2 mod 3` branch (§5). Label: PROVED
R1b: Two-slot retention has subpower non-deletion fibres (§6, PROVED); a cheap single-split donor fails all retained endpoints at `11929129` (single-engine finite check). A 4-specific support move in five dimensions also survives off the rank-two boundary (§7, PROVED rel. Fermat two squares).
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

Even the last exception is polynomially bounded: in (3) `Q<Bz/(mD)≤B²/m` as `z<B` for positive A and `z≤D` for negative A; with both slots divisible by Q, `Q≤2B`. Since `B≤3p⁴`, thus all exceptions have `Q≤9p⁸/m`.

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

## 5. Direct attack at Q ≪ p³ — a fraction covered by two binary decompositions

Can we **construct** the expansions instead? At `m=p` try to allocate the numerator `a=(4Q+1)/p` between *two* binary fractions with denominator Q. There is a way to make this work, even in some exceptions above the §2 cutoff, without forcing the fourth denominator at all: impose `Q≡2 mod 3`. But then it requires a very sparse set of auxiliary primes. The following test works even when Q is composite as a sufficient construction. Take `p≡1 (4)`, prime, `p>3`.

**Proposition (elementary).** On primes `Q>3` with integral a, the number of Q at which `a/Q` can be split as `b/Q+c/Q`, `b,c>0`, **each** a sum of two unit fractions, is `≤p^{1/2+o(1)}`, and all have `Q≪p³`. For `Q≡2 mod 3` any such allocation gives an integral ES triple at p, not necessarily by deletion.

*Proof.* `a<Q`. The binary criterion is `b|Q+1`: indeed `(bu−Q)(bv−Q)=Q²` leaves only the factors 1 and Q to test after sorting, and factor Q requires `b|2` which also suffices. The construction when `b|Q+1` uses denominators `(Q+1)/b` and `Q(Q+1)/b`. Likewise for c. Write `b=g r,c=g s`, `r≤s`, `gcd(r,s)=1`. Then `Q+1=g r s t`, t integral. Consequently

    4 r s t−p(r+s)=3/g=:k.                                       (4)

Thus `g=1` or 3. If `Q≡2 mod 3` then `k|rst`, since for `g=1` we have `3|Q+1`. The denominators

    r t,   s t,   p r s t / k

are positive integers giving `4/p`. This last step works for every positive Q satisfying the divisor tests with `3|Q+1`. The use of 3 here is substantive: it is `4−1`, not a congruence automatically sufficient at numerator 8.

From (4), `0<4rt−p=(pr+k)/s≤p+k/r`, so `rt≪p` and `s≤pr+3`, giving the cubic bound. One of r,t is `≪√p`. Fixing r, `4rt−p|pr+k` gives `p^{o(1)}` possibilities for t,s. Fixing t, `(4rt−p)(4st−p)=p²+4kt` gives the same bound for r,s. This proves the count **even for composite Q under the divisor tests**. ∎

**Above the §2 cutoff (finite arithmetic, Opus review §3).** At `p=1000033`, `(g,r,s,t)=(3,50006,574800577,5)` gives prime `Q=431152164801929>100p²`, `Q≡2 (3)`. The binary construction with b,c equal to `gr,gs` has two Q slots but no `pQ`; hence this is a genuine exception to literal deletion that pays by (4).

**Stress test (finite arithmetic, single check).** Conversely, on `Q≡1 (3)`, `3∤grst` and `g=1`, so the last denominator always fails integrality. At `p=1009` take `(r,s,t)=(133,2440,2)` and `g=1`. Then `Q=649039` is prime, `Q≡1 mod 3`, `(4Q+1)/p=2573=r+s`, but `prst≡2 mod 3`. The third denominator in this non-deletion recipe is not integral, despite actual binary decompositions. This is not a failure of ES or of §2. Replay: `(ulimit -v 500000; timeout 12 uv run --offline --no-project python -B -c 'from math import isqrt; print(all(649039%d for d in range(2,isqrt(649039)+1)),1009*133*2440*2%3)')`.

**Decision.** This is too rare to exploit the high multiplicity of §3. Moreover when `k=3` and `3|rst`, (4) and coprimality force `3|t` (if 3 divides r it divides s, and conversely). On writing `t=k e`, (4) is `k(4ers−1)=p(r+s)`. Thus **all** the paid binary constructions here pass through Type I with the restricted d in `{1,3}` in z84 `GEOM_LATTICE` §2 (that note's `(b,t,d)=(r,s,k)`). They cannot be treated as a general source of expansions. A direction not addressed by these two arguments is a source using genuinely mixed denominator groups below `Q≈p²`, where Q may divide a small slot and the residual prime has to be decoded jointly rather than by deletion. No standard input found that forces it.

## 6. R1b. Mixed groups below the threshold

**Attempt.** Take any prime Q, even `Q≪p`, and repair (1) by replacing a pair of its terms with a single reciprocal, keeping two denominators. Allow the retained slots to vary with Q. This would be a cheaper source if an ordinary triple could accumulate many unrelated refinements. This is different from the one-slot `4/Q→4/p` transfers in `Z74_PRIMITIVE_TRANSFER`.

**Per-output rigidity (PROVED, elementary).** For fixed m as in §1 and fixed output triple, at most `p^{o(1)}` primes Q can participate unless the input includes the literal denominator mQ. This is not a bound for one-slot retention, or all mixed transfers.

Indeed, for each replaced output denominator w we need an arbitrary decomposition `1/w+1/(mQ)=1/z+1/l`. Here `w≪p⁴`: sort the output x≤y≤z, use `x≤3p/4`, `y≤2px` by the spacing after one slot, then `z≤pxy`. Set aside primes dividing mw. The two-Q case of §2 works with `A=1,B=w`. With one Q slot we still have `h=m+kQ`, but k can now be negative. Formula (3) remains true with signed nonzero `D=w−z` and positive `g,c`, using the positive gcd. The possible exception `c g=w²` gives `(w+mQ)(z−w)=0`, impossible. Hence there are `p^{o(1)}` choices by (3). There are three choices of w. Thus a source with power-many different primes for **this** rule, omitting literal deletion, forces power-many triples at that p, not just one (B3).

**Actual cheap input: composite Q, only one slot retained.** Take `Q=(p−1)/4`; (1) with `m=p` is `1/Q`. Split the latter in every possible way into two units, giving endpoints `x=Q+h` for every `h|Q²`. Split the other endpoint twice more to obtain a four-term input, without any ES hypothesis. Retaining x after removing the perturbation requires a two-unit representation of `(4x−p)/(px)` and this suffices. This test permits arbitrary operations on the other terms. It covers in particular all binary splitting trees with four leaves including `pQ`: a root-to-mark path of length ≤2 would give at most two terms for `4/p`, so the path has length three, retaining a first sibling.

**Sharp early kill (single-engine finite check).** At `p=11929129≡289 mod 840`, `Q=6·497047`, all 27 endpoints fail, even the ones much larger than p. At numerator 8 the very same source `Q=(p−1)/8` exists at 241 and all 27 fail there too. The script checks the exact rectangular hyperbola for each endpoint (no size truncation). This is not the fixed-length flip graph of z84 `EGYPT_DESCENT`.

**Can changing the numerator help?** For `a≥1, Q=(ap−1)/4` integral, not necessarily prime, a retained `x>p/4` supports a binary donor `a/Q` iff `d=(a(4x−p)+1)/4` divides `x²`, since `d=ax−Q`, `(d,a)=1` and the other denominator is `Qx/d`. At the failed p above `x=2982290`, `d=7455725`, `a=962029` does work: retaining x, the paid pair is `(1147616842765,133861498201262575675930)`. But the donor is only a **signed** triple: `4d≡1 mod (4x−p)`, not `−1`. Choosing `a` freely thus does not supply the paid residue. This test does not show impossibility of one-slot repair in general.

Replay: `(ulimit -v 900000; timeout 12 uv run --offline --no-project --with sympy python -B scripts/z94_standard_endpoint.py)`. F1 and F3–4 as in §4: retained x asks for an unrestricted ordinary completion, not a (★) witness. F2 makes the problem concrete here. The cheap source supplies all endpoints even on a known failure. Decision: leave this transfer rather than optimizing an exception count.

## 7. R1b pivot — five coordinates, and a 4-specific parity move

**Attempt.** Count or force triples of integer columns in the standard Euclidean lattice of rank five with pairwise dot `−p`, each norm (squared length) `3 mod 4`. A rank-two frame gives an integral triple `x_i=(p+norm_i)/4` by the determinant lemma. Compare z90 `JOINT` §§7–10, which treats the rank-four frame multiplicities and a normal period. Here I tried to use a *different* ambient symmetry, with `p≡1 mod 8`. Require two even denominators and one odd (i.e. not an expansion arising by doubling an 8/p triple). Thus exactly two norms are `7 mod 8`, the other `3 mod 8`.

**Support change (PROVED, elementary).** For every such frame in rank four, adjoin a zero fifth coordinate. The three odd-coordinate supports are identical, say S, of size three (pairwise intersections odd). There is a norm-four reflection, integral on the columns, making the odd-denominator column w have a *different* support from an even-denominator column u. In a rank-two frame the other even-denominator column then has the same support as u.

Indeed `h=(u−w)/2` has odd norm `x_u+x_w` and `h·u=2x_u` even. Thus h is even at some `j∈S`. Let t have ones at the four positions other than j and zero at j. For every column v the image `v−(v·t)t/2` is integral. The difference of the two coefficients for u and w is `h·t`, odd since `h_j` is even and h has odd norm. This separates their supports. For rank two, the positive relation with coefficients proportional to `1/x_i` follows from the kernel of the Gram matrix. In primitive integral form the coefficients are odd exactly at the maximal 2-valuation of the denominators. This maximum occurs twice (multiply the Egyptian sum by their lcm and reduce modulo 2), hence at the two even denominators. Reducing the relation forces these columns to have the same support. In contrast an all-even expansion does not allow this proof using h of odd norm.

**Trying to force the boundary.** In a rank-two frame, write the two even denominators as `x=2^j a,y=2^j b`, a,b odd, and the odd one as z. The identity gives `a+b=2^j n` with n odd. The kernel relation is

    z b (u−v) = −2^j (z n v + a b w).

Thus `2^j|u−v` coordinatewise; divisibility by `2^{j+1}` holds exactly in the common-support case. Try to exploit this dichotomy to remove the interior by counting the two support types differently, using the reflection as an operation relating them.

**An interior orbit survives both tests (PROVED, rel. Fermat two squares).** At each prime `p≡1 mod 8`, choose `p=A²+B²`, `A>B>0`. In five coordinates (append zero to the displayed four), put

    w=(A−B,A+B,A,B),   t=(A−B,A+B,−3A,−3B),
    H=(B,A,−A−B,B−A),  u=t−2H,  v=t+2H,
    D=A²−B²+2AB.

Then `w²=H²=3p, t²=11p, w·t=−p, w·H=0, t·H=4D`. The three columns have the required off-diagonal entries and common odd support. Their denominators are

    x=6p−4D,   y=6p+4D,   z=p.

Here `p<D<√2 p` by `A>B` and `2p²−D²=(A²−B²−2AB)²>0`; `p∤xy`, `j=1`, `x+y=12p`. Yet the exact defect is `4xyz−p(xy+yz+zx)=48p(2p²−D²)>0`. Hence this is interior. It even has `x≤3p/4` when `D≥21p/16` (e.g. `p=73,A=8,B=3`). The common-support depth is attained and so is the separated one after reflection: `u−v=−4H` and for the reflection normal T of §7, `H·T` is odd whenever the move separates u and w. Indeed `(u−w)/2=(0,0,−2A,−2B,0)−H≡H mod 2`. The other even column stays paired with u, since `4|u−v` before reflection. Thus one cannot count such paired moves as boundary without additional input. The displayed frames of course fail the unrestricted binary test at `z=p` for `p≡1 mod 3`. This is not a family of near-solutions asserted to survive that test, or a full-rank obstruction to further use of five coordinates.
