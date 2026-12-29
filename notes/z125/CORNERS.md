# z125 — Which ends can a one-turn exit keep?

## §0

Result: A one-turn refit retaining both outer powers of one symmetric tape is itself symmetric; taking ends from different tapes can instead produce either type.
Label: PROVED rel. the existing positive-word dictionary and slope inequality (§§1–2); CERTIFIED finite checks (§§3–4, coverage there); Assessment (§5).
Scope: A necessary restriction on refitting, finite compatibility test and adverse control for OFFAXIS, not a way of forcing either Type II or ES. No priority claim.
Review: [Opus 5.5](../../data/z125/xreview/REVIEW_CORNERS_OPUS.md), ACCEPT-WITH-FIXES on §§1–3 before the additional controls; [S1 ACCEPT](../../data/z125/xreview/REVIEW_CORNERS_OPUS_S1.md) on §§3–4 additions including independent reduced-packet enumeration via OFFAXIS (4), four divisor tests and the two mixed controls; totals checked against the coverage table, not a second run of its full search. See end.
Triage: BARRIER-SCOPED / DATA / METHOD-CX
STATUS delta: none

### Screens

| Test | Scope |
|---|---|
| F1 | Odd based winding uses the nonsquare sheet (EISEN (5)); a size inequality alone does not supply it. |
| F2 | The positive alphabets have width two, hence 4, not the extra multiplier parity needed at 241 for numerator eight; 131 outside the prime class. |
| F3 | Prime input throughout. An odd return alone, e.g. at 4545, does not force a match. |
| F4 | Full II, not ★ or II₁. 3361 is a positive control for a change of partner, 37 a negative control for the minimum rule. |

We do not average over p, count signed solutions, use a fixed list to cover all primes, or replace a divisor set by the group it generates. The last condition in §2 **still tests B2**. The distinction between fixed-center, symmetric and unrestricted minima is essential.

## 1. Same-tape rigidity

Fix a prime `p≡1 (4)`. Use [SPLICE §1](../z120/SPLICE.md) and [HALF §1](../z123/HALF.md). Lists of positive powers start and end at A, alternating `A=[1,0;2,1]`, `B=[1,−2;0,1]`. A nontrivial based return has `HF=GH`, `H=[0,1;p,0]`. Its winding is the total number of switches divided by four; for a symmetric pair `G=rev F` it is the number of B runs in F. At one turn the two lists `(u,v,w),(s,t,z)` satisfy, equivalently ([BRIDGE (1)](../z121/BRIDGE.md)),

    pt = 4uvw−u−w,       st = vw,       tz = vu.                    (1)

**Lemma.** Take the two *initial* powers `u,w` of any based return, with no minimality hypothesis. If a one-turn return has first tape `(u,v,w)`, then its partner is `(w,v,u)`. In particular taking both ends of a single symmetric word and freely changing **everything else** cannot escape II₁. This is a small consequence of the slope bound: the third test of [DELETE §5](../z124/DELETE.md) never goes beyond II₁ on symmetric inputs. It does not cover the first two tests. It does not bar keeping u and w as the two starts instead.

**Proof.** By [EXIT §6 (lower bounds)](../z123/EXIT.md),

    (2u−1)(2w−1) < p < 4uw,    so    0 < E=4uw−p < 2(u+w)−1.

Write `v/t=m/h` in lowest terms, `v=mb,t=hb`. By (1), `h|u,w` and

    0 < 4uwm−ph = (u+w)/b ≤ u+w.

If `m>h` the middle exceeds `4uw`. If `m<h` it is at most `hE−4uw<0`, since `h·2(u+w)≤4uw`. Thus `m=h=1` and (1) gives the result. For a symmetric input, w is indeed the last power of the first word. ∎

In particular the successful 3361 change in DELETE uses the retained **adjacent** powers `(10,29)`, not the original two ends `(29,29)`.

## 2. Crossing ends; the exact cost of a circular argument

Let `r` be the minimum odd winding among **symmetric** returns (when nonempty). At a given odd cost `j`, sort the symmetric first words by their two ends `(u,s)` and put

    S_j(M) = {u : some such word at cost j has ends u,s with us=M}.

Reversal exchanges the ends. Take two entries `u,w` in this set, with corresponding other ends `s,z`, and put `e=4M−p`. Then `e>0`, and `(M,e)=1`: by the slope bound each initial power is `<p`. A one-turn output with these starts `(u,s)` and these finishes `(w,z)` exists iff

    e | u+w.                                                         (2)

Indeed `e|s+z` too since `us=wz=M` is a unit. Set `t=(u+w)/e, v=(s+z)/e` in (1). Conversely (1) gives `et=u+w`. The denominators are `M,p(M/u)t,p(M/w)t`, checked by substitution. The interiors are discarded. The point of considering `S_j` rather than all divisors of M is to ask what a **minimum** forces before we know of any one-turn return. Without such input (2) is the old opposite-divisors criterion, not new leverage.

**Cost check.** If Type II holds then (2) is automatically attainable at `j=r+2`. Indeed take the paid pair `(P,Q)` in (1) and a minimum symmetric pair `(L,rev L)`. Concatenate

    (P,Q) · (L,rev L) · (rev Q,rev P).

The equation persists under concatenation and star. There is no cost at the seams since both letters are A. This is a symmetric donor whose first word has ends `u,s`. Do the same starting from `(rev P,rev Q)` (also a pair by (1)); it gives `w,z`. Conversely such a match pays by (2). Thus allowing two extra turns just encodes the desired conclusion. In particular if `r` is finite and Type II holds, the least positive odd cost with a match is **either r or r+2**. No assertion here requires a uniform upper bound for r.

At `p=37` this distinction is real. [VERIFY §4](../z123/VERIFY.md) has only two negative cells, one shortest pair at cost three each, giving `(3,1,1,1,1,1,4)` and its reverse. Thus the only M is 12 and `S₃(12)={3,4}` has no match mod 11. Type II holds (e.g. `(1,4,5),(10,2,2)`), so the first match is at five. This is outside the six hard classes, not a counterexample there. The gap between symmetric and global odd winding goes the other way: all successful §3 inputs already have **unrestricted** odd minimum one.

## 3. Finite check on the hard classes

**CERTIFIED finite arithmetic.** [Data](../../data/z125/corners.tsv) and [checker](../../scripts/z125_corners.py). The inputs are the 27 primes from [GEOM_LATTICE §7](../z84/GEOM_LATTICE.md), the known II₁ misses on the six hard classes through `10¹¹`. For each the table gives two seven-run words. Each with its reverse satisfies the matrix equation; the ordered ends cross by (2) at the **first** `e=3,7,11,…` with opposite divisors of `(p+e)/4` (divisors whose sum is divisible by e), in all cases `e≤39`. This refers to the Type II test only. The output is asymmetric. By the II₁ exclusions of that earlier census and [THREE §8](../z122/THREE.md), `r=3` for each of these inputs. The checker verifies the rows, primality, the smaller e tests, the output word equation and the rational identity by cross multiplication; it does not re-establish the census or independently exclude II₁. One author implementation plus independent Opus arithmetic on all 27 rows, including a separate II₁ exclusion at each, but not a rerun of the range census. Run:

```sh
(ulimit -v 680000; timeout 90 uv run --offline --no-project python -B scripts/z125_corners.py --regenerate)
```

**Example.** At 3361 the two words are `(1,281,1,1,4,287,841)` and `(29,478,2,2,2,10,29)`. Both products are `841`. Neither `1+841` nor `29+29` vanishes mod 3, but `1+29` does. We get `(1,290,29),(841,10,29)`. The corresponding triple is `(841,28266010,974690)` up to ordering (use the formula above).

**Selection bias.** The final regeneration explicitly selects a successful Type II window first, then searches for both donors there. Bounds were tuned on the panel. This is evidence for *compatibility* of two symmetric minima, **not** evidence that the minima cause a payment. An exploratory all-path graph run reached a process memory cap at 31081; no negative conclusion was taken from it. The table uses only small integer calculations:

For fixed `u,s` try `F=(u,v,i,j,k,y,s)`. Put `a=ev−s`, `d=ey−u`, `U=4ij−1`, `V=4jk−1`, `B₀=Uk−i`. Multiplying out `F₂₁=pF₁₂` gives

    (4B₀a−eV)d = B₀p + eUa − je²,
    (4B₀a−eV)(4B₀d−eU) = 4B₀²p + e²,                              (3)

since `UV−4jB₀=1`. Try small `i,j,k` and positive `a≡−s mod e`, recovering d from the first line and checking integrality, positivity and `d≡−u mod e`. The code only tries a positive coefficient and allows reversal. A miss would be inconclusive. The second line illustrates the same difficulty in different variables: even integral factors must fit the actual end powers.

**Control for selectivity.** At the reviewer's suggestion I also ran a *fixed*, smaller search `i,j,k≤10`, `0<a≤900`, in either orientation, rechecking every returned word. Count unordered factor pairs of M for which at least one such word was found. `--coverage` gives [these counts](../../data/z125/coverage.tsv), including the **earlier, failing** Type II windows. One author engine; bounded misses are not exclusions. Of the 27 selected windows, 111/154 pairs were found, all pairs in 14 windows. Of the 47 earlier ones, 142/191 were found, all pairs in 28 windows. There is no random sampling here. Even **complete** donor coverage can say nothing about (2).

**A change of type.** At the same M, test instead `e | u+p w`. Then with `t=(u+p w)/e` the denominators are `M,p(M/u)t,(M/w)t` by substitution. Since `p∤u` and `p∤e` we have `p∤t`; this is Type I. This is the classical other residue test, not a transfer theorem. Two exact controls, replayed by `mixed_controls()` separately from the fixed boxes above:

* `p=225289, e=19, M=56327`. The four seven-run words in the script and their reversals supply *all* divisors, with residues `{1,3,4,10,11,12,17}`. No two are opposite. But `1+79p≡0 mod 19`: the same pool works for Type I. One donor uses an interior power 117, outside the coverage box.
* `p=231961, e=27, M=57997`. The word `(59,65,17,39,8,5,983)` with its reverse supplies 59, a generator modulo 27. But even the full divisor set has residues `{1,5,11}`. Neither test passes (`p≡4 mod 27`). Thus *neither* a generator *nor* passing from symmetric ends to all divisors fixes this row. It does not obstruct another row.

**Comparison to the old one-end test (elementary, S1).** [PATCH §5 (6)](../z124/PATCH.md) uses `H=(p−1)/4`, `u|H`, `H/u+t+h=(4ut−1)j`, `h|ut`. At `u=1` this is exactly [López Type A](../../B1_LINE.md): `4t−1 | p+4h` with `4t−1≡−1 mod 4h`. Conversely any such divisor gives t, then j, since `4(H+t+h)=p+4h+(4t−1)`. More generally, if `h|t`, multiplying the PATCH equation by `4u` gives `4ut−1 | p+4uh` with `4ut−1≡−1 mod 4uh`, still Type A. So genuinely extra coverage needs `h/gcd(h,t)>1` dividing u. This does happen: `(p;u,t,h,j)=(193;2,2,4,2),(2521;2,11,22,4),(66529;4,44,16,6)` by substitution, the three Type A misses of STATUS §1F. This does not select u on a minimum.

## 4. A hard test for the *other* route: both inverse marks and all four inventories miss

> **Erratum (z126, scope clarification):** The four inventory misses stand, but this generator always pays Type I off-trace, in two distinct ways ([TWINS §1](../z126/TWINS.md)). At the displayed 753001 trace even unreduced retention fails in the sense of [UNROLL §3](../z126/UNROLL.md); extracting the old factor 11 already escapes.

**CERTIFIED finite instance, relative to [OFFAXIS](../z124/OFFAXIS.md) §§1,3 for the orbit count.** The previous `p=733` example blocks reducing to root one on either orbit, but the second mark `x=4,r=23` already gives `F=3`, with `σ=ρ=1` passing OFFAXIS (7) since `23²≡1 mod 3`. Use the following stronger control instead.

Take `p=753001≡361 mod 840`, `K=11`, `n=1`, `h=s=1191`, `N=Ks²=15603291`. The following are **two distinct reduced** packets of OFFAXIS (1):

| x | y | r | F at x | F at y |
|---:|---:|---:|---:|---:|
|10|2044937|1717|2479|154490147475|
|13|1570916|1319|1467|91168927975|

Indeed `4Kxy=ph+r²`, `x+y=hr`, `(r,h)=1`, `x≤y`, `1<r≤2Khx`. These are all the reduced packets by OFFAXIS §3. For each of the four choices `a=x,y` in the two rows put `F=4Kra−p`. Modulo F the sets of residues

    Div(K a²)     and     r² {1,p⁻¹} Div(K r²)

are disjoint. Replay with `trace_control()` in the script (for a product, multiply the divisor lists; exact, not subgroup closure). I also enumerated divisors of the full integers by trial division; in table order the two set sizes are `(18,36), (6,36), (6,12), (90,12)`. The y-side moduli are around `10¹¹`, so with such short lists their misses are unsurprising. These are only the §6 tests at both **reduced** marks; not an exclusion of other moves, including using unreduced packets. At the different window `M=(p+7)/4=188252=76·2477`, both `1+76` and `1+19p` vanish modulo 7, so both types work. This is a counterexample to a proposed *local method*, not to ES or to any theorem of OFFAXIS.

**How to make more tests (identity, no distribution claim).** Take positive K and b, `h=3(36K+1)` and `3p=4K(36K−1)b(b+3)−(36K+1)`. With `n=1`, use `(x,r)=(b,12K(b+3)+1),(b+3,12Kb−1)` and `y=hr−x`. Expanding gives the two displayed packet equations. The remaining conditions, including squarefree K, primality, coprimality, reduction and the four disjointness tests, are filters, not consequences. `K=11,b=10` gives the table. Nothing here gives even one such packet at an arbitrary prescribed prime.

## 5. Assessment — what would make this useful?

Do **not** look for a theorem supplying symmetric threes everywhere, or for more large pools of paths of equal winding. Try to prove a change of the interior of a minimum word, or to connect two different minima, under the **joint** assumption of no one-turn pair and no cheaper symmetric odd word. For a discriminating first test, hold M fixed and vary the interior via (3) at three. Look for an operation on realized words that strictly decreases the least nonnegative remainder of `u+w mod e` until a match, or forces a Type I exit or change of M. The `231961` control rules out insisting on a payment at an arbitrary fixed M. A proof must address a singleton orbit, not just factor-rich interiors. Test any proposed operation on 37 and on the 27 rows, then without searching winning windows first. Keeping both ends of one symmetric word on one output tape is ruled out by §1 when II₁ fails; simply ranging over divisors of M for the other end asks for (2) itself. No strict change or sufficient multiplicity is known. See also [the review of alternatives](NEWS.md).

**Review dispositions.** Applied the scope, attribution and label fixes. The fixed-box selectivity counts (either orientation, all 27 inputs plus earlier rows) are the author's own calculation, not the reviewer's exploratory count. The repository timeout ceiling is 1800 s; the reviewer was given a smaller local limit.
