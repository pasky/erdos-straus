# LATTICE — the cost of retaining a negative prime in the label

## §0

Result: Infinitely often at soluble hard primes p, **every** static packet retaining the least nonresidue in its label, with product of the two remaining ordinary numerators `≤(log p)^β`, needs `≫log log p` distinct primes `>exp((log p)^κ)` in the static budget, and a prime this large in the label itself (`β+3κ<1`). No height cutoff. The budget requirement holds also on X,Y through `exp((log p)^κ)`. One can mark many negative primes at once (§1).

Label: PROVED relative to the clean scales of [z79 WILD_ES §8](../z79/WILD_ES.md) and [z111 STEER §4](../z111/STEER.md) (Landau–Page, zero-free region, log-free density (7) there and smoothed explicit formula), [z133 BYPASS §9.1 (16)](../z133/BYPASS.md) (restricted divisor mean), fixed-progression PNT, reciprocity, Brun–Titchmarsh, Mertens, the upper-bound sieve and elementary divisor bounds. No GRH or tuples hypothesis. Internal, no priority or effective onset claim.

Scope: A necessary cost at **selected** primes. Static means `p∤4C−1`, including the large static slot when that label exceeds p; labels divisible by p reduce instead to the inverse face. The link is a divisor of the **label**, not a factor of the budget. This is not a failure of ES, nor an exclusion with arbitrary new large prime factors or after dropping all marked primes.

Review: none.

Triage: BARRIER-SCOPED (the [STAND](../z135/STAND.md) launch and all changes retaining a mark).

STATUS delta: none.

## 1. The exit and the obstruction

Fix a prime `p≡1 (8)`. At a label `R≡3 (4)`, positive, take one slot as follows; the two remaining terms must sum to `R/Z` in lowest terms.

|face|range|N|slot|Z|
|---|---|---|---|---|
|S|`p∤R`|`C=(R+1)/4`|`pC`|`pC`|
|X|`R<p`|`(p+R)/4`|`N`|`pN`|
|Y|any|`(pR+1)/4`|`pN`|`N`|

**Actual exit.** It suffices to find coprime positive a,b with `ab|Z`, `R|a+b`. Indeed, take the denominators `g a,g b` with `g=Z(a+b)/(R ab)`. Conversely these are exactly the unit completions by clearing fractions. This is the budget in [VEER §6](../z134/VEER.md), not the generated subgroup.

In STAND notation `R=4de−1`, `C=de`, `RH=du+pv`. Suppose `du=gA`, `v=gB`, `(A,B)=1`, `p∤A`. The remaining positive terms are `gA/(pCH), gB/(CH)`. **Even without primitivity** these are both units in the sense of unit fractions iff

    R | A+pB,                 AB | C.                                (1)

In fact if both denominators after inversion are integral then `R|pC(A+pB)` from the first alone, hence `R|A+pB`. Now `H/g=(A+pB)/R` is integral and coprime to AB, proving (1) both ways. A common factor hitting R does not fund any of R. Reassigning d and e can change A,B, but does not dispense with the second condition. At `g=1` it reads `uv|e`. The theorem below drops even these restrictions on the form of the remaining terms.

**Theorem.** Fix `κ>0, β,γ≥0`, `3κ+β+γ<1`. Choose `0<z<1` and `b>0` such that

    a = κ+(1−κ)z,            3a + β + γ + b log(1/z) < 1.             (2)

There are arbitrarily large primes `p≡1 (840)` with ★ and least quadratic nonresidue `ℓ≍log p`, and sets of `≥(log p)^γ` negative primes `q≍log p` including ℓ, such that the following holds simultaneously whenever R is divisible by **any** of these q. Suppose

    R/Z = y/U + v/V,      (y,U)=(v,V)=1,      yv ≤ (log p)^β,          (3)

all entries positive integers. Put `Y_p=exp((log p)^κ)`.

* On S, `P⁺(R)>Y_p` and N has at least `b log log p` **distinct** prime divisors above `Y_p`, with no upper bound imposed on R.
* On X and Y, for `R≤Y_p`, N has at least `b log log p` distinct prime divisors above `Y_p`.

In particular the S obstruction is not just against short labels or an entirely smooth slot. Even after adjoining any bounded number of primes of unlimited size to a smooth budget, it still holds. A move from STAND's `ℓ|R₀` to `R` with `R₀/(R₀,R)<ℓ` necessarily retains the link. At the original label scale one cannot even force a product saving by a fixed power of ℓ after ordinary reduction. Indeed for any `β<1` take κ sufficiently small and `γ=0`. In the opposite direction, at a prescribed prime and `R=ℓ` or `3ℓ` chosen `3 mod 4`, taking `u` the least positive representative of `−p`, `d=v=1` in the STAND identity always gives product `≤3ℓ` (for large ℓ). This comparison concerns product, not the simultaneous two-sided size or lattice mesh in STAND. We do not use that note's provisional analytic results.

Comparison: [EVERY](../z135/EVERY.md) concerns **all** slots of **all** solutions, one large prime per slot without our link (`κ<1/4`); [BYPASS §§9–10](../z133/BYPASS.md) concerns square residual numerators at a different scale, also without the link. [FERRY §§1–4](../z135/FERRY.md) uses three bins on polynomial-sized labels, including a one-large-bin obstruction on multiples of ℓ. We exploit the mark differently: we count with a penalty for each distinct large prime of N, and switch the free variable on S to keep both the label congruence and the primality sieve even for `R>p`.

Screens: F1, the population requires a negative sign at ℓ, impossible at an odd unit square. F2, the slot and the separate ★ pin use division by four; no assertion for 8/131 or 8/241. F3, p is a prime letter and the sampling is at primes only, not at 4545. F4, no universal claim on any restricted line at 409, 2521 or 3361. The averaging over inputs below is **only to disprove uniform supply** with the stated restrictions, not to infer a solution for a prescribed p.

## 2. Reducing the packet and choosing the population

Write `y=th, v=tj`, `(h,j)=1`, `U=g u, V=g v₀`, `(u,v₀)=1`. Then `t|R`, since `t` is prime to UV. Put `m=R/t`. Clearing gives

    uv₀ | Z,       h v₀ + j u = n m,       g = n Z/(uv₀).             (4)

Indeed `h v₀+j u` is prime to `uv₀`, and `Z` is a unit at m. In particular `(m,hj)=1`. All costs use `t² h j≤H`, where on a large dyad `P<p≤2P` we put

    L=log P,       H=⌊(log(2P))^β⌋,       Y=exp((log(2P))^κ).

We can use Y throughout in place of `Y_p`. Slightly increase b in (2) to pass from `log L` to `log log p`. The number of triples `t,h,j`, **even weighted by t**, is `≤H(1+log H)^2` by harmonic summation.

On S if `p∤uv₀`, put `A=v₀,B=u, ABD=C`. Orient so `h A≥j B`. Then

    nBD ≤ (2/3) th,          (4nBD−th) A = tj B+n.

The first follows from `R≥3ABD`. Hence there are at most `L^{β+o(1)}` possible R of this kind **over all p**. Enumerate `n,B,D,t,j` with product `≤H`, then a divisor of `tj B+n` giving A and h. R is polynomially bounded in H. This will allow us to delete every possible mark for this case. It is important not to infer a residue restriction on p when p disappears from (4).

Otherwise on S orient `u=pB,v₀=A`, `C=ABD` (also if p divides C). Now

    nR = th A + ptj B,       g=nD,       (nD,thj)=(A,tj)=(B,th)=1.   (5)

The coprimalities follow from reduction in (3). On X,Y we use (4) in §6.

**Population.** Use arbitrarily large clean scales `U₀` with `P=U₀^J` for a sufficiently large fixed J, by STEER §4. For every modulus `d≤U₀` each reduced class contains `≫P/(φ(d)L)` primes on the dyad: the sum of absolute errors of the smooth prime-log sums over primitive characters of conductor through `U₀` is below `IP/5` for the fixed bump of integral I. Each character modulo d induces from a distinct primitive one and primes in the bump are larger than d. Choose a small constant η so that

    I₀=[ηL,2ηL],        W=840 ∏_{7<r≤2ηL} r ≤ min(P^.0001,U₀^.5),

with prime indices. By PNT there are `≫L/log L` candidate prime marks q in `I₀`. Choose a set of `⌈2 L^γ⌉` of them, avoiding all prime divisors of the p-independent labels above; one further deletion by averaging over the candidates is made in §6 **before** the choice. Prescribe `p≡1 mod 840`, positive symbols `(p/r)` from `7<r<ℓ` and negative from ℓ to `2ηL`, where ℓ is the least mark. This gives exactly the desired least nonresidue by reciprocity. Put `Δ=2^(−#{7<r≤2ηL prime})`.

In this profile `≫ΔP/L` primes have ★. Indeed as in [STEEP §2](../z135/STEEP.md) require some `f≡3 (4)` prime in `(L²,L⁴]` dividing `p+1`. Summing the lower bound above over f and profile classes gives `≫ΔP/L` incidences by fixed-AP PNT. The second moment is `O(ΔP/L)` by Brun–Titchmarsh with W and at most two such primes, so use Cauchy. For ★ use `p=4·1·B·J′−1−B`, `B=(p+1)/f`, `J′=(f+1)/4`.

Measure costs in units of `ΔP/L`. A further class modulo `d≤P^.9` costs

    ≪ L^{o(1)} F(d)/d,       F(d)=2^#{r|d prime : r≤2ηL}.              (6)

Use Brun–Titchmarsh on `[W,d]`, losing at most `O(F(d))` on common coordinates and `d/φ(d)≪log L`. All upper estimates below are uniform in the initial sign choices.

## 3. Estimates for a free variable

Write `w_M(d)=z^#{r|d prime : r>Y, r∤M}` and `w=w₁`. We count with weight `w(N)`; a bad budget in §1 costs at most a factor `L^{b log(1/z)}` to remove the weight. All implied constants may depend on the fixed parameters. Define

    T(X) = min(1,(log Y / log(2X))^(1−z)).

Thus `T(P^c)≍L^{a−1}` for fixed c>0. With `τ_j` the j-fold divisor function, Mertens and the Euler product give, for fixed `j,k≥1`, `1≤X≤P^{O(1)}`,

    ∑_{d≤X} τ_j(d) w(d) F(d)^k/d ≪ (log L)^{O_{j,k}(1)} (T(X) log(2X))^j. (7)

Indeed the first-order Euler coefficient is j at primes between `2ηL` and Y, and jz beyond Y. The F factor changes only primes through `2ηL`. We use the same estimate without w with `T=1`.

**Sieve rule.** On an integer interval of length V with `X^c≤V≤P^{O(1)}`, c fixed positive, use at most two nonconstant integral affine forms `l_i` with distinct rational zeros, and weight `w_M(∏l_i)` (use absolute values, omitting zeros). All coefficients and `1≤M` are polynomially bounded in P. For d forms the sum is

    ≪ V T(X)^d.                                                      (8)

If `V≥P^.07`, also require an affine `p=αk+λ` in the variable k to be a prime on our dyad and profile, `α≠0`, with zero distinct from those of the other forms. We may additionally require k in at most two classes modulo a mark q. Then the sum is

    ≪ Δ F(|α|) V L^{−1+d(a−1)+o(1)} / q,                             (9)

omitting `/q` without that requirement. The o(1) here can be taken to cost powers of `log L`.

For (9) first fix k modulo W. At a prime not dividing α, p runs through all classes, so the surviving fraction is `≪Δ F(|α|)/q` (or without `/q`), by dropping the single sign at q and allowing for all primes dividing α. The resulting progressions have length at least `P^.06`. In (8) use the original interval. Apply the ordinary upper-bound sieve on each interval of length V′ thus obtained, through `(V′)^c₀` for a sufficiently small fixed `c₀>0`. In (9) always forbid the root of p at primes above `2ηL` not dividing α. At each prime above Y independently forbid the d roots of the other forms with probability `1−z`, except at factors of M, leading coefficients or pairwise determinants with each other or p. Their total exceptional reciprocal mass is `O(L/Y)` (including only primes above Y). The resulting expected survival majorizes the desired weight. For each choice of deletions the sieve costs `≪ V′ ∏(1−ρ(r)/r)` for `ρ(r)≤3` forbidden classes: the local upper dimension-three bound is uniform by Mertens, and at level `(V′)^{1/2}` the squarefree remainder `≤3^{ω(e)}` sums to `O((V′)^{1/2} (log(2V′))^{O(1)})`, absorbed for large V′. Taking expectations gives the factor `≪T(X)^d` in (8) by Mertens. In (9) the extra prime factor costs `≪(log L)/L` (the lost primes above `2ηL` dividing α have bounded reciprocal sum), and the other forms cost `≪L^{d(a−1)}`. This proves both estimates including when no weight prime is sieved.

**Progressions and harmless factors.** For any fixed `k≥1, 0<δ<1` there is a constant K such that

    F(d)^k ≪ ∑_{e|d, e≤d^δ, e squarefree, P⁺(e)≤2ηL} K^{ω(e)}.      (10)

Take all subsets of the smallest `⌊δ log₂ F(d)⌋` primes counted by F, with base-two logarithm here, and choose K large. Their product is at most `d^δ`. This is the short-divisor device of FERRY §2. For `m≤Y` and unit class j modulo m, it gives

    ∑_{Y^10<u≤P^3, u≡j mod m} w_M(u) F(u)/u ≪ L^{a+o(1)}/m.            (11)

On `u∼X` expand (10) with `δ=.1`, count the progressions of step `em` by (8), and use `∑ K^{ω(e)}/e≪(log L)^{O(1)}` over the indicated squarefree small-prime products. The dyadic sum of `T(X)` is `O(L^a)`.

We detail two other moment conventions for §5. Under harmonic weights `1/(u v w′)` on triples through `P^3`, any fixed positive power of `F(u v w′)` or of `F(|4u v w′−th|)` off zero has integral `≤L^{3+o(1)}`. For the latter, on dyads with largest scale `X≤L^{10}` use the ordinary divisor bound. Otherwise use (10) with δ small enough that `e≤X`, summing first over the largest variable. For fixed e the number of roots modulo e is at most `(e,th)` by the linear congruence. The extra Euler cost at primes of th is `≤(1+K)^{ω(th)}=L^{o(1)}`. Summing dyads proves the claim. Under weight `τ(n+th A)/(nA)` on pairs `n,A≤P^3`, any fixed power of `F(n A)` similarly has integral `≤L^{O(1)}` with the exponent independent of the power. Use Cauchy, (7) without w, and `τ^2≤τ₄`. For largest dyadic scale `X>L^{10}`, the three smallest factors in a four-fold split of `n+th A` have product `e≤X`. Sum `τ₃(e)(e,th)/e` through X as above (the gcd loss is at most a divisor power of th by expanding the gcd over its divisors). Smaller X again uses the divisor bound. Consequently any such F multiplier can be dropped from a sum of weights between zero and one on these measures at cost `L^ε` for arbitrary fixed ε>0 in an exponent upper bound: use Hölder with a sufficiently high fixed moment. We denote arbitrary such losses by `L^{o(1)}`. The pair assertion includes summing over divisors of `n+th A` separately.

## 4. Static labels up to `P^.9`

Fix a mark q. We show that, in §2 units, the total weighted cost for (5) here is

    ≤ L^{β+3a+o(1)}/q.                                                (12)

For fixed `t,h,j,A,B,D`, (5) specifies one class of p modulo `m=R/t`, since `(m,jB)=1`. By (6), and summing t with its weight, it suffices to show

    ∑_{R≤P^.9, q|R, R=4C−1} F(R) τ₃(C) w(C)/R ≤ L^{3a+o(1)}/q.

For `R≤L^{20}` this is harmonic summation over multiples of q and the ordinary divisor bound. Otherwise on `R∼X` expand F as in (10), `e≤(2X)^.1`. In each ordered split take a largest factor D, so `D≳X^{1/3}`. With A,B fixed, D is in one unit class modulo `[q,e]` by `4ABD≡1`. Use (8) with `M=AB` on an interval of size `O(X/(AB[q,e]))` in the progression parameter, taking an enclosing interval of comparable length. This length exceeds a fixed power of X since `q≤X^.06`. The resulting cost is

    ≪ T(X) ∑_{AB≤2X} w(AB)/(AB) · ∑_e K^{ω(e)}/[q,e]
    ≪ (log L)^{O(1)} T(X)^3 log²(2X)/q

by (7); the possibly shared q costs just a bounded Euler factor. Summing the dyads gives (12), since above Y the logarithmic summand is proportional to `(log X)^{3z−1}`.

For the separate assertion `P⁺(R)>Y`, choose `κ′>κ` with `β+γ+3κ′<1`. Up to `exp(L^{κ′})` the preceding argument without w gives `≤L^{β+3κ′+o(1)}/q`. Above that cutoff, even dropping `q|R`, the sum on Y-smooth R is smaller than every inverse power of L. Indeed the harmonic mass of those R is `≪L^{O(1)} exp(−L^{κ′}/log Y)` by Rankin at `1/log Y` and Mertens. The harmonic second moment of `F(R)τ₃(C)` through `P^.9` costs only log powers by Cauchy and ordinary divisor moments on R and C separately. This proves the required small-label assertions.
