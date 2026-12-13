# POTENTIAL — odd payments and a moving denominator bank

## 0. Checkpoint

```
Result: A reduced-numerator potential on the common bank of one-odd 2/p donors starts exactly one unit from payment. The whole nonterminal bottom layer of the maximal bank is known, but a jump spending even an arbitrary single donor's lcm can fail at 59929.
Label: PROVED (elementary debt lemma); CERTIFIED (finite tests by z93 divisor engine + Python; Opus replay all ten, independent SymPy enumeration seven through 59929, §2).
Scope: A proposed descent at a fixed ordinary prime, not a proof of ES or an induction result. The source bank and its closure are restricted searches, not shown necessary for ES.
Second attack: PROVED (elementary) the one-anchor switch pays exactly on singly marked positive words, including boundary words; a double mark supplies two distinct solutions. EVIDENCE on switch supply, not a proof.
Review: §§1–2 cross-model (`ecd51077c:data/z107/xreview/REVIEW_POTENTIAL_OPUS.md`, ACCEPT on 03f9e83ef with link fix applied); §§3–5 cross-model (`6c169fb89:data/z107/xreview/REVIEW_POTENTIAL_R2_OPUS.md`, ACCEPT on f36f7b496; replay scopes in §5)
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

## 3. Second move: normalize away a dyadic defect

**Positive switch.** Instead of retaining the bank, start from any of its cost-2 donors `(u;v,w)`, odd slot first, and order the two even slots. Write `v=g a,w=g b`, with `(a,b)=1`. Then `a,b` are odd, `ν₂(a+b)=ν₂(g)` and `ab|pu` by

```
               2gabu=p[gab+u(a+b)].
```

Indeed the equation modulo the even power of `g` gives the valuation assertion by comparing `gab(2u−p)` with `pu(a+b)`; `2u−p` is odd. Try **one jump**

```
        4/p = 2/v + 2b/[u(a+b)] + 4a/[p(a+b)].                    (J)
```

This follows from the donor equation. Compared to the initialization, the two remaining shares have been retagged, not subjected to a common rounding. It is the neutral shift `ρ=2v/p` of z92 `COVER` §9 on one ratio, not a new identity for the ES surface. The two candidate denominators have ratio `(u/w)ρ`. The point here is an exact test of **which** exits it can reach. The last two reciprocals pay iff

```
                     4|g,     a|p,     b|u.                       (P)
```

Indeed the two denominator integrality tests reduce directly by coprimality. At depth at least two the product of their denominator debts (the reduced numerators of the reciprocals) is exactly `a b / ((a,p)(b,u))`. This last cost is not promised to be below 2. At (P) we have an actual drop to 1 without knowing any target: output `(v/2,u(a+b)/(2b),p(a+b)/(4a))`. These new slots need not divide the original bank. The paid exit is unconditional, not the supply of an orientation satisfying (P).

**What forced moves would suffice?** A secondary descent on deep donors to `a|p, b|u` would suffice if one can also enter the deep layer. An immediate sufficient state is a deep donor with `p∤ab` and `u` a prime power: then `ab|u` and one of the coprime legs is 1. This test is intentionally only sufficient. The following exact characterization locates the actual difficulty even for the unrestricted (J).

## 4. A bijection, not five independent chances

**Theorem (elementary).** At a prime `p≡1 mod 8` the successful **oriented** donor jumps (J) are in bijection with positive words

```
                     p=k X Y−X−Y
```

up to interchanging `X,Y`, having **exactly one** of the five marks

```
                4|k,   4|X,   4|Y,   4|kX−1,   4|kY−1.            (5)
```

Include `k=1` or an endpoint 1. This counts jumps, **not necessarily different output triples**. By `DEDEKIND_ES.md` Thm 4.5 these are the usual five marks on internal good words, but the theorem here distinguishes exclusive from simultaneous marks and gives an input without assuming the word. Modulo 4 the singly marked words have, on sorting the two endpoint **residues** ascending, exactly the rows in this table. It also gives the reverse map. Write `u=b h,v=g a,w=g b`.

|`(k,X,Y) mod 4`|`a`|`b`|`h`|`g`|
|---|---:|---|---|---|
|`(0,1,2)`|1|`kX−1`|`Y/2`|`p h k`|
|`(3,2,3)`|1|`p k`|`X/2`|`h(kY−1)`|
|`(1,0,3)`|1|`kX−1`|`p H`, `H=(kY−1)/2`|`H X`|
|`(3,1,3)`|p|`Y`|`(kX−1)/2`|`h(kY−1)`|
|`(2,0,3)`|p|`Y`|`p H`, `H=k/2`|`H X`|

*Proof.* The mod-4 check is just `kXY−X−Y≡1`: the other possible sorted residues are `(0,0,3),(1,2,3),(2,1,2),(3,0,3),(3,1,1),(3,3,3)`, respectively with `2,0,0,2,0,2` marks. For a word, `p∤XY` since otherwise both are divisible by `p` and `kXY−X−Y≥p²−2p>p`. Also `p∤k`, since `XY>1` in the displayed cases and `p(XY−1)>X+Y` for `p≥17`. Thus `p∤(kX−1)(kY−1)` by reducing `p+X=(kX−1)Y` and its mate. Each row makes `a,b` coprime odd, `h` odd, `4|g` (from the displayed residues, respectively via the factors `k,kY−1,X,kY−1,X`), and

```
                   a g z = p h(a+b),     z=2b h−p.                 (6)
```

This can be checked by direct substitution: the five `z` values in order are `X`, `p(kX−1)`, `p²k`, `X`, `p(kY−1)` (in the second row `X=2h`). Thus each row gives exactly the donor equation with positive denominators and passes (P).

Conversely suppose (P) holds, so `a=1` or `p`, `b≡3 mod 4`, `h=u/b` odd. In (6) `z>0`. No denominator of a `2/p` triple contains `p²` (z93 `DIRECT` §6): two would have to contain it by clearing at the maximum valuation, leaving the other integer `t>p/2` with residual `≤2/p²`. This forces `t=(p+1)/2`; then the residual `2/[p(p+1)]` is strictly between `3/(2p²)` and `2/p²`, impossible for two such multiples. This excludes simultaneous `p|b,h`.

* `a=1,p∤b h`: `(z,p h)=1`, so `z|b+1`. Take `k=(b+1)/z`, `X=z`, `Y=2h` (first row).
* `a=1,p|b`: put `k=b/p`, `X=2h`. Then `z=p(kX−1)`, `kX−1|pk+1` by (6) and coprimality with `h`. With `t=(pk+1)/(kX−1)=g/h` we get `t≡0 mod 4`, `t≡−1 mod k`. Take `Y=(t+1)/k` (second row).
* `a=1,p|h`: put `H=h/p`, `z=p(2bH−1)`. Then `2bH−1|p(b+1)`, but `2bH−1>b+1` since `b≥3`. Thus `k=(2bH−1)/p` is integral and divides `b+1`. Set `X=(b+1)/k`; from `p=2HX−(2H+1)/k` take `Y=(2H+1)/k` (third row). Losing this extra factor of `p` would miss actual jumps, e.g. at 241.
* `a=p,p∤h`: (6) gives `z|p+b`, so `z|b(2h+1)`. Since `(b,p)=1`, `(z,b)=1`; take `X=z`, `Y=b`, `k=(2h+1)/z` (fourth row).
* `a=p,p|h`: put `H=h/p`. Then `2bH−1|p+b` by (6); take `k=2H`, `X=(p+b)/(2bH−1)`, `Y=b` (last row).

In each case substituting gives the indicated word and its residues: `2bh−p≡1 mod 4` and `b≡3 mod 4` with `h` odd; in the third and fifth rows use `4|g` and `H` odd. The maps recover the original `a,b,h,g`. This proves the bijection.

**Double payments.** Each of the remaining twice-marked words gives **two distinct** ES triples (unordered). The formulas are recalled to make this a genuine second exit. Put `A=kX−1,B=kY−1`. A middle mark pays `(kXY/4,pkX/4,pkY/4)`; an `X` mark pays `(XB/4,pkX/4,pkXB/4)` and likewise for `Y`. An `A` mark pays `(pAB/4,YA/4,YAB/4)`, and likewise on reversal (`DEDEKIND_ES` §1 and Thm 4.5, or clear directly). The first two marks at `(0,0,3)` give Type II with different p-free entries, separated by `X/4`; at `(3,0,3)` the two types differ. At `(3,3,3)` the larger p-free entries are `YAB/4` and `XAB/4`, different since equality `X=Y` would imply `X|p`, impossible in that residue. This does **not** make two marks unavoidable.

## 5. Checks and decision on this pivot

The direct donor test computes both divisions in (J) before checking the factor criterion; a second enumeration uses `kXY=p+X+Y`, positive, `X≤Y`. For `k≥2` both endpoints are at most `p+1` by `Y=(p+X)/(kX−1)`, hence at least one of the three letters is ≤`(3p+2)^(1/3)`. At fixed small middle letter factor `kp+1=(kX−1)(kY−1)`; at fixed small endpoint factor `p+X=(kX−1)Y`. For `k=1` use `(X−1)(Y−1)=p+1`. The two sets of oriented donor triples agree at all 17 panel primes in `shift.txt` (including 2521, 3361 and 59929), with no duplication. EVIDENCE; Opus R2 replayed all 17 and independently compared the two counts at 73, 2521, 3361, 59929 (3, 2, 4, 6), using SymPy for the donors and brute force for words.

For a sharp supply falsifier I also screened `p∈𝔐` through 20 million for a prime with **no** single mark. The small-ray loop fixes `X≤500,k≤5000`, `X≤Y`, keeping `p=(kX−1)Y−X≡1 mod 24` and exactly one mark. These suffice for all 39,391 primes in that range (`single.txt`, EVIDENCE only, Opus R2 replayed the same engine, not reimplemented). The fallback full enumeration in this script was not needed. An earlier unarchived, slower repeated-donor scan timed out at 60 seconds; no result from it is used. The small-ray success cannot extrapolate: on the class `p≡1` modulo all the fixed ray periods any such ray would give a successful polynomial triple evaluating integrally at 1. Its positive component extends to 1 by the reciprocal identity, impossible. The increasing parameter and 4-specific marks are essential, as in the F1 and F2 screens of §2.

```
ulimit -v 1800000
timeout 65 uv run --offline --no-project python -B scripts/z107_potential_shift.py /tmp/z107_potential_scan > /tmp/z107_shift.txt
diff -u data/z107/potential/shift.txt /tmp/z107_shift.txt
timeout 12 g++ -Wall -Wextra -O3 -std=c++17 scripts/z107_potential_single.cpp -o /tmp/z107_potential_single
timeout 15 /tmp/z107_potential_single 20000000
```

**Decision.** This is an actual cost-2 payment rule and an exact account of its images at the word level, not a proof of supply. Forcing a jump or the double-payment alternative at each hard prime would suffice, but taken together these are exactly the old marked word menu (including the boundary), so this route now needs a genuinely non-word mechanism. In particular neither minimizing over the donors, nor independently rerunning the shift on the two orientations, creates extra independent attempts. The pressure test next is to make the bank see prime powers from **different valuation defects**, not just repeat (J).