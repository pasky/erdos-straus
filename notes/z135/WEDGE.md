# WEDGE — moving one borrowed prime from Y to a different X

## §0

Result: On a once-funded Y root an integral switch controlled by `p²−1` gives an X row with exact overrun `min(u,v)/gcd(u,v)`. It cancels exactly when `u|v` (the other orientation is impossible). In §3 row 1 this pays with prime root `r<p` even though **neither** old integral denominator occurs in any ES triple.

Label: PROVED elementary (§§1–4; trial division for the examples). CERTIFIED: the four-slot miss at 12601 in §3 (Python exact divisor enumeration; author and independent Opus replay, not a second engine). Internal; no priority claim.

Scope: A sufficient exit at a prescribed prime, not supply of its hypotheses. All three §3 examples use large Y labels, allowed in [VEER](../z134/VEER.md) §6; none can retain either old integral slot. The two table rows pay (`r<p` only in row 1; `r>p` in row 2). The 12601 control has `r>p` and misses only in the stated slot tests. No conclusion that large labels are needed.

Review: Hostile cross-lab [Opus](../../data/z135/xreview/REVIEW_WEDGE_OPUS.md), `0ddd9d593` on `e3fccb8d7`, ACCEPT-WITH-FIXES. Hand-checked §§1–4, HPARITY interface and F1; independently replayed all three §3 inputs, primalities, switches, size exclusions, both output triples, §4 identities and the 12601 four-slot enumeration and separate solution. No audit of OFFSET or of QUOTIENT/VEER beyond the definitions checked here. These wording and label fixes not separately reviewed.

Triage: NULL (positive conditional-on-input transfer). STATUS delta: none.

**Missing step first.** For a prime `p≡1 (8)` it suffices to find *one* input of §1 passing (2) with `u|v`. The switch need not retain any slot, and demands no second funded root. But forcing even a single eligible seed with an integral switch is a divisor problem of its own (§4); I cannot force this at a prescribed general p.

|Screen|Check|
|---|---|
|F1 odd squares|At an odd square, all primes of `(pR+1)/4` have Jacobi + at R by reciprocity (`2` requires `R≡7 mod 8`); (1) requires `(ef/R)=−1`.|
|F2 numerator eight|The switch uses division by four and an odd pair adding to a multiple of four. No even output coefficient is forced; no assertion at 8/131 or 8/241.|
|F3 composites|Prime p throughout; no prediction for 4545.|
|F4 restricted|The result does not require ★ or a fixed field; no universal assertion at 409, 2521 or 3361. No distance-from-squares hypothesis.|

## 1. The transfer

Fix a prime p and use positive integers throughout. Start at Y with `R≡3 mod 4`, no upper bound, and

    N=(pR+1)/4 = D e f r,     R t=e+f r²,     (e,f)=1,
    r>1 odd,                 (r,D e)=1.                              (1)

Since `4|pR+1` and `R≡3 mod 4`, (1) forces `p≡1 mod 4`. We use this in the §2 contradiction and §3 size bounds; the §4 converse assumes it to recover the residue of R.

Thus `M=e/f`, and r may in particular be a prime with `r∤M` for integral M and `r M|N, r² M∤N`. The quantity `f r²/e` is `−1 mod R`; its numerator times denominator in lowest terms overdrafts N by precisely r (divide that product by its gcd with N). Indeed the three arguments in the reciprocal sum are

    D f r t,     p N,      D e t/r,

where `(r,t)=1` by (1). The third argument has reduced denominator r. The overrun is measured as in z135 QUOTIENT §1, not by the size of an unrestricted residue representative.

Set

    u=4D e t−p r=(p e+t)/(f r).

It is positive and odd. Test

    4 f t u | p²−1.                                                    (2)

On success define

    L = D−(p²−1)/(4 f t u),       v=4L e t−u=(p t+e)/(f u),
    g=(u,v),      B=L/g,      h=f g²,      a=min(u,v)/g,   b=max(u,v)/g.

**Claim.** These are positive integers. At a direct label `0<k<p` they supply a once-funded X root a, of exact overrun a, with

    4/p = 1/(B h e a) + 1/(p B h t a) + a/(p B e t).                (3)

In particular `a=1` pays. No requirement that `u` divide D, nor that it be prime. A drop in overrun only requires `min(u,v)<g r`, but a strict drop alone is not a payment or a license to iterate.

**Proof.** Substitute (1) into `4D e f r t=p(e+f r²)+t` to get the formula for u. Now `f u(4L e t−u)=p f r u−(p²−1)e=p t+e`, which also proves positivity of v and L. The prime p divides neither e nor t, by (1) and (2) respectively. From `u=4D e t−p r` and `(r,e t)=1`, `(u,e t)=1`. Thus the odd g divides L by `u+v=4L e t`. This gives

    a+b=4B e t,      p t+e=h a b,     (a,b)=(h,e)=(a b,e t)=1.       (4)

Indeed `e,t` are coprime by (1), and `a b` is coprime to `4B e t` by the sum. We have `a<b` since equality would give `a=b=1`. For `x=B h e a`,

    k=4x−p=(e+h a²)/t,        (k−p)t=2e−h a(b−a).

The latter is at most `(a+b)/2−a(b−a)≤1−a` since `b≥a+2`. Equality at zero would require `a=1,b=3,e=t=h=1` and `p=2`. This proves the direct range. The ratio `h a²/e≡−1 mod k` is in lowest terms and all letters are units at k, since `x<p` and `k=4x−p`. Its cost `h a² e` divides `a x`, and its exact overrun even on `p x` is a since `(a,p B)=1`. The reserve `e/h` and one copy of a fit x. Equation (3) follows by clearing denominators using (4). ∎

**Relation to earlier work.** Equation (4) is exactly the `4|T` wing of [HPARITY](../z116/HPARITY.md) §2 with its `(A,B,C,D,U,T)=(a,b,e,t,h,4B)`, not a new identity for that wing. Indeed a once-funded integral odd root on X under the analogous coprimalities already gives (4): with `x=D e f r`, `k t=e+f r²`, take the partner `4D e t−r=(p t+e)/(f r)`, coprime to r. The Y input differs in **both** linear equations, `p e+t=f r u` and `p r+u=4D e t`; (2) and gcd division switch between the two systems. The X quotient exchange of QUOTIENT uses a 4-divisible leg; both original Y legs in the second example below are odd.

## 2. The small output has a forced orientation

In (1)–(2) **`v|u` never happens**. More strongly, if `v<u`, then `a>4B` unless `e=t=1`. In that exception there is already a payment: at least one of the odd numbers u,v is `3 mod 4` by their sum, and each divides `p+1=f u v`. For such a divisor q take `c=(q+1)/4`, `j=(p+1)/q`; then `p=4cj−1−j` gives the triple `cj,p c,p c j`.

To prove the restriction, `f u|e²−t²` follows by reducing `p t+e=f u v` and `p²≡1 mod f u`. Suppose `v<u`, `a≤4B` (hence `<4B` by oddness) and `e≠t`. With `x=max(e,t)`, `y=min(e,t)` and `b=u/g=4B x y−a` obtain

    x²−y²=H(4B x y−a),     H>0 integral,     f g | H.

Descend with B,H,a fixed. At `x>y>0` and `x²−y²=H(4B x y+σ a)` with `σ=±1`, set

    z=x−4B H y=(4B y³+σ a x)/(4B x y+σ a).

Then `−1<z<y`: adding the denominator to the numerator gives at least `4B y(y²+x)−a(x+1)>0` since `a<4B` and `y(y²+x)≥x+1`. Also y times the denominator minus the numerator is `(x−y)(4B y²−σ a)>0`, using `a<4B` again when `σ=+1`. The coprime pair `(y,z)` has the same equation with reversed sign, by expansion. Hence we end at `(1,0)`, forcing `H=a=1`. In particular `f=g=v=1`. But the sum of the pair is invariant mod 4, so `e+t≡1 mod 4`, whereas `p≡1 mod 4` gives `e+t≡p t+e=u=b≡−1 mod 4`. This contradiction proves the restriction, since `(e,t)=1`.

Finally if `e=t=1` then `v=r` by the formulas. Here `v|u` would imply `r|4D` by `p r+u=4D`, impossible by (1). Thus `a=1` is equivalent to `u|v`, not just to one of two possible divisibilities.

## 3. Prime-root switches

Here are tuples in the order of §1. The last three columns are the output of (3).

|p|R|e|f|r|t|D|u|v|g|B|k|x|second|third|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|140281|7390483471|13|1|121577|2|163989838|15|18705|15|12|119|35100|757517400|43767672|
|23929|19484390991|35|1|279173|4|11929162|3|31917|3|19|11|5985|16367436|63651140|

For an elementary check of primality of the four p,r use `all(n%d for d in range(2,529))` (all are greater than 528 and less than `529²`); all other checks are substitutions. In particular (2) asks for 120 and 48 respectively. At 23929 the ★ test fails ([FRONTIER](../../FRONTIER.md) §4.14); the paid label need not come from ★.

In both rows no ES triple contains either original integral slot. To see the size test, at a prime `p≡1 (4)` there must be a p-multiple in any triple and not all three can be multiples. In Type II the sole p-free slot is `≤p/2` by the contribution of the others. In Type I write the slots as `x₀≤z₀` prime to p, and `pY`. Then `p|4Y−1`, so `4Y−1≥3p`. Consequently `x₀≤2pY/(4Y−1)≤p/2+1/6`, hence `x₀<p/2`; since `4x₀−p≥3`,

    1/z₀=(4x₀−p)/(p x₀)−1/(pY)> (6−4/3)/p².

Thus no p-free slot exceeds `p²/4`. And if `Y=N`, then `R/N=1/x₀+1/z₀` is reduced, so `R≤x₀+z₀<p/2+p²/4`. The slot `pN` cannot be Type II either: `R/N` has denominator prime to p, so its two unit denominators are either both prime to p or both divisible by p. In the table `p∤D f r t`, `D f r t>p²/4` and `R>p/2+p²/4`. These are deliberately **large** Y starts. The examples do not address scarcity in a short range.

**Why one integral switch is not enough (CERTIFIED four-slot control).** At `p=12601` use `(R,e,f,r,t,D)=(290869298543,214,1,539323,1,7939263)`. Trial division through 735 checks both primes. Again the two input slots miss by size. Now `u=5,v=2563,L=3` and (2) holds but `g=1`. Even if the four integral slots of (3) and its `a↔b` variant from (4) are tried separately, not one can be kept for a payment. Here is a small replay: the slots tested are W and `pW` respectively, residual `k/(pW)` in lowest terms. A two-unit completion requires `i j|pW`, `k|i+j` by dividing the denominators by their gcd. This control only tests these slots at this soluble prime: `4/p=1/3288+1/(6p)+1/(1096p)`.

```python
from math import gcd
p = 12601
for W,k in [(3210,239), (15,59), (1645446,6569183), (7689,30755)]:
    assert gcd(k,p*W) == 1 and W % p != 0
    d = [i for i in range(1,W+1) if W%i == 0]
    d = d + [p*i for i in d]   # 32, 8, 64, 16 divisors respectively
    assert not any((p*W)%(i*j) == (i+j)%k == 0 for i in d for j in d)
```

## 4. What is required to force it

The same substitution giving v gives a useful exact inverse screen. Put

    C=4D f t u−p².      Then       C e=p t+f u²,     C r=p u+4D t².

In particular `C>0`. To get (1) and (2) at the given p one can equivalently choose `f,t,u` with (2), u odd, and require

    C | p t+f u²,       C≡−1 mod 4 f t u.                           (5)

Set `e=(p t+f u²)/C`, `D=(C+p²)/(4 f t u)` and `r=(p e+t)/(f u)`. Keep the original coprimality, oddness and `r>1` tests. Indeed `p e+t≡0 mod f u` by (2),(5), and then `4D e t=p r+u`. Also `(t,f u)=1` follows from `(e,f)=1` and `p e+t=f r u` for f, and `p r+u=4D e t` with `(r,e)=1` and `p e+t=f r u` for u: a prime dividing t and u would divide e and r. Hence `p e≡f r u`, `p r≡−u mod t` give `t|e+f r²` by cancelling p. With `R=(e+f r²)/t`, substitution gives `pR+1=4D e f r`, hence `R≡3 mod 4` since `p≡1 mod 4`.

In particular when `u|v` the last switch asks for the stronger `4 f t u² | C+1`: indeed `C+1=4L f t u`, and `(u,4 e t)=1` in `u+v=4L e t`. This is the ordinary static Type II divisor for `p t+f u²`. Thus trying to manufacture the large underfunded root **backwards** from this branch would be starting with a payment. A supply proof would have to force (1)–(2) with an actual cancellation, or perform a further move when a is not one. Neither follows here from a negative sign, from group generation at Y, or from the unrestricted size of R. No averaging over p enters the switch.
