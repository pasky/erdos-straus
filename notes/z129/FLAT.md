# FLAT — the forced donor at 37 and a square divisor budget

## §0

Result: For every prime `p≡1 mod 3360` with `p≢1 mod 37`, both portals admit legs from O starting `1,2` at exact cost three if `(p/37)=−1` (so both odd minima are ≤3), two if `(p/37)=+1`.

* At a Mordell prime under [MIDDLE](../z127/MIDDLE.md) (6) at exact three, `p mod 37` must be a **nonidentity square**. The resulting even donor excludes any five-step approach to 2, hence K4 misses, and **every** `p+4v` lacks opposite divisors mod `4v` for `p∤v`.
* At the unrestricted odd O minimum `r>3`, `p≡1 mod 3360` forces `(p/37)=+1` even if `p≡1 mod 37`. On the Mordell classes outside `1 mod 124320`, the same donor and absences as above hold. Outside `1 mod 3360` the donor, five-step and K4 exclusions and the odd-minimum comparison are prior (ORBIT §3 and [TWO](../z127/TWO.md) §1); the extension is to `1 mod 3360` minus `1 mod 124320`, besides the high-price application and §3's divisor tests.
* Separately, given `p≡1 mod 3360` prime and `36p+1=DE` with primes `7 mod 12` of larger/smaller ratio `<8/5`, (2) is impossible whenever either prime divides `p+4v`, `p∤v`. The high-price case supplies these hypotheses; `r>3` alone does not supply the corners.

Label: PROVED §§1–3 rel. [CORNERS](../z128/CORNERS.md) §§1–3, MIDDLE §§3–4, [ORBIT](../z128/ORBIT.md) §§1,3 (positive legs and even donors), [MINWIND](../z115/MINWIND.md) §1 (K4), hence their positive dictionary inputs. §1 table CERTIFIED by class identities (author Python and Opus checks below). §4 theorem PROVED by elementary arithmetic independently; its high-price application uses the quoted bounds.

Scope: No narrow cut assumed. A Mordell prime means `p mod 840 ∈ {1,121,169,289,361,529}`. No argument forcing a five-step approach, a reduction from the general minimum to high price, or ordinary ES.

Review: Cross-lab Opus 5.5, all ACCEPT-WITH-FIXES.

* [A](../../data/z129/xreview/REVIEW_FLAT_OPUS.md) `a19f3ba2b` and [B](../../data/z129/xreview/REVIEW_FLAT_OPUSB.md) `b4d9878ed` checked the note and gate script at `7e5ac0893` (original §§1–3 through (1) and then-current Gap) by hand and replay. A independently regenerated the gate by forward chains and checked both portals by matrices at 105 primes, 200 substitutions, 921 E-one + E-two joins and 1,770 divisor equivalences. B matrix-checked all 35 gate words from the author generator, 395 (1)-built threes, 400 prior ORBIT donors, 200 further substitutions, 36 E joins and 119 `p+1` arms.
* [C](../../data/z129/xreview/REVIEW_FLAT_OPUSC.md) `1e88e206a` checked only the `7e5ac0893..fe97d457a` delta (§0, further choice and (2), §4 and Gap) by hand, replayed 396 arms, the mod-27 identity and 834 corner levels at ten primes, and tested dropped hypotheses. A R1–7, B F1–5 and C §4 items 1–4 addressed here. No upstream re-audit, hypothetical-prime test, independent review of these edits or general priority check.

Triage: NULL (§§1–3 positive donor and necessary conditions); BARRIER-SCOPED (§4 only)

STATUS delta: none

| Screen | Here |
|---|---|
| F1 odd squares | The prime corner split `36p+1=qQ` with both primes `3 mod 4` cannot occur at a square. The odd-cost gate is a Mordell-type identity on a nonsquare class mod 37, unavailable there. The square gate gives only even cost. |
| F2 numerator eight | Width-two tapes, no even-multiplier condition for numerator 8; neither 131 nor 241 is in the input classes. |
| F3 composites | The leg realization and the comparison between exact threes are prime inputs. No formal drop at 4545. |
| F4 restricted | Winding one at O means full Type II, not ★ or symmetric one; at 3361 the asymmetric one already excludes high price by padding. K4 belongs to the other portal. |

## 1. Gate lemma

Let `p≡1 mod 3360` be prime, `z=p mod 37 ≠1`. Write O for the ordinary portal and E for the opposite one. There are directed legs from O to **either** portal, starting with the numerical labels `1,2`, of cost

* three if z is nonsquare;
* two if z is square.

Here the cost is exact, not claimed minimal. The gate does not use primality of the corners.

By ORBIT §1 a positive numerical list from 1 back to 1 of length `4ν` in steps, alternating parity, labels prime to p, suffices if each consecutive triple `a,b,c` passes one instruction:

    S : 2b | a+c;        M : b | p+ac, strengthened to 2b if b even.

The endpoint bit (O=0, E=1) is the parity of the number of M's at **odd** internal depths. At `1,2,c` with `c≡3 mod 4` the instruction is free, so both endpoints are attained.

Use a single M at the central join of two straight approaches to `m=37t`, with `t|105, t≤35`. Denote their respective penultimate labels by x,y. Require `t | 1+xy`; then `z≡−xy mod 37` suffices. To generate approaches, start backwards with m and any positive even x below m; given a decreasing pair a,b with `b>1`, take `c=⌈a/b⌉ b−a` if the ceiling is even and `c>0`. Stop on reaching 1 or after ten steps. Reverse the resulting successful lists, require that the left list starts `1,2`, and sum the step counts. The [script](../../scripts/z129_flat.py) searches only square z at eight steps and nonsquare z at twelve, asserting coverage of all `z≠0,1` except the square 12 by this construction:

     8 steps (cost two)     3 4 7 9 10 11 16 21 25 26 27 28 30 33 34 36
    12 steps (cost three)   2 5 6 8 13 14 15 17 18 19 20 22 23 24 29 31 32 35

For the remaining square 12 take `1,2,3,28,37,26,15,4,1`, M at depths 3 and 4, S elsewhere, again free at depth one. Indeed `56|p+111` and `37|p+728`. All labels are `≤1295<p`. Exact replay with direct instruction checks on each successful list:

```sh
f=$PWD/scripts/z129_flat.py; d=$(mktemp -d); cd "$d" && (ulimit -v 900000; timeout 60 uv run --offline --no-project python -B "$f")
```

## 2. The two applications

In the high-price case take a Mordell prime and assume exact threes at O exist and their least half middle-sum is `>(3−1/15)√p+1`. CORNERS gives `p≡1 mod 3360` and `36p+1=qQ` with q,Q primes `7 mod 12`. Thus `p≢1 mod 37`: otherwise 37 divides qQ, impossible. By MIDDLE every O three is flat with switch counts 6,6. On such a pair, no shuffle can have a label 2 anywhere. Indeed MIDDLE (7), with `L=(X+Y)/6`, gives the rectangle

    E(i,j)=1+i(1−j/6)X+j(1−i/6)Y,   {1+6X,1+6Y}={q,Q}.

Both X,Y are odd since the corners are `7 mod 12`, and neither corner is 7 (`p≡1 mod 7`), so `min(X,Y)≥3`. The sum of the coefficients is at least 1 except at the two unit ends (minimize in j for each i). Thus §1's first case contradicts flatness and **the second case necessarily holds**.

Alternatively, suppose p is a Mordell prime and the unrestricted odd minimum r at O exceeds three. At `p≡1 mod 3360` the nonsquare case of §1 is impossible, so `(p/37)=+1`. For the donor and subsequent exclusions in this branch assume additionally `p≢1 mod 124320`. Outside `1 mod 3360` ORBIT §3 supplies the cost-two legs starting at `1,2` (read from the `3,2,1` end); inside it, §1 supplies them. The least odd E cost s satisfies `r−2≤s≤r+2` by concatenation. This comparison and the following five-step and K4 exclusions for `r>3` extend ORBIT §3 and TWO §1 from outside `1 mod 3360` to outside `1 mod 124320`.

**Five-step obstruction in either case.** There is no positive admissible five-step arm from 1 to 2 (same instruction and unit tests as §1). Otherwise substitute it for `1,2` on the eight-step donor. The label before 2 on that arm is `1 mod 4` by the rule at even labels, so the join at 2 still has either bit. This gives an O three with label 2 at depth five, impossible in both cases. This uses the unrestricted matching principle of [TWO](../z127/TWO.md) §1, here with the even donor forced. There is also no E one (equivalently no K4, a negative continuant of four positive even digits equal to p): concatenate it with the E two starting at `1,2`, adding the bits at a 1 join as in ORBIT §3. Hence both portal minima among odd costs are at least three. In the high-price case `r=3` since MIDDLE §3 excludes Type II, so the odd E minimum is three or five by the same concatenation bound.

## 3. Variable-length refits at fixed price

For **any** integer `v>0`, `p∤v`, write `B=p+4v`. In either situation of §2,

    4v ∤ p+kl      for all positive k,l each dividing B or v+1,  p∤kl.     (1)

Indeed a hit would give `kl≡3 mod 4`; orient `k≡3, l≡1 mod 4`. Use

    1, 2, k, 2v, l, 2.

Depth one is free. At k and l use S for divisors of `v+1`, M for divisors of B. At `2v` use M. This contradicts the five-step obstruction. These steps and the seven-step donor tail specify an exact O three with label 2 at depths one and five, even when the new powers grow with p.

For `k∈{3,7}` on a failed row, `k,l|B` and `l>1`, compare [STARS](../z126/STARS.md) §6 (10)–(11) at `u=1, e=k, a=v, R=l`: `d=(p+kl)/(4v)` is `−1` modulo both k and l. That section already excludes depth-five arms to 2 at `r>3` given its donor (`5 mod 8` divisor of `p+1` or `p+16`). Here (1) allows arbitrary `k≡3 mod 4` and the mixed `v+1` budget.

Thus **no** divisor of `B²` can be `−p mod 4v`, equivalently B has no two opposite divisors there: write an arbitrary divisor of `B²` as `a(B/b)` with `a,b|B` and use `B≡p mod 4v`. Likewise no divisor of `(v+1)²` can be `−p mod 4v` if prime to p. Mixed products also count. No large exponent or generation outside the actual divisor budget is allowed. Compare CORNERS (5), which excludes a different single-factor test at every `p+12a`.

A further choice is `k≡3 mod 4, k|4v+1`, retaining `l|B` or `l|v+1`. Require `p∤kl(k+1)`. Replace the first 2 on the arm by `(k+1)/2`, use S at this new label and at k (`k|v+(k+1)/4`), then proceed as above. The join at the final 2 still has either bit. For (1) or this further choice, a factor `l|B` permits replacing `p+kl≡0 mod 4v` by `B/l+k≡0 mod 4v` since l is a unit. Thus, writing `s=B/l` and allowing the interchange in (1), the following specific tests are forbidden:

    s | B,    s+y ≡ 0 mod 4v,     y | B,   y | v+1,   or   y | 4v+1 with y≡3 mod 4.    (2)

In (2) require `p∤y` and additionally `p∤y+1` in the last alternative.

## 4. The prime corners cannot themselves deliver (2)

**Theorem.** Assume only `p≡1 mod 3360` prime and `36p+1=DE`, where D and E are primes `7 mod 12` with ratio in `(5/8,8/5)`. For **every** `v>0` with `p∤v` and `D|p+4v`, (2) is impossible, even dropping `p∤y` and `p∤y+1`. Either corner can be D. This uses neither absence of Type II nor minimality. Example satisfying the arithmetic hypotheses: `p=63841, D=1231, E=1867` (trial division through 252 suffices). The hypotheses do hold in §2's high-price case: in MIDDLE (7), `L=(q+Q−2)/36≥19` from `p≥3361`, and `α²/L²<2/5+1/L` by MIDDLE §4. Hence `α/L<.68` and `Q/q<(3+.68)/(3−.68)<8/5`.

**Proof.** Write `V=4v`. Both primes exceed 270 by their ratio and `p≥3361`. There is an integer c with

    36V=cD+1,       B=DH,        36H=E+c.

In particular `c≡5 mod 12`, `c≥5`, and `H/V=(E+c)/(cD+1)<1/3`. If both divisors in (2) come from B, cancel their gcd (a unit mod V since `p∤v`). Now at most one contains D; at least one must since `2H<V`. In either other case s must contain D, as `v+1` and `(V+1)/3` are both below `2V/3` (the cofactor of y in `V+1` must be `3 mod 4` in the last test). Thus in all cases, possibly exchanging the two divisors in the first, we have

    Da+y=tV,    a|H,    y|H or y|v+1 or (y|V+1 and y≡3 mod 4).

Introduce j by

    36y=t+jD,    36a=tc−j.                                           (3)

One has `j≥1`: in fact `y<V`, so `t<Da/V+1< D/3+1`, ruling out `j<0` since `36y>0`. Also `j=0` would give `a=cy`, forcing `c|E` despite `c≡5 mod 12`.

**Both in B.** Here `y|H`, and since `(a,y)=1`, `ay|H`. Consequently `a≤(E+c)/D` by (3), and `c≤36a+36y/D≤37(E+c)/D` by the sum. Thus `c<69`, so `(E+c)/D<2`, forcing `a=1` and `H/y=1`. Now `(tc−36)D=E+c−t`. Since `t<D/3+1` and `E>5D/8`, we have `0<E+c−t<2D`, forcing `tc=37`, impossible.

**Mixed.** Set `f=H/a` and `m=(v+1)/y` or `(V+1)/y` respectively. In the first case set `b=4`, in the second `b=1`. Then `bmy=V+b`. Substitute (3) and set `z=c−bmj`:

    bmt=36b+1+zD,    a=bj+zy,    E+jf=c(tf−1).                       (4)

The first identity gives `z≥0`; if b=4 then `z≡1 mod 4`. If b=1 then `m≡3 mod 4`, so `mt≠37` and `z>0`. Moreover `t≡j mod 4` by (3), giving `z≡j+1 mod 4` for b=1.

Since `tf≥2` and `a≥zy`, (3)–(4) give

    zjf D < 36af = E+c ≤ 2E+jf,    whence zjf < 3.3.

For b=1 the congruence leaves only `z=2, j=f=1`. Then `t≡−D mod 36` implies `t≥5`, so `c≤(E+1)/4`; yet `E=2D+36+2t−c` by (4), contradicting `E<8D/5`.

For b=4 we must have `z=1`. The option `3|j` is excluded by `c=4mj+1≡5 mod 12`. If `jf>1` then `(j,f)=(2,1)` or `(1,3)` since f is odd. From `t≡−jD mod 36` the former gives `t≥10`, the latter `t≥5`. Thus `c≤(E+3)/9` and `E+c<2D`, impossible. Hence `j=f=1`. This leaves a single shape:

    D=(c−1)t−145,     E=(t−1)c−1,      c,t≡−1 mod 3.

Write `c=3C−1, t=3T−1, S=C+T`. Multiplication gives `DE≡1−144+9(2S²−S) mod 27`. But `DE=36p+1≡37 mod 27`, requiring `2S²−S≡2 mod 3`, impossible. ∎

**Gap.** At levels with `D|B` and `p∤v`, (2) fails on the full unbounded range, not just for small c. The theorem does not exclude (1) with both factors dividing `v+1`, the further choice `k|4v+1` with `l|v+1`, or a different first step. In particular with `k≡3 mod 4`, try **all** `u|(p+k)/4`, `k|u+v`, and `k≡−s mod 4v` for `s|B, s≡1 mod 4`: use the initial labels `1,2u,k` (M), S at k, then (1)'s final three labels with `l=B/s`. Require `p∤uk`. Neither this test nor a nonflat competitor away from these levels is forced. No ES conclusion.
