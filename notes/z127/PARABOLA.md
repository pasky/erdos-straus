# PARABOLA — two tests for a whole fan of determinant-p cuts

## §0

Result: For each slope and multiplier, **two divisions cover all the frames at once**. On a specific depth-three prefix this tests the same fan as at a lone root-three inverse mark. Allowing rational slopes matters: on arbitrarily large hard primes a single such fan has exponentially many paying traces in a fractional power of log p, yet **all** slopes of reduced denominator up to `exp((log p)^κ)` miss for some absolute `κ>0`.

Label: PROVED. §§1–3 arithmetic elementary including quadratic reciprocity, §3 last paragraph additionally fixed-AP PNT; interpretation rel. [CROSS](../z126/CROSS.md) §§1–2 (corrected version), [OFFAXIS](../z124/OFFAXIS.md) §§1,2,4, [TILT](../z124/TILT.md) §§1,3, [SEAM](../z123/SEAM.md) §1, [MIN](../z126/MIN.md) §2 including their word/realization inputs. §§4–6 additionally use quadratic reciprocity, the ordinary divisor bound, Mertens, Brun–Titchmarsh, fixed-AP PNT, Linnik, Siegel–Walfisz, [SEED](../z126/SEED.md) §§1,5,6 (including Theorem D and its upper-bound sieve and Siegel inputs for absence of doubles; clean scales of [STEER](../z111/STEER.md) §4 including Landau–Page, log-free zero density and smoothed explicit formula). Ineffective. No priority claim.

Scope: At an arbitrary prime the arithmetic is constructive **given a successful slope**, not a selection theorem. The family with the denominator gap varies p to separate two methods; those primes are soluble by construction. The winding three there is exact, **not globally minimal** (a separate ★ hit), with no symmetric minimality claim. There is no proof or disproof of ordinary or eventual ES.

Review: none

Triage: BARRIER-SCOPED / NULL (positive transfer)

STATUS delta: none

|Screen|Application|
|---|---|
|F1 odd squares|A payment forces the multiplier to be a nonresidue (§1). The positive word input uses the odd sheet. No claim about scaled solutions.|
|F2 numerator eight|The two widths give 4. The constructed payments have odd multiplier and odd `(ph+1)/4`. No passage to `8/241`; 131 is outside the prime class.|
|F3 composites|Primality makes the determinant entries units where used and forces the inverse numerator h integral by §1. No inference from the existence of the formal three at 4545.|
|F4 restricted|The output is Type I. There is no use of ★, `II₁` or the least nonresidue as a universally paying family. The implication from winding one would be full Type II only.|

**Screen.** The tie in §1 is a divisor of a quadratic at a particular moving class. The second determinant, not a local sign, gives the spacing between tests. No fixed menu, grouping of large factors across shifts, signed-to-positive path inference or averaging to reach an individual p. The analysis varies p only to make and separate examples, not to assume typical behavior at a minimum. This does not rely on an infinite-family claim for integer slopes in any draft of CROSS.

## 1. Compress all the cuts before trying either division

Let `p≡1 mod 4` be prime. A fan has fixed positive q odd and A, with `(q,A)=1`. Consider every positive solution of

    p = q Q + 4 A B,       B=k c.                                      (1)

Fix k and a reduced positive slope `U/V`. In CROSS notation the original u is `U/V`; the following s,t are **cleared**:

    H=q V+A U,      s=4k A V−q U,      t=U Q−4k V c,
    x=H/s,          y=(V Q+U c)/t,     j=A Q−q c.                      (2)

All the variables in (1), and k,U,V, are positive integers. The test is `s,t>0` and x,y integral. Taking `V=1` includes every positive integer u, not just the least allowed one. The identities with `D=U²+4k V²`, `h=D/(st)` are

    q t+Q s=4k V j,      x+y=h j,          4k x y=ph+1,
    U x+V=h A t,         U y−V=h c s,      U j=A t+c s.                (3)

They follow by multiplication. Thus j is positive and `p∤j`: otherwise `x+y≥ph=4kxy−1>x+y`. Hence h is integral by (3), `h≡3 mod 4`, and `(U,4kA)=1` by `Ux+V=hAt` and `t=UQ−4kVc`. The Type I denominators are

    k j x,      k j y,       p k x y;         trace parameter k(x+y)².   (4)

Indeed `p∤kxy`; addition proves the identity. Also `(k/p)=−1`: `4kx²+1=h(4k j x−p)` implies `(k/h)=−1` by the Jacobi symbol. For the odd part of k, reciprocity and `ph≡−1 mod 4k` give the same symbol at p as at h; for even k use `h≡−p mod 8`. This is the usual Type I sign, not an extra estimate.

**Two-division rule.** Reject unless `s>0`, `s|H`, `s|D`, `(q,4kA)=1`, `(U,4kA)=1` and `(k/p)=−1`. The q-unit guard follows from (1). Solve (1) once over the integers for `Q₀,c₀`, with signs free. Set

    N=q²+4kA²,     d=D/s,      M=4kH,      t₀=U Q₀−4k V c₀ mod M.

Reject if `t₀` is not a unit. Otherwise take the **least positive** representatives

    T=t₀ mod M,                 J=d/t₀ mod M.                        (5)

Try only `t=T` or `h=J` in `t h=d`, recovering the other by division. Retain `t≡t₀ mod M`, recover the unique frame, and test positivity in (1). These checks are necessary and sufficient for some payment by (2). In particular there is no further factoring, search over Q or integrality test on y.

**Proof.** Two frames differ by `(ΔQ,Δc)=(4kA,−q)n`, hence `Δt=M n`. At a payment `p∤N` by the sign, and `p∤H`: the identities `4kH²+s²=N D` and `qH+A s=V N` give the latter as follows. We have `p∤x` and if `p|s` then `p|H`, whence `p|V`, impossible by (2) and `p∤q`. The transformation `(V,U)→(H,t)` has determinant p, so `(H,t)=1`. Also `(t,4k)=1` since `(Q,4k)=1` by (1). Thus the unit guard and (5) are necessary. Now

    d=s(4kx²+1)/N < (4kH)².

At least one factor equals its first representative, since otherwise both exceed M. Conversely in a recovered frame, `t|D` and `4k V(VQ+U c)=D Q−U t`; since `(t,4kV)=1` by `(t,4kH)=1` and `(V,D)=1`, y is integral. Apply (3). ∎

Even to vary k one has the p-independent sieve `s|V N` and `(s,V)|(q,V)`, so `s|q N` at fixed k. At fixed slope instead put `b=(q,V)`. Then `e=s/b` is a unit in the one class `−Uq/b mod 4AV/b`, and `e x=H/b` determines x in one class too. If `H/b<(4AV/b)²`, the two first representatives again suffice for this *outer* search. Each e specifies k. This short-range condition is not needed for (5).

## 2. A whole fan on one word

For an inverse packet of CROSS (7) take `q=r,A=a` with r its root and a its small end. Equation (1) before restricting k is exactly CROSS (8)–(9): all positive frames in this orientation. We need no directed realization of the signed period. The cost compared below is the least root, not the numerical trace.

At **every** prime `p≡1 mod 24` the `q=3,A=1` fan also has the following positive realization on a depth-three prefix. In undoubled normalized runs put

    F=((p+2)/3),              G=(1,1).

In TILT §1 the complete-run state has `d=4,x=3,y=(p+8)/3,z=2`. It is the depth-three D of MIN §3: after sign normalization the two residues are both 5 mod 8. For **every** positive `Q<p/3`, `Q≡3 mod 4`, stop F at `l=(p+Q)/4`, keeping G. The matrix in CROSS §2 is `[−Q,−2;2B,−3]`, `B=l−Q`. These are actual intersecting cuts by the opposite signs on the images of zero and infinity, with the given orders of prefixes. They are the whole fan before k is selected. Individual realization on a containing word uses SEAM §1; we do not need an assertion about an order of simultaneous visits.

* On any unrestricted minimum odd pair carrying D at depth three (any shuffle, normalized), substitute this prefix by TILT §1, adjusting the two next digits by its matching-state rule. This keeps the winding and thus gives **one minimum pair** supplying the entire fan. This applies in particular to a minimum starting with a red edge from `(1,1)` to D in MIN §2.
* A sufficient input not requiring a supplied pair is a divisor `z₀≡7 mod 12` of `p+36`. Append two f switches with undoubled powers 1,1; the successive labels are 5,6, with the two neighbors at label 6 both `5 mod 12` (one is 5, and their product is p modulo 12). Use two copies of that depth-five prefix, joined crossed by `z₀` in TILT (7). This gives an exact three. If the unrestricted odd minimum is greater than one it is therefore three, so the pair is a global minimum in that case. If instead a divisor is `11 mod 12`, the two depth-one prefixes of label 6 already join by it at winding one.

Neither argument forces D on arbitrary minimizers. In particular existence of many words at a common small winding is not a substitute for the minimum hypothesis.

## 3. The first-branch progression

Take an odd prime `k>q`, `N=q²+4kA²`, and `h≡3 mod 4` positive, `(h,N)=1`, `4k|ph+1`. The following **one divisor** suffices:

    x | (ph+1)/(4k),        qx≡−A mod N,        4kx²≡−1 mod h.          (6)

Indeed put `y=(ph+1)/(4k x)` and `j=(x+y)/h`, integral by the last test. Then

    U=(4kA x−q)/N,     V=(q x+A)/N,       s=1,       t=(4kx²+1)/(N h),
    Q=4k V j−q t,      c=U j−A t.                                      (7)

The first two are integers since `(q,N)=1`; `4kAV−qU=1` proves primitivity, and `N|4kx²+1` by (6). The identities `p=4kx j−Nt`, `Q=(q p+4kA j)/N`, `c=(A p−q j)/N` now follow directly. In particular `c>0`, since `j/p=(x+y)/(4kxy−1)<1/q`. Thus (7) gives (1)–(3), with y as stated (or use `U y−V=h c`). This is the first s representative of the outer test. Conversely (2) at `s=1` gives `NV=q x+A` and the divisibilities of (6).

**How often is this real?** For fixed q,A,k as above, almost all primes `p≡1 (4)` with `(k/p)=−1` give arbitrarily many traces by (6) (each fixed count with relative density one). Work on each eligible class mod `4k` and fix a prime `h≡−1/p mod 4k` outside N. Then `(-k/h)=−(−h/k)=−(k/p)=1`, so the last two classes in (6) contain an AP of primes x. Finitely many such x outside `4kh` give independent digits `p≡−1/h mod x` in the limiting prime distribution. The reciprocal sum diverges by fixed-AP PNT, so take disjoint blocks to make the probability of missing any block arbitrarily small. For fixed x and large p, `x<y`, and `x+y` strictly decreases with x at fixed product. In fact for a fixed q,A the eligibility restriction can be removed if one may vary k: failing eligibility at m distinct such primes k costs `2^(−m)` in the limiting distribution. The same applies to a finite list of fixed anchors simultaneously. This is not a pointwise argument. The next result separates this branch from integer-slope searches even when those searches have **all** frames and not just their first representatives.

## 4. A change of scale on the same lone mark

**Theorem.** For some absolute `0<δ<1/10`, in **each** hard class there are arbitrarily large primes p of least nonresidue `≍log p` with the following simultaneous properties. There is no double inverse trace at p. A reduced root-three packet with small end 1 (before square normalization) has no ES completion at **either** integral coordinate anywhere on its orbit. On its `q=3,A=1` fan, also carried by one exact winding-three pair in §2,

* (7) gives at least `exp(c (log p)^(1−2δ))` distinct paying traces, for an absolute `c>0`, using a **common** k and h and the first branch `s=1`;
* **every** test (2) with `V≤exp((log p)^(δ/2))` fails, including all positive integer slopes, every Q, every `k|B` and every ordering of the diagonals and of the off-diagonals.

In fact the exclusion holds simultaneously on **every** (1) with `min(q,Q),min(A,B)≤(log p)^(1/4)`, including either ordering. This is a restriction on the chosen entries, not on all frames of all packets. The gap is not between two bounds for the size of the **same slope**: existence of a short rational representation is itself excluded. In particular with `κ=δ/2` the denominator floor in §0 is superpolylogarithmic.

### 4.1. Prime program

Use the clean scales in SEED §6: for arbitrarily large X and a fixed sufficiently large absolute `A₀>1000`, every reduced class modulo `L≤X^(1/A₀)` contains `≫X/(φ(L) log X)` primes in `(X,2X]`. Put

    b=c₀ log X,     Y=exp(b^δ),     E=exp(b^(2δ)),    m=⌊b^(1−2δ)⌋,

with `c₀>0` sufficiently small. The choice of δ is made in §6. Require p in the chosen hard class modulo 840 and square-unit digits at all primes through b (take `p≡1 (8)`). Four further primes, drawn independently and uniformly in the indicated sets, prescribe digits:

|prime|range and class|digit of p|
|---|---|---|
|`k₀`|`(b,2b]`|`−1/h`|
|R|`(2b,3b]`, `473 mod 948`|`−9/79`|
|`z₀`|`(3b,4b]`, `7 mod 12`|`−36`|
|w|`(4b,5b]`, `3 mod 4`|`−1`|

Each set has size `≫b/log b`. For each `k₀` take a prime h larger than `N₀=9+4k₀`, `h≡3 (8)`, `(−h/k₀)=−1`, `h≤b^C` for a fixed C. Indeed choose a residue at `k₀` giving the sign and not 3, and prescribe 3 modulo the first power of two above `N₀`. Linnik suffices. Hence `(-k₀/h)=1`, and the least nonresidue of p is in `(b,2b]` by reciprocity.

Now draw primes `l₀,…,l_m` in `(E,2E]`. For `l₀` prescribe `3l₀≡−1 mod N₀` and one root `4k₀l₀²≡−1 mod h`. For the others prescribe 1 mod `N₀ h`. Take `l₀` uniformly, independently of a uniform sample without replacement for the others. The two sets are disjoint, each of size `≥E/b^{C′}` for fixed C′ by Siegel–Walfisz (`N₀ h` is at most a fixed power of `log E`). At every such prime prescribe `p≡−1/h`. All divisions in this program are unit divisions; the modulus L of all prescriptions, including **one** copy of each odd prime through b and the factor 8, satisfies `log L≤(2+o(1))b` by PNT. Thus all choices meet the clean-scale bound for small `c₀`.

### 4.2. Deterministic outputs

In (6) take `k=k₀` and each product

    x=l₀ ∏_{i∈I} l_i,           I⊆{1,…,m}.

Every requirement holds, `x≤L≤X^.001`, and `x<y`. Thus all traces are distinct as in §3. Moreover `t<2Q` since `t≤4k₀x²+1` and `Q≥3p/N₀`: for this denominator V the positive odd numerator U in (7) is even the least odd one above `4VB/Q`. The outputs use both new integral coordinates, as follows.

The R digit gives SEED §5 with `r=3,h₀=79>8r²,n=(R+1)/(3·79)`, unnormalized `K=(79p+9)/(4R)`, ends `1,R`. Indeed `R≡2·79·3−1 mod 4·79·3`. Its no-reuse conclusion applies since K exceeds its threshold `((R+1)r)^4/h₀`; the orbit is alone, of least root three. The new payments have least root one; this cannot be the old orbit. The `z₀` digit supplies the exact three by §2. The w digit also gives ★ with letters `1,(p+1)/w,(w+1)/4`, so the **unrestricted** odd minimum is one. These primes are not evidence about the minimum in a Type II failure.

In every full prescribed class, primes admitting **any** double trace have negligible count compared with the clean-scale lower bound. Indeed the kernel must exceed b by its negative character; use SEED Theorem D with `B=b`, `ε=1/2` and `L≤X^.001`. The remaining task is to avoid all the smaller denominators while retaining these prescriptions. This needs control of the **overlaps** with the many planted prime digits.

## 5. Counting all small anchors, including the large slopes

Write k again for a candidate multiplier and count `V≤Y`. At an actual payment `k>b`, by the square digits and §1. With `W=(log(2X))^(1/4)`, the small entries in §4 therefore require `A≤W` since `B≥k`. Also `q≤AW`: if instead `Q≤W`, use `j=AQ−c q>0`. Since `0<s≤H`,

    (4kA−q)V/(q+A) ≤ U < 4kAV/q,    M=4kH ≫ k² V A²/(q+A).         (8)

Thus `U>V`. Fix q,A,k,V, and choose `s|q N` where `N=q²+4kA²`, determining U, and `t|D`, `D=U²+4k V²`. There is **at most one** class of p mod M for these data. Indeed

    p = 4kx j − N t/s,         U j≡A t mod s,

by (2)–(3), using `q x+A=VN/s`. Here `(U,s)=1` by `s=4kAV−qU` and `(U,4kAV)=1`. Discard nonintegral possibilities. This is the dependence between distinct frames needed below; giving each Q its own price instead would not give the convergent k sum.

First remove `k>X^.2` with no congruence restrictions on p. For `k≤X^.8` the divisor bound gives total (the `X^o(1)` includes all q,A,V, the choices of s,t and the loss in `1/M` from `(q+A)/A²`)

    X^o(1) ∑_{X^.2<k≤X^.8} (1+X/k²) ≪ X^(.8+o(1)).

For larger k use dyads `K<k≤2K` up to `k≤X`. Here `c≪X/K` and `Q≪W c` by (8), since `y≥1` implies `(U−V)Q≤(4kV+U)c`. At fixed q,A,c,Q,V, put `j=AQ−q c>0`. Choose the smaller of s and x, at most `√H≪X^o(1)√K`. In either case there are only `X^o(1)` possibilities for t:

    t | V Q j+c² s              if s is fixed,
    t | V j(x Q−c)              if x is fixed.                        (9)

Indeed `A t=U j−c s`, `t|VQ+U c`. Multiply the latter numerator by j for the first formula; for the second use `A U=x s−q V`, so

    A² t=(x j−A c)s−q V j,     (x j−A c)(VQ+U c)=V j(x Q−c)+A c x t.

In particular `x j>A c`, so the two integers in (9) are nonzero. Either fixed letter and t now determine U,s and hence k uniquely. The total on this dyad is `≪X^{o(1)}(X/K)²√K≤X^(.8+o(1))`. Even in a single prescribed class this whole large-k cost is negligible.

## 6. The smaller slopes and the simultaneous avoidance

Let `k≤X^.2`, so `M≤X^.41` for large X. For **each** complete schedule of the auxiliary primes, use the number of acceptable full classes times `X/(φ(L) log X)` as the unit for counting primes. This is a lower bound up to an absolute factor by the clean scales. Let `L_*` denote the product of the four auxiliary primes in the table and all the `l_i`, excluding the small-digit part. A candidate class mod M from §5 costs at most

    ≪ τ(M)² gcd(M,L_*) / M                                          (10)

in these units. For a nonunit class there is no prime in range; otherwise Brun–Titchmarsh at `lcm(L,M)` gives cost `≪φ(gcd(L,M))/φ(M)` per compatible class, before multiplying by the compatible fraction. At small odd primes through b this fraction saves `2/(ℓ−1)` per common prime ℓ, up to a constant for 840. This proves (10) since `M/φ(M)≤2^ω(M)≤τ(M)`. No independence on the prime interval was assumed.

Average (10) over the schedules. Each of the four table primes costs in expectation `O(1+ω(M) log b)` in the gcd, independently of the others. Conditional on the table, a specified subset of j distinct primes from `(E,2E]` is included in the `l_i` with probability at most `(b^{C″}/E)^j`, by the sample sizes and sampling without replacement. Expanding the gcd as a product of `1+(l−1)1_{l selected}` over prime divisors l of M in that band gives an expected multiplier at most

    (1+2b^{C″})^(log M/log E) ≪_ε k^ε,

by (8) and `log V≤b^δ`. Consequently the expected gcd in (10) is `≪_ε b^(4δ+ε) k^ε` for every fixed ε, using `ω(M)≪log k+b^δ` and adjusting the smaller internal exponents.

**Summing over V.** The point of using `s|q N` is that s can now be fixed before V. For an absolute C and each fixed ε,

    ∑_{V≤Y} τ(M)² τ(D) /V  ≪_ε  k^ε (log(2Y))^C,                     (11)

where only admissible V from (8) with `U=(4kAV−s)/q` integral are included. For `V≤k` the ordinary divisor bound suffices. For larger V, take dyads `Z<V≤2Z` with `Z≥k`. By `qH=V N−A s`, `q²D=4k N V²−8k A s V+s²`, use the polynomial

    R₀(v)=(v N−A s)(4k N v²−8k A s v+s²).

Its discriminant is nonzero: the quadratic has discriminant `−16 k q² s²` and takes value `s² q²/N` at `A s/N`. Its coefficients and nonzero content are polynomially bounded in k. Divide out the content to obtain a primitive cubic R; the summand's numerator is at most `O_ε(k^ε τ(|R(V)|)^3)` by submultiplicativity. The values used are nonzero and of size `≤Z^16` for large Z by `q,A≤k, N≤5k³, s≤5k⁴`.

For `1≤n≤Z^16`,

    τ(n)^3 ≪ ∑_{d|n, d≤Z} τ(d)^99.

Indeed at most 32 prime factors counted with multiplicity exceed `√Z`; greedily group the rest into at most 33 blocks of product at most Z (each completed block before the last exceeds `√Z`). Raise the largest divisor count on a block to the indicated power. Thus the dyadic mean of the cubic weight costs

    ≪ ∑_{d≤Z} τ(d)^99 ρ(d)/d,

where ρ counts roots of R. At primes off the discriminant there are at most three roots at every positive power. At any prime ℓ there are at most `3 ℓ^{e−⌈e/3⌉}` roots mod `ℓ^e`: four roots in distinct classes mod `ℓ^⌈e/3⌉` would by Lagrange interpolation make every coefficient divisible by ℓ, since each denominator has valuation at most `3(⌈e/3⌉−1)<e`. The Euler product is therefore at most a fixed power of `log(2Z)` by Mertens, times

    ∏_{ℓ|disc R} (1+O(ℓ^(−1/3))) ≪_ε k^ε.

Here the good-prime Euler factors are bounded by `1+O(1/ℓ)` and the bad ones by `1+O(ℓ^(−1/3))`, with absolute constants. The discriminant is polynomial in size. Summing dyads and adjusting ε proves (11), with no dependence of C on δ.

Now sum (10) using (11), the divisor bound on the number of s, and (8). The anchors cost `∑_{A≤W}∑_{q≤AW} (q+A)/A² ≪ W³`. Thus the expected relative cost is

    ≪_ε W³ b^(4δ+ε) (log(2Y))^C ∑_{k>b} k^(−2+ε)
      ≪_ε b^(−1/4+(4+C)δ+2ε) = o(1)

for sufficiently small absolute δ,ε. Thus some schedule leaves primes even after both exclusions in §§4–5 and every smaller-k test. Since `Y>exp((log p)^(δ/2))` for large X, this proves §4. ∎

**Remaining pointwise gap.** The fan is supplied, for example, on every depth-three D substitution of §2. For `s=1` the progression of trial letters is exactly `3x+1=N V` at that anchor. Even when k and a root class mod h are available, the specific integer `(ph+1)/(4k)` must have a divisor in the intersection of those classes. This is B2, not a consequence of §3's density calculation. A next test on a hypothetical global minimum with D is to use the **other** depth-three substitutions on the same pair, especially those retaining the depth-five state but changing the first two powers as in [CORE](../z126/CORE.md) §2. For each such anchor collect the first classes (5) at the same k; can the actual inverse faces be forced to meet their union, or does disjointness force a cheaper red join? The large gap in §4 covers all the indicated **small** fans but not arbitrary new anchors, and its primes already have cheaper joins. I cannot force either alternative.
