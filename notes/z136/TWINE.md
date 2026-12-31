# TWINE — the order of the repeated prime on the inverse face

## §0

Result: At infinitely many primes `p≡1 (840)` with an ES solution, for **every** paying Y row and **every** prime q with `q^v∥(pR+1)/4`, `v≥2`, one has `ord_R(q)>3v+1` and the row is not J-complete for q. The count of such exceptions has order `X/log^(3/2) X` on dyads. The cutoff is sharp in the sense of an order drop to `O(X/log² X)` on raising it by one (no lower bound there) and attainment of `ord_R(q)=3v+2`. The obstruction coexists with a Y repeat of 2 with arbitrarily high fixed valuation in the common gcd A of (1).

Label: PROVED relative to Bombieri–Vinogradov, the classical lower semilinear sieve, upper sieve, fixed-progression Mertens, Dirichlet, the divisor bound and elementary quadratic ideal/unit theory. §3 finite step CERTIFIED ([Python trial division](../../scripts/z136_twine.py); Opus replayed the original inline code and also enumerated (6) independently at four s below). Internal, no effectivity or priority claim.

Scope: All positive labels `R≡3 mod 4`, including composite and `R>p`, no bound on the positive rational M below or link to a prescribed nonresidue. The obstruction is to **short orders or complete orbits**, not to repetition in general, not to particular hits on incomplete orbits, and not ES failure. No universal existence proof.

Review: Internal hostile cross-lab [Opus](../../data/z136/xreview/REVIEW_TWINE_OPUS.md) `e58761a19` on `ada9e0fce`, ACCEPT-WITH-FIXES. Hand checks §§0–5, including the sieve template and tail. Replayed the §3 inline step verbatim. Independent checks of (3) for `q=2,3,5`, all eligible `R<400`, `2≤v≤8`; both §1 tables (64–256 samples per class); (6) by factoring `2^j−1` through `3⌊1.05s⌋+3` at `s=12,15,18,21`; §2 through `j=4⌊1.05s⌋+2` for `(q,s)=(3,3),(3,6),(3,9),(5,3),(5,6),(7,3),(7,6),(11,3)`; F4 and the uncovered exponents at 23. No re-derivation of BV/semilinear remainders beyond the SEEDS template or the cited uniform upper sieve, full VEER/ALLOY audit, numerical lower construction or priority check. These fixes and extraction of the script not separately reviewed.

Triage: BARRIER-SCOPED.

STATUS delta: none.

**Actual exit.** Fix a prime `p≡1 (8)`. On the Y row with label R let `N=(pR+1)/4`, `R≡3 (4)` positive. A payment means `w≡−1 (R)` with `B(w)|N`, where B is the product of reduced numerator and denominator of a positive rational. A **repeated q** (or marked repeat) is a payment for which, after possibly inverting w, the reserve `M=q²/w` satisfies `q² B(M)|N`: the cost includes two copies of the prime q. Equivalently, for a given q one may find `M≡−q² (R)` with `q² B(M)|N` and take `w=q²/M`. Put

    N=q^v O,    q∤O,    v≥2,    m=ord_R(q),
    J={j∈ℤ : |j|≤v, v+|j|≥4}.

For a payment w choose its orientation so `l=ν_q(w)≥0`. This minimizes the cost at q, whose exponent is `2+|2−l|`; other primes cost exactly as in w. Since `l≤v`, the repeat is possible iff `v+l≥4`, the [ALLOY §2](../z135/ALLOY.md) criterion on this row. Thus a **single** `d|O` with `w=q^j d≡−1 (R)` for some `j∈J` suffices (then `l=|j|` after orientation). The same calculation allows any ratio of divisors of O in place of d. For any payment take the reduced terms `U<V` of w in either order, `A=N/(UV)`, `t=(U+V)/R`. Then

    4AUV=pR+1,          4/p=1/(AUt)+1/(AVt)+1/(pN).                 (1)

These are the Y rules of [VEER §6](../z134/VEER.md), [ALLOY §2](../z135/ALLOY.md). The common gcd of the three denominators (the Type I gcd) is A: `gcd(t,UV)=1` by `Rt=U+V`, and `p∤t` since `AUt<p` by (11) below. All costs are actual divisibility conditions. **A proof at a prescribed prime still needs an actual divisor or ratio in a paid position**, not just one in the right subgroup coset.

|Screen|Check|
|---|---|
|F1 odd squares|At a square every prime dividing N has Jacobi symbol + at R: use `−R` square at its odd factors and `R≡7 (8)` for 2. Hence no payment. Not about scaled solutions.|
|F2 numerator eight|The shift divides by four; its complementary class contains `4⁻¹`. An even A would pay eight too, not forced (no assertion at 131,241). The planted even gcd concerns only the selected primes.|
|F3 composite zeros|The population and the inversion for the large-q tail use primes p. No inference at 4545.|
|F4 restricted|Not positivity of ★, López A or a fixed field at 409,2521,3361. At 2521, for example, `(R,A,U,V,t)=(35,19,27,43,2)` gives an actual repeated 3 by (1), `w=27/43`; `ord_35(3)=12>3·3+1`.|

## 1. The orbit test and the size of its failure set

Call the row **J-complete** (or **complete**) for q if for *each residue* `d∈−⟨q⟩` modulo R, at least one of

    q^j d,     q^j O/d      (j∈J)                                  (2)

is `−1 mod R`. This is a class test, taking `O/d` here by modular division. To pay one still needs **some actual divisor** of O in that coset. Then either it or its actual complement works. The test allows d=1. It is designed to exploit a sign or subgroup input without controlling which power of q represents the label.

Since `O≡(4q^v)⁻¹ (R)`, the exponents i for `d≡−q^i` covered in (2) are exactly

    J ∪ (J−v−h)  mod m,         q^h≡4 (R),                          (3)

omitting the second set if h does not exist. In particular completeness implies `m≤4v+2`. If `m>2v+1`, covering even with `J=[−v,v]` requires a representative

    m−3v−1 ≤ h ≤ v+1.                                               (4)

Indeed the two cyclic intervals centered at 0 and `−v−h` can leave no gap, so both separations are at most `2v+1`. For 2 take `h=2`: the intervals lie within `[−2v−2,v]`, so `m≤3v+3` is necessary.

**Theorem.** Each of the following sets of primes `X<p≤2X`, `p≡1 (8)` has size `≍X/log^(3/2) X` as X grows:

* The primes p for which there is **no pair** `(R,q)` with `R≡3 (4)` positive and q prime such that the row admits a Y payment, `v=ν_q(N)≥2`, and either `m=ord_R(q)≤3v+1` or the row is J-complete for q. The payment need not use that q.
* The primes p for which **no** `R∈{7,15,31,63}` with `v=ν₂(N)≥2` and the row J-complete for 2 admits a divisor `d|O` in `−⟨2⟩` paying by (2).

The first set is contained in the second. Its lower bound holds already at `p≡1 (840)` with least nonresidue exceeding any prescribed constant, and with a separate solution (1) at `R≍p` having `2^H|A` for any prescribed fixed `H≥4` (constants may depend on the requests). Thus this obstruction cannot dismiss long-order repeats. Even a high power of 2 in a paying row need not put 2 in the short-order regime. For each `v≥2` the first exclusion also implies `ord_R(q^a)>3⌊v/a⌋` on paying rows for all `1≤a≤v`, since `ord_R q≤a ord_R(q^a)`.

**Sharp cutoff.** Replacing `3v+1` in the first bullet by `3v+2` costs only `O(X/log² X)` exceptions, even just asking for a repeated 2 at that order cutoff (dropping the completeness alternative). In fact the lower examples for the first bullet can additionally be required to have a repeated 2 paying at **exactly** `m=3v+2`, `R=23`. Thus even the minimum of `m−3v` among marked repeats, or among any payments with `v≥2`, can equal two. Sharpness means this attainment and the order drop, not a matching lower bound for the `3v+2` exceptional set.

**Upper bound for the second set.** At every p there is a complete row for 2, as follows:

|p|R|m|v|
|---|---:|---:|---:|
|`9 (16)`|7|3|≥2|
|`17 (32)`|15|4|≥3|
|`33 (64)`|31|5|≥4|
|`1 (64)`|63|6|≥4|

Check (3) directly: for `v=2` use `J={±2}`, for `v=3` use `J={±1,±2,±3}`, and for `v≥4` the whole interval.

**Fixed-row estimate.** At any of the fixed rows with `v≥2` a divisor `d|O` with `d≡−1/4 (R)` pays a repeated 2 via `w=4d` (on a complete row this is in (2)). For `b=1,2`, simultaneous absence of such a d on all b distinct fixed rows with `v≥2` costs `O(X/L^(1+b/2))` primes for `L=log X`. Indeed on each row take the subgroup of `G=(ℤ/R)^×` generated by classes occurring at least `|G|` times among the distinct prime factors of O. Every element of that subgroup is realized by a squarefree divisor made from those classes alone. The subgroup therefore does not contain the target `−1/4`. At index two there can be **no** outside factor, since that factor times such a divisor would hit the target. At index ≥3 there are fewer than `|G|²` distinct outside factors.

For each candidate choice of subgroups sieve integers p through `X^.005`, using primes above 1000 (all rows used here are ≤455). Always forbid 0, and on each row for primes outside the subgroup forbid `−1/R` (the condition of dividing O); at index ≥3 independently impose this restriction with probability `.9`. All forbidden classes are distinct. Every p under consideration survives with probability bounded below by a positive constant. The uniform upper sieve costs `≪X∏_l(1−ν_l/l)` for `1≤ν_l≤3` forbidden classes (e.g. [EXTREME §6](../z80/EXTREME.md), (3) and its proof, with its negligible remainder). Averaging the product and using Mertens in fixed progressions gives the claimed bound since the extra dimension per row is `1/2` or at least `.9·2/3`. With `b=1` this proves the second bullet's upper bound.

For the raised cutoff, take these pairs `(R,m)`; both labels in each row have `v≥2`, `m≤3v+2`, by direct substitution:

|p|first|second|
|---|---|---|
|`1 (16)`|`(15,4)`|`(31,5)`|
|`25 (32)`|`(7,3)`|`(23,11)`|
|`9 (64)`|`(7,3)`|`(455,12)`|
|`41 (64)`|`(7,3)`|`(39,12)`|

Thus `b=2` proves the `O(X/log² X)` claim. The lower construction below has `p≡57 (64)` and no payment at 7. Hence except for this smaller error it admits the indicated repeat at 23, where `v=3` and `m=11`. Only the lower bound addresses a search over all labels.

## 2. Local obstruction at every small odd prime

For the lower bound choose B sufficiently large and s a sufficiently large multiple of 3, in particular `s>11`. Start with the progression

    p≡1 (q^s)  at every odd prime q≤B,      p≡−7+2^s (2^(s+1)).        (5)

For odd `q≤B` and `2≤v≤1.05s`, we claim that **neither** short order `m≤3v+1` **nor** completeness is possible, regardless of payment.

Put `e=min(s,v)`, `Q=q^e`. Then `R=aQ−1` with **a even**, so `m>e`. Write

    q^m−1=(aQ−1)(bQ+1).

Here `b≥1` since `aQ` is even. Thus `m>2e` and `a≡b mod Q`; a=b is impossible by parity of `q^m`. Let `z=min(a,b)`, `|a−b|=cQ`. Then

    q^(m−2e)=z²+c(zQ±1),

with the minus sign when `a=z`. In particular `m≥3e`. Suppose first `v=e` and `m≤3e+1`. Then `cz≤q` since `cz(Q−1)≤qQ`. Also `Q|z²±c`. For plus this is impossible: at `z<q` the positive number is below `q²`, while `z=q` gives `q²+1`. For minus, `|z²−c|<q²`, so `z²=c` and `z³=q^(m−3e)`, impossible since `z=a` is even. If `v>e=s`, even `m≤3.3s` is impossible: then `cz≤2Q^.3`, so `|z²±c|<Q` and the same zero case is impossible. In both cases `m>3v+1`.

By (4), completeness now needs `1≤h≤v+1` with `R|q^h−4`. At `h≤e` this fails by size. Otherwise the quotient is positive, odd and `≡4 mod Q`, but smaller than Q since `h≤2e` and `R≥2Q−1`. This proves the claim.

## 3. Local obstruction at 2

Write `E=v+2=ν₂(pR+1)`, `e=min(s,E)`, `Q=2^e`. For `2≤v≤1.05s`, by (5) we have `7R≡1 mod Q`. We show

    m≤3v+3   ⇒   (R,v,m)=(7,2,3) or (23,3,11).                     (6)

For `4≤e≤11` one has `E=e=ν₂(7R−1)` and `m≤30`. Trial division of all `2^j−1`, `1≤j≤30`, filtering divisors `R≡3 (4)` by this e range and `j≤3e−3`, gives exactly `(R,e,j)=(7,4,3),(7,4,6),(7,4,9),(23,5,11)`; this includes multiples of the order. Replay [the finite step](../../scripts/z136_twine.py) with `uv run --offline --no-project python -B scripts/z136_twine.py`.

Suppose `e≥12`. Write `7R=1+aQ`. If `m<e` then `(2^m−1)/R<7/2` is `−7 mod 2^m`, impossible since `R>8`. Thus

    2^m−1=R(bQ−7),       7·2^(m−e)=abQ+b−7a,        a,b≥1.           (7)

In particular `m≥2e−3`; if `m<2e` then `ab≤3`, so the nonzero `b−7a` has magnitude ≤20 yet is divisible by `2^(e−3)`. Hence `m≥2e` and `b−7a=cQ` for a signed integer c. If `c=0`, then `2^m=(aQ)²`, impossible as no power of 2 is −1 modulo 7.

First take `E≤s`, so `m≤3e−3`. Then `ab≤(7/8) Q²/(Q−7)<Q`. Consequently `c<0`, and with `C=−c` we have `Cb<7ab/Q<7`. Substitution gives

    49·2^(m−2e)=CbQ+b²−7C.                                         (8)

The right side is at least `Q−7`, giving `m−2e≥e−6`. But `0<|b²−7C|≤42` since `Cb≤6`, so divisibility by `2^(e−6)` fails.

For `E>s` we have `e=s`, `m≤3.3e` and `ab≪Q^1.3` by (7). If `c>0`, then `ac≪Q^.3` and

    7·2^(m−2e)=acQ+7a²+c.

Here `m−2e≥e−2`, yet `0<7a²+c=o(Q)`, impossible. If `c<0`, then `Cb≪Q^.3` and (8) again gives `m−2e≥e−6`, so `b²−7C=o(Q)` must be zero. Thus `b=7u`, `C=7u²`, `2^(m−3e)=u³` and

    7R=1+uQ+u²Q².

By (5) and `E>s`, `ν₂(7R−1)=s`, so u is odd and must equal 1. But `3|s` gives `Q≡1 mod 7`. This proves (6).

At 23 we have `11>3v+1`; (3) misses exactly exponents 0 and 6 since the two sets are `J` and `J−5` mod 11 at `v=3`. This is where **requiring the repeat** matters: allowing the unmarked digit 0 fills both holes. Thus only R=7 needs to be shut for the dyadic part of the stated theorem.

## 4. Suppressing all payments at 7

Pick a fixed prime `f>B`, `f≡7 mod 2^(H+2)` by Dirichlet, require `s>H+2`, and add `p≡−1 mod f` to (5). Let `W=2^(s+1) f ∏_{3≤q≤B} q^s` with prime indices, so we have one reduced progression. On this progression

    T=(7p+1)/16

is odd, `gcd(T,W)=1` and `(T/7)=+1` in Legendre notation. Require every prime of T to have symbol + at 7. Then **no** payment at 7 exists, since `N=4T` there and 2 also has symbol +.

For `L=log X` define

    V₀ = X/(φ(W)L) · √(log B / L).

There are `≫V₀` such primes in `(X,2X]`, with an absolute lower constant, for each fixed choice of the parameters and X sufficiently large depending on them. We give details since uniformity of the **constant**, not of the onset, matters for deleting the remaining orders. This is the semilinear sieve with tail switch of [SEEDS §4](../z108/SEEDS.md) for a single different affine form.

Put `a=1/2−δ` with small fixed positive δ. Sieve the primes p in the progression against each prime `l≤X^a`, `l∤W`, with `(l/7)=−1`. This forbids the single reduced class `−1/7 mod l` with density `1/(l−1)`. The product is `≍√(log B/L)` by fixed-progression Mertens (removing f costs only a bounded factor); the dimension-one-half upper condition on subinterval products follows by the same estimate, since deleting primes can only decrease the inverse products. At level `X^(1/2−δ/2)` the lower semilinear sieve gives `≫√δ V₀`, as the lower function at `(1/2−δ/2)/a` is `≫√δ` near one. The progression remainders summed over the level are `O_{W,δ,A}(X/L^A)` for every fixed A by Bombieri–Vinogradov: each squarefree sieve modulus d contributes a single reduced class modulo `Wd` by CRT, its density relative to the original progression is `1/φ(d)`, and `Wd≤W X^(1/2−δ/2)≤X^(1/2−δ/4)` eventually. Here and below one may use the prime-counting version with logarithmic integral main term.

If any bad primes remain in T, there are exactly two counted with multiplicity, by `(T/7)=+1` and size. Write `T=u r t` with r,t bad primes `≥X^a` and u supported on primes `>B` of symbol +. Thus `u≤X^(2δ)` since `T<X` for large X. For fixed u,r the progression on p gives one class on t modulo `7W/16` by `16urt=7p+1` and coprimality. Sieve t and `p=(16urt−1)/7` for primes: away from W and ur the two forbidden classes are distinct. The interval upper sieve gives at most

    ≪ X/(Wur) (log B/L)² ∏_{l|ur prime}(1+C/l)

candidates. Indeed the scale `X/(Wur)` is `≫_W X^a` when nonempty, and sifting through `X^.01` suffices, omitting primes of W and ur and using Mertens. This includes `r=t`. The r harmonic sum through `X^(1−a)` costs `O(δ)` and the weighted u harmonic sum costs `O(√(δL/log B))` by the Euler product for the split primes. Since `W/φ(W)≍log B`, the tail is `O(δ^(3/2) V₀)`. Choosing δ small proves the lower estimate.

We also need the following upper estimate. For `q^v≤X^.1`, fixing `q^v|pR+1` for any pair with `(q,R)=1` costs at most

    ≪ V₀ · gcd(W,q^v)/q^v                                           (9)

primes satisfying the progression and support condition. If compatible, this is one class modulo `lcm(W,q^v)`. Sieve the integers therein against `p≡0` and also against `p≡−1/7` at bad primes, through `X^.01`, omitting primes of W and q. The bound is the interval scale times `O((log B/L)^(3/2))` by the same upper sieve; the scale is `≫_W X^.9`. This gives (9), with absolute constant. Using `q^v|pR+1` instead of `4q^v|pR+1` even at 2 only enlarges the count.

## 5. All remaining q, v, R together

Both tests in the first bullet of §1 require `m≤4v+2`. For each q,v the number of candidate R is thus at most

    ∑_{j≤4v+2} τ(q^j−1) ≪ q^(.005v),                               (10)

by the ordinary divisor bound with sufficiently small fixed exponent. This counts arbitrary divisors including composite R; no upper bound for R was used.

For `q^v≤X^.1` apply (9). After §§2–4 it suffices to discard all such rows with `q>B` or `v>1.05s`. For `q>B` the total cost divided by `V₀` is

    ≪ ∑_{q>B} ∑_{v≥2} q^(−.995v) + f ∑_{v≥2} f^(−.995v) = o(1)    (B→∞).

For `q≤B` and `v>1.05s` it is `≪∑_{q≤B}∑_{v>1.05s} q^(s+1−.995v)=o(1)` as s grows. Choose B large first, s sufficiently large, and then let X grow. We retain a fixed fraction of §4's lower bound.

For the remaining tail it is important to use **payment**, not just (10). In (1), put `k=4AUt−p`; then

    kR=4AU²+1,          kV=pU+t,         0<k<p.                      (11)

The upper bound follows from `4AU(V−U)>2`. Also `k=4AUt−p≡3 (4)`, so `k≥3`. In particular `AUt≍X`, `R≪X²`, `N≪X³`, `V≪X²`, `p∤AUV` and `gcd(U,t)=1`. Consequently `q^v≪X³`. For `q^v>X^.1`, `q≤X^.9`, use (10) times the integer count `O(X/q^v+1)` per R. The first term totals `≪X^(1−.04)`, since `∑_{q,v≥2} q^(−.595v)` converges (q prime, `v≥2`). The 1 term totals `≪ X^(.9+.015) log X`. Both are negligible.

**Very large q.** Suppose `q>X^.9` and `q²|AUV`. Since `AU≪X` and `(U,V)=1`, either `q²|V` or q divides both A and V. In the latter case `Ut≪X^.1`, `k≪X^.2` by (11), and `q|kU−t` by `p≡−k (q)`. Thus `kU=t` by size. Then `U=1` by coprimality, `t=k`, and `p=k(4A−1)`, impossible since `1<k<p`.

If `V=q²h` then `kAth≪X^.2` by (11), and

    (8AtU−k)² − 16Atkh q² = k²−16At² ≠ 0.                           (12)

The right side is odd. There are `O(X^.2 log³ X)` choices of `k,A,t,h` and `X^o(1)` possibilities for the two variables U,q per choice, with p then fixed. Indeed the coefficients, unknowns and nonzero norm have polynomial size. For square coefficient of `q²` factor over the integers. Otherwise in the real quadratic field the algebraic integer on the left before taking the norm generates an ideal dividing the rational norm ideal, with at most `τ(|k²−16At²|)²` ideal choices by prime ideal factorization. Generators of one ideal differ by a unit, and both embeddings have magnitudes between reciprocal polynomial and polynomial by the nonzero norm. Thus there are `O(log X)` choices per ideal: nontrivial unit magnitudes above one are bounded away from one uniformly by integral trace and norm `±1`. No uniform regulator estimate or squarefree assumption on `16Atkh` is needed. This finishes the tail and the first bullet's exclusion.

Finally put `V=(p+1)/f`, `R=V+1`, `U=t=1`, `A=(p+f)/4`. These really give (1), with `2^H|A` by (5) and the f choice. Thus the selected p has a repeated 2 by §0 (`w=V`), and the short-order exclusion does **not** prevent this incomplete-orbit exit. Its common gcd A is even, so the solution also halves to one for `8/p` on this family. All primes in (5) with the f condition are `1 mod 840` and have least nonresidue `>B` by reciprocity. This proves §1.

**Gap at prescribed p.** The short-order idea fails even if the entire Y budget is made available at each of its rows. Conversely at any prime in scope the first table in §1 gives a complete row for 2 among four labels, but that row need not have an actual complementary pair meeting the coset. At larger orders one can still use (2) at particular exponents, or two genuinely different q-free divisors with opposite orientations, or change face. I cannot force one such payment by extremizing the order m or the available exponent v; the lower construction varies p only to disprove that method of supply.
