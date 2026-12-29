# SIGNED — which owner can use a short carry?

## §0

Result: For Type II the least lift gives **negative** carries only; among all compatible markers of one triple the smallest absolute carry is explicit. Below `√p/2` the source label is forced, and the price is exactly a multiple of `4L²c³f`, at least four times the least nonresidue. At a square-discriminant source the complementary owner can pay I or II even when the original I test fails.

Label: PROVED (elementary and quadratic reciprocity, §§1–3; the direct-packet interpretation uses [MINWIND §§6–7](../z115/MINWIND.md)).

Scope: Ordinary primes `p≡1 (4)`, `p≥29`. The marker convention is the cofactor placement of [WILD4 §§7–8](../z126/WILD4.md), allowing composite markers and both orders; not an arbitrary factor of a denominator. The Type II carry minimum **on a given triple** is not a construction at a prescribed prime. No assertion of ES or eventual ES, or priority claim.

Review: none

Triage: NULL

STATUS delta: none

| Screen | Here |
|---|---|
| F1 odd squares | Type II requires `χ(Lf)=−1`; the direct packet has `χ(CD)=−1` as well. These unit Jacobi signs do not exist at a square. |
| F2 numerator eight | The two products have coefficient four, not eight. No evenness of the resulting ET multiplier is required. Neither `8/131` nor `8/241` follows. |
| F3 composite zeros | p is one prime, including in the all-solutions split and the discriminant argument; no Type II assertion for 4545. |
| F4 restricted | No ★, fixed gcd or symmetric minimum is assumed. The control at 3361 uses a full Type II solution, not `II₁`. |

**Other screens.** No inference from mere generation of a residue group, equality of local signs, a signed denominator or an unbased turn. The actual residue classes and valuations in §1 are still required, including near squares. No estimate for a distribution of p is used to get a solution at one p. A lift sign refers to the additive carry, **not** to the sign of a denominator.

## 1. Two discriminants, one slot

Fix p as above and write `χ=(·/p)`. For `p/4<n<p` put `f=4n−p`. Take positive integers

    T U = n²,       T=L c²,   U=L a²,   n=L a c.

Use a common squarefree L (the kernel of T) unless stated otherwise. The two payments **at this split** are

    I:   f | 4U+1,             II:   f | 4U+p.                       (1)

The second is unchanged by `U ↔ T`. Indeed `(f,4n)=1`, `4n≡p mod f`. In I use denominators `n,(pn+T)/f,(pn+p²U)/f`; in II use `n,p(n+T)/f,p(n+U)/f`. These are positive integral solutions by substitution. The test on all splits is exhaustive at n: in `(fy−pn)(fz−pn)=(pn)²` either both p's are on one factor or one on each. Every solution has such an n by taking a least denominator. This is the usual test, cf. [UNROLL §1](../z126/UNROLL.md) and [MIX §1](../z126/MIX.md).

Let `d=1` for I and `d=p` for II. Write

    b=(pa+c)/f   (I),      b=(a+c)/f   (II).

These are integers on payment by (1). The corresponding second denominator is `d L c b`. At a **marker** `q|b`, take `k=[−p]_{4q}` least positive. The signed carry V satisfies

    4qV=k(f−k)−4dT,       f²−16dT=(2k−f)²+16qV.                     (2)

Indeed `q | pn+dT`, so the quadratic `z²−fz+4dT` vanishes modulo `4q` at `z=−p` and hence k. This recovers WILD4's U for I. We include all `q≥1`, not just `q>k`. Neither local splitting of the polynomial nor integrality of V substitutes for (1).

## 2. A least-carry theorem on the Type II side

**Theorem.** On a Type II triple all carries (2) are strictly negative. Over both orders, all representations by `L,a,c` of this split and all markers, `|V|` is smallest for the squarefree L, `c<a`, `q=b`. On **any** order and at **any** of its markers,

    |V| ≤ √p/2   ⇒   k=f+4T<q,      |V|=4 L² c³ f · (b/q).          (3)

Here L need not be squarefree in (3). In particular `|V|≥4ℓ` in (3), for ℓ the least quadratic nonresidue. Conversely the exact minimum over all Type II solutions in this short range can be obtained before choosing the marker: list squarefree L, `1≤c`, `f≡3 (4)` positive with

    P=4L²c³ f ≤ √p/2,       p≡−f−4L c² mod 4L c f.                 (4)

Every entry pays II with carry `−P`. If the list is nonempty the unrestricted Type II minimum is its least P; otherwise that minimum exceeds the cutoff (infinity allowed).

**Proof.** From `f≤a+c≤n+1` we get `f≤(p+4)/3`, `a+c≤(p+4)/3`, `b≤(p+4)/(3f)`. In particular `a=c` is impossible: `f|2a` but `(f,2a)=1`. As `k<4q`,

    (pT/q)−f < −V ≤ pT/q + 4T,     −V > (3p/(p+4)−1)Tf.          (5)

For the upper bound use `k≤f+4T` since `p+f+4T=4L c f b`. For the last bound use `q≤b`, `T≥1`. This gives the sign. Any nonsquarefree L is obtained from the squarefree representation by shrinking both a,c by an integer factor and shrinking b by the same factor. Thus it can add no markers. For `q` a proper divisor of b the lower bound in (5) exceeds the upper bound at b: `pT/b>f+4T` since `3p/(p+4)>1+4/3` and `f≥3`. Finally at `c<a` one has `p/b=4Lacf/(a+c)−f/b≥(2Lc−1)f`. Thus

    p L(a²−c²)/b ≥ (2Lc−1)f L(2c+1) > f+4Lc²,

where the strict inequality already holds at `L=c=1, f=3`. This proves the claimed order by (5).

In the short range (5) gives `Tf < (2/3)|V|`, so `f+4T ≤ (7/3)Tf < 2|V|`. Also `q>pT/(|V|+f)>p/(2|V|)≥√p`. Hence the known representative `f+4T` is k itself. Substitution in (2) gives (3). For the nonresidue use `χ(Lf)=χ(ac)=−1`: indeed `χ(l)=(l/f)` for each prime l of `ac` by `p≡−f mod 4l` and reciprocity, including 2 by its supplement; now `a≡−c mod f`.

Conversely set `b=(p+f+4Lc²)/(4Lcf)` in (4), `a=f b−c`. Then `b>p/(4L c f)≥√p/2`, and in fact `b>p L c²/P≥2√p`. Thus `a>c`, `n=(p+f)/4<p`, and `k=f+4T<b` by the size of P. This realizes (3) at q=b. The minimum assertion follows from (3) on the minimizing order. ∎

**Why this order matters.** Even outside the short range one may take the *nonleast* lift `f+4T` at `q=b`, giving price `4L²c³ f`. The true minimum at the least lift is comparable to this: for `c<a` one has `(2Lc−1)f≤p/b<4Lcf`, so (5) gives `L²c³ f/2 < |V| < 6 L²c³ f` at b (for `Lc=1` use the second lower bound). Within (3) the two prices are exactly equal at b. No arbitrary divisor of `Lcb` has been substituted for the cofactor marker.

The threshold shortens the search at a specified p; it does not force the list to be nonempty. For instance at 3361 use the II triple at `n=841`, `f=3`, `L=29, a=29, c=1`, `b=10`. It gives `k=39` at q=10 and `V=−9782` by (2), outside (3). The short list is empty since `4ℓ>√3361/2`.

## 3. Fresh owners on a square-discriminant launch

If `f²−16dT` is a square the roots of the quadratic in §1 are positive integers `A≡3 (4), B≡0 (4)` with `A+B=f, AB=4dT`. For II one root would be a multiple of p, impossible: `f<3p`, and p and `2p` have neither residue. For I the root test *before* payment is a direct packet, the square relaxation in WILD4 §8. Here is a useful way to change the split. Write

    A=D r²,     B=4C x²,      R=r x,       L=CD,      N=g²L,
    p=4gL R−A−B,       n=gL R,     T=L R²,      U=N.               (6)

Here C,D are squarefree, D is `3 mod 4`, `g≥1`. Indeed `AB/4|n²`, `(n,f)=1` imply `(A,B)=1`, and the displayed n follows by valuations. The direct legs are `x,y=gDr−x` with `4Cxy=p+D r²`; thus they pay directly at `(p+A)/4` if `r|g`. The transfer is instead at n. The three tests on the *two* owners are

| payment | exact criterion |
|---|---|
| I on U (square Δ) | `f | 4N+1` |
| I on T (complement) | `f | p²+4N`, equivalently `f | A²−1` |
| II on either | `f | g+R` |

Indeed `4T=AB≡−A² mod f` and `16NT≡p² mod f`. For II cancel `4gL`. Each test is constructive by (1); only the first is WILD4's split. The second requires a mixed square root of one (`1<A<f−1`), hence f not a prime power. In (6) `χ(L)=−1` regardless of payment: `−CD` is a unit square modulo f by `D r²≡−4C x²`, and `p≡−f mod 4L` transfers `(L/f)` to `χ(L)` as in §2.

**Where the first and third tests can occur.** Even allowing unreduced direct packets in (6), these two tests force simultaneous reduction `x≤gDr/2, r≤2gCx`. If x exceeds its limit then `B>N A`; if r exceeds its limit then `A>N B`. Thus outside reduction `f>3(N+1)`, too large to divide `4N+1` since the quotient would be `3 mod 4`. Also `f≥4√L R`, so `f>g+R`. Consequently for testing these transfers on an exchange orbit it suffices to reduce first ([MINWIND §6](../z115/MINWIND.md)). This does **not** apply to the second test. For two neighboring slots `f,f′` retaining A the product is `ff′=p²+4N A²`, and they cannot both pass that second test. In fact if both pass then both divide `A²−1`, forcing `(f,f′)>4N`. Yet `f+f′=4NA−2p` gives `p≡2NA mod (f,f′)`; with `A²≡1` and `p²≡−4N` this gives `(f,f′)|N+1`. The identical argument works retaining B.

**At hard primes, all three choices are real.** In the table `r=3, x=1`, so the supplied direct legs miss (`3∤g`); these are reduced, hence the same trace cannot pay directly by MINWIND §7. Each displayed transfer is the only one passing among the three tests, not necessarily among arbitrary refits.

|p|g|C|D|f|test|
|---:|---:|---:|---:|---:|---|
|35569|25|17|7|131|I on U|
|70009|28|11|19|215|I on T|
|76441|116|5|11|119|II|

**Range of the noncentral caveat.** Extend the slot test (1) to `n>p`, `p∤n` (the same factorization). At `p=49037, g=C=1, D=3, r=999, x=280`, one has `r>2gCx`, `n=839160, f=3307603`. The second test works, with the other denominators `12441,170648589351240`. No assertion here of noncentral necessity inside `n<p`. The four numerical checks are just substitution and trial division through 277 for primality.
