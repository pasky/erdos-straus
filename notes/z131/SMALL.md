# SMALL — the last factor two and a sharp cubic threshold

## §0

Result: For Type II debt two at `n=4Gdλ−1`, if `n>λ³−λ−1` then **an actual ES completion retaining the denominator `p(n+1)/4` exists iff `λ|d`**. Equality admits exactly one additional pattern; it pays at a neighboring level. At general debt, sufficiently short λ allows an exact formula for the best drop retaining n (§3).

Label: PROVED (elementary; §5 examples also relative to Dirichlet and [CHARGE](../z129/CHARGE.md) §3).

Scope: At a prescribed prime, starting from an actual lift, G squarefree. Competitors at the complementary label have no credit ceiling. This is not a proof of supply of a paying shape, a bound on the minimum over all levels, or a proof or disproof of ES.

Review: none

Triage: NULL (pointwise partial transfer; §5 also a scoped obstruction)

STATUS delta: none

|Screen|Where|
|---|---|
|F1 odd squares|At n the launch needs `(p/n)=−1` by reciprocity; impossible at a coprime odd square.|
|F2 numerator eight|The first drop uses `4=2²` and `4C=n+1`. In §4 the factor 4 in `L=4l` is forced. No even-multiplier condition or assertion at 131,241.|
|F3 composites|Prime p is used to identify all completions of the fixed denominator. No prediction of Type II at 4545.|
|F4 restricted|The output is unrestricted Type II; no claim of supply on ★, López or `II₁` at 409,2521,3361.|

All comparisons use the exact integers at the same p, including near squares. The divisor in a moving class is supplied by the **input** lift, not inferred from its quadratic sign. The result does not force such a divisor. In particular a large number of partial payments at prices far above two would not supply the hypothesis in §4.

## 1. Two different minima at a paid pair of denominators

At a prime p in the six Mordell classes take a direct Type II lift in [CHARGE](../z129/CHARGE.md) §1:

    0<k<p,  k≡3 mod 4,  x=(p+k)/4,  G|x squarefree,
    k|p+4Gu²,  d=(u,x/G),  u=dh,  x=GdV.                           (1)

Use positive integers throughout, except for explicitly signed variables. Assume `1<h<p`. Write

    R=Gd²h²,    n=(p+4R)/k,    C=(n+1)/4=Gdλ.

Indeed `k≡−p mod 4Gd`, so `n≡−1 mod 4Gd`. Also `p∤n` and `(p,C)=1` when `C<p`; we will not require the latter inequality. Directly

    kλ=V+d h²,       nV=pλ+d h²,       (h,V)=(h,λ)=1.              (2)

Since `(r/n)=1` at every prime `r|C` by reciprocity (including 2 if present), (2) forces `(p/n)=−1`. Our two retained denominators are from

    4/p = 1/x + 1/(pC) + h²/(p G V λ).

At k, CHARGE §3 in its range excludes **every** completion retaining x. We ask about the *other* denominator `pC`, and more generally a cheaper Type II lift at the **same complementary n**, usually changing k and x. A preceding transfer may have small λ: [HEIR](../z130/HEIR.md) §3 has λ=1 before removing square factors from G. Removing squares can affect the credit and λ, so one must check (1)–(2) with the actual G used here.

The comparison equation for a proposed debt `1≤t<h` is

    y z w=C,       n | p z + y t².                                     (3)

In particular **at `t=1` this is equivalent to an ES completion retaining `pC`**, even without requiring a type. Indeed the remaining fraction `n/(pC)` is reduced. Splitting it into two unit fractions is equivalent to finding `ab|pC`, `n|a+b`: remove the gcd of the two denominators to get coprime a,b; conversely use denominators `pC(a+b)/(bn), pC(a+b)/(an)`. If `ab|C`, then `a+b≤C+1<n`. Thus p divides a or b and, on removing one p from the product, we obtain (3). The converse is immediate.

Any competing Type II lift with complementary n and debt t gives (3) by (2), with `y,z,w` playing the roles of `d,λ,G`. Conversely (3) yields

    R′=w y² t²,  k′=(p+4R′)/n,  x′=(p+k′)/4=w y (p z + y t²)/n.    (4)

This is integral since `4C≡1 mod n`. If `R′≤R`, then `k′≤k<p`. The lift `G′=w, u′=y t` has debt at most t. At `t=1` it pays. If a squarefree coefficient is desired, replacing `w=g a²` by g and `u′` by `a u′` cannot increase the debt since the gcd gains at least a factor a. Thus at a global minimum `h>1` (both types, all levels) even one (3) with `R′≤R` is forbidden. We do not assume that a global minimum is on Type II.

## 2. Three rational positions, without a size hypothesis on the competing credit

**Lemma.** Put `H=λ h² t²`. If `C>H⁴/λ`, every (3) with `1≤t<h` has

    R′=R/(4C)    or    R′=R/(4C)².                                   (5)

The third natural position `R′=R` cannot improve. The proof does not assume that n is prime or squarefree. The exponent three on λ in the cutoff is necessary already at `h=2,t=1` (§4).

Write `F=Gλ, A=h², B=λ t²`, so `C=Fd, H=AB`. The **two** signed integers

    E=(A d z−B y)/n,       L=(4F B y−A z)/n

are integral by (2),(3) and `4Fd≡1 mod n`. Equivalently

    B y=d L+E,       A z=4F E+L.                                    (6)

* `E=0` gives `R′=R`: indeed `G λ² t²=w z² h²`. As G is squarefree and `(λ,h)=1`, this forces `h|t`. `L=0` gives the first position of (5).
* `E=−s<0` gives `s z w≤B/3` by `n≥3C`, and

      (B−4z w s) C = z w (A d z−s).

  If nonzero then `d|z w s`, so `C≤A B³/27+B/3≤H⁴/λ`, impossible. In the zero case `s=A d z, B=4d z² w A` again forces `h|t`.
* `L=−s<0` gives `s y w≤A/3` and

      (A−4y w s) C = y w (4F B y−s).

  If nonzero then `F|y w s`, so `C≤4A³B/27+A/3≤H⁴/λ`. In the zero case `A=16F B y² w`, giving the second position of (5).

It remains to exclude **two positive wraps** `E,L>0`. Put `W=w E L`, `K=H−4W`. By (6),

    K C = w(d L²+4F E²+E L),
    a=K F−w L²>0,     b=K d−4w E²>0,      a b=H W.

In particular `K>0`. The crude product bound here would lose a power of λ. But `λ|b` since `b=H d−4w E(dL+E)` and `B|dL+E`. Also

    λ | 16 w E² a + K²

by `λ|F,H` and `K≡−4W mod λ`. Hence `K² w E² a≥λ/17`. Now

    K² C = H W+4W² + 4w E² a + w L² b,
    4w E² a = 4W³ H/(w L² b),        w L² b = W³ H/(w E² a).

Dividing by `K²` and using `W<H/4` gives `C≤H²/2+21H⁴/(64λ)<H⁴/λ`. This proves the lemma.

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

**Global consequence, without a size restriction.** On a Type II global minimizer with `h>1`, `λ|d` forces h odd, and if `4λ|d` then `gcd(h,G s(d/λ))=1`. For example at `λ=1` even h always drops by at least two; an odd prime debt dividing G pays in full when `4|d`. In the opposite direction, if `λ∤d` and `C>λ³ h¹⁶`, there is no strict drop at this n at all. The minimum used in that last sentence is not over different labels.

## 4. Sharp threshold for debt two

**Theorem.** In (1)–(2) take `h=2`, so λ is odd. At `n≥λ³−λ−1` the denominator `pC` has an actual ES completion iff

1. `λ|d`, or
2. `n=λ³−λ−1`, `λ=4G B₀+1`, `d=B₀(λ+1)` for an integer `B₀≥1`.

In case 1 we have `k′=k−4d/λ, x′=x−d/λ` by (4)–(5). In case 2 the new direct level is `k−4B₀` and the new x is `x−B₀`: indeed `4Gd²=B₀(n+λ²)`, so `R′=B₀ λ²`, with `w=B₀, y=λ, z=G(λ+1)` in (3). This is a genuine change of the level, not a CHARGE lock failure at x.

**Necessity.** Suppose `λ∤d`, so `λ≥3`. Use the proof of §2 at `A=4,B=λ` **without** its cutoff. Here `L` is a multiple of 4. The zero cases give no hit by §3. Negative L is impossible since `s y w≤4/3`. If `E<0`, the nonzero case gives `C≤4λ³/27+λ/3<(λ³−λ)/4` for `λ≥3`, and the zero case is impossible as before. Thus `E>0,L=4l>0`.

Rescale the positive case by putting

    W=w E l,  K=λ−4W,   a=K F−4w l²,   b=K d−w E²,   X=w E² a.

Then `K,a,b>0`, `ab=λ W`, `λ|b` (λ odd), `λ|4X+K²`, and

    K² C = λ W + 4W² + X + 4W³λ/X.                                 (9)

Since `a≤W`, `X≤W³`. If `K≥3` then `λ≤4X+K²≤(13/9)X K²`, giving

    C ≤ λ²/18 + λ³/576 + (13/9) λ³/16 < (λ³−λ)/4.

Otherwise `K=1` since it is odd. Now `X≥(λ−1)/4=W`, so

    X+4W³λ/X ≤ W+4W²λ

with equality only at `X=W`, by `X≤W³<4W²λ`. Hence `C≤W λ(λ+1)=(λ³−λ)/4`, and equality is necessary. It forces `a=l/E`, `b=w E² λ`, `F=λ l/E`, `d=w E²(λ+1)`. Taking `B₀=w E²` gives exactly case 2. ∎

## 5. Genuine small locks on both sides of the cutoff

For unbounded squarefree G divisible by 210 take `λ=4G+1, B₀=1, d=λ+1`. Then `n=λ³−λ−1≡−1 mod 840`. Take arbitrarily large primes `p≡1 mod 840`, `p≡−4λ² mod n` by CRT and Dirichlet. This gives (1) at `k=(p+16Gd²)/n`, `u=2d`: (2) holds with `V=(pλ+4d)/n` odd, so the exact debt is two. The inequalities in CHARGE §3 (2) hold for all sufficiently large p at each fixed G, since `x/k=O_G(1)` and R is fixed. Thus x has **no completion**, yet `x−1` pays retaining `pC`.

Conversely take `G=1, λ=5, d` any multiple of 42 prime to 5 with `d≥42`. Again `n≡−1 mod 840`; prescribe `pλ≡−4d mod n`, `p≡1 mod 840`, and additionally `p≡−1 mod r` for a fresh prime `r≡3 mod 4` not dividing `840n`. The same lock applies for arbitrarily large primes, yet **neither** x nor `pC` admits any completion by §4. These examples are soluble elsewhere (`r|p+1` gives ★). They do not address a global optimizer.

**Remaining gap.** The factor-two exit is automatic at the squarefree `λ=1` end, not at arbitrary small locks. Already the common case `G=d=1`, `n|p+16`, has `λ=(n+1)/4` far beyond the short-λ range. Nor is there a reason here for the global minimum to have a Type II representative with `λ|d`, or to be even. In particular the cubic criterion does not turn the large debts of HEIR into an ES argument.
