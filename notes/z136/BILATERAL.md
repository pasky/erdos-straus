# BILATERAL — the sharp asymptotic ceiling for one integral root on Y

## §0

Result: An actual single integral root on Y, even with arbitrary rational reserve, is equivalent to a cubic divisor test at a square shift. Its label satisfies `R ≪ p⁶/ℓ²`, ℓ the least nonresidue. On the hard classes the sharp limsup of the largest such `R/p⁶` is `1/484`. For sufficiently large p, above `p^5.9` any such row has at most two different oriented one-sided words, and if two then their product is exactly `4N`; this happens infinitely often.

Label: PROVED elementary (including the valuation and quadratic reciprocity steps), Dirichlet for infinitely many examples, fixed-AP PNT and reciprocal divergence for the quantile observation. Internal, no priority claim.

Scope: A one-sided word may overdraw one end, not both. This tests single integral roots, not pairs, polynomial height of genuinely fractional roots or the existence of solutions at arbitrary p. The large-label examples **cannot** pay there. No exceptional-set claim for ES.

Review: Independent hostile cross-lab [Opus ACCEPT-WITH-FIXES](../../data/z136/xreview/REVIEW_BILATERAL_OPUS.md) `9a03c4e3b` on `0a84d013d`, §§0–3 by hand, (2) also by enumeration at p=5,13,17,37; checked the C=11,23 examples and WEDGE rows. Not an asymptotic numerical check, reproof of cited results or priority search. Clarifications below not separately audited.

Triage: BARRIER-SCOPED (compare LADDER and PORCH).

STATUS delta: none.

## 1. The square shift

Fix a prime `p≡1 (4)`. On Y use `R>0, R≡3 (4)`, `N=(pR+1)/4`. For a positive reduced fraction w let B be the product of its numerator and denominator. A payment `w≡−1 mod R, B(w)|N` gives the three denominators `pN, N(1+w)/R, N(1+1/w)/R`. The other two entries are integral because both sides of w divide N. A **one-sided word** here instead requires only

    w=U/V≡−1 mod R,       U|N²,   V|N,   (U,V)=1.

This orientation matters. It is exactly the output `w=r²/M` of one integral root `r≥1` with positive rational reserve M, `r²≡−M mod R`, `r B(M)|N`. Indeed one direction follows by valuations. In the other take `r=U/(U,N)`, `f=U/r²`, `e=V`, `M=e/f`. Then `r,f` are integral, `fr=(U,N)`, and `efr|N`. In this normalization `r=1` means payment. We do not exclude 1 in our upper bounds. By contrast allowing both sides to use `N²` is the arbitrary rational one-root problem of [LADDER](../z135/LADDER.md) §6 and [PORCH](PORCH.md) §§1–2 (pin `48ff1204b`), with arbitrarily late labels even at fixed p. The one-root condition is **not** the cap-one test of [CAP_ZERO](../z81/CAP_ZERO.md) §6, despite a sixth-power cutoff there too.

**Exact test.** Take any positive integers

    C≡3 mod 4,    (C,p)=1,    T=(p²+C)/4,    k|T³,    C|p³+4k.       (1)

Write `K=4k, K′=16T³/k`; then `K K′=(p²+C)³`. All pairs (label, oriented one-sided word), with possible duplication, are precisely

    C² R = K+K′+2p³+3Cp,              w+1 = R C T/(pT+k).             (2)

Start with a word in the normalization above and write

    N=D e f r,               R t=e+f r².

The next elimination is [WEDGE](../z135/WEDGE.md) §§1,4, without its switch, oddness or nontriviality assumptions. Multiplying the two formulas by 4 and p respectively and comparing gives

    u=4Det−pr=(pe+t)/(fr)>0,         C=4Dftu−p²,
    C e=pt+fu²,                      C r=pu+4Dt².                    (3)

In particular C is positive. Since `p∤N`, we have `p∤e f r D`. Also `p∤t` unless `p|u`; in that case (3) and `Rt=e+fr²` allow a p-factor in t a priori. We deal with this possibility below. Put `T=Dftu`, `k=D f² u³`. Then `k/T=fu²/t`. Expanding `C²(e+fr²)/t` gives exactly (2), and `w+1=tR/e` gives the second identity. The identities

    p³+4k=C(4Dfu e−p),              p³+16T³/k=C(4Dfrt−p)             (4)

follow by substitution.

**The p-factor check.** If `p|t` then `p|u` and `p²|C`. In fact `(t,e f r)=1` by the normalized split but this does not exclude p. Instead `p|t` gives `p|e+fr²`, hence `(ef/p)=1` since `p≡1 (4)`. On the other hand `(ef/R)=−1` from `e+fr²≡0 mod R`, and `(ef/R)=(ef/p)`: for each odd prime l of N, `(l/R)=(−R/l)=(p/l)=(l/p)` since `pR≡−1 mod l`. For `2|N`, `R≡−1/p mod 8` gives `(2/R)=(2/p)`. Thus `p∤t`, so `p∤uC`. Thus the case `p|t` has been excluded separately, without assuming the quotient t is small.

Conversely, from (1) write `T=D f t u`, `k=D f² u³`. At each prime of multiplicity j in T allocate j slots of weights 0,1,2,3 to t,D,f,u respectively; every exponent from 0 to `3j` is possible. Since `(C,2T)=1` and `4k=4T f u²/t`, (1) gives `C|pt+fu²`. It also gives `C|pu+4Dt²` on multiplying this last expression by fu and using `4T≡p² mod C`. Define e,r by (3); both are positive integers. Directly `fru=pe+t`, `4Det=pr+u`, so

    p(e+fr²)=t(4Defr−1).

Now `p∤t` because `p∤T`. Thus `R=(4Defr−1)/p` is integral and `3 mod 4`. The root r with reserve `e/f` is funded before any cancellations. This proves (2) in both directions. No coprimality in allocating the slots was needed.

In particular a fixed trial C needs one signed representative of `−p mod C` on T with exponents between `−v_l(T)` and `2v_l(T)`: this is `k/T`. The asymmetry is real; permitting arbitrary signs up to twice the valuation is not the stated criterion. If the representative is obtained, it is still necessary to reduce w and test its cost in N. The switch of WEDGE imposes additional conditions.

## 2. A sharp ceiling

For every such label,

    R ≪ p⁶/ℓ²,                  ℓ the least quadratic nonresidue mod p.

Indeed every prime of T has Jacobi symbol +1 at C: for odd primes of T use `−C≡p²` there, and at 2 use `C≡7 mod 8` when T is even. By (1), `(p/C)=−1`, hence `(C/p)=−1` and `C≥ℓ`. For `C≥4p³`, (4) or simply the congruence and `K K′≡p⁶ mod C` give `K,K′≥C−p³`. Their sum is at most

    C−p³ + (p²+C)³/(C−p³),

by convexity. Then (2) gives `R<3` for `p≥5`, impossible. In the remaining range `p²<C<4p³` use `K,K′≥4` in (2) to get `R≪C≪p³`. For `C≤p²`, the same argument gives `R≪p⁶/C²`, proving the claim.

**Large rows are rigid.** Suppose `R≥p^5.9` and p is sufficiently large (effective). The threshold is deliberately asymptotic: as shown below it needs `mC²≤(1+o(1))p^.1`, with `mC²≥484` on the hard classes. The small examples in the review check identities, not this range. Put `m=min(K,K′)`, so

    C² R = (p²+C)³/m + m + 2p³ + 3Cp.                                (5)

We have `C≤p²` and `m≤(p²+C)^{3/2}`, hence `A=mC²≪p^.1`. In fact

    A R = (p²+C)³ + m(m+2p³+3Cp).

For fixed p,R this determines A uniquely: `A−p⁶/R=o(1)` uniformly by the size bounds. It also determines C, since after subtracting `p⁶` and dividing by `3p⁴` the result is `C+o(1)`. Hence it determines m. There are at most two values of k, interchanging K and K′, and therefore at most two words. If both occur their product is `4N`: for `z=(p+k/T)/C` and its mate z′ put `k′=4T³/k`. Equations (2) give

    z+z′=(CR−p)/(4T),       zz′=N/T,
    (R/z−1)(R/z′−1)=1+pR.

In particular this is a restriction on the words, not just on a choice of reserve for a given root.

**Sharpness on the six hard classes** `1,121,169,289,361,529 mod 840`. Here `ℓ≥11`, hence `A≥484`. If `M(p)` is the maximum one-sided Y label (zero for the empty set), then

    limsup M(p)/p⁶ = 1/484.

The upper bound follows from (5), since smaller labels have vanishing ratio. For the lower bound take `p≡1 mod 840`, `p≡6 mod 11`, `C=11`, `k=1`. This gives (1) and `A=484` for large p. The ratio tends to `1/484` **from above** by (5); the limsup is not a pointwise upper bound (e.g. at 3361). CRT gives the same limsup in each hard class separately. In (3) one may take `D=f=u=1,t=T`, so even a rational reserve is not needed (the reserve is an integer). The two-word bound is attained as well: take `C=23`, `p≡1 mod 840`, `p³≡−16 mod 23`, one reduced class since cubing is bijective. Now `T` is even and `k=4` and `k′=T³` both work; (2) gives distinct words at the same R. Both examples occur infinitely often by Dirichlet. In the second, `A=8464` for large p, so the two-word example lies in the rigidity range eventually, not at p=2521. At these labels no payment at all is possible: a reduced payment with `V<U` and `N=GUV` would give `R≤U+V<2U`, `4GV²≡−1 mod R` and `2GV<p+1`, hence `R≤p²+1`.

## 3. What is and is not supplied

The order `p⁶` is typical in the quantile sense, not a uniform lower bound. For each fixed prime `l≡11 mod 12` above 7 there is a unique reduced class `p³≡−4 mod l`. Thus `C=l, k=1` works on a fraction `1/(l−1)` of primes in any fixed hard class. These events are independent in limiting density for any **finite** list by CRT and fixed-AP PNT. Since their probabilities have divergent sum, for any η>0 a finite list already gives `M(p)≥c_η p⁶` with lower relative density at least `1−η`, with `c_η>0`. Conversely imposing that every prime up to any fixed bound is a square at p is possible on a positive proportion within `1 mod 840` by CRT; the ℓ-bound makes the ratio arbitrarily small. Neither observation forces even one integral root at a prescribed prime.

F1: at an odd square coprime to R the negative Jacobi sign in §1 is impossible. F2: the shift `(p²+C)/4` and the identities use four; no common parity of the denominators is inferred and no solution at numerator eight is predicted for 131 or 241. F3: no claim for composites such as 4545. F4: neither ★ nor an exceptional one-leg branch is presumed at 409,2521,3361. The test applies without a distance-from-square assumption. This is a restriction on one approach to finding a solution, not on ES itself.
