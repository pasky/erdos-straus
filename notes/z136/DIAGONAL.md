# DIAGONAL — signed triangles on the reciprocal circle

## §0

Result: For every `0<κ<1/4` there are arbitrarily large **pairs** of soluble primes `p≡1 (840)` with the same seven-chart minimum `f>exp((log p)^κ)` and the same small prime digits (§4), but one admits diagonal sign repair at cost 3 and the other requires cost `>exp((log p)^κ)` (and admits it at f).

Label: PROVED relative to [z135 MESHES §§1–3](../z135/MESHES.md) and its §0 inputs, including the clean prime scales, safe path and ordered-square transfer specified there, [z78 WILD_ES §6](../z78/WILD_ES.md) for the Elsholtz–Tao (ET) table, the fixed-dimension fundamental lemma of sieve theory, Mertens and the divisor bound. §§1–3 elementary apart from the ET dictionary. No GRH or Dickson. No effective onset or priority claim.

Scope: All signed 4/p triples of nonzero winding (after scaling, ordinary signed solutions), either type, either sign of integer multiplier, all lifts in the circle and arbitrary changes of type. This is a barrier for **small common multipliers** in this operation. Neither existence of any repair at a prescribed prime nor ES is proved. The input is not allowed to be a zero-sum identity over the rationals; see §1.

Review: none

Triage: BARRIER-SCOPED

STATUS delta: none

**Exit attempted.** Keep p fixed. In `ℚ/4ℤ` use the steps `p/x`, positive x. A positive zero triangle suffices. Can one obtain it by an endomorphism (integer multiplication) of a signed triangle, with all three images positive steps? Even a negative source term may become a positive step; this is not reflection preserving the ET level. Sign control alone would not ensure the required rational lifts. The result below gives a dichotomy at the individual p before doing any estimates, then separates its exceptional branch from *all* cheap ET classes. Prime averages are used only to exhibit soluble test inputs. For related circle and signed tests see [z92 ADVERSE §§1,6](../z92/ADVERSE.md), [SIGNED_REFACTOR §§1–2](../../SIGNED_REFACTOR.md), [z96 SIGNS §§7–8](../z96/SIGNS.md); we do not require a fixed seed component, a ratio of two negative slots, or preservation of the assignment of p.

## 1. Definition, elementary reduction and screens

Let p be prime `1 mod 4`. Take any mixed-sign solution of

    4/p = 1/X₁ + 1/X₂ + 1/X₃,       Xᵢ ∈ ℤ ∖ {0}.

An integer `M≠0` repairs it if for each i there exists a positive integer `Yᵢ` with

    M p/Xᵢ ≡ p/Yᵢ    (mod 4ℤ).                                     (1)

Write `m=|M|`, and `D(p)` for the least cost m, infinity if none. The lifts sum to `4K` with K a **positive integer**; hence `(K Yᵢ)` gives ES. Every nonzero rational winding with terms `p/Xᵢ` can be normalized to the source above: if their sum is `4j≠0`, multiply the denominators by j and the old multiplier by j. Our price in this formulation is the absolute product of multiplier and winding. A rational sum of exactly zero lacks this normalization; arbitrary such identities would give very different input. We do not allow different multipliers in (1). Products of successive integer multiplications without any intermediate rescaling still act by their product in the circle.

In **either** a signed or positive solution, one or two of the denominators contain p, each to the first power. None and all are impossible by clearing and size, respectively. If any valuation exceeds one there must be two such terms by cancellation, leaving `|4/p−1/X|≤2/p²` for the other. Thus `0<X≤p²/(4p−2)<p/2`, giving `0<|4X−p|≤2X/p<1`. Apply this also to the solution from the lifts, so `p∤K` and no `Yᵢ` contains `p²`.

Write each input term `p/Xᵢ` as `±rᵢ/dᵢ` reduced, and the lift as `Rᵢ/dᵢ′`. Each coefficient vector `(rᵢ)` or `(Rᵢ)` contains both 1 and p. All d's are p-free. Set

    μᵢ=m/(m,dᵢ),   eᵢ=sign(M/Xᵢ) μᵢ,   nᵢ=eᵢ rᵢ.

The reduced denominators after multiplying are `dᵢ′=dᵢ/(m,dᵢ)`, since (1) adds integers. Write their lcm as L. The labels `bᵢ=L/dᵢ′` are pairwise coprime: a prime in two divides the third by summing the lifts, since it is not p, contradicting the lcm. Put `B=b₁b₂b₃`, `L=GB`. We have

    ∑ nᵢ bᵢ = 4M GB,     ∑ Rᵢ bᵢ = 4K GB,
    nᵢ ≡ Rᵢ (mod 4G bⱼ bₖ),    |eᵢ| divides m,    eᵢ≡1 (4).           (2)

The e's have mixed signs. In particular no `m<3` works. Conversely (2) with the stated signs, positive G, labels, K, coefficient patterns and p-free L gives (1) by `Xᵢ=(M/eᵢ)(p/rᵢ)dᵢ′`, `Yᵢ=(p/Rᵢ)dᵢ′`, `dᵢ′=L/bᵢ`; the congruence makes `eᵢ` a unit at `dᵢ′`.

**ET bound.** For the two labels u,v with the same output coefficient, the third label w divides `u+v`. Writing `l=(u+v)/w`, either `4KGuv=p+l` or `4KGuv=pl+1`. Thus the seven-chart minimum `H_ES` of z78 WILD_ES §6 is at most `4uv` (II1 or I4). Also `p≡1 mod 4uv` is impossible: it would give `l≡−1 mod 4uv` but `l≤u+v<4uv−1`.

| Screen | Check |
|---|---|
| F1 odd squares | Primality is used in the two patterns and cancellations. The ET unit classes used below exclude squares (z78 §6). There is no exclusion of scaled solutions at square inputs. |
| F2 numerator eight | The lift condition is mod **4**. E.g. the cost-three construction of §5 has `p≡1 (8)` and needs `4y²∣p+3`, not `8y²∣p+3`. No implication for 8/131, 8/241 or an even level. |
| F3 composite zeros | No composite extension, e.g. no Type II prediction at 4545. |
| F4 restricted primes | All solutions of either type are tested in the implication (2), not a specified line or field. No universal repair or restricted prediction at 409, 2521 or 3361. |

## 2. A pointwise dichotomy

**Proposition.** Suppose `p>10m²`, and a repair exists at cost m. Then

* `H_ES(p)≤1000m⁶`, or
* `M=m>0`, and for positive `G,x,y`, a divisor `h|m`, `h≡3 (4)`, and `A=4Gxy`, `R=mA+h`, we have

      p≡−h (A),       p x≡−y (R),       (A,R)=1,
      H_ES(p)≤4xyh≤A m,               A≪m p^(2/3).                  (3)

In this second branch (before imposing any minimum on A) the congruences themselves produce the transport if `h|m, h≡3 (4), (A,R)=1, (x,y)=1, p>m`. With `z=(p x+y)/R`, use labels `x,y,z`, coefficients

    n=(p,1,−h),      output=(p,1,p),      K=m+(p+h)/A.                 (4)

The sums and congruences in (2) are immediate. For p-free labels, `x,y<p` by `A|p+h`; `p∤z` by `p∤y`. Also `z` is prime to x and y by `Rz=px+y`. Thus the branch does not assume the desired solution. The price is **two simultaneous residue tests**, including the condition on R.

**Proof, first cases.** Call a slot literal if `rᵢ=Rᵢ` and `eᵢ=1`; rigid if `rᵢ=Rᵢ` but `eᵢ≠1`; switched if `rᵢ≠Rᵢ`. Rigid i gives `4G bⱼ bₖ≤m+1` by (2). For switched i,j with different output coefficients, the remaining label `bₖ` divides `eᵢeⱼ−1` by (2). This difference is nonzero: otherwise both e's are 1 by the mod-4 condition, making `p≡1` at both full complementary moduli, hence modulo `4B`, impossible by §1. So `bₖ≤m²+1`.

With two or more rigid slots all labels are bounded by `m+1`. With one rigid i and at least one switched among j,k, the two latter labels are bounded by `m+1`. If their output coefficients agree then `bᵢ≤bⱼ+bₖ`. If they differ, two switches give the preceding bound, and just one switch makes their source coefficients agree. Then `bᵢ|eⱼ bⱼ+eₖ bₖ`, with the latter nonzero: a cancellation would leave `nᵢ=4M G bⱼ bₖ`, impossible as `|eᵢ|` divides m and `rᵢ` is odd. Hence `bᵢ≤2m(m+1)`. With all slots switched, compare each repeated output coefficient with the singleton. The repeated labels are at most `m²+1` and the singleton is at most their sum. All these bounds suffice by the ET bound.

With two literal slots and a rigid third, the latter has negative sign, `e₃=−h`. Put `x=b₁,y=b₂`. Thus `h≡−1 mod 4xy` and `h|r₁x+r₂y` by (2). Equal coefficients are impossible since `x+y<4xy−1≤h` and `p>h`. Say `r₁=p,r₂=1`. This gives II2 with period h: `h=4xy d−1`, `p≡−4y²d mod h`. Indeed x is a unit with inverse `4yd` there.

**One literal, two switched.** The switched outputs must differ, else one of the vectors would be constant. Put the literal last and let x,y,z be the labels in order. The patterns are

    output=(p,1,1),     n=(t,vp,1),     or
    output=(1,p,p),     n=(tp,v,p),

with signed `t,v` among the e's. Then `z≤m²+1`, `y+z=l x`, `y|t x+z`. The last sum is nonzero by the cancellation argument above. If `x=1`, then `y≤m+z`. For `x≥2`, `y|l+t` by `(y,z)=1`; unless `l=−t`, this gives `y≤(y+z)/2+m`, so `y≤z+2m`.

In the exceptional case `l=−t≤m`, the first equation in (2) reads `4M Gxz=vp−1` or `v−p`. In either case `|v|` divides m and hence divides 1 or p, so `v=1`. Thus `4m Gxz=p−1`, and the two possibilities give respectively

    Kl/m = (1+z/y)(1+(l+1)/(p−1)),
    K/m  = (1+z/y)(l+(l+1)/(p−1)).

Each left side exceeds its limiting integer 1 or l by at least `1/m`. Since `(l+1)/(p−1)<1/(2m)`, we get `y≤4m z` in the first case, `y≤4m l z` in the second. For the latter the ET bound uses `4yz` (likewise in the first), hence even this gives `4yz≤16m²(m²+1)²`. This step uses **integrality of winding**, not just the residue tests on primitive labels.

## 3. Two literals and the opposite signs of winding

The only remaining case is two literals and one switch, necessarily negative. Both 1 and p occur among the literals, so use `(p,1)` first, labels `x,y,z`, and put `A=4Gxy`, `e₃=−h`, `h|m`, `h≡3 (4)`.

**From −h to p.** We have `p x+y=(M A+h) z`, so M is positive as `h≤m`. Write `s=K−m=(p+h)/A>0` and `R=mA+h`. Since `h|p+h` is impossible for `1<h<p`, more precisely **no prime of h divides A** by `A|p+h`; this gives `(A,R)=1`. Now `h|R`, whence ET I2 with period `4xyh`: `p≡−h mod 4xy`, `px≡−y mod h`. This proves the class assertions in (3).

For the size bound put `l=(x+z)/y` (integral from the output), `d=s x−m z`. Then

    A d = h(x+z)−y = (hl−1)y,     R d = h K x−m y.

In particular `d≥1` since `h≥3`. Thus `y≤hK/(4mG)`, `d≤hK/(4mGy)`, and

    (hK−4mGy d)x=m y+h d,      so      x≤m y+h d.

Hence `A≤4mG y²+4Gh y d≤2mK²`. As `A≤p+h` and `K=m+(p+h)/A≪mp/A`, this gives (3).

**From −ph to 1.** Here `p h≡−1 mod A` and

    p(x−h z)=(4M G x z−1)y.

If M is positive then `j=(x−h z)/y` is a positive integer less than x, and `h<x`. But `pj≡ph≡−1 mod 4x`, forcing `j=h`; then `h|4M G xz` contradicts `pj+1=4M G xz`.

If M is negative put `D=(h z−x)/y>0`. Then `pD=4mGxz+1` and `D≡−h mod 4Gx`. Eliminating z gives, with `n=m/h`,

    p=nA+t,            D t=4nG x²+1,          A|h t+1.

Consequently `D≤(4mGx²+h)/(A−1)≤2m x/y`. Thus the positive integer `d=(D+h)/(4Gx)` is at most `m/G`. Multiplying `D t=4nGx²+1` by `4G d²` gives `D|n h²+4G d²`, so `D≤5m²`. Now `x≤(D+h)/(4G)≤2m²`, `y≤2m x≤4m³`, `z=(x+D y)/h≤6m³`. Apply the ET bound. This completes the proposition. ∎
