# LATTICE — the cost of retaining a negative prime in the label

## §0

Result: For fixed `κ>0, β,γ≥0, 3κ+β+γ<1`, infinitely often at soluble hard primes p, **every** static packet retaining any §1 mark (including the least nonresidue ℓ) with product of the two reduced ordinary numerators `≤(log p)^β` needs `≥b log log p` distinct primes above `Y_p=exp((log p)^κ)` in its budget, and a prime above `Y_p` in its label, with b as in (2). No such marked packet at all on S through `exp(L^{κ′})` for fixed `κ<κ′<(1−β−γ)/3`, `L=log P, P<p≤2P`. No imposed height cutoff: `R≤P^{2+o(1)}` is automatic; §5 covers the range above `P^.9`, including `R>p`. The budget requirement holds on X,Y through `Y_p`, even on the spent ratio through `exp((log p)^(κ/2))`. On the **same** inputs both moving faces pay at the least admissible multiple of ℓ; for fixed `0<ε<1` there is `δ=δ(ε)>0` such that every odd `R₀≥1` and `d≥1` with `(R₀,d)=1, R₀d≤(log p)^{2−ε}` admits a prime multiplier `p^δ<r<p^{3δ}` paying on S at `R₀r` with coefficient d (§7).

Label: PROVED rel. the clean scales of [z79 WILD_ES §8](../z79/WILD_ES.md) and [z111 STEER §4](../z111/STEER.md) (Landau–Page, zero-free region, log-free density (7) there and smoothed explicit formula), [z133 BYPASS §9.1 (16)](../z133/BYPASS.md) (restricted divisor mean), fixed-progression PNT, reciprocity, Brun–Titchmarsh, Mertens, the upper-bound sieve and elementary divisor bounds; §7 additionally Bombieri–Vinogradov and Siegel–Walfisz. No GRH or tuples hypothesis. Internal review only: WILD_ES, STEER, BYPASS and the cited MESHES, FERRY and STEEP arguments are internal notes, not published theorems. No priority or effective onset claim.

Scope: A necessary cost at **selected** primes. Static means `p∤4C−1`, including the large static slot when that label exceeds p; labels divisible by p reduce instead to the inverse face. The link is a divisor of the **label**, not a factor of the budget. The selected primes are already ES-soluble by the explicit ★ identity in §2. This is a barrier to a method, not a failure of ES, nor an exclusion with arbitrary new large prime factors or after dropping all marked primes.

Review: Independent hostile cross-lab Opus [A](../../data/z136/xreview/REVIEW_LATTICE_OPUS.md) `262e83ead` and [B](../../data/z136/xreview/REVIEW_LATTICE_OPUSB.md) `6b09f1466`, both ACCEPT-WITH-FIXES on `3b6720631`. Both hand-audited §§1–8 including the STAND size interface, all §5 switches, §6 spent products, §7 static BV/CRT moments and moving sieve, tails and word counts. A replayed 311 tests of (1), 2,152 S and 1,944 moving decompositions, symbolic identities, a planted static payment and equal-support joint counts. B replayed 22,116 tests of (1), 1,214 packets, a static example, a small moving miss and §7 margins. No asymptotic-scale numerics, reproof of the clean-scale or BYPASS inputs, full sieve-uniformity or BV/Siegel–Walfisz audit, or priority check. These clarifications not separately re-audited.

Triage: BARRIER-SCOPED (the [STAND](../z135/STAND.md) launch and all changes retaining a mark).

STATUS delta: none.

## 1. The exit and the obstruction

Fix a prime `p≡1 (8)`. Here ★ means `p=4uBC−u−B` in positive integers ([FRONTIER §2.1](../../FRONTIER.md)). At a label `R≡3 (4)`, positive, take one slot as follows; the two remaining terms must sum to `R/Z` in lowest terms.

|face|range|N|slot|Z|
|---|---|---|---|---|
|S|`p∤R`|`C=(R+1)/4`|`pC`|`pC`|
|X|`R<p`|`(p+R)/4`|`N`|`pN`|
|Y|any|`(pR+1)/4`|`pN`|`N`|

**Actual exit.** It suffices to find coprime positive a,b with `ab|Z`, `R|a+b`. Indeed, take the denominators `g a,g b` with `g=Z(a+b)/(R ab)`. Conversely these are exactly the unit completions by clearing fractions. This is the budget in [VEER §6](../z134/VEER.md), not the generated subgroup.

On S, in STAND notation `R=4de−1`, `C=de`, `Rh₀=du+pv`. Suppose `du=gA`, `v=gB`, `(A,B)=1`, `p∤A`. The remaining positive terms are `gA/(pC h₀), gB/(C h₀)`. **Even without primitivity** these are both units in the sense of unit fractions iff

    R | A+pB,                 AB | C.                                (1)

In fact if both denominators after inversion are integral then `R|pC(A+pB)` from the first alone, hence `R|A+pB`. Now `h₀/g=(A+pB)/R` is integral and coprime to AB, proving (1) both ways. A common factor hitting R does not fund any of R. Reassigning d and e can change A,B, but does not dispense with the second condition. At `g=1` it reads `uv|e`. The theorem below drops even these restrictions on the form of the remaining terms.

**Theorem.** Fix `κ>0, β,γ≥0`, `3κ+β+γ<1`. Choose `0<z<1` and `b>0` such that

    a = κ+(1−κ)z,            3a + β + γ + b log(1/z) < 1.             (2)

Fix also `κ<κ′<(1−β−γ)/3` and `0<ε<1` before choosing the primes. There are arbitrarily large dyads `P<p≤2P` containing primes `p≡1 (840)` with ★ and least quadratic nonresidue `ℓ≍log p`, and sets of `≥(log p)^γ` primes `q≍log p` with `(q/p)=−1` including ℓ, such that the following holds simultaneously whenever R is divisible by **any** of these q. Suppose

    R/Z = y/U + v/V,      (y,U)=(v,V)=1,      yv ≤ (log p)^β,          (3)

all entries positive integers. Put `Y_p=exp((log p)^κ)`.

* On S, `P⁺(R)>Y_p` and N has at least `b log log p` **distinct** prime divisors above `Y_p`, with no upper bound imposed on R (`R≤P^{2+o(1)}` is automatic by §§2,5). In fact no such packet exists for marked `R≤exp((log P)^{κ′})`.
* On X and Y, for `R≤Y_p`, N has at least `b log log p` distinct prime divisors above `Y_p`. Through `R≤exp((log p)^(κ/2))` this holds even for **each** of `AB,AD,BD` in the split (19) below. In particular already the product AB spent in the reduced denominator ratio, excluding the p-letter, needs that many.

**Nonvacuity on the same inputs.** At `R=ℓ` if `ℓ≡3 mod 4`, `R=3ℓ` otherwise, **each** of X,Y has `≫(log p)^.04` ordinary unit completions up to interchange, coming from nonzero signed words on primes in §7's interval I, with `ab|N` in the exit rule (thus `p∤ab`). For the fixed ε we may simultaneously require this: for every odd `R₀≥1` and `d≥1` with `(R₀,d)=1`, `R₀ d≤(log p)^{2−ε}`, there are

    ≫_ε (log p)^2 φ(R₀)φ(d)/(R₀ d)²

distinct prime multipliers r with `p^δ<r<p^{3δ}` for a fixed `δ=δ(ε)>0`, such that `R=R₀r=4de−1<p` and **(1) pays primitively**, `g=1, uv|e`. No need to assume `R₀` prime or itself a full admissible label. This includes every STAND launch satisfying that note's (2) and its §2 coefficient bound (take e.g. `ε=1/3` here), in particular the linked ones. It keeps d, not e or the old vector. When a mark divides `R₀`, just **one** new prime in the label can thus work despite the necessary **many** new primes in the budget.

In particular the S obstruction is not just against short labels or an entirely smooth slot. Even after adjoining any bounded number of primes of unlimited size to a smooth budget, it still holds. A move from STAND's `ℓ|R₀` to `R` with `R₀/(R₀,R)<ℓ` necessarily retains the link. At the original label scale one cannot even force a product saving by a fixed power of ℓ after ordinary reduction. Indeed for any `β<1` take κ sufficiently small and `γ=0`. In the opposite direction, at a prescribed prime and `R=ℓ` or `3ℓ` chosen `3 mod 4`, taking `u` the least positive representative of `−p`, `d=v=1` in the STAND identity always gives product `≤3ℓ` (for large ℓ). This comparison concerns product, not the simultaneous two-sided size or lattice mesh in STAND. We do not use that note's provisional analytic results.

Comparison: [EVERY](../z135/EVERY.md) concerns **all** slots of **all** solutions, one large prime per slot without our link (`κ<1/4`); [BYPASS §§9–10](../z133/BYPASS.md) concerns square residual numerators at a different scale, also without the link. [FERRY §§1–4](../z135/FERRY.md) uses three bins on polynomial-sized labels, including a one-large-bin obstruction on multiples of ℓ. We exploit the mark differently: we count with a penalty for each distinct large prime of N, and switch the free variable on S to keep both the label congruence and the primality sieve even for `R>p`.

Screens: F1, the population requires a negative sign at ℓ, impossible at an odd unit square. F2, the slot and the separate ★ pin use division by four; no assertion for 8/131 or 8/241. F3, p is a prime letter and the sampling is at primes only, not at 4545. F4, no universal claim on any restricted line at 409, 2521 or 3361. The averaging over inputs below is only to construct examples and disprove uniform supply with the stated restrictions, not to infer a solution for a prescribed p.

## 2. Reducing the packet and choosing the population

Write `y=th, v=tj`, `(h,j)=1`, `U=g u, V=g v₀`, `(u,v₀)=1`. Then `t|R`, since `t` is prime to UV. Put `m=R/t`. Clearing gives

    uv₀ | Z,       h v₀ + j u = n m,       g = n Z/(uv₀).             (4)

Indeed `h v₀+j u` is prime to `uv₀`, and `Z` is a unit at m. In particular `(m,hj)=1`. All costs use `t² h j≤H`, where on a large dyad `P<p≤2P` we put

    L=log P,       H=⌊(log(2P))^β⌋,       Y=exp((log(2P))^κ).

We can use Y throughout in place of `Y_p` (numerical cutoffs X,Y in estimates are distinct from the face names). Slightly increase b in (2) to pass from `log L` to `log log p`; we can even discard p itself from the prime count if it occurs in C. The number of triples `t,h,j`, **even weighted by t**, is `≤H(1+log H)^2` by harmonic summation.

On S if `p∤uv₀`, put `A=v₀,B=u, ABD=C`. Orient so `h A≥j B`. Then

    nBD ≤ (2/3) th,          (4nBD−th) A = tj B+n.

The first follows from `R≥3ABD`. Hence there are at most `L^{β+o(1)}` possible R of this kind **over all p**. Enumerate `n,B,D,t,j` with product `≤H`, then a divisor of `tj B+n` giving A and h. R is polynomially bounded in H. This will allow us to delete every possible mark for this case. It is important not to infer a residue restriction on p when p disappears from (4).

Otherwise on S orient `u=pB,v₀=A`, `C=ABD` (also if p divides C). Now

    nR = th A + ptj B,       g=nD,       (nD,thj)=(A,tj)=(B,th)=1.   (5)

The coprimalities follow from reduction in (3). On X,Y we use (4) in §6.

**Population.** Use arbitrarily large clean scales `U₀` with `P=U₀^{J₀}` for a sufficiently large fixed J₀, by STEER §4. For every modulus `d≤U₀` each reduced class contains `≫P/(φ(d)L)` primes on the dyad: the sum of absolute errors of the smooth prime-log sums over primitive characters of conductor through `U₀` is below `I_* P/5` for the fixed bump of integral `I_*`. Each character modulo d induces from a distinct primitive one and primes in the bump are larger than d. Choose a small constant η so that

    I₀=[ηL,2ηL],        W=840 ∏_{7<r≤2ηL} r ≤ min(P^.0001,U₀^.5),

with prime indices. By PNT there are `≫L/log L` candidate prime marks q in `I₀`. Choose a set of `⌈2 L^γ⌉` of them, avoiding all prime divisors of the p-independent labels above; one further deletion by averaging over the candidates is made in §6 **before** the choice. Prescribe `p≡1 mod 840`, positive symbols `(p/r)` from `7<r<ℓ` and negative from ℓ to `2ηL`, where ℓ is the least mark. This gives exactly the desired least nonresidue by reciprocity. Put `Δ=2^(−#{7<r≤2ηL prime})`.

In this profile `≫ΔP/L` primes have ★. As in [STEEP §2](../z135/STEEP.md) require some `f≡3 (4)` prime in `(L²,L⁴]` dividing `p+1`, but here the clean-scale bound replaces GRH. Summing that lower bound over f and profile classes modulo `Wf` gives `≫ΔP/L` incidences by fixed-AP PNT. For the second moment sum over pairs `f₁,f₂` by Brun–Titchmarsh modulo `W[f₁,f₂]` (lcm, including the diagonal), giving `O(ΔP/L)`, then use Cauchy. With `B=(p+1)/f`, `J′=(f+1)/4` the selected primes already have an ES solution:

    p = 4·1·B·J′−1−B,              4/p = 1/(BJ′)+1/(pJ′)+1/(pBJ′).

Measure costs in units of `ΔP/L`. A further class modulo `d≤P^.9` costs

    ≪ L^{o(1)} F(d)/d,       F(d)=2^#{r|d prime : r≤2ηL}.              (6)

Use Brun–Titchmarsh on `[W,d]`, losing at most `O(F(d))` on common coordinates and `d/φ(d)≪log L`. All upper estimates below are uniform in the initial sign choices.

## 3. Estimates for a free variable

Write `w_M(d)=z^#{r|d prime : r>Y, r∤M}` and `w=w₁`. We count with weight `w(N)`; a bad budget in §1 costs at most a factor `L^{b log(1/z)}` to remove the weight. All implied constants may depend on the fixed parameters. Define

    T(X) = min(1,(log Y / log(2X))^(1−z)).

Thus `T(P^c)≍L^{a−1}` for fixed c>0. With `τ_j` the j-fold divisor function, Mertens and the Euler product give, for fixed `j,k≥1`, `1≤X≤P^{O(1)}`,

    ∑_{d≤X} τ_j(d) w(d) F(d)^k/d ≪ (log L)^{O_{j,k}(1)} (T(X) log(2X))^j. (7)

Indeed the first-order Euler coefficient is j at primes between `2ηL` and Y, and jz beyond Y. The F factor changes only primes through `2ηL`. We use the same estimate without w with `T=1`.

**Sieve rule.** On an integer interval of length V with `X^c≤V≤P^{O(1)}`, c fixed positive, use at most two nonconstant integral affine forms `l_i` with distinct rational zeros, and weight `w_M(∏l_i)` (use absolute values, omitting zeros). All coefficients and `1≤M` are polynomially bounded in P. For ν forms the sum is

    ≪ V T(X)^ν.                                                      (8)

If `V≥P^.07`, also require an affine `p=αk+λ` in the variable k to be a prime on our dyad and profile, `α≠0`, with zero distinct from those of the other forms. We may additionally require k in at most two classes modulo a mark q. Then the sum is

    ≪ Δ F(|α|) V L^{−1+ν(a−1)+o(1)} / q,                             (9)

omitting `/q` without that requirement. The o(1) here can be taken to cost powers of `log L`.

For (9) first fix k modulo W. At a prime not dividing α, p runs through all classes, so the surviving fraction is `≪Δ F(|α|)/q` (or without `/q`), by dropping the single sign at q and allowing for all primes dividing α. The resulting progressions have length at least `P^.06`. In (8) use the original interval. Apply the dimension-three upper-bound fundamental lemma of sieve theory (arbitrary sifting sets) on each interval of length V′ thus obtained, through `(V′)^c₀` for a sufficiently small fixed `c₀>0`. In (9) always forbid the root of p at primes above `2ηL` not dividing α. At each prime above Y independently forbid the ν roots of the other forms with probability `1−z`, except at factors of M, leading coefficients or pairwise determinants with each other or p. Their total exceptional reciprocal mass is `O(L/Y)` (including only primes above Y). The resulting expected survival majorizes the desired weight. For each choice of deletions the sieve costs `≪ V′ ∏(1−ρ(r)/r)` for `ρ(r)≤3` forbidden classes: the local upper dimension-three bound is uniform by Mertens, and at level `(V′)^{1/2}` the squarefree remainder `≤3^{ω(e)}` sums to `O((V′)^{1/2} (log(2V′))^{O(1)})`, absorbed for large V′. Taking expectations gives the factor `≪T(X)^ν` in (8) by Mertens. In (9) the extra prime factor costs `≪(log L)/L` (the lost primes above `2ηL` dividing α have bounded reciprocal sum), and the other forms cost `≪L^{ν(a−1)}`. This proves both estimates including when no weight prime is sieved.

**Progressions and harmless factors.** For any fixed `k≥1, 0<δ<1` there is a constant K such that

    F(d)^k ≪ ∑_{e|d, e≤d^δ, e squarefree, P⁺(e)≤2ηL} K^{ω(e)}.      (10)

Take all subsets of the smallest `⌊δ log₂ F(d)⌋` primes counted by F, with base-two logarithm here, and choose K large. Their product is at most `d^δ`. This is the short-divisor device of FERRY §2. For `m≤Y` and unit class λ modulo m, it gives

    ∑_{Y^10<u≤P^3, u≡λ mod m} w_M(u) F(u)/u ≪ L^{a+o(1)}/m.            (11)

On `u∼X` expand (10) with `δ=.1`, count the progressions of step `em` by (8), and use `∑ K^{ω(e)}/e≪(log L)^{O(1)}` over the indicated squarefree small-prime products. The dyadic sum of `T(X)` is `O(L^a)`.

We detail two other moment conventions for §5. Under harmonic weights `1/(u v w′)` on triples through `P^3`, any fixed positive power of `F(u v w′)` or of `F(|4u v w′−th|)` off zero has integral `≤L^{3+o(1)}`. For the latter, on dyads with largest scale `X≤L^{10}` use the ordinary divisor bound. Otherwise use (10) with δ small enough that `e≤X`, summing first over the largest variable. For fixed e the number of roots modulo e is at most `(e,th)` by the linear congruence. The extra Euler cost at primes of th is `≤(1+K)^{ω(th)}=L^{o(1)}`. Summing dyads proves the claim. Under weight `τ(n+th A)/(nA)` on pairs `n,A≤P^3`, any fixed power of `F(n A)` similarly has integral `≤L^{O(1)}` with the exponent independent of the power. Use Cauchy, (7) without w, and `τ^2≤τ₄`. For largest dyadic scale `X>L^{10}`, the three smallest factors in a four-fold split of `n+th A` have product `e≤X`. Sum `τ₃(e)(e,th)/e` through X as above (the gcd loss is at most a divisor power of th by expanding the gcd over its divisors). Smaller X again uses the divisor bound. Consequently any such F multiplier can be dropped from a sum of weights between zero and one on these measures at cost `L^ε` for arbitrary fixed ε>0 in an exponent upper bound: use Hölder with a sufficiently high fixed moment. We denote arbitrary such losses by `L^{o(1)}`. The pair assertion includes summing over divisors of `n+th A` separately.

## 4. Static labels up to `P^.9`

Fix a mark q. We show that, in §2 units, the total weighted cost for (5) here is

    ≤ L^{β+3a+o(1)}/q.                                                (12)

For fixed `t,h,j,A,B,D`, (5) specifies one class of p modulo `m=R/t`, since `(m,jB)=1`. By (6), and summing t with its weight, it suffices to show

    ∑_{R≤P^.9, q|R, R=4C−1} F(R) τ₃(C) w(C)/R ≤ L^{3a+o(1)}/q.

For `R≤L^{20}` this is harmonic summation over multiples of q and the ordinary divisor bound. Otherwise on `R∼X` expand F as in (10), `e≤(2X)^.1`. In each ordered split relabel a largest factor as D, so `D≫X^{1/3}`. With A,B fixed, D is in one unit class modulo `[q,e]` by `4ABD≡1`. Use (8) with `M=AB` on an interval of size `O(X/(AB[q,e]))` in the progression parameter, taking an enclosing interval of comparable length. This length exceeds a fixed power of X since `q≤X^.06`. The resulting cost is

    ≪ T(X) ∑_{AB≤2X} w(AB)/(AB) · ∑_e K^{ω(e)}/[q,e]
    ≪ (log L)^{O(1)} T(X)^3 log²(2X)/q

by (7); the possibly shared q costs just a bounded Euler factor. Summing the dyads gives (12), since above Y the logarithmic summand is proportional to `(log X)^{3z−1}`.

For the separate assertion `P⁺(R)>Y`, use the fixed κ′ from §1. Up to `exp(L^{κ′})` the preceding argument without w gives `≤L^{β+3κ′+o(1)}/q`. Above that cutoff, even dropping `q|R`, the sum on Y-smooth R is smaller than every inverse power of L. Indeed the harmonic mass of those R is `≪L^{O(1)} exp(−L^{κ′}/log Y)` by Rankin at `1/log Y` and Mertens. The harmonic second moment of `F(R)τ₃(C)` through `P^.9` costs only log powers by Cauchy and ordinary divisor moments on R and C separately. This proves the required small-label assertions.

## 5. All larger static labels: switch before sieving

We prove (12) also for `R>P^.9`, and show that the cost here for Y-smooth R without w is negligible. The direct bound by a class modulo R may be useless: R can exceed p. Keep q and `t,h,j` fixed. Write (5) as

    sB = n+th A,                 4nAD = ptj+s.                        (13)

All variables are positive integers: reducing (5) modulo B gives the first divisibility. In each count use an **enclosing** interval for the indicated free progression, of length comparable to the displayed upper scale; zero values of auxiliary forms can be discarded. All variables below are `≤P^3` for large P by the displayed bounds and (13). We use (9) with the extra q condition; the roots and the separate smooth-label estimate are checked at the end of the section.

**Case 1: `th A≥ptj B`.** Here `nBD≤(2/3)th` as in §2. Put `E=4nBD−th>0`. We have

    E A = ptj B+n,              (E,tj B)=1.

Any common prime would divide n and hence not tj, and `(E,B)=(th,B)=1`. Thus A lies in one class modulo `tj B`, with parameter interval of length `≍P/E` and p slope E. Apply (9) even without a weight. The sum of `F(E)/E` over all `n,B,D` here is `L^{o(1)}`: group by `E≤3H`, costing at most `τ₃((E+th)/4)` choices for integral argument. The resulting cost is `≤L^{o(1)}/q` in §2 units.

In the other cases `ptj B>th A`, so

    P tj/4 ≤ n A D ≪ P tj.                                           (14)

This gives `B≤n+th A≪PH²` and `AD≪PH` by (13)–(14), hence `R≪P²H³`. In Case 1, `A≤ptjB+n≪PH²` and `BD≤H`, giving `R≪PH³`; §2 already bounds the p-independent labels. Thus the automatic static height bound needs no assumption on R.

Also `(s,th)=1` and `(s,tj)=(4,tj)` by (5), (13).

**Case 2: `D≥P^.1`.** Fix n,A and `s|n+th A`, hence B. Use D in the class given by (13) with step `tj/(4,tj)` since `(nA,tj)=1`. The parameter length is `≍P/(nA)≥P^{.09}` up to absolute constants, by (14). The p slope divides `4nA`. Use weight `w(AB) w_{AB}(D)`. The zero of p is not at `D=0` since `s>0`. Thus (9) gives cost

    ≤ (L^{a−1+o(1)}/q) ∑_{n,A≤P³} F(nA)/(nA) ∑_{B|n+th A, (n,th)=1} w(AB).     (15)

The sum costs `≤L^{1+2a+o(1)}`. Drop F by §3. For `n≥th A`, fixing A on each n-dyad of size X gives `B≤4X` and `O(X/B)` choices of n, so two weighted harmonic sums and the n-dyads suffice, by (7). For `n<th A`, fix n and put `A∼X`. We claim a bound

    ∑_{A∼X} ∑_{B|n+th A, (n,th)=1} w(AB) ≪ X T(X)^2 log(2X)          (16)

for `X>L^{10}`, counting only terms with `(sB,th)=1` as required in (5),(13). For `X≤L^{10}` the bound `X L^{o(1)}` suffices, by the divisor bound since `n≤2th X`. To prove (16), one of B and s is at most `2√(th X)`. For small B, take its weight and sum `w_B(A)` over A in its single class modulo B by (8), getting `≪X T(X)/B` before `w(B)`. Sum B by (7) with no F (so no `log L` loss). For small s, use the class modulo s, and (8) on the two forms `A,(n+th A)/s` with different zeros. This costs `≪X T(X)^2/s`. Both progression lengths exceed `X^.3` for large P. This proves (16). Summing harmonically over the A-dyads gives `O(L^{2a})`, and over n costs `O(L)`, as claimed. In particular (15) is `≤L^{3a+o(1)}/q`.

**Case 3: `D<P^.1`, `n≥th A`.** Then `n≫P^.45` by (14), and `s≪P^.1 H` since `ABD>P^.9/4`, `sB≤2n`. Fix A,D,s and vary n. Require

    n≡−th A mod s,             4nAD≡s mod tj.

Thus the step is `s tj/(4s,tj)` with `(4s,tj)≤16` by (13) and `(AD,tj)=1`. The length is `≍P/(sAD)≥P^.25` up to constants. The p slope divides `4sAD`. Use weight `w(AD) w_{AD}(B)` for `B=(n+th A)/s`; at its zero `4nAD−s<0`. We get the same cost as (15) with harmonic variables s,A,D, weight `w(AD)` and multiplier `F(sAD)`. Two weighted harmonic sums and one unweighted one give `≤L^{3a+o(1)}/q` including the sieve by (7) and §3.

**Case 4: `D<P^.1`, `n<th A`.** Here `A≥P^.44` for large P. Either B or s is at most `√(2th A)`. Fix n,D and this small member.

* For small B use the progression for A of Case 1, same `E=4nBD−th`. By (13), `EA=ptjB+n` and `n/(ptjB)=o(1)` by (14) and `A≥P^.44`. Thus `E≍nBD`, the length `≍P/(nBD)` exceeds `P^.19`, and the p slope is E. Use `w(BD) w_{BD}(A)`. Again the zero of p is not at `A=0`. With n,D,B harmonic, drop `F(E)` by §3. The estimate is `≤L^{a−1+o(1)} L^{1+2a}/q`.
* For small s use the class `th A≡−n mod s` and then `4nAD≡s mod tj`. As in Case 3 the step is `s tj/(4s,tj)`, the length `≍P/(s n D)` exceeds `P^.19`, and the p slope divides `4snD`. Use `w(D) w_D(AB)` with **two** varying forms A and `B=(n+th A)/s`. Their zeros are distinct and nonpositive in the A coordinate; the zero of p is positive. We get `≤L^{2(a−1)+o(1)} L^{2+a}/q`, since s,n are now unweighted and D weighted. The second varying form pays for the extra unweighted sum.

This completes the weighted bound per `t,h,j` subject to the following congruence checks. Summation gives (12).

**The congruences on R.** In Cases 1, 2, 3 and Case 4 with small B, R is linear in the free parameter and `R≡0 mod q` gives at most one class: `q>H`, `q∤ABD` on a hit, and the varying factor has step dividing `tj` or equal to `tj B`. For small s in Case 4 first parametrize the affine line `sB=n+th A` by step `(s,th)` on `(A,B)`. The extra progression in this parameter has step `tj/(4s,tj)≤H`. The polynomial `R=4DAB−1` on the line has discriminant

    Δ₀ = 16D² n² + 16D s th >0.

At any odd prime, if its leading coefficient vanishes, either it has no roots or the linear coefficient is a unit: at a root `D,A,B` are units and at most one of the two slopes vanishes. Thus there are at most two classes at q. These arguments justify the extra factor throughout.

For **Y-smooth R** choose a Y-smooth divisor F₀ in `[P^.01,P^.01 Y]` by multiplying prime occurrences until crossing the lower threshold. On each enclosing interval of length V above, the number of allowed classes modulo F₀ is at most

    H · 2^{ω(F₀)} √(F₀,Δ₀),                                         (17)

using `Δ₀=1` in the linear cases and writing `√(F₀,Δ₀)` for the square root of the gcd. Indeed a linear varying factor is uniquely prescribed before applying its step, which loses at most `tj` (the additional B is a unit). For the quadratic use the preceding simple-root check, or complete the square at an odd prime with unit leading term and use the square-root bound at prime powers. The last progression costs at most H classes per old class. We need odd F₀ only.

Count even without primality or w. Combining the classes with the profile modulo W costs

    ≪ V Δ F(|α|) F(F₀) · (17) / F₀,

where α is the p slope. This uses `W F₀<V` and drops the profile tests at common primes. Uniformly for these nonzero discriminants of polynomial size, the F₀ sum, including (17), costs at most

    exp(−.01 L/log Y + O(√L+log L)).                                (18)

In fact Rankin at `1/log Y` gives local factors `1+O(1/r)` off the discriminant and `1+O(1/√r)` on it by geometric series; the latter sum in the exponent is `O(√L)` since the discriminant has `O(L)` prime divisors. This is the Rankin step of [MESHES §6](../z135/MESHES.md) with the harmless small-prime F factor. The remaining sums of `V F(|α|)` over all parameters and triples cost `P L^{O(1)}` by the same harmonic and moment bounds above with weights one. Hence (18) dominates every loss, even without the q saving. This finishes S at arbitrary heights.

## 6. Changing faces on a linked short label

Take X or Y with `R≤Y` divisible by a mark q. In (4) extract any p-letter from `v₀/u` and write the necessary conditions as

    A B D = N,           p^i (h/j) A/B ≡ −1 mod m,
    i∈{−1,0,1} on X,    i=0 on Y,      R=tm,    q|m.                (19)

Here `p∤N`, and `q|m` follows from `q>H`. All entries used as divisors modulo m are units. In particular `A,B` are the coprime numerator and denominator of `v₀/u` after removing p. We count with `w(N)`, retaining the upper bound (12) simultaneously on these faces. The details below let both of the smaller factors be arbitrarily structured; they need not be smooth or bounded by powers of L.

Index `A,D,B` by the distinct exponents `1,0,−1`. Choose a largest factor x, of index ι, and call the other two u,v with their respective indices (local variables in §6, not the STAND vector). With u,v fixed,

* X: `p=4uv x−R`; on substituting `p≡4uv x mod m` the exponent on x in (19) is `i+ι`.
* Y: `p=(4uv x−1)/R`; x is in one unit class modulo R. Eliminate it modulo m by `x≡(4uv)^{−1}`.

If on X `i+ι≠0`, x is in at most `2^{ω(m)}` classes modulo m, since the nonzero exponent has absolute value at most two and m is odd. On fixing each class we have a parameter interval of length `≍P/(uvm)`, exceeding `P^.3` since x is largest and `Y=P^{o(1)}`. Use (9) without the extra q condition with weight `w(uv) w_{uv}(x)`; the affine zeros are distinct. Its slope loss is `O(F(uv) F(m))`. The total per `t,h,j`, in §2 units, is

    ≪ L^{a−1+o(1)} ∑_{u,v≤P³} w(uv) F(uv)/(uv) · ∑_{m≤Y, q|m} 2^{ω(m)} F(m)/m
    ≤ L^{a−1+2a+2κ+o(1)}/q,                                         (20)

by (7) and Mertens (separate one q in the m sum). We may lose `L^{2κ}` because `2κ<1`.

Otherwise, on both X and Y, (19) requires

    4^(−ι) (h/j) u^c v^d ≡ −1 mod m,                               (21)

where c,d are the other two indices minus ι, both nonzero, of absolute value at most two. The largest factor sieve has length `≍P/(uv)` in the variable x or its Y progression parameter, and p slope `4uv`. Its cost is `≤L^{a−1+o(1)} w(uv) F(uv)/(uv)` in §2 units. When one remaining factor, say u, exceeds `Y^10`, (21) puts it in at most `2^{ω(m)}` unit classes. Use (11) with `M=v` and sum v by (7). This gives at most the right side of (20).

**Choosing the marks for the short-factor remainder.** If `u,v≤Y^10`, let G be the sum of numerator and denominator of the left side in (21), just clearing its negative powers. Thus `m|G` and `(m,2hj u v)=1`. We use the uniform bound

    ∑_{u,v≤Y^10} F(uv) τ_*(G)/(uv) ≤ L^{4κ+o(1)},                     (22)

where `τ_*` counts divisors prime to `2hj u v`. Here is the justification. On a dyadic rectangle let X be the larger scale; `X≤L^10` costs `L^{o(1)}` by the divisor bound. Otherwise sum first in the variable of scale X. Fix the smaller variable. Allow only primes off 2, h, j and the smaller variable. On this enlarged set G is an integral positive binomial of size `≤X^6` with at most two roots modulo each prime power: the variable occurs with exponent one or two and both coefficients are units. Thus [BYPASS §9.1 (16)](../z133/BYPASS.md) gives average restricted divisor count `≪log²(2X)` by Mertens. Without F this proves (22) by summing the `O(L^{2κ})` rectangles. To restore F as in §3, the restricted divisor count has second moment `≤L^{O(1)}` under the harmonic measure. Indeed strip the boundedly many allowed prime factors above X with multiplicity, then group the others successively in maximal blocks of product `≤X`. Consecutive blocks have combined product `>X`, hence there are boundedly many. The square of the divisor count is at most a constant times a fixed power of the largest block divisor count. Sum over all allowed divisors `e≤X` with this divisor-power weight, using `O(2^{ω(e)} X/e)` possible arguments per e and ordinary harmonic moments. Now Cauchy with (7) bounds the moments of F of any fixed order under the measure with `τ_*`, with log exponent independent of the order. Hölder gives the claimed arbitrarily small exponent loss.

Before prescribing the signs in §2, average the sum

    ∑_{t,h,j} ∑_{u,v≤Y^10} F(uv)/(uv) · #{m|G : (m,2hj u v)=1, q|m}

also summing over the bounded list of (21) shapes, over all candidate prime q in `I₀`. Each m has at most `O(L^κ/log L)` such prime divisors because `log G≪L^κ`. By (22) the mean is `≤L^{β+5κ−1+o(1)}`. Keep the half or more of the primes with sum at most twice this upper bound. This is the further deletion promised in §2. It does not involve p, the profile, or any of the moving large factors. The `L^{β+o(1)}` p-independent exclusions still leave room for all requested marks. After the largest factor sieve the short-factor cost per chosen q is therefore

    ≤ L^{β+a−1+5κ+o(1)}/q ≤ L^{β+3a+o(1)}/q

since `5κ<1+2a`. This finishes the weighted bound on both moving faces.

**Charging the spent factors themselves.** Put `Y′=exp((log(2P))^(κ/2))`. For `R≤Y′` count with `w(AB), w(AD), w(BD)` separately, still counting primes **above Y**, not above Y′. Make the same averaging deletion also for the cutoff `Y′` on m and `(Y′)^10` on u,v (use a factor four instead of two in each Markov bound so at least half the candidate q remain). In (20) and the large-variable case of (21), the m sum now costs `≤L^{κ+o(1)}/q`. Omitting the weight on one bin costs at most `L^{1−a+o(1)}`: omit a form in (9) if x is unweighted, or use (7) or (11) without w for an unweighted harmonic variable, while counting the primes in the product of the other two without duplication. In (11) the proof applies from `(Y′)^10` since `m≤Y′` and the dyadic sum of T is unchanged as an upper bound. Thus the exponent including triples is at most `β+2a+κ≤β+3a`. In the small-variable remainder (22) the exponent becomes `4κ/2`, and averaging over q contributes `κ/2−1`. Even omitting the weight entirely there gives `≤L^{β+5κ/2+o(1)}/q`, as required.

## 7. The same launches do pay with new large factors

**Static multipliers.** Here the input primes are still to be selected. To show nonvacuity we use a high moment on **integers** in the sign profile; this is not a single-integer lower bound. Fix `0<ε<1`, choose an integer `k>10/ε`, `δ=1/(200k)`. Fix odd `R₀` and any coprime d as in §1, using `R₀d≤(log(2P))^{2−ε}`. Let `a₀≡−p mod R₀`, fixed by the unit class of p modulo `R₀` over which the moment argument later sums. Use positive u,v in `[P^{δ/10},P^{δ/5}]` satisfying

    du≡a₀v mod R₀,      (v,R₀d)=1,      (u,v)=1.

Their harmonic sum `∑1/(uv)` is `≫_ε L² φ(R₀d)/(R₀²d)`. In fact on any full rectangle of dyads of sizes U,V in this range, count v coprime to `R₀d`, then u in one class modulo `R₀`. To see uniformity on imposing coprimality, use Möbius inversion on `l|(u,v)` through `min(U,V)^{1/3}`, with `(l,R₀d)=1`: after division by l both variables still satisfy the same conditions except mutual coprimality. Each such count is

    (V φ(R₀d)/(l R₀d) + O(τ(R₀d))) (U/(l R₀) + O(1)),

with the second error uniform for each v. The resulting inverse-square sum tends uniformly to the product over primes off `R₀d`, bounded below by `1/ζ(2)`. The tail in absolute value is `O(UV/min(U,V)^{1/3})` by dropping the congruence, and all errors are negligible. Sum the rectangles.

For primes `2P^δ<r≤P^{2δ}` take the subset of these pairs with `R₀ r≡−1 mod 4duv`, of size `N_r`. They give distinct nonzero classes `p≡−du/v mod r`: equality would give `u v′=u′ v` as the products are below r, hence identical pairs. Each such class pays, since `R₀ r|du+pv` and `uv|(R₀ r+1)/(4d)`.

We have

    μ = ∑_r N_r/r ≫_ε L² φ(R₀)φ(d)/(R₀d)².                           (23)

Indeed on a full r-dyad `T<r≤2T`, Bombieri–Vinogradov counts `∑ N_r` with main term `≫(T/L)∑1/(duv)`. The progression for r is reduced since `(R₀,4duv)=1`. Every modulus `m=4duv` here is `≤T^.45` and occurs at most `τ(m)` times. For maximum reduced-class errors `E_m` with the logarithmic integral main term, `∑ E_m≪_K T/L^K` for every fixed K, and `∑τ(m)^2 E_m≪ T L^{O(1)}` by `E_m≪T/φ(m)` and divisor moments. Cauchy makes the loss negligible uniformly. Divide by `2T` and sum the `≫_ε L` dyads, proving (23). In particular `μ≥L^{ε−o(1)}` using `φ(R₀d)/(R₀d)≫1/log log(3R₀d)`; we need only this lower bound, not a uniform two-sided estimate.

For integers in the dyad in one compatible class modulo `[W,R₀]`, count the r for which the integer falls in one of these `N_r` classes. The `2k`-th moment about μ is `≪_ε μ^k`: for independent Bernoulli variables of means `N_r/r`, every index must occur at least twice in a contributing centered product, each distinct index costing at most its mean. For the actual integers, each tuple of at most `2k` primes has the same expectation up to `O([W,R₀] P^{4δk}/P)` by full CRT periods (the r are prime to the base modulus). Even summed over at most `P^{4δk}` tuples this is negligible. Thus the fraction with fewer than `μ/2` successes is `≪_ε μ^{−k}`. This is uniform in the chosen class. Sum over the classes realizing the profile and unit at `R₀` (all candidate primes are units), and over `O(L^3)` starting pairs `R₀,d`. Even among integers this loses `o(ΔP/L)` since the profile occupies `O(ΔP)` integers. This proves the claimed simultaneous supply on the surviving primes. The selected r lie in the stated p-range and `R₀r<p` for large P.

**Moving payments.** Now take the stated R equal to ℓ or `3ℓ`. For either X or Y put

    I = {primes r : exp(L^.01)<r≤P^{1/(100 log L)}},
    σ = ∑_{r∈I} 1/r = .99 log L − log log L + O(1).

We show that failure of the claimed ordinary multiplicity costs `o(1)` in §2 units. For any specified set of `J≤⌈4 log L⌉` members of I with product D, the cost that these are **exactly** the primes of I dividing N is

    ≪ (log L) exp(−σ)/D.                                            (24)

Indeed `D≤P^.05` and each required prime fixes one unit class of p. In the compatible progressions modulo WD use the same upper sieve as in (9) for primality of p; for each other prime of I forbid also `N=0`, a different class. The upper endpoint of I is eventually below the sieve limit. The extra product costs `O(exp(−σ))` by Mertens since the reciprocal sum of the J omitted primes is negligible. Without the extra conditions the bound is `≪(log L)/D`; hence the cost for at least `⌈4 log L⌉` primes is `o(1)` by summing that bound at this J (`(log L) σ^J/J!=o(1)`). The cost for `J<.95 log L` is also `o(1)` by (24) and the lower tail of a Poisson variable of mean σ: exponential Markov gives `exp(−(c+o(1))log L)` with `c=.99−.95+.95 log(.95/.99)≈8·10⁻⁴` before the `log L` loss.

For the remaining J the sum of `1/D` over bad J-sets is at most `σ^J/J!` times the failure probability for J independent samples with weights `1/(rσ)`, counting only distinct draws on the left. Failure here means too few signed exponent vectors giving `−1 mod R`. By Siegel–Walfisz with partial summation, the joint residues are within `O(L^{−5})` in total variation of independent uniform elements of the unit group G: `R≪L` is bounded by a fixed power of the logarithm of the lower endpoint, so use an arbitrarily high fixed log saving before summing over residues and J.

For uniform elements, among the `3^J−1` nonzero words of exponents `−1,0,1`, the expected number giving −1 is `M=(3^J−1)/|G|`. Two words of different support give independent values (a two-column minor is a unit). With equal support but not equal up to global sign there is a minor of determinant ±2, so the joint probability is `≤4/|G|²` since `|G[2]|≤4`. There are `≤5^J` ordered pairs of equal support, and at most twice the word count of equal or opposite pairs. Thus the probability of fewer than `M/2` successes is `≪1/M+(5/9)^J`, by Chebyshev. Here `M≫L^{.95 log 3−1}≫L^.04` since `.95 log 3−1≈.0437`; both this and the Poisson estimate are purely asymptotic, with no numerical onset claimed. Summing (24) with these failure probabilities costs `o(1)`. For actual distinct primes of N the signed vectors give different rational ratios by unique factorization, costing only one copy of each prime. They give unit completions by §1, identifying at most two vectors per unordered pair. This works separately on both faces, so both multiplicities hold after deleting `o(1)` units.

## 8. Conclusion and gap at a prescribed input

Multiply (12) and the §6 bounds by `L^{b log(1/z)}` for budgets (respectively two-bin products) having at most `b log L` distinct primes above Y. Sum over the `O(L^γ)` marks. The cost in §2 units is `o(1)` by (2), and the S losses for all marked labels through `exp(L^{κ′})` and all larger smooth labels separately sum to `o(1)` by §§4–5. After §7's additional deletion this leaves `≫ΔP/L` soluble primes on the selected dyads, proving §1.

For the proposed short-vector route this rules out simply increasing the number of small prepaid factors, keeping the initial mark, and permitting a bounded list of arbitrarily large extra primes in the budget. It does **not** preclude a multiplier with unrestricted factorization of `4C−1` and C, or a switch to an unrelated negative prime. On a new static label the exact condition (1) is still to be forced; on the moving faces the mere presence of many large primes is not a proof of the required opposite divisors. No transfer from packet size alone to an actual solution at a prescribed prime is established.
