# FORK — using two crossed cuts, or peeling the square at an inverse mark

## §0

Result: At 3361 a root-preserving Type I fit works on the first two symmetric middle heights; at 7681 these two heights miss on all three faces and root preservation fails **at every height**, but h and k from the third and second heights fit a Type I solution with free letter `a=2`. At 974089 norm division plus a cofactor divisor test (11) lowers the root and changes both slots although the four old reduced slots and every root-one face `(pe+1)/4` with `e|1191, e≡3 (4)` miss.

Label: PROVED rel. [TILT](../z124/TILT.md) §§1–3,5 (positive splice, normalization and payment), [THREE](../z122/THREE.md) §8, [PATCH](../z124/PATCH.md) §4 (symmetric minima and II₁ exclusions), [OFFAXIS](../z124/OFFAXIS.md) §§1–3 (normalization and orbit bound), quadratic reciprocity. The all-twin specialization and cubic parametrization in §§4–5 also use [TWINS](TWINS.md) §§2,8 (`2bc8440fa`, sibling lane). CERTIFIED §§3,5 arithmetic controls (Python trial division and exact integer/rational checks; independent Opus replays below, both §5 primality checks by trial division).

Scope: One prime `p≡1 (4)`. §1's pressure assumes unrestricted odd minimum `r>1`. No such prime was tested. At 3361/7681 unrestricted `r=1`; §3 optimizes only within the symmetric minimum three. No general supply, no step to a smaller odd winding at all primes and no proof of ES. §§4–5 do not assume there are inverse packets at every p. No priority claim.

Review: cross-model Opus 5.5, both ACCEPT-WITH-FIXES on `c4f2f524b`. [A](../../data/z126/xreview/REVIEW_FORK_OPUS.md) `c02e95e6f` checked §0, §§1–3 by hand, independently replayed the rectangles, complete Type I lists via progressions, faces, heights and existence of Type II; not the upstream geometry, symmetric minima or 4545 exclusion. [B](../../data/z126/xreview/REVIEW_FORK_OPUSB.md) `029a61b81` checked §§4–5 by hand incl. the twin shear calculation, randomized identities and independently enumerated reduced packets, all ES completions of the four reduced slots, root-one faces and both examples; not the underlying TWINS compression, OFFAXIS proof or second example's old levels. A1–7 and B1–7 addressed, including replays of the reviewers' stronger controls; fixes not independently reviewed.

Triage: METHOD-CX / NULL (transfer rules; no all-p supply)

STATUS delta: none

| Screen | Check |
|---|---|
| F1 odd squares | The directed odd supply uses the nonsquare sheet. The two-factor transfer with an actual match requires a nonresidue (§2); the inverse seed has negative squareclass by OFFAXIS §1. No inference for scaled solutions. |
| F2 numerator 8 | Width two gives 4. In §3 the output multiplier 79 is odd; none of the arguments imposes doubling. No claim at 241 for numerator eight; 131 outside the prime class. |
| F3 composites | The unit rectangle of winding three at 4545 does not supply the actual factors needed by (4) at its indicated cut (§3). Primality matters to the unit/realization argument and two-orbit bound. We make **no** shortening claim based just on units. |
| F4 restricted | Winding one means full II, not ★ or II₁. At 3361 full II already holds, II₁ fails. Our I transfer produces the previously known SWITCH solution, not a new coverage claim. |

**Screen.** No average or signed-to-positive inference. The tie in §2 is the *particular* residue of a divisor of `p+4BD` modulo a divisor of `p+4AC`, with an exact quotient test. §4 still needs an exact product and a sum divisible by the reduced level **times** the root. §5 uses an actual gcd of the two channels, not a subgroup hit. The example near a square `974089=987²−80` concerns one supplied trace only. We do not extrapolate a fixed family of shifts or primes.

## 1. Prefix erasures beyond the run gcds

Write `r` for the **unrestricted minimum odd winding** at O, and suppose `r>1`. Use the middle depths `s=s′=2r−1` of TILT §§3,5, normalizing each independent forward cut to i odd, j even. Write the states as `(2A;x,y),(2C;X,Y)`. Thus `xy≡p mod 4A` and likewise on the right, with unit residues. A straight match has `q|A+C`; a crossed match has

    q R = p + 4AC,        q ≡ −x, −X,       R ≡ −y, −Y                 (1)

in the respective moduli `4A,4C`, after naming the two crossed factors suitably. In a straight match q may use either selector. A **sum minimum** minimizes `A+C` among all matches at those depths. This is not a minimum over symmetric words (§3).

On the left put

    d_A = gcd(A,(x−1)/4) = gcd(A,(y−p)/4),

and define `d_C` using X,Y. These are integers. In fact if `g,h` are the two contents on the left in TILT §2 (the products below refer to **undoubled** powers), then

    x≡1,   y≡p    mod 4gh,        g | d_A.                            (2)

For this, the negative continuant of an even number `2l` of alternating doubled digits has constant term `(-1)^l`, every other monomial containing a digit of each group. At odd length each term contains a digit of the majority group: use the expansion in disjoint adjacent pairs removed from the list, each such pair contributing `−1`. In TILT (1) at `i−1,j` the undeleted product is therefore 1 modulo `4gh` since `s−1=2(r−1)≡0 (4)` by oddness of r; the deleted product has two odd lengths with opposite majority groups. At `i,j−1` the roles reverse, and the deleted product is `−1 mod 4gh`. A deleted empty prefix contributes zero, and on `j=0` use `y=p K(a₂,…,a_i)`. Both groups occur at `s≥5`, so both gcds use nonempty lists. Finally `g|A` by TILT (6), since the extreme shrink has even label `2A/g`, and the equality defining `d_A` follows from the unit identity. In particular **both** central factors are `3 mod 4` even if both contents are one.

**Erasure rule.** On either side choose independently one of

* keep the depth, dividing A by `α|g` as in TILT (6);
* erase to depth one, dividing A by **any** `α|A` with `A/α|d_A`.

Use β on the right. With j erasures the following table is sufficient to get a positive return of cost `r−j(r−1)/2`:

| existing match | test |
|---|---|
| straight q | `α≡β mod q` |
| crossed (1) | `αβ≡1 mod q` **or** `αβ≡1 mod R` |

Indeed the new depth-one state is exactly `(2A/α;1,p)` with both old residues modulo the new modulus. The unchanged-depth divisors also preserve both selectors. The tests are precisely persistence of divisibility by the indicated factor, since it is a unit against A,C and in the crossed case also against p. Use TILT (7); the **other** crossed factor need not stay fixed. Consequently at a sum minimum all these tests must fail for `j=0` with actual shrink, for `j=2`, and for `j=1` if `r≡1 (4)`. For `r≡3 (4)` the last test makes only an even return. At `r=3` do not count arbitrary one-plus-one misses as new pressure. For instance the `j=2` exclusion implies that at least one of `A/d_A,C/d_C` is greater than one; at `r≡1 (4)` both are. The single-erasure tests use excess phase divisibility even at trivial run contents, not a presumption that every divisor shrink is a legal scaling.

**Smallest crossed-only configurations.** Here take `p≡1 (8)`. At a crossed-only sum minimum `A+C≥4`. Indeed `1,1` erases on both sides. At `1,2` the second launch cannot have `X≡1 mod 8` or both would erase, so `X≡5 mod 8`. But then 3 is a straight hit on the first selector, contrary to crossed-only. There is a further restriction: **if `r≡1 mod 4`, neither side of any middle match can have height 1 or 2**, even allowing straight hits. Height 1 erases, as does height 2 with first neighbor `1 mod 8`. Height 2 with first neighbor `5 mod 8` instead joins **a fresh height-one launch** by the same straight 3, at smaller odd cost `(r+1)/2`. Thus the crossed-only boundary `A+C=4` requires `r≡3 mod 4`. Up to exchange it has just two profiles:

* `1,3`: the height-three first neighbor is `5 mod 12` by the unit condition (1 would erase). At `p≡1 mod 24` the other neighbor is 5 too, so both central factors are `7 mod 12`.
* `2,2`: the two first neighbors agree mod 8 by compatibility, so are both 5, and the same holds for the other neighbors. Both g's are one. There cannot even be a height-one state at this depth **anywhere**, since its first selector and either of these two states would give the straight 3 with smaller sum.

These are restrictions under a hypothetical global minimum, not a claim that absence of a match at smaller depth supplies a height-one state.

## 2. A two-cut Type I refit and its small-factor law

Suppose we have two crossed products, possibly on different optimizers, or on a minimum and a second allowed height:

    P=p+4L=qR,     P′=p+4M=q′R′,     L=AC,  M=BD.                    (3)

They need not be distinct. Choose `h≡3 (4)` dividing P and `k|P′`, positive, with **no** congruence imposed on k. Take a positive a, typically a small representative of a root `a²≡L mod h`. The following tests need only divisors of the two supplied products and exact arithmetic, not the factorization of `ph+1`:

    h | 4a² k + 1,          k | 4M h − 1,          4a | (ph+1)/k.      (4)

If `a²≡L mod h`, the first two are just

    p k ≡ 1 mod h,          p h ≡ −1 mod k.                          (5)

The signs are opposite, not the same. In the first congruence use `p≡−4L`; for the second use `p≡−4M`. At a symmetric cut `L=A²` one can try **either** `±A mod h` without any root search. For nonsquare L the unnormalized first test in (4) still works.

**Payment.** Put `b=(ph+1)/(4ak)`. This is a positive integer by the second and third tests. Now `4ak(a+b)≡4a²k+1≡0 mod h`, and `4ak` is a unit there. With `c=(a+b)/h` the denominators are

    k a c,     k b c,     p k a b.                                    (6)

This is exactly Type I: the ordinary identity follows by summing, `p∤kab`, and `p|c` would give `p|a+b` and `−k` square mod p, impossible by the sign below. No private-gap hypothesis. Equivalently (4) is necessary for this exact choice of `h,k,a` in the Type I parametrization. The additional input is a prescription for h and k, not the ET decoder. With a free and no root condition, `h|P` merely selects h: it is not used in the proof. Without a restriction to actual cut inventories even that selection is empty, since one could backfill L and M by solving `4L≡−p mod h, 4M≡−p mod k` for any Type I solution with odd k. Root preservation, in contrast, is falsifiable independently of any height restrictions.

**Small-factor law.** Put `J=a²`, or use `J=L` if `a²≡L mod h`. Every match satisfies

    h < 4J    or    k < 4M,              max(h,k) < 16JM.             (7)

Indeed `h,k` are coprime odd integers, and

    z = ((4Jk+1)/h) ((4Mh−1)/k) − 16JM
      = (4Mh−4Jk−1)/(hk)

is a **nonzero integer** by reduction of the numerator mod four. If `z>0` then `k<4M`. If `z<0` then `h<4J` since `4Mh>1`. Use `h≤4Jk+1` or `k≤4Mh−1` respectively for the other bound. In fact one can generate the candidates *before factoring either large integer*: try odd `h<4J` with `k|4Mh−1` and odd `k<4M` with `h|4Jk+1`, then check the remaining conditions including (3). When negative and positive branches are separated, `|z|` measures the slack in (7).

At a prime let ℓ be its least quadratic nonresidue. In any Type I parametrization (6), even dropping the odd-product restriction on k, k is a nonresidue: `−k` is a unit square mod h by the first condition of (4), so `(k/h)=−1`. For the odd part of k, `ph≡−1 mod 4k` and reciprocity give `(k_odd/p)=(k_odd/h)` since `p≡1,h≡3 (4)`; if k is even use also `h≡−p mod 8`. If `a²≡L mod h`, then `(h/p)=(p/h)=−1` as well. Hence on this branch

    4 max(L,M) > ℓ.                                                   (8)

These are **relative, size-only** necessary conditions even with all factorizations for free. At `J=a²` the letter is free unless further constrained, and (8) is weak for labels of order `√p`. It is not a general obstruction to transferring between minima: for example a transfer changing both roots need not use (5).

## 3. All symmetric middle-sum optimizers at 3361 and 7681

Use **undoubled** powers, always `G=rev F`. The symmetric odd minimum is three at both primes (PATCH §4, THREE §8); the unrestricted odd minimum is **one** at both. At three, every cut `(i,5−i)` has a reflected copy of the same label `2A` on the other side: the intervening two steps can be taken one on each tape, since `n=m=6` in TILT and reversal exchanges the two indices. In particular `p+4A²` has two factors `3 mod 4` by (1),(2). This applies to **each** middle label even on a shuffle using a straight join. But `p+4` factors as `5·673` and `5·29·53` respectively, all `1 mod 4`, so every such label has `A≥2`.

Here are witnesses for the first two distinct heights A at 3361 and the first three at 7681. For the latter the only `A≤11` with any `3 mod 4` factor in `p+4A²` are `2,5,11`, by trial division. The neighbors use TILT's normalization; the order of q and R is chosen as in (1).

|p|F|i before normalizing|`(2A;x,y)`|`q,R`|
|---|---|---:|---|---|
|3361|`1126,4,3,72,17,1,1`|2|`4;269,13`|307,11|
|3361|`1345,4,63,1,1,1,1`|1|`6;5,677`|43,79|
|7681|`2219,11,44,1,2,2,1`|1|`4;45,173`|43,179|
|7681|`2022,61,13,2,8,5,1`|1|`10;1189,9`|31,251|
|7681|`2272,2,1,1,1,2,1`|0|`22;17,99853`|71,115|

Thus the symmetric middle minimum of `A+C` is 4. **Every** optimizer there has `A=C=2`, no straight hit (no `3 mod 4` factor of 4), and the unique unordered factor pair of `p+16` into `3 mod 4` factors. Both factors are prime, both `3 mod 8`; thus `x,y≡5 mod 8`, `d_A=d_C=1`, both run contents g in §1 are one. This is not a conclusion based on having enumerated sufficiently many minimizing words. The displayed words were found by shortest-path exploration using [VERIFY §4](../z123/VERIFY.md); the proof needs only their multiplication and the lower bound above.

* **3361.** Take `L=4,M=9,h=11,k=79,a=9≡−2 mod 11`. Then `4Lk+1=1265=115·11`, `4Mh−1=395=5·79`, `z=−1` in (7). The quotient `(ph+1)/k=468=4·9·13` gives `b=13,c=2`. This is the Type I solution of [SWITCH §3](../z121/SWITCH.md), from quite different donors. In fact the minimum product **alone** cannot give (4) with `M=L` and `a²≡L mod h`: `h,k` are nonresidues, hence in `{11,307}` by the factorization and reciprocity. Neither ordering meets (5). The change to the second height really matters for this rule.
* **7681.** Neither `h=43` nor `179` works even allowing arbitrary k,a in the Type I test at h: the integers `(ph+1)/4` are `82571` prime and `3·5²·4583`. Neither has `ab` dividing it with `h|a+b`. Moreover neither `(p+h)/4` nor `(h+1)/4` admits `ab` dividing it with `h|a+b` **or** `h|a+pb`. These are the three standard numerator faces, including all actual divisors of both central factors as possible `h≡3 (4)`. The same five tests miss at `31,251`, the only eligible divisors from the **second** height. Thus no second donor whatsoever helps (4) if h stays on either of those two symmetric levels. The failure holds on **every symmetric middle-sum optimizer**, not merely on one word, and extends to the fixed second level. It is not a test of unrestricted optimizers with `r>1`.

**A stronger exclusion with a positive escape.** At 7681, even without limiting h or k to supplied divisors, there are **no** Type I parameters with `p k≡1 mod h`. Hence **no** choice of crossed cuts at any heights works under the root-preservation rule `a²≡L mod h`. This includes arbitrary asymmetric products. In contrast at 3361 the complete list `(a,b,k,h)`, sorting `a≤b`, is `(9,13,79,11),(9,79,13,11)`.

This is a short finite exclusion: `4kab=ph+1≤2pb+1` implies `ka≤⌊p/2⌋`. For each such k enumerate `h|pk−1`, require `ab=(ph+1)/(4k)` integral, and test all factor pairs for `h|a+b`. A second loop uses each `a≤⌊p/(2k)⌋`, enumerates `h|gcd(pk−1,4ka²+1)` and tests integrality of `b≥a`. Necessity and sufficiency follow from the same calculation as (4). Both use the same trial-division routine, not independent reviews.

Instead use k from the second and h from the third height, with a **free**. Specifically `a=2, k=31, h=71` give

    4a² k+1=497=7·71,    4·5²h−1=7099=229·31,
    (ph+1)/(4ak)=2199,   (a+b)/h=31.

Here `a²` is *not* `11² mod 71`. This pays (6), denominators `(1922,2113239,1047212178)`. Among the 30 Type I parameter sets at 7681 with `a≤b` (review A §1b), this is the unique fit with h and k each dividing some `p+4A²` with `A≤11`. The fact that `a=2` equals the first height is incidental for (4). This is compatibility with the actual levels, not a way to force an h,k match or select a. No universal sufficiency of three heights is inferred.

**F3 control.** The MIN/director word at `4545`, `F=(1,3,7,1,1,10,1241)`, gives a unit rectangle at three. At `i=4` the state is `26;293,29`, and `4545+4·13²=227·23`. Even the unrestricted Type I inverse level tests at 227 and 23 miss. There is no Type II at 4545 ([EISEN §9](../z114/EISEN.md)), though other Type I-shaped exits exist ([MINWIND §2](../z115/MINWIND.md)). The algebra of (4) cannot force the necessary actual factors just from unit hypotheses.

## 4. Changing both integral slots at an inverse seed

This second route concerns the **signed** inverse channel, not a claim that a crossed TILT product is already such a seed. Use OFFAXIS (1):

    x+y=n h r,     4Kxy=ph+r²,    (r,h)=1,     F=4Knrx−p=(4Kx²+r²)/h.

Here r is a root, not a winding. K is squarefree; all entries positive, `h≡3 (4)`. The surviving-information question is whether one can split off a factor of h *before* asking for divisors at a new trace.

**Norm division.** Suppose `h=D H`, `H=j²+4K l²`, `H>1`, `j≡1 mod 4K`, `(j,H)=1`, and `H|jx+l r`, allowing signs. Then

    v=(jx+l r)/H,     u=(jr−4K l x)/H,
    DF=4K v²+u²,      (pD+u²)/4=K(D n r x−v²),      u≡r mod 4K.      (9)

Indeed multiplying the second numerator by j gives zero mod H; norm multiplication proves the rest. In particular u is odd and `D≡3 (4)`. This also works for a single mark when the displayed norm division exists.

**Why twins automatically give this division.** Use the compression of [TWINS §2](TWINS.md) at a passing mark. In the notation there the intervening matrix before P in the rescaled basis is `V Vᵀ`, with `V` the first half-product of the alternating shears of magnitude `t=2√K nD`, where D is TWINS' v. Write

    V=[c,t e; t b,j],     H=j²+t² b²,      L=c b+e j.

The entries `c,e,b,j` are integers with `j≡1 mod t²`, `(j,H)=1` by `cj−t²eb=1`, and `jL≡b mod H`. Indeed `jL=b+eH`. In the unscaled basis `((1,0),(w,D))` where `(w,D)` is the signed second column of P, `V Vᵀ` sends the second basis vector to `(2KnD L,H)` in basis coordinates. Thus in ordinary coordinates the full W second column is `±(wH+2KnD L,DH)`. OFFAXIS (5) gives `H|x+nD L r` (choose the sign making the lower entry positive), hence `H|jx+nD b r`. This is (9) with `l=nD b`. Reversing the relative sign convention only negates l. This uses the **off-diagonal** of the half-product as well as the size and congruence of H. The compression and cubic pattern were also found independently here; see TWINS §§2,8 (`2bc8440fa`) for those results and the direct weighted-middle test. No density or field isolation result is needed.

**Pressure at a root optimizer.** For any `t₀>0` with `t₀²≡u² mod 4K`, `(t₀,D)=1`, put `T=(pD+t₀²)/4`, a multiple of K. A pair `a b|T` with `D t₀ | a+b` gives an exact inverse packet with root `t₀` and level D: use multiplier `T/(ab)` and `n′=(a+b)/(D t₀)`, absorbing the square part of the multiplier into the two letters and n′ as in OFFAXIS §1. In particular a pair drawn just from K suffices. If `(r,h)` is lexicographically minimum among exact inverse packets at this prime, **all** these tests with `t₀≤r` must fail since `D<h`. This is an inverse-packet minimum, if nonempty, not a claim of supply, and not a decrease of the trace itself. One may always test `t₀=r`; the condition on `a+b` does not follow from the norm identity. This pressure uses only `D|h, D<h, h/D≡1 mod 4K`, not the stronger norm data of (9).

## 5. A joint cofactor test and a hard example

For the first twin layer put `Q=4K n²D²−1`, `H=Q+2`, `h=D H`. Use `D≡3 (4)`, positive u,b and `w=b+nDu`. As direct packet hypotheses require also `(u,D)=1`, `p∤H` as in TWINS §8:

    pD=4K Q b w−H u²,
    (x,r)=(b,4KnD w+u), (w,4KnD b−u),
    pD+2u²=Q(4K b w−u²).                                            (10)

These are TWINS (13)–(14), or direct expansion. Here (9) at the first displayed packet uses `j=1,l=nD`, giving precisely `v=w`, root u. Rather than moving the whole cofactor Q to the weighted middle, use

    f | gcd(Q,2D u+1),     f≡3 (4),      k=(D f−u²)/4 >0,
    m=(p+f)/(4k u) a positive integer.                                (11)

Choosing f specifies k, but **`4ku|p+f` is a genuine remaining divisibility cost** (B2), plus the parity condition below for the first forced pair. Indeed at `X=(p+f)/4` this prescribes a divisor `ku≡−u³/4 mod f`; the twin supplies the congruence `p≡4u³ mod f`, not existence of that divisor. With (11), `4k(m D u−1)=pD+u²`, so this is a new inverse packet with end 1 and level D, allowing square normalization. More importantly **`m≡−4 mod f`**: (10) gives `p≡4u³ mod f` by `2Du≡−1`, and `4k≡−u² mod f`. Consequently at `X=kmu`:

* if m is even, `2,m/2` are opposite modulo f and their product divides X. This pays Type II; likewise `4,m` if `4|k`;
* if `16|m`, take `a=16ku,b′=1`. Then `ab′|X`, `a+p b′≡0 mod f`, paying Type I. Alternatively `2D³|X` allows `a=1,b′=2D³` by the same congruence. In general with this latter kind of match put `j′=(a+p b′)/f`; the denominators are `X,p(X/a)j′,(X/b′)j′` by substitution. Since `p≡4u³ mod f`, `(p,f)=1` and hence `p∤X,j′`.

This is a constrained way to produce a **new** linked row, not free choice of its factors. In particular `f | K n²−u²` (square `2Du≡−1` and use `f|Q`), and `u²<D f≤D(2Du+1)`, so `u≤2D²`. Only `f|Kn²−u²` needs the restriction `f|Q`; for the payment one can use `f|pD+2u²` instead. This is not a general source of f even given twins.

**The four old reduced slots and root-one faces at divisors of h miss; the new packet pays.** At the prime `p=974089≡529 mod 840` take `K=11,n=1,D=3,b=4,u=13`. Then `Q=395,h=1191,w=43`. The two reduced packets at `N=11·1191²=15603291` have

|x|r|F at x|F at y|
|---:|---:|---:|---:|
|4|5689|27175|1696038863931|
|43|515|291|13896902431|

They are distinct reduced orbits, exhausting the possibilities by OFFAXIS §3. At all four reduced slots **OFFAXIS (7)** misses. In fact no ES solution contains any of those four slots X: with `F=4X−p`, `(F,pX)=1`, no `d|(pX)²` has `F|pX+d`, by the complete divisor test (factor `(FY−pX)(FZ−pX)=(pX)²`). This kind of failure is expected from the much stronger asymptotic exclusion in TWINS §§0,7; the point here is the positive escape. For both `e≡3 (4)` dividing h, namely 3 and 1191, even the full `(pe+1)/4` inverse face misses. In particular the director's Type I escape at 3 for the `u=1` CORNERS family does not extend to this input.

Yet (11) gives `f=79,k=17,m=1102`; at `X=243542` the new linked packet has `x=1,y=42977,r=13`. The trace has **increased**, but the root is below both old minima. This is itself a higher-root opportunity at `D=3|h`; only the **root-one** face there was excluded. The forced II pair is `2,551`; there is also a Type I pair `a=2,b′=29` from the new divisors (`m=2·19·29`), not forced by the parity criterion. In the same construction at `p=5164928370289,b=29839` with all other starting parameters unchanged, (11) gives `m=5842679152`, so the **deterministic** Type I branch `16|m` works. This second example is not claimed to miss at all its old levels. Neither example requires postulating the old integral slots in the output, or excludes other moves on unreduced inputs.

**Replay.** From repository root:

```sh
(ulimit -v 680000; timeout 12 uv run --offline --no-project python -B scripts/z126_fork.py)
```

The script checks prime inputs by trial division, the finite word identities and units by integer continuants, the three faces by all divisor pairs, the global root-preserving exclusions by the two loops of §3, and the four disjointness tests by enumerating the actual two lists in OFFAXIS (7). Rational identities use `Fraction`. It does not recompute the II₁ exclusions, negative centers or geometry. Examples are controls, not frequencies.

**Gap and next test.** At a prescribed prime a small factor alone does not force the pair in (4); in particular changing only the second cut cannot overcome §3. A sharper optimizer test would allow the three roles to be independent, generating the small member of (7) first. Draw a from an end label A or a product AC on a minimum family, take M from a second cut and generate candidates using `h<4a²` or `k<4M` and the indicated companion divisor. Test h against **all** the other crossed inventories, then `4a|(ph+1)/k`. If this fails on all optimizer ties, does one get a cheaper erasure in §1, or can one bound the additional height needed? The 7681 control rules out appealing to root preservation even after lifting all height bounds. The paired tests and the `j=1` parity obstruction at three leave this open. The signed route cannot be substituted unconditionally: even the starting second mark can be absent, and the square budget in (11) is an additional obstruction, not a reason to expect a hit.
