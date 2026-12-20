# HSUPPLY — can a second launch pay in the same field?

## §0

Result: At each prime `p≡1 (4)` a paying doubled-budget orbit is the **only** launch orbit of its period; outside `O_ε(X^{3/4+ε})` such primes `p≤X` it is alone even in its entire real quadratic field.
Result (across fields): At every such p, retaining any slot or slot ratio between the projected scalar or doubled walks of §§1–2 cannot change orbit above the height in §5.
Label: PROVED (elementary, using the reduction in [RAW §14](../z112/RAW.md) and the standard divisor bound; §5 slot height relative also to Baker–Wüstholz); Assessment on supply.
Scope: Method-internal: this lane's proposed repair of a failed doubled launch or a failed scalar mixed divisor (§2) *inside its real reflection field*. No lower bound on the number of fields paying, no restriction on arbitrary changes of field, no proof or disproof of ordinary ES. The §3 bound at `dc073158b` supersedes the first `4/5` version at `887f1d6f2`.
Review: cross-model live review RHSUPPLY through `dc073158b`, minor scope/size clarifications applied; §6 single engine, review pending.
Triage: BARRIER-SCOPED
STATUS delta: none

## 1. What needs supplying

Fix a prime `p≡1 (4)`. Use [RAW](../z112/RAW.md) §14. A **launch** consists of positive integers `x,u,v` with

```
 k=4x−p>0,     (u,v)=1,      k | u+v,      uv | x².
```

Identify the interchange of u,v. Write

```
 F=(u+v)/k,   q=u/gcd(u,x),  r=v/gcd(v,x),   a=u/q²,  c=v/r²,
 H=x/(qr),    J=H/(ac),       D=HJ F²,         N=4D.
```

Thus `pF=4acJF qr−a q²−c r²`, with all letters positive integral, `(aq,cr)=(qr,J)=1` by the valuation calculation in RAW. Its reflections `q↦4cJF r−q` and `r↦4aJF q−r` preserve `a,c,J,F`. On each orbit take a vertex minimizing x. There

```
 p/4 < x ≤ 2p/3,     u,v ≤ 2xF,     F ≤ x²+1.                     (1)
```

Indeed the middle inequalities are exactly non-decrease under either reflection, the x-bound is the stopping inequality of RAW §14, and `u+v≤uv+1`. **A paid orbit** means `H>p/4`, equivalently that some vertex has `uv|x`. Then at the minimum `q=r=1`, and

```
 x=H=acJ,       k=(a+c)/F,       4/p=1/H+1/(pJFa)+1/(pJFc).      (2)
```

This is already an equivalence with Type II, not a relaxation of the existence problem: RAW includes the converse. More precisely (2) gives one orbit per ordinary Type II solution up to interchange, since `(a,c)=1` normalizes the ratio of the two p-multiples. See [GEOM_LATTICE §2](../z84/GEOM_LATTICE.md). At fixed J,F the price includes exactly

```
 (4JFa−1)(4JFc−1)=1+4JF²p,
```

so existence at that level (before requiring coprimality) asks for a divisor `−1 mod 4JF`, the tied modulus B2. Equivalently a solution at any level normalizes to some (2). Searching an entire reflection orbit cannot change the price.

The possible new lever would be to use a *different* integral representation in the same real field. This need not even have the same invariants `a,c,J,F` or the same unit. We test this lever below.

**Slots.** Put `y=HJ F u, z=HJ F v`. Then

```
      yz=D x²,      y+z=D(4x−p),       H=gcd(x,D)=gcd(x,y,z).        (3)
```

The gcd identities use `(qr,JF)=1`. Conversely every positive integral solution of the first two equations, **including integrality of D**, gives a launch. Indeed if `p|x`, then `p|y,z` by their product and sum. Dividing x,y,z by p gives the same equations with input 1. At input 1 or at p with `p∤x`, write `y=s u,z=s v` in lowest ratio: `k s uv=x²(u+v)` yields both divisibilities since `(k,x)=1`. Here `−uv≡v² mod k` is a unit square, so with `k≡3 (4)` the Jacobi symbol `(uv/k)=−1`. At each odd prime `ℓ|uv` reciprocity gives `(ℓ/k)=(p/ℓ)` (use input 1 in place of p as appropriate), and at 2 use `k≡−p mod 8` when `2|x`. This rules out input 1 and gives `(uv/p)=−1` at p. The equations force `s=x²F/(uv)` and recover D. In particular every launch is p-unit also directly: if `p|x` its slots would give the impossible case just excluded. Also `p∤F`, since `p|u+v` contradicts `(uv/p)=−1`.

At fixed D a retained x determines the launch, and a retained y allows at most the reflection `x↦4y−x`: solve `x²−4yx+py+y²/D=0`, or substitute the reflection of r. Likewise for z. The neighboring x values on the alternating walk sum to `4(y+z)−2x=(16D−2)x−4Dp`. Thus the relevant positive unit for the slot recurrence has trace `16D−2=4N−2`; the field is

```
             K_N=ℚ(√(N(N−1))),      λ_N=2N−1+2√(N(N−1)).
```

Here N itself is a nonsquare by the sign of uv; `N(N−1)` is nonsquare by consecutive squares. This is a real field of the *reflection*, not the imaginary field of a paid label.

## 2. Scope for the scalar mixed divisors

We include [RAW §12](../z112/RAW.md), even **without** its upper cutoff. Take a primitive mixed divisor `h−bω` of `pmω` there, `ω²−4emω+4e=0`, `m≥2`, with

```
 d=(h,4e),   V=4e/d,   q=h/d,   C=−Norm(h−bω),   C/d>m.
```

By RAW, `C/d=pL, m=I L`. Use `N=e m²`. The order has field `K_N` and unit `mω−1` (the two embeddings give `λ_N` and its inverse). Set

```
 x=eI q b,    U=dq²,    V₁=Vb²,     Y=eIm U,   Z=eIm V₁.
```

Expanding C gives `L(4x−p)=U+V₁`, `YZ=4N x²`, `Y+Z=N(4x−p)`. Necessarily N is nonsquare. Indeed take a translate with minimal h and if needed apply the cone involution interchanging `b,mh−b`. Then `x≤2p/3` by RAW (15), with no parity assumption. So `k=4x−p` is coprime to `4x`, and `UV₁=4e(qb)²` is a unit modulo k. Square e would make `−1` square modulo k, impossible.

If `4|N` this gives exactly (3) at `D=N/4`, `y=Y/4,z=Z/4`. To check integrality: `eIm=N/L` is divisible by 4 if L is odd. If L is even, both d and V are even by RAW §12 and `2|m`. Translation and the cone involution stay in the launch orbit: `b↦mh−b` changes x to `Y−x` and retains Y; multiplication by `mω−1` sends `(h,b)` to `(4em b−h,m(4em b−h)−b)`, the other reflection followed by that involution. Here d is preserved since the changed h is `−h mod 4e`.

Conversely take any launch, orient r odd, and set

```
      e=ac,     m=2JF,    h=2a q,    b=r.
```

This gives `C=4apF>0` and a primitive mixed element. Now `d=2a` for q odd, `4a` for q even. In either case `C/d | pm`, hence divisibility in the indicated order by RAW §12; `C/d>m` since `2J<p` by (1) and `ac≥2`. Substitution recovers (3). Thus there is no freedom from unbounded translates here. Below, even a scalar launch at `4∤N` cannot share the field of a paying doubled launch. This argument concerns the **scalar** target `pmω`, not all factorizations of `1+pλ` in RAW §11.

## 3. Field-isolation theorem

**Theorem.** At every prime `p≡1 (4)`, if a launch of period N pays after reflection then **every** launch of period N belongs to that same orbit. For `X≥3`, the number of primes `p≡1 (4), p≤X` with a paid orbit and a *different* launch orbit in its field `K_N` is `O_ε(X^{3/4+ε})` for every `ε>0`. The other orbit need not pay. In particular, at a relative-density-one set of primes in **each** hard class mod 840 (using PNT in fixed progressions), no failed scalar or doubled orbit can be repaired **in its field** to a paid doubled orbit. The conclusion says nothing about whether there is a paid orbit to begin with. For scalar data, failure here means no associated paid doubled orbit by §2, not merely missing a sufficient cutoff.

**Period comparison.** Fix the squarefree radicand R of the field. The positive units `s+t√R` of norm one with s odd integral and t even integral form a cyclic group: closure and inversion are immediate and the logs form a discrete subgroup, since bounded logs bound both coordinates. It contains `λ_N>1`. Write the least member above one as `λ_M` (`M=(s+1)/2`, since `t²R=4M(M−1)`). If `λ_N=λ_M^j` then

```
         2√N = (√M+√(M−1))^j + (√M−√(M−1))^j.
```

Even powers force N square; odd powers give N equal to M times an **odd** square (expand; mod 2 only the end term with even bases to power zero survives, with odd coefficient). So nonsquare periods in one field share squarefree part and 2-adic valuation. This proves the `4∤N` assertion. For `j=3`, `N=M(4M−3)²`; for `j≥5`, `N≥M^j/4`.

**Parameters.** At a paid minimum write

```
    ac=n w²,  n squarefree,     t=w J F,      N=4n t²,
    x=n w² J,    k=(a+c)/F,    F≤n w²+1.
```

Use primes on letters for the other orbit, always at a reduced vertex, using the same n by period comparison. Write `W=w′ q′r′`. Thus

```
    x′=n W w′ J′,     k′F′=u′+v′≤n W²+1,
    W≤3 w² J/(w′J′),           4n | k−k′.                           (4)
```

The bound uses `x′≤2p/3`, `p<4n w² J`. We split into three cases. All estimates below count possible bad inputs from *actual* launches; we never use an average to infer payment at p.

### 3.1. Same period: a determinant gap

Suppose `N′=N`, hence `t′=t`. Write

```
 a=A b²,  c=B d²,   u′=A′ i²,    v′=B′ j²,
 A B=A′B′=n,        b d=w,        i j=W,
 pF=4n t w−a−c,               pF′=4n t W−u′−v′.
```

These factorizations are possible since each pair is coprime. Modulo p, `A b/d` and `B d/b` are the two roots, with multiplicity, of `T²−4n t T+n`. So too `A′i/j,B′j/i`. Orient the pairs so that `A b/d≡A′i/j mod p`. Equality as rationals would give `a/c=u′/v′` by squaring and dividing by n, hence identical pairs, then identical F and x by `xF=√(Duv)` and `pF=4xF−u−v`. Thus we have strict inequality, and by reversing both if needed assume `A b/d>A′i/j`.

Write `A=l m, B=h g, A′=l h, B′=m g` with `l=gcd(A,A′)` and put

```
 G=l g,   P=m b j,    Q=h d i,   R=l b i,   S=g d j.
```

Now `P−Q=p M` for some positive integer M. There is also a **positive integer** C such that

```
    4Gt Q−R−S=p C,        FF′=4nt M C + G M² + (n/G) C².             (5)
```

Indeed expand the two p-equations:

```
    p²FF′=G(P−Q)²+(n/G)(4Gt P−R−S)(4Gt Q−R−S).
```

Here `G P Q=(n/G) R S=n w W` and `(P+Q)(R+S)=w(u′+v′)+W(a+c)`. Since `p∤n` and `P≡Q`, p divides both last factors. Also `R/Q=l b/(h d)<2Gt` by `a<2nt w` at payment, and `S/Q=g j/(h i)≤2Gt` by `v′≤2nt W` from (1). This proves positivity and (5).

**Rigidity.** Put `U=wJ, V=w′J′`, so `t=UF=VF′`. The determinant M cannot be too large:

```
 M < m b j/p ≤ 2b/(3 l h g V i),
```

since `n i j V=x′≤2p/3`. Thus `M<U` and `i<U`. Write `E=F−4n V M C`, positive by (5). Then

```
    G M²+(n/G) C²=F′E>4n U M C E,
```

so `C>3G U M E`, using `G M²<n U M C E`. Now eliminate j in `pM=P−Q`, `pC=4Gt Q−R−S`:

```
    F i=m b C+g d M,     (m b−4n V M i) C=i E−g d M.
```

Both `i E` and `g d M` are strictly below C since `i<U` and `g d≤G U`. Thus both sides of the second identity vanish. So `b=4 l h g V M i`, `i E=g d M`. The factor `h g` divides b and c, forcing `h=g=1` by `(a,c)=1`. Also `i|M` since `i|b` and `(b,d)=1`. Consequently

```
      F > 4n V M C > 12n l U V M² E = 3n w² J (M/i)²,
```

contrary to `F≤n w²+1`. This proves the **pointwise** part, with no restriction on the size of p, the order, or the height of the second launch.

### 3.2. Paying at a proper power

We bound all p with payment at `λ_N=λ_M^j`, `j≥3`, whether or not a second orbit exists. We have `N=4HJ F²≤16H² ac≪X³` by (1)–(2), `H=acJ`, `F≤ac+1`. Each N permits `O_ε(X^ε)` factorizations into `4ac(JF)²`, each prescribing p. Exponents `j≥5` thus cost `O_ε(X^{3/5+ε})` inputs since `M≪X^{3/5}`, `j≪log X`.

For cubes write `M=n s²`. Then `2w J F=s(4M−3)`. Take `a≤c`. We have `1≤a≤2n w²/F≪w³ J/s³`. Since `F|a²+n w²`,

```
       4M−3 | 2wJ(4s²a²+3w²).
```

Indeed `4M−3|2wJ(a²+n w²)` and one multiplies by `4s²`. If `w²J≥s X^{1/3}`, then `n≤X^{2/3}/s`, giving `O(X^{2/3} log X)` possibilities for n,s and hence M. Otherwise sum the number of choices for a over `J≤s X^{1/3}/w²`: this is `≪X^{2/3}/(s w)` at fixed s,w. Each choice gives only divisor-many M by the display. Since all variables are polynomially bounded, summation and factorization cost `O_ε(X^{2/3+ε})` inputs in all.

### 3.3. Paying at the generator, second orbit higher

The remaining case has `N′≫N³` and therefore `t′≫n t³`. By (4),

```
         k′ ≤ 2n W² w′J′/t′ ≪ w/(J F³ w′J′).                      (6)
```

For fixed w there are `O(w log(2w))` possible triples `J,F,k′` by summing `J k′≪w/F³`. For each such choice there are `O_ε(w X^ε)` possibilities for n:

* If `k≤k′`, then `2√n w≤a+c=kF≪w`, giving `n≪1`.
* Otherwise put `s=(k−k′)/(4n)≥1` by (4), and take `a≤c`. Then `a s≤w²/(2F)` from `a+c=kF`. Also

  ```
        n(4F s a−w²)=a(a−F k′).
  ```

  Neither a nor c equals `F k′`: if e.g. `a=F k′`, then `F=1` by `(a,F)=1`, and `4n|c=k−k′`; coprimality forces a to be a square, impossible for `k′≡3 (4)`. Thus when `a≤w` there are only divisor-many n per a. Otherwise `s≤w` and

  ```
        4F s a−w² | w²(w²−4F²s k′)
  ```

  by multiplying the previous identity by `(4Fs)²`. The right side cannot vanish: `w²=4F²s k′` gives `a=4nFs` by cancellation and hence `c=F k′`. So each such s leaves only divisor-many a, each fixing n.

Once these letters are fixed, `ac=n w²` leaves only `O_ε(X^ε)` choices and p follows from (2).

**Finish.** All paid tuples with `w>X^{1/4}` cost

```
    ≪_ε X^ε Σ_{w>X^{1/4}} Σ_{n≤X/w²} X/(n w²)  ≪_ε X^{3/4+2ε},
```

using divisor bounds on splitting `ac` and selecting `F|a+c`, and counting J by `J≤X/(n w²)`. For `w≤X^{1/4}` the bound in §3.3 summed over w is `O_ε(X^{3/4+3ε})`; §3.2 is smaller. Adjust ε. This proves the theorem.

## 4. Checks, screens and scope

**Replay by substitution.** Same-period coincidence *does* occur among failed launches. At `p=181`, take the pairs `(x;u,v)=(50;625,2),(58;1,1682)`. Both have `H=2,J=1,F=33,D=2178`, both are strict minima (`u,v<2xF`). They are distinct orbits: at a strict minimum the neighboring sum in §1 forces `x>Dp/(4D−1)` and then the recurrence increases strictly outwards on both sides. To check the polarization (5) independently of the size bound at payment, use `A=A′=1,B=B′=2,(b,d,i,j)=(25,1,1,29)` and `t=33`. With `bd` in place of w in the first p-equation, the algebra gives `P=725,Q=1,R=25,S=58,G=2,M=4,C=1`, `1089=1056+32+1`. The crucial estimate `F≤n w²+1` with **normalized** `w=1` fails here because the first pair is not paid. No enumeration or numerical threshold enters the theorem.

**The field exception is real inside 𝔐.** Here n is a free parameter, not assumed squarefree. For example let `n=38` and `p=64n²−13n−1=91921≡361 (840)` (trial division through 303 suffices). Take `a=1,c=n,J=F=1,q=4n+1,r=5`. This is a launch by `p=4n q r−q²−n r²` and `(q,5n)=1`, and its price n fails. It has a paid companion with `a=1,c=n,J=16n−3,F=1`, whose period is the cube of the first unit by §3. These formulas work whenever the indicated p is prime, `n≡38 (840)` positive. **CONDITIONAL on Bunyakovsky**, this already gives infinitely many exceptions: the progression polynomial has nonsquare discriminant up to a square factor (`425`), and no fixed prime divisor by its prime value at 38 and nonzero linear variation modulo 91921. The paid formula itself is a direct identity on this thin family, not a way to force a companion elsewhere.

|Screen|Check|
|---|---|
|F1 odd squares|At a unit window the reciprocity calculation of §1 requires a negative Jacobi sign, impossible at an odd square. This is not a statement about scaled ES solutions.|
|F2 `8/131,8/241`|No numerator-uniform **supply** is inferred. At four, `(a,c,J,F)=(1,44,1,1),(1,69,1,2)` respectively work in (2), neither with the even J needed to halve all denominators. The field theorem assumes `p≡1 (4)`; the obstruction alone need not separate numerators.|
|F3 composites|Primality is used in §1 (division by p), §2 (`C/d=pL`) and (5). No assertion of a launch at 4545 or at the composite zeros in `data/z58/screens/`.|
|F4 restricted zeros|No required hit with fixed F, J, a, even level or any period. The two paid orbits at 3361 have `(a,c,J,F)=(5,34,5,1),(1,29,29,10)` and distinct n, respectively 170 and 29. Neither the 14 star zeros nor the b=1 zeros nor any `R₈` zero in `data/z58/screens/` tests an asserted universal supply here.|

**Assessment.** This rules out a specific proposed escape: start with a failed doubled launch (or a failed scalar divisor above m) and repair it by *any* other integral representation, even changing the order, as long as the quadratic field is retained. The exceptional set bounds a property of that method, not failures of ES. It gives no presumption of a collision or its absence at an individual large prime. It does not apply to the graph of unrestricted root labels in RAW §§1–7, or forbid changes of field. No external priority claim.

## 5. Where can one change field?

**Theorem.** Project doubled launches and the scalar data of §2 (including `4∤N`) to

```
     (x,y,z;D),   y=Y/4,  z=Z/4,  D=N/4
```

in §2, or use (3) directly in §1. Use unordered y,z, and call points on one reflection walk one orbit. At every fixed prime of §1:

* For two distinct orbits sharing **any one** of the slots `x,y,z`, even in different roles, the two vertices carrying the shared slot have x-coordinates at most `exp(O((log p)³ log log p))` (effective, relative to Baker–Wüstholz).
* Two distinct orbits sharing **any ratio of two different slots**, even in different roles, have both x-coordinates at most `p^{O(1)}` (elementary).

In particular, arbitrarily high excursions on a failed scalar or doubled walk cannot switch to a paying doubled walk by either operation. The theorem does not prohibit returning to the indicated bounded region and switching there. The slots are the ones in (3), **not** unrestricted labels of RAW §1, and equality of a slot or ratio is exact, not modular.

**Reduction.** In both cases `N≥5` is nonsquare, and the reflections change x to `4y−x` or `4z−x`. Indeed for scalar data the first is the cone involution, and composition with the unit gives the second (§2). Thus all iterates are positive. Take a vertex minimizing x, which by (1) or the reduction in §2 has `x≤2p/3`. For a doubled orbit `uv=x²/(HJ)` implies `F≤2x²/(HJ)`, so `D≤4x⁴`. For a scalar orbit `U V₁=4x²/(eI²)` gives `L≤8x²/(eI²)` and `N=eI² L²≤64x⁴`. Thus `D≤16p⁴`. There are `O(p⁵)` projected orbits, since the minimum x and integer N determine the projected point. The bounds used below are uniform per pair of orbits. Always

```
               x/4 < y,z < 4Dx
```

by (3). In particular all three slots have polynomial height at a minimum.

**Slot coincidences.** On an alternating walk indexed by the integers with the minimum at index 0, `x_{i+1}+x_{i−1}=(16D−2)x_i−4Dp`. The other slots are `(x_i+x_{i±1})/4`. Reading outwards on either side, all three sequences have the form

```
      c + A λ_N^j + A* λ_N^{−j},    j≥0,
      c = Dp/(4D−1) at x,     c = Dp/(2(4D−1)) at y,z.
```

Indeed this is the solution of the recurrence, then the indicated adjacent sums. Here A and A* are conjugate quadratic numbers, strictly positive by positivity in both directions: the x sequence is not constant since otherwise `y=z=x/2`, giving `D=1/4`. They have absolute logarithmic heights `O(log p)` by solving the two linear equations for x at indices 0 and ±1 (values `O(p⁵)`; the determinant `λ_N−λ_N^{-1}` is nonzero), then taking the adjacent sums. Thus `A,A*` and their inverses are `p^{O(1)}` in size.

Suppose slots agree at value S on different orbits. The offsets c and c′ are distinct: the two roles have disjoint ranges, and within a role each offset determines D. At the same D a common x forces the same pair; a common y or z forces either the same pair at x or the other root `4y−x` as in §1, even for rational D. As the offsets are rational of polynomial height, `|c−c′|≥p^{−O(1)}`.

Let the outward indices be j and i, and use B in place of A for the second walk. For S larger than a sufficiently large absolute power of p,

```
 A λ_N^j = S−c+O(p^{O(1)}/S),      B λ_{N′}^i = S−c′+O(p^{O(1)}/S).
```

This follows first by bounding the decaying term by `p^{O(1)}`, then by `A A*/(A λ_N^j)`. In particular `i+j≪log S`, and the two growing terms are not equal by the offset gap. Hence

```
 0 < |log(A/B)+j log λ_N−i log λ_{N′}| ≤ p^{O(1)}/S.
```

Use the classical Baker–Wüstholz linear form bound (*Logarithmic forms and group varieties*, 1993): for at most three positive algebraic numbers of absolute logarithmic heights at most H, `H≥1`, in a field of degree at most four, the absolute value of a **nonzero** integral linear form in their real logs, with coefficients bounded by `B₀≥2`, is `≥exp(−C H³ log B₀)` with effective absolute C. Indeed the real logs are `O(H)` in bounded degree; omit arguments 1. No independence is needed, including when both units lie in the same quadratic field. Alternatively in that case combine the unit terms using the period comparison of §3: each unit is a power with exponent `O(log p)` since the generator exceeds 2. Thus `log S≪(log p)³ log(2+log S)`, giving the asserted height by monotonicity of `s/log(2+s)` and slot comparability.

**Ratio coincidences.** Orient y,z as necessary. At a ratio R, one of the following monic polynomials takes value `O(p^{O(1)}/x)` by (3), using `R≤16D`:

```
 y/x :    T²−4D T+D,
 x/y :    T²−4 T+1/D,
 y/z :    T²−(16D−2) T+1.
```

For instance `y/z+z/y=D(4−p/x)²−2`. All are irreducible since `D(4D−1)=N(N−1)/4` is nonsquare. The constant term separates the three roles (`D>1`) and the coefficients determine D. With the same role and D, R determines x by `y/x+z/x=D(4−p/x)` and `yz/x²=D`, hence the same point. Otherwise at least one of the two x values is polynomially bounded: the two polynomials are coprime, and a Bézout identity with rational polynomials of degree at most one has coefficients of polynomial height by the four-by-four linear system. Evaluate at R. The bounded point gives R of polynomial height by the slot bounds and denominators dividing four. At the other point its polynomial value is nonzero rational of polynomial height, proving the second bound too.

**Actual switch.** At `p=929, x=7440` use `(u,v)=(1,28830),(31,28800)`; both have `F=1`, but `(D,H)=(1920,240),(62,62)`. Thus the first pays at 240, not the second. This is a genuine shared x *outside* the reduced range. It was found from known reduced launches; it gives no rule to reach the first orbit from supplied data. Replay by substitution or factor `7440=2⁴·3·5·31`. As for F2 in §4, the rigidity mechanism by itself is not a four-specific forcing input.

## 6. A supplied component across fields — and an exact cut at 66529

Try the **other** target of RAW, `1+pλ` (§11), allowing *all* changes of field. Write `P=(p−1)/4`. Use a graph on positive integers with an undirected edge s,t if

```
     L=P+s+t,       M=4st−L>0,      M | L²,       N=L²/M.             (7)
```

This weakens the rectangle test `M|st` of RAW §8 to `M|(4st)²`. It allows every RAW §11 factorization: for a label there put `x=P+s`, `Y=t`. Then `M=(4x−p)Y−x` and `N=(x+Y)²/M=e m²`. No integral representation of the factorization is required to use our graph. A move retaining x or Y stays in a component, and one may even reverse the two *shifted* roles at will. These are not the unrestricted root moves of RAW §§1–7, where m need not be integral. Even a rational equality on the ray `x:Y` does **not** by itself give an edge between two vertices here.

**Actual supply and payment.** Every prime `p≡1 (4)` has the edge `(1,P+1)` (`M=2(P+1)`), and the walk `N=2` through `(P+1,2P+3)` joins it. If `M|t²`, then `M|x²` since `x=(4s−1)t−M`. Also `x<p` in the following direct construction when `p∤x` and the Type II split exists: it is the ordinary divisor test `M≡−x mod 4s−1` (RAW §8). Concretely, `Y=t=(x+M)/(4s−1)` and `Z=(x+x²/M)/(4s−1)` are positive integers for `p∤x` (the complementary divisor has the same residue), giving `(x,pY,pZ)`, so `x≤p/2`. Conversely a Type II solution gives such an edge by taking `M=(4x−p)Y−x` (then `M|x²` and `M|t²` since `p∤x`). The flipped test `M|s²` works with `p∤(P+t)`. The supply therefore has a concrete use **if** one can force such an edge in the supplied component. Merely adjoining a second, known paid edge somewhere in the graph would be circular.

**Method counterexample (CERTIFIED, exact integers, engine below).** At `p=66529≡169 (840)`, even using the *entire* component of 1 in (7), with no height cutoff:

1. No occupied s gives **any** ordinary ES denominator `P+s` or `p s` (either type).
2. No such s gives a doubled launch of §1 at `x=P+s` or with `y/x=s` or `z/x=s` in (3). Thus there is not even an unpaid doubled orbit reachable by keeping either denominator of the formal triple `(x,p y/x,p z/x)` in the corresponding role.
3. All occupied periods are `2 mod 4`. None admits **either** RAW §11 atom exit at that same N, even in a different factorization or order. The nonbasic pair would require `4g|m²`. The basic exit would give a paid tuple with `N=J(a+F)²` or `J(c+F)²` in (2), and the lists are disjoint. Indeed, the unnormalized letters on the paid label have the form `a d,c d,F d` with `e d²=J` by cancelling the common d, so `e m²` gives exactly the displayed N. The small-norm test in RAW §11 also reduces to a basic atom.

**Why the finite certificate covers infinite walks.** Always `N≥2` since `L²≥4st>M`. Vieta at fixed t replaces s by the positive integer `s′=(4N−2)t−N−2P−s` (the product of the roots is `(P+t)(P+t+N)`). Thus every edge lies on a two-sided integral walk, with the successive slots obeying this recurrence. At its least slot s orient so the smaller neighbor is t. Evaluating the monic quadratic at t=s, below or at both roots, gives

```
    (2s+P)² ≥ N(4s²−2s−P),       2s ≤ P+1+√(2(P+1)²−1).
```

The second follows using `N≥2` if the bracket is positive and is automatic otherwise. For each such s it suffices to try `M|(4s(P+s))²`, since `M|(4st)²` and `(4s−1)t=P+s+M`. Check (7) again, `t≥s` and `2t≤(4N−2)s−N−2P`. This gives **159** representatives. Overlapping their actual slot sets up to p joins 17 to the source. For each of the `17·142` crossing pairs, some modulus from 2 through 820 has **disjoint slot sets** on the two walks: iterate the invertible recurrence on ordered pairs until the initial pair returns (at most the modulus squared steps). Thus these 17 are the entire component, not a search heuristic. All slots on them are odd by the two starting parities and recurrence. In particular M, even, cannot divide either slot squared.

For item 2 enumerate the doubled walks by (1), testing `uv|x²` and `k|u+v`. There are 126 representatives. Compare `x−P` by the recurrence of §1, shifting its constant accordingly. All `17·126` pairs separate by the same method through modulus 287. For integral `y/x=JFa q/r`, coprimality forces `r=1`, so `q<4cJF` by reflection positivity, giving `x<4H cJF≤4D²`. Likewise for z. Directly test the adjacent sums in §5 to this bound; there are 206 distinct integral residual slots. For item 1 enumerate **all** sorted triples with smallest denominator `p/4<x≤3p/4` by `(ky−px)(kz−px)=(px)²` and `k=4x−p`; 38 triples with 96 distinct denominators. To compare either finite list with the 17 walks, iterate from their minima on both sides until first exceeding the largest relevant slot. This is exhaustive: for `z′+z_prev=Tz−C`, `T>2`, a minimum has `(T−2)z≥C`, and thereafter successive differences are nondecreasing outwards (no constant walks here).

Replay (single author Python engine, no statistical input):

```
(ulimit -v 800000; timeout 60 uv run --offline --no-project python -B scripts/z113_hsupply_slots.py)
```

**Sharp distinction for rays.** Vieta reaches `(s,t)=(9P+15,2P+3)` on the universal `N=2` walk, so `x:t=5:1`. At 66529 the ray does pay: `39|p+5`, `39≡−1 mod 20`, giving `(a,c,J,F)=(5,1706,2,1)`. It pays also via `2559|p+5` with `(5,26,128,1)`. These are old fixed-ray tests, not proofs of universal transport. They do show why it is essential not to extend the cut to unrestricted ray changes. The example is at a b=1-line zero, not an ES failure. The no-go uses no numerator-uniform supply of payment: even the starting edge exists formally at `p=1`. For that formal input the minimum bound forces `s=1,N=2`, so every edge there belongs to the single walk through `(1,1)`.
