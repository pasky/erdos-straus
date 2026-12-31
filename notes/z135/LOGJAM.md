# LOGJAM — trying every rational shift up to a price, then pooling the factors

## §0

Result: Conditional on fixed-list Hardy–Littlewood for affine prime tuples, even at first active price **five**, no fixed bound on negative continued-fraction length suffices in the search of §1. One may start at **every** active shift through an arbitrary fixed price, pool the prime factors of all learned labels and their proper prefix continuants with arbitrary reuse, and try all three full denominator tests even at fixed rational rescalings of the labels. The examples have ★ elsewhere.

Label: CONDITIONAL on (HL) in §1, relative also to the classical upper-bound sieve in fixed dimension, quadratic reciprocity, the divisor bound, quadratic ideal factorization and unit theorem, Dirichlet, and the elementary continued-fraction results of [OPEN](../z132/OPEN.md) §§1–3, [Z68_SIGN](../../Z68_SIGN.md) §2 and [DEDEKIND_ES](../../DEDEKIND_ES.md) §4. The finiteness argument in §2 is unconditional.

Scope: Soluble primes chosen **after** the fixed bounds. Only labels of bounded length are admitted to the pool. Tests at rescaled labels may use all factors of the three corresponding integers but do not feed those additional factors back to the pool. No uniformity in the bounds, no obstruction to all inductions, and no proof or disproof of ordinary ES. Internal comparison only, no priority claim.

Review: none.

Triage: BARRIER-SCOPED (merge with z132 OPEN).

STATUS delta: none.

## 1. Exit and missing implication

A least ordinary failure would be prime by scaling, in the six Mordell classes. At a prime `p≡1 mod 840` call an integer negative when `χ=(·/p)` is −1. A shift `ap+b`, positive integral a,b, is active if it has a negative divisor, and has price ab. There is always an active shift below the least nonresidue ℓ: use `a=1`, `b=[−p]ℓ` (least positive residue). In fact the minimum price is also the two-deletion minimum of [z127 WILD](../z127/WILD.md) §1. Prices one through four pay by its §2. I tried to use simultaneous failure at **all** the activations, including both orientations of a shift and all reassignments of their factors. No extra hypothesis on the answers at smaller primes is used.

For `1<q<p` write `HJ(p/q)` for the negative continued fraction with digits ≥2 and `K` for the negative continuant, `K(∅)=1`. A negative label q of length ≤3 pays by [DEDEKIND_ES](../../DEDEKIND_ES.md) Cor. 4.6. At **any** integer `k≡3 mod 4`, `0<k<p`, test for positive integers x,y:

    X: 4xy | p+k,     k | x+y  or  k | px+y;
    S: 4xy | k+1,     k | px+y;
    Y: 4xy | pk+1,    k | x+y.                                        (1)

These are the whole reduced-numerator tests of [VEER](../z134/VEER.md) §6 with credit one. Indeed removing the denominator `(p+k)/4, p(k+1)/4, p(pk+1)/4`, respectively, leaves `k/N` with `N=p(p+k)/4, p(k+1)/4, (pk+1)/4`. A two-term split of this reduced fraction is equivalent to `uv|N, k|u+v` (reduce the ratio of denominators, or use the denominators `N(u+v)/(ku), N(u+v)/(kv)`). In S the p-letter is necessary by size. Thus any one hit suffices. No comparison of subgroup sizes or of signed generators with actual divisors is needed.

**Search.** Fix arbitrary integers `T≥5, B≥1, L≥36T`. Give the pool the primes ≤B and every prime factor of every negative divisor `<p` of every `ap+b` with `ab≤T`. Admit **any** negative `q<p` supported on the pool, with length ≤L. On admission add to the pool all prime factors of the nonempty proper prefix continuants of `HJ(p/q)`. Iterate without a limit on the number of moves. At every admission try length ≤3 and (1) at every integral `k=q u/v` with `1≤u,v≤B` in range. No need to impose the length bound on k. The pool remembers all earlier additions and has unlimited exponents. This includes reversal (the last proper prefix is the inverse label), and [OPEN](../z132/OPEN.md) (1) at any cut: its entire shift factors as q times a proper prefix. The question is whether bounded detours or these unrestricted factorizations at the visited levels force a payment, already in the first case not covered by the price-four theorem.

**Theorem under (HL).** There are infinitely many primes `p≡1 mod 840` with ★ and least active price five for which every initial negative divisor `<p` has length ≤L, yet the entire search misses. Only `p+5` and its multiples are active through price T. We can make p arbitrarily deep in the class 1 at each of any fixed finite list of primes.

(HL) is the usual asymptotic prime-tuples conjecture for any **fixed** finite list of primitive pairwise nonproportional affine integer forms with positive slopes and admissible product, on dyads, including after any fixed admissible progression restriction. In particular it gives the relative frequencies in §3. We use neither a uniform conjecture for growing tuples nor prime values of nonlinear polynomials.

This changes [OPEN](../z132/OPEN.md) from length six to **arbitrary fixed** length and from a one-edge choice to unrestricted multiplicative pooling, adding the full exits (1). For pooling and all the exits we strengthen its qualitative Dickson hypothesis. Limits below are first in Z for fixed W, then with W arbitrarily large, all with the bounds fixed. We use the asymptotic input only to construct examples against this search, not to infer anything at a prescribed prime.

|Screen|Check|
|---|---|
|F1 odd squares|No negative unit Jacobi seed at a square. No assertion against scaled triples.|
|F2 numerator eight|The short-word decoder uses four, and (1) spends divisibility by four, not eight. No transfer to 8/131, 8/241 or to even-C ★.|
|F3 composites|Prime p throughout; no exact Type II claim on composites including 4545.|
|F4 restricted primes|The counterexamples have an independently planted ★, not a purported solution at the ★ zeros or a prediction of success in a fixed grammar at 409, 2521 or 3361.|

## 2. A finite dictionary at every fixed length

Use the two-variable profile of OPEN §§1–2:

    p = 6 Z W − 5,     (Z,W) = (1,1) at odd primes, (3,1/3) at 2.      (2)

The local pairs in (2) prescribe congruences, not values of the actual positive prime variables. Interchanging variables changes the dyadic pair to `(1/3,3)`. Write it `(ρ,1/ρ)` in the current order. A polynomial over the rationals is integral at the profile if its value at each pair belongs to the corresponding local integer ring.

Consider all words of length ≤L of the form `P,A,M,D,R` giving p by polynomial identity, with P,M,R constant digit blocks, A affine in Z and D affine in W, each of positive slope and integral at (2). Include both orders of the variables. All sufficiently large specializations matching the required congruences give digits ≥2. **There are only finitely many such words, all of length ≥4.**

Use the reduction at the start of OPEN §2, independent of its length cutoff. Write `U,C,V` for the continuants of P,M,R and `i,t,z,k` for those after deleting respectively the last of P, first of M, last of M, first of R (zero on deleting from the empty block). Then

    C p = (U C A − i C − U t)(V C D − k C − V z) − U V.

The factors must be `h Z, j W`, with `h j=6C`, `U V=5C`; h,j are integers by local integrality and the unit coordinates. Also `(h,C)=(U,C)` and `(j,C)=(V,C)` by the same formulas and coprimality of neighboring continuants. Both U,V cannot be multiples of 5 since then `5C|h j`. Reverse if necessary to put 5 in U. Thus as in OPEN, for positive integers a,b,e,f,

    U=5a, V=b, C=ab, h=e a, j=f b, e f=6,
    5C A=i b+5t+e Z,          C D=k a+z+f W.

At `C>1` both P and M are nonempty; at `C=1` a length-three word would have `i=1` and `e≡−1 mod 5`, impossible for `e|6`.

**Positivity step.** The same ordinary rational number

    3[5 f (i/U+t/C) + e ρ (k/V+z/C) + 6(1+ρ)/C]                   (3)

is 3 times `5 f A+e ρ D` at *every* place, since `Z+ρW=1+ρ` at both local pairs. It is an integer. In particular no need to split a,b according to their dyadic parts.

A reciprocal HJ fraction of length m is a sum of m positive unit fractions: successive reciprocal convergents, starting at zero, increase by `1/(K_i K_{i−1})`, with `K_i` the prefix continuants. All four ratios in (3) have this form, using reversal where needed. For a sum of ≤r positive terms `c_j/d_j`, integers `1≤c_j≤C_*`, belonging to `(1/n)ℤ`, **all** denominators are `≪_{r,C_*} n^{2^r}`. Indeed order them increasingly; the remaining positive sum at step j is at least `1/(n ∏_{i<j} d_i)` and at most `r C_*/d_j`. Induct. Apply this to (3) at `n=1`, keeping the last summand as one term, to bound C in terms of L. There are finitely many blocks for fixed continuant by the ceiling algorithm. This proves the assertion.

**Partial precision, for unbounded reuse.** Let `p=6ZW−5` actually be prime, and examine `d=sW<p`, s a positive integer. Put `g=(s,6), C=s/g, f=6/g`. If `W>5C` and `Z` is sufficiently large relative to s, its HJ word begins with

    A=ceil(p/d),    t=C A−f Z,    0≤t<C,    M=HJ(C/t),
    z=K(M without last),      D=ceil((gW+5z)/(5C)),
    k=5C D−gW−5z,             R=HJ(5C/k).

In fact the whole word is `A,M,D,R`: the first remainder is `g t W+5`, and the block M leaves consecutive values `gW+5z,5C` by the continuant determinant identity (the zero t case uses `C=1`, M empty). More explicitly `C(g t W+5)−t d=5C` and `C(gW+5z)−z·5C=d`. Use the empty word for `1/0`. The condition on Z just ensures the first digit is ≥2; the same calculation works whenever `d<p`, since `W>5C` gives the displayed range of t. These formulas bound the length by `1+(C−1)+5C≤6s`. For fixed s, matching (2) sufficiently precisely fixes all constant digits and the two affine digits, giving a dictionary word if its length is ≤L. In particular this covers the starts in §1 with `s|6a, ab≤T`.

Suppose only that the variables match (2) modulo a fixed N divisible by 6. Write `C₀=(C,N), n=C/C₀`. For a word as above of length ≤L,

    3[g t + f ρ (k+5z) + 6(1+ρ)] / C   belongs to (1/n)ℤ,
    s ≪_L n^{E_L},                E_L=2^{3L+1}.                     (4)

Indeed `t≡−f Z, k+5z≡−g W mod C₀`, giving the first claim. For the second use the positive unit fractions of `t/C,z/C,k/(5C)` as in (3). The implied constant is independent of N. The statements also hold after interchanging Z,W. In particular imposing many profile digits cannot make the cost of infinitely many smooth multipliers disappear.
