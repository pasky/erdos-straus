# FLAT — the forced donor at 37 and a square divisor budget

## §0

Result: At a Mordell prime under [MIDDLE](../z127/MIDDLE.md) (6) at exact three, 37 supplies a winding-two donor at **both** portals with first label 2. Thus not even a five-step approach to 2 can exist; in particular K4 misses and **every** `p+4v` lacks opposite divisors mod `4v` for `p∤v`. The same absences hold at the unrestricted odd O minimum `r>3` outside `p≡1 mod 124320` on the Mordell classes. But at **all** levels with either prime corner dividing `p+4v`, the opposite and mixed tests (2) are arithmetically impossible even without the price hypothesis.

Label: PROVED (computer-assisted) rel. [CORNERS](../z128/CORNERS.md) §§1–3, MIDDLE §§3–4, [ORBIT](../z128/ORBIT.md) §§1,3 (positive legs and even donors), [MINWIND](../z115/MINWIND.md) §1 (K4), hence their positive dictionary inputs; one exact Python gate check, no independent replay yet.

Scope: No narrow cut assumed. A Mordell prime means `p mod 840 ∈ {1,121,169,289,361,529}`. No argument forcing a five-step approach, a reduction from the general minimum to high price, or ordinary ES.

Review: none

Triage: BARRIER-SCOPED (§4; also positive refit and necessary conditions)

STATUS delta: none

| Screen | Here |
|---|---|
| F1 odd squares | The prime corner split `36p+1=qQ` with both primes `3 mod 4` cannot occur at a square. The nonsquare gate also fails there. The square gate gives only even cost. |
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

Use a single M at the central join of two straight approaches to `m=37t`, with `t|105, t≤35`. Denote their respective penultimate labels by x,y. Require `t | 1+xy`; then `z≡−xy mod 37` suffices. To generate approaches, start backwards with m and any positive even x below m; given a decreasing pair a,b with `b>1`, take `c=⌈a/b⌉ b−a` if the ceiling is even and `c>0`. Stop on reaching 1 or after ten steps. Reverse the resulting successful lists, require that the left list starts `1,2`, and sum the step counts. The following z are obtained (the [script](../../scripts/z129_flat.py) checks only the respective target signs):

    8     3 4 7 9 10 11 16 21 25 26 27 28 30 33 34 36
    12    2 5 6 8 13 14 15 17 18 19 20 22 23 24 29 31 32 35

For the remaining square 12 take `1,2,3,28,37,26,15,4,1`, M at depths 3 and 4, S elsewhere, again free at depth one. Indeed `56|p+111` and `37|p+728`. All labels are `≤1295<p`. Exact replay with direct instruction checks on each successful list:

```sh
f=$PWD/scripts/z129_flat.py; d=$(mktemp -d); cd "$d" && (ulimit -v 900000; timeout 60 uv run --offline --no-project python -B "$f")
```

## 2. The two applications

In the high-price case assume exact threes at O exist and their least half middle-sum is `>(3−1/15)√p+1`. CORNERS gives `p≡1 mod 3360` and `36p+1=qQ` with q,Q primes `7 mod 12`. Thus `p≢1 mod 37`: otherwise 37 divides qQ, impossible. By MIDDLE every O three is flat with switch counts 6,6. On such a pair, no shuffle can have a label 2 anywhere. Indeed its rectangle is

    E(i,j)=1+i(1−j/6)X+j(1−i/6)Y,   {1+6X,1+6Y}={q,Q}.

Neither corner is 7 (`p≡1 mod 7`), so `min(X,Y)≥3`. The sum of the coefficients is at least 1 except at the two unit ends (minimize in j for each i). Thus §1's first case contradicts flatness and **the second case necessarily holds**.

Alternatively, suppose merely that the unrestricted odd minimum r at O exceeds three and `p≢1 mod 124320`. Outside `1 mod 3360` ORBIT §3 supplies the same cost-two legs starting at `1,2`; inside it, §1 applies and its first case is again impossible. In particular at these Mordell primes with `r>3`, the least odd E cost s satisfies `r−2≤s≤r+2` by concatenation, including the new range inside `1 mod 3360`.

**Five-step obstruction in either case.** There is no positive admissible five-step arm from 1 to 2 (same instruction and unit tests as §1). Otherwise substitute it for `1,2` on the eight-step donor. The label before 2 on that arm is `1 mod 4` by the rule at even labels, so the join at 2 still has either bit. This gives an O three with label 2 at depth five, impossible in both cases. This uses the unrestricted matching principle of [TWO](../z127/TWO.md) §1, here with the even donor forced. There is also no E one (equivalently no K4, a negative continuant of four positive even digits equal to p): concatenate it with the E two starting at `1,2`, adding the bits at a 1 join as in ORBIT §3. Hence both portal minima among odd costs are at least three. In the high-price case the odd E minimum is three or five.

## 3. Variable-length refits at fixed price

For **any** integer `v>0`, `p∤v`, write `B=p+4v`. In either situation of §2,

    4v ∤ p+kl      for all positive k,l each dividing B or v+1,  p∤kl.     (1)

Indeed a hit would give `kl≡3 mod 4`; orient `k≡3, l≡1 mod 4`. Use

    1, 2, k, 2v, l, 2.

Depth one is free. At k and l use S for divisors of `v+1`, M for divisors of B. At `2v` use M. This contradicts the five-step obstruction. These steps and the seven-step donor tail specify a different exact three, even when the new powers grow with p.

Thus **no** divisor of `B²` can be `−p mod 4v`, equivalently B has no two opposite divisors there: write an arbitrary divisor of `B²` as `a(B/b)` with `a,b|B` and use `B≡p mod 4v`. Likewise no divisor of `(v+1)²` can be `−p mod 4v` if prime to p. Mixed products also count. No large exponent or generation outside the actual divisor budget is allowed. Compare CORNERS (5), which excludes a different single-factor test at every `p+12a`.

A further choice is `k≡3 mod 4, k|4v+1`, retaining `l|B` or `l|v+1`. Require `p∤kl(k+1)`. Replace the first 2 on the arm by `(k+1)/2`, use S at this new label and at k (`k|v+(k+1)/4`), then proceed as above. The join at the final 2 still has either bit. For (1) or this further choice, a factor `l|B` permits replacing `p+kl≡0 mod 4v` by `B/l+k≡0 mod 4v` since l is a unit. Thus, writing `s=B/l` and allowing the interchange in (1), the following specific tests are forbidden:

    s | B,    s+y ≡ 0 mod 4v,     y | B,   y | v+1,   or   y | 4v+1 with y≡3 mod 4.    (2)

In (2) require `p∤y` and additionally `p∤y+1` in the last alternative.

## 4. The prime corners cannot themselves deliver (2)

**Theorem.** Assume only `p≡1 mod 3360` prime and `36p+1=DE`, where D and E are primes `7 mod 12` with ratio in `(5/8,8/5)`. For **every** `v>0` with `D|p+4v`, (2) is impossible, even without the conditions at p. Either corner can be D. This uses neither absence of Type II nor minimality. Example satisfying the arithmetic hypotheses: `p=63841, D=1231, E=1867` (trial division through 252 suffices). The hypotheses do hold in §2's high-price case: in MIDDLE (7), `L=(q+Q−2)/36≥19` from `p≥3361`, and `α²/L²<2/5+1/L` by MIDDLE §4. Hence `α/L<.68` and `Q/q<(3+.68)/(3−.68)<8/5`.

**Proof.** Write `V=4v`. Both primes exceed 270 by their ratio and `p≥3361`. There is an integer c with

    36V=cD+1,       B=DH,        36H=E+c.

In particular `c≡5 mod 12`, `c≥5`, and `H/V=(E+c)/(cD+1)<1/3`. If both divisors in (2) come from B, cancel their gcd (a unit mod V). Now at most one contains D; at least one must since `2H<V`. In either other case s must contain D, as `v+1` and `(V+1)/3` are both below `2V/3` (the cofactor of y in `V+1` must be `3 mod 4` in the last test). Thus in all cases, possibly exchanging the two divisors in the first, we have

    Da+y=tV,    a|H,    y|H or y|v+1 or (y|V+1 and y≡3 mod 4).

Introduce j by

    36y=t+jD,    36a=tc−j.                                           (3)

One has `j≥1`: in fact `y<V`, so `t<Da/V+1< D/3+1`, and `j=0` would give `a=cy`, forcing `c|E` despite `c≡5 mod 12`.

**Both in B.** Here `y|H`, and since `(a,y)=1`, `ay|H`. Consequently `a≤(E+c)/D` by (3), and `c≤36a+36y/D≤37(E+c)/D` by the sum. Thus `c<69`, so `(E+c)/D<2`, forcing `a=1` and `H/y=1`. Now `(tc−36)D=E+c−t`. Since `t<D/3+1` and `E>5D/8`, this forces `tc=37`, impossible.

**Mixed.** Set `f=H/a` and `m=(v+1)/y` or `(V+1)/y` respectively. In the first case set `b=4`, in the second `b=1`. Then `bmy=V+b`. Substitute (3) and set `z=c−bmj`:

    bmt=36b+1+zD,    a=bj+zy,    E+jf=c(tf−1).                       (4)

The first identity gives `z≥0`; if b=4 then `z≡1 mod 4`. If b=1 then `m≡3 mod 4`, so `mt≠37` and `z>0`. Moreover `t≡j mod 4` by (3), giving `z≡j+1 mod 4` for b=1.

Since `tf≥2` and `a≥zy`, (3)–(4) give

    zjf D < 36af = E+c ≤ 2E+jf,    whence zjf < 3.3.

For b=1 the congruence leaves only `z=2, j=f=1`. Then `t≡−D mod 36` implies `t≥5`, so `c≤(E+1)/4`; yet `E=2D+36+2t−c` by (4), contradicting `E<8D/5`.

For b=4 we must have `z=1`. The option `3|j` is excluded by `c=4mj+1≡5 mod 12`. If `jf>1` then `(j,f)=(2,1)` or `(1,3)` since f is odd. From `t≡−jD mod 36` the former gives `t≥10`, the latter `t≥5`. Thus `c≤(E+3)/9` and `E+c<2D`, impossible. Hence `j=f=1`. This leaves a single shape:

    D=(c−1)t−145,     E=(t−1)c−1,      c,t≡−1 mod 3.

Write `c=3C−1, t=3T−1, S=C+T`. Multiplication gives `DE≡1−144+9(2S²−S) mod 27`. But `DE=36p+1≡37 mod 27`, requiring `2S²−S≡2 mod 3`, impossible. ∎

**Gap.** At levels with `D|B`, (2) fails on the full unbounded range, not just for small c. The theorem does not exclude both factors in `(v+1)²` or a different first step. In particular with `k≡3 mod 4`, try **all** `u|(p+k)/4`, `k|u+v`, and `k≡−s mod 4v` for `s|B, s≡1 mod 4`: use the initial labels `1,2u,k` (M), S at k, then (1)'s final three labels with `l=B/s`. Require `p∤uk`. Neither this test nor a nonflat competitor away from these levels is forced. No ES conclusion.
