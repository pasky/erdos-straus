# SMALL — every way to pay a last two at the complementary label

## §0

Result: At Type II debt two with `n=4Gdλ−1`, G squarefree, **every actual ES completion retaining `pC=p(n+1)/4` is classified** by an integer descent in the supplied factors (§4). Only among completions retaining `pC` is uniqueness asserted. If one exists, `a=⌊d/λ⌋` gives new x `x−a` at level `k−4a`. Above `n=λ³−λ−1` this is possible iff `λ|d`; equality has one further pattern. At general debt `1<h<p`, (7) gives the exact Type II minimum retaining n for `C>λ³h¹⁶` and decides completion retaining `pC` for `C>λ³h⁸` (§3). For even h the debt-two test also decides formal halving, meaning (3) at `t=h/2`, with resulting debt `t/(t,s(a)z₀)≤h/2` in squarefree form (§6).

Label: PROVED (elementary; §5 examples also relative to Dirichlet and [CHARGE](../z129/CHARGE.md) §3).

Scope: At a prescribed prime, starting from an actual lift, G squarefree. Competitors at the complementary label have no credit ceiling. This is not a proof of supply of a paying shape, a bound on the minimum over all levels, or a proof or disproof of ES.

Review: Cross-lab Claude Opus, all ACCEPT-WITH-FIXES. At `5ef6433e8`, [A](../../data/z131/xreview/REVIEW_SMALL_OPUS.md) `84998cdba` and [B](../../data/z131/xreview/REVIEW_SMALL_OPUSB.md) `14922716b` checked §§1–3, the superseded direct proof of the cubic cutoff and both original §5 families by hand. Replays included 106 and 933 respective exact-minimum samples above the §3 cutoff and 29,640 and 54,610 respective cubic tests; A checked the HEIR interface, B the ★ remark. At `e9f9ad99a`, [C](../../data/z131/xreview/REVIEW_SMALL_OPUSC.md) `5cb9f2595` and [D](../../data/z131/xreview/REVIEW_SMALL_OPUSD.md) `12f22a2e1` checked the rewritten §4, its §1 inputs and §5 extensions, not §§2–3 afresh; C also checked the original families. C replayed 25,473 debt-two lifts against direct splitting; D checked 29,760 tuples and 1,725 sequence/perturbation cases. Both tested the `p+16` criterion and selected prime examples. At `07e819c19`, [E](../../data/z131/xreview/REVIEW_SMALL_OPUSE.md) `7fc20d55f` checked §6, its §0 sentence and reused §4 ingredients, with 20,427 p-free tuples and 490 actual lifts, not the cubic corollary or §5. No fresh audit of the CHARGE lock proof or of priority; no priority claim. Subsequent clarifications not separately reviewed.

Triage: NULL (pointwise partial transfer; §5 also a scoped obstruction)

STATUS delta: none

|Screen|Where|
|---|---|
|F1 odd squares|At n the launch needs `(p/n)=−1` by reciprocity; impossible at a coprime odd square.|
|F2 numerator eight|The first drop uses `4=2²` and `4C=n+1`. They give *integer* steps of (11) in both sign orientations of A,B in §4. No even-multiplier condition or assertion at 131,241.|
|F3 composites|Prime p is used to identify all completions of the fixed denominator. No prediction of Type II at 4545.|
|F4 restricted|The output is unrestricted Type II; no claim of supply on ★, López or `II₁` at 409,2521,3361.|

All comparisons use the exact integers at the same p, including near squares. The divisor in a moving class is supplied by the **input** lift, not inferred from its quadratic sign. The result does not force such a divisor. In particular a large number of partial payments at prices far above two would not supply the hypothesis in §4.

## 1. Two different minima at a paid pair of denominators

At a prime p in the six Mordell classes take a direct Type II lift in [CHARGE](../z129/CHARGE.md) §1:

    0<k<p,  k≡3 mod 4,  x=(p+k)/4,  G|x squarefree,
    k|p+4Gu²,  d=(u,x/G),  u=dh,  x=GdV.                           (1)

Use positive integers throughout, except for explicitly signed variables. Assume `1<h<p`. Write

    R=Gd²h²,    n=(p+4R)/k,    C=(n+1)/4=Gdλ.

Indeed `k≡−p mod 4Gd`, so `n≡−1 mod 4Gd`. Also `p∤n` since `p∤Gdh`. No assumption `C<p` is needed. Directly

    kλ=V+d h²,       nV=pλ+d h²,       (h,V)=(h,λ)=1.              (2)

Since `(r/n)=1` at every prime `r|C` by reciprocity (including 2 if present), (2) forces `(p/n)=−1`. Our two retained denominators are from

    4/p = 1/x + 1/(pC) + h²/(p G V λ).

At k, CHARGE §3 in its range excludes **every** completion retaining x. We ask about the *other* denominator `pC`, and more generally a cheaper Type II lift at the **same complementary n**, usually changing k and x. The coefficient convention matters: [HEIR](../z130/HEIR.md) §3 has `G=g a²`, credit `g a²d=C` and λ=1 **before** removing squares. There its coprimality condition gives new gcd `ad` after reduction to g, so the credit becomes `g ad` and the λ for (1)–(2) is **a**, not necessarily 1.

The comparison equation for a proposed debt `1≤t<h` is

    y z w=C,       n | p z + y t².                                     (3)

In particular **at `t=1` this is equivalent to an ES completion retaining `pC`**, even without requiring a type. Indeed the remaining fraction `n/(pC)` is reduced. Splitting it into two unit fractions is equivalent to finding `ab|pC`, `n|a+b`: remove the gcd of the two denominators to get coprime a,b; conversely use denominators `pC(a+b)/(bn), pC(a+b)/(an)`. If `ab|C`, then `a+b≤C+1<n`. Thus p divides a or b and, on removing one p from the product, we obtain (3). The converse is immediate.

Any competing Type II lift with complementary n and debt t gives (3) by (2), with `y,z,w` playing the roles of `d,λ,G`. Conversely (3) yields

    R′=w y² t²,  k′=(p+4R′)/n,  x′=(p+k′)/4=w y (p z + y t²)/n.    (4)

This is integral since `4C≡1 mod n`. If `R′≤R`, then `k′≤k<p`. The lift `G′=w, u′=y t` has debt at most t. At `t=1` it pays. If a squarefree coefficient is desired, replacing `w=g a²` by g and `u′` by `a u′` cannot increase the debt since the gcd gains at least a factor a. Thus at a hypothetical global minimum `h>1` (both types, all levels) even one (3) with `t<h, R′≤R` is forbidden. We do not assume that a global minimum is on Type II.

## 2. Three rational positions, without a size hypothesis on the competing credit

**Lemma.** Put `H=λ h² t²`. If `C>H⁴/λ`, every (3) with `1≤t<h` has

    R′=R/(4C)    or    R′=R/(4C)².                                   (5)

The third natural position `R′=R` cannot improve. The proof does not assume that n is prime or squarefree. The exponent three on λ in the cutoff is necessary already at `h=2,t=1` (§4 and §5's first family, which realizes the boundary at primes for unbounded λ).

Write `F=Gλ, A=h², B=λ t²`, so `C=Fd, H=AB`. The **two** signed integers

    E=(A d z−B y)/n,       L=(4F B y−A z)/n

are integral by (2),(3) and `4Fd≡1 mod n`. Equivalently

    B y=d L+E,       A z=4F E+L.                                    (6)

* `E=0` gives `R′=R`: indeed `G λ² t²=w z² h²`. As G is squarefree and `(λ,h)=1`, this forces `h|t`. `L=0` gives the first position of (5).
* `E=−s<0` gives `s z w≤B/3` by `n≥3C`, and

      (B−4z w s) C = z w (A d z−s).

  If nonzero then `d|z w s`, so `d,z,zw≤B/3`. Using `|B−4z w s|≥1` gives `C≤zw(A d z+s)≤A B³/27+B/3≤H⁴/λ`, impossible. In the zero case `s=A d z, B=4d z² w A` again forces `h|t`.
* `L=−s<0` gives `s y w≤A/3` and

      (A−4y w s) C = y w (4F B y−s).

  If nonzero then `F|y w s`, so `F,y,yw≤A/3`. Using `|A−4y w s|≥1` gives `C≤yw(4F B y+s)≤4A³B/27+A/3≤H⁴/λ`. In the zero case `A=16F B y² w`, giving the second position of (5).

It remains to exclude **two positive wraps** `E,L>0`. Put `W=w E L`, `K=H−4W`. By (6),

    K C = w(d L²+4F E²+E L),
    a=K F−w L²>0,     b=K d−4w E²>0,      a b=H W.

In particular `K>0`. The crude product bound here would lose a power of λ. But `λ|b` since `b=H d−4w E(dL+E)` and `B|dL+E`. Also

    λ | 16 w E² a + K²

by `λ|F,H` and `K≡−4W mod λ`. Hence `K² w E² a≥λ/17`. Now

    K² C = H W+4W² + 4w E² a + w L² b,
    4w E² a = 4W³ H/(w L² b),        w L² b = W³ H/(w E² a).

Since `λ|b`, we have `w L² b≥b≥λ`, so `4w E² a≤4W³ H/λ`. The other bound `K² w E² a≥λ/17` gives `w L² b/K²≤17W³ H/λ`. Dividing the expansion by `K²` and using `W<H/4` gives `C≤H²/2+21H⁴/(64λ)<H⁴/λ` since `H≥4λ`. This proves the lemma.

## 3. Exact drop formula and the last tie

The following sufficient drops need **no size hypothesis**. If `C>λ³ h¹⁶`, they give the **exact** minimum debt `h/D` among all Type II lifts with this complementary n, where D is the largest of the following integers (ignore inapplicable entries). Write `s(m)` for the largest integer with `s(m)²|m`.

    1,
    gcd(h,2 G s(d/λ))    if λ|d and (2|h or 4|d/λ),
    gcd(h,4 G d)         if λ=1 and 4G|h.                            (7)

For the test of *completion* alone the weaker `C>λ³ h⁸` suffices: `pC` is retained iff `D=h`.

Indeed for a drop to t put `h/t=v/u₀` in lowest terms. In the first position of (5),

    y/z = v²/(4G λ² u₀²).

A representative with `yz|C` exists iff the numerator times denominator in lowest terms divides C, i.e.

    λ u₀² B(v) | d,       B(v)=4v²/gcd(v²,4G)².                        (8)

Here `(v,λ)=1`; `B(v)` is integral because G is squarefree. For an odd prime r its valuation is twice `max(0,ord_r v−ord_r G)`. At 2 it is 2 for odd v, and twice `max(0,ord₂ v−1−ord₂ G)` for even v. Thus (8) requires `λ|d`, `v|2G s(d/λ)` and either v even or `4|d/λ`. Conversely take v the second entry in (7) and `u₀=1`, giving this position with `t=h/v`. The ratio makes (3) hold by `4C≡1 mod n` and (2); (4) then gives the drop if `v>1`.

In the second position of (5), `h²=16G λ² t² y² w`, so `λ=1` by coprimality. Also `w=G a²` and `h/t=4G y a`, `y a²|d`. Conversely for `v=gcd(h,4Gd)` with `4G|v`, use `y=v/(4G), z=d/y, w=G, t=h/v`, again giving (3)–(4). Thus every listed factor is attainable as at least that much improvement. In the indicated size ranges §2 applies to every strict rival (or just `t=1` respectively); since `t=h u₀/v≥h/v` there can be no greater improvement. This proves (7).

**Global consequence, without a size restriction.** Suppose hypothetically that no direct level pays and a Type II lift (1) attains the global minimum `1<h<p` over both types and all levels. Then `λ|d` forces h odd, and if `4λ|d` then `gcd(h,G s(d/λ))=1`. Indeed at `λ=1` even h always drops by at least a factor two; an odd prime debt dividing G pays in full when `4λ|d` (in particular `4|d` at `λ=1`). In the opposite direction, if `λ∤d` and `C>λ³ h¹⁶`, there is no strict drop at this n at all. The minimum used in that last sentence is not over different labels.

## 4. Debt two: complete classification, no size cutoff

Symbols `a,b,A,B,E,D,X,m,L` are local to §4. **Theorem.** In (1)–(2) let `h=2`, so λ is odd. Keep G squarefree. Put `J=(d,λ)`, `a=⌊d/λ⌋`. There is an actual ES completion at `pC` iff

    4Gd² − a n = a (λ/J)².                                            (9)

The filters `a≥1` and `d/λ<a+1/4` follow from (9), as shown below. The squarefree hypothesis cannot simply be dropped: `G=4,d=1,λ=3` gives `n=47` and (3) at `t=1` with `y=4,z=3,w=1` whenever `pλ≡−4d mod n`, despite `a=0` (take large primes in this class and `1 mod 840`).

If (9) holds, the unordered triple is unique **among completions retaining `pC`**. It replaces x by `x−a` and k by `k−4a`. Equivalently, when `a≥1`, put `b=G J²` and form the single sequence

    (X,m)=(J,0);         m ← m+aX,    X ← X+4b m                     (10)

using the new m in the second update. Then `(λ,d−aλ)` must be a term (including the initial one), and every such term works. There is no need to factor a new shift in these tests.

**The elementary descent.** For positive integers U,D,G consider

    X(X−U m)=U m²/D + U/(4G),       X>0, m≥0                          (11)

in integers. If `m>0`, put `X′=X−U m>0`, `m′=m−D X′`. Then

    X m′=m X′−D U/(4G).

If `m′≤−1`, we have `U m<X<D U/(4G)`, so `D>4G m`. Now `X X′<U(m+1)/(4G)≤U m/2<X`, impossible. Thus `0≤m′<m`, and substitution shows (11) is preserved. The process ends at `m=0, X²=U/(4G)`. Each update is unimodular, so the final X is the original gcd. In particular with D even there is **no** solution starting with m odd.

**Why there are two orientations.** Given (3) at `t=1`, form the signed integers

    A=(4Gd²−w y²)/n,   B=(4w z²−G λ²)/n,   E=(4d z−λ y)/n.

Indeed `E` is integral by (2),(3), `A=Gd E/z=w y E/λ` and `B=Gλ E/y=w z E/d`. Thus `zA,yB` are integers, and `(yz,n)=1` makes A,B integral. We have `AB=G w E²`. They have the same strict sign: `E=0` is impossible by the squarefree argument of §2 (no size condition in that case). Moreover

    w y² B=G λ² A,       w z² A=G d² B.                              (12)

If **negative**, put `α=−A, β=−B`, `m=λ−4βd`. Then `4w z²=G λ m+β`. Since `β<Gλ²/n<Gλ`, m cannot be negative, and it is odd. By (12),

    4β d²=α λ m+αβ/G.

Substituting `λ=m+4βd` gives (11) with `X=d, U=α, D=4β`. This is impossible by the odd-m conclusion. Thus even a completion far above the old x (which we did not bound in the search) cannot help.

If **positive**, put `m=d−Aλ`. Then `w y²=4Gd m+A`. Since `A<4G d²/n<4Gd`, we have `m≥0`. By (12),

    A λ²=4 B d m+AB/G.

Substituting `d=m+Aλ` gives (11) with `X=λ, U=4B, D=A`. Thus `m<λ/(4B)`, `A=a`, and descent ends at the gcd J with `J²=B/G`. Reversing the steps gives exactly (10). Finally `w y²=G λ² A/B=a(λ/J)²` gives (9).

**Sufficiency and uniqueness.** A term of (10) satisfies (11) by reversing the descent; hence (9) by the same substitutions. Conversely (9) rules out `a=0`. With `m=d−aλ`, the identity says `4Gd m+a=a(λ/J)²`. We need `aJ|d` to reverse (4) with `y=λ/J, w=a`. The identity gives (11) with `X=λ, U=4G J², D=a`, so `m<λ/(4G J²)≤λ/4` and descent gives (10) and `aJ|m` throughout. Thus `z=Gd J/a` is integral, `y z w=C`, and `R′=a(λ/J)²` gives `n|p+4R′`. Multiplication by z gives (3). In (4) this is `x′=x−a`. Since the negative orientation is empty and zero was excluded, every completion has the positive orientation with `A=a`, hence the same `w y²=R′` and ratio `y/z=R′/C`. In the splitting of `n/(pC)` in §1 this fixes both denominators up to order. ∎

**Cubic corollary.** Except at the initial term (`λ|d`), a payment requires

    n ≤ (λ/J)³−λ/J−1 ≤ λ³−λ−1.                                    (13)

Indeed divide both X and m in (10) by J. Put `L=λ/J`, `M=m/J`, `c=G a J²`. After one or more updates `M≥a`, `L≥4c+1`, and `4G J² M≤L−1`, with equality only on the first update. Hence

    n+1=4G J² L(M+aL)≤L[(L−1)+(L−1)L]=L³−L.

Consequently at `n=λ³−λ−1` a noninitial payment occurs exactly for `λ=4G a+1`, `d=a(λ+1)` (then `J=1`). This is a genuine level change at the very edge of the range where divisibility `λ|d` alone would decide payment. The derivation of (13) here replaces the direct inequality proof at `5ef6433e8`.

## 5. Genuine small locks on both sides of the cutoff

For unbounded squarefree G divisible by 210 take `λ=4G+1, a=1, d=λ+1`. Then `n=λ³−λ−1≡−1 mod 840`. Take arbitrarily large primes `p≡1 mod 840`, `p≡−4λ² mod n` by CRT and Dirichlet. This gives (1) at `k=(p+16Gd²)/n`, `u=2d`: (2) holds with `V=(pλ+4d)/n` odd, so the exact debt is two. The inequalities in CHARGE §3 (2) hold for all sufficiently large p at each fixed G, since `x/k=O_G(1)` and R is fixed. Thus for p beyond the effective (possibly enormous) threshold of CHARGE §3 (2), x has **no completion**, yet this first family pays at `x−1` retaining `pC`.

Conversely take `G=1, λ=5, d` any positive multiple of 42 prime to 5. Again `n≡−1 mod 840`; prescribe `pλ≡−4d mod n`, `p≡1 mod 840`, and additionally `p≡−1 mod r` for a fresh prime `r≡3 mod 4` not dividing `840n`. The same lock applies for arbitrarily large primes, yet **neither** x nor `pC` admits any completion by §4. This second family is soluble elsewhere (`r|p+1` gives ★). Neither family addresses a global optimizer.

**Every depth can occur.** Alternatively fix one squarefree `210|G` and `a=J=1`. For any term of (10) put `λ=X, d=m+λ`. Then λ is odd, `(d,λ)=1`, `a=⌊d/λ⌋=1`, `n≡−1 mod 840`. By (9) at `a=J=1`, `λ²≡4Gd² mod n`, so `λ³≡d mod n` since `4Gdλ≡1`. Thus prescribing `p≡−4λ² mod n`, `p≡1 mod 840` gives `pλ≡−4d mod n`. This gives the same unrestricted lock and unique completion retaining `pC`, at `x−1`, for sufficiently large p at each fixed depth. From depth two on these are genuine sub-threshold payments with `λ∤d`, so the strict cutoff in the §0 divisibility criterion matters (compare [B](../../data/z131/xreview/REVIEW_SMALL_OPUSB.md) §2, `p=73757, G=1,d=35,λ=29` outside the Mordell classes).

**All divisors of `p+16`.** For a hard prime p and **every** divisor `n≡3 mod 4` of `p+16`, an ES solution retaining `p(n+1)/4` exists exactly when `n≡7 mod 8`. Indeed `k=(p+16)/n` is direct, `G=1,u=2`. For `n≡7 mod 8` the direct x is even so the lift already pays. For `n≡3 mod 8`, x is odd, `d=1`, and `λ=(n+1)/4>1` (3 does not divide `p+16`). Thus (9) precludes **any** completion there. This is about the indicated static denominators only; compare [REMDESC](../z116/REMDESC.md) §§1,11, which tests different moves and additional levels. The classical debt-one half alone implies that at a counterexample either `p+16` has no prime factor `3 mod 4`, or all its prime factors are `1,3 mod 8` (a product `3·5≡7` would pay). This is not claimed as a new constraint; priority not checked.

## 6. Halving, not necessarily payment

Under (1)–(2) with G squarefree and **any** even debt `1<h=2t<p`, (9) is necessary and sufficient for **(3) with this t**, without a size cutoff on C. Here λ is odd since `(h,λ)=1`. Multiplying the congruence in (3) by the unit λ gives `n|t²(4d z−λ y)`. We have `(h,n)=1` by (2) since `(h,pλ)=1`, so we can cancel `t²`. Thus the whole signed-quotient proof and (10) work unchanged for this comparison. Formula (4) now gives

    x′=x−a t²,   y₀=λ/J,   z₀=Gd J/a,   w₀=a.

The ratio `y₀/z₀` is reduced: `λ/J` is 1 modulo `G J` by (10), and coprime to `d/J`. Consequently all representations in (3) have `y=i y₀, z=i z₀, w=a/i²` for `i²|a`. They give the **same** `x′,k′,R′`, differing only in the factorization `G′=a/i², u′=i y₀ t`. By (4) the debt at this factorization is `t/(t,i z₀)` since `(n p,t)=1`. It is minimized in the squarefree normal form `i=s(a)`, giving `t/(t,s(a) z₀)`. In particular `t|s(a) z₀` gives an actual payment. A hypothetical Type II minimizer of even debt `1<h<p` over both types and all levels forbids (9) at its own `(G,d,λ)`. For `d<λ` there is no formal halving at this label. Failure of the formal test does **not** preclude a cheaper lift via another t in (3).

**Remaining gap.** Debt two pays at the squarefree `λ=1` end but cannot be paid at this label for any `d<λ`. No reason here forces the global minimum to be even, to occur on Type II or to meet (9). Nor does the descent turn HEIR's large debts into an ES argument.
