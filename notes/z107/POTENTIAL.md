# POTENTIAL — odd payments and a moving denominator bank

## 0. Checkpoint

```
Result: A reduced-numerator potential on the common bank of one-odd 2/p donors starts exactly one unit from payment. The whole nonterminal bottom layer of the maximal bank is known, but a jump spending even an arbitrary single donor's lcm can fail at 59929.
Label: PROVED (elementary debt lemma); CERTIFIED (finite tests by z93 divisor engine + Python; Opus replay all ten, independent SymPy enumeration seven through 59929, §2).
Scope: A proposed descent at a fixed ordinary prime, not a proof of ES or an induction result. The source bank and its closure are restricted searches, not shown necessary for ES.
Second attack: PROVED (elementary) the one-anchor switch pays exactly on singly marked positive words, including boundary words; a double mark supplies two distinct solutions. EVIDENCE on switch supply, not a proof.
Third attack: PROVED (elementary; Dirichlet for infinitely many primes) a simultaneous two-donor cancellation can force an actual nonword payment unavailable to either row or their joint bank; CERTIFIED (z93 engine + Python, Opus R3 same-engine replay only) stronger separations at 21841. No general source theorem.
Fourth attack: PROVED (rel. classical PNT in AP with Page term, Siegel, Mertens, divisor bound, Bonferroni; Vaughan only for solubility control) on infinitely many hard primes a width jump with arbitrary signed binary donor products has no nonword output, and even mixing chains at that level requires an already word-soluble level. Not an exclusion of general valuation mixing.
Extension: PROVED (rel. §9 inputs) the already-soluble-level obstruction also holds for any fixed bound on odd charge parts, with unlimited exponents on the products (§12).
Last attack: PROVED (rel. divisor bound) outside a sparse exceptional set actual two-chain exits have a scale gap even without any restriction on odd factors (§13); not an all-level or pointwise obstruction.
Review: cross-model Opus, files under `data/z107/xreview/`: §§1–2 `REVIEW_POTENTIAL_OPUS.md` (ACCEPT on 03f9e83ef with link fix applied); §§3–5 `REVIEW_POTENTIAL_R2_OPUS.md` (ACCEPT on f36f7b496; replay scopes in §5); §§6–7 `REVIEW_POTENTIAL_R3_OPUS.md` (ACCEPT on 9a380d0d5); §§8–11 `REVIEW_POTENTIAL_R4_OPUS.md` (ACCEPT on cf4dcefd0; O2 corrected on integration); §12 `REVIEW_POTENTIAL_R5_OPUS.md` (ACCEPT on 3ae85c546). R4 and R5 check structure and dominant terms, not every constant. §13 `REVIEW_POTENTIAL_R6_OPUS.md` (ACCEPT on 29db0414e relative to the divisor bound and §10 counting).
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

## 6. Cancelling overspends before introducing the missing prime

**Allowed jump.** Here the bank of §1 supplies the source, not a required multiple of the output. For a `2/p` donor `d=(x,y,z)` use the ratios `x/y, 2z/p`, at **every** ordering. Fix the new first denominator `Z`, and write `h/N=4/p−1/Z>0` in lowest terms. A signed factor is any of those positive rationals reducing to `±1 mod h`, after cancelling first. Combine arbitrarily many, with inverses allowed, total sign minus. If the reduced product is `A/B`, the exact price test is

```
              AB | N ;      T=(A+B)/h ;      output (Z, NT/A, NT/B).        (M)
```

Indeed `h|A+B`, and `T` is prime to `AB`, so failure to cover a prime power really would leave a nonintegral slot. Conversely, in any output with `Z` distinguished, the other two slots fix the required ratio up to inversion. At hard primes all genuine outputs have `h≥3`: a residual unit would give `4/p=1/Z+1/N`, impossible by `(4Z−p)(4N−p)=p²` and `p≡1 mod 4`; `h` is odd. This uses the product idea of z91 `AMPLIFY` §9 with a different source (just the cost-2 population at the *same* p). The point of the following move is to **force** the payment test on a pair of rows, not to assume its result in order to choose a triple.

**A width lemma (PROVED).** Use integers `h>1` odd, `Q` divisible by 4 and

```
      2 Q h r = p(Q+h)+1,       r positive odd.
```

They give the donor `(h r; Q r, p Q h r)` directly. In particular `(Q,h)=1`, `h≡3 mod 4`, `a=2hr−p=(ph+1)/Q` is positive odd, `pQ≡−1 mod h`. This is a deep chain row: its two even slots are nested. **Neither** orientation pays via (J): one requires `ph|hr` and the other `ph|p`, while `p∤r` by the displayed equation. At `Z=pY`, `Y=(ph+1)/4=Qa/4`, the first row supplies `pQ` from the last and odd slots. Alone it overspends the entire prime p and two extra powers of 2. Bring in a positive-sign ratio `pS` from another row, `S` integral. The quotient `Q/S` now pays iff

```
                           4S | a gcd(Q,S)².                              (7)
```

Indeed `N=Y` in (M) and `AB=QS/gcd(Q,S)²`. In particular if `S=2^γ`, `d=ν₂(Q)`, the **whole interval** `2≤γ≤2d−2` works, including `d<γ≤2d−2` where one buys back more twos than the first row used. The first test only needs the second ratio to be `+1 mod h`, not that its source be at the same anchor or even have the same depth. Thus any other chain row `2 S j r′=p(S+j)+1` with odd `r′,j`, `S=2^γ` in this window and `h|pS−1` forces the jump, even though its own anchor has the *opposite* sign `pS≡−1 mod j`. This gives a strict 2→1 exit from a pair of unpaid states, not a search assuming some successful minimum.

**An infinite separation (PROVED, rel. Dirichlet for infinitude).** Put

```
  p₀=21841,   (Q,h)=(17696,111),  (S,j)=(64,143),
  L=840·(2Qh)(2Sj)·11·19·137,        p prime ≡p₀ mod L.
```

At `p₀`, `r=99, r′=247, a=137` and `p₀ S≡1 mod 111`. Throughout this progression the two r's remain positive integers in the same classes modulo `840·11·19·137`; `p₀` is prime to `L`. The width lemma at `d=5,γ=6` gives `A/B=553/2`, `T=5`, hence

```
              (5Y/553, 5Y/2, pY),                 Y=(111p+1)/4.            (8)
```

This is **not** any marked-word triple of §4. It has exactly one p-slot, while a Type I marked-word output has integral ratio of its two p-free entries. Moreover neither row has 137 in any denominator, yet `137|Y` throughout (`Y₀=606088=8·7·79·137`), so **their entire joint denominator bank** misses (8).

Even dropping the sign restriction **on the generators**, no monomial from either one donor can recover (8) at *any* of its slots. Indeed for general chain data `(Q,h,r)` the raw ratio group is generated by `Q/h, pQ, 2hr/p`. To recover `553/2` the exponent of p must vanish. This leaves `(Q/h)^i (2Qhr)^k`. The factor 11 of r, absent in `Qh` and in `553/2`, forces `k=0`, then the factor 3 of h forces `i=0`. On the second donor use 19 in `r′` and 11 in j. At either other slot one would need `2p/5` or `553p/5`, impossible because neither donor contains the prime 5, nor is `p=5`. This is an actual complementary price cancellation, not selection of one effective row. **Scope:** this argument does not deny other solutions on the progression, or other one-row moves to other triples. Its fixed modulus cannot address primes in every hard class.

## 7. Two-way pressure at the same prime

**CERTIFIED** (same engines as §§2,5 plus exact valuation projections in Python; Opus R3 verified the two-row identity and replayed `mix.txt` byte-identically, no independent engine for the exclusions). At `p=21841` the two chain inputs are

```
       (10989; 1751904,4247230214304),     (35321; 15808,49372541504).
```

Neither can individually supply **any** ES target via arbitrary raw monomials, at any slot. Yet `386498336/1397824` from the two rows gives `(5480,1515220,13237568008)`, exactly (8) at `p₀`. The respective uncancelled integer prices `D/gcd(D,Y)` are `87364,174728`. This output's lcm contains 137, a prime missing even from the joint bank of **all** donors. No single one of the 123 donors gives that output via raw monomials. Moreover even the choice among all 123 with arbitrary powers and inverses within **one** donor (sign-restricted generators as in §6) cannot give *any* of the 21 nonword targets; five of the 26 targets are in the marked menu.

**Reverse adversary.** Another nonword target `(6688,29744,24686270752)` is funded even by the second donor's bank alone. But no product of **arbitrary many** sign-restricted generators even across **all** donors gives it. The three residual numerators h are respectively `4911,97135,207`. The first two have no minus generator. At the third the full list, up to inversion and omitting 1, is

```
   − : 143/64, 1152722/475, 12212, 23162424182 ;      + : 4521088 .
```

To supply `169/38` the last three minus generators disappear by the prime coordinates `47,43,21841`, respectively. The 11-coordinate leaves only powers of `4521088/(143/64)=2^13·13·19`, impossible. Thus neither unrestricted bank divisors nor arbitrary signed products at a common h subsume the other as **targeted** jumps.

**Replay and coverage.** Use the binary compiled in §2. `scripts/z107_potential_mix.py` enumerates all `2/p` rows, halves all-even ones, removes the three types of §4 marked outputs (including both orientations) using §5's word enumeration, and tests all three slots. For each of the `21·3·123=7749` one-donor signed cases, 7367 have no minus generator, 323 omit a required prime, and the remaining 52+7 fail linear span of valuation projections modulo 2 or 3. Missing support uses repeated gcd stripping against generator support. The span check uses Gaussian elimination on the explicit short prime list in `separates`, also modulo 5 for raw tests; even *one* projection outside the span rules out every integer exponent vector. No positive inference from passing projections is used. See `data/z107/potential/mix.txt` for breakdowns. Opus R1 did not independently enumerate this prime.

```
ulimit -v 1200000
timeout 12 uv run --offline --no-project python -B scripts/z107_potential_mix.py /tmp/z107_potential_scan > /tmp/z107_mix.txt
diff -u data/z107/potential/mix.txt /tmp/z107_mix.txt
```

**What is still missing.** At a failure there cannot even be two chain rows as in the width lemma. But this does not force the rows. For example, for any fixed finite list of chain pairs `(Q,h)` take `p≡1` modulo all the `Qh`. A row would then require `Q|h+1` and `h|Q+1`, impossible for even `Q≥4` and odd `h>1`: their difference is at most 1, hence the smaller would divide 2. The example uses exact integer payments, not a positive-density argument or a presumed path from a canonical pool. §2's screens still apply; the prime step uses p-free slots, and the width `2,…,2d−2` spends exactly the factor 4, not 8. This does not give a new uniform drop for the whole bottom layer.

## 8. Attacking supply: a simultaneous obstruction for the binary repair

Ask if the exit of §6 is unavoidable after allowing **all** the binary charges of all the donors, with unlimited multiplication. The joint signs matter: a first chain uses `pQ≡−1 mod h`, the assisting `pS` has to be positive there even if it is negative at its own level. We can make every genuine nonword exit of this kind disappear at once. This is not a fixed-ray argument.

**Theorem (PROVED relative to the classical inputs in §9).** For arbitrarily large hard primes `p≡1 mod 840`, the following hold simultaneously for **every** chain level h of §6. Use `Y=(ph+1)/4`, `Z=pY` and (M). A binary charge means any of the §6 generators (or inverses) from **any** one-odd donor whose reduced prime support is contained in `{2,p}` and whose residue is `+1` or `−1 mod h`. Products need not come from a single donor or be at a single depth.

1. Start with one `pQ` at h and multiply by **any** product of binary charges. Every paying product gives a §4 marked triple. This includes every binary width repair of §6, even allowing a non-chain second donor or synthesizing its charge.
2. Even allowing *arbitrary products and inverses* of the `pQ` from all chain rows at h and of the binary charges, an exit forces `h|p−1`. There is then already a marked solution **with the same Z**, though we do not claim every such mixed output is marked.

The primes can themselves be guaranteed soluble (using Vaughan only for this control). Thus this refutes universal supply of a *new* jump within (1), not supply of a word or ES. No restriction is proved here for general odd-prime neutral factors. In particular it would be wrong to impose the binary restriction on the whole menu of §7.

Here are the prime properties we will arrange, writing `X<p≤2X`, `t=⌈64 log log X⌉`, `L=2^{t+1}` (local notation, logs natural). The construction works for every sufficiently large X, ineffectively.

* `p≡1 mod lcm(L,840)`. Both conclusions apply only to the constructed thin set. In particular `ν₂(21841−1)=4` so the §6 example is outside these primes for large X.
* Among **all** binary donor generators, up to inversion the only possible shapes are `2^i` with `0≤i≤2`, and `p·2^{±i}` with `0≤i≤t`.
* For any primary chain, if `h|p·2^i−1` or `h|p−2^i` at `1≤i≤t`, then `h|2^i−1`.

**Deduction.** Assume `h∤p−1`. Then `h≠3`. The third property excludes every positive-sign charge of nonzero p-valuation: in either case `2^i≡1 mod h` would give `p≡1`. The pure powers left cannot be negative at `h≡3 mod 4`, `h>3`. All generators with p-valuation ±1 thus have negative sign, including all primary `pQ` (`p∤Q` by the chain equation). Net p-valuation zero is required by (M) since `p∤Y`. This forces positive sign, a contradiction. When `h|p−1`, `Q≡−1 mod h` and `a≡−p≡−1 mod h`. Hence `k=h, X₁=(Q+1)/h, Y₁=(a+1)/h` give `p=kX₁Y₁−X₁−Y₁` with `4|kX₁−1=Q`. Its p-slot is `pQa/4=Z`.

For (1) write the total product `Q/2^γ`. As in (7), `2≤γ≤2d−2` where `d=ν₂(Q)=ν₂(ph+1)`. It must have residue −1, so `h|2^γ−1`. If `γ≤d`, `B=1`; any such integer ratio `A≡−1 mod h, A|Y` gives exactly a marked output. Indeed take the factors `4Y/A,A` of `ph+1`, both −1 mod h, and apply the same word construction, marking the first factor.

To see why `γ>d` is impossible, put `D=min(d,t+1)`, so `h≡−1 mod 2^D`. For `1≤i<2D`:

* `h|2^i−1` forces `h=2^i−1`. For `i<D` use size; otherwise the complementary divisor is 1 mod `2^D` and less than `2^D+1`.
* For `D≥3`, `h∤2^i+1`: if `i≥D` both factors would be at least `2^D−1`, whose square exceeds `2^{2D−1}+1`; smaller i fail by size.

If `γ≤t` apply the first observation at i=γ since `γ≤2d−2`. Then `ν₂(ph+1)=γ` by `p≡1 mod L`. If `γ>t`, then `D>t/2`. Some binary generator with nonzero 2-valuation must be used. Since `p≡1 mod h`, we obtain `h|2^i±1` for `1≤i≤t`. Only `h=2^i−1` is possible, and `d=i`. Applying the first observation again to γ now gives a contradiction. This proves both conclusions from the three properties.

## 9. Constructing the thin prime set

**Inputs.** We use the PNT in progressions with one possible Page term as in `CEILINGS_UNIFIED.md` Thm 2.1, proof Case B(i) (just the classical input there), Siegel's theorem on real zeros, Mertens' estimate for prime reciprocals and `τ(n)=n^{o(1)}`. In particular the needed PNT is uniform up to `exp(c√log X)`, with absolute error `O(X exp(−c′√log X))` in ψ per reduced class and the possible term `−χ(b) X^β/(β φ(m))` in class b mod m when the primitive real character conductor divides m. No assumption of effective constants or GRH.

Set `T=t³, z=exp(t⁶)` and

```
    M = L · ∏_{3≤q≤10t prime} q^{30t} .
```

Thus `log M=O(t²)`. In `p≡1 mod M` the part of `p 2^i ±1` or `p±2^i` on odd primes `q≤10t` is exactly that of `2^i±1` in absolute value (matching signs) for `1≤i≤T`. Indeed `ν_q(2^{2i}−1)≤ν_q(2^{q−1}−1)+ν_q(2i)<30t` by the order and lifting the exponent. At each prime `10t<q≤z` forbid the unit classes

```
    2^i, 2^(−i)   (1≤i≤t),     −2, −1/2          modulo q.
```

Write `b_q` for the number forbidden after removing coincidences. Define `V=∏(1−b_q/(q−1))≥exp(−O(t log t))`. Thus on surviving primes, at every `1≤i≤t`, a divisor of `p 2^i−1` or `p−2^i` either divides `2^i−1` or exceeds z. Likewise a divisor of `2p+1` or `p+2` either divides 3 or exceeds z.

**Lower bound.** There are `≫ XV/(φ(M) log X)` surviving primes in `(X,2X]`. To spell out the uniformity, truncate inclusion–exclusion on forbidden primes at the nearest odd depth to `t³` (either in a tie), giving a lower bound. On uniform unit classes at the sieve primes the L¹ error against the true indicator is at most `μ^k/k!` at depth k by Bonferroni, `μ=Σ b_q/(q−1)=O(t log t)`, hence `o(V)`. The number of class terms and each modulus are `≤exp(O(t⁹))`. Use the stated PNT on ψ in the interval: all accumulated errors are negligible, as are prime powers (one can bound their contribution term by term). For the possible exceptional term integrate the truncated sum times the primitive character over the same uniform unit classes with `p≡1 mod M`, adjoining any extra conductor factors. This gives exactly the PNT character weights by orthogonality, zero on a class whose modulus is not divisible by the conductor. The L¹ error still suffices since `|χ|≤1`. If all conductor primes are ≤`10t`, the conductor is `≤exp(O(t))` since a primitive real conductor divides 8 times the product of its odd primes; Siegel gives `(1−β) log X→∞`. Otherwise at any conductor prime `q>10t` the exact allowed classes have mean character of magnitude at most `b_q/(q−1−b_q)<1/2` (zero outside the sieve range), by CRT and nontriviality. The interval weight `∫_X^{2X} u^{β−1}du` is at most X. Thus neither case can cancel the main term. Divide by `log(2X)`.

**Upper bound used below.** In any one progression modulo `M D₀` already fixing `1 mod M`, even counting integers, survivors number at most

```
    O( XV w(n)/(M D₀) + exp(O(t⁹)) ),
    w(n)=∏_{q|n, 10t<q≤z}(1+6t/q),                                    (9)
```

provided n contains all sieve primes dividing `D₀`. Use the even Bonferroni truncation, omitting those sieve primes outright. Replacing `q−1` by q in V costs `O(1)` since `Σ_{q>10t} t/q²=O(1)`. The omitted factors cost at most `w(n)`. Each class term has rounding error `O(1)`.

## 10. Simultaneously killing large primary levels at small binary phases

We prove the third property. Fix `S=2^i, 1≤i≤t` and a chain level `h>z`. There are two cases:

```
                 p S≡1 mod h                p≡S mod h
                 h|Q+S                      h|S Q+1
                 h|S a+1                    h|a+S
```

The lower lines use `Q≡−1/p, a≡−p mod h`. First let `h≤X^.7`. Since `Qa=ph+1`, at least one of `Q,a` is `≤2X^.85`; call it n. For each h,n, `p` is in one class modulo `h n` by the top congruence and `ph≡−1 mod n` (`(h,n)=1`). The sum of `O(1)` counting errors is `X^{.85+o(1)}` by the divisor bound on `n+S` or `S n+1`. The main upper bound is `O(X S log X/z)`: for fixed h, n runs in a single class modulo h starting at `≥h/(2S)` by the lower lines, hence `Σ 1/n ≪ S log X/h`.

For `h>X^.7`, the last line gives `a≥h/(2S)` and `Q≪XS`. Thus `r=(p(Q+h)+1)/(2Qh)≪X^.3 S` since the middle line also gives `Q≥h/(2S)`. Write `k=(Q+S)/h` or `(SQ+1)/h`, respectively; `k≪X^.3 S²`. Now `Q+h | 2 r h²+1` by the chain equation. In the first case `(k+1)h≡S mod Q+h`, in the second `(k+S)h≡1`. Thus `Q+h` divides `2rS²+(k+1)²` or `2r+(k+S)²`, respectively. Each pair `(k,r)` leaves `X^{o(1)}` choices, since `Q+h` and k fix h and Q, hence p. This contributes `X^{.6+o(1)}`. Summed over i these errors and main upper bounds are negligible compared to §9's prime count. All remaining levels with either positive phase divide `2^i−1`.

## 11. Large binary charges are simultaneously absent

Here the same thin set is essential. A bound for ordinary primes losing `1/V` need not work at the first exponent above t. Only `O(log X)` exponents occur: in sorted `2/p` triples the first denominator is `O(X)`, the next is `O(X²)` from the reduced residual, and the last `O(X⁴)` from clearing the first two.

**Main two shapes.** Suppose a pair of entries supplies `pS` or `p/S`, `S=2^i`, `i>t`. The pairs are `(u,p S u)` or `(p u,S u)`. In the first case

```
       K=2 S u−p S−1,     K v=p S u,     K | p(p S+1)
```

with v the remaining denominator; in the second replace `p S+1` throughout by `p+S`. Indeed K is odd so divides `p u`. Removing a factor p from K if present gives a divisor j of `p S+1` or `p+S`. With B the complementary factor, the possible residues modulo S are

```
   p S+1 :      (−1,−1) or (−1/p,−p),
   p+S   :      (−1,−p) or (−p,−1).
```

These follow from K modulo S. In particular `F=min(j,B)` is either `−1`, `−p`, or `−1/p mod S`.

**Middle range `t<i≤T`.** Here `F≤X^{.5+o(1)}`. Write `F=m n` with m its part supported at primes ≤`10t`. Thus `m|S+1` and `(n,M)=1`. At fixed F we have one p class modulo n from divisibility. When `F≡−p` or `−1/p mod S`, there is also one p class modulo S. Hence in (9) take `D₀=n S/L` in those two cases, and `D₀=n` in the `−1` case. All rounding errors together are `X^{.5+o(1)}`. To sum the main terms use the following estimate in any one residue class modulo a power of two R, for `1≤U≤X`:

```
       Σ_{U≤n≤X, n≡b mod R} w(n)/n ≪ log X/R + exp(O(√t))/√U .          (10)
```

Expand `w(n)=Σ_{e|n} c_e` over odd squarefree products of sieve primes. At each e the harmonic sum costs `O(log X/(eR)+1/max(e,U))` by CRT. Use `Σ c_e/e≪1`, `Σ c_e/√e≤exp(O(√t))` by comparison with the sums of `6t/q²,6t/q^{3/2}`.

For `F≡−1 mod S`, n lies in one class modulo S and `n≥S/2`: indeed `n≡−(S+1)/m mod S`, where either `m=1` or `m≥3`. For the other two residues `mn≡−1 mod L` since `p≡1 mod L`. This forces

```
                  n≥max(1,L²/(8S)).
```

Indeed if `n<L/2`, then `(S+1)/m≡−n mod L` is at least `L/2`, while `mn≥L−1`. Apply (10) with `R=S` in the first case, or `R=L` in the other two, remembering the extra factor `L/S` from `D₀`. Per m the sum of `w(n)/D₀` is therefore

```
                 ≪ log X/S + exp(O(√t))/√S.
```

Multiplication by `τ(S+1)=S^{o(1)}` and summation over dyadic `S≥L` leave `o(1/log X)` by the choice of t. This proves negligibility relative to §9.

**Tail `i>T`.** Here crude integer counts suffice since `S≥2^T` overwhelms `M/V`. For `p+S` count using the factor `f≡−1 mod S` up to `2X+S`, costing `O(X log X/S+1)` by summing `O(X/f+1)`. For `pS+1` and both factors `−1 mod S`, use the smaller up to `√(2XS+1)`, costing `O(X log X/S+√(X/S)+1)`. For the remaining pair, use `j≡−1/p mod S`. If `j≤X^.25`, sum `O(X/(Sj)+1)` by CRT. If `S≤X^.25` one may instead sum this bound with the smaller factor in either role up to `√(2XS+1)`. Finally if both S and j exceed `X^.25`, then `k=(p(S+j)+1)/(Sj)` is integral and `O(X^.75)`. Now `S+j | k S²+1`, giving `X^{.75+o(1)}` possibilities by the divisor bound. These estimates sum to a negligible count.

**Pure 2-powers from pairs.** At ratio S the entries are `u,S u`, giving `K=2 S u−p(S+1)`, `K|p²(S+1)` by the same calculation. Write `K=p^e j, 0≤e≤2, j|S+1`. For `S≥4` the case `e=1` would require `j≡−1 mod S`, impossible. Otherwise `j≡−p` or `−1/p mod S`. For `i≤t+1` this is equally impossible. For `i>t+1`, j and `(S+1)/j` are both `−1 mod L`, so `S+1≥(L−1)²`. Each j fixes p modulo S. For `i≤T` use (9) with `D₀=S/L,n=1`; the relative harmonic cost `τ(S+1)L/S` summed from `S≫L²` is `o(1/log X)`. For `i>T` use `τ(S+1)(2X/S+1)`.

**Remaining generators `2z₀/p`.** Since `z₀>p/2` and `p²∤z₀`, the only additional possibilities are `S/p` with `z₀=S/2`, or S with `z₀=p S/2`. For `i≥3` this slot is even; the other two have ratio odd to even with 2-valuation `1−i`. In the first case their residual is `(S−p)/(p S/2)` in lowest terms; in the second it is `(S−1)/(p S/2)` before reduction. If `p|S−1` in the second case the reduced denominator is `S/2`, so `(S−1)/p|S/2+1`, whence `(S−1)/p|3`, costing at most two p per S. Otherwise the reduced pair ratio must have numerator times denominator dividing `p S/2` by (M)'s elementary splitting calculation. Thus the residual numerator divides one of `S/2+1,S/2+p,1+p S/2`. In the first case `S−p` therefore divides `S+2,3S` or `S²+2`, costing `X^{o(1)}` possibilities at each S. In the second case `S−1` must divide `3,2p+1` or `p+2`. For `i≤t` this contradicts the small-factor property of §9. For `t<i≤T` each of the latter two divisibilities fixes p modulo `S−1` with `gcd(S−1,M)≤3` by `p≡1 mod M`. Use (9) with `D₀=(S−1)/gcd(S−1,M)`, `n=S−1`, noting `w(n)≤2^{ω(n)}=S^{o(1)}`. For `i>T` again use `O(X/S+1)`. This finishes the second property.

**Positive control, scope and decision.** The surviving primes have density `≥exp(−O((log log X)²))` relative to primes on the stated interval. Even Vaughan's classical ES exceptional-set upper bound `≪X exp(−c(log X)^{2/3})` (`STATUS.md` §1A) leaves soluble examples. None of the preceding exclusions needs this comparison. F1 uses p-field slots, not specialization to squares; F2 the width and word exit are for four; F3 no strict-type transfer to composites; F4 no claim of a star zero or of excluding all marked words. The obstructed population is thin, not a prime-density model for ES failure. This exhausts the **binary** second-charge pivot as a universal way of forcing a new output. An argument using genuine odd-prime debt on both rows would still need to force that debt and its cancellation.

## 12. Allowing all bounded odd-prime defects

**Extension of §8(2) (PROVED relative to the same inputs).** For any fixed `C≥1` allow each assisting generator from §6 to have arbitrary valuations at 2 and p and **both** remaining numerator and denominator at most C, after reduction and removing all powers of 2 and p. Use generators only at signs `±1 mod h`, as before. They may come from any one-odd donors. Do not bound the odd parts of *products*, the number of factors, or the sizes of any of the primary `pQ` at h. There are again infinitely many hard primes on which every exit in this enlarged §8(2) rule forces `h|p−1` and hence already has a marked output at the same Z. We do **not** extend the assertion of §8(1) about the specific output. The thin set here may depend on C. This does not treat arbitrary exponents at even a fixed odd prime **in an individual assisting generator**.

*Proof.* We give the changes to §§9–11. The aim is to exclude, whenever `h∤p−1`, every positive-sign charge of nonzero p-valuation and every negative-sign charge of zero p-valuation. This suffices by the same sign argument, since the nonzero p-valuations are all ±1. Put `C₀=10(C+1)²`. At the sieve primes forbid the unit classes

```
    B/A for (A,B)=1, A≠B, odd parts ≤C, max(ν₂(A),ν₂(B))≤t;
    −V/U for 1≤U,V≤C₀.
```

This is `O_C(t)` classes per prime since only one side can be even. In M and the sieve cutoff replace `10t` by `K_C t` with a sufficiently large fixed constant (at least ten times the implied constant). The §9 proof applies verbatim to the estimates with constants depending on C, changing `6t` in (9) to `O_C(t)`; the conductor with only small primes is still polylogarithmic. At `q≤K_C t` the comparison of valuations for `pA−B` against `A−B` up to exponent i=t needs only `0<|A−B|≤C·2^t`, and similarly `Up+V` against `U+V`. Thus any divisor ≤z of `pA−B` from the first line divides `A−B`, and analogously for the second line. We take X sufficiently large in terms of C throughout.

**Large h at a positive phase.** Orient a nonzero p-valuation as `pA/B`. If `h|pA−B`, with charges in the first sieve line, then `h≤z` gives `h|p−1` and `h>z` is again negligible. Indeed the two divisibilities in §10 become

```
                     h | BQ+A,       h | A a+B.
```

Here both A and B are units at h. The small-h count of §10 (`z<h≤X^.7`) applies with `S=max(A,B)` in the estimates. For `h>X^.7`, put `k=(BQ+A)/h`; now `Q+h | 2r A²+(k+B)²` since `(k+B)h≡A mod Q+h`, giving the same bound. The case `A=B=1` already requires `h|p−1`.

**Charges `pA/B` from pairs at high 2-valuation.** Let `i>t`, E the even one of A,B and c the other, so `2^i≤E≤C·2^i`, `1≤c≤C`. The pair is `(p A u,B u)` and

```
   K=2ABu−pA−B,       K v=p ABu,       K | p(pA+B),
```

since K is prime to AB. Removing one factor p from K if present gives `j|pA+B`. Modulo E the two factor residues (j and its complement) are

```
   E=A :  (−c,−1) or (−c/p,−p),
   E=B :  (−pc,−1) or (−c,−p).
```

For `t<i≤T` let F again be the smaller factor. A useful modification is `m=gcd(F,M), n=F/m`; no lifting estimate to depth T is needed. We have `m|E+c` since `p≡1 mod m`; F is odd. The divisibility condition fixes p modulo F and extending M by F costs exactly n, even if m and n share a prime. In the p-dependent cases the extra dyadic modulus costs `2^i/L` as in §11. Thus the same (9) applies with these `D₀` and n. To check (10)'s lower cutoff, put `m′=(E+c)/m`.

* In the p-independent case `mn≡−c` or `−1 mod E`, so `n` or `cn` is congruent to `−m′ mod E`. Thus `n≫_C E`: if `m=1` use the original congruence, otherwise `m′≤(E+c)/3`. Use the one class for n modulo `2^i` in (10).
* Otherwise the corresponding congruences hold modulo L. If `n<L/(2C)`, then `m′≥L/2` and `mn≥L−C`, whence `n≫_C L²/E`; this bound holds also for larger n. Use (10) modulo L.

This reproduces the middle estimate, with `τ(E+c)=E^{o(1)}` choices of m. For `i>T`, in the `E=B` case use the factor `−1` or `−c mod E` up to `pA+B≤2CX+E`. For `E=A` in the first case use the smaller factor `−1` or `−c` up to `√(2XE+C)`. For the last case the same short-factor bounds by CRT apply, and when `E,j>X^.25` we have `k=(p(E+j)+c)/(Ej)` integral and `E+j | kE²+c`. This completes the tail just as in §11.

**p-free ratios from pairs.** At `E/c` the calculation gives `K=2Ecu−p(E+c)=p^e j` with `0≤e≤2` and `j|E+c`. If the pair is odd over odd its ratio has bounded numerator and denominator and can have negative sign only at bounded h, which already divides `p−1`. Likewise discard `E≤4C` for this purpose. Then `j≡−c mod E` is impossible: a proper divisor is at most `(E+c)/3` and the full divisor also fails. This excludes `e=1` and all `i≤t+1` since then `p≡1 mod E`. Otherwise `j≡−cp` or `−c/p mod E`, so j and its complement are at least `L−C` and `L−1`, respectively. Thus `E≫L²` and each j specifies p modulo `2^i`; the pure-power estimates of §11 apply.

**Generators from one slot.** For `p∤z₀`, `2z₀/p=E/p` with `E=2^i R>p`, R odd and `R≤C`. As in §11 the other two slots give a reduced ratio `b/(2^{i−1} c)` with `bc|pR`, and `E−p | b+2^{i−1}c`. Replace p inside b or c by E; the right hand side is then one of boundedly many positive integers of polynomial size, costing `X^{o(1)}` choices for p. For `p|z₀`, write `2z₀/p=E=2^i R`. Bounded E is again harmless. At `i≥2` the same ratio calculation gives `E−1 | 2Rb+c` when `p∤E−1`. With `bc|pR` this is either bounded or `E−1|Up+V`, `1≤U,V≤C₀`. When `p|E−1`, instead `(E−1)/p | 2Rb+c` with `bc|R`, costing boundedly many p per E. In the affine case §9 as modified forces `E−1|U+V` for `i≤t`, hence bounded E. For larger i, `gcd(E−1,M)≤U+V`; after cancelling any common coefficient factors, (9) costs `≪_C w(E−1)/(E−1)` relative to `XV/M`, besides rounding, through i=T. Beyond T use `O_C(X/E+1)`. These are negligible as before. This proves both sign exclusions, and hence the extension. ∎

The obstruction is local to these **positive-phase primary levels**. Neither §12 nor §8 forces any chain to exist. For a direct proof one would still have to secure the old word supply, use growing odd charges or leave these anchors entirely.

## 13. Last attack: can unbounded odd charges force the pair?

Return to **two actual chain rows**, one on each side, `pQ` divided by `pS` as in §6, now without imposing any restriction on prime factors of the two prices. A necessary joint divisibility turns out to make even this growing supply sparse over a whole interval of scales. We count the pair itself, not just primary levels or prime supports. This argument does not use the sieve.

**Scale gap (PROVED relative to the elementary divisor bound).** For `X<p≤2X`, `U≥2`, all but

```
              O( X (log X)²/U^{1/4} + X^{.97+o(1)} )                      (11)
```

hard primes satisfy the following: every such paying pair has either

```
        h≤X^.05 and S<U,           or          h>X^.05 and S>X^.01.
```

Thus for example `U=(log X)^16` leaves `o(X/log X)` exceptional primes. On the thin primes constructed in §12 one can instead take `U=exp(t³)`, `t=⌈64 log log X⌉`, and lose only a negligible fraction of those primes. This is a restriction on *where* to force a payment, not a way to turn an almost-all fact into a pointwise proof.

**The joint price.** Suppose `h≤X^.05` and `S≥U`. We need only the following consequences, with S even and `h>1` odd:

```
     h|pS−1,      j|pS+1,       S|pj+1,       S|(ph+1)² .                (12)
```

The first is the neutral sign, the next two come from the second chain equation, and the last follows from the actual price: (7) gives `4S | a Q²` with `aQ=ph+1`. The crucial fact is that a large part of S then occurs **simultaneously** at both levels with the same residue. Write

```
       g=∏_{q^e || S} q^{⌈e/2⌉},     D=S/g,      B=(pS+1)/j.
```

Then `D|g`, `g|ph+1`, `j≡h mod g` and `B h≡1 mod g`. Also `h≠j` since h is odd and divides `pS−1`. We count all configurations (12) in the sense of bounding their projection to p. All integers in the count have polynomial size since `S≤(ph+1)²`.

**Short-factor counts.** At fixed `h,S,F`, where F stands for j or B, p is in one class modulo `S h F`: use the opposite signs at h and F, and additionally `p≡−1/j` or `p≡−B mod S`. These moduli are pairwise coprime by (12), in particular `(h,F)=1` by oddness. The count costs `O(X/(S h F)+1)`. Regardless of cutoffs on F, summing the first term over both choices, h and S, costs `O(X(log X)²/U^{1/4})`. Indeed at each S we have `F≡h mod g, F≠h` or `Fh≡1 mod g, Fh>1`. At least one of h,F is `≥√g`; hold the other fixed and sum reciprocals in the prescribed residue class from `√g` on, getting `O(1/√g + (log X)/g)`. Sum harmonically in the other variable, then use `g≥√S` and sum `S^{-5/4}`.

If `g≤X^.4` take the smaller F, at most `√(2XS+1)`. At fixed h,g and `D|g` this leaves `O(√X)` choices by the progression modulo g since `S≤g²`. Rounding therefore costs `X^{.95+o(1)}` in total. For `g>X^.4` write

```
              ph+1=g m,          j=h+g n,          B h=1+g l.
```

Here n and l are positive since `g>h` and `h>1`. If `min(n,l)≤X^.9/g`, take the corresponding F in the short-factor count. There are at most `2 X^.9/g` choices per h,g,D even when `g>X^.9` (then none); the rounding cost is again `X^{.95+o(1)}`.

**Long factors: switch to the overflow quotient.** Multiplying `j B=pS+1` by h gives

```
            b = mD−nl > 0,          bg = hl+n+D .                       (13)
```

Since `B≡−p mod S`, we have `l≡−m mod D`. Also `n≡−hl mod D` by `D|g`. Consequently `D|hm²−b`. Importantly this last dividend cannot vanish. If `D>hm` then `n≥hm` and `l≥D−m`, contradicting `nl<mD` for `h≥3`. Thus `D≤hm` and `b<mD≤hm²`.

Both factors now exceed `X^.9/g`, so `nl<mD≪XhD/g` gives `max(n,l)≪X^.1 hD`. From (13) and `D≤g`,

```
                    b≪X^.1 h²,        m≪X^.6 h.
```

At fixed h,m,b there are only `X^{o(1)}` choices of D by the nonzero dividend just proved, then `X^{o(1)}` choices of n,l by `nl=mD−b`. Equation (13) fixes g, hence p. This costs `≪X^{.7+o(1)} Σ_{h≤X^.05} h³ ≤ X^{.9+o(1)}`. This completes the small-h part without a bound on S other than that forced by payment.

**Large h, modest S.** For `h>X^.05`, `S≤X^.01`, repeat §10's first column, now at every integer S. In `h≤X^.7` each of `Q+S` and `Sa+1` is available for divisor switching. The estimate there is `O(X S log X/X^.05)+X^{.85+o(1)}` per S since `h>2S`; summation costs `X^{.97+o(1)}`. For `h>X^.7`, the bounds on r and k there give `X^{.6+o(1)} S³` per S or less. This proves (11).

**Final scope.** The overflow argument uses the legitimate price and both actual inverse congruences, not just the signs of two factors or a formal valuation cancellation. It does not cover synthesizing S without the second row, or exclude jumps in either surviving scale range. In particular neither the supply of a new positive pair nor a globally successful descent has been established. No ES conclusion.