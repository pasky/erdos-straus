# FLAT — the forced donor at 37 and a square divisor budget

## §0

Result: At a Mordell prime under [MIDDLE](../z127/MIDDLE.md) (6) at exact three, 37 supplies a winding-two donor at **both** portals with first label 2. Thus not even a five-step approach to 2 can exist; in particular K4 misses and **every** `p+4v` lacks opposite divisors mod `4v` for `p∤v`. The same absences hold at the unrestricted odd O minimum `r>3` outside `p≡1 mod 124320` on the Mordell classes.

Label: PROVED (computer-assisted) rel. [CORNERS](../z128/CORNERS.md) §§1–3, MIDDLE §§3–4, [ORBIT](../z128/ORBIT.md) §§1,3 (positive legs and even donors), [MINWIND](../z115/MINWIND.md) §1 (K4), hence their positive dictionary inputs; one exact Python gate check, no independent replay yet.

Scope: No narrow cut assumed. A Mordell prime means `p mod 840 ∈ {1,121,169,289,361,529}`. No argument forcing a five-step approach, a reduction from the general minimum to high price, or ordinary ES.

Review: none

Triage: NULL (positive refit and necessary conditions)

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

**Gap.** I cannot force (1) to fail, even in conjunction with both prime corners. A specific remaining test in the high-price case is to take `D` either of q,Q and force a collision involving the actual prime D on a level `v=(cD+1)/144`, `c>0`, `c≡−D⁻¹ mod 144`. Here `D|B` since `36B=D(c+qQ/D)`. One may try both directions of the opposite-divisor test in B, or a mixed split. This is not a reduction to a fixed set of c's or a claim that the collision exists.
