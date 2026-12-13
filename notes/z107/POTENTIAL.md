# POTENTIAL — odd payments and a moving denominator bank

## 0. Checkpoint

```
Result: A reduced-numerator potential on the common bank of one-odd 2/p donors starts exactly one unit from payment. The whole nonterminal bottom layer of the maximal bank is known, but a jump spending even an arbitrary single donor's lcm can fail at 59929.
Label: PROVED (elementary debt lemma); CERTIFIED (finite tests by z93 divisor engine + Python; Opus replay all ten, independent SymPy enumeration seven through 59929, §2).
Scope: A proposed descent at a fixed ordinary prime, not a proof of ES or an induction result. The source bank and its closure are restricted searches, not shown necessary for ES.
Review: §§1–2 cross-model (`ecd51077c:data/z107/xreview/REVIEW_POTENTIAL_OPUS.md`, ACCEPT on 03f9e83ef with link fix applied)
Triage: METHOD-CX
STATUS delta: none
```

## 1. Screen and potential

Fix a hard prime `p` in a square class modulo 840; the target is every such prime, with the classical remaining classes and scaling for ordinary ES. The z105 `CLOSURE` §§19–25 design criterion is **positive** here: try a cost with a verifiable strict drop even on states which did not come from the distinguished initializer. We allow factorization, selection of distant witnesses and large registers in ℕ. A strict move found only by assuming an ES solution exists, or optimizing over all triples without a mechanism guaranteeing a zero, would do nothing. No transfer to a weak theory is asserted.

The strict greedy extremum in `EXTREMAL_ES.md` blocks monotone errors retaining one slot already at 73. z85 `DESCENT` §§1–4 excludes repeated recompletion from the two four-term pools at 322030801 and conditionally much more. z99 `RECORDS` §§1–3 has arbitrarily long unpaid opposite-sign prefixes, and z102 `RECORD` §§2,5,11–13,17 defeats minimum determinant at 2521, the first two shells at 42401209, payment by a bounded number of fresh increases, and the proposed inverse trigger with its Type II fallbacks at 29761. In particular neither reciprocal accuracy nor a favorable Legendre sign pays a new gap. z92 `COVER` §§9–10 already uses one-odd triples, including equal-squareclass collisions and their failure at 2521. z93 `DIRECT` §§6–7 interpolates **two** such triples on a chord of stripped projective labels. Here the allowed move may change **all** slots, both types and all labels; it imposes no chord, midpoint, squareclass or fixed-detector condition. It spends actual prime powers of the donors, not a projection onto a sign. The later reviewed sources are pinned by `git show bc95f0818:notes/z99/RECORDS.md` and `git show bc95f0818:notes/z102/RECORD.md` (not present at this branch's fork).

A donor is any positive triple with reciprocal sum `2/p` and exactly one odd entry. The denominator `p` is not counted as a donor by itself: all three slots must be supplied. A donor exists, e.g. `(p,p+1,p(p+1))`. A bank `M` is the lcm of all entries of a nonempty collection of donors. It is even and divisible by `p`. Write

```
              D(M) = {positive divisors of M},     H=4M/p.
```

A pair state `A,B∈D(M)` must have `C=H−A−B>0`. Its first two denominators are `M/A,M/B`, and its last *unpaid* reciprocal is `C/M`. Use cost

```
                     e(C)=C/gcd(C,M).
```

At 1, the three denominators `M/A,M/B,M/C` are the required positive integers. Unlike an arbitrary norm of the cleared ES equation, the cost is the reduced numerator of the *actual* remainder. The bank may be enlarged at any time: multiplying `A,B,C` by the scale preserves the cost but is **not** a strict move. A serious move has to change the split. At a fixed first denominator `X=M/A`, this still needs the two-term split of `(4X−p)/(pX)` in lowest terms, now with both denominators dividing `M`. No B2 difficulty has been removed merely by writing the costs down.

**Bottom-layer lemma.** Every bank has a cost-2 state. In the maximal donor bank **every** cost-2 state is precisely such an initialization, up to interchanging the first slots:

```
           (A,B,C)=(2M/v,2M/w,2M/u),          donor (u;v,w), u odd.
```

Indeed the displayed entries are valid because the other two slots are even. The unpaid denominator `u/2` gives cost 2. Conversely at cost 2, `C=2d`, `d|M`, `M/d=u` odd. Dividing by two gives an exact donor `(u,2M/A,2M/B)` even if `A,B` are both odd. But in the maximal bank all donor denominators divide `M`, so `A,B` must be even. In a partial bank an odd `A` or `B` here certifies a new donor with one more factor of 2 in the lcm. Since `H` is even the two have the same parity. This is a genuine strict bank enlargement but not a proof of eventual payment. Finiteness of the maximal bank follows from standard sorted denominator bounds, or the enumeration in §2.

Thus any higher cost can drop at once without solving ES. The unresolved move is **from 2 to 1**, or a secondary potential on donors that cannot bottom out without that jump. In particular a proposed operation which never leaves cost 2 can be studied on a finite *known* donor population rather than by searching arbitrary approximate triples.

## 2. Sharp failures of two transfer rules

For one donor the most liberal bank move is to seek *any* three divisors adding to `4M/p`. In reverse, this works iff some ES target has lcm `L|M`; no matching of slots is necessary. For diagnosis only, measure how far the transfer missed by `L/gcd(L,M)`. Minimize this over **all** donor-target pairs. This price is not the descent cost in §1 and uses targets, so cannot serve as an initializer.

**CERTIFIED.** Opus reproduced `bank.txt` for all ten primes and independently enumerated with Python/SymPy for 73,193,409,577,2521,3361,59929, including all reported statistics and the pair ratio. The three larger inputs had only author-engine replay. The reviewer's optional exhaustive *cost-2 states* check at 73 and 193 timed out at 900 seconds, with no result used; §1's converse rests on the proof. At `p=59929` the minimum price is **2** over 249 donors (224 lcms) and 43 ES targets (41 lcms). Thus even changing all three slots using all the divisors of the *best single bank* can fail. The pair attaining 2 recorded in `data/z107/potential/bank.txt` has donor `(29972,120217692,30527652813)` and target `(14986,60887864,3592383976)`. In contrast two donors suffice:

```
   (31117,809042,48485078018),    (30044,11326581,48613685652)
       → (15022,5663294,24242539009).
```

The joint lcm divided by the target lcm is 54. This example even admits taking one halved even denominator from each and recomputing the last. But at 2521 **no** target has two slots from the pool of all halved even slots, despite all nine target lcms dividing the total bank. This tests a different bottleneck from same-anchor root collisions. The finite table also records the positive control at 3361. No conclusion that two banks or the global bank always suffice.

**Completeness and replay.** For `2/p` the smallest denominator `x` obeys `p/2<x≤3p/2`. Put `k=2x−p`, `N=px`; then `(ky−N)(kz−N)=N²`, and for `y≤z` the first factor is in `[1,N]`. Enumerate all divisors of `x²` times `1,p,p²` up to that bound, testing integrality and order; deduplicate when `x=p`. These are exactly the z93 C++ engine's loops. A clearing modulo 2 excludes two or three odd slots (with exactly two odd, the product of those two is the only odd summand). All-even triples divided by two enumerate **all** positive ES targets. Python rechecks the input equations, parity, primality by trial division and all lcm comparisons; this uses the z93 engine, not a second implementation. The largest sieve table here is under 6 MB.

```
ulimit -v 1800000
timeout 60 g++ -O3 -std=c++17 scripts/z93_direct_donors.cpp -o /tmp/z107_potential_scan
timeout 60 uv run --offline --no-project python -B scripts/z107_potential_bank.py /tmp/z107_potential_scan > /tmp/z107_bank.txt
diff -u data/z107/potential/bank.txt /tmp/z107_bank.txt
```

|Screen|Verdict|
|---|---|
|F1 odd squares|No strict-type inference at a square. A composite divisor gives a scaled solution independently; a universal bank proof via strict types would have to use primality and nonsquareness.|
|F2 C-even / 8|Halving **once** is essential; doubling again requires further 2-powers, not supplied by an even slot. No argument for 8 at 11,17,131,241.|
|F3 composites|Scaling is forward from prime divisors. No assertion about restricted zeros on composite inputs.|
|F4 restricted zeros|409,577,5569,2521,3361 retain their restricted scopes; targets here include both types.|

B1–6: no averaging over `p`, scale estimate, CRT coverage, signed substitute or sign-only transport. The next test is a three-divisor jump in the **joint** bank. It would have to use a feature forced by coexisting donors, and not just their number or the lcm's size. An independent pool of arbitrary factorizations of a number representing half the target could lack a doubling theorem.