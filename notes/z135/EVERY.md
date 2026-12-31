# EVERY — large prime factors are necessary in each individual slot

## §0

Result: For every `0<κ<1/4` there are infinitely many soluble primes `p≡1 (840)` such that **in every positive solution, every denominator has a prime factor other than p exceeding `exp((log p)^κ)`**. At least two distinct such primes occur per triple. This holds jointly with the period and negative-word gaps of MESHES A.

Label: PROVED relative to [MESHES](MESHES.md) §§1–3 (Theorem A and its proof, reviewed at `876518ae2` and `64ecc5467`, fixes through `2ce6d43c4`, in particular z133 BYPASS's ordered squares, local selection and clean-scale prime transfer), [z128 SCARCITY](../z128/SCARCITY.md) §§1–2, MESHES §6’s elementary switch, standard Gauss reduction, the classical Weil–Estermann Kloosterman bound, divisor estimates and Mertens. No GRH or tuple hypothesis needed here. Internal record candidate, no external referee or priority claim.

Scope: A necessary cost in **ordinary denominators**, not just the period of a representation. The inputs are constructed, not prescribed. No bound on how many other primes work; no pointwise solution supply or new estimate on ES exceptions.

Review: Internal hostile cross-lab Opus [A](../../data/z135/xreview/REVIEW_EVERY_OPUS.md) `2ffc88e3a` and [B](../../data/z135/xreview/REVIEW_EVERY_OPUSB.md) `6778879d9`, both ACCEPT-WITH-FIXES on `f82b9d467`, §§1–5 including shifted probes, the balanced lattice estimate and all-slot deductions. A checked 4490 decompositions, Gauss reduction and four small residue-class counts; B checked 159 triples. No numerical asymptotic checks or re-proof of MESHES/SCARCITY internals. MESHES A was unreviewed **as written at the cited draft pin**; it has since passed separate reviews [A](../../data/z135/xreview/REVIEW_MESHES_OPUS.md) and [B](../../data/z135/xreview/REVIEW_MESHES_OPUSB.md) (full A and transfer/probe interfaces respectively, see MESHES §0). Here we modify it by choosing the pins by averaging and adding probes in step 5. Wording and notation fixes not separately re-audited.

Triage: RECORD (clause in the joint row, two internal cross-lab reviews; priority unchecked).

STATUS delta: in the joint period/height row add “At the selected primes of that row every denominator of every solution needs a prime other than p above `exp((log p)^κ)`, at least two such primes per triple (z135 EVERY §§1–5, PROVED rel. MESHES A and §0).”

## 1. Statement and comparison

Use `P⁺(1)=1`; a y-smooth number has no prime divisor above y. For a solution at p remove all p-factors from each of its three denominators. An elementary miss test for a proposed construction is whether **any one** of these reduced slots is y-smooth. It is not necessary to bound the height of the slot, the other slots or the search period. The reason for asking is that an initial divisor budget may be chosen deliberately smooth; a payment retaining it as a whole slot, without fresh large factors in that slot, is much stronger than a payment merely using some of its factors.

**Theorem.** Fix `κ,λ>0`, `κ<1/4`, `λ<1/3`, and `ε>0`; write `s=max(3κ,2λ)`. For arbitrarily large X, put `L=log X`. On at least `X exp(−L^{s+ε})` primes `X<p≤2X`, `p≡1 (840)`, the following hold simultaneously:

* There is a ★ solution. For the seven actual ET periods and short negative HJ words in MESHES §1 we have `P_ET(p)=H_ES(p)=f>exp((log p)^κ)` and `J(p)=A_min(p)=g>exp((log p)^λ)`, with **one** choice of the two prime pins f,g on the dyad.
* Every solution requires a prime `>y=exp((log(2X))^κ)` in each reduced slot, and at least two distinct primes `>y` in the union of those slots.

The signs through `(log p)^s` after the fixed initial square block in MESHES A can still be prescribed. We choose the pins, not arbitrary preassigned f,g. No claim is made that the same large primes must be used by different solutions, nor that each slot has its own private prime.

**Comparison.** MESHES A already supplies the first bullet without our requirement on slots. Applying its criterion on periods literally would miss even a *small* Type II p-slot: the period is four times its reduced value **minus one**, which need not be smooth. And in Type I the larger p-free slot can be of order `p²`; the reverse bound from SCARCITY at `O(p)` does not cover it. MESHES B §6 instead restricts two of three factors on the Y face, with `κ<1/5`. Here we use its small-k switch where it applies, then handle the balanced divisor range by counting integral unimodular bases with a congruence on the off-diagonal entry. For the underlying form compare [HN, SL₂ form](../../paper/es-typei-heegner-note.tex); we need no spectral hypotheses. The many squarefree triples of [z129 PACK](../z129/PACK.md) concern disjointness between solutions at typical inputs, not smoothness at the most restrictive inputs.

Screens: F1, the initial ET exclusions use the unit-square obstruction, and pins supply actual negative signs. F2, the positive witness uses exactly 4, with no assertion at 8/131 or 8/241. F3, primality is needed for the split into one or two p-multiples. F4, no assertion universal in p, even for one restricted shape at 409, 2521 or 3361. The proof varies p only to disprove a necessary feature of certain proposed universal methods.

## 2. A shifted smoothness exclusion on the same fibre

Refer to the notation of MESHES (2), reserving `a₁,c₁,d₁` here for its three **exponents** a,c,d. Choose them with strict margins there, in particular `a₁>κ`, `s₁=max(3c₁,2d₁)<min(s+ε,1−κ)`. Take `T=exp(L^{c₁})`, `M=exp(L^ρ)` with `max(4c₁,3d₁)<ρ<1`; thus `ρ−κ>s₁`. We may use `m≤100X` instead of `m≤p` for the exclusion of `P⁺(m)<f` by MESHES §3. We can **add** the exclusion

    no II2 hit with m≤100X and m+1 y-smooth.                           (1)

Indeed the II2 class at `m=4acd−1` is one of the ET atoms of [z78 WILD_ES §6](../z78/WILD_ES.md), with both orientations allowed. Below `F=exp(L^{a₁})` all periods are excluded already. From F through M add the indicated II2 atoms as probes, **even between F and T**. This does not require the probes to be disjoint from any previously listed events. The reason this works is the dyadic bound

    ∑_{F≤m≤100X, P⁺(m+1)≤y} 1/m ≪ L^C exp(−log F/log y),             (2)

by comparison to the corresponding sum over `m+1` and Rankin at `1/log y` (Euler factors and Mertens). Here C and subsequent constants in log powers are absolute or fixed in terms of the construction parameters.

There is a pin issue: either prime f or g may divide m. Paying even one pin size without summing could swamp the Rankin gain in (2). Choose the two primes independently uniformly among the candidates in their MESHES dyads and classes. For each fixed m, the expected cost of multiplying by `∏_{r∈{f,g}, r|m} r` is `≪L^C`, since there are at most `O(L)` prime divisors and the dyads contain `≫F/log F`, respectively `≫exp(L^{d₁})/L^{d₁}` candidates. The bound MESHES (3) in its §2 before pins is uniform in the lists; in particular this averaging needs **no** common realization of the safe path for different pins. The remaining factors on `1/m` (including II2 multiplicity) are bounded by a fixed power of `τ(m)τ(m+1)`: use `m/φ(m)≤2^{ω(m)}` and at most `τ(m+1)²` choices of a,c,d. Use Cauchy and the elementary harmonic divisor moments for both m and `m+1` in (2). The expected **upper bound** for total new pinned envelope is `≪L^C exp(−(1/2)log F/log y)=o(1)`. Select f,g with this bound up to a constant. This choice works before prescribing signs. The pointwise projection bounds of MESHES §2 then give the same total `o(1)` in expectation over the path, sufficient for step 5 there and the individual probe majorants of §3. In particular a probe identically true on a resulting fibre would have weight at least 1, so that case is not tacitly permitted. In particular **neither f+1 nor g+1 can be y-smooth** with the chosen pins: they would trigger just such an event, II2 at `m=f` with `(a,c,d)=(2,3,(f+1)/24)` or at `m=g` with `(a,c,d)=(2,1,(g+1)/8)` from the pinned ★. Both moduli lie below M.

For `M<m≤100X` use the same calculation with M in place of F **without** pin multipliers, simply counting integers per class at cost `O(X/m)` each. The loss is at most

    X L^C exp(−(1/2)log M/log y)=o(X exp(−L^{s₁+o(1)})).

This proves (1) on the required population after shrinking by a negligible fraction. The same small and large period stages for the original unshifted exclusions are unchanged.

## 3. Large slots and the small-divisor case

Put `ξ=.0001` and `Z=X^ξ`. Off a further set of size `≪ X exp(−Ω(L^{1−κ}))`, no p-free denominator `x≤10X` in **any** solution has a y-smooth divisor exceeding Z. Indeed the number of such candidate x is `≪X L^C exp(−log Z/log y)` by the union over divisors as in (2), and Cauchy with [SCARCITY §§1–2](../z128/SCARCITY.md) gives the result. This loss is again negligible. In the rest of the proof we may use this property for all solutions on one input.

Use the coprime ET arms `a≤b`, `(a,b)=1`, `a+b=ce`, and multiplier d. The table gives the ordinary slots after stripping p:

    II:  abd, acd, bcd,       4abd=p+e;
    I:   acd, bcd, abd,       4abd=pe+1.                               (3)

For completeness, in II write the two p-slots as `pDa,pDb`. For p-free slot x, `(4x−p)Dab=x(a+b)` and `(4x−p,x)=1`; thus `D=cd,x=abd,e=4x−p`. In I write the two p-free slots as `Da,Db` and the p-slot as `px`. Then `p|4x−1` and with `e=(4x−1)/p` one gets `eDab=x(a+b)` and the same cancellation. In both cases `a,b,c` are pairwise coprime. In II `x<p/2` by the reciprocals and `p∤abD` by the positive equation (`p∤x` and `p∤a+b` if `p|c` since `a+b≤x+1<p`); in I `p∤abd` by `4abd=pe+1`. The p-free slots are units by definition.

In II, `abd>p/4` is not y-smooth by the denominator exclusion. Also `bd≥√(abd)>Z`, so bcd is not smooth. The smaller p-multiple gives `m=4acd−1≤8abd<100X` and `me=p+4a²d`; this is an actual unit II2 hit (p does not divide ad). Thus acd is not smooth by (1).

In I define `k=4acd−p`. As in MESHES §6,

    ek=4da²+1,      bk=pa+c,      p/4<acd≤p/2+1/(2e)<p.               (4)

The small slot acd is not smooth. The period `4ad≤100X` gives a unit I1 hit by (4), so ad and hence abd are not smooth. If `bcd≤10X`, this slot is already covered by the denominator exclusion. In general if bcd is smooth then `c,d≤Z`, since both divide acd. In particular `a≫X^{1−2ξ}` and b is smooth and at least a. By multiplying prime occurrences until crossing Z choose

    q|b,       Z≤q≤Z y≤X^{2ξ},        P⁺(q)≤y.                       (5)

Write `a∼A, k∼K` for dyadic intervals, `A≍X/(cd)`. When `K≤A X^{−.01}` apply MESHES §6 (9)–(10) with this choice of Z and y: `kq|4cd a²−ka+c`, the discriminant `k²−16dc²` is nonzero, `(c,q)=(k,cd)=1`, and the number of classes for a is `≤2^{ω(kq)} √gcd(q,k²−16dc²)`. For fixed c,d,k summing over (5), using `kq≤A` since `2ξ<.01`, costs

    ≪ (A/k) 2^{ω(k)} exp(−log Z/log y+O(√L+log L)).

Indeed the Euler factors after Rankin are `1+O(1/l)` except `1+O(1/√l)` at primes l of the discriminant, of which there are `O(L)`. Summing k harmonically and then c,d costs only log powers times X with the same exponential gain. We count primes by `p=4acd−k`. It remains to justify the complementary range; no shortage of possible large balanced divisors is assumed.

## 4. Balanced counting by changing the basis

Take `K>A X^{−.01}`; by (4), `K≪X`. Put `E=d A²/K`, so `e≍E`. For fixed c,d,A,K,q we claim a bound

    ≪ A L^C τ(d)^C / q + X^.92                                     (6)

for the possible primes, before imposing any primality requirement. This suffices: the main term sums by Rankin over q and harmonic divisor moments over c,d, while the error absorbs `≤X^{4ξ}` choices of c,d,q and log powers of dyadic ranges.

Consider the positive integral symmetric matrix

    [ e     2ad ]
    [ 2ad   dk  ]

of determinant d. It equals `γᵀ Q γ` for `γ=(u,v)∈SL₂(ℤ)` with column vectors u,v and Q a Gauss-reduced positive integral symmetric matrix of determinant d. Write `α,β` for its diagonal entries and w for the off-diagonal entry. Then `2|w|≤α≤β`, `αβ≍d`; the form is comparable to `α x²+β y²`. The number of Q is `≪√d τ(d)^C L^C`: sum over `α≪√d`, bounding solutions of `w²≡−d (α)` by `≪ 2^{ω(α)}√gcd(d,α)` and summing via divisors of d (a constant handles 2). We count all such matrices and bases; each determines e,a,k, hence p.

The columns of γ have coordinate bounds

    u=(r,t):  |r|≤U₁, |t|≤U₂,       U₁≍√(E/α),   U₂≍√(E/β),
    v=(s,l):  |s|≤V₁, |l|≤V₂,       V₁≍√(dK/α),  V₂≍√(dK/β).

All four bounds are at most `X^.51` for X large, and `U₂ V₁≍A√d`. By (5), `q|b` and `e` is a unit modulo `m=dq` since `(b,e)=1` and (4) holds. The congruence

    uᵀQv ≡ 2dc uᵀQu   (mod m)                                       (7)

is necessary because `b=ce−a`: the target bilinear entry `2ad` is a multiple of d and after dividing the congruence by d we need `q|2b`. The constraint modulo d on candidate bases is retained, not just the one modulo q. Count only classes with `uᵀQu` a unit modulo m. Thus at most `m²` matrix classes are available: given u, columns v with determinant 1 differ by a multiple of u, and (7) specifies that multiple uniquely. No need for primitive Q at primes dividing d.

**Counting one class.** We show the bound `≪ U₂ V₁ L/m³ + X^.90` per class, uniformly for `m≤X^{3ξ}`. For `|r|≤X^.35` count primitive u and use at most `O(1+X^.51/max(|r|,|t|))` choices of v by the determinant, without any congruences. This costs `O(X^.86 L)` by harmonic summation.

For a fixed `X^.35<|r|≤U₁` in its required class, put `n=|r|`, `H=nm`. Prescribe `s,t,l` modulo m by `s₀,t₀,l₀`. Then `rl−st=1` requires

    st≡r l₀−1 (mod H),   s≡s₀, t≡t₀ (mod m).

We can drop the archimedean bound on l. On the full two-variable period H the congruence set has at most n points: s has n lifts, necessarily a unit at n, and `t=t₀+mT` then fixes T mod n. Here s,t are both nonzero since `|r|>1`, so `V₁,U₂≥1` may be assumed. The zero Fourier mode in the box for s,t contributes `O(U₂ V₁/(n m²))`. Summing over the one class of r costs `O(U₂ V₁ L/m³)`.

For a nonzero frequency pair `(i,j)` modulo H the complete sum on these points has modulus

    ≪ τ(H)^C m^3 √H √gcd(i,j,n).

To see this insert the two residue filters by additive orthogonality; frequencies change by multiples of n. For the congruence `st≡B=r l₀−1 (H)` partition by `g=gcd(s,H)|gcd(B,H)`, so `g|m`. The t-sum over g lifts vanishes unless g divides its frequency. On dividing by g one obtains g times an ordinary Kloosterman sum modulo `H/g` with first frequency the shifted s-frequency and second the divided t-frequency times `B/g`. At primes of n the factors g and B are units, so the gcd in Weil–Estermann costs at most `m gcd(i,j,n)`. This gives the displayed generous bound after summation over g.

Normalized interval Fourier coefficients for s (resp. t) are `≪1/|i|` at nonzero least absolute frequencies, and `≪V₁/H` (resp. `U₂/H`) at zero. The nonzero modes together therefore cost

    ≪ X^{o(1)} m^3 √H (1+X^.51/H)

per r, using `∑_{1≤i≤H} √gcd(i,n)/i ≪τ(n) log(2H)`. Summed over r this is `≪X^.78` by `U₁≤X^.51`, `H=nm`, and summing `√n` and `1/√n` separately. This proves the claimed one-class estimate. After the `m²` classes and all Q the main term is `≪ A√d·√d τ(d)^C L^C/(dq)` and the error `≪X^.92`, giving (6). Thus all the slot exclusions hold simultaneously.

## 5. One large prime cannot suffice

By SCARCITY again, discard p with a p-free denominator `x≤10X` divisible by the square of an integer `≥X^.25`. There are `O(X^.75)` such x by summation, so this costs a power saving. If there is a unique prime r above y among the three reduced slots, it divides all of them, so `r|d` by pairwise coprimality of a,b,c. On the p-free slot x below p (abd in II, acd in I), the part away from r is smooth and hence at most Z, so `r^{ν_r(x)}≫X/Z`. The exponent is one: for any exponent `n≥2`, the square root of the largest square divisor of `r^n` is at least `(r^n)^{1/3}`. Thus `r≫X/Z` and `r∤ab` in II, `r∤ac` in I.

In II the small slot abd now has `ab≤Z`, contradicting the II1 period `4ab` (a unit hit since `p∤ab`). In I the slot acd gives `ac≤Z`. If `r|b`, then by (4) and `r|d`, `r|pa+c` and `r|p+k`, so `r|ak−c`. But `k=(pa+c)/b≪Z²`, whence `ak=c` exactly. Then `a=1`, `k=c` by coprimality; `bk=p+c` gives `k|p`, impossible since `3≤k=c≤Z`. Thus b is smooth. By I4 with `4ab` smooth we must have `4ab>100X`, giving `k≪Z²` again.

In this last case b admits (5). For given a,c,k,q count d by

    kq | 4ca²d+c−ka = kb.

The coefficient has gcd at most 4 with the modulus, since `(ac,b)=(ac,k)=1`. As `kq≪Z⁴` the interval `d≤2X/(ac)` costs `O(X/(ackq))` per progression. Sum a,c,k harmonically and q by (2)'s Rankin argument with Z, losing only `X exp(−Ω(L^{1−κ}))` possible primes. This completes the proof. ∎

The result does not forbid two branches of a proposed construction using common factors. It says that a universal method must allow genuinely large prime factors even after choosing which slot to expose and even after discarding all powers of the input prime.
