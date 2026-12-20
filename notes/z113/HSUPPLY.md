# HSUPPLY — can a second launch pay in the same field or pivot orbit?

## §0

Result: At each prime `p≡1 (4)` a paying doubled-budget orbit is the **only** launch orbit of its period; outside `O_ε(X^{3/4+ε})` such primes `p≤X` it is alone even in its entire real quadratic field.
Result (across fields): At every such p, retaining any slot or slot ratio between the projected scalar or doubled walks of §§1–2 cannot change orbit above the height in §5.
Result (supply): The p-weighted versions of the doubled budget, **not** RAW §14 itself, have unbounded above-threshold witnesses at every prime `p≡1 (4)`. Even all pivots plus one final free slot/ray resplit at high grades buy exactly the old divisor test at the chosen launch window (§§7–9).
Result (price): §10 decides payment of **any** positive rational triple of `4/p` under all share pivots by a p-adic centering and an explicit integer price, without enumerating ES triples. No nonintegral `ℤ[1/p]³` source even reaches an unpaid unweighted launch. §11 constructs selected weighted sources blocked even with one arbitrary slot/ray resplit **interleaved**, for primes outside the elementary `(p+1)`-divisor family (a thin set). The same obstruction occurs at 57241 with linked carriers 3 and 5, the smallest possible odd failed pair (§12). At 101641, one orbit is isolated under **any number** of such moves among all dyadically integral orbits passing the centered height inequality (equivalently, the odd linked orbits with the two integral variables of matching p-divisibility, §13).
Label: PROVED (elementary, using the reduction in [RAW §14](../z112/RAW.md) and the standard divisor bound; §5 slot height relative also to Baker–Wüstholz; §§8,11 supply relative to Dirichlet; density readings use fixed-AP PNT and reciprocal sum divergence); CONDITIONAL (§4 infinitude illustration on Bunyakovsky); CERTIFIED (§6, §11 example, §§12–13, coverage below); Assessment on the missing unweighted supply.
Scope: Method-internal: repair inside the real reflection field (§§1–4), across fields retaining specified slots (§§5–6), or by share pivots with the specified allowances for resplitting (§§7–13). No lower bound on the number of fields paying, no restriction on arbitrary changes of field, no proof or disproof of ordinary ES. The §3 bound at `dc073158b` supersedes the first `4/5` version at `887f1d6f2`.
Review: cross-model live review RHSUPPLY through `936cd8318` (scope/size clarifications applied; §6 independent component and item 1 enumeration, author engine replay and hand checks for 2–3; §§7–11 proof review, sample replays and independent §10 implementations; §11 author enumeration replay and reviewer shallow BFS; §12 independent ES enumeration). §13 author Python engine, additional author C++ center list check. For subsequent review of §13 and §10's height guard see the separate RHSUPPLY report.
Triage: BARRIER-SCOPED + METHOD-CX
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

## 7. A global obstruction at the input prime

Next try to supply payment from the *other* two charts, where the residual ratio contains p. They will have many above-threshold auxiliary witnesses (§8). To test whether they can descend, allow all the positive share pivots of [z82 CAP_TO_ES §1](../z82/CAP_TO_ES.md), not just alternating reflections. That note gives, among other results, the obstruction at a prime **away** from the numerator and denominator, the Vieta model `(ΣA_i)²=∏A_i` with invariant squareclasses and a **complete** real orbit invariant (Markoff normal form). Formula (8) below refines those squareclasses; we need the following different obstruction **at p itself**. All denominators below are values of the variables in a unit fraction, not denominators of the shares.

**Theorem.** Let p be prime, `p≡1 (4)`, and `4|m`, `p∤m`. On positive rational triples for `m/p=1/X₁+1/X₂+1/X₃`, the orbit of **any integral triple** under all share pivots and permutations meets `ℤ[1/p]³` only in permutations of that triple. Here `ℤ[1/p]` allows arbitrary p-powers as the reduced denominators of the `X_i`. Intermediate triples can be arbitrary positive rationals. No assertion for larger move groups, e.g. free changes of splitting on a fixed ray.

**Integral labels away from p.** Write the shares `p/(m X_i)` as `u_i/T` with positive integer `u_i`, gcd of the three 1, `T=Σu_i`. The pivot interchanges a share with the sum of the others, preserving their ratio. Before renormalization it sends

```
              u_i ↦ (u_j+u_k)²/u_i,
```

fixing the other two. Start at any triple in `ℤ[1/p]³`. Write `T=p^h T₀`, `u_i=p^{e_i} a_i` with `T₀,a_i` p-units. Since `X_i=p T/(m u_i)`, `m a_i|T₀`. The `a_i` are pairwise coprime: a common prime divides T, hence also the third numerator. Thus

```
                  T₀=m a₁ a₂ a₃ J=:K
```

for some integer J. On **every** subsequent primitive share vector, retaining labels under permutations, the same `a_i,J` work in

```
     u_i=p^{e_i} a_i R_i²,          T=p^h K R₁R₂R₃,
     p∤R_i,    (R_i,J)=1,          (a_i R_i,a_j R_j)=1   (i≠j).      (8)
```

Here h, the `e_i` and the positive `R_i` may change; initially all `R_i=1`. Indeed `T−u_i=a_i R_i Q` with

```
 Q=p^h m a_j a_k J R_j R_k−p^{e_i}R_i>0.
```

The new unnormalized coordinate is `a_i Q²/p^{e_i}`. Q is coprime away from p to `a_j a_k J R_j R_k`, so only a power of p is required to renormalize; take `R_i′` the p-free part of Q. The unnormalized sum is `T(T−u_i)/u_i`, giving the claimed new T. This proves (8) by induction. At any return to `ℤ[1/p]³`, each `R_i` divides `J a_j a_k R_j R_k` by integrality away from p, hence is 1. In particular at integral payment each `e_i≤h+1`, so necessarily

```
                     K ≤ p(a₁+a₂+a₃).                              (9)
```

**One zero exponent.** Suppose our initial `ℤ[1/p]³` triple is not integral, and the p-exponents are `0,r,s` with `1≤r≤s`. Then `h=0, s≥2`. In order write the `a_i` as `a,b,c`, so

```
      K=a+p^r b+p^s c,   w=(m b c J−1)/p^r=(b+p^{s−r}c)/a.
```

Since `p∤a`, w is integral and `w≡3 (4)`. For `r≥2` use `a≤b+p^{s−r}c` to get `K>p(a+b+c)` immediately. For `r=1`, `b≤(1+pw)/(4c)` gives `a≤p/(4c)+1/(12c)+p^{s−1}c/3<p^{s−1}c`, again giving the strict violation of (9). In this last argument `w≥2` would already suffice, with `1/8` and `1/2` instead of `1/12` and `1/3`.

**Two zero exponents.** Suppose instead `e=(0,0,s)`, `s>h+1`, still with a nonintegral starting triple. The *share* valuations are `−h,−h,s−h`. Pivoting either of the first two keeps these values (for `h=0` the other unit remains a unit after adding the third share). The first pivot on the third changes them to `s−2h,s−2h,0`. If `s−2h>1`, no reduced continuation can reach integrality. Indeed in state `0,i,j` with both positive, the unit is the last pivot; pivoting another gives `0,i,i+j` or `0,j,i+j` up to order. This is the local argument of z82 A; at p it is valuations **above 1** that are forbidden at payment.

On the other hand `s≤2h` is impossible: `a+b≥p^h`, and `a+b+p^s c=p^h m a b c J` would give `4p^h(a+b−1)≤a+b+p^{2h}`, impossible for `h≥1`. This leaves `s=2h+1`, with `h≥1`. A reduced word would have to pay **at** the first pivot on the third: it gives share valuations `1,1,0`, and each further reduced step leaves a valuation at least 2. But by the formula for Q,

```
                   R_i′ ≡ −R_i (mod 4)
```

since `p≡1 (4)` and `4|m`. At that first pivot the third root changes from 1 to `3 mod 4`, excluding payment by (8). This exhausts nonintegral starts, since three zero exponents cannot occur there. Reversal of the word gives the exclusion in the theorem.

**Different integral payments cannot share the orbit.** At an integral triple `h=0`. Otherwise at least two of the `u_i` are p-units, hence two denominators are at least `p²`. The residual after the third unit fraction is at least `m/(p(p+1))>2/p²` since `mX−p≥1` for that denominator X. Consequently the paid exponents are 0 or 1. At least one of each occurs by primitivity and `m≥4`. By (8) the sum of those `a_i` bearing exponent 1 is determined by K. Two different such subsets either exchange equal letters, giving the same triple up to permutation, or one letter is the sum of the other two. In the latter case K is `p+1` times that one letter; cancellation implies `m|p+1`, impossible. ∎

## 8. Supply and exact price failure for the p-weighted charts

The straightforward Type I attempt in the z112 RAW lead inventory divides by p in a Vieta step, which need not be integral. We can repair **integrality** in a graded system. What is lost is exactly the control of the grade at which the two roots are 1.

Use `m=4`, and also `m=8` for the two controls below. The following two p-weighted tests at a positive integer X are **not** the unweighted launch of §1:

```
       mX−p | U+pV    (Type I slot),       mX−1 | U+pV    (dual Type II slot),
       (U,V)=1,   p∤X,   UV|X²,   H=X gcd(UV,X)/(UV).
```

Require positive moduli. With `UV|X` these split the residual after `1/X` or `1/(p X)`, respectively, by the ordinary factor test with denominator `pX`. In particular at equality `mX−p=U+pV` the other two denominators are `pX/U,X/V`; the same pair works at equality `mX−1=U+pV` with first denominator `pX`. With `UV|X²` they can instead be rational.

**Theorem (relative to Dirichlet).** At **each** prime `p≡1 (4)` there are solutions to both weighted tests at equality, with `H>p/4` arbitrarily large, joined by a single pivot, such that even the unrestricted pivot orbit cannot pay. The same holds with `m=8, H>p/8` at **131 and 241**, where there is not even an unrelated integral triple. In the unweighted §1 test this cannot happen: its threshold actually pays. In particular the weighted witnesses are not a supply for §1.

**Construction.** Choose `q≡−p mod m`, `q|p^i+1` with odd `i≥3` and `(-q/p)=−1`. For four take a prime `q≥7`, `q≡3 (4)`, `(q/p)=−1` by Dirichlet. By reciprocity take i any sufficiently large odd multiple of `(q−1)/2`. At `(m,p)=(8,241),(8,131)` take respectively `q=7,21`, with i any positive odd multiple of 3 (directly `p³≡−1 mod q` in each). Put

```
 C=(p^i+1)/q,    J=(p+q)/m,     1+p C+p^i=m C J.
```

Start with primitive shares proportional to `1,p C,p^i`. These give a nonintegral point in `ℤ[1/p]³`. For the two eight-controls use only the one-zero proof of (9)'s violation, which works also at `131≡3 (4)`: `r=1,s=i,w=C+p^{i−1}≥2`. Thus **no pivot word pays**, also in those controls. The claim that the controls have no solutions at all uses the known F2 screen (or enumerate the smallest denominator as in §6 with m replacing 4).

From `j=i` down to 0 maintain

```
  A s²+p B t²+p^j=m C J s t,   A B=C,   (A s,B t)=(s t,J)=1,
  p∤s t,   (A,B,s,t) initially (1,C,1,1).
```

For `j≥1`, set

```
   r=(m B J t−s)/p = (B t²+p^{j−1})/(A s),   (A,B,s,t) ↦ (B,A,t,r).
```

The first numerator is divisible by p by reduction at `A s` a p-unit; the second expression shows positivity. The new r is a p-unit when `j>1`, and at `j=1` use `B=C` because i is odd, and `(-C/p)=(-q/p)=−1`. Reducing `p r=m B J t−s` preserves both gcd conditions. This step is the pivot at `A s²`: the Vieta replacement gives `A p² r²`, then divide the three integers by p and reorder. Thus j drops by one. In particular the inverse is an upward step, not a second same-grade reflection.

At `j=1` and `j=0` take `X=C J s t`, `U=A s²`, `V=B t²`. The displayed equalities give the two charts; `gcd(U,X)=A s`, `gcd(V,X)=B t`, so `H=CJ>p/m` in both. Only the **seed** needs to lie in `ℤ[1/p]³` to use §7. At grades 1 and 0, the non-first slots are `p B J t/s` and `A J s/t`, with reduced denominators s and t. The integer root pair 1,1 in this construction is supplied **at high grade**, not at either required grade. A naïve attempt to reflect t at fixed grade would use `m A J s/p−t`, not integral here. The exact lowering step above does not implement that operation. For replay at `i=3`, the two eight-controls have `(C,J,s₁,t₁)=(1999646,31,2057727,2117495)` and `(107052,19,124213,144125)` respectively (subscript 1 denotes grade). At `p=17,m=4,q=7`, `i=3` gives `(702,6,991,1399)`.

**Screens.** The choice of q requires a negative sign at a prime `p≡1 (4)`, unavailable at odd squares by quadratic reciprocity with `p` replaced by the square (F1). For F2 the false generalization is precisely the weighted price assertion, not a refutation of an eventual bound. Neither prime reduction nor this construction supplies unweighted or paid points at 4545 or at any of the restricted zeros (F3–4). Starting at an unrelated p-local triple and searching for payment with the pivots alone cannot work by §7. Here “p-local” refers only to the explicitly defined `ℤ[1/p]³` condition, not to the valuation ring at p. The next section tests a final free resplitting, which need not preserve (8).

## 9. Can the supplied launch at least move the window?

A pivot word might produce an integral denominator that can be retained in an entirely **different** splitting, or the ratio of two such denominators. For the unbounded supply the following cut is exact. Use §8 with `m=4`, prime q, and write `ht(r/s)=max(r,s)` in positive lowest terms.

**Theorem.** In the full pivot and permutation orbit, if `B≥1` and `p^i>20 B²`, the only points with *any one* of their three denominator variables of height `≤B` are, up to permutation, among the following:

* the original seed `1,p^i,Cp`, with the slot J;
* its pivot at `Cp`, with the slot `pJ/q`.

Only the indicated slots can be of that height. Moreover every pair ratio in the orbit has height at least `C/2` regardless of B.

In particular, at each fixed p,q, **for all sufficiently large i in §8**, these are the precise prices of one final arbitrary move after any pivots:

1. Retaining a pair ratio cannot pay.
2. Retaining one denominator can pay **iff** ordinary ES has a solution containing `J=(p+q)/4`. This is exactly the original divisor test `D| (pJ)²`, `D≡−pJ mod q`, with no gain from the excursion (both Type I and Type II are allowed). Indeed `pJ/q` is not integral, and J is available to begin with. Take `B=p⁴`: every integral denominator is at most B by splitting after the smallest `x≤3p/4`, giving upper bound `px+(px)²`; so are the heights of the ratios. For instance `p=3361,q=31,i=15` has `C>2B` and passes the height cutoff, but the original J fails. Check `J=848=2⁴·53` and the residues of `2^a 53^b p^c mod 31` with `|a|≤4, |b|,|c|≤1`: they omit `−1`. This is equivalent to the divisor test by dividing D by `pJ`.

**Proof.** Write (8) as

```
    p^u R²,   p^v S²,   p^w C T²,       sum = p^h · 4 C J R S T
```

(using T for the last root here). These shares give the pair ratios up to reciprocation. The ratios involving C retain the whole p-free factor C on one side by coprimality. For the remaining ratio remove the common power of p in the first two entries. There is no further common factor, and their sum after division is still a multiple of C. This proves the ratio bound.

At either of the first two slots the numerator in lowest terms retains `CJ=(1+pC+p^i)/4>B`. Thus suppose the third variable

```
       X=p^z JRS/T,     z=h+1−w
```

has height at most B. Then `JRS,T≤B`. Set `D=T²(4X−p)>0`, `D₀=D/p^δ` with `δ=v_p(D)`. This is a p-free positive integer `≤4 B²`: for `z≥0` bound D by `4T·(p^z JRS)`, for `z<0` first clear `p^{−z}` and bound by `4T·JRS`. The sum equation gives

```
      q(p^U R²+p^V S²)=(p^i+1)D,     U=u−w+1,  V=v−w+1.
```

Now `qR²,qS²≤4B²` and `q²R²S²≤16B²` since `q<4J`. Equal exponents are impossible, since they would imply `p^i+1 | q(R²+S²)`. Orient `U<V`; then `U=δ`. Write `j=V−U`, so

```
          qR²−D₀ = p^i D₀ − qS² p^j.
```

The left side has magnitude below `p^i`. If `j<i`, then `p^j>max(qR²,D₀)`: indeed `qS² p^j=(p^i+1)D₀−qR²>16B²D₀≥q S² max(qR²,D₀)` by `D₀≥1` and the product bound above. Thus in either case divisibility by `p^{min(i,j)}` forces zero. It follows that `j=i`, `R=S=1` by p-freeness and coprimality, and `D=q p^δ`.

Consequently `T((p+q)p^z−pT)=q p^δ`, so `T|q` by p-freeness. If `z≤0`, then `δ=z`, giving `T(p+q−p^{1−z}T)=q`; the only choice is `T=1,z=0`. If `z≥2`, then `δ=1` and `T((p+q)p^{z−1}−T)>q`, impossible. At `z=1,T=1` the number `p+q−1` is strictly between q and pq, impossible. At `z=1,T=q` one gets `δ=2`. Finally `U=δ,V=δ+i` and primitivity give exactly the two vectors `1,p^i,Cp` and `p,p^{i+1},Cq²`. The second is a direct pivot at Cp. ∎

**Scope.** The proof does not prohibit interleaving arbitrary resplittings with pivots, changing p, or choosing a good q by other means. It identifies exactly the missing input for the path that starts with the unconditional §8 supply and ends with one ordinary slot or ray test. It is not a new exclusion of all adaptive window methods.

## 10. Exact orbit price, starting at an arbitrary rational triple

Here is a test of the full pivot escape which does not presuppose a `ℤ[1/p]³` source or an enumeration of integral triples. It also gives the correct replacement for the failed weighted threshold of §8. Use `m=4`, prime `p≡1 (4)`, primitive share numerators `u_i`, `T=Σu_i` as in §7.

**Theorem (elementary).** On input **any** positive rational triple for `4/p`, the following test is necessary and sufficient for its orbit under pivots and permutations to contain a positive integral triple.

1. Require `T²/(16u₁u₂u₃) ∈ ℤ[1/p]`.
2. Center the *share* valuations at p. The target is `0,0,1` up to order. Otherwise require `0,i,j` with positive coprime i,j, and pivot on the unit share (valuation 0). Repeat, including the requirement. A failed requirement rejects the input.
3. At the center write, in that order,

   ```
       u₁=a q²,   u₂=c r²,   u₃=p F t²,
       T=4acJF q r t,           H=acJ,       d=4H−p t.                (10)
   ```

   To get the roots `q,r,t`, for `w=u₁,u₂,u₃/p` respectively take `w/gcd(w,T/4)`. The other letters are now determined. Accept precisely when

   ```
                       d>0   and   (t=1 or d=1).                      (11)
   ```

   At `t=1` the payment is `(H,p aFJ,p cFJ)` (Type II); at `d=1` it is `(pH,aFJ,cFJ)` (Type I). The two cases are disjoint. H in (10) is the **centered** H, not necessarily the H measured in §8.

**Proof: the integral labels.** Write `w_i` for the p-free part of `u_i`. Step 1 is equivalent to `4|T` and `w₁w₂w₃|(T/4)²`. Each `w_i` has all prime factors dividing T, hence they are pairwise coprime by primitivity. Taking `R_i=w_i/gcd(w_i,T/4)` gives exactly (8): at a prime of `w_i` of exponent e, with f its exponent in `T/4`, the first exponent is `v(R_i)=max(0,e−f)≤e/2`. Thus `a_i=w_i/R_i²` is integral, `a_i R_i|T/4`, and the quotient after removing all `a_i R_i` and p-powers is an integer J coprime to every `R_i`. Conversely (8) implies step 1 and recovers precisely these labels. In particular step 1 is invariant in both directions by the proof of (8), and required at any payment by §7.

**Proof: which valuations suffice?** From a center, either of the first two pivots retains the center, while pivoting the third gives `0,1,1` up to order. A reduced continuation thereafter always gives `0,i,j` with positive coprime i,j by §7. Conversely pivoting the unit in such a state when `i<j` gives `0,i,j−i` up to order. When `i=j=1` it gives `−h,−h,1+h`, where `1+h` is the valuation of the sum of the two nonunit shares. Thus step 2 terminates. From any state reached from a center the procedure must return to a center: it reverses the uniquely determined last pivot outside it.

It remains to check that **all** payments are accessible from centers. By §7 an integral triple has share valuations `0,0,1` or `0,1,1` and all roots in (8) are one. In the latter case write the numerators as `p a,p c,F` with `4acJF=p(a+c)+F`. Put

```
              t=(4acJ−1)/p=(a+c)/F.
```

This is integral since `p∤F`. The unit pivot gives `a,c,p F t²`. We need `p∤t` to reach a center; this fact is already in [z82 §6 G](../z82/CAP_TO_ES.md) via the z81 sign. Here is an alternative elementary proof. Suppose on the contrary `t=p s`. Then `s≡3 (4)` by `p≡1 (4)`. Let `k=4aFJ−p`, so `k t=4a²J+1`, and let `D=4F²J`. We have

```
             p²+k²+D=(D s−2)p k.
```

This equation in two positive integers with `D≥4, s≥3` is impossible: take a solution minimizing their sum, order as `y≤z`, and regard z as one root of the monic quadratic. Its mate `z′=(y²+D)/z` is integral and positive, hence `y≤z≤z′`. Evaluating at y gives `(D s−4)y²≤D`, a contradiction. This proves accessibility. In particular a state `−h,−h,1+h` with `h>0` cannot lead to payment.

**Proof: the price.** At the center, pivoting either of the first two entries reflects

```
           q ↦ 4cJF t r−q,             r ↦ 4aJF t q−r.
```

These transformations preserve (10) including its coefficients and t, by (8) and the valuations. For a third pivot the primitive vector becomes

```
                  p a q²,  p c r²,  F l²,       l=4H q r−p t>0.
```

Indeed `l` is a p-unit and the formula follows by substitution or §7. A reduced word from the center can only pay while centered or at this **first** exit, since the next and every subsequent state has a valuation at least 2. At the center payment requires `q=r=t=1`; at exit it requires `q=r=l=1`. In each case this follows by (8) since all roots must be 1. This proves necessity of (11).

Conversely suppose `d>0`. Decrease `qr` as in [RAW §14](../z112/RAW.md) with `p t` in place of p and `F t` in place of F. The stopping estimate uses no primality: at the stop `1/(2aJF t)≤q/r≤2cJF t`, so

```
        p t/(H q r) ≥ 2−1/(2HJ(F t)²).
```

If `qr≥2` then `0<d≤1/(J(F t)²)`, forcing `J=F=t=d=1`, impossible since `4H−p≡3 (4)`. Thus `q=r=1`, and `l=d`. Either choice of (11) now gives the indicated payment. This proves sufficiency and the formula. ∎

**Application to the three doubled tests.** In §1 take `u,v,pF` as share numerators; here `t=1` in (10), and the *entire* center is just the original alternating walk, with no different unweighted launches anywhere else in the full orbit. No Type I escape is available. For §8 write `U=A s²,V=B n²,X=ABJsn`, by the same valuation rule as §1, and G for the quotient of `U+pV` by the displayed modulus. G is prime to `pUV`. In both tests `T=4XG`, step 1 holds and the share numerators are primitive:

* At `4X−1` use `(U,G,pV)`, already centered. Then `H=A G J, t=n` in (10).
* At `4X−p` use `(U,pV,pG)`. The first pivot gives `(V,G,p A t²)` with `t=(4B J G n−s)/p=(B n²+G)/(A s)`, integral by the two expressions. If `p|t` reject as above; otherwise `H=B G J` in (10).

Consequently the weighted price can be tested directly, with no search over pivot words. The missing supply is a **center** passing (11), not positivity or growth of either original weighted H.

**Stronger obstruction for §8.** No pivot orbit through a nonintegral `ℤ[1/p]³` triple can contain **even a failed** unweighted launch. Indeed, with two zero exponents in §7 such a triple cannot be reached from a center by the valuation argument. With one zero the exponent s there is at least 2. By (8) the common p-free part of `T²/(u₁u₂u₃)` is then `4 K J>4p²`. But at an unweighted launch it is `16acJ²F`. At the minimum (1) use `k≥3`, `kF≤ac(qr)²+1`, and `ac≥2` to obtain

```
           16acJ²F ≤ 16(x²+acJ²)/3 ≤ 8x² ≤ 32p²/9.
```

This proves the exclusion independently of the size of the original grade.

**Check (supporting only).** Compare the price with the complete real normal form of z82 §1 against *all* integral triples at each of `5,13,17,29,37,97,193,241,2521,3361`. Use all three doubled tests at `X<p`, their indicated one- and two-pivot images in the script, and for `p≤37` all sorted primitive share triples with largest numerator `≤74`. No disagreement; e.g. 1813 comparisons including 154 positive at 3361, counting repetitions. Replay:

```
(ulimit -v 800000; timeout 60 uv run --offline --no-project python -B scripts/z113_hsupply_pivots.py)
```

**Height guard (PROVED, elementary).** One can decide the criterion in polynomial bit time in an explicit binary share vector and p. Let `T₀` here be the *initial* primitive sum, including p-powers. During step 2 reject if any real normal-form coordinate of z82, `A_i=1/(s_j s_k)` for shares `s_i=u_i/T`, exceeds `T₀⁴`. In fact any path to a center with `d>0` passes this guard. At the start `A_i≤T₀²`. A pivot changes only its own A, by the factor `((1−s_i)/s_i)²`. If it increases A then the pivot becomes the majority share, making its new A largest. Every subsequent pivot in the reduced word then also increases its A and becomes the new majority. The last pivot *into* a center is at its new positive-valuation slot, whose final A is `16ac(JF t)²≤K² t²≤T₀⁴`: `K=4acJF≤T₀` by (8), and `t<4H/p≤K`. This proves safety. At each `0,i,j` stage with the guard still satisfied,

```
     ΣA = T³/(u₁u₂u₃) = 16acFJ² T / p^{i+j},      p^{i+j} ≤ T₀²
```

by (8) and subtractive Euclid (here `a,c,F` denote the three invariant coefficients in any order). Hence `T≤3T₀⁶`. Each pivot requires at most quadratic growth of the primitive entries before checking again, and the number of pivots is `O(log T₀)`. Gcd, p-valuation and rational arithmetic thus suffice without factoring or enumerating ES triples. This bound concerns an **explicit** supplied point; it does not make the construction of such a point at p polynomial-time.

The criterion is specific to the stated prime inputs and numerator, not a local-global implication. It prescribes neither a restricted line nor a way to force an acceptable center. The screens of §§4 and 8 still apply.

## 11. One free slot or ray resplit between two unrestricted pivot words

This version of the escape is stronger than §9: the resplit need not go to an integral point, only to the **orbit** of one. Use the actual §8 supply with `m=4`. A slot is now any of the three positive rational denominator variables of `4/p`, a ray is the ratio of any two. The resplit may keep any slot or ray, even in different positions, and change everything else.

**Theorem (relative to Dirichlet).** At **each** prime `p≡1 (4)` such that `(p+1)/2` has no divisor `≡3 (4)`, one can choose q and arbitrarily large grades i in §8 so that neither supplied doubled point can pay even with any pivots and permutations, **one** free slot or ray resplit, then again any pivots and permutations. The excluded family is elementary: for `k|p+1`, `k≡3 (4)`, `z=(p+k)/4` and `x=(p+1)z/k` give the integral triple `z,x,px`. Hence the theorem concerns the thin set of primes still left after this easy family. Its relative density is zero: sieving out `p≡−1 mod ℓ` at any finite list of primes `ℓ≡3 (4)` costs the factor `∏(1−1/(ℓ−1))` by fixed-AP PNT, tending to zero by reciprocal sum divergence in that progression. The theorem is about **chosen** auxiliary launches, not about all q. It rules out a blanket assertion that this enlarged transport always succeeds on the abundant witnesses. At 2521 there is a small explicit choice below.

**Invariants for comparing two orbits.** On each side (8) holds throughout. All roots `R_i` are odd, initially by construction at either the seed or a payment, then by the pivot formula. Thus each `v₂(X_i)` is constant (also z82 §1 I). The reduced p-free numerator and denominator of the ratio of two shares, after ignoring any power of p, are exactly

```
                a_i R_i²   and   a_j R_j²,
```

by coprimality. These are also the data for the inverse ratio of their denominator variables. In particular at a ray intersection the two matching **individual** p-free labels on opposite walks must each agree up to a square. The actual p-free integers displayed must be equal, not just of the same squareclass. These tests are valid at unbounded height on both sides.

**Choosing the source.** Each integral ES denominator is at most `B=p⁴` by §9. Each of the coefficients at an integral triple is at most B as well: there `X_i=p^{1−e_i}J a_j a_k` by §§7,10. Choose a large prime q as in §8 with J divisible by **all** primes `≤B` other than p and with `2^{v₂(J)}>B`. This uses Dirichlet with `q≡−p` modulo 4 times a multiple of that primorial omitting p (increase its power of 2 sufficiently), and a nonsquare class modulo p. This residue class is reduced. Then all three supplied slots have dyadic valuations too high for any payment orbit, since their valuations are `v₂(J)` or `v₂(J)+1` (`v₂(C)=1`).

Choose i so C has a prime `z>B` to odd exponent. For example take a prime `ℓ>max(B,q)` and any prime z dividing `(p^ℓ+1)/(p+1)`. It cannot divide `p+1`, since the quotient reduces to ℓ there. Hence the order of p modulo z is `2ℓ` (the quotient is odd), so `z>B` and `z≠q`. Start i at the odd multiple `ℓ(q−1)/2`; if necessary multiply by z to change the parity of the valuation, by the binomial theorem. Further odd multiples prime to z preserve it. This gives unbounded grades. No ray involving C can match a paid orbit because z occurs to odd exponent in one displayed p-free integer and is too large to divide any paid coefficient.

It remains to consider the two coefficient-1 slots. Their p-free ratio integers are squares **coprime to J**. So the matched paid coefficients must both equal 1 by the choice of J. Their original paid denominators have ratio either 1 or p up to inversion. It must be p: the p-valuation of this ratio stays odd under all pivots on the supplied side since i is odd, and on either side each pivot multiplies every ratio by a rational square. Thus there would be a payment `x,px,y`. Then

```
                       (4y−p)x=(p+1)y.
```

If `p∤y` we have `4y−p|p+1`; if `y=p u` we have `4u−1|p+1`. Either gives the forbidden divisor. This proves the theorem. ∎

**Explicit check at 2521.** Take `q=199`, `J=680`, i any odd multiple of 99 (`p^99≡−1 mod 199`), so `C/2≡3 (8)` by reduction modulo 16. The nine integral triples at 2521 have no denominator divisible by 8. Their distinct unordered p-free coefficient triples are

```
       (3,4,329)  (2,7,159)  (2,11,163)  (1,2,29)
       (3,4,161)  (4,17,91)  (2,27,43).
```

Thus there is no slot contact since `8|J`. For a ray, at least one matched paid coefficient must be an **odd** square. This leaves only `(1,2,29)`; neither remaining entry is a square or C times a rational square (`v₂(C)=1` and `C/2≡3 (8)`). Replay the small enumeration by the §6 split, or from `scripts/`:

```
(ulimit -v 800000; timeout 30 uv run --offline --no-project python -B - <<'PY'
import z113_hsupply_slots as S
from math import gcd
S.p, S.P = 2521, 630
sol = list(S.solutions())
labels = set()
for x,y,z in sol:
    w = y*z, x*z, x*y
    a = [v//gcd(*w) for v in w]
    labels.add(tuple(sorted(v//gcd(v,S.p) for v in a)))
print(len(sol), max((v&-v) for t in sol for v in t), sorted(labels))
PY
)
```

**Limit.** Two unrestricted slot resplits trivially reach any target: take a share `<1/2` in each of the two triples and use both together in the intermediate triple, filling in the positive remainder. This is not a construction of the target. For restrictions such as requiring the intermediate point to satisfy §10 step 1, the argument for two resplits need not apply. Neither free switches nor our obstructions supply (11) at a prescribed unsolved input.

## 12. Sharp failure even with the two smallest odd debts

The §8 sources have enormous invariants. Perhaps we could instead ask for a center with `d>0` and a small price loss. At such a center, reducing as in §10 gives

```
              q=r=1,   a+c=F t d,   4acJ=p t+d.
```

This is a linked-carrier test, not just a rational approximation: at the center and at the first exit the triples are respectively

```
     (p aFJ t,p cFJ t,H/t),         (aFJ d,cFJ d,pH/d),   H=acJ.
```

Both t and d are coprime to H and p, since `gcd(t,H)=1` by (8), and `d=4H−p t`. When odd they give actual reduced denominators dividing the other two integral coordinates (compare [z82 §6 F–G](../z82/CAP_TO_ES.md)). When odd they are also relatively prime, so `3,5` in some order are the smallest possible odd failed pair. These identities also identify the limitation of trying to buy the Type I branch merely by a strict centered height inequality.

**METHOD-CX (elementary and CERTIFIED finite check).** At `p=57241≡121 (840)`, take

```
         (a,c,J,F,t,d)=(2,43,832,3,5,3),    H=71552>p t/4.
```

Thus `a+c=45`, `4H=5p+3`. This is a genuine §10 center `(2,43,p·3·5²)` and its first exit is the triple

```
          X=(14976,321984,4095708032/3).
```

Not only does the price fail: **no** free resplit retaining one slot or ray, with arbitrary positive share pivots and permutations before and after it, can pay. This is a test of a proposed near-price repair, not an ES failure or a prohibition of changing the splitting twice. Note that `3|F` is allowed: the third root must be coprime to J, not to its own coefficient.

**Finite input.** There are 66 sorted integral triples here. Of these, 44 have no p-free primitive label of §7 in any of the rational squareclasses `2,3,43`, 11 have just one in class 2, and 11 just one in class 3. Thus there is no ray switch by §11. The only integral triple with any denominator divisible by 64 is

```
          Y=(14528,954762,1748849012544).
```

**Unbounded argument.** The dyadic valuations on X and Y are `7,6,7` and `6,1,6`. Thus by §11 only slot 2 from X could match, against slot 1 or 3 from Y. Keep the labels of each position when moving on its orbit. In X order, the p-free coefficients are `43,2,3` and `J=832`; in Y order they are `2103,32,1` and `J=454`. Off p the reduced numerator of slot i is

```
                      J a_j a_k R_j R_k,
```

by (8). At X slot 2 it is always divisible by 3. At Y slot 1 it never is: `3|2103`, hence both complementary roots are units there. At Y slot 3 it is always divisible by 701 since `2103=3·701`.

At X slot 2 the numerator can **never** contain 701. Otherwise the prime 701 would divide some `R_j` with `j=1,3`. Then both T and `u_j` vanish modulo 701, so the other two `u_i` are units summing to zero by (8). Their negative ratio must be a square modulo 701. But every pivot multiplies ratios by squares, and at X the relevant negative ratios have squareclasses `−2·43` and `−2·3·p`, both nonsquares modulo 701. This proves the claimed separation for all heights.

**Replay.** From `scripts/`, use §6's complete sorted splitting; the pivot calculation and the 701 exclusion are independent of any word-length cutoff.

```
(ulimit -v 800000; timeout 30 uv run --offline --no-project python -B - <<'PY'
import z113_hsupply_slots as S
from math import gcd,isqrt
from collections import Counter
S.p = p = 57241
S.P = (p-1)//4
for n in (p,701): assert S.factor(n)=={n:1}
sol = list(S.solutions())
counts = Counter()
for x,y,z in sol:
    w = y*z, x*z, x*y
    a = [v//gcd(*w) for v in w]
    a = [v//gcd(v,p) for v in a]
    counts[tuple(s for s in (2,3,43) for v in a if isqrt(s*v)**2==s*v)] += 1
    if any(v%64==0 for v in (x,y,z)): print((x,y,z),a)
print(len(sol),counts,[pow(v,350,701) for v in (-86,-6*p)])
PY
)
```

The final two residues are both 700. Nothing here predicts even this near-price supply at arbitrary primes or that it would always fail when present.

## 13. Chaining through all odd centers with positive d

Allow **any number** of the resplits of §11 interleaved with pivots, on the union of **all** pivot orbits of triples that pass steps 1–2 of §10, are integral at 2 in all three denominator variables, and pass the strict height test `H>p t/4` at the center. This retains the proposed relaxation after each transition but does **not** require a reduced representative at either end of a resplit. In particular every paying orbit is included. This is a restriction on the intermediates, essential in view of the last paragraph of §11.

**Intrinsic description (PROVED, elementary).** This union consists **exactly** of the orbits meeting a positive triple `(x,y,Z/D)` with positive integers `x,y,Z,D`, `(D,2pZ)=1`, `D|gcd(x,y)` and either `p|x,y` or `p∤xy`. These are the odd linked triples of [z82 §6](../z82/CAP_TO_ES.md) with the two integral slots of matching p-divisibility, including `D=1`. One direction is §12. For the other, step 1 of §10 holds: off p, `f=v_ℓ(T/4)` is the maximum of the three denominator-variable valuations by primitivity, and each valuation is at least `−f` by linkage. Thus `f≥0` and each `v_ℓ(u_i)≤2f`, as required. In (8) the two integral slots have roots 1 and the last has root D, since `R_i` is exactly the p-free reduced denominator of `X_i`.

If both x and y are multiples of p then `p∤Z`. Otherwise, writing `Z=pW` gives `0<4W−D≤2W/D` since `x,y≥pD`. For `D≥3` this is impossible by `W≥(D+1)/4`; for `D=1` all three variables would be at least p. Moreover the p-valuations of x,y must agree by cancellation in `4/p−D/Z` if either exceeds 1, and both cannot be at least 2: the residual is at least `4/(p(pD+1))>2/(p²D)` using `4Z−pD≥1`. Thus the shares are already centered with `q=r=1,t=D`, hence `d>0`.

If both are p-units then `p∥Z` by the reciprocal equation. The share numerators are `p a,p c,F D²` and `4acJF D=p(a+c)+F D²`. Therefore

```
     t=(4acJ−D)/p=(a+c)/(F D),      k=4aFJ D−p,       k t=4a²J+D.
```

The first quantity is integral by `p∤F D`. It is also a p-unit. Indeed `k≡3 (4)` is positive and prime to `4aJD`. Thus `1=(−JD/k)=−(JD/p)` in Jacobi symbols: for an odd prime dividing JD use `k≡−p` there and reciprocity, and for `2|J` use `k≡−p (8)`. But `p|t` would imply `D≡−4a²J mod p`, impossible. The third pivot now gives the center `a,c,p F t²`, with `d=D>0`. This proves the description. In particular it does not presume all linked triples have matching p-divisibility.

At 57241 this really **does** more than §12's one switch. At the exit X there, retain the slot `pH/3` and change to the exit of `(a,c,J,F,t,d)=(1,5504,13,367,5,3)` with the same H. Now retain its slot `14313` in the integral triple `(14313,74480952,1564654651649544)`. Both transitions are by direct substitution, not a way of forcing the last completion.

**METHOD-CX (CERTIFIED, exact finite check and elementary unbounded argument).** At the prime `p=101641≡1 (840)`, the orbit given by

```
                (a,c,J,F,t,d)=(16,335,128,1,27,13)
```

is **isolated** in this union: not a single slot or ray of any of its points occurs anywhere on any other orbit in the union. In particular it cannot pay by the enlarged rules. Its exit is `(26624,557440,69733857280/13)` and `H=686080`. The input p itself has many integral solutions.

**Completeness.** By §10 the centers of one orbit lie on a single reflection walk and all have the same a,c,J,F,t up to orientation. For `d>0` the walk contains the point `q=r=1`, determined by these labels. At this point t is odd precisely when the three denominator variables are integral at 2: for even t the last slot `H/t` is not, since `(t,H)=1`. Throughout its orbit the parity of each root in (8) persists and the third slot still has negative valuation for even t, as `a,c,J` are then odd. For odd t all roots are odd. Thus the union is enumerated without repetitions by the §12 identities, with `a≤c`, `(a,c)=(J,t)=1`, `p∤acJFt`, and odd t. Conversely every such positive tuple gives a center by (10), since `a+c=F t d` also ensures `(ac,F t)=1`.

At the exit put `b=a F J d`. We have `b>p/4` by positivity, and

```
      4/p ≤ 2/b + d/(pH),       d/H=(1/a+1/c)/(JF t) ≤ 2.
```

Hence `b≤p`, strictly since b is a p-unit. Enumerate `p/4<b<p` and all factorizations `b=a F J d`, d odd. Compute t from `(4b−p)t=4a²J+d`, then `c=F t d−a` and apply the stated tests. This gives 140 orbits, of which 66 pay by (11).

**Cut.** For the specified orbit, the slot valuations at 2 are `11,7,11` by §11. Across the other 139 orbits they are all at most 5. For rays, index a coefficient by its valuation at 2 and the squarefree kernel of its odd part. Odd roots and the reduced ratio identity of §11 require a match of **two** indices, including multiplicity. For the indicated orbit all three indices are distinct: `(4,1),(0,335),(0,1)`. Of the other orbits, 37 have no index in this list, 102 just one distinct index. This exhausts the possibilities. The cut is independent of every path length and height.

Replay the full check:

```
(ulimit -v 800000; timeout 60 uv run --offline --no-project python -B scripts/z113_hsupply_isolation.py)
```

This does not test intermediate orbits with nonpositive d, with an even debt, or failing the centering or integrality conditions. It is not a no-go for arbitrary linked-carrier algorithms or for a different source. **What is still missing:** a pointwise construction of a center satisfying (11), equivalently a paid Type II label or its Type I counterpart. The unbounded positive auxiliary supply of §8 and even the near-price condition here are not such constructions.
