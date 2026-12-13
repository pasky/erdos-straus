## §0
Result: A marked rational descent gives an exp(O(√L)) search for P hits of 5 at 17 and extends their exclusion from depth 16 to 39. Label: PROVED (descent); CERTIFIED (finite search, exact C++/C-GMP engines; independent Opus implementations, §4).
Scope: Both orientations of the specified endpoint, not the entire cylinder of any depth. No abc input to this search. Not all-depth sterility, and not ES.
Review: cross-model, `data/z99/xreview/REVIEW_DESCENT_OPUS.md` (ACCEPT) and `REVIEW_DESCENT_OPUS2.md` (CONFIRMED) on 5168d6c0c. Both verified the proof; scope of computation below.
Triage: RECORD (internal finite covering test; no priority claim)
STATUS delta: §2 item 5: at 17, 5 and 1/5 avoid P through depth 39 and Q through odd level 39 (Q unchanged). The huge gap up to the relative-to-abc ceiling in `ENDPOINT.md` is not checked.

# An integer marker in the P walk

The P obstruction in `ENDPOINT` uses **two** contacts, the congruence with the specified endpoint and a separate divisibility from `a+b`. Instead of approximating a logarithm or evaluating the abc cutoff, keep that second divisibility at every step of a rational Vieta walk. The stopping states become enumerable **independently of the depth** at fixed walk length. The earlier Q walk (`notes/z80/R17_WALK.md`) controls d; here we need to control a second parameter H as well.

## 1. Two reflections and two integer quotients

Use the P data in `ENDPOINT.md` §1 at r=17: `U=17^L, B=U/17, N=17B², m=4d`,

    mab=N+e,      e | a+b,      pa+qb=UH,       {p,q}={1,5},

where all data are positive integers and 17∤mabe. Here p,q are endpoint weights. Swap a,b and p,q if needed to start with `pa≤qb`; no ordering of a,b is required. Then `e≡3 mod 4` and

    K=16+17mH²,     e | K,     gcd(e,17H)=1.

Indeed `m(UH)²≡16ma²≡−16N mod e`; cancel the unit N. This is the P congruence (8) of `ENDPOINT`, hence also valid before using abc.

Start with `x=pa, R=B, T=1, β=p, α=q`, and write `D=β−α`. We maintain positive integers satisfying

    m x²+85R²+5eT²=17mH xR,       e C=17βHR−D x.                      (1)

Initially `C=5(a+b)/e`; throughout `17∤x`. The coordinates represented are `(x/T,R/T)`. Use either of the following moves when its strict test holds, **interchanging α and β in each**:

* X: if `2x>17HR`, set `x←17HR−x`, leaving R,T fixed.
* Y: if `10R>mHx`, set `(x,R,T)←(5x,mHx−5R,5T)`.

These are the two other roots in the unscaled coordinates, positive by (1). The test lowers the changed unscaled coordinate; it cannot still hold immediately afterwards. Both tests cannot hold together since `17mH²≥68`. So any nonempty walk starts with Y and alternates. We do not assume eventual termination. The X move preserves C. At Y the new C is exactly `α(K/e)x−α² C`, using the old weights, so it remains integral **even if 5|e**. It is positive because `0<x<17HR` and `eC=αx+β(17HR−x)`. Moreover `5|C` whenever at least one Y has occurred. If initially β=1, each Y starts with α=5. If initially β=5, both x and C initially have a factor 5; after the first Y, x,R,C all do, and keep it. The numerator x stays nonzero mod 17 since X negates it there and Y multiplies by 5.

There is a second integer marker

    e A=DmH x+16βR.                                                      (2)

Indeed `16eC+D x K=17H(DmH x+16βR)` and `gcd(e,17H)=1`. No assumption is made that this marker is positive.

## 2. Short walks: turn a stop into two factorizations

At a stop `2x≤17HR, 10R≤mHx`. Thus A is nonzero: for D=4 both terms are positive; for D=−4 we have β=1 and its numerator is negative. The two numbers `x/(17HR), 5R/(mHx)` are ≤1/2 with product ≤5/68, so their sum is ≤`1/2+10/68=11/17` by multiplying the two nonnegative differences from 1/2. Hence

    5eT² ≥ 6mH xR,     eC≤85HR,      e≤|eA|≤12mH x.

Put `u=m x C`. It follows that `6u≤425T², R≤10T²`. Eliminating H and e in (1)–(2) gives

    17α A R = D u−80T²,      e(u−5βT²)=mα x²+85βR².                      (3)

For the first identity expand `17α A R−D u`, multiply by e and use `D²=16, αβ=5` and (1); for the second subtract `5β eT²` from `e u`. In particular `u>5βT²`. This yields a complete **superset** enumeration:

1. At i Y moves set `T=5^i`, enumerate both β and u within these bounds, a multiple of 4 and additionally of 5 if i>0. Factor u as `m x C` with the stated restrictions, and take R from the positive divisors of `|D u−80T²|/(17α)` when that is a nonzero integer.
2. Recover e by (3), then `H=(eC+D x)/(17βR)`; reject nonintegral or inadmissible data. This requires no trial over H. In particular at a stop `mH≤4000T⁴`: use `e≤mα x²+85βR²`, so `mH≤(5/6)T²(αmx/R+85βR/x)` and `mx≤71T², R≤10T²`.
3. Reverse i Y moves with alternating X, allowing either last move when i>0. For the finite search at L≥17 it suffices to do this modulo `17^5`, using the unscaled inverse `(X,Y)↦(X,mHX/5−Y)` and multiplying **both** outputs by 5 at each such step to avoid division. The resulting second coordinate must vanish, since initially `R=B=17^(L−1)` and all scale factors are 17-units. For a general exact search reverse over the rationals, require R/T=B at the start, then check the original integer tuple and the desired box conditions.

A nonempty control **off** the power condition: `m=4,H=7,e=31,β=1,x=22,R=123,T=1` has unweighted a,b equal to 22,2923. Y then X reaches `T=5,x=9,R=1,β=1,C=5,A=−32,u=180`. Here (3) recovers e and the H formula recovers 7; reversing gives back 123, not a power of 17. This is a control for the descent, not a hit.

## 3. Long walks: no reconstruction needed at the bottom

In **unscaled** coordinates denote after j pairs Y,X the entries by `x_j,R_j`. If the walk makes at least k+1 Y moves, then at `1≤j≤k`,

    x_{j−1}=17H R_j−x_j,      x_j<10R_j/(mH),
    R_{j−1}=mH x_{j−1}/5−R_j > (17mH²/5−3)R_j ≥ (5mH²/2)R_j.

Also `R_k>mH x_k/10≥mH/(10·5^k)`. Combining,

    m^(k+1) H^(2k+1) < 10·2^k B.                                       (4)

For each such m,H a necessary condition is a square in the interval

    (UH)²−20(N+K)/m ≤ (pa−qb)² < (UH)²−20N/m.

Indeed `e≤K`. With `w=(UH)²−floor(20N/m)−1`, it suffices for exclusion to have `w−floor(√w)²>340H²+80`, since `20K/m≤340H²+80`. This is just an integer square root with remainder, without any near-square rounding in floating point.

**All-depth algorithm, not an all-depth exclusion.** Taking k of order √L gives `exp(O(√L))` elementary bit operations per depth. In §2 even trial division and looping over all factorizations of integers bounded by a fixed power of T costs `exp(O(k))`; all reverse iterates have polynomial bit length in L by the parameter bounds. In §3 (4) makes m,H at most `exp(O(√L))`, so even enumerating all e through K and testing the exact discriminant and both orientations has that cost. This searches the displayed integer P test, checking `a,b` from sum and difference, `c=(a+b)/e`, and positivity, units and exact divisibility. It also bounds m,H and e by `exp(O(√L))` for **every** hit. No Subspace Theorem, abc or effective height hypothesis was used.

## 4. Finite exclusion

**CERTIFIED, exact arithmetic** (author engines; Opus 1 replayed both byte-identically, independently checked the exact-K interval, reversed the reported stops and brute-forced stops through T=25). Use k=5. `data/z99/pwalk/{short,long}.txt` gives the transcripts. `scripts/z99_pwalk_short.cpp` has no survivor modulo `17^5` at any i=0..5; at i=5 it checks 27,741,405,260 factorizations after filters, 1,210 stopping tuples, and 165 reverse paths survive modulo 17 alone. `scripts/z99_pwalk_long.c` tests all 186,059,853 pairs in (4) for `17≤L≤39`, with `4|m,17∤m`, not a single square-remainder survivor. This includes both orientations because the descent uses the smaller weighted coordinate and the square test is symmetric. The author inherits earlier P depths and Q from `notes/z80/R17_WALK.md` and its reviews.

**Independent check.** Opus 2 separately implemented both searches (`data/z99/xreview/pwalk_opus_*`, `REVIEW_DESCENT_OPUS2.md` §§2–6). Ordered by R,A, without the 5|C filter, it reversed all 3,243 stops exactly over ℚ; the independent long-walk test used the exact K interval at **every L=1..39**. Neither yielded a P hit in either orientation. Thus the independent computation also rechecks P1–16 by descent. Q was not rerun in z99. Its extra bounded-box brute checks are distinct from the full enumerations. See the review for the original full run and the hardened wrapper's quick-mode validation.

```
(ulimit -v 1100000; set -e
 timeout 30 g++ -O3 -std=c++17 -Wall -fsanitize=undefined -fno-sanitize-recover=all scripts/z99_pwalk_short.cpp -o /tmp/pws99
 timeout 30 gcc -O3 -std=c17 -Wall -fsanitize=undefined -fno-sanitize-recover=all scripts/z99_pwalk_long.c -lgmp -o /tmp/pwl99
 timeout 600 /tmp/pws99 5 > /tmp/short99
 timeout 400 /tmp/pwl99 17 39 > /tmp/long99
 diff data/z99/pwalk/short.txt /tmp/short99
 diff data/z99/pwalk/long.txt /tmp/long99)
```

Resource and integer bounds: the short sieve uses `18·3125²+2` unsigned 16-bit cells (<352 MB decimal), enough for both factorizations (`u/4≤18T²` and `|AR|≤12T²`); all composite entries have a least prime divisor below 14,000. For i≥1, `mx≤71T²/5`, `x≤71T²/20`, `R≤10T²`, so the numerator in (3) is below `4.2·10^18` (i=0 trivial). H recovery and subsequent products use signed 128-bit, `mH≤4000T⁴` gives `17mH²+16<7·10^35`. Long engine: GMP, 64-bit unsigned loop variables with range checks. The code counts necessary-condition candidates; a survivor would need examination, not automatic acceptance.

**F1–F4.** This is only at the two designated nonsquare points, retaining the 4 in m and using prime 17. It asserts no ordinary Type I/II witness at odd squares, no numerator-eight or C-even statement, and no implication for composite 4545, any of the fourteen (★) zeros, or even an individual ES prime. It does not bound the density of centres in the same cylinder: arbitrary depths can share any fixed prefix (`notes/z78/R17_PUSH.md` §2). The interval from 40 up to `ENDPOINT`'s theoretical ceiling remains open.
