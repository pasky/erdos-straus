## §0
Result: At fixed least nonresidue 73 there are soluble primes with arbitrarily many strict opposite-sign records before any payment; at 2521 lifting restores payment but no paid record admits a signed ratio donor. Label: PROVED (analytic assertion relative to §3 inputs); CERTIFIED (finite tests, §2, independent Python and C enumerations).
Scope: A test of an unbounded Type I search. Not an exclusion of eventual payment along the records, and not an ES counterexample.
Review: cross-model, `data/z99/xreview/REVIEW_RECORDS_OPUS.md` at ce4536ca6 (accept with minor fixes, applied).
Triage: METHOD-CX
STATUS delta: none

# Record crossings with all dilations allowed

The new [remainder-pair test](https://github.com/cktang88/erdos-strauss-conjecture/blob/ad637289309692ac44186672355af8cb411804b5/research/RemainderPair.md) suggests a way to test an extremum before choosing a common scale. This follows up the questions left by z96, starting afresh from that test, `notes/z94/STANDARD.md` §8 and the reviewed `notes/z96/SIGNS.md` §§7–8. No discarded draft or unreviewed mathematical claim is an input.

## 1. Which sign? (elementary)

Fix p prime ≡1 mod 24. Consider x≤y and d positive integers, p∤dxy, and positive gaps

    G=4d−p/x−p/y=n/(xy),     n=4dxy−p(x+y).

Call a gap paid when `n | pdxy`; then `(dx,dy,pdxy/n)` is a triple. It has exactly one p-slot because p∤n. Conversely a triple with just one p-slot pays at d=1 with the two p-free slots as x,y. **The two signs must be opposite**, not both negative. The distinction between containing a nonresidue factor and being a nonresidue is crucial, e.g. at `p=193, x=5, y=138, d=10`, n=1 but χ(dx)=+1 and χ(dy)=−1 for the quadratic character χ mod p.

Indeed put `g=gcd(x,y), a=x/g, h=y/g, b=n/g, D=dg`. Then `b=4Dah−p(a+h)` is prime to pah. Payment is equivalent to b|D, so at payment `b|a+h` and

    e=(a+h)/b,    E=D/b,    4Eah=pe+1.

Thus e≡3 (4) and `(ah/p)=(ah/e)=(−a²/e)=−1`. The transfer is quadratic reciprocity using `pe≡−1 mod 4ah` (including mod 8 when ah is even). In particular χ(xy)=−1. At payment, for fixed coprime a,h the remainder formula of the cited test is recovered: `b=ah−(p mod a)h−(p mod h)a`. Indeed b plus the two remainder terms is a multiple of ah, positive and <2ah because `b≤(a+h)/3`.

In the notation of `SIGNS` the output is `E(ab,bh,pah)` with `j=4Eab−p>0, jh=pa+b`. The exact test for the signed Type I input preserving the last ratio with this marking is

    k | pa+b,   0<k<p,   k≡p mod 4ab.                                (1)

In fact `u=(p−k)/(4ab), t=(pa+b)/k` give the donor `u(ab,−bt,−pat)`. This is the reduced ratio since gcd(a,b)=1 and p∤b. Interchanging a,h tests the other marking. As II→I is impossible by `SIGNS` §8, this exhausts two-negative ratio donors for these Type I outputs.

## 2. Two heights, two answers

For each budget Y minimize G over all opposite-sign pairs with y≤Y **before** dilation, d arbitrary as above. Count a triple (x,y,d) if it attains the minimum at Y=y, including ties. By contrast if we use the actual budget `dy≤Y` and minimize `G/d` we get exactly the d=1 problem by absorbing d into both coordinates. Neither is the fixed-content test of z94.

**Finite enumeration proof.** At fixed d,x with 4dx>p only the first eligible `y≥max(x,⌊px/(4dx−p)⌋+1)` can be a record: increasing y increases the gap. It exists since the two Legendre classes recur. Necessarily x>p/(4d). For x>p/(2d), take x₀=⌊p/(2d)⌋+1; this is a unit <p. If x>x₀, replace x by x₀ and y by the first integer ≥x₀ with opposite sign to x₀. It is at most y since the original x,y already have both signs, and the gap decreases strictly while staying positive. Finally d>⌊p/2⌋+1 loses to that smaller lift at the same x,y. Thus sorting the enumerated minima by y, then G, suffices, even though neither y nor d was initially bounded.

**Replay** (author Python first-eligible-y engine, exact Fraction; independent Opus C full-pair scan with a separate tail bound and brute-force donor check, `data/z99/xreview/REVIEW_RECORDS_OPUS.md` §2; all totals include ties):

```
(ulimit -v 1100000; timeout 14 uv run --offline --no-project python scripts/z99_records.py)
```

|p|paid / records at d=1|paid / records all d|all-d paid having (1) in either order|
|---|---:|---:|---:|
|193|1/8|5/18|3|
|409|2/14|8/16|1|
|2521|0/29|2/23|0|
|3361|2/28|14/31|1|

At 2521 the two records `(x,y,d,n)=(27,43,38,2),(54,86,19,4)` are the **same** payment after scaling, with `(a,b,h)=(27,2,43)`. So both the actual-budget assertion and the attempt to force a ratio-preserving signed origin for at least one all-lifts record fail at this prime. This does not exclude other exchanges or an all-lifts record with no prescribed donor.

## 3. Long runs of genuine records with no payment

**Theorem.** For infinitely many primes p≡1 (840) with least nonresidue **73**, Type I exists but even the all-d search has no paid pair at `y≤c log p` for some absolute c>0. There are `≫log log log p` distinct strict drops of the all-d minimum within that range. Inputs: the sterile point and polynomial-triple exclusion of `notes/z86/WILD.md` §4 (construction, relative to ET Prop 1.9 and `notes/z80/R17_WALK.md` with dependencies), Linnik's least prime theorem, PNT in a fixed progression and Chebyshev's bound for log lcm. **No Dickson or abc input.**

Take the profinite point π equal to 1 off r=73, nonsquare at r, through which no primitive progression admits a polynomial ES triple. Fix a large integer H, `M=lcm(1,…,H)`, and choose a prime ℓ≡2 mod 3 in `(H²,2H²]`. Choose p by Linnik in the reduced class

    p≡π mod 4M²,     3p≡−1 mod ℓ.

Thus `p≥(ℓ−1)/3>H`, `log p≪H`, and the least nonresidue is r by reciprocity. Type I holds: take `a=1,h=ℓ,e=3,b=(ℓ+1)/3,E=(3p+1)/(4ℓ)`, so `4Eah=pe+1` and `a+h=be`. These give the triple in §1 (E,b prime to p for large H: E<p, and p|ℓ+1 would imply `ℓ+1=jp` with `1≤j≤3`, so `ℓ | j(3p+1)=3(ℓ+1)+j`, impossible).

If y≤H paid, then §1 gives `4ah|pe+1`. Since `4ah|4M²`, the same divisibility would hold on a whole progression through π. The triple `E(ab,bh,Pah)` with `E=(Pe+1)/(4ah)` and fixed a,b,h is polynomial in the variable P on that progression and works identically, a contradiction. This excludes every payment in the range independently of the size of d. Only the **construction** of `WILD` §4 is used, not its Part B: the last denominator `P(eP+1)/4` is precisely of the excluded single-coordinate shape, but here all three denominators are polynomials.

**But the minimum keeps improving.** For every sufficiently large Y≤H choose the largest odd k with `r^(2k)≤Y`. Choose `1≤s≤r^k` with `3s≡1−p mod r^k`, so r∤s. Set `x=1,y=s r^k`. Then χ(y)=−1, since p≡1 mod 4s and k is odd. Also

    p≡3y−(3s−1) mod 4y.

Indeed this holds mod r^k, and mod 4s since r≡1 (4). Therefore `d=(p+(p+3s−1)/y)/4` is integral, positive and <p. Its gap is `(3s−1)/y≤3/r^k<3r²/√Y`. On the other hand every positive gap is ≥1/Y². Thus the minimum drops strictly from Y to `⌈16 r⁴ Y⁴⌉` whenever the latter is still in range. Starting at a sufficiently large constant, we can iterate `≫log log H` times (logarithms grow at most by a fixed factor per step). Restricting to `Y≤c log p≤H` proves the assertion. This argument makes actual records, not just many close pairs with no control of their order.

**Decision and screens.** The live question is whether at least one all-d record, not necessarily early, forces `b|D` at every hard p. A successful universal lemma would give ordinary ES via Type I only. A single prime with no paid record would kill that lemma, not ES. No estimate here forces divisibility; a strategy based on a fixed number of initial records, even at fixed least nonresidue, should pivot. F1: at an odd square in place of p the Jacobi symbol is +1 on every unit, so there is no opposite-sign pair. F2: changing 4 to 8 changes the lifts and (1); no 8/131, 8/241 or C-even claim. F3: primitive divisibility and sign arguments use primality, not a transfer at 4545. F4: 409 is a (★) zero but pays via Type I, 2521 and 3361 show why different restrictions must not be conflated.
