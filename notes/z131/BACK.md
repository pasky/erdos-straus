# BACK — exact backward locks on a rational residue

## §0

Result: At large levels with a short **nonintegral** negative residue of p, two divisor tests give the minimum and the largest available credit (in the divisibility order), or exclude every cheap lift. Every Type I entry supplies a Type II entry, necessarily no cheaper. In the linear reversal of §2, **any** cheap lift requires a ★ word at 4p.

Label: PROVED (elementary) for §1 and the divisor calculations and implications in §2. Comments on sampling and limits of the method are Assessment.

Scope: A reverse test on the specified levels at primes `p≡1 (4)`, `p>2^40`; cheap means debt `≤2P` with `P=p^.05`. No supply of linked levels. Neither two successive whole-debt drops nor ES at every hard prime is proved.

Review: Cross-lab Opus, both ACCEPT-WITH-FIXES. [A](../../data/z131/xreview/REVIEW_BACK_OPUS.md) `811985da2` checked §1 and (3)–(4) at `17efde840` by hand, replayed the FAN lifts, 184 levels under (1), 551 relaxed levels and 28,815 §2 instances; A caught the vacuous I competitor in §2. [B](../../data/z131/xreview/REVIEW_BACK_OPUSB.md) `983d2a5d0` at `6cf3a9682` checked §1 including the global check and the revised §2 divisor tests by hand; replays included 1,832 equality cases, exhaustive cheap lifts at all three FAN levels, the global check at primes `1 mod 4` below 1200 through debt 40 and 39,952 small §2 levels (divisor algebra only). Neither reviewed a supply theorem or priority. Fixes below not separately reviewed.

Triage: NULL (partial inversion).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No supply claimed. A launch using [SIGN](../z129/SIGN.md) would require a prime 3 mod 4 split for −p, impossible at an odd unit square.|
|F2 numerator eight|The coefficient 4 is used in both tests, including the 2-part of the second. No result for 8/131 or 8/241.|
|F3 composites|We use `(p,k)=1` at the given prime; no positivity statement at 4545.|
|F4 restricted|The calculation allows either type, with no requirement of ★, López or II₁ and no prediction of restricted success at 409, 2521 or 3361.|

Everything is pointwise, including near squares. The search over **actual divisors** in §2 still has moving moduli; there is no inference of occurrence from local signs or a large supply of roots.

## 1. Two possible small minima, with a forced order

Take p prime, `p≡1 (4)`, `p>2^40`. At a direct `k≡3 mod 4`, `0<k<p`, `x=(p+k)/4`, use [CHARGE](../z129/CHARGE.md) §1 with both types and unrestricted credits. Write

    x=G d v,    u=d h,    (v,h)=1,    k|T+4G u²,    T=1 (I) or p (II).

These are exactly the lifts of credit `Gd=x/v` and debt h. The coefficient need not be squarefree. Suppose

    k≥p^.9,    1≤a≤P,    1<c≤P,    (a,c)=1,    k|cp+a,    P=p^.05.      (1)

Thus `p≡−a/c mod k`. The coprimality with k of both a and c follows from (1). The integer-residue case `c=1` is deliberately omitted: the missing alternative there includes CHARGE §3's small original root.

**Test.** For a positive integer n let `s(n)` be the least r with `n|r²`, obtained by rounding the halved prime exponents up. Make the following two entries, omitting failed tests:

* I: put `I=s(ac/(ac,x))`. Require `I²|c`. Enter debt I and credit `x/a`.
* II: put `H=s(4c/(4c,a))`, `D=aH²/(4c)` and let V be the largest integer prime to H with `V²|D` (take floor-halves outside H). Put `v₀=D/(D,x)`. Require `v₀|V`. Enter debt H and credit `x/v₀`.

If no entry, every lift has debt `>2P`. Otherwise the **unrestricted** minimum is the smaller recorded debt. I always wins when present, allowing ties: `I≤√c≤H`. Each recorded credit is attained at that debt and divisible by every other credit in its type at that debt. In a tie II has full credit x. In particular these are also exact tests of whether a given previous debt can be absorbed at a cheap minimum with a strict drop: some winning credit must be a multiple of that debt and the new minimum strictly smaller.

**Proof.** The size comparisons below use `1024p^.65<p^.9≤k` and `P>4`. Every lift with `h≤2P` must satisfy one of the following **equalities**, according to its type:

    I:   c v = a d h²,           II:   4G v² c = a h².                 (2)

Indeed, multiplying the defining congruences by v gives `k|v+p d h²` in I and `k|v+d h²` in II, using `4x≡p mod k` and `p∤k`. In I, `k|cv−a d h²`. Unless the first equality in (2) holds, `max(v,d)≥k/(8P³)≥p^.75/8`. The same bound always holds in II by positivity. If v is that large, `G d²≤(x/v)²≤64p^.5`. This excludes I by the original congruence, and in II gives `k|4G d² h² c−a`; the absolute value is less than k, while equality to zero would require `c|a`. If d is that large, `Gv²≤64p^.5`. Multiplying the congruences in v by `4Gv` gives respectively

    k|4Gv²+p²h²,          k|4Gv²+p h².

Clearing c yields dividends `4Gv²c²+a²h²` and `4Gv²c−a h²`, of absolute value `<k`. This excludes I and proves the second equality. Conversely (2) suffices for the relevant congruence since all factors of x are units modulo k.

In I, `(v,h)=1` implies `h²|c`. Then `v=a n`, `d=(c/h²)n` for some positive n. Thus `ac/h²|x` is necessary, and sufficient by taking `n=1`, which maximizes credit. The condition on x means exactly `I|h`, giving the first test.

In II we must have `H|h`. Replacing h by H divides G by `(h/H)²`, an integer operation by (2) and `(h,v)=1`: `Gv²=D(h/H)²`. Increase d by that same square factor to keep x unchanged. This gives another genuine lift. At H we have `Gv²=D`; the remaining requirements are exactly `v|V` and `D/v|x`, the latter equivalent to `v₀|v`. Thus `v=v₀` maximizes credit.

Lastly `H≤2c≤2P` because `(2c)²` is a multiple of `4c`. Write `g=(a,4c)=(a,4)` and `sf(n)` for the squarefree part `s(n)²/n` (product of primes with odd exponent). Then `D=(a/g) sf(4c/g)` divides `a sf(c)` (for `g=2` the extra 2 in the squarefree part cancels g). Every I entry requires `a c/I²|x`, hence `a sf(c)|x` and `D|x`. Thus II is present with `v₀=1`, proving the order and tie claims. ∎

**Example.** At the prime p of [FAN](../z130/FAN.md) §4, take `k=(cp+a)/j`. The triples `(a,c,j)=(1,96,191),(4,7,17),(52,25,131)` give respectively `(I,H)=(2,48),(absent,7),(5,5)`. In each case `v₀=1`. These are three unrelated levels, illustrating competition, not a chain. One can check (2) at this finite p directly by the bounds above: even `1024p^.65<p^.9`.

**A global check on full credit.** Even outside (1), a Type I lift has a full-credit II counterpart: set `G′=x/G`, `d′=G`, `v′=1`, `h′=2u`; then `v′+d′h′²=1+4Gu²` is divisible by k. This always increases both price (`G′u′=2xu>Gu`) and debt (`2u>h`). Conversely a full-credit II lift has `k|1+d h²`. If h is even, I with coefficient d and root `h/2` is strictly cheaper; if `4|d`, I with coefficient `d/4` and root h is no more expensive. Thus a full-credit II minimizer over both types must have **odd** debt, and if `4|d` it cannot strictly beat I. These are minimum conditions, not claims about the existence of full credit at that minimum.

## 2. Reading a last move backwards

To seek a level in (1), choose the actual divisor `j|cp+a` with `k=(cp+a)/j` in range and `3 mod 4`; thus `j>c` and `4jx=p(j+c)+a`. This last identity checks each required credit without factoring x. For example, with `a=1`, `c=b²`, `1<b≤√P`, the I minimum is `b/r` where r is the largest divisor of b with `r²|x` (I is always present). The whole of x is available as credit at this minimum without any further lock inequality; when `(b,x)=1` the minimum equals b. But j must exceed `b²` and divide `pb²+1`. Sampling a short root relative to j as in [BIT](../z129/BIT.md) §2 does not force the needed root **below the square root** of j. In the reverse direction, one can start with this cheap endpoint but must still find an actual preceding minimum dividing x.

**The apparent linear escape.** In II write `t=(p+4Gd²b²)/k` at debt b. Since `t≡−1 mod 4Gd`, write `t=4Gdλ−1`. Then

    kλ=v+d b²,      N=4Gvλ−b²,      Nd=pλ+v,      Nk=p b²+4Gv².       (3)

Here `N>b²`. Setting `G=b` for odd squarefree `b>1` and `λ=1` looks useful: `N=b m` where `m=4v−b>b`, and one can search by the **linear** condition `m|4p+b`. But

    (4p+b)/m = 4b d−1,            not merely 3 mod 4.                (4)

Indeed `p+v=b m d`. Here is why **no change of lift at that level**, even switching types, gets around the missing factor b. Take any odd squarefree `b>1`, `m>b`, `m≡−b mod 4`, `m|4p+b`. Set

    v=(m+b)/4,   A=(p+v)/m,   x=A v,   k=4x−p=v+A b.

The integer A exists since m is odd and `4(p+v)=4p+b+m`. Assume `4v²,b≤P`. Then `m k=pb+4v²`, so `k≥p/(2√P)≥p^.9` by `m≤2√P`, and `k<p` by `m≥b+2` and `4v²≤P<2p`. Also `(v,b)=1` since `b<p` and `m|4p+b`. Thus (1) applies with `a=4v²,c=b`.

* A lift of **either** type with debt `≤2P` exists iff `b|A`. Indeed the I entry implies the II entry by §1, so only the II test is needed for existence. Here `H=b`, `D=b v²`, `V=v`; thus `v₀|V ⟺ D|xV ⟺ D/V|x`, i.e. `b v|A v`.
* If `b|A`, (4) holds with `d=A/b`. Now `p=bmd−v`, so `(v,d)|p` and hence `(v,d)=1` since `1<v<p`. The I test would require `I=1` by `I²|b`, hence `4v²b|x=bdv`, or `4v|d`, impossible. Thus `(G,d,h)=(b,A/b,b)` attains the **unrestricted minimum debt b**. It also attains the maximal credit `x/v₀=bd` at that minimum, since `v₀=v/(v,d)=v`.

Equation (4) is precisely a ★ word **at 4p**, namely `4p=4d b m−b−m`. If `4|d`, putting `e=d/4` gives a Type II solution at p on a different level (`4bme−p=v`):

    4/p = 1/(bme) + 1/(4pme) + 1/(4pbe).

**Assessment.** Backward square cancellation has restored a tied divisor, not an unrestricted linear-remainder problem. There is no reason here to discard the factor b in (4), force `4|d`, or infer an integral solution from the word at 4p in general. I found no argument supplying two successive whole-debt drops by these reversals.
