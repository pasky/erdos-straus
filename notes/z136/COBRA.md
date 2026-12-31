# COBRA — the integer collision and the cost of a second relation

## §0

Result: For **integral** BRACE words, even at noncoprime **distinct** X,Y labels, a collision forces both slots paid together, by a second descent. For general words even a single lost 3 can invalidate this. At a positive lower relative density of soluble primes `1 mod 840`, **every** paying pair, at all heights, has only the canonical integer and its reciprocal as common words. Even allowing growing exponent inflation and testing just one sufficiently large divisor of the label product, every signed relation on the common budget is a power of that integer.

Label: PROVED elementary §1 (using also [z135 BRACE §1](../z135/BRACE.md)); CERTIFIED §1 countertest (inline Python, trial division and exhaustive divisor residues, author only). §§2–5 PROVED rel. PNT in fixed progressions, Mertens, Brun–Titchmarsh, quadratic reciprocity, the ordinary divisor bound, prime-power unit groups and quadratic ideal factorization and units. §6 additionally uses Bombieri–Vinogradov. No priority claim.

Scope: At a prescribed prime the exit is sufficient, **not supplied**. The all-height restrictions choose primes last to test universality of a method. Not an exclusion of integral collisions, all noncoprime collisions, arbitrary single-slot payments or ES. No optimality claim for any exponent except the polylog versus subpower-of-log distinction in §6.

Review: none.

Triage: BARRIER-SCOPED / METHOD-CX.

STATUS delta: none.

|Screen|Check|
|---|---|
|F1 odd squares|A paying pair needs an odd nonresidue in the common budget (§1). An enlarged but unpaid collision need not: e.g. `R=S=3`, word 2 at every `p≡1 (8)`.|
|F2 numerator eight|The receiving slots, the factor 2 in Q and the ordinary test use four. No even gcd supplied; no assertion for 8/131 or 8/241.|
|F3 composite zeros|The sign population, the single p-letter and the designation of Type I are at primes, not 105 or 4545.|
|F4 restricted|Neither ★, López A nor a fixed-field recipe is asserted universal at 409,2521,3361. The separate planted payment is only on selected primes.|

## 1. Exit and exact pointwise distinction

Fix a prime `p≡1 mod 8`. Take positive integers `R,S≡3 mod 4`, `R<p`, **no cutoff on S**. Write

    X=(p+R)/4,    Y=(pS+1)/4,   Q=2 gcd(X,Y),   W=RS−1.

A **paying pair** means the slots X and pY belong to the same ES solution. Indeed

    2Q | W,      4/p − 1/X − 1/(pY) = W/(4XY),
    payment    iff    W | Q².                                          (1)

Use `W/4=SX−Y`, a unit at S: at each prime dividing W/4 the inequality of valuations for `W|4XY` is equivalent to that for `W|4 gcd(X,Y)²` (if the X,Y valuations differ the smaller equals the valuation of W/4). These are Type I slots: `p∤XY`, and `W/4` is prime to p whenever paid. Every Type I solution yields such a pair using the smaller p-free slot: see [z135 ALLOY §2](../z135/ALLOY.md), I in (3), `X=AUt,Y=AUV,S=L,R=(4AU²+1)/L<p`. Then `Q=2AU`, `W=4AU²`.

For positive rational w in lowest terms let `B(w)` be the product of its two terms. A **collision** is

    B(w) | Q²,          w ≡ −1 mod R and mod S.                       (2)

This is the enlarged BRACE test, jointly over all factorizations. Invert w to write `w=u/v>1`; define

    F=u+v,      F/(RS)=a/b  reduced,       b | gcd(R,S).

The last assertion follows from `[R,S]|F`, brackets denoting lcm. A paying pair always has the **canonical** collision `w=W`.

**Pointwise exit.** It suffices to find one (2) with `b=1`, **or** with `v=1` and `R≠S`. In the first case `F=RS`; in the second `w=W`. In particular choosing a divisor of F for each label need not allocate disjoint prime powers in the integer test.

*Integer case.* Write `u=A x²` with A squarefree; put `C=A x`, so `C|Q`. Since `F≡RS≡1 mod C`, we have `a≡b mod C`. Set `e=F/(ab)=RS/b²`, a positive integer. If `a=b` we are done. Otherwise `min(a,b)=s`, `max(a,b)=s+kC` with `k≥1`. Thus

    e s²−1 = A x(x−k e s).                                             (3)

If `e>1`, take `x′=x−k e s>0`, then `s′=s−k A x′>0` because `e s s′=A x′²+1`. The latter identity gives (3) at `x′,s′`. This is a strict descent of positive integers. Therefore `e=1`, forcing `R=S=b`. The argument only needs that both labels divide F, not their product. In particular at **distinct** labels even the proposed way of relaxing the integer test forces the original exact factorization.

*Case b=1* ([BRACE §1](../z135/BRACE.md), recalled to fix the threshold). Write `u=A x²`, `v=B y²` with A,B squarefree, `M=A x`, `N=B y`, `C=MN|Q`, `W=ℓ C`, `ℓ≥2`. Thus

    A x²+B y²=a(1+ℓ ABxy).

Order the two terms by size, larger first. For `c=x−aℓ B y`, `A x c=a−B y²`. Positive c is impossible as then `x>a`. Negative c allows a strict descent replacing x by `−c<x`, preserving the equation, `(Ax,By)=1`, and both variables up to sign modulo ℓ. At `c=0` coprimality forces `B=y=1`, so `a=1`; also ℓ divides one original variable. Thus `W|C²` and (1) applies.

**Cost comparison, even for fractions.** At distinct labels `W` is never a **strict multiple** of `uv`. Indeed suppose `W=k u v`, `k≥2`. With `e=RS/b²>1` we have `u+v=a b e`, `k u v=e b²−1`. At fixed `a,e,k` take such a positive triple minimizing b, ordering `u≥v` (no gcd required in the descent). Set `b′=k a v−b`. Then `e b b′=k v²−1` gives `0<b′<b`. Now `u′=a b′ e−v` satisfies `k v u′=e b′²−1>0`, a contradiction. Thus comparability by divisibility of `B(w)` and W suffices for (1) either way. In particular `B(w)|2Q` at distinct labels forces `B(w)=W=2Q`; even this larger test cannot find a collision below that cost. This is a divisibility condition, not an inequality in size.

Call the pair **active** if Q has an odd prime q with `(q/p)=−1`. This is automatic for payment: at R the Jacobi symbol of W is −1. Each odd `q|Q` satisfies `(q/R)=(−R/q)=(p/q)=(q/p)`, and `2|X` requires `R≡7 mod 8`. If X is odd the 2-exponent of W under (1) is exactly two. This also proves activity for any **unenlarged** collision `B(w)|(Q/2)²`; for general (2) only `R≡3 mod 8` and an odd exponent of 2 in w can evade it. At a unit odd square the same reciprocity calculation precludes payment. At `R=S`, activity already pays elsewhere: `q|Q` as above has `p²≡1 mod q`, so `p≡−1 mod q`, `q≡3 mod 4`, and `p+1` gives ★ with outer letters `1,(p+1)/q` and middle coefficient `(q+1)/4`.

**A single lost 3.** At `p=1074483481≡1 mod 840`, `R=699`, `S=5667`, take `w=2·781²/317²`. Then `F=1320411`, `RS=3F`, `gcd(R,S)=3`, and (2) holds. Yet **all six** X,Y,static slots at these two labels separately miss. This is for the enlarged test; [BRACE §1](../z135/BRACE.md) has an unenlarged example losing 79. Here is a replay. After the indicated first slot the residual is `L/Z`; it splits iff there are opposite residues among divisors of Z (cancel a common divisor, or use `(Ly−Z)(Lz−Z)=Z²` as in BRACE).

```python
from math import gcd, isqrt
p,R,S = 1074483481,699,5667
assert p%840==1 and all(p%j for j in range(2,isqrt(p)+1))
assert p==4*3*8202164*11-3-8202164  # separate ★
Q=2*gcd((p+R)//4,(p*S+1)//4)
u,v=2*781**2,317**2
assert gcd(u,v)==1 and Q**2%(u*v)==0 and R*S==3*(u+v)
assert gcd(R,S)==3 and (u+v)%R==(u+v)%S==0
sizes=[]
for L in R,S:
    for z,uses_p in [((p+L)//4,1),((p*L+1)//4,0),((L+1)//4,1)]:
        d={1,p%L} if uses_p else {1}
        q=2
        while q*q<=z:
            j=0
            while z%q==0:
                z//=q; j+=1
            if j: d={a*pow(q,k,L)%L for a in d for k in range(j+1)}
            q+=1
        if z>1: d|={a*z%L for a in d}
        assert not any((-a)%L in d for a in d)
        sizes.append(len(d))
assert sizes==[114,22,12,8,16,8]
```
