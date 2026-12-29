# LAST — leaving the last two: reuse of a divisor of p+16

## §0

Result: At large primes with no `7 mod 8` divisor of `p+16`, off a power-small exceptional set, **all** ES labels have small common divisor with `p+16`: `≤X^ε` at direct and static labels, `≤X^(.70+ε)` at inverse labels (§§1–3). An inverse label retaining a large divisor with only a tiny new cofactor must be near the square-root scale (§4).

Label: PROVED relative to the divisor bound and elementary quadratic-order norm counts specified in §3. No effective onset or priority claim.

Scope: `X<p≤2X`; fixed ε. A necessary restriction on off-level changes, not payment at arbitrary p. No lower bound on solution counts, no advance of the ES exceptional-set estimate and no conclusion at the global debt minimum itself.

Review: none.

Triage: BARRIER-SCOPED (off-level recycling).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No `3 mod 4` prime factor of an odd square plus 16, since such a prime cannot divide 4. The launch in §1 fails.|
|F2 numerator eight|The payment uses `8|r+1` to accommodate the **two** in a numerator-four root, not to obtain the extra factor for eight. No prediction at 131,241.|
|F3 composites|p prime in the denominator dictionary; no positive claim for 4545.|
|F4 restricted|All solutions, no universal claim on ★, López or `II₁` at 409,2521,3361.|

The algebra keeps p fixed, also near squares. The upper counts then **vary** p: they exclude a universal strategy only when combined with a sufficiently large supply of inputs with the specified launch. As in [UNLOCK](../z131/UNLOCK.md), an ES solution elsewhere need not reflect any factor of this launch. No divisor class is inferred just from the quadratic character.

## 1. Statement

Take p in the six Mordell classes. At a divisor `r≡3 mod 4` of `p+16`, set `x=(p+r)/4`. Both r and its complement are direct (`<p`), and the lift at direct r of Type II with coefficient 1 and root 2 has debt `2/(2,x)` ([CHARGE](../z129/CHARGE.md) §1). A `7 mod 8` divisor thus pays ES. More explicitly write `x=2b`; then `r|b+2` by `r|p+16` and `4x≡p`, so `c=(b+2)/r` gives denominators `x,2pc,bpc`.

Assume henceforth

    p+16 has no divisor 7 modulo 8.                                   (1)

When a `3 mod 4` launch exists, all such launches then have debt two. We test **changing both old denominators**, retaining just a common divisor with the product of the two launch labels. As in [JOIN](../z131/JOIN.md) §3, a positive odd `r≡3 mod 4` is called paid on one of the following faces if the indicated integer occurs in **some** ES solution (any order):

    direct   (p+r)/4, r<p;   static   p(r+1)/4, p∤r;   inverse   p(pr+1)/4.

For static and inverse there is no size restriction on r. We separate out `p|r` on the static face since it is the **inverse** face with label `r/p` and the same common divisor. For each fixed `0<ε<.01`, except at `O_ε(X^{1−δ})` primes satisfying (1) in `X<p≤2X` with some `δ=δ(ε)>0`, every paid r satisfies

    (r,p+16) ≤ X^ε                 direct or static,
    (r,p+16) ≤ X^(.70+ε)           inverse.                          (2)

Counts below allow `X^{o(1)}` losses for divisors, dyad partitions, logarithms and square roots of units modulo odd integers of polynomial size (at most two roots per prime power). The primes eliminated in these bounds need not be insoluble; in fact a paid label expressly requires solubility.

## 2. Direct and static changes

Write `g=(r,p+16)`, suppose `g>X^ε`. At a direct payment, `x=G a b` with either `r|a+b` or `r|b+p a`, by [SCARCITY](../z128/SCARCITY.md) §1. In either case `p=4Gab−r` and `Gab≡−4 mod g`. In the first case

    g|G a²−4,      g|G b²−4,       a+b≡0 mod g;

in the second

    g|4G a²+1,     g|G b²+64,      b−16a≡0 mod g.

In the first case `G a²=4` would give `p+16=r(4G a j−1)` with `j=(a+b)/r` and `2|G a`; this contradicts (1). Likewise for b. In the second case `b=16a` gives `p+16=16(4G a²+1)−r`, and `r|4G a²+1` by the original congruence, again contradicting (1). Therefore at least one of a,b exceeds `X^{ε/2}`. Fix G and the other variable, choose g by the nonzero divisibility above, then the large variable in its class. Finally r has only divisor-many choices since it divides `a+b` or `4G a²+1`. Summing the progression counts on dyads of product `≪X` gives `O(X^{1−ε/2+o(1)})`.

At a static payment write

    r=4Ga c−1,   rb=pc+a,   k=4Gab−p,   kc=a+b.

Indeed splitting `r/[p(r+1)/4]` gives `ac|(r+1)/4, r|pc+a` as in [SMALL](../z131/SMALL.md) §1. The identities imply `0<k≤a+b≤ab+1`, so `Gab≪X` (since `4Gab=p+k`). We have

    g|a−16c,       g|G a²−4,       g|64G c²−1.

Here `a=16c` forces `r|p+16` since `(r,c)=1` and then `r≡7 mod 8`. Also `G a²=4` gives `rk=p+16` with `2|Ga`, impossible.

* For `a≤b`, the dyadic product `G a c k≪X`. Either a or c exceeds `X^{ε/2}`. The other and G fix divisor-many g, then take the large variable in its class and k arbitrarily. This costs `O(X^{1−ε/2+o(1)})`.
* For `a>b` use `G b c k≪X` and `g|(k−16)c−b`, nonzero. Thus at least one of `k,c,b` exceeds `X^{ε/3}`. When b or k does, fix the other three variables, with `g|64G c²−1` and `(c,g)=1`, and count in a single class. For large c fix `G,b,k`; then `g|(k−16)²−64G b²`, nonzero by oddness of k. Use `64G c²≡1 mod g` for c. This costs `O(X^{1−ε/3+o(1)})`.

The parameters recover p in each case. This proves the first line of (2).

## 3. Inverse changes

If `p(pr+1)/4` occurs, the remaining two reciprocals sum to `4r/(pr+1)=r/Y`, where `Y=(pr+1)/4` and `(Y,r)=1`. Thus `4Gab=pr+1, a+b=tr` for some positive integers `G,a,b,t` by the two-divisor criterion. Conversely these equations suffice. Order `a≤b`; write

    k=(4G a²+1)/r=4Gat−p,    g=(r,p+16),     r=g l,    p+16=g s.

Then `1≤k≤p+2/r` by `a≤b`, `k≡3 mod 4`, `Gat≍X`, `kr=4G a²+1`, and `a` is a unit modulo `kr`. Put

    e=((k−16)a+t)/g=k l t−s a.                                     (3)

Here `e≠0`: otherwise `p+16=(16−k)(4G a²+1)=(16−k)kr`, and `(16−k)k≡7 mod 8`. More generally

    z²−16z+s/l=0      has no rational root.                         (4)

Indeed the roots would be in `(0,16)`; writing one as `u/v` in lowest terms gives `s v²=l u(16v−u)`. As the product is prime to v, it divides s, so u is odd and this is a `7 mod 8` divisor of `p+16`.

We count on dyads `a≍A, r≍R, g≍D, t≍T`. All parameters have polynomial size. The following three bounds hold, with `X^{o(1)}` losses:

    X/D + X/T,       X/D + X²/R,       X/D + R A T.                  (5)

For the first fix `G,a`; then `r|4G a²+1`, k is fixed, and each `g|r` fixes t modulo g from `4Gat≡k−16`. For the second fix `G,t,k`; then `g|(k−16)²+4G t²` by `g|4G a²+1` and the preceding congruence. Count a by `4G a²≡−1 mod kg`, valid even when `(k,g)>1` since `kg|kr`. Here `k≪XA/(RT)`; for the main term sum `A/(kD)` over k and the `O(X/A)` pairs `G,t`. Finally for the third fix `r,a,t`; for each `g|r`, `b=tr−a` and

    4Gab≡1−16r mod rg

fix G modulo `rg` (both a and b are units). This proves (5).

We give two inverse counts at small t. Fix `s,l,t,G`, put `J=G t² l−s`. Then

    G(a−b)²=J l g²+16 l g−1.                                        (6)

At `D>X^.1`, J cannot be negative. For `J>0`,

    [l(Jg+8)]²−lGJ(a−b)²=l(64l+J).

There are `X^{o(1)}` choices per fixed tuple. For a square coefficient factor the nonzero right side over the integers. Otherwise use the real quadratic maximal order: the element with these two coordinates has polynomially bounded nonzero norm and both embeddings polynomially bounded, so there are at most divisor-many ideals (at most two prime ideals per rational prime), and `O(log X)` generators per ideal in range by the absolute golden-ratio lower bound for a real quadratic unit above one. The pair determines g and p. For `J=0`, s fixes `G,t,l` up to divisor-many options and `|a−b|≪√R` determines g. Thus (6) costs at most

    X^{o(1)} [ X² R/(D² A) + (X/D) √R ].                            (7)

The second count shortens (3) once more. Put

    f=(e²−16lt e+s l t²)/a.

This is an integer: `e≡klt mod a`, `ge≡t mod a`, `gs≡16−k mod a`, so `st+(k−16)e≡0 mod a`. Moreover

    f=4Glt² e−s(2e+sa)+16slt,       e | f²−16slt f+s³lt².

The equality follows by substituting (3) and `gs+k−16=4Gat`; for divisibility multiply `f+s²a−16slt≡0 mod e` by f. Both f and the last dividend are nonzero by (4), applied to `e/(lt)` and `f/(slt)` respectively. Thus fixed `s,l,t,f` allow only divisor-many e, then recover a, k, g and p by (3). Since

    |e| ≪ X A²/(R T D) + (A+T)/D,
    |f| ≪ (|e|²+(R/D)T |e|+(X R/D²)T²)/A,

the cost, when `T≤X^η, R≤X^(1+η)`, is

    ≪ X^{6η+o(1)} [ X³ A³/(R D⁴) + X² R²/(A D⁴) ].                  (8)

Indeed `|e|≪ X^(1+2η) A²/(RD)` since `A≥1`; use `2uv≤u²+v²` on the mixed term, then sum over `≪X R T/D²` triples.

**Conclusion.** Let `η=ε/100` and `D≥X^(.70+ε)/2`. By (5) discard `T>X^η` or `R>X^(1+η)` with power savings. If `A> X^(1+η) R/D²`, (7) saves a power. Otherwise (8)'s first term is at most `X^{6+9η+o(1)} R²/D¹⁰`, hence `≤X^{1−10ε+11η+o(1)}`. For the second term use the following additional elementary bound: fix `a,k,t`, take `g|(k−16)a+t`, and determine G modulo `kg` by `kg|4Ga²+1`. This costs

    X^{o(1)} (X/D + X A²/R)

by `k≪XA/(RT)` and the harmonic sum over k. Thus one may assume `A≥√R X^(−η)`. The second term of (8) is now at most `X^{2+7η+o(1)} R^(3/2)/D⁴ ≤ X^{.70+9η+o(1)}`. This proves (2). ∎

## 4. A very small new cofactor

Let `0<θ<.01`. Except at `O_θ(X^{1−δ′})` primes satisfying (1), any paid inverse label with `g>X^θ` and `l=r/g≤X^θ` has

    X^(.5−4θ) ≤ r ≤ X^(.5+4θ).                                      (9)

Indeed discard `T>X^θ` and `R>X^(1+θ)` by (5); below the interval use `a≤tr` and the third bound of (5). Above the interval, (7)'s degenerate term saves a power since `D≫R/X^θ`. For `A>X^(1+θ)R/D²` use (7). Otherwise fix `s,l,t,a`; then

    b | s a²−16lta+l t²

by multiplying `pr+1=slg²−16gl+1` by `lt²` and using `glt≡a mod b`. The dividend is nonzero by (4) at `z=t/a`. Each b fixes r. This costs `≪ X^{o(1)} X R T A/D² ≪ X^{2+6θ+o(1)}/R²`, saving a power. ∎

In particular at *large exact divisors* of `p+16` the third (inverse) face left untreated by UNLOCK is already confined to a narrow strip. This does not decide the small exact divisors or exclude new factors in the strip. Nothing here guarantees any payment at a prescribed prime.
