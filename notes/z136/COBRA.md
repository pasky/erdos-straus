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

## 2. Global obstruction to non-integer supply

**Theorem.** There are absolute constants `K` large and `c>0` small. Given `0<ε<1/3`, on a set of positive lower relative density among primes `1 mod 840` the following hold. These primes have actual Type I solutions. Simultaneously for **every active** pair and **every collision** (2), oriented `w>1`:

1. If `v>1`, then `b>Q^(1/3−ε)`. In particular both labels must share a large factor.
2. For every integer `1≤D≤c√log log Q`, positive rational z and divisor d,

       B(z) | Q^D,      d | RS,      d > (log Q)^(K D³),      z ≡ ±1 mod d
                 imply             z = w^j   for some j in ℤ.           (4)

   All these Q may be assumed arbitrarily large (one fixed lower bound before selecting primes). The threshold in (4) is below `√Q` throughout the range. There is only one collision up to inversion.

Thus **every paying pair** on these primes has only `W,1/W` in (2), even allowing noncoprime labels. At such a pair no genuinely fractional word even in the inflated budget can represent either sign on a divisor as in (4). In particular this applies at the larger label and to any proposed common signed word for both labels. Indeed W itself is a collision and payment implies activity. Conversely a genuinely fractional (2) on an active pair at these primes cannot be turned into payment **at both those slots together**, not even by replacing the word. No conclusion that it cannot help after changing slots. This is stronger than excluding a particular depth of the BRACE recurrence, but says nothing against forcing its integer base directly.

We count patterns before assigning p. Always `Q≤2X<p`, `2Q|W`, and a pattern fixes `p≡−R mod 2Q`. The arguments count over p only to disprove proposed universal supplies. The two sparse-pattern estimates below use different inputs.

## 3. Lost overlap: a four-way count

For `C≤T`, `b≤J≤T`, the number of fractional patterns `u,v,R,S,Q` in (2) is

    ≪ T^{2/3+o(1)} J.                                                  (5)

Require only `R,S|F`, `C|Q`, `2Q|RS−1` and the defining positive integer and coprimality conditions, not the existence of p. Here `u=A x²>v=B y²>1`, A,B squarefree, `M=A x`, `N=B y`, `C=MN` as before. Set `ℓ=(RS−1)/C` and `e=RS/b²`. All quantities are of polynomial height in T since `RS≤F²`. Given u,v, it costs `T^o(1)` to recover R,S from F and Q from `RS−1`. We have

    b(u+v)=a(1+ℓ C),       k=(a−b v)/M ∈ ℤ ∖ {0}.

The congruence follows modulo M, and equality `a=bv` is impossible since `v>1` is prime to F and `a|F`.

Work in dyadic boxes, using the variable names also for scales in upper bounds. The following counts are up to `T^o(1)` each:

* Fix `A,B,b,ℓa`, then split `ℓa` by divisors. There are `≪ AB b² u/C = C b²/v` choices up to constants. The binary form `b A x²−ℓa ABxy+b B y²=a` costs only `T^o(1)` solutions. Its discriminant is nonzero: otherwise AB is square, thus `A=B=1`, impossible since a square cannot be −1 modulo R. Complete the square to `U²−Δ y²=4bAa`. For square Δ factor over the integers. Otherwise in the full quadratic integer ring the principal ideal of `U+y√Δ` divides the ideal of the nonzero right side, giving divisor-many choices (at most two primes above each rational prime). Generators differ by units, with bounded torsion and in the real case `O(log T)` possible powers since both embeddings are polynomially bounded above and below in absolute value and a real quadratic unit above 1 is at least the golden ratio. This is the norm estimate used e.g. in [z126 WILD §3](../z126/WILD.md).
* Fix `A,N,b,k`, with y chosen by divisors of N. Since `M=(a−bv)/k` and `a|F`, we have `a | v(b²v+A k²)` by multiplying F by `A k²`. Thus a and then M cost divisor-many choices. If `k>0`, use `k≤a/M≪b/(AN)` for a count `≪b²`, enough alone. If `k<0`, use `|k|≤bv/M` for a count `≪ C b² v/u`.
* Fix `b,e` at cost `≪u/a` since `abe=F`. Then C divides `e b²−1>0`, and `A,B,x,y` split C.
* Fix `a,b,N` at cost `≪a b N`. Then `M|a−bv≠0` after choosing y, and `x|M`.

For negative k multiply the first two bounds and the **squares** of the last two. The result is `≪ C² b⁶ u N² ≤ C⁴ b⁶` up to constant factors. Take the sixth root and sum logarithmically many boxes. This proves (5). In particular the unwanted patterns with `T≤Q<2T, b≤Q^(1/3−ε)` cost `O(T^{1−ε+o(1)})` since `C≤Q`.

## 4. Counting independent relations, including partial moduli

For `T≤Q<2T` there are `≪T/(log T)^8` patterns `Q,w,R,S` admitting a violation of (4), for suitable absolute K,c, again before p is assigned. We give details because just counting the largest common prime or just using the recurrence at `b=1` would not do this.

**Discard small and imprimitive words.** For `B(w)≤Q^(2/3)` the number of w is `≪T^{2/3} log T`; each determines F, hence R,S,Q up to divisor-many choices. The same count up to `T^o(1)` applies if w is a proper rational power: no square is possible at R, so its root has cost at most `Q^(2/3)` and the exponent is `O(log T)`. Afterwards a z not in `w^ℤ` is multiplicatively independent of w: the integer valuation vector of w is primitive.

**First count Q,w**, requiring only that some odd `L>(log T)^(K D³/2)` has `w≡−1`, `z≡±1 mod L` with z independent of w and `B(z)|Q^D`. This is necessary at `L=gcd(d,[R,S])≥√d`. We will save any fixed log power, increasing K as needed.

Allocate each prime occurrence of Q a pair of digits `(i,j)∈[−2,2]×[−D,D]`, so that their sums at each prime are the exponents in w,z; this is possible by the budgets. Group the occurrences by digit pair, including `(0,0)`, into n positive integers `t_h`, `n=5(2D+1)≤15D`. Thus

    Q=∏ t_h,     w=∏ t_h^{i_h},      z=∏ t_h^{j_h}.

Use dyadic boxes `T_h≤t_h<2T_h`. The number of boxes is at most `(O(log T))^n`. Write X₀ for a largest scale, with corresponding factor x₀ and digits `(i,j)`. Then `X₀≥T^(1/n)/2` and `∏ T_h≤2T`. If `(i,j)=(0,0)`, the others determine F and therefore R,S and `Q|RS−1` up to `T^o(1)` choices. Here and only here in the first count keep that last necessary condition. This saves the factor `X₀` up to `exp(O(log T/log log T))` by the standard divisor bound.

Otherwise eliminate x₀. With σ the chosen sign of z we have

    P=∏_{h≠0} t_h^{j i_h−i j_h} ≡ (−1)^j σ^{−i} mod L.

Here 0 denotes the chosen index. The cleared difference is a **nonzero** integer of absolute value `≤2(2T)^(4D)` by independence. Every factor is a unit at L. Thus for fixed remaining factors there are at most `exp(O(D log T/log log T))` choices of L. Given L, x₀ is in at most `O((2D+2)^ω(L))` classes by a nonzero digit equation (odd prime-power unit groups are cyclic). For `L>X₀` this saves a factor X₀ up to `exp(O(D log T/log log T))`: indeed `L|F≤1+Q²`, so `ω(L)≪log T/log log T`. For sufficiently small c, `D≤c√log log(2T)` makes the total lost exponent at most half the log of X₀, for large T. Summing boxes still saves more than any log power.

For `L≤X₀`, some **second** factor y₀ with nonzero determinant `j i_h−i j_h` has scale

    Y₀ ≥ L^(1/(100 D²))/4.

Indeed the nonzero cleared difference is divisible by L and at most twice the product of those factors to the power `4D`, with at most `15D` factors. Choose its index in at most n ways. Given the others, the eliminated congruence puts y₀ into at most `(4D)^ω(L)` classes, **but one must not multiply two such losses**. The combined pair of congruences has at most `(4D)^ω(L)` pairs of classes: on each cyclic component the two-by-two exponent matrix has nonzero determinant of absolute value at most `4D`, so its kernel has size at most that determinant by Smith normal form. Therefore the cost per box, up to absolute constants and the choice of index and sign, is at most

    T ∑_{H<L≤2T} (4D)^ω(L) (1/L)(1/L+4 L^(−1/(100 D²)))
      ≪ T H^(−1/(100 D²)) exp(O(D log log T)),      H=(log T)^(K D³/2).

The harmonic sum bound follows from `∏_{q≤2T prime}(1+4D/(q−1))` and Mertens. This saves any prescribed log power after all box and D choices by taking K sufficiently large. No dependence between L and the two factors has been ignored: the sum in this range is over all candidate L first.

**Restore R,S.** The number of pairs is at most `τ(F)²`. We use

    ∑_{T≤Q<2T} ∑_{w>1: B(w)|Q²} τ(F)^4 ≪ T (log T)^O(1).              (6)

Write `Q=A B x y t` and split into dyadic boxes. In a largest-scale variable among `A,B,x,y` of scale U the polynomial `F=A x²+B y²` is linear or quadratic and `≪U³`. For actual choices each divisor of F is coprime to both coefficients, by `(u,v)=1`. As in [z111 BLIND §2](../z111/BLIND.md), `τ(F)^4 ≪ ∑_{h|F,h≤U} τ(h)^J` for an absolute J: peel off the bounded number of primes larger than U, and greedily group remaining prime occurrences into maximal successive blocks of product ≤U. Adjacent blocks have joint product >U, so there are boundedly many; bound by the largest divisor count to a fixed power. Small U costs a constant. For `h≤U`, at most `4·2^ω(h)` classes are possible by the unit root bound. Summing costs `≪U (log(2U))^O(1)` by Euler products, uniformly in the fixed other variables. Sum boxes to prove (6). Cauchy with (6) and the arbitrarily large saving in the first count proves the claimed log saving with K fixed accordingly.

## 5. Realizing the simultaneous exclusion

For each of §§3–4 we have `≪ T/(log T)^8` unwanted patterns in a dyad of Q. Impose `p≡1 mod 840` and that p be a square modulo every odd prime through B₀, a sufficiently large **fixed** cutoff. This has positive relative density by fixed-progression PNT. For `Q≤B₀` no pair is active. For larger Q the relative cost, within this population in `(P,2P]`, of the one class `p≡−R mod 2Q` at `Q≤√P` is

    ≪ 2^ω(Q) / φ(2Q).

Indeed apply Brun–Titchmarsh modulo the lcm with the fixed prefix modulus and sum compatible classes, with at most a factor two lost per shared sign, and an absolute factor for 840. The implied constant is absolute once P is sufficiently large depending on B₀. To justify this **weight** when summing, in §3 use `T^o(1)` losses; in §4 take the first count's log saving large enough for Cauchy with (6) **weighted** by `4^ω(Q)`. This weighted bound still costs only a log power: by Cauchy use the same proof with `τ(F)^8`, and `∑_{Q<2T}16^ω(Q) τ(Q⁴)≪T(log T)^O(1)` by Euler products, since exponents from `−2ν_q(Q)` to `2ν_q(Q)` allow `τ(Q⁴)` ratios. The discarded power-sparse sets absorb the weight trivially. Thus we may and do take K so the weighted pattern count also saves eight log powers. As `Q/φ(Q)≪log log(3Q)`, the total upper cost tends to zero as B₀ grows. For `√P<Q<2P` count integers in the class, `O(P/T)` per pattern; summing the unweighted bounds gives `o(P/log P)` with B₀ fixed.

To ensure actual Type I solutions, require in addition that **some** prime `q≡3 mod 4` in `(B₀,B₀²]` divide `p+1`. The limiting relative proportion before the deletions above is bounded below absolutely, by CRT, fixed-progression PNT and Mertens in the fixed class (`∑1/(q−1)→(log 2)/2`). Take `R=q`, `S=1+(p+1)/q`; then `S≡3 mod 4`, `Y=X(S−1)`, `W=2Q=p+q`, so (1) holds. This proves the claimed positive lower relative density. For uniqueness in (2) take `d=max(R,S)≥√(2Q)` and `D=2` in (4). Another collision would have to be an odd power, with absolute exponent below three since `B(w)>Q^(2/3)` by §4's deletion. This finishes §2.

## 6. Why the one-divisor extension needs a threshold

For **any** function `f(Q)≥1` with `f(Q)=(log Q)^o(1)`, at relative density one among primes `1 mod 840` there is a paying pair with an independent, genuinely fractional **minus** relation on `d=R>f(Q)` at `D=3`. This concerns one divisor in (4), **not both labels**. Thus for fixed D=3 a polylogarithmic threshold cannot in general be replaced by a subpower of log in that positive-density theorem.

Write `L=log P` for `P<p≤2P`. Use the last construction of §5, now with `q≡3 mod 4` prime ranging from `max(log L,sup_{P/2≤Q≤2P} f(Q))` (exclusive) through `L^.25`. With probability `1−o(1)` some such q divides `p+1`: the expected number is `∑1/(q−1)+o(1)→∞` by Mertens in this class and the variance is at most this mean plus `o(1)`, by the prime progression estimate for q and pairs (Bombieri–Vinogradov suffices). The mean is `O(log log L)`.

Uniformly for each such q conditioned on `q|p+1`, the number of primes `L²<r≤P^.1` dividing `Q=(p+q)/2` has mean `(1+o(1))log L` and variance `O(log L)`. Indeed in the first and second moments the main probabilities are `1/(r−1)` and products for distinct r, by CRT; use Bombieri–Vinogradov at `840 q r` or `840 q r r′≤P^.25` with repetitions handled by the diagonal. For fixed q the multiplicity of each modulus is at most two per moment, and an absolute error `≪P/L^6` in the prime sums is negligible even after division by the conditional count `≫P/(q L)`. Mertens gives the mean. Chebyshev and summation with weights `O(1/(q−1))` therefore cost `o(1)` for **any** such q to occur with fewer than `m=⌊.5 log L⌋` primes. Also any `r²|Q` in these ranges for any q costs `O(L^.25(P/L²+P^.1))=o(P/L)` by counting integers, even ignoring `q|p+1`.

Choose m such r. Their subsets of size `⌊m/2⌋` number at least `2^m/(m+1)>q`. Two distinct products agree modulo q; cancel common factors to obtain a reduced `s/t≡1` with both terms larger than one. Now `z=W(s/t)²` is −1 modulo q. The primes of s,t each occur once in Q and W, so `B(z)|Q³`, but z has both positive and negative valuations and is not a power of W. This proves the assertion. This use of pigeonhole produces a relation **after** the integer payment is supplied, not a way to force the payment.

**Remaining gap.** At the prescribed p one can vary `Q`, the divisor `k|Q` and the whole factorization `RS=1+Qk` together, but needs `2Q|p+R` with `2|k` in this normalization. This is precisely where the residue is tied to the factors. No reason has been found for even one such occurrence, near squares or otherwise. On the primes of §2 neither a nonintegral Vieta iterate nor tolerating a partial common congruence to get a second independent relation at the paying pair is a universal way around that step.
