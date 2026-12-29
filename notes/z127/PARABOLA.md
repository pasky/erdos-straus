# PARABOLA — two tests for a whole fan of determinant-p cuts

## §0

Result: At fixed p, anchor `(q,A)`, multiplier k and reduced positive slope `U/V`, **two divisions cover all positive frames (1)**. The §2 depth-three prefix gives the `(3,1)` fan, the same Q-set as CROSS (8) at `r=3,a=1`. For each fixed `0<δ<1/(4(4+C_τ))`, `C_τ=3·2^99+1`, put `κ=δ/2`. In each hard class a sparse set of arbitrarily large primes along clean scales has at least `exp(c₁(log p)^(1−2δ))` distinct Type I traces from that single fan, yet **every** (2) with `V≤exp((log p)^κ)` and `min(q,Q),min(A,B)≤(log p)^(1/4)` misses. The ceiling for κ is of order `10^(−31)`; the floor is purely asymptotic and ineffective, with no practical numerical interpretation.

Label: PROVED. §§1–3 arithmetic elementary including quadratic reciprocity, §3 last paragraph additionally fixed-AP PNT; interpretation rel. [CROSS](../z126/CROSS.md) §§1–2 (corrected version), [OFFAXIS](../z124/OFFAXIS.md) §§1,2,4, [TILT](../z124/TILT.md) §§1,3, [SEAM](../z123/SEAM.md) §1, [MIN](../z126/MIN.md) §2 including their word/realization inputs. §§4–6 additionally use quadratic reciprocity, the ordinary divisor bound, Mertens, Brun–Titchmarsh, fixed-AP PNT, Linnik, Siegel–Walfisz, [SEED](../z126/SEED.md) §§1,5,6 (including Theorem D and its upper-bound sieve and Siegel inputs for absence of doubles; clean scales of [STEER](../z111/STEER.md) §4 including Landau–Page, log-free zero density and smoothed explicit formula). Ineffective. No priority claim.

Scope: At an arbitrary prime the arithmetic is constructive **given a successful slope and multiplier at the anchor**, not a selection theorem. The family with the denominator gap varies p to separate two methods; those primes are soluble by construction. No density or every-large-X assertion for that family. The winding three there is exact, **not globally minimal** (a separate ★ hit), with no symmetric minimality claim. There is no proof or disproof of ordinary or eventual ES.

Review: Cross-lab Opus, all ACCEPT-WITH-FIXES on `b258956fb`.
* [A](../../data/z127/xreview/REVIEW_PARABOLA_OPUS.md) `286287dd0`: §§0–6 by hand, symbolic checks, §1 decisions at `p<1600,q≤15,A≤6,V≤5` (558 payments), CROSS replays at 32089 and 7681, §2 prefix and 30 three/42 one closures, 87 §3 constructions and an eight-subset toy planting. See A §1 for ranges and the worked (5) replays.
* [B](../../data/z127/xreview/REVIEW_PARABOLA_OPUSB.md) `0641b9220`: §§4–6 line by line, §1 and §3 arithmetic, §2 depth-three state; symbolic checks, 2,371,989 §1 decisions, 16-subset toy planting and 3,000 cubic root tests. [C](../../data/z127/xreview/REVIEW_PARABOLA_OPUSC.md) `5d81067a3`: §§4–6 line by line, symbolic checks, 2,239,050 §1 frame sets, 424 §3 constructions, 1,084 §5 payments and 2,933 cubic root tests. See B and C §1 for exact ranges. B/C did not check §2 realization or §3's density argument beyond their stated inputs.
* No independent re-audit of upstream geometry or analytic inputs, no numerical test of the asymptotic exclusion, no priority check. A F1–7, B F1–6, C F1–9 addressed; edits not independently reviewed.

Triage: BARRIER-SCOPED (§§4–6, merge with CROSS integer-slope and least-nonresidue-driven small Type I parameter exclusions; §§1–3 NULL, positive transfer in §3)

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

Here N is the quadratic norm, **not** CROSS's trace parameter. Reject if `t₀` is not a unit. Otherwise take the **least positive** representatives

    T=t₀ mod M,                 J=d/t₀ mod M.                        (5)

Try only `t=T` or `h=J` in `t h=d`, recovering the other by division. Retain `t≡t₀ mod M`, recover the unique frame, and test positivity in (1). These checks are necessary and sufficient for some payment by (2). In particular there is no further factoring, search over Q or integrality test on y.

**Proof.** Two frames differ by `(ΔQ,Δc)=(4kA,−q)n`, hence `Δt=M n`. At a payment `p∤N` by the sign. If `p|H`, then `H=s x` and `p∤x` force `p|s`. Now `qH+A s=V N` gives `p|V`; from `s=4kAV−qU` and `p∤q` we get `p|U`, contradicting `(U,V)=1`. Thus `p∤H`. The transformation `(V,U)→(H,t)` has determinant p, so `(H,t)=1`. Also `(t,4k)=1` since `(Q,4k)=1` by (1). Thus the unit guard and (5) are necessary. Now `4kH²+s²=N D` gives

    d=s(4kx²+1)/N < (4kH)².

At least one factor equals its first representative, since otherwise both exceed M. Conversely in a recovered frame, `t|D` and `4k V(VQ+U c)=D Q−U t`; since `(t,4kV)=1` by `(t,4kH)=1` and `(V,D)=1`, y is integral. Apply (3). ∎

Even to vary k one has the p-independent sieve `s|V N` and `(s,V)|(q,V)`, so `s|q N` at fixed k. At fixed slope instead put `g=(q,V)`. Then `e=s/g` is a unit in the one class `−Uq/g mod 4AV/g`, and `e x=H/g` determines x in one class too. If `H/g<(4AV/g)²`, the two first representatives again suffice for this *outer* search. Each e specifies k. This short-range condition is not needed for (5).

## 2. A whole fan on one word

For an inverse packet of CROSS (7) take `q=r,A=a` with r its root and a its small end. Equation (1) before restricting k is exactly CROSS (8)–(9): all positive frames in this orientation. We need no directed realization of the signed period. The cost compared below is the least root, not the numerical trace.

At **every** prime `p≡1 mod 24` the `q=3,A=1` fan also has the following positive realization on a depth-three prefix. In undoubled normalized runs put

    F=((p+2)/3),              G=(1,1).

In TILT §1 the complete-run state has `d=4,x=3,y=(p+8)/3,z=2`. It is the depth-three D of MIN §3: the normalized mates `−x,−y mod 8` are both 5, while the actual neighbors matched in TILT are both 3 mod 8. For **every** positive `Q<p/3`, `Q≡3 mod 4`, stop F at `l=(p+Q)/4`, keeping G. The matrix in CROSS §2 is `[−Q,−2;2B,−3]`, `B=l−Q`. These are actual intersecting cuts by the opposite signs on the images of zero and infinity, with the given orders of prefixes. They are the whole fan before k is selected. Individual realization on a containing word uses SEAM §1; we do not need an assertion about an order of simultaneous visits.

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

**Theorem.** Fix any `0<δ<1/(4(4+C_τ))`, `C_τ=3·2^99+1` from (11). This permits only tiny exponents (upper endpoint for δ about `2^(−103)`); the result is ineffective and only along a subsequence of scales. In **each** hard class there are arbitrarily large primes p of least nonresidue `≍log p` with the following simultaneous properties. There is no double inverse trace at p. A reduced root-three packet with small end 1 (before square normalization) has no ES completion at **either** integral coordinate anywhere on its orbit. On its `q=3,A=1` fan, also carried by one exact winding-three pair in §2,

* (7) gives at least `exp(c₁(log p)^(1−2δ))` distinct paying traces, for an absolute `c₁>0`, using a **common** k and h and the first branch `s=1`;
* **every** test (2) with `V≤exp((log p)^(δ/2))` fails, including all positive integer slopes, every Q, every `k|B` and every ordering of the diagonals and of the off-diagonals.

In fact the exclusion holds simultaneously on **every** (1) with `min(q,Q),min(A,B)≤(log p)^(1/4)`, including either ordering. This is a restriction on the chosen entries, not on all frames of all packets. The gap is not between two bounds for the size of the **same slope**: existence of a short rational representation is itself excluded. In particular with `κ=δ/2` the denominator floor in §0 is superpolylogarithmic.

### 4.1. Prime program

Use the clean scales in SEED §6: for arbitrarily large X and a fixed sufficiently large absolute `A₀>1000`, every reduced class modulo `L≤X^(1/A₀)` contains `≫X/(φ(L) log X)` primes in `(X,2X]`. Put

    b=c₀ log X,     Y=exp(b^δ),     E=exp(b^(2δ)),    m=⌊b^(1−2δ)⌋,

with `c₀>0` sufficiently small. The restriction on δ is justified in §6. Require p in the chosen hard class modulo 840 and square-unit digits at all primes through b (take `p≡1 (8)`). Four further primes, drawn independently and uniformly in the indicated sets, prescribe digits:

|prime|range and class|digit of p|
|---|---|---|
|`k₀`|`(b,2b]`|`−1/h_*`|
|`R_*`|`(2b,3b]`, `473 mod 948`|`−9/79`|
|`z₀`|`(3b,4b]`, `7 mod 12`|`−36`|
|w|`(4b,5b]`, `3 mod 4`|`−1`|

Each set has size `≫b/log b`. For each `k₀` fix a prime `h_*` larger than `N₀=9+4k₀`, `h_*≡3 (8)`, `(−h_*/k₀)=−1`, `h_*≤b^{C_L}` for a fixed `C_L`. Indeed choose a residue at `k₀` giving the sign and different from 3, and prescribe 3 modulo the first power of two above `N₀`. The first condition excludes `h_*=3`, so the second forces `h_*>N₀`. Linnik suffices. Hence `(-k₀/h_*)=1`, and the least nonresidue of p is in `(b,2b]` by reciprocity.

Now draw primes `l₀,…,l_m` in `(E,2E]`. For `l₀` prescribe `3l₀≡−1 mod N₀` and one root `4k₀l₀²≡−1 mod h_*`. For the others prescribe 1 mod `N₀ h_*`. Take `l₀` uniformly, independently of a uniform sample without replacement for the others. The two sets are disjoint, each of size `≥E/b^{C′}` for fixed C′ by Siegel–Walfisz: `N₀ h_* ≪ (log E)^((C_L+1)/(2δ))`, a fixed level once δ is fixed, with ineffective δ-dependent constants. At every such prime prescribe `p≡−1/h_*`. All divisions in this program are unit divisions; the modulus L of all prescriptions, including **one** copy of each odd prime through b and the factor 8, satisfies `log L≤(2+o(1))b` by PNT. Thus all choices meet the clean-scale bound for small `c₀`.

### 4.2. Deterministic outputs

In (6) take `k=k₀`, `h=h_*` and each product

    x=l₀ ∏_{i∈I} l_i,           I⊆{1,…,m}.

Every requirement holds, `x≤L≤X^.001`, and `x<y`. Thus all traces are distinct as in §3. Their slope denominators satisfy `Y<E/b²≤V=(3x+1)/N₀≤X^.001`, outside the exclusion. Moreover `t<2Q` since `t≤4k₀x²+1` and `Q≥3p/N₀`: for this denominator V the positive odd numerator U in (7) is even the least odd one above `4VB/Q`. The outputs use both new integral coordinates, as follows.

The `R_*` digit gives SEED §5 with `r=3,h₀=79>8r²,n=(R_*+1)/(3·79)`, unnormalized `K=(79p+9)/(4R_*)`, ends `1,R_*`. Indeed `R_*≡2·79·3−1 mod 4·79·3`. Its no-reuse conclusion applies since K exceeds its threshold `((R_*+1)r)^4/h₀`; the orbit is alone, of least root three. The new payments have least root one; this cannot be the old orbit. The `z₀` digit supplies the exact three by §2. The w digit also gives ★ (Type II, unaffected by the Type I exclusion) with letters `1,(p+1)/w,(w+1)/4`, so the **unrestricted** odd minimum is one. These primes are not evidence about the minimum in a Type II failure.

In every full prescribed class, primes admitting **any** double trace have negligible count compared with the clean-scale lower bound. Indeed the kernel must exceed b by its negative character; use SEED Theorem D with its kernel cutoff `B_SEED=b` (not the frame entry B), `ε=1/2` and `L≤X^.001`. The remaining task is to avoid all the smaller denominators while retaining these prescriptions. This needs control of the **overlaps** with the many planted prime digits.

## 5. Counting all small anchors, including the large slopes

Write k again for a candidate multiplier and count `V≤Y`. At an actual payment `k>b`, by the square digits and §1. With `W=(log(2X))^(1/4)`, the small entries in §4 therefore require `A≤W` since `B≥k`. Also `q≤AW`: if instead `Q≤W`, use `j=AQ−c q>0`. Since `0<s≤H`,

    (4kA−q)V/(q+A) ≤ U < 4kAV/q,    M=4kH ≫ k² V A²/(q+A).         (8)

Since `k>b>2W+1` for large X and `q≤AW`, (8) gives `U/V≥(4k−W)/(W+1)>2`. Fix q,A,k,V, and choose `s|q N` where `N=q²+4kA²`, determining U, and `t|D`, `D=U²+4k V²`. There is **at most one** class of p mod M for these data. Indeed

    p = 4kx j − N t/s,         U j≡A t mod s,

by (2)–(3), using `q x+A=VN/s`. Here `(U,s)=1` by `s=4kAV−qU` and `(U,4kAV)=1`. Discard nonintegral possibilities. This is the dependence between distinct frames needed below; giving each Q its own price instead would not give the convergent k sum.

First remove `k>X^.2` with no congruence restrictions on p. For `X^.2<k≤X^.8` the divisor bound gives total (the `X^o(1)` includes all q,A,V, the choices of s,t and the loss in `1/M` from `(q+A)/A²`)

    X^o(1) ∑_{X^.2<k≤X^.8} (1+X/k²) ≪ X^(.8+o(1)).

For larger k use dyads `K<k≤2K` up to `k≤X`. Here `c≪X/K` and `Q≪W c` by (8), since `y≥1` implies `(U−V)Q≤(4kV+U)c` and `U−V≥U/2`. At fixed q,A,c,Q,V, put `j=AQ−q c>0`. Choose the smaller of s and x, at most `√H≪X^o(1)√K`. In either case there are only `X^o(1)` possibilities for t:

    t | V Q j+c² s              if s is fixed,
    t | V j(x Q−c)              if x is fixed.                        (9)

Indeed `A t=U j−c s`, `t|VQ+U c`. Multiply the latter numerator by j for the first formula; for the second use `A U=x s−q V`, so

    A² t=(x j−A c)s−q V j,     (x j−A c)(VQ+U c)=V j(x Q−c)+A c x t.

In particular `x j>A c`. The first integer in (9) is positive, and for the second, (2)–(3) give explicitly

    V(x Q−c)=t(x y−A c h)=t(h q Q+1)/(4k)>0.

Thus both are nonzero. Either fixed letter and t now determine U,s and hence k uniquely. The total on this dyad is `≪X^{o(1)}(X/K)²√K≤X^(.8+o(1))`. Even in a single prescribed class this whole large-k cost is negligible.

## 6. The smaller slopes and the simultaneous avoidance

Let `k≤X^.2`, so `M≤X^.41` for large X. For **each** complete schedule of the auxiliary primes, use the number of acceptable full classes times `X/(φ(L) log X)` as the unit for counting primes. This is a lower bound up to an absolute factor by the clean scales. Let `L_*` denote the product of the four auxiliary primes in the table and all the `l_i`, excluding the small-digit part. A candidate class mod M from §5 costs at most

    ≪ τ(M)² gcd(M,L_*) / M                                          (10)

in these units. For a nonunit class there is no prime in range; otherwise Brun–Titchmarsh at `lcm(L,M)` gives cost `≪φ(gcd(L,M))/φ(M)` per compatible class, before multiplying by the compatible fraction. At small odd primes through b this fraction saves `2/(ℓ−1)` per common prime ℓ, up to a constant for 840. This proves (10) since `M/φ(M)≤2^ω(M)≤τ(M)`. No independence on the prime interval was assumed.

Average (10) over the schedules: the class mod M from each tuple `(q,A,k,V,s,t)` is schedule-independent. Each of the four table primes costs in expectation `O(1+ω(M) log b)` in the gcd, independently of the others. Conditional on the table, a specified subset of `a` distinct primes from `(E,2E]` is included in the `l_i` with probability at most `(b^{C″}/E)^a`. Indeed each of the two sampling sets has size at least `E/b^{C′}`; for a specified subset of size u in the second set, sampling without replacement costs at most `(m b^{C′}/E)^u`. An element assigned to `l₀` costs at most `b^{C′}/E`, independently, and at most one is allowed. Even summing over at most `2^a` assignments is absorbed by enlarging `C″`. Expanding the gcd as a product of `1+(l−1)1_{l selected}` over prime divisors l of M in that band gives an expected multiplier at most

    (1+2b^{C″})^(log M/log E) ≪_ε k^ε,

by (8) and `log V≤b^δ`. Consequently the expected gcd in (10) is `≪_ε b^(4δ+ε) k^ε` for every fixed ε, using `ω(M)≪log k+b^δ` and adjusting the smaller internal exponents.

**Summing over V.** The point of using `s|q N` is that s can now be fixed before V. For `C_τ=3·2^99+1` and each fixed `ε>0`,

    ∑_{V≤Y} τ(M)² τ(D) /V  ≪_ε  k^ε (log(2Y))^(C_τ),                     (11)

where only admissible V from (8) with `U=(4kAV−s)/q` integral are included. For `V≤k` the ordinary divisor bound costs `≪_ε k^(ε/2) log(2k) ≪_ε k^ε`. For larger V, take dyads `Z<V≤2Z` with `Z≥k`. By `qH=V N−A s`, `q²D=4k N V²−8k A s V+s²`, use the polynomial

    P₀(v)=(v N−A s)(4k N v²−8k A s v+s²).

Its discriminant is nonzero: the quadratic has discriminant `−16 k q² s²` and takes value `s² q²/N` at `A s/N`. Its coefficients and nonzero content are polynomially bounded in k. Divide out the content to obtain a primitive cubic P; the summand's numerator is at most `O_ε(k^ε τ(|P(V)|)^3)` by submultiplicativity. The values used are nonzero and of size `≤Z^16` for large Z by `q,A≤k, N≤5k³, s≤5k⁴`.

For `1≤n≤Z^16`,

    τ(n)^3 ≪ ∑_{a|n, a≤Z} τ(a)^99.

Indeed at most 32 prime factors counted with multiplicity exceed `√Z`; greedily group the rest into at most 33 blocks of product at most Z (each completed block before the last exceeds `√Z`). Raise the largest divisor count on a block to the indicated power. Thus the dyadic mean of the cubic weight costs

    ≪ ∑_{a≤Z} τ(a)^99 ρ(a)/a,

where ρ counts roots of P modulo its argument. At primes off the discriminant there are at most three roots at every positive power. At any prime ℓ there are at most `3 ℓ^{e−⌈e/3⌉}` roots mod `ℓ^e`: four roots in distinct classes mod `ℓ^⌈e/3⌉` would by Lagrange interpolation make every coefficient divisible by ℓ, since each denominator has valuation at most `3(⌈e/3⌉−1)<e`. The Euler product is therefore at most a fixed power of `log(2Z)` by Mertens, times

    ∏_{ℓ|disc P} (1+O(ℓ^(−1/3))) ≪_ε k^ε.

Here the good-prime Euler factors are bounded by `1+3·2^99/ℓ+O(1/ℓ²)` and the bad ones by `1+O(ℓ^(−1/3))`, with absolute constants. The discriminant is polynomial in size. Mertens therefore costs the exponent `3·2^99`; summing dyads adds one. Adjusting ε proves (11), with no dependence of `C_τ` on δ.

Now sum (10) using (11), the divisor bound on the number of s, and (8). The anchors cost `∑_{A≤W}∑_{q≤AW} (q+A)/A² ≪ W³`. Thus the expected relative cost is

    ≪_ε W³ b^(4δ+ε) (log(2Y))^(C_τ) ∑_{k>b} k^(−2+ε)
      ≪_ε b^(−1/4+(4+C_τ)δ+2ε) = o(1)

for any fixed `0<δ<1/(4(4+C_τ))` and ε sufficiently small in terms of δ. This upper endpoint for δ is about `1.3·10^(−31)`. Thus some schedule leaves primes even after both exclusions in §§4–5 and every smaller-k test. Since `Y>exp((log p)^(δ/2))` for large X, this proves §4. ∎

**Remaining pointwise gap.** The fan is supplied, for example, on every depth-three D substitution of §2. For `s=1` the progression of trial letters is exactly `3x+1=N V` at that anchor. Even when k and a root class mod h are available, the specific integer `(ph+1)/(4k)` must have a divisor in the intersection of those classes. This is B2, not a consequence of §3's density calculation. A next test on a hypothetical global minimum with D is to use the **other** depth-three substitutions on the same pair, especially those retaining the depth-five state but changing the first two powers as in [CORE](../z126/CORE.md) §2. For each such anchor collect the first classes (5) at the same k; can the actual inverse faces be forced to meet their union, or does disjointness force a cheaper red join? The large gap in §4 covers all the indicated **small** fans but not arbitrary new anchors, and its primes already have cheaper joins. I cannot force either alternative.
