# SPLIT — how much can the three faces spend together?

## §0

Result: At a prescribed prime, §1 gives paired payments on X and S, and classifies two slots in one triple at the same R; absent the classical `p+1` hit, the shared primes have positive sign, forcing a private negative prime on **each** side of the Y sign test. Under affine Dickson, for every fixed positive integer H there are arbitrarily large primes `p≡1 (840)` with (★) and least nonresidue `>H` simultaneously missing the overlap tests at **all** `R<p`, even allowing one unrestricted piece and extra cost H (§4).

Result: Unconditionally, except for an explicit classical fold, off `O_ε(P^{1−ε/20})` primes per dyad every payment at every `R<p` using a product `m≥P^ε` of two pieces in §1 needs `m/(m,D)>P^{ε/100}` for that product. Here D is the shared inventory **at that R**, `0<ε≤1/10`. No sign or primality hypothesis on the extra factors.

Label: PROVED elementary (§§1–3, including the exit); CONDITIONAL on qualitative Dickson for fixed admissible tuples of affine forms (§4; also Dirichlet, CRT). No priority claim.

Scope: A necessary cost for reusing actual valuations with at most one unrestricted piece, not an obstruction to two unrestricted pieces, to unrelated labels, or to ES. The exceptional set can contain a prescribed prime. No lower bound for payments at every prime.

Review: Internal hostile cross-lab [Claude Opus](../../data/z135/xreview/REVIEW_SPLIT_OPUS.md) `5d62f342f`, ACCEPT-WITH-FIXES (exposition) on `f5a0ead89..a4f02f9de`. Hand-checked §§1–3 including exponents, §4 exclusion and construction's local conditions; stripped-system admissibility in outline only, `R≥p` Y extension spot-checked only. Replayed the 76441 and 1009 examples, gcd formula at primes `1 mod 8` below 1200, splitting and signs on 11 primes 17–257, two-slot tests at primes `1 mod 8` below 3000, fold at 17. No numerical §2 asymptotic test, audit of cited notes or priority check. These fixes not separately reviewed.

Triage: BARRIER-SCOPED (same-label sharing).

STATUS delta: none.

**Gap first.** A solution at the given p would follow e.g. from just one pair (3) below, without lifting a long root or paying for an entire old shift. Nothing forces such a pair. Our quantitative test is a falsifier of an approach to *funding*, not a replacement by an almost-all assertion. We never multiply divisors of different integers as if both were available in one budget.

|Screen|Check|
|---|---|
|F1 odd squares|At an odd square coprime to R every prime of x,y,s below has positive Jacobi sign at R, by the proof of (2), and so does the intact p-letter. No such exit, including (3). No exclusion of scaled solutions.|
|F2 numerator eight|The shifts, and the modulus `4gu` in (3), use division by four; we do not get a common factor two on the resulting slots. No inference at 8/131,8/241.|
|F3 composite zeros|The output classification and character tests use p prime; no implication at 105 or 4545.|
|F4 restricted primes|No assertion of ★, López or a particular single field at 409,2521,3361. The ★ hit in §4 is planted separately.|

## 1. Payment and the exact overlap

Take `p≡1 (8)` prime, `R≡3 (4)`, `0<R<p`. Put

    A=(p−1)/4,  s=(R+1)/4,  x=(p+R)/4=s+A,  y=(pR+1)/4=s+RA.

For the [VEER §6](../z134/VEER.md) faces take the following **positive integer** data. Write `K=abc` in each row; a,b,c are the three pieces after removing the p-letter, not necessarily coprime. A payment means the receiving slot occurs in an integral ES triple.

|row|K|slot|test|shared D|
|---|---|---|---|---|
|X-II|x|x|`R ∣ a+b`|`(x,y)`|
|X-I|x|x|`R ∣ pa+b`|`(x,y)`|
|Y|y|py|`R ∣ a+b`|`(x,y)`|
|S|s|ps|`R ∣ pa+b`|`(x,s)`|

Indeed the reduced remainders after subtracting the indicated reciprocal are `R/N` with `N=px,y,ps` on X,Y,S respectively. Here `(R,N)=1`: `R<p` is coprime to p, and modulo R we have `4x≡p`, `4y≡4s≡1`. Splitting requires and suffices that `uv|N`, `R|u+v`: for necessity reduce the ratio of the two remaining denominators to `u:v` and use `(R,N)=1`; conversely use the denominators `(N/v)(u+v)/R,(N/u)(u+v)/R`. On S the p-letter is compulsory (`u+v≤s+1<R` otherwise). These are the classical tests, cf. [PIVOTS §4](../z129/PIVOTS.md), [LAST §1](../z132/LAST.md).

For **each** `m∈{ab,ac,bc}` measure

    d=(m,D),       q=m/d.                                             (1)

Thus `q=1` allows two complete pieces paid from common valuations and the third free; `q≤H` permits any additional product up to H across those two, with multiplicities. This includes using a divisor of D as an inventory of letters and the remaining cofactor as one indivisible letter (used on either side or omitted). The test counts the actual pieces even if their ratio admits cancellation. It is not a bound on D itself.

Here `(x,s)=(y,s)=(A,s)` and `D|(R²−1)/4, (p²−1)/4` on all rows, by `Rx−y=(R²−1)/4`, `px−y=(p²−1)/4`. In fact `(x,y)` is

    (A,s) · ((p+1)/2,(R−1)/2) · (2 if ν₂(A)=ν₂(s), else 1).

For odd primes use `(x,y)=(x,(R²−1)/4)` and separate `R+1` from `R−1`; at 2 take the minimum of `ν₂(A+s)` and `ν₂(s)+1`.

**Signs.** For `χ=(·/p)` and Jacobi `λ=(·/R)`,

    λ(p)=χ(R),   λ(l)=χ(l) at primes l|xy,   λ(l)=1 at l|s.          (2)

Indeed `λ(l)=(−R/l)` for odd l by reciprocity, and `−R≡p,1/p,1` respectively at the three base integers' odd primes. An even base integer requires `R≡7 (8)`. An odd shared prime divides `p−1` or `p+1`. Unless `p+1` has a prime `3 mod 4`, **every** prime of every D has positive χ. That exception already pays: for `r≡3 (4)` prime dividing `p+1`, S at r uses `a=b=1`.

In Y the factors of `ab` have sign product −1 and so do the factors of c (`4y≡1 mod R`). Thus outside the classical exception both contain a private negative prime, not necessarily distinct across the two pieces. In X-II `χ(ab)=−1`; in X-I `χ(c)=−1` since `4x≡p` and `λ(pab)=−1`. In S `χ(R)=−1`. These statements use the signs only as vetoes, not as evidence for a particular residue class.

**Paired exit.** If `g,u` are positive and

    4gu | p−1,     R k=p+4gu²,     R≡−1 mod 4gu,                    (3)

then `k≡−1 mod 4gu` too. Both R and k are below p: the larger is at most `(p+4gu²)/(4gu−1)<p` since `p>4gu`. Put `v=(p+R)/(4gu)`, `t=(k+1)/(4gu)`. Then `u+v=Rt` and the X-II triple is

    guv,   p gut,   p gvt.

It pays S at k; exchange k and R to pay **both faces at each label** (one triple if the labels agree). In fact (3) is exactly the X-II test with `a=u,c=g, ac|(A,s)`: multiply `R|u+v` by `4gu`. Equivalently it is the S test with `b=u,c=g, bc|(A,s)` since `4gu a=R+1` there. For example `p=1009, g=1,u=3, R=11, k=95` gives both triples. This interchange only treats the `p−1` part of the overlap; and taking that whole common part is not required.

**Two slots in the same triple.** Without prescribing a split, take two of the three slots at the same R. The last column is necessary and sufficient for an integral third denominator.

|pair|remaining sum with the indicated H|test|
|---|---|---|
|x, ps|`H/(pxs)`, `H=(R²−p)/4`|`H>0`, `H ∣ s²`|
|x, py|`H/(xy)`, `H=(R²−1)/4`|`H ∣ x²`|
|ps, py|`H/(psy)`, `H=(pR²−1)/4`|`H ∣ s²`, impossible by size|

Indeed `H=Rs−x`, `pH=Ry−x`, `H=Ry−s` respectively, and H is prime to R (and to p where p remains in the denominator). In the second row necessarily x is even, so `R≡7 (8)` and a prime `3 mod 4` dividing `(R−1)/2` divides x and hence `p+1`.

The first row is precisely the fixed point `k=R` in (3): write `H=gu²` with g squarefree, so `gu|s` and `p≡1 mod 4gu`; conversely in (3) at that fixed point `gu²|s²` even without squarefreeness. It gives e.g. `p=76441, R=279, H=350`, with denominators `19180,5350870,293227676`. The three classical factor tests at `p+1,p+4,4p+1` miss: these are `2·37·1033,5·15289,5·61153` with primes as displayed (trial division through 277 suffices, including primality of p). But `4H≤(R+1)²/4` forces `R≪√p`. For each such R only divisor-many H occur, so this exit alone covers at most `P^{1/2+o(1)}` primes through P.

## 2. A cost of reusing large valuations

**Theorem.** Fix `0<ε≤1/10`, put `Q=P^{ε/100}`. Outside `O_ε(P^{1−ε/20})` primes `P<p≤2P` as in §1, simultaneously in every row, R, factorization and choice (1),

    m≥P^ε   ⇒    q>Q,

except possibly when the row is X-II or Y and one of a,b is `R−1` times the other. In that case `R≡7 (8)` (the base is even), `(R−1)/2 | p+1`, a classical payment. The fold really occurs with full funding: if `(p+1)/2=r l` with `r,l≡3 (4)`, take `R=2r+1<p`. X-II has `a=2r,b=1,c=(l+1)/4`, and `ab|D` since `2r|x` and `2r|(R²−1)/4`.

**Counting conventions.** Count possibilities, not solutions with bounded multiplicity: an upper bound suffices. Use dyadic scales `M,A₁,B,C,E,F` for `m,a,b,c,e,R` respectively (A still denotes `(p−1)/4`). All variables are polynomial in P, and divisor choices, dyads, harmonic sums and square roots of 1 in unit groups cost `P^{o(1)}`. Write `≲` to absorb this factor. Assume `m≥P^ε`, `q≤Q`, so `P^ε/2≤M≪PQ` (even on Y, `D≤x`),

    R²≡1 mod 4d,    R≥2√d,    d=m/q.                                 (4)

In X and Y, given m,R, the remaining piece is unnecessary to count p: `4m|p+R` or `4m|pR+1` fixes a single class, costing `O(1+P/M)`.

One elementary spacing rule: positive integers z,w solving `z²−Lw²=4h²`, `L,h≥1` fixed integers of polynomial size, have `O(h log P)` possibilities in polynomial ranges. The increasing numbers `(z+w√L)/(2h)` have norm one in the sense of multiplying by the minus expression. A ratio `v>1` has `v+1/v∈(1/(2h²))ℤ`, hence `v≥1+1/(2h)`. This argument also covers square L.

### 2.1 X-II and Y with `m=ab`

Order `a≥b`. Write `t=(a+b)/R`, `g=a/(a,d)≤q`. From (4),

    a/g | t²−b²,       t≪√(Q A₁/B).

The zero dividend gives the exception. Otherwise choose b,t,g and then a by divisors. R follows. The cost including p is

    ≲ Q^{3/2}√M (1+P/M).

### 2.2 X-I and Y with `m=ac` (also `bc` in Y by exchange)

Both tests give

    e R=4a²c+1=4ma+1,          e≡3 (4).

For X-I multiply by the unit b as in `pa+b≡b(4ca²+1)`; in Y `a+b≡0` and `4abc≡1`. Now `e≡R mod d` by (4), so `e²≡1 mod d`, `e≥√d`. Put `j=(e−R)/d`. Then

    |j|≪Q^{3/2}√M/c,        q²(e+R)²−(j²c²+16cq²)a²=4q².

For nonzero j sum the first bound over c and apply the spacing rule with `h=q` for each c,j,q; a and `e+R` determine both e,R using their difference. For zero j and `c≤√M` use the same rule. For zero j and `c>√M`, `R=e≪M^{3/4}` and `4ma=R²−1` gives only divisor choices. The total including p is

    ≲ (Q^{7/2}√M+M^{3/4})(1+P/M).

### 2.3 X-II with `m=ac` (or `bc` by exchange)

Set `t=(a+b)/R`, so `p=4mb−R`, and

    R(4mt−1)=p+4ma,    R≪P/m+a.

For `M≤P^.9`, fix m and `a|m`, and choose `d|m` as in (4). In each of the root classes for R modulo d there are `O(1+(P/m+a)/d)` possibilities. Each R permits `O(1+P/(mR))` choices of t. Summing reciprocals from `R≥2√d` in a class costs `≲1/√d`. Summing over m gives

    ≲ Q(M+P/M)+P√(Q/M).

For `M>P^.9`, `b≪P^.1`, `a≥R−b≫√(M/Q)`. With `g=a/(a,d)≤q` we have `a/g|t²−b²`. Equality `t=b` is the exception. Otherwise `j=g(t²−b²)/a` is positive since `b²<a/g`; `j≪Q²` by `R²≥4m/q` and `a>b`. Now `t|b(j−gb)` by `t|a+b`. A nonzero dividend would give

    P^.225/Q^.75 ≪ √(a/g) ≤ t ≪ P^.2 Q²,

impossible. Thus `j=gb`, whence `t²=b(a+b)=bRt`, `a=b(R²−1)`. Then `q≥4bc` by `d≤(R²−1)/4`, and `R≪√P` since `x=b²c(R²−1)`. Choosing b,c,R costs `≪ Q²√P`.

### 2.4 X-I with `m=bc`

Again `eR=4a²c+1`. Here `A₁BC≍P`. If `B≥P^{ε/4}`, choose a,c then R by divisors. Since `b/(b,d)≤q` and `(b,d)|R²−1`, b costs `≲Q` choices. The count is `≲P Q/B`.

Otherwise `C≫P^{3ε/4}`. For fixed c choose `c₀=(c,d)≥c/Q` among its divisors. Since `eR≡1 mod c₀`, both e and R square to 1 there. For `W=min(e,R)` we have `√c₀≤W≪A₁√C`, using `e,R≥3`. On a dyad `W≍W₀` the number of W is `≲1+W₀/c₀`. For each W the congruence `4a²c≡−1 mod W` costs `≲1+A₁/W₀` choices of a by odd-prime-power lifting at the units. Then R has at most two choices. With b,c included, multiplying out gives

    ≲ BC(1+A₁ Q/√C).

This suffices if `A₁≥P^{ε/10}`. Otherwise `|e−R|≪A₁²√(CQ)=o(c₀)` by the lower bound on W, so `e=R`. Choose a,b and `R≪A₁√C`, giving c; the cost is `≲A₁²B√C`.

### 2.5 X-I with `m=ab`

Here `eR=4a²c+1`, `A₁ B C≍P`. First take `M≤P^.9`. Fix a,b and `d|m`, and a root class `R≡r mod d`. Write `a₀=(a,d)≥a/Q`. Then `e≡R mod a₀`. Count the pairs e,R satisfying also `eR≡1 mod a²` in either order. The cost is at most a constant times the smaller of

    (1+EQ/a) (1+FQ(a,b)/(a² b)),       (1+FQ/(ab)) (1+E/a²).

Indeed after fixing e the combined modulus for R is `lcm(a²,d)≥a²b/(Q(a,b))`. No primitivity assumption is needed. Each pair fixes c,p. We have `EF≪P A₁/B` and `F≫√(M/Q)`. Summed over a,b, the constant and product terms cost `≲M+P Q²/M`, since `∑_{a≍A₁,b≍B}(a,b)≲A₁ B` by summing common divisors.

For the linear terms, if `A₁<M^{1/4}`, use the second bound: `F≪EF≪P A₁/B≍P A₁²/M≤P/√M` since `ab=m` and `E≥1`, and `A₁ B E/A₁²≪P/F`. Otherwise keep the terms with `FQ(a,b)/(a²b)` and `E/a²` and take the smaller of `EQ/a,FQ/(ab)` on the rest. The sum then costs

    ≲ P Q/A₁ + P√(Q/M) + Q√(P A₁),

using the geometric mean in the last term.

For `M>P^.9` put `g=a/a₀≤Q`. Both e,R are `≥√a₀` by (4) and `e≡R mod a₀`, so `j=(e−R)/a₀` is integral with `|j|≪c√a Q^{3/2}`. Now

    g²(e+R)²−(j²+16cg²)a²=4g².

Choose `c≪P^.1`, `g≤Q`, `|j|≪P^.6 Q^{3/2}` and apply the spacing rule at `h=g`. This fixes a,e,R, but **not b**. Since `b/(b,d)≤Q`, `(b,d)|R²−1`, b costs `≲Q`. The count is `≲P^.7 Q^{9/2}`.

## 3. The static face

Here `D=(A,s)`; in particular `p≡1 mod 4d`. Write `Rt=pa+b`. The following counts are independent of §2 except for its conventions.

* `m=ac`: `pa=4mbt−t−b`. Set `u=min(b,t)`, `v=max(b,t)`. Then `uv≪P/c` and `u+v+a=4d j` with j positive. Indeed `4mbt−(p−1)a=4dj`, so `j=qbt−a(p−1)/(4d)` and `a | q u v−j`. Also `a|t+b` from `pa=4mbt−t−b` and `a|m`, so `v≡−u mod a` gives `a | q u²+j`. To bound j when `a` dominates, note that `q=ac/d`: if `a>2v`, then `a<4dj<2a` implies `4cj−q` is a positive integer and `u+v=(d/c)(4cj−q)≥d/c`, with `c≤q` since `4dj<2a` forces `a>2d`. Thus always `j≪Q²v/d`. For fixed c,u,q, `j≪Q³P/(M c u)` and then a has only divisor choices; v,p follow up to order. The total is `≲Q⁴P/M`.
* `m=ab`: `pa=4mct−t−b`. Again `a+b+t=4dj` with `4mct−(p−1)a=4dj`, so `j=qct−a(p−1)/(4d)` and `a|qct−j`. As `a|m`, the equation for pa gives `a|t+b`, hence `a|qcb+j`. Here `t≪P/(bc)` and `t≫d/Q`: if both a,b exceed q then `a+b≤2d`; otherwise for the smaller `w≤q` we have `t=(4wj−q)d/w−w≥d/q−q`, since the integer coefficient is positive and `d≫P^ε/Q`. Hence `j≪Q²t/d` by `a+b≤m+1`. Fix b,c,q and `j≪Q³P/(M b c)` and then a by divisors, again costing `≲Q⁴P/M`.
* `m=bc`: `R=4ma−1`, `Rk=p+4mb`, `k≡−1 mod 4d`. For `M≤P^.9` fix m, `b|m`, `d|m`. From `k≥3d`, `a≪P/(md)+b/d`. Each a costs at most `O(1+P/(mad))` choices of k and p follows. This costs `≲Q(P/M+M)`. For `M>P^.9` we have `a≪Q`, `k=4dj−1`, `j≪Q`. Then

      0 < 4daj−b = a+(p+4dj−1)/(4m) ≪ Q+P^.1.

  Thus `b≥2d` and `c≤q`, whereas `4daj−b=(d/c)(4acj−q)≥d/q`, a contradiction.

All counts above are `O_ε(P^{1−ε/20})` with room for the `P^{o(1)}` factors. This proves the theorem.

## 4. All labels, even when the shared pieces are small

**Theorem (conditional on affine Dickson).** For every fixed positive integer H there are arbitrarily large primes `p≡1 (840)` with ★ and least nonresidue greater than H such that, for **every** `R<p` and **every** payment in the table,

    D ≤ 420,         q>H for each of the three choices (1).            (5)

In particular after removing the shared inventory, not even one unrestricted cofactor plus any fixed bounded extra budget suffices, even at an adaptively chosen R. This is a different quantifier from a fixed prefix of labels as in [CONTRARY §§6–7](../z133/CONTRARY.md), [BYPASS §1](../z133/BYPASS.md). It controls the **joint cost** of each pair, not the size of the least private prime, or the number of distinct private primes. Y's `q>H` still holds if extending just that test to `R≥p` with `(x,y)` as its formal shared part. No such extension of the D bound is asserted.

**Construction.** Set `L=840`, `J=LH`. Use these conditions:

1. `p−1=L l`, `p+1=2 l′` for distinct large primes l,l′; `l′≡1 (4)`.
2. All primes through `4J²` have positive χ; all prime factors of all the following integers have positive χ:

       αp+β     (1≤α,β≤4J²),          h p−L    (1≤h≤L).

Here is the simultaneous supply, with the stripped-forms argument of [WILD §8](../z126/WILD.md) specialized to square digits. Include the forms `p−1,p+1,p` as well. Choose B larger than `4J²` and the number of forms. At each prime `w≤B` prescribe p near a w-adic unit square, avoiding the finitely many exact roots of the forms. At 2 require `ν₂(p−1)=3`, at 3,5,7 require `ν_w(p−1)=1`. These choices are possible by the unit square criteria; at the remaining primes through B choose the square different from `±1 mod w` (at least five square units). Fix enough digits to freeze all valuations, strip the factors through B in each form, and take sufficiently high powers in the fixed modulus that every stripped form is integral and a unit at each of these primes. In particular the `p−1,p+1` strips are exactly L and 2. Reciprocity gives positive χ through B for primes p in the progression.

Plant a separate ★ by taking `T>B`, a prime `f≡−1 mod 4T` larger than B and the absolute values of all forms at `−T`, and imposing `p≡−T mod f`. No form vanishes there. The stripped affine forms on the resulting progression, retaining only one of proportional forms, are admissible: units on the fixed support, and at each other prime fewer forms than residues with nonzero slopes. Proportional forms strip to identical forms since the coefficients before stripping are bounded by B. Dickson gives infinitely many simultaneous primes. For every listed non-p form its value modulo p is a fixed nonzero constant of absolute value at most B; hence its χ is positive, as is that of its one remaining prime. Finally `C=(f+1)/(4T)`, `V=(p+T)/f` give `4TCV−T−V=p`. This proves supply. It uses no information about the paid label in (5).

**Exclusion.** By (2) all primes of D have positive χ. A payment with `l|D` has `R=h l−1` with `1≤h≤L`, since `l|p−1` and `l|x`. Then

    4x=(L+h)l,     4s=h l,      4y=l(hp−L),      L R≡−L−h mod p.

Every prime of x,y,s has positive χ, as does R, excluding all payments. Also `l′|D` would force `2l′|R−1`, impossible. Thus at every paying R, `D|(p²−1)/4` gives `D|L/2`.

If `q≤H`, every prime of m has positive χ and `m≤J`. The sign conclusions of §1 already exclude Y for any pair (using only the positive signs on D and primes through H, which still hold for Y at `R≥p`), X-II at `m=ab`, and X-I at `m=ac,bc`. In the remaining cases `χ(R)=−1`: this holds on S, on X-I when `χ(ab)=1`, and on X-II when `χ(c)=1`. But R divides a listed positive-sign-only form:

|case|multiple of R|
|---|---|
|X-I or S, `m=ab`|`pa+b`|
|X-II, `m=ac` (exchange a,b for `bc`)|`p+4ma`|
|S, `m=ac`|`4map+1`|
|S, `m=bc`|`p+4mb`|

These follow by multiplying the row test by `4m` where needed. This contradiction proves (5). In particular the planted (★) triple `TVC, pVC, pTC` pays X-II at `R=T+V<p` with `(a,b,c)=(T,V,C)`. For sufficiently large p every pair product is at least `T>B>420H`, consistent with (5).

**Remaining question (Assessment).** The forced negative prime in §1 on Y is private on that label even if there are many roots of the chosen square congruence. A positive argument needs a residue match involving genuinely separate pieces on examples like (5), not merely enrichment of the shared valuations. None of the counts over p implies a miss or a hit at a specified prime. In particular neither the classical fold nor the exchanged pair (3) establishes supply at primes surviving their hypotheses.
