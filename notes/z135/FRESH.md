# FRESH — one affine denominator at a prescribed prime

## §0

Result: For a p-free `X=(A p+B)/C` of coefficient height `H` with `4A>C`, every ES completion at X obeys the exact rules (2)–(3) if `p>1000 H⁵` (at `4X−p≥δp`, already `p>1000(1+1/δ)H⁴`); even rescaling any one of the three slots of a certain opposite-sign fresh miss by any positive rational of height `≤c p^{1/5}` can fail at soluble primes.

Label: PROVED (elementary §§1–3, reciprocity only for the sign and ℓ-strength of (5); §§4–5 also relative to reciprocity, PNT in a fixed progression, Mertens, Bombieri–Vinogradov and the lower linear sieve). CERTIFIED: §4 finite comparison (Python, Opus replay) and the two §6 single prime examples (author trial division and integer calculations, Opus SymPy primality checks and independent arithmetic). Only infinitude and hence the two exponent sharpness assertions in §6 are CONDITIONAL on Schinzel H for the indicated polynomials. No priority claim.

Scope: Ordinary primes in the six Mordell classes. One denominator at a time, of **either** type, not necessarily least. §3 concerns `pX` separately. The excluded slope `4A=C` at X includes the small additive gaps, not covered by the classification. The rescaling obstruction concerns one paid-elsewhere family, not a prescribed prime chosen in advance. No proof of ES or eventual ES.

Review: cross-lab [Opus](../../data/z135/xreview/REVIEW_FRESH_OPUS.md), report `cf9888940` on `642ed233b`, ACCEPT-WITH-FIXES. Checked §§0–6 by hand, (4) symbolically, the §4 Python block verbatim, §6 at `t=0,1,2` and both polynomial reductions, gcd chains and fixed-divisor arguments. Independent tests: 204 small-height X at six primes (including pX checks), sampled arbitrary-height tests at eight primes (4763 Type I pairs, three Type II applications of (6)). No direct search in (9), reproof of the sieve inputs, census or priority audit. F1–F6 addressed here; edits not re-reviewed.

Triage: BARRIER-SCOPED (rescaling all three slots of the indicated unpaid row); pointwise test and possible positive applications in §§1–3.

STATUS delta: none.

**Attempt.** At a fixed p, put the p-free legs near rational multiples of p. In the actual Type I determinant `4XY−p(X+Y)` one may vary both the integer content and the remaining slot Y. A rational approximation to **one** slot turns the exact divisor search for the other into a square obstruction with a size gap. On the gap's small side there is an actual positive decoder, but sometimes it forbids *every* switch from a near miss, not just the first rounding. This is different from the first-translate and rounded-pair tests in [z96 CONV §§5–8](../z96/CONV.md), the two-height test for ET letters in [z126 COST3 §2](../z126/COST3.md), and retention of an exact slot in [z132 ISLAND §§1–3](../z132/ISLAND.md). Compare also the fixed-coordinate divisor tests in [z84 GEOM_LATTICE §2](../z84/GEOM_LATTICE.md), [z102 RECORD §§1,5,10–11](../z102/RECORD.md) and [z128 CROSSPAY §1](../z128/CROSSPAY.md). My aim was a payment, not a lower bound for a particular chart.

|Screen|Check|
|---|---|
|F1 odd squares|The Type I sign in §1 uses a nontrivial character; the attempted opposed-sign pair has no Jacobi analogue at a unit square. No assertion about scaled triples.|
|F2 numerator eight|The calculation uses `4X−p`, and the forced `h≡3 mod 4` need not give `ph≡−1 mod 8`. No assertion at numerator eight (131,241) or on the even half of ★.|
|F3 composite zeros|Primality gives the type split and p-units, and is used in the sieve. No transfer at 105,4545 or other restricted composite zeros.|
|F4 restricted zeros|No assertion that a particular chart or the small-coefficient regime suffices at 409,2521,3361. Both positive decoders check the actual integer at p, not just a permitted sign.|

**Exit before estimates.** Write `k=4X−p`, take integers `A,C>0, B` and put

    C X=A p+B,       b=4A−C,       A k−b X=B.                       (1)

Suppose X is a positive integer prime to p, `k>0`, `b>0`. At a prime p, a Type I solution has exactly one denominator divisible by p and a Type II solution has two. Each of the following is sufficient for ES, **without** a height restriction (for the Type I designation in (2) also assume `p∤B`):

* Type I: `B>0`, `h=A/B` an integer `3 mod 4`, and `b|A p+B`. Use

      X,       (A p+B)/b,       p(ph+1)/4.                            (2)

* Type II: for some positive integers `E,c,α`,

      A=b E c α,       B=b E α².                                     (3)

  Use `β=c k−α` and the denominators `X=Eαβ, p E α c, p E β c`. In particular `β>0` follows from (1). When testing (3) it suffices to take `(α,c)=1`: use the reduced ratio `α/c=B/A` and absorb the common square into E.

Adding reciprocals proves these claims. In (2), a p-multiple at the second slot would imply `p|B`. In the small-height regimes of §2 a p-free X automatically has `B≠0` and `p∤B`.

## 1. A square obstruction on the full Type I search

Let p be a hard prime, `χ=(·/p)`, `ℓ` its least positive nonresidue. Suppose an actual Type I completion of X has second p-free slot Y. Put

    T=4XY−p(X+Y),       h=(X+Y)/T.

Thus `T>0`, `p∤T`, and `T|XY` by the third denominator `pXY/T`. Reducing `T=4XY−p(X+Y)` gives `T|X+Y`, `4XY/T=ph+1`, so `h≡3 mod 4`. Also `T|X²` and

    T=kY−pX ≡ −4X² mod k,      T(hk−1)=4X².

For clarity, `χ(T)=−1` as in [z99 RECORDS §1](../z99/RECORDS.md). Write `X=g x,Y=g y` with `(x,y)=1`, `T=g n`. Then `n|x+y`, `(n,xy)=1`, `n|g`, and `4(g/n)xy=ph+1`. At odd primes `r|xy`, reciprocity gives `χ(r)=(−h/r)=(r/h)`. When `2|xy`, `h≡7 mod 8` and the same holds at 2. Hence `χ(T)=χ(xy)=(xy/h)=−1` since `xy≡−x² mod h`.

For (1) define

    L=(b² T+4B²)/k,       Δ=h L−4A².

L is a positive integer by the two congruences for T and B. The identities

    (h k−1)(L k−4B²)=4(A k−B)²,
    Δ k = L+4h B²−8AB,
    Δ(h k−1)=4(h B−A)²,      Δ b² T=(4AB−L)²                         (4)

follow by substitution. In particular `Δ≥0`. If `Δ=0`, we have `A=hB`, so `B>0`. Now `T=4B X/b` by `T(hk−1)=4X²`. Thus `Y=hT−X=C X/b`, giving exactly (2).

If `Δ>0` and `p∤b`, then **`Δ≥ℓ`**: either `p|Δ` or (4) and the sign of T give `χ(Δ)=−1`. Since `h,L≤4A²+Δ`, (4) forces

    k ≤ (1+4A²/ℓ)(1+4B²)+8A|B|/ℓ.                                   (5)

This is one-sided: below this cutoff the estimate does not find Y. No assumption on which factor of `X²` supplies the positive T, the size of Y, or a previous near miss enters (4). In particular if (5) fails there is at most one unordered Type I completion at the prescribed X.

## 2. Type II and a local forbidden interval

Write the two p-multiples in a Type II completion as `p g α, p g β`, with `(α,β)=1`, `α≤β`. Then `k g αβ=X(α+β)`. Since `(k,X)=(p,X)=1`, `k|α+β`; also `(αβ,α+β)=1` gives `αβ|X`. Thus `X=Eαβ`, `α+β=c k`, `g=Ec` (compare [GEOM_LATTICE Thm 1](../z84/GEOM_LATTICE.md)), and

    X=E c α k−E α²,      E c α≤2X/k.

In particular `B≡b E α² mod k`. If `k>|B|` then `X/k≤(A+1)/b` and `b E α²≤4(A+1)²/b`. Therefore

    k > |B|+4(A+1)²/b                                              (6)

forces `B=b E α²`, then `A=b E c α`, exactly (3). The reduced `α/c` is unique since `(α,c)=1`; hence at most one unordered completion of this type. The test uses an actual positive factorization `X=Eαβ`, not just the subgroup generated by its prime factors.

**Pointwise consequence.** Put `H=max(A,|B|,C)`, no primitivity convention needed. For `p>1000 H⁵`, (1) with `b>0` gives `k=(b p+4B)/C>100 H⁴`, so (5) is impossible and (6) holds. In fact this classification needs no character bound or reciprocity: even `Δ≥1` gives `k≤(1+4A²)(1+4B²)+8A|B|≤33H⁴` in the nonrigid Type I case. For `k≥δp`, `δ>0`, it already suffices that `p>1000(1+1/δ)H⁴`. Thus at these heights a negative offset from `A p/C` cannot pay at all, and on the positive side there is only the exact arithmetic in (2)–(3). The constants are not optimized. An input with `b<0` at these heights has `k<0`. One cannot delete the qualification `b≠0`: for `X=(p+k)/4` the choice `A=1,B=k,C=4` has `b=0` and no such inference is made.

For fixed `A,C` with `4A>C`, (5) excludes nonrigid **Type I** offsets in a neighborhood of radius `c_{A,C}√p` around `A p/C` for some `c_{A,C}>0`, while (2) requires `0<B≤A`. **Type II** is rigid over the larger range `|B|<k−4(A+1)²/b` by (6), and (3) requires `0<B≤A²/b`. For variable slopes (5) retains the nonresidue input. Finding a surviving slope and the indicated divisibility at a given p would give an exit. Dirichlet approximation alone does not force the small side of (5), the orientation, or the divisibility.

## 3. What if the slot is pX?

Here allow any `C>0`, including `C=4A`. Suppose `X=(A p+B)/C` is a positive integer with `p>1000 H⁴`; no p-unit restriction is needed in this section. In Type I the single p-multiple has the form `p(ph+1)/4`, as in §1. Hence `4B=C` by reduction modulo p.

For a Type II p-slot write

    X=Eα c,     Q=4X−1,      Q β=p c+α,
    E,α,c,β>0,     (α,β)=1.

These are the same Type II parameters as §2, here with no ordering imposed. Put `F=4B−C`. Then

    Q | 4Aα−F c.

There are just three alternatives:

    (i)   4Aα=F c,     β=C c/(4A),     (α+β)/c=B/A;
    (ii)  F=16 A E α²;
    (iii) A=F E c²,     β=B c/A.                                    (7)

To see this, (i) follows from equality, by `4Ap=C Q−F`; note `(α+β)/c` is always an integer by `Q β=p c+α`. Otherwise `Q≤9H max(α,c)` and `E min(α,c)≤3H` since `X=(Q+1)/4`. If `c≥α`, multiply the congruence by `4Eα` to obtain `Q|16 A E α²−F`. The expression has absolute value at most `144 H³+5H`, smaller than `Q` since `X≥(p−H)/H`. This gives (ii). If `α≥c`, multiply instead by `4Ec` to get `Q|4A−4F E c²`, of absolute value at most `4H+180 H³`. This gives (iii); substitution into `Q β=p c+α` gives the displayed β. The three alternatives are necessary, not a claim that every factorization of (7) pays.

## 4. A whole rational neighborhood of a near miss

Here is the change of premise that I tried. Instead of asking that a best pair itself pay, keep *any one* of its slots up to a rational factor of small height, and allow arbitrary changes at both other slots, including changing the type of the solution.

For coprime `x<y` and positive D take `S=x+y`, `n=4Dxy−pS>0`. The actual rational triple is

    D x,      D y,      p D x y/n.                                  (8)

The charge n gives an integer last slot if `n|D` (and, for `p∤Dxy`, only then since `(n,pxy)=1`). The candidate `X=D u/v` of reduced ratio `u/v>0` has coefficients proportional to

    A=u S,        B=u n,        C=4vxy.

Thus **every** such switch in the small-coefficient regime, at `b>0`, inherits `A/B=S/n`. In Type I at X it is necessary that `S/n` be integral and `3 mod 4`; it is not enough to round off a nonintegral third slot. For a Type II switch at X the primitive `(α,c)` is forced to be `(n,S)/gcd(n,S)` (the ordered pair divided componentwise). The following consequence uses the actual factorization of one shift to close even the Type II alternative, and §3 to close switches to a p-multiple.

**Theorem.** For all large P there are `≫P/(log P)³` primes `P<p≤2P` in `1 mod 840` with the following simultaneous properties. Put

    x=37,     y=47,     S=84,     D=(21p+1)/1739,      R=p^(1/5)/10000.

1. These give an opposite-sign unpaid fresh maximum with `n=4`, in the precise sense of [z102 RECORD §10](../z102/RECORD.md). The prime itself pays on ★.
2. **No** ES triple contains *any* of `D u/v` or `p D u/v` for positive integers `u,v≤R`, even as a nonleast denominator. There are `≥p^.08` distinct integral `D u/v` of this kind in `[p/3,p/2]`.

In particular no one slot of (8) can be kept even up to multiplication by an arbitrary positive rational of height `≤R/1739` (height = maximum of reduced numerator and denominator). This includes the original rational third slot. The result is not about an entire path or about all rational linear combinations of its outputs. The upper endpoint `p/2` of the displayed interval is not a cutoff in the exclusion.

**Deterministic proof.** Use `J=lcm(1,…,47)`, `M=4J²`, and impose

    p≡p₀=2909761 mod M.                                               (9)

This is a residue prescription, not a prime seed. Then `D` is integral, `2∥D`, `gcd(D/2,J)=1`, and `χ(37)=+1, χ(47)=−1` by reciprocity. We have `p+47≡0 mod 528`; use `p=4·3·44·((p+47)/528)−3−44` on ★. The fresh maximum compares `x′/n′` over **all** `x′<y′≤Y`, `p∤D′x′y′`, `χ(x′y′)=−1`, `n′=4D′x′y′−p(x′+y′)>0`. It must strictly beat the earlier budgets at `Y=47`. The following integer check even drops the signs from the competitors; one need only use the least positive charge in each class, since the slope decreases with the charge. For (8) equality `n=4` follows directly and `4∤D`, so it does not pay.

```python
from math import gcd,lcm
J=lcm(*range(1,48)); p=2909761
assert p%840==1 and (p+47)%528==0 and gcd(p,J)==1
assert 21*p+1==1739*2*17569 and gcd(17569,J)==1
assert pow(p,18,37)==1 and pow(p,23,47)==46
assert [(i,j,n) for j in range(2,48) for i in range(1,j)
        if 4*i>=37*(n:=1+(-p*(i+j)-1)%(4*i*j))]==[(37,47,4)]
```

The finite comparison transfers to every prime in (9): for `i,j≤47`, `4ij|4J²=M`, so each least positive charge in the check depends only on `p mod M`. The other checks transfer as well: `840,528,2·1739·J` all divide M, so in particular (9) fixes `D/2 mod J`.

In addition to (9), require that **all odd prime factors of D below `P^.201` be `1 mod 84`**. In particular no `84E−1≤84R` can divide `21p+1`: its residue would have to belong to `{1,37,47,59}` by `21p+1=37·47·D` and the small-prime condition, for large P. Here *all* prime powers of the small factor are accounted for; nothing is inferred about the private large factors of D.

Reduce the ratio `u/v`. At a putative occurrence of X or pX, `v|D` as `v<p`; X is integral and prime to p. Use

    A=21u,    B=u,    C=1739v,     H≤1739R,      p>1000 H⁵.

For X, `b=0` is impossible: `84u=1739v` forces `84|v`, contradicting `v|D` and `4∤D`. If `b<0`, `k<0`. If `b>0`, (2) fails since `A/B=21`. In (3) we would have `α=1, c=21` after reduction, so `(84E−1)β=21p+1`, with `E≤u`, impossible.

For pX, Type I requires `4u=1739v`, forcing `4|v`, again contradicting `v|D` and `4∤D`. In (7), (i) requires integral `1/21`, and (ii) contradicts `F<4u`. In (iii) we have `β=c/21`. Then `Q β=pc+α` forces `β|α`, so `β=1`, `c=21`, and now `(84E−1)α=21p+1`. Again `E≤u` since `21u=F E c²`. This proves the exclusion.

## 5. Enough integral changes of scale

To avoid an empty supply of denominators v, also require a prime `r|D`, `r≡1 mod 84`, in `[P^.08,2P^.08]`. For each such r take `v=r` and **all** integers u between `p r/(3D)` and `p r/(2D)`. Their number is `(1739/126+o(1))r>p^.08`; they are `≤R` eventually and give distinct allowed candidates for the exclusion.

Here are the sieve details, including the cost of the extra mark r. All averages in this section are over constructed primes for the obstruction alone. Count pairs `(p,r)` with p prime in `(P,2P]` satisfying (9), and r as above dividing `21p+1`. Sieve `21p+1` by primes `l>47`, `l≢1 mod 84`, `l<P^.201`. For squarefree d composed of these primes we have `(M r,d)=1`. For each r the progression `(9), 21p≡−1 mod rd` is one reduced class modulo `M r d`. Thus the main term for divisibility by d is

    V/φ(d),      V=(li(2P)−li(P)) Σ_r 1/φ(Mr) ≍ P/(log P)²

by the fixed-progression PNT. The sum of absolute remainders for `d≤P^.415` is `≪_K P/(log P)^K` for every fixed K: the expanded moduli `M r d` have no multiplicity (r is the unique prime `>47` in `1 mod 84`), and are `≤2M P^.495`, within Bombieri–Vinogradov. The dimension-one upper product condition for the lower linear sieve follows by enlarging to all primes `>47` with local weight `1/(l−1)` and using Mertens, uniformly on subintervals; its remaining product is `≫1/log P`. The level ratio `.415/.201>2` gives a positive lower bound `≫V/log P`. Each p has boundedly many r by size. Since (9) fixes the small factors through 47, this proves every supply assertion of §4.

## 6. The nonrigid branch is real

The powers in the **uniform classification at X** cannot in general be increased from `H≪p^{1/5}` and, at `k≫p`, `H≪p^{1/4}`, if Schinzel H holds for the two polynomials below. This sharpness does **not** concern the rescaling exclusion for the specific inputs of §4.

Use the following two rows, with a nonnegative integer parameter t.

|row|A|B|b|C|
|---|---|---|---|---|
|5|`9+11·840t`|`3A−1`|`1`|`4A−1`|
|4|`(11s−1)/2`, `s=101+840t`|`A`|`2A−1`|`2A+1`|

In both rows take

    h=4A²+11,       k=4B²+(4AB−1)²/11,       T=(4AB−1)²/(11 b²),
    p=(C k−4B)/b,   X=(A k−B)/b,               Y=hT−X.

In row 5 `11|4AB−1`; in row 4 `4AB−1=b C`, `11|C`. Thus T and k are integers and so are X and p: in row 4, `b|k−1`, `p+1=C²(1+b C/11)`. In both cases `C X=A p+B`, `k=4X−p`. The first identity (4) holds with `L=1, Δ=11` by expansion, hence `T(hk−1)=4X²`, `kY=pX+T` and `Y>0`. It follows that `4XY=T(ph+1)`, and `h≡3 mod 4`. So `X,Y,p(ph+1)/4` are actual ES denominators; for large prime values they are of Type I since `0<T<p`, `T≡4XY mod p`. In each case `p>k`, so `Y>X` and X is least. The forced h of (2) is impossible: `A/B` is either below one or equal to one. The rows have respectively `p≍H⁵` and `p≍H⁴`, the latter with `k∼p`.

**Prime-values qualification.** In row 5 the integer polynomial in t for p has degree five and `p(0)=2876161≡1 mod 840`. In row 4 it has degree four and `p(0)=138256295209≡529 mod 840`. Both classes persist. **Each displayed `p(0)` is prime**, giving one unconditional example per row: trial division `all(p%d for d in range(2,isqrt(p)+1))` with Python's `math.isqrt` returns true for each. Only infinitude, needed for sharpness, uses Schinzel H. All prime factors of each leading coefficient divide `11·840`, and the displayed values are units there. Thus there is no fixed prime divisor: all other primes exceed the degree. To check irreducibility before the affine changes in t, take the following polynomials, with coefficient lists in ascending order modulo l. The last column is the remainder of `z^(l²)−z` modulo the reduced polynomial, obtained by modular multiplication.

|polynomial in z|l|coefficients|remainder|
|---|---:|---|---|
|row 5: `11p` as a polynomial in A|13|`12,5,5,10,5,4`|`2,9,3,5,1`|
|row 4: `p=121s²(1+(11s−2)s)−1` in s|19|`18,0,7,5,1`|`2,3,8,5`|

Both gcds are one: after these remainders the successive monic nonzero Euclidean remainders are `(2,10,5,1),(9,12,1),(0,1),(1)` and `(11,3,1),(14,1),(1)`, respectively. This excludes all irreducible factors of degree one or two, enough in these degrees. Schinzel H would now give arbitrarily large prime values in each row separately; no hypothesis on simultaneous primes in both rows is needed.

**Outstanding.** The actual decoder at small height still requires `C|Ap+B` and, on (2), `b|Ap+B`; (3) fixes the positive factors but does not force the first divisibility. For larger errors the extra positive integer Δ need not vanish. Varying the ratio of a single near miss has a stronger problem than just finding new coefficients: the obstruction in §4 retains neither a literal denominator nor even the type, and yet survives. I do not have a way to force an independent successful choice at every prescribed prime.
