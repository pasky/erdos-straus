# CARRY — spending a common projection error on new labels

## §0

Result: At each sufficiently large prescribed prime, many projections with the same missing factor E admit a common new row spending E and any fixed number J of further strict drops spending the preceding ordinary numerator, at exact direct minima over all two-rational splits. Short static slots need not finish: on the selected descents no `H≤n^(4/3), n|H` admits a split of price `≤n^(1/12)`.

Label: PROVED unconditionally for the §2 guard and (7), §4 transfer lemma and §5 induction from dyadic sets of n, using van der Corput differencing and the second-derivative test, Erdős–Turán–Koksma, Mertens, the divisor bound and Shiu's theorem. In particular at each such p, J fixed drops with (4) and the static exclusions are available from almost every n in a starting dyad of §5, not necessarily from a prescribed n.

Label: PROVED relative to Dirichlet GRH for the §3 launch and hence the structured starts of §1 (external Lean checks reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2, unrefereed; transfer not formalized), using also reciprocity and the fixed-dimensional fundamental lemma. Both proofs are at sketch level for standard analytic steps, in particular the sieve and moving-box discrepancy estimates. The threshold is not evaluated and the parameters are astronomical in practice. Individual illustration in §5 EVIDENCE (exact arithmetic, two independent review replays). Internal, no priority claim.

Scope: `p≡1 mod 8` prime. Product of **ordinary** reduced numerators at a fixed direct slot, not the square-debt minimum of [CHARGE](../z129/CHARGE.md), not a minimum over slots. The terminal charges still grow as powers of p. No ES conclusion.

Review: Internal hostile cross-lab Opus [A](../../data/z136/xreview/REVIEW_CARRY_OPUS.md) `a88e61e8f` and [B](../../data/z136/xreview/REVIEW_CARRY_OPUSB.md) `3f61d0e8a`, both ACCEPT-WITH-FIXES on `fb77b64b8`. Both checked §§1–5 by hand (slot algebra, sieve losses, multiplicity, truncation, moment and induction), independently replayed the §5 arithmetic and all 377 static tests. A used a standard derivative test instead of checking the differencing iteration and accepted moving-box ETK as standard; B checked the iteration only at sketch level and the box exponents. No audit of precise sieve constants, Shiu fine print, GRH provenance or priority, no independent minimization beyond the guard or asymptotic-scale computation. Post-review fixes and the committed replay script not separately reviewed.

Triage: NULL (prescribed-p partial and a restriction on finishing it).

STATUS delta: none.

**Actual exit.** For positive integers `a,H,m,c` with `a|H` the first line implies the second:

    p+a c=(4H−1)m,
    4/p = 1/(mH) + 1/(pH) + c/[p m(H/a)].                       (1)

Thus `c|H/a` suffices, in particular `c=1`. For the construction below `a=4q²`, q a fixed prime. A drop from n will have `n|H/a`: the whole n occurs in **both** new integral denominators and is in the denominator of the last fraction, not just in a congruence. This works even when n was common to two previous numerators. But the new c will be coprime to H and greater than one. A different sufficient exit from n is *any* completion at `pH` with `n|H`; §2 excludes all short such attempts on the selected n.

|Screen|Check|
|---|---|
|F1 odd squares|The opening uses a prime with negative symbol at p. The later unmarked transfers do not require nonsquareness and alone cannot distinguish the square obstruction.|
|F2 numerator eight|The receiving labels and congruences use four. Some even-content exits would also pay eight, but only unpaid rows are forced and only asymptotically; no conclusion at 131 or 241.|
|F3 composites|Primality in the p-letter split and launch. No prediction for 4545.|
|F4 restricted|No claim that (1) with `c=1` is universal, including at 409, 2521 or 3361.|

## 1. Statement

For an integral direct slot x with `0<k=4x−p<p`, let `P(x)` be the minimum product of the reduced numerators of two positive rational summands of `4/p−1/x`. Thus `P(x)=1` pays. Throughout `L=log p`, `Δ=√L`. Fix positive integers J and B, fix q, and write

    a=4q²,     W=16q⁴,     U=aW.

There are fixed `δ,ω>0` and `C>0`, depending only on `(J,B,q)`, such that for every sufficiently large p as above the following can be done. Put `T=p^δ`, `X=T/(2a)`. Choose `X<E≤2X`, `E≡1 mod W`, and at least `L^B` different pairs `(s,m)` with

    p+a E=s m,       s≡−1 mod U,       (s/p)=−1,
    −p a unit square mod s,             s=T^(1+ω+o(1)).             (2)

They have a common refinement `s=f t`, `m=m₀/f` with `2T<t<2.4T`, `(t/p)=−1`. At each of these pairs we get the following **two** direct slots:

    H=(s+1)/4,   H*=(s+E)/4,
    x*=mH*,      k*=E(m+a),      P(x*)=E²,
    x =mH,       k =m+aE,        P(x) =E.                           (3)

At `x*` the two reduced numerators are `E,E`. This is the [RECUR](../z135/RECUR.md) projection: `a m|x*`, so the ratio `a/m` is funded and hits `−1 mod (m+a)` with two copies of q and reserve `m/4`. It cannot hit `−1 mod k*`. We can require `(m+a,E)=1` too. At x the numerators are `1,E`, as in (1). All minima asserted here and below are **unique as unordered pairs of summands**. Our supply is independent of RECUR, with fewer simultaneous divisors than its exponential list.

Two ways of continuing at the **same p**:

1. Start with `n=E`, therefore from any of (3). Take J successive steps (1), each with `U n|H`, `H≤n^1.01`, and

       n/(2Δ)<c<2n/Δ,    c≡1 mod W,    (c,H)=1.                    (4)

   Read c as the next n. At each step `P(mH)=c`, and the companion projected slot `m(4H−1+c)/4` has `P=c²` with the same funded repeat as in (3). No sign is prescribed on the labels `4H−1`; neither `−p` square there nor `(m+a,c)=1` is promised in these further steps. In particular these are whole transfers of ordinary numerators; we do **not** square c in (1).
2. Use the actual common cofactor. Put `V=aE`, `n=4V−t`. There is a common row

       4/p = 1/(m₀ V) + 1/(p m₀) + n/(p V),     P(m₀ V)=n.        (5)

   Here `X/Δ<n≤2X/Δ`, and E occurs in the new first denominator but **not** in the second. Continue from n by J steps as above. Alternatively one can make `X T^(−ω)<n≤2X T^(−ω)` in this route, retaining J further steps but not asserting route 1 on that population.

There are at least `X/L^C` distinct initial E permitting both routes in the logarithmic version. We can insist at **every** n in either selected descent, including E and the final c (in the power version start this assertion at the n of (5)), that for **every** `H≤n^(4/3)` divisible by n, **every** two-rational split at `pH` has product of reduced numerators `>n^(1/12)`. The same lower bound with E applies also at `p(s+1)/4` for *all* selected pairs (2), even though E does not divide `(s+1)/4` there. Thus the large projection, common expenditure and persistence of strict drops do not by themselves repair even one short static slot.

## 2. What the slots actually allow

With positive integer parameters write `p=s m−V`, `x=mH`, `u=4H−s>0`, `k=u m+V`. Suppose `s,V,H,u≤p^.05` and `0<k<p`. Every split at x of product `≤p^.10` is one of

    u/(pH) + V/(p mH),                      (A)
    u/(s m H) + 4V/(p s m).                  (B)

Indeed `u p+4V H=s(u m+V)`. For necessity put `Q=p x`, so the remainder `k/Q` is reduced. If the reduced ratio of the two summands is `i/j`, the summands are `ki/[Q(i+j)]` and `kj/[Q(i+j)]`. Their product cost is exactly

    λ² · ij/(ij,Q),      λ=k/(k,i+j).                              (6)

Indeed `ij` is coprime to `i+j`, and k to Q. Since `p∤x`, a split of product `≤p^.10` can have at most one copy of p in `ij`: `p²|ij` would already cost at least p. Orient the ratio as `α b/d`, `α=1,p`, `p∤bd`, putting `b≤d` for `α=1`. Write

    J₀=bd/(bd,x),    F=J₀ x/(bd),    l=k/λ.

Thus `l|α b+d`, `l>p^.90`, `J₀≤p^.10`, `x/l≤p^.10`, `u x≡−V H mod l`: use `λ² J₀≤p^.10` and `k≥m>p/s`. For `α=1`, `d≥l/2`, so `F b²≤(F b)²≤(2J₀ x/l)²` since F is a positive integer. Multiplication by `u F b` gives `l|u F b²−J₀ V H`. The dividend is smaller than l in absolute value, hence zero, giving `b/d=V/(u m)` as in (A), consistent with the orientation since `V≤p^.05<m≤u m`.

For `α=p`, `l|u d−4V H b`. If nonzero, either `d≥l/(2u)` or `b≥l/(8V H)`. The first gives `F b²≤(2u J₀ x/l)²`, impossible since `l|4F b²+J₀` by multiplying `p b+d` by `4F b` and cancelling the unit p using `4x≡p`. The second gives `F d²≤(8V H J₀ x/l)²`, impossible since `l|4u² F d²+16J₀ V² H²` by multiplying by `4u² F d`. Both positive dividends are `O(p^.70)`. In these guard calculations p is sufficiently large, e.g. `p^.20>300`. Thus `p b/d=p u/(4V H)` as in (B). This guard, in the spirit of [OPPOSITE](../z134/OPPOSITE.md) §1 and [FRESH](../z135/FRESH.md) §§1–2, allows missing parts of the modulus **and** arbitrarily placed ordinary overrun factors in the same split.

For (2)–(3) take `V=aE`. We will ensure `(E,H)=1`. Also `(E,H*)=1` since `(V,s m)=1`, and `a|H,H*`. Taking `u=1,E` respectively gives (A) with the claimed reduced numerators. In (B) the second numerator is exactly `4V` since `s m` is odd and coprime to V. At `u=E` the first numerator is E too. This proves both locks, and identically those in route 1 with c replacing E. At (5) take `m=m₀,s=t,H=V,u=n`; `(n,V)=1` gives (A) as stated and (B) is more expensive. All uses have the required size margins by taking `δ<.01`, `ω<.01`: `k<p` follows from `u m+V<s m−V`, since `u<s/2` and `m≫V` for large p. For the projected repeats, `q²` times the reduced numerator-denominator product of `m/4` equals `am`, and `m/4≡−q² mod m+a`.

**Static exclusion.** Uniformly for `1≤Y,Z≤p^.1`, there are at most

    Y^(2/3) Z p^o(1)                                               (7)

integers `H≤Y` where a split at `pH` (two positive rational summands of `4/p−1/(pH)`) has product `≤Z`. Indeed use (6) at `k=4H−1`, with `Q=pH`. Orient as before. After removing p write the two legs as `b r,d w` with `bd|H`, `rw≤Z/λ²`: distribute the funded and excess valuations in (6). Then

    H=F b d,        4F b d−1 | λ(α b r+d w).

There are `O(Z log(2Z))` choices of `λ,r,w`. Fix the two smaller of `F,b,d`, of product `≤Y^(2/3)`. If F is missing recover the modulus by divisors of the displayed right side; if d or b is missing multiply it by `4F b` or `4F d` and replace `4F b d` by 1. In all cases the positive dividend is of polynomial size in p and determining the modulus determines H. This proves (7). For `N<n≤2N`, `p^{δ/2}≤N≤2T`, take `Y=(2N)^(4/3)`, `Z=(2N)^(1/12)` and charge at most `τ(H)` incoming divisors n. Thus only `N^(35/36+o(1))` n fail the desired exclusion. There is no average over p.

## 3. The common launch and the shorter remainder

The following proof works for every fixed `0<δ<.01`, with `ω>0` sufficiently small depending on δ. Its logarithmic loss exponent depends only on B,q. Use either `N=X/Δ` or `N=X T^(−ω)`.

**Reciprocal estimate used here and below.** On an interval of length at most `O(Y)` let a smooth phase f in turns satisfy derivative bounds `|f^(i)|≍F Y^(−i)` with constant sign at each order `i≥2` up to a sufficiently large fixed order depending on K. For `Y≤F≤Y^K` we use a bound `O(Y^(1−κ))` on the sum of `e(f)=exp(2πi f)` over integers of any subinterval, with `κ=κ(K)>0`. Indeed for `Y^.5≤F≤Y^1.5` use the second derivative estimate `O(√F+Y/√F)`. At larger F apply van der Corput's inequality with `D₀=⌊√Y⌋` (zero extension to the ambient interval). For the sum S and its differenced sums `S_v` this gives

    |S/Y|² ≪ 1/D₀ + (1/D₀) ∑_{1≤v≤D₀} |S_v|/Y.

Shifts below `Y^.25` cost `O(Y^(−.25))` here. Each other difference of step v replaces F by `F v/Y` by integration on the intersected intervals, decreasing the needed derivative order by one. Stop when the updated amplitude first falls to at most `Y^1.5`, still above `Y^.5`. There are at most `⌈2K⌉` steps (so derivatives through order `2+⌈2K⌉` suffice); taking square roots back retains a fixed power saving. Fixed comparison constants and constant multiples in the lengths cause no change to the saving exponent.

**Small factors and split primes.** Use primes `≡1 mod U` that have positive Legendre symbol at p for all of the following except y. For y use `−1 mod U` and negative symbol. These prime sets have log-weighted count `length/(2φ(U))+O_U(√D log²(pD))` on subintervals of `[D,2D]` by Dirichlet GRH: the sign twist remains nonprincipal by ramification at p. Take

* y in `(√T,1.1√T]`, z in `(2√T,2.1√T]`, and `t=y z`;
* r in `(T^ω,2T^ω]`;
* A a product of `j₀=⌈(B+2)log L/log 2⌉` distinct such primes between `L^10` and `exp(√L)`.

Thus `A=T^o(1)` and `∑_A 1/A≥L^(−C₀)` for some `C₀=C₀(B,q)` independent of δ. Indeed the reciprocal mass of the prime set is `≫_U log L` by partial summation; each successive choice loses at most `j₀/L^10` from that mass, then divide by `j₀!`. Also `∑_r 1/r≫_{δ,ω,U}1/L`.

For fixed A,r seek `m₀=A r M`, with

    m₀≡−p−a mod U,
    1/4 + .14 N/T < m₀−p/t ≤ 1/4 + .18 N/T.                     (8)

Then `V=t m₀−p=aE`, `E≡1 mod W`, `X<E≤2X`, and `N<n=4V−t≤2N`. The two bounds for n use `2T<t<2.4T`. Require also that M and E have no prime factor `≤T^λ₀` for a fixed sufficiently small `λ₀>0`.

**Discrepancy and sieve.** For positive `l,b≤T^.01` with `U A r b≤T^.03`, and arbitrary 1-bounded weights on the two prime intervals (allow zeros),

    |∑_{y,z} α_y β_z e(l p/(U A r b y z))| ≪ T^(1−σ₀)            (9)

for some `σ₀=σ₀(δ)>0`. Cauchy in y, completing the y interval, gives diagonal `O(T^1.5)` in the square. For unequal `z,z′` the remaining y sum has amplitude `F≍ l p |z−z′|/(U A r b T^1.5)` between `√T` and `T^{O_δ(1)}`. Apply the reciprocal estimate with `Y=√T`.

Take `0<ω<min(.001,σ₀/100)`. For squarefree `b≤T^ω` prime to U, impose `b|ME`. At each prime of b outside `Ar` this permits two disjoint classes of M, one zero, the other `p/(Art)`; on `Ar` it permits only zero. Indeed E there is a unit. Write `g(b)` for the multiplicative density with these local values `2/l` or `1/l` at primes l. The primes of U need not be sieved. For each pair of residue classes y,z modulo b, each M-test is one class of `m₀ mod U A r b` including (8), also at primes dividing A or r. Put `N₀=#{(y,z)}≍T/L²` before (8). Then the count with `b|ME` in (8) is

    N₀ · (.04 N/T)/(U A r) · g(b) + O(T^(1−5ω)).                 (10)

Indeed apply Erdős–Turán to `p/(U A r b t)` at cutoff `⌊T^(8ω)⌋`. For each class the interval length is `.04 N/(T U A r b)`. Over the `≤2^ω(b)` tests (here `ω(b)` counts distinct primes), the rounding error sums to `O(2^ω(b) N₀ T^(−8ω))`, and the other frequencies cost `O(b² 2^ω(b) T^(1−σ₀) log T)` by (9). The divisor bound gives (10).

Use the lower fundamental lemma of the sieve up to `T^λ₀` at level `T^ω`, choosing `0<λ₀<ω` sufficiently small. The dimension-two upper product condition follows from Mertens since the deleted primes are odd and `g(l)≤2/l`; the main product is `≫1/L²`. For each A,r the remaining number is `≫ N/(A r L⁴)` since the summed error `O(T^(1−4ω))` is smaller. Hence the number of tuples is `≫ N/L^{C₀+5}`.

**Multiplicity.** Either E or n separately determines the tuple up to bounded multiplicity (depending on the fixed scales). Indeed t divides respectively `p+aE` or `4p+n=t(4m₀−1)`. It is a product of two primes `>√T`, giving boundedly many options. Then `m₀` follows, and A is recovered exactly from its prime factors in the A interval by roughness of M. There are boundedly many possible r in `m₀`. No independence or privacy of the other prime factors is needed.

For `d|A`, take

    f=r A/d,      s=f t,      m=d M.

These satisfy (2) by reciprocity and the prime choices, simultaneously for at least `L^(B+2)` divisors. Each prime of E exceeds A, so it divides `s+1` for at most one d (use `d(s+1)=r A t+d`), and likewise `m+a` for at most one d. Remove `O_{λ₀}(1)` such d. This gives `(E,H)=1` and `(m+a,E)=1` in (3). Finally delete the tuples admitting even one of the undesired cheap static splits at `H=(s+1)/4`. In (7) take `Y=T^(1+ω+o(1))`, `Z=(2X)^(1/12)`. Each such H determines E since `s|p+aE` and `0<aE<s`. By the multiplicity just proved the deletion costs `≤T^(3/4+2ω/3+o(1))=o(N/L^{C₀+5})`. This supplies (2)–(5) before the further steps, with (5) using the common factorization rather than the static test at any selected s.

## 4. Spending an ordinary numerator

**Transfer lemma.** Given a fixed `D>0`, take δ sufficiently small depending on D. Uniformly at `p^{δ/2}≤N≤2T`, except for `O(N/L^D)` integers `N<n≤2N`, there are `≫√L/log L` choices

    H=n h,    U|h,    h≤N^γ,    τ(h)≤L³,
    N′<c≤2N′,    N′=N/Δ,    c≡1 mod W,    (c,H)=1,
    p+a c=(4H−1)m,                                                 (11)

with fixed `0<γ<.01`. These are choices of h, not necessarily different c's. This lemma needs no GRH, no sign on `4H−1`, and no assumption on how the input n was made. It permits a set of bad n, handled later. The passage to ordinary numerators makes the next test linear: no square-root location or shifted-character correlation estimate is used.

### 4.1 Counts and a truncation

Take an even moment order `ν>4D+8` and `0<δ<1/(10ν)`. Use all h in the first line of (11). Write `s_h=4hn−1`. A candidate m lies in

    ( (p+a N′)/s_h, (p+2a N′)/s_h ],

an interval of length below one. Since `s_h≡−1 mod U`, it supplies the required c before coprimality iff `m≡−p−a mod U`. For `r|hn`, `(r,U)=1`, imposing `r|c` adds `m≡−p mod r`, giving a single class `b_r mod U r`. Let `I_{h,r}` be its count (zero or one), and put

    P_{h,r}=N′/(W r s_h).

The full comparison sum for inclusion-exclusion is

    ∑_h P_{h,1} ∏_{l|hn, l prime, l∤U}(1−1/l) ≫ √L/log L.       (12)

Indeed `∑1/h≫log N` on the chosen list: the omitted large-divisor-count terms cost `O((log N)²/L³)` by harmonic summation. The product is `≫1/log L` by Mertens through L, larger primes costing a bounded factor since `hn≤2N^(1+γ)`.

Truncate both the indicators and comparison terms in the Möbius expansion at `r≤R=N^η`, with η small depending on δ,ν. The omitted comparison terms cost `O(√L N^(−η+o(1)))=o(1)` for each n, by the divisor bound. For the indicators there is **no** omitted term for all but `O(N^(1−η₁))` n with some `η₁>0` if γ is sufficiently small depending on η,δ. Indeed write `hn=b r`. Such a term implies that the integer `(p+m)/r` differs from

    4bp/(4br−1)

by at most `O(1/r)`, since `br>N`. For fixed b and `R₀<r≤2R₀`, `R₀≥R`, the number of possibilities is `O(R₀^(1−η₂))` with fixed `η₂>0` independent of `γ≤.01`. Apply Erdős–Turán up to `⌊R₀^.01⌋` and §3's reciprocal estimate with `Y=R₀`, amplitude comparable to `l p/R₀` at frequency l, between Y and `Y^{O_{δ,η}(1)}`. Here `R₀≤2N^(1+γ)`. Sum over `b≤2N^(1+γ)/R₀`, allowing `τ(br)=N^o(1)` splittings into n,h, then over dyads. Including a possible `O(1)` per b gives `O((N^(1+γ−η)+N^(1+γ−ηη₂)) N^o(1))`. Take `η₂≤1` and `γ<ηη₂/4`.

### 4.2 A high moment without a shift-independence assumption

Define

    S_h(n)= ∑_{r|hn, r≤R, (r,U)=1} μ(r)( I_{h,r}−P_{h,r} ).

For fixed n the comparison model independently for each h replaces `p/s_h` by a uniform real modulo `U lcm{r:r|hn, r≤R, (r,U)=1}` in the m interval (retaining the two endpoint increments). Then `I_{h,r}` has mean `P_{h,r}`. A nonempty product of indicators at the same h has mean `P_{h,1}/lcm(r_i)`: the interval contains at most one integer and the classes are compatible. In particular S_h has mean zero. For each `2≤i≤ν`, **including odd i**, take absolute values before expanding. With the sums restricted to the squarefree r in `S_h`,

    𝔼|S_h|^i ≤ 𝔼(∑_r |I_{h,r}−P_{h,r}|)^i ≤ 𝔼(∑_r (I_{h,r}+P_{h,r}))^i
              ≤ 2^i P_{h,1} ∑_{r₁,…,r_i} 1/lcm(r₁,…,r_i)
              ≤ 2^i P_{h,1} ∏_{l|nh, l prime}(1+(2^i−1)/l)
              ≪_ν P_{h,1} (log L)^{O_ν(1)}.

Indeed each of the `2^i` expected products is bounded by `P_{h,1}/lcm(r₁,…,r_i)`: omitted indicators contribute factors `P_{h,1}/r`, and `P_{h,1}≤1`. Use Mertens as in (12). In the ν-th moment of `∑ S_h`, independence and centering imply that only terms with each distinct h occurring at least twice contribute. There are at most `ν/2` distinct indices, each summing with weight `∑ P_{h,1}≪√L`, so the model bound is `L^(ν/4+o(1))`.

**Comparison to actual n.** For sufficiently small η,γ the actual sum of the ν-th powers over `N<n≤2N` differs from the sum of those model moments by `O(N^(1−η₃))` for some `η₃>0`. To see this, fix the h,r indices of an expanded term, and restrict to the common progression `r|hn` for every index, i.e. multiples of the lcm of `r/(r,h)` of step `d≤N^(νη)`. For each distinct h let `R_h` be the lcm of its r-indices in the term. The indicators depend on the torus coordinates

    p/[U R_h (4hn−1)] mod 1.

At the same h the joint event of the retained indicators is an interval condition modulo the corresponding sub-lcm times U. At full coordinate scale it is a union of at most `R_h` circular intervals (split at zero as needed). Its measure is exactly the comparison probability. The endpoints and the weights `P_{h,r}` vary with derivative `O(1/N)` or smaller in n after the constant class translations.

We detail uniform discrepancy for these coordinates on arbitrary subintervals of the progression. A nonzero frequency vector `|l_h|≤N^.01` gives the phase

    p ∑_h l_h/[U R_h (4hn−1)] = p ∑_{i≥1} b_i n^(−i),
    b_i=∑_h l_h/[U R_h (4h)^i].

The first nonzero `b_i` occurs by `i≤ν` by the Vandermonde determinant on distinct `1/(4h)`. Its absolute value is at least `1/(U ∏_h [R_h (4h)^i]) ≫_{ν,q} N^(−νη−ν²γ)` by clearing denominators (`∏ R_h≤N^(νη)` since there are ν r-indices in total), and all coefficients are `O_ν(N^.01)`. Assume `νη+ν²γ<.1`. Then the first term dominates even after any bounded number of differentiations (the remaining differentiated series loses another factor N, up to fixed constants and the coefficient bounds). In the progression index use §3 with `Y=N/d` and amplitude `p |b_i| N^(−i)`, between Y and `Y^{O_δ(1)}` by the choice of δ. This gives a power saving uniform for all η,γ satisfying this restriction. Erdős–Turán–Koksma now gives absolute count error `O(N^(1−ξ))` per box on every subinterval for some fixed `ξ>0` independent of these two small parameters.

For moving endpoints split the n-range into `O(N^(ξ/3))` intervals, decreasing ξ if necessary. Freeze endpoints and weights on each, bracketing the intervals by enlarging and shrinking by `O(N^(−ξ/3))`. The discrepancy cost per box summed over the intervals is `O(N^(1−2ξ/3))`; the volume and weight errors are `O_ν(N^(1−ξ/3))` for both model and actual comparison. The total error per expanded term is `O_ν(N^(1−ξ/3+νη))`, since the number of component boxes is at most `O_ν(∏ R_h)≤O_ν(N^(νη))`. There are `O_ν(N^{ν(γ+η)})` terms. First take η small in terms of ξ,ν, then γ still smaller, satisfying `ν(γ+2η)<ξ/3` and §4.1. This proves the claimed comparison.

Thus the actual ν-th moment averaged over n is `≤L^(ν/4+o(1))`. A loss of half (12) costs `O(N L^(−ν/4+o(1)))` n, which proves (11) together with the truncation. All averaging is over free choices at this p.

## 5. Iteration and the missing last move

Parameter order: `(J,B,q) → C₀ → A₀,…,A_J → D → ν → δ`, then `σ₀(δ) → ω → λ₀` for §3 and independently `ξ(δ,ν,q) → η → η₂(δ,η) → γ` for §4. A power of log in the **unweighted** arrival count is important here. Use `C₀` from §3, take `A₀>C₀+10`, `A_{i+1}=4A_i+24` through `i=J−1`. Use §4 with `D>A_J+2` and take δ accordingly, then the small ω of §3. Start with any of the scales X, `X/Δ`, `X T^(−ω)` in §1 and divide by Δ at each step. These finitely many scales all lie in the range of §4.

In fact, for any fixed `A₀>0` and J, the following induction is unconditional for sufficiently small δ and any starting dyad whose scales through step J stay in the §4 range. At scale N of step i we may exclude `O(N/L^{A_i})` integers n and ensure J−i further steps with the static exclusions throughout. Prove this backwards, using (7) for the final step. At step `i<J` delete the static exceptions, the failures of (11) and `τ(n)>L^{A_i+3}` (the latter cost `O(N/L^{A_i+2})` by summation). For any proposed c at the next scale `N′=N/Δ`, the number of incoming choices still allowed is at most

    τ(p+a c) L^{A_i+6}.

Indeed `4nh−1|p+a c` determines `nh` once the divisor is fixed, and `τ(nh)≤τ(n)τ(h)`. On this interval `∑_c τ(p+a c)²≪_{δ,q}N′ L³` by Shiu, *A Brun–Titchmarsh theorem for multiplicative functions*, Thm 1, applied even to the full interval containing `p+a c`: its length is `≫p^{δ/2}`, `τ²` is nonnegative multiplicative of subpower growth with `τ(l^j)²≤4^j` at prime powers, and Mertens gives the log exponent three. By Cauchy the choices landing on the next excluded set cost at most

    O(N′ L^{A_i+6+3/2−A_{i+1}/2}) = o(N/L^{A_i}).

Delete even every n with such a choice. This proves the induction. In (11) we have `a|H`, `(c,H)=1`, `U n|H` and `H≤n^1.01`, giving (1),(4) and the two exact prices from §2. Distinct h give distinct direct slots here: at the same slot the unique minimum would have the same **one** integral companion `pH` since `c>1`.

In §3 for `N=X/Δ` these deletions at E and n together lose `O(X/L^{A₀})` tuples by bounded multiplicity, negligible. For `N=X T^(−ω)` use only the deletion at n, costing `O(N/L^{A₀})`. This proves §1.

**Individual arithmetic illustration (EVIDENCE, not an asymptotic-scale instance).** Take

    p = 75252903491035716761291254612665100420455 · 2^896 + 1,
    q=2,   E=1281281,   t=81997823,   f=61441 or 65537,   n=4161.

Here `p≡1 mod 840` is a Proth prime (`11^((p−1)/2)≡−1 mod p`); E, t and both f are prime by trial division, and `−p` is a unit square at t and both f. Use `s=ft`, `m=(p+16E)/s` in (3). For (5), `4·16E−t=4161`. From E directly take `H=4096E, c=769` in (1), or from 4161 take `H=4096·4161, c=257`; `m=(p+16c)/(4H−1)` is integral in each. The four (3) slots, the common (5) slot and both pairs at the new H pass the §2 guard; checked the two splits at each by Python `Fraction`.

For each `b∈{1281281,4161,769,257}` the static lower bound holds through `H³≤b⁴, b|H`; at the two `H=(ft+1)/4` use `b=E`. Recheck: for each H and each `1≤r≤3` with `r^12≤b`, set `s=4H−1` and let D be the unit residues of all divisors of `rH` modulo s. In all 377 tests D is disjoint from both `−D` and `−pD` (Python trial division and sets). By (6), `λ≥2` is too expensive; at `λ=1` a cheap split would violate one of those disjointness tests. Replay: `uv run --offline --no-project python -B scripts/z136_carry.py`.

This tests the algebra and locks, not the distribution, multiplicity or size assertions. In particular t is a single prime, not `y z`, and there are only two pairs without the §3 `r A/d` structure or sifted supply. For incoming `b=E,4161` the multiplier `h=4096` puts `H=h b` above **both** `b^1.01` and the static cutoff `b^(4/3)` and is outside (11)'s small-h range. With `Δ≈26.7`, `769/E` is below the lower ratio in (4); `257/4161≈.0618` **does** lie between `1/(2Δ)` and `2/Δ` (correction to review B §2 C3). Neither full transfer is an instance of the parameter package of (4),(11).

**Gap.** The product minimum over *all* direct slots is already at most two (`x=(p+3)/4`, split `3/(px)` as `1/(px)+2/(px)`). These are drops between minima on specified slots, not a way to decrease that global minimum. In (11) the comparison mass for a c-interval of length Y is of order at most `Y log N/N`; at unit length it tends to zero. Substituting `c=1` in our fixed-a continuation even requires `4hn−1|p+a`. The small-price exclusion (7) blocks more than this one continuation on the selected n, but not larger H, other slots, or a method that releases n. Nothing here rules out actual integral solutions on unrelated labels or forces one.
