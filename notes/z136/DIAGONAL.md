# DIAGONAL — signed triangles on the reciprocal circle

## §0

Result: For every `0<κ<1/4` there are arbitrarily large **pairs** of soluble primes `p≡1 (840)` in `(X,2X)` with the same seven-chart minimum `f>exp((log p)^κ)` and the same residue modulo every prime `≤(log(2X))^{3κ}`, both soluble at the first possible additive shift 3, but with least diagonal sign repair costs **3 and f**, respectively.

Label: PROVED relative to [z135 MESHES §§1–3](../z135/MESHES.md) **as modified in §§4–5**, its §0 inputs, [z78 WILD_ES §6](../z78/WILD_ES.md) for the Elsholtz–Tao (ET) table, the fixed-dimension fundamental lemma of sieve theory, Mertens and the divisor bound. §§1–3 elementary apart from the ET dictionary. §§4–5 rerun MESHES A at the interface level: the enlarged f-free ET list, 25-digit conditioning of BYPASS/BLIND, q-pin, extra probes and multiplication by the y-pin indicator are adaptations here, not covered by the MESHES reviews. We use the safe path, ordered-square estimates and clean-scale transfer without re-deriving them. MESHES is internal only; its review fixes were not separately audited. No GRH or Dickson. No effective onset or priority claim.

Scope: Mixed-sign sources with nonzero winding j, either type, either sign of common integer multiplier, all lifts in the circle and arbitrary changes of type. Cost is **|multiplier × j|**, i.e. `|M|` after normalization to winding one. For `|j|>1` this does not exclude small multipliers alone. Rational zero sums are excluded. Neither existence of a repair at a prescribed prime nor ES is proved.

Review: Cross-lab Opus [A](../../data/z136/xreview/REVIEW_DIAGONAL_OPUS.md) (`c1d96550b`) and [B](../../data/z136/xreview/REVIEW_DIAGONAL_OPUSB.md) (`9febd0c01`), both ACCEPT-WITH-FIXES on `b94a66656`. Both checked §§1–3.1 line by line, §§4–5 arithmetic, probe/tail estimates and sieve, with the imported construction at interface only. A checked y-pin disjointness and log cost, B also the moment scaling. Neither re-audited the upstream analytic proofs or the modified transfer end to end. Both replayed bounded (2) enumerations and examples; A also tested (1) directly at six primes, B enumerated (3) through cost 30 at both examples (ranges in A §1, B §§1.5–1.7). No asymptotic-scale or full D census. Fixes below not separately reviewed.

Triage: BARRIER-SCOPED

STATUS delta: none

**Exit attempted.** Keep p fixed. In `ℚ/4ℤ` use the steps `p/x`, positive x. A positive zero triangle suffices. Can one obtain it by an endomorphism (integer multiplication) of a signed triangle, with all three images positive steps? Even a negative source term may become a positive step; this is not reflection preserving the ET level. Sign control alone would not ensure the required rational lifts. The result below gives a dichotomy at the individual p before doing any estimates, then separates its exceptional branch from *all* cheap ET classes. Prime averages are used only to exhibit soluble test inputs. For related circle and signed tests see [z92 ADVERSE §§1,6](../z92/ADVERSE.md), [SIGNED_REFACTOR §§1–2](../../SIGNED_REFACTOR.md), [z96 SIGNS §§7–8](../z96/SIGNS.md); we do not require a fixed seed component, a ratio of two negative slots, or preservation of the assignment of p.

## 1. Definition, elementary reduction and screens

Let p be prime `1 mod 4`. Take any mixed-sign solution of

    4/p = 1/X₁ + 1/X₂ + 1/X₃,       Xᵢ ∈ ℤ ∖ {0}.

An integer `M≠0` repairs it if for each i there exists a positive integer `Yᵢ` with

    M p/Xᵢ ≡ p/Yᵢ    (mod 4ℤ).                                     (1)

Write `m=|M|`, and `D(p)` for the least cost m over all mixed-sign sources, infinity if none. The lifts sum to `4K` with K a **positive integer**; hence `(K Yᵢ)` gives ES. Any mixed-sign zero triangle on the circle with nonzero winding can be normalized to the source above: if the terms `p/Xᵢ` sum to `4j` with `0≠j∈ℤ`, multiply the denominators by j and the old multiplier by j. Our price in this formulation is the absolute product of multiplier and winding. A rational sum of exactly zero lacks this normalization; arbitrary such identities would give very different input. We do not allow different multipliers in (1). Products of successive integer multiplications without any intermediate rescaling still act by their product in the circle.

In **either** a signed or positive solution, one or two of the denominators contain p, each to the first power. Clearing denominators forces at least one multiple of p; if all three contained p then `4=∑ p/Xᵢ` would have absolute value at most 3. If any valuation exceeds one there must be two such terms by cancellation, leaving `|4/p−1/X|≤2/p²` for the other. Thus `0<X≤p²/(4p−2)<p/2`, giving `0<|4X−p|≤2X/p<1`. Apply this also to the solution from the lifts, so `p∤K` and no `Yᵢ` contains `p²`.

Write each input term `p/Xᵢ` as `±rᵢ/dᵢ` reduced, and the lift as `Rᵢ/dᵢ′`. Each coefficient vector `(rᵢ)` or `(Rᵢ)` contains both 1 and p. All d's are p-free. Set

    μᵢ=m/(m,dᵢ),   eᵢ=sign(M/Xᵢ) μᵢ,   nᵢ=eᵢ rᵢ.

The reduced denominators after multiplying are `dᵢ′=dᵢ/(m,dᵢ)`, since (1) adds integers. Write their lcm as L₀. The labels `bᵢ=L₀/dᵢ′` are pairwise coprime: a prime in two divides the third by summing the lifts, since it is not p, contradicting the lcm. Put `B=b₁b₂b₃`, `L₀=GB`. We have

    ∑ nᵢ bᵢ = 4M GB,     ∑ Rᵢ bᵢ = 4K GB,
    nᵢ ≡ Rᵢ (mod 4G bⱼ bₖ),    |eᵢ| divides m,    eᵢ≡1 (4).           (2)

The e's have mixed signs. In particular no `m<3` works. Conversely (2) with the stated signs, positive G, labels, K, coefficient patterns and p-free L₀ gives (1) by `Xᵢ=(M/eᵢ)(p/rᵢ)dᵢ′`, `Yᵢ=(p/Rᵢ)dᵢ′`, `dᵢ′=L₀/bᵢ`; the congruence makes `eᵢ` a unit at `dᵢ′`.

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

Thus every such repair yields a z78 §6 chart hit: II1, I4 or II2 at period `≤1000m⁶`, or I2 at `4xyh≤Am` with an extra test modulo `R=mA+h`. This is not a new search outside the charts. Here R is a modulus, not a slot coefficient `Rᵢ`; the z78 parameter called f is h in I2 and II2, distinct from the endpoint prime f of §3.1.

In this second branch (before imposing any minimum on A) the congruences themselves produce the transport if `h|m, h≡3 (4), (A,R)=1, (x,y)=1, p>m`. With `z=(p x+y)/R`, use labels `x,y,z`, coefficients

    n=(p,1,−h),      output=(p,1,p),      K=m+(p+h)/A.                 (4)

The sums and congruences in (2) are immediate. For p-free labels, `x,y<p` by `A|p+h`; `p∤z` by `p∤y`. Also `z` is prime to x and y by `Rz=px+y`. Thus the branch does not assume the desired solution. The price is **two simultaneous residue tests**, including the condition on R.

**Proof, first cases.** Call a slot literal if `rᵢ=Rᵢ` and `eᵢ=1`; rigid if `rᵢ=Rᵢ` but `eᵢ≠1`; switched if `rᵢ≠Rᵢ`. Rigid i gives `4G bⱼ bₖ≤m+1` by (2). For switched i,j with different output coefficients, the remaining label `bₖ` divides `eᵢeⱼ−1` by (2). This difference is nonzero: otherwise both e's are 1 by the mod-4 condition, making `p≡1` at both full complementary moduli, hence modulo `4B`, impossible by §1. So `bₖ≤m²+1`.

With two or more rigid slots all labels are bounded by `m+1`. With one rigid i and at least one switched among j,k, the two latter labels are bounded by `m+1`. If their output coefficients agree then `bᵢ≤bⱼ+bₖ`. If they differ, two switches give the preceding bound, and just one switch makes their source coefficients agree. Then `bᵢ|eⱼ bⱼ+eₖ bₖ`, with the latter nonzero: a cancellation would leave `nᵢ=4M G bⱼ bₖ`, impossible since `nᵢ=eᵢrᵢ` is odd (`eᵢ≡1 mod 4` and `rᵢ∈{1,p}`) and the right side is divisible by four. Hence `bᵢ≤2m(m+1)`. With all slots switched, compare each repeated output coefficient with the singleton. The repeated labels are at most `m²+1` and the singleton is at most their sum. All these bounds suffice by the ET bound.

With two literal slots and a rigid third, the latter has negative sign, `e₃=−h`. Put `x=b₁,y=b₂`. Thus `h≡−1 mod 4xy` and `h|r₁x+r₂y` by (2). Equal coefficients are impossible since `x+y<4xy−1≤h` and `p>h`. Say `r₁=p,r₂=1`. This gives II2 with period h: `h=4xy d₀−1`, `p≡−4y²d₀ mod h`. Indeed x is a unit with inverse `4yd₀` there.

**One literal, two switched.** The switched outputs must differ, else one of the vectors would be constant. Put the literal last and let x,y,z be the labels in order. The patterns are

    output=(p,1,1),     n=(t,vp,1),     or
    output=(1,p,p),     n=(tp,v,p),

with signed `t,v` among the e's. Then `z≤m²+1`, `y+z=l x`, `y|t x+z`. The last sum is nonzero by the same odd-versus-multiple-of-four argument. If `x=1`, then `y≤m+z`. For `x≥2`, `z≡lx mod y` gives `y|x(t+l)`, hence `y|l+t` by `(x,y)=1`; unless `l=−t`, this gives `y≤(y+z)/2+m`, so `y≤z+2m`.

In the exceptional case `l=−t≤m`, the first equation in (2) reads `4M Gxz=vp−1` or `v−p`. In either case `|v|` divides m and hence divides 1 or p, so `v=1`. Thus `4m Gxz=p−1`; also `4K Gyz=p+l` or `pl+1`, respectively. Using `l x=y+z` gives

    K l/m = (1+z/y)(j+(l+1)/(p−1)),   j=1 or l respectively.

The left side exceeds the integer j by at least `1/m`. Since `(l+1)/(p−1)<1/(2m)`, we get `y≤4m z` in the first case, `y≤4m l z` in the second. For the latter the ET bound uses `4yz` (likewise in the first), hence even this gives `4yz≤16m²(m²+1)²`. This step uses **integrality of winding**, not just the residue tests on primitive labels.

## 3. Two literals and the opposite signs of winding

The only remaining case is two literals and one switch, necessarily negative. Both 1 and p occur among the literals, so use `(p,1)` first, labels `x,y,z`, and put `A=4Gxy`, `e₃=−h`, `h|m`, `h≡3 (4)`.

**From −h to p.** We have `p x+y=(M A+h) z`, so M is positive as `h≤m`. Write `s=K−m=(p+h)/A>0` and `R=mA+h`. No prime of h divides A by `A|p+h`, so `(A,R)=1`. Now `h|R`, whence ET I2 with period `4xyh`: `p≡−h mod 4xy`, `px≡−y mod h`. This proves the class assertions in (3).

For the size bound put `l=(x+z)/y` (integral from the output), `d=s x−m z`. Then

    A d = h(x+z)−y = (hl−1)y,     R d = h K x−m y.

In particular `d≥1` since `h≥3`. Thus `y≤hK/(4mG)`, `d≤hK/(4mGy)`, and

    (hK−4mGy d)x=m y+h d,      so      x≤m y+h d.

Hence `A≤4mG y²+4Gh y d≤2mK²`. As `A≤p+h` and `K=m+(p+h)/A≪mp/A`, this gives (3).

**From −ph to 1.** Here `p h≡−1 mod A` and

    p(x−h z)=(4M G x z−1)y.

If M is positive then `j=(x−h z)/y` is a positive integer less than x, and `h<x`. But `pj≡ph≡−1 mod 4x`, forcing `j=h`; then `h|4M G xz` contradicts `pj+1=4M G xz`.

If M is negative put `D=(h z−x)/y>0`. Then `pD=4mGxz+1` and `D≡−h mod 4Gx`. Eliminating z gives, with `u₀=m/h`,

    p=u₀A+v₀,            D v₀=4u₀G x²+1,          A|h v₀+1.

Consequently `D≤(4mGx²+h)/(A−1)≤2m x/y`. Thus the positive integer `w₀=(D+h)/(4Gx)` is at most `m/G`. Multiplying `D v₀=4u₀Gx²+1` by `4G w₀²` gives `D|u₀ h²+4G w₀²`, so `D≤5m²`. Now `x≤(D+h)/(4G)≤2m²`. Since `D≥1`, `y≤Dy≤2mx≤4m³`, and using this bound on the **product** gives `z=(x+Dy)/h≤(1+2m)x/h≤6m³`. Apply the ET bound. This completes the proposition. ∎

### 3.1. The endpoint digit

Suppose f is a prime `≡−1 mod 24`, `p≡−2/3 mod f`, `m<f`, `p>1000f⁸`. Then a repair **outside (3)** gives a successful ET period `≤1000m⁶` **not divisible by f**.

Indeed in the case from `−ph` to 1 with M negative, `w₀≤m/G` forces `G≤m`, so `p≤4mGxz+1≤48m⁷+1`, excluded. The two-literal rigid case gives period `h≤m`. All other short-period cases of §2 used the period `4uv` on two labels, with at least two nonliteral slots. If f divides a label, some **other** slot i is nonliteral. It cannot be rigid, which would force `4f≤m+1`. If switched, (2) gives `eᵢ≡p` or `p eᵢ≡1 mod f`. But all possible representatives with `|eᵢ|<f` are

    −2/3:   (f−2)/3,   −(2f+2)/3;     −3/2:   (f−3)/2,   −(f+3)/2.

These are `3,0,2,3` modulo four, respectively, whereas `eᵢ≡1`. ∎

## 4. A separation at the same two search minima

**Theorem.** Fix `0<κ<1/4` and `ε>0`. On unbounded scales X, put `L=log X`. In §§4–5 the notation is local: d in (5) is a scale exponent, n a period (not the vector in (4)), and t in (7)–(8) a pin prime. Choose the endpoint primes f,g in [MESHES §§1–2](../z135/MESHES.md) with `λ=κ` as there. Thus

    f≡−1 (24),    g≡7 (8),    f≍exp(L^a),    g≍exp(L^d),
    κ<a<c<1/4,    c<d<min(1/3,2a),    s₁=max(3c,2d)<3κ+ε.           (5)

There are two populations of primes `p≡1 mod 840` in `(X,2X)`, **each** of size at least `X exp(−L^{3κ+ε})`, all with

    P_ET(p)=H_ES(p)=f,          J(p)=A_min(p)=g,

but with

    large cost:      D(p) = f,
    small cost:      D(p) = 3.

Here `P_ET` minimizes the largest prime of a hit period through p; J is the least positive rational height at a nonresidue of negative continued-fraction length at most three, and `A_min` the least positive integer representative of length exactly three, as in MESHES §1. The endpoint g gives an actual solution, independently of any sign repair. In both populations there is even a Type I solution with least denominator `(p+3)/4`, via the same auxiliary prime q below. Both populations use the **same fixed fibre Q** of §4.1, hence the same residue of p modulo every prime through `(log(2X))^{3κ}`. The strong data on J and `P_ET` are inherited, not improvements of their individual bounds. This separates the cost of a common multiplier from the first additive shift even when the small-prime residues and both search minima are the same.

### 4.1. Input to the exclusions

Use MESHES A, **its construction**, not a deletion from the population count in its conclusion. We specify the interface since the absolute cost of an extra exclusion at a short period could exceed that count. Select `max(4c,3d)<ρ<1`, `M₀=exp(L^ρ)`. On the clean scales there, the small events are the ET and D,P lists of its §2, with the two pins

    p≡−2/3 (f),       p≡−2 (g).                                       (6)

**Enlarge the small ET list** to all ET periods `n≤T=exp(L^c)` with `f∤n`, instead of restricting to periods smooth through `f−1`. This retains every original atom. The extra atoms touch neither endpoint pin (`g>T`), exclude square units, and have the same upper moment bounds: MESHES §2 steps 1–3 and [BYPASS §8](../z133/BYPASS.md) (10)–(13) use the full ET moments through T for the f-free terms. The number of atoms still has log `O(L^c)` and each log period is `≤L^c`. No change is made to the HJ lists, which are the only small lists that can use f. In particular every ET hit through T will have to use f as a factor.

We also impose `p≡16 mod 25` throughout. This is compatible with `1 mod 840` and the initial square units (`16=4²`). To justify this **fixed** change, in [BYPASS §8](../z133/BYPASS.md) condition the initial square law before the safe-path selection on this extra digit. Its relative mass given the initial class is `1/5`; the probability of bad initial potential before that conditioning tends to zero with the fixed square cutoff b by [BLIND §§2–3](../z111/BLIND.md) for the combined moments in BYPASS (10). Thus for b sufficiently large the success probability is still at least half. The class-probability bounds cost only an absolute factor, and we fix this digit at the start of the uniform fibre, adding `O(1)` to the log cost. All later projections are among those bounded by the same envelopes.

**Keep even the first shift soluble.** Take `d<e<s₁`, a prime `q≡2 (3)` in the dyad starting at `exp(L^e)` (fixed-AP PNT), and pin

    p≡−3 (q).

For `x=(p+3)/4`, `c₀=(p+q)/3`, we get the solution `x, c₀x, pc₀x/q` since `q|x` and `q<p`. In z78 §6 its Type I parameters are `(a,b,c,d)=(1,c₀,q,k)`, `k=x/q`, with auxiliary `4acd−p=3` and `4k+1=3(1+c₀)/q`. I2 has period `12q>T` with a prime above f. I1 has period `4k=(p+3)/q>M₀` since `q,M₀=X^{o(1)}`; if smooth through `f−1` its cost is included in the absolute MESHES (6) deletion below. I3 and I4 have periods `3(p+3)` and `4c₀`, both above p. After swapping a,b, I1 has period `4c₀k>p`, and the new auxiliary `c₀(p+3)−p>p` divides the new I2 and I3 periods. Thus the solution itself creates no forbidden small period.

For the transfer, q exceeds every prime in the small lists and original probes, so its first digit leaves their fibre probabilities unchanged and adds `log q=O(L^e)=o(L^{s₁})` to the log fibre modulus. Where **new** probes use q, even to a higher power, the first digit costs at most `q−1` in (7), absorbed by the dyadic estimate (8).

Recall the following details of MESHES §§2–3:

* Besides its own probes for smooth ET periods, one can add reduced-class probes C of modulus `n≤M₀` having total expected pinned envelope `o(1)` in §2 steps 2–5. For a single C an upper bound is

      τ(n)^{O(1)} (log L)^{O(1)} r/n,      r=∏_{t∈{f,g,q}, t|n} t.   (7)

  Indeed use (3) there, `n/φ(n)≤2^{ω(n)}`, and pay for the first-digit pins even if incompatible (fixing one extra digit at q costs at most `q−1` when `q|n`). The constant change above at 25 is harmless. Markov's inequality at step 5 selects one safe path with negligible total probe load on **every** projection; use the same path and fixed digits in both populations.
* The ordered-square minorant and the separate majorant with neighbors deleted for each probe give the transfer in §3 there. On the fixed fibre Q the minorant has mean `≥.98δ` and absolute first moment `≤1.02δ`, where δ is the small-event avoidance probability and `log Q+log(1/δ)≤L^{s₁+o(1)}`. Each cell has modulus at most `Q M₀ D₀` including the fibre, `log D₀≪W₀+L_* log(2N+2)` in the notation of the minorant lemma (here `W₀` is the weighted small-event mass). Its logarithm is `o(log U)` at the clean-scale parameter U of that proof. Thus the prime count before the large-period deletion is `≥X exp(−L^{s₁+o(1)})`. One may omit any of the extra probes using the same fixed fibre and minorant construction, since the total probe bound persists.
* The original smooth ET tail `M₀<n≤p` is negligible compared with this count by MESHES (6), since `ρ−a>s₁`. The small lists and original probes have no prime factors larger than g: the small ET periods are `≤T<g`, the original ET probes are smooth through `f−1`, the D periods are below g and each P period is a product of two integers below g. Here P is the HJ list, not `P_ET`. The fibre modulus Q uses only primes through g and the additional q. The first digits fixed in MESHES §2 step 5 include the claimed common prefix.

### 4.2. Large cost

Take `W=f−1`. For any `m≤W`, §3.1 excludes the short alternative on the surviving population: it would give a successful f-free period `≤1000f⁶<T`, contrary to the enlarged small ET list.

In (3), if `A<f`, the period `4xyh` has only prime factors below f and is `≤f W<T`; it too is excluded by the enlarged small ET list. For

    1≤m≤W,     h|m,     f≤A≤M₀^{1/3},     A=4Gxy,     R=mA+h,

add the simultaneous classes (3) as extra probes at `n=AR≤M₀`. Only `h≡3 mod 4`, `(h,A)=1` need be used. There is at most one class for each choice since `(x,R)=1` and `(A,R)=1`. Discard nonunit classes, which cannot occur for `p>X`.

On an A-dyad `V≤A<2V` the cost by (7), with the pin product r held fixed, is

    ≪ V^{−2+o(1)} r (1+V/r).                                          (8)

Indeed `AR≥mV²`, `∑_{m≤W} τ(m)/m≪log²(2W)`, there are at most `τ₃(A)` splits, and for fixed m,h the requirement `r|A(mA+h)` gives at most eight residues modulo r, since all three pins exceed m. The divisor losses and powers of `log L` are `V^{o(1)}` uniformly as `V≥f/2`. For `r=1,f` this gives `≪V^{−1+o(1)}`. Otherwise let t be the largest prime in r, so `t=g` or q. Then `V≫t/W` since t divides A or R. Thus `r≤t^{1+o(1)}≤V^{1+o(1)}` too, as `log f=o(log g)` and `log g=o(log q)`. This sums to `o(1)` over the dyads and justifies the extra probes.

For `A>M₀^{1/3}`, (3) bounds `A≪W X^{2/3}`. Count integers in each class at cost `O(X/A²+1)` using `R>A`. The total cost by `∑_{A≤Z}τ₃(A)≪Z log²(2Z)` is

    ≪ W² L² (X/M₀^{1/3}+W X^{2/3}) = o(X exp(−L^{s₁+o(1)})),

where the saving follows from `ρ>s₁>a`. Thus the retained primes have `D(p)>W`.

**Actual finite upper bound.** Take `m=h=f`, `x=3,y=2,G=1` in (4). Here `A=24`, `R=25f`. Since `p≡1 mod 24`, `p+f≡0 mod 24`; and `3p+2≡0 mod 25f` by (6) and the extra 25-digit. This supplies a repair at cost f on both populations.

## 5. The double progression can pay at cost three

Use the same construction but **omit** the extra probes of §4.2. Take `m=h=3`, `x=1`, `G=y` in (4), so

    A=4y²,      R=3(4y²+1),      p≡−3 (4y²),       p≡−y (3(4y²+1)).    (9)

Choose `y≡−1 (3)` with `y(4y²+1)` having no prime factor through q and `log y≪log q`. For clarity, write `y=3j−1` with `q^C<j≤2q^C`. There is no root of the product modulo 3, at most one modulo 2 and at most three modulo each larger prime. The CRT lcm counts for squarefree divisors d have density the number of roots divided by d, error `O(3^{ω(d)})`. Mertens gives sieve dimension at most three and surviving product `≫(log q)^{−3}`. Apply the lower fundamental lemma at level `q^{C/2}` for a large fixed C; summed errors are `≪q^{C/2}(log q)^2`. This gives the required y.

The conditions (9) at 4 and 3 are already satisfied. The remaining pins, on `y²(4y²+1)`, are reduced, supported strictly above q, and cost `O(log q)=O(L^e)` in log modulus. Thus one may multiply the §4.1 minorant including its fixed fibre by their indicator: all its cells use disjoint primes from these additional pins. Both moments on the full unit group are multiplied by the same reciprocal totient, and the maximum log cell modulus grows by only `O(L^e)`. This is `o(log U)` and `e<s₁`, so the identical clean-scale Fourier transfer and absolute large-period deletion of MESHES §3 apply with the count in §4.1. We kept the original small digits, including the 25-digit. This is not a claim that one can fix extra digits after applying a prime-count theorem.

Explicitly put `z=(p+y)/[3(4y²+1)]`. The source and lifts are

    (3y²z, 3pyz, −py²)   →    (y²z, pyz, y²),

with signed multiplier +3. The last step changes `−3/y²` to `p/y²` modulo 4; the first two are literal. The lifts still have to be multiplied by `K=3+(p+3)/(4y²)` to get ordinary denominators. This proves `D(p)=3` and completes the theorem. ∎

**Arithmetic checks of (4), not of the asymptotic statements.** At `p=68041`, take `m=h=23`, `x=3,y=2,G=1`: `z=355,K=2859`. At `p=274202041`, take `x=1,y=G=17,m=h=3`: `z=78998,K=237202`, so the last signed term is really changed. These are direct substitutions; no search or minimality at the first example is needed.

**Gap at a prescribed prime.** The extra branch is genuine even at large ET height. To force a hit there one needs divisors `A|p+h` and `mA+h|px+y` tied by `A=4Gxy`, `h|m`; prescribing the first alone leaves precisely the second test. The exclusion of costs `≤f−1` in §4.2 quantifies over *all* mixed-sign sources and all three projected slots, not merely this template. It neither rules out arbitrary cost nor establishes that a given soluble prime even has a finite cost. No implication from the constructed populations to a pointwise lower bound for ES is used.
