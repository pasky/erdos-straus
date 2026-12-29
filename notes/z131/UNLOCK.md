# UNLOCK — a two-label payment family and a separate `p+16` obstruction

## §0

Result: An anti-diagonal change of **both** labels produces a second debt two that pays by [SMALL](SMALL.md), including arbitrarily deep noninitial payments, on an integer family reaching 1 modulo every fixed M. Separately, at infinitely many primes `p≡1 mod M`, **every** divisor `r≡3 mod 4` of `p+16` gives exact minimum debt two at direct r and no payment retaining `p(r+1)/4`. These include the least nonresidue. A second debt two at another label pays, but is planted separately.

Label: §1 PROVED elementary, relative to SMALL §§1,4–5 and the two-divisor criterion ([CHARGE](../z129/CHARGE.md) §3 / [SCARCITY](../z128/SCARCITY.md) §1); example below EVIDENCE. §§2–4 PROVED relative also to CHARGE §3, Dirichlet, quadratic reciprocity, fixed-progression PNT and Mertens, Bombieri–Vinogradov, the fundamental lemma, the semilinear sieve and the divisor bound. Adapted from [SEEDS](../z108/SEEDS.md) §§2,4–5, with §3 here at the sketch level of SEEDS §4. Ineffective here. No priority claim.

Scope: A sufficient change at a fixed input, not a proof of availability. The prime construction varies p **after** prescribing the new congruence. It is not a prime-values assertion about §1 or a solution for a general p. The obstruction is to payment retaining one of the specified denominators, not to all walks from them.

Review: Cross-lab Opus [A](../../data/z131/xreview/REVIEW_UNLOCK_OPUS.md) `2633a7ad1` and [B](../../data/z131/xreview/REVIEW_UNLOCK_OPUSB.md) `c7bdebff1`, both ACCEPT-WITH-FIXES at `1957ca0c9`. Both checked §§1–2 and §4 by hand, §3 parameters against SEEDS §4, not a reproof of the analytic inputs or CHARGE and SMALL. A replayed 29,534 relabellings, 360 integer identities, eight (5) checks and 1,038 complementary faces; B checked 5,690 complementary and 3,050 direct faces, and (5) by hand only. Neither reached the asymptotic lock regime or checked priority. Fixes below not independently re-reviewed.

Triage: METHOD-CX (all direct and complementary faces of `p+16`, completions of any type by SMALL §1), §1 NULL (partial transfer).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|An odd square plus 16 has no factor `3 mod 4`, by the two-square obstruction.|
|F2 numerator eight|The shift uses `4=2²`; no extra even multiplier or conclusion at 131,241.|
|F3 composites|The positive identity also works at composite inputs satisfying §1, not at every nonsquare. The all-faces obstruction is prime-only.|
|F4 restricted|The paid Type II triple does not require ★, López or `II₁`; no prediction of those restrictions at 409,2521,3361.|

Near squares are allowed. The extra divisor congruence is explicit: neither a splitting sign nor a count of large unpaid lifts supplies it. Compare [REMDESC](../z116/REMDESC.md) §§1,11–13 on all roles of a **different**, walk-generated list at bounded remainder, and [Z58_CONVF](../../Z58_CONVF.md) Lemma 1.5 on the ordinary `7 mod 8` exit.

## 1. A fixed-input change and an integer family

Take `p+16=qk` with `q=4λ−1, k=4μ−1`, λ,μ odd, `3≤λ<μ`. Thus `p≡1 mod 8` automatically. The old direct k has `x=(p+k)/4=kλ−4` odd and Type II lift `G=1,u=2`, debt two. At hard primes the complementary `pλ` is sterile by SMALL §5. For `0<s<μ−λ` put

    n=q+4s,    K=k−4s,    C=λ+s,    R=4[1+s(μ−λ−s)].

Then `nK=p+4R`, `X=(p+K)/4=x−s=KC−R`. In particular `R|C²` gives a direct payment, since

    4/p − 1/X − 1/(pC) = R/(pXC).

More generally, on any `p+4h²=qk` the same interpolation replaces `h²` by `h²+4s(μ−λ−s)`. Equivalently, writing `M=(q+k)/2, N=μ−λ`, one can change the representation `N²+h²=(M²−p)/4` to **any** other representation `N′²+h′²=N²+h²` with positive h′ and `N′≡N mod 2`. The new labels are `M±2N′`; when both are direct (`3 mod 4` in `(0,p)`), the new debt with coefficient one at `K=M+2N′` is `h′/gcd(h′,(M−2N′+1)/4)` since `X=KC−h′²` and `(K,h′)=1` at a prime. In particular swapping h and N is allowed at `p≡1 mod 8` if `N≠0` and the labels are direct. This does not force a smaller debt.

**A second two, not paid by the `R|C²` test at X.** Suppose `s` is even,

    1+s(μ−λ−s)=U²,         C=U L,          U,L odd.

Then `X=U(KL−4U)` with odd parenthesis, so `u=2U` gives exact debt two. At primes this is SMALL's input with `d=U, λ_new=L`. Choose any positive odd a and any positive **even** depth j. Start `(L,m)=(1,0)`, repeat j times

    m ← m+aL,      L ← L+4m     (new m),       then set U=m+aL at the end.       (1)

Thus `U,L` are odd and `a|U`. The final update gives `m<L/4`, hence `a=⌊U/L⌋`, and unimodularity gives `J=(U,L)=(m,L)=1`. SMALL (10) at `G=J=1` gives `4U²−a n=aL²`. Now the direct payment test above at X fails (`R=4U²`, C odd), but at `X−a` it succeeds: replace K by `K−4a`, R by `aL²`. Explicitly `K−4a=(p+4aL²)/n>0` and `W=(p(U/a)+L)/n` is integral, with

    4/p = 1/(X−a) + 1/(pUL) + 1/(pUW),      X−a=aLW.                  (2)

Indeed multiply `p+4aL²` by `U/a` modulo n. The identity itself needs no primality; we do **not** claim sterility of X just from the odd C.

**Realization without a progression for the cofactor.** For any (1), take `s` even with `b=(U²−1)/s` a positive even integer, `s≤UL−3`. Set

    λ=UL−s,    μ=UL+b,    p=(4λ−1)(4μ−1)−16.                          (3)

Then §1 applies identically. Even requiring a and j arbitrarily large, these positive integers reach `1 mod M` for every fixed M. Choose s positive with `s≡−2/5` on the prime-power components of `2M` away from 5, and `s≡−2/3` on its 5-part. Choose a arbitrarily large, `−1 mod` the prime-power components of `2Ms` away from 5 and `+1` on its 5-part. Take j an arbitrarily large even multiple of the order of the unimodular update in (1) modulo `2Ms`. Thus `L≡1`, `U≡a mod 2Ms`, `b≡0 mod 2M`. On the respective components of `2M`, (3) gives `9+20s` or `−7−12s`, both `1`. Immediately no fixed finite congruence menu missing 1 at its combined modulus covers this family. The construction couples j to the modulus by the order condition above and can produce astronomically large integers. With unbounded depth this says nothing against polynomial-identity obstructions. No claim that (3) has infinitely many prime values.

**Example (EVIDENCE, review A §2 and author replay).** `a=1,j=2,s=2` gives `U=35,L=29,b=612,q=4051,k=6507`, hence `p=26359841` (prime by trial division through 5134, `641 mod 840`, not hard). At `x=6591587`, `pλ=1013p` and `X=6591585` no completion exists: for each denominator t reduce `4/p−1/t=f/g` and enumerate `i|g, l|(g/i)`; none has `f|i+l`. But (2) gives `4/p=1/6591584+1/(1015p)+1/(7955360p)`.

## 2. A prime obstruction and a separately prescribed exit

**Theorem.** For every fixed M, every positive even depth j and arbitrarily large odd a (selected below), there are infinitely many hard primes p with `p≡1 mod M` such that:

* The least quadratic nonresidue of p, q, is a prime `3 mod 8` dividing `p+16`. Every divisor `r≡3 mod 4` of `p+16` is `3 mod 8`.
* For **every** such r there is no ES solution retaining either `(p+r)/4` or `p(r+1)/4`. At direct r the minimum debt over both types, all lifts and all credits is exactly two, with `G=1,u=2`. Indeed r and its complement are direct for large p (both `3 mod 4`), x is odd, and debt one would pay by the two-divisor criterion.
* With (1), `n=4UL−1` is not a divisor of `p+16`. At `K=(p+16U²)/n` the minimum debt is exactly two, attained by `G=1,u=2U`. The payment (2) retains `pUL` and changes X to `X−a`.

The last assertion transplants SMALL §5's “every depth” construction at `G=1` with general a, using divisibility of a instead of `210|G` for coprimality. It uses only a **planted** `p≡−16U² mod n`, not (3). Equivalently, from any factorization `p+16=qk`, write `n=q+4s`, `k=n+4b`. The exact tie for this exit is `s b≡U²−1 mod n` since `qk=n(n+4b−4s)−16sb`. In (3) this is equality. Here we pay for the tie by varying p. The all-faces assertion is stronger than excluding the ordinary `7 mod 8` divisor: it includes every other way of completing those direct denominators. It excludes neither other Type I slots nor other labels.

SEEDS §2 already obtains direct q-face sterility at a least nonresidue. Here we impose `q|p+16` as well, closing its complementary face, and include **all** such r together by the large-r count below, including composite r. This is an infinitude result with prescriptions, not a claim that the obstruction is rare (see review B's small-prime replay).

**Preparation.** Enlarge M by `840·17²·27`. Choose a sufficiently large prime `q≡3 mod 8`, `q≡1 mod` the odd part of M, by Dirichlet. All constants in the final choice of q below are absolute. Put `A=17q`. We shall arrange the following four forms to be integers, all with no prime factors through a large fixed Y:

    p,      B=(p+16)/A,     F_q=(p+q)/4,     F_A=(p+A)/36.              (4)

We also need `B≡3 mod 8`, automatic. The prescriptions modulo `17²` and 27 control forced factors: `p≡1 mod 17` forces `17|p+16`, and `p≡q≡1 mod 9` forces `9|p+A`. We need their exact valuations in (4). We choose a so that n is coprime to every prime through `100A` and every prime dividing M, and

    (n,16U²−r)=1      (r=16,q,A).                                      (5)

Indeed at any odd prime dividing n, `4UL=1` modulo that prime and `4U²=aL²` by (1). Thus `16U²=r` requires `a=r²/4` there. For each of these three r, evaluate the polynomial `n(a)` from (1) at the positive rational `r²/4`; it is positive, with denominator a power of two. Take a divisible by all odd prime factors of the three numerators, and all odd primes through `100A` or dividing M. This gives (5) since `U≡0, n≡−1` at all these primes. Take a arbitrarily large and odd.

Take fixed Y larger than n and M, and one progression `p≡c mod 𝒲` containing exactly the primes through Y in the support of 𝒲. Make 𝒲 divisible by M, n, `q`, A and 36. Prescribe

    p≡1 mod M,    p≡−16 mod q,    p≡−16U² mod n.

Use a lift mod `q²` with `q∥p+16`; `17∥p+16` and `9∥(p+A)/4` already hold at the prescribed digits since `q≡1 mod 27`. At primes dividing M, these digits make (4) units after the indicated divisions: at odd primes use `p+16≡17`, `p+q≡2`, `p+A≡18`; at 2 use `q≡A≡3 mod 8`. The n-digits are safe by (5); the q-digit gives units in both F. At each remaining odd prime through Y avoid `0,−16,−q,−A`, taking a unit square for primes below q. This is possible since primes through 7 are already handled. Enlarge valuations in 𝒲 as needed and use CRT. By reciprocity the least nonresidue is q since `p≡−16 mod q`. All choices so far are fixed before the prime-counting interval grows.

## 3. Sieve the four forms

Here are details to specify uniform constants in the deletion at q. Write `p∈(T,2T]`, `H=log T`, `0<δ<.01` small absolute, `β=δ²`, and

    𝒱 = (T/𝒲)(log Y/H)^4 β^(−5/2).

For fixed preparation and sufficiently large T there are `≫√δ 𝒱` primes in the progression with `B,F_q,F_A` free of primes `≤T^β`, and **all** primes of B `1,3 mod 8`. Constants here are absolute. We adapt [SEEDS](../z108/SEEDS.md) §4, replacing its inert class by `5,7 mod 8`, inert for `−2`.

First forbid the three classes `−16,−q,−A` on primes p at each prime `Y<l≤T^β`; above this range through `T^{1/2−δ}` forbid only `−16` at inert primes. They are distinct nonzero classes where used. By Mertens, the product of the local surviving proportions times `T/(φ(𝒲)H)` is comparable to 𝒱: the second segment contributes order `√β`. Apply the fundamental lemma in dimension three at level `T^{δ/4}` on the first segment and the semilinear sieve at level `T^{1/2−δ/2}` on the second. As in SEEDS the lower coefficient for the latter is `≫√δ` at `s=(1/2−δ/2)/(1/2−δ)` and the upper is bounded. The small-prime relative errors `O(exp(−c/δ))` are absorbed by combining the two sieves by lower times upper plus upper times lower minus upper times upper. The modulus bound `𝒲 T^{1/2−δ/4}` allows BV for the remainders with fixed divisor weights by Cauchy as there. This gives the asserted order before the tail.

Since `B≡3 mod 8`, any surviving inert factors occur in a pair. Write `B=m r t` with r,t inert primes at least `T^{1/2−δ}` (repetitions allowed), `m≤T^{2δ}` supported on split primes `>Y`. Fix m,r and count t on its class modulo `𝒲/A`, imposed by `p=A m r t−16`. Sieve the four linear forms `t,p,p+q,p+A` through `T^η` for the first two, `T^β` for the other two, with small absolute η and `β<η`. The roots above Y are distinct except at primes dividing mr, which can be discarded. The upper fundamental lemma at level `T^{1/5}` on integers in this progression gives at most

    ≪ T/(𝒲 m r) · (log Y/H)^4 β^(−2) ∏_{l|mr}(1+O(1/l)).

Indeed the progression length is `≫_𝒲 T^{1/2−δ}`, so the divisor-weighted rounding errors are absorbed. As in SEEDS, summing reciprocals of r costs `O(δ)` and the weighted reciprocal sum over m costs `O((δ H/log Y)^{1/2})` by the split-prime Euler product. That bound would not suffice here. It is essential that m is also `T^β`-rough, so use `O((δ/β)^{1/2})` by starting the product there. This gives `O(δ^{3/2} 𝒱)`, negligible for small fixed δ. Fix δ and β henceforth.

## 4. Delete every direct hit

For `r≡3 mod 4` dividing `p+16`, all its primes are now `1,3 mod 8`, hence `r≡3 mod 8`. Since 3 does not divide `p+16`, `(r+1)/4>1`, and SMALL §5 excludes every complementary payment. Write `x=(p+r)/4` (odd), so `x≡−4 mod r`. A direct completion by either type requires

    x=G d v,        v+d≡0   or   v−16d≡0 mod r                         (6)

by CHARGE §3's divisor test (`p≡−16`). We allow arbitrary positive G,d,v.

**Large r.** Even counting integers, (6) at any `r>T^β` costs `O(T^{1−β+o(1)})` inputs. Indeed `max(d,v)≥r/16` by oddness. If v is larger, `r|Gd²−4` or `r|1+4Gd²` by substituting (6) in `x≡−4`. If d is larger, `r|Gv²−4` or `r|Gv²+64`. All dividends are nonzero by oddness. Fix G and the smaller factor; their product is `O(T^{1−β})`. There are `T^{o(1)}` possible r by the divisor bound and `O(T/(G min(d,v) T^β)+1)` choices for the larger factor by (6). Summing proves the claim as `p=4Gdv−r`.

**Small r (adapting the two-class deletion of SEEDS §5).** Only `r=q,A` remain by roughness. Write `x=D F_r` with `D=1,9` respectively. The number of prime factors of `F_r` counted with multiplicity is bounded solely in terms of β. Assign them to the three slots `G,d,v` of (6), and distribute D as well. If all large factors are assigned to a single slot, (6) is impossible for q large. Indeed with all in G use `d,v≤9` and oddness; with all in v or all in d use the corresponding nonzero small dividends of the preceding paragraph, now bounded absolutely.

Otherwise call a largest prime factor P and choose another occurrence P′ assigned to a different slot. Treat them as independent variables even on repeated values. Fix the other occurrences. Modulo q their product is fixed and nonzero by `x≡−4`, while `v/d` is `−1` or 16. The two exponents in this ratio are different members of `0,−1,1`. Thus even at `r=A` we work modulo q, with at most two nonzero classes for P′ **per type**, at most four altogether. The sum of `1/P′` over `T^β<P′≤2T` in these classes costs `O_β(1/q)` by the fixed-AP PNT (T sufficiently large for q). Each other fixed prime costs `O_β(1)` in reciprocal sum.

To justify using these weights, fix `J₀=F_r/P` and count P from `p=4DJ₀P−r`. This gives one class modulo `𝒲/(4D)` since `(J₀,𝒲)=1`. Sieve P, p, `p+16` and `p+r′` where r′ is the other of `q,A`, all through `T^{β/1000}` above Y. Distinct roots hold outside primes dividing J₀. The progression has length comparable with `T/(𝒲J₀)≫_𝒲 T^β` when nonempty with `P>T^β`. The upper fundamental lemma at level `T^{β/2}` therefore gives

    ≪_β T/(𝒲J₀) · (log Y/H)^4.

Removing primes dividing J₀ changes this by a bounded factor since J₀ has boundedly many factors above `T^β`. Thus summing over the other primes, their bounded number of assignments and D allocations costs `O_β(𝒱/q)` in total. Choosing q sufficiently large leaves `≫√δ 𝒱` good primes. This is why q was made large **before** choosing the progression, not made to grow with T.

Finally `(n,p+16)=1` by (5); at K we have `X=U(KL−4U)` with odd parenthesis. As p tends to infinity for fixed n,U, both inequalities in CHARGE §3 (2) hold at this K (`R=4U²`, `X/K=O_n(1)`), locking the displayed debt two (CHARGE's debt parameter is 2). The onset here is ineffective and astronomical: already `n≥4a` with a divisible by all odd primes through `100A`. Formula (2) now pays at the changed level. ∎

The construction leaves open whether the moving tie `sb≡U²−1 mod n` or another useful replacement is ever **forced** by failure. Even sterility at every direct and complementary denominator on the `p+16` list need not prevent an actual payment elsewhere.
