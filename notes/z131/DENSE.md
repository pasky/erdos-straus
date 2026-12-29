# DENSE — a profiled divisor weight on actual locked arrivals

## §0

Result: At each sufficiently large hard prime, one can pool the first-drop constructions over products P of small split primes to obtain at least `X/(B L^.10)` **weighted** arrivals `X<b<2X`, `B|b`, with the precise local divisor weight W in §1.

Label: PROVED relative to Dirichlet GRH (external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed; deductions not formalized), the GRH prime-character estimate as in [z129 SIGN](../z129/SIGN.md) §2, PNT, partial summation, Stirling, CRT, Erdős–Turán, Cauchy–Schwarz, Markov, the pooled-lock argument of [z129 BIT](../z129/BIT.md) §2 and the unrestricted lock of [z129 CHARGE](../z129/CHARGE.md) §3 at `a0563abc2`. No effective onset.

Scope: A previously available strict first drop between selected levels, now with a weighted density in a much larger ambient set. Not an unweighted count of this order, not a second drop by itself, no minimum over levels, no compactness or ES conclusion.

Review: none.

Triage: NULL (partial descent input).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No split t in class 3 mod 4 at an odd unit square.|
|F2 numerator eight|The coefficient 4 is square; `4H−1` is used directly. No extra even-factor requirement or prediction at 131,241.|
|F3 composites|Prime p used for the sign projections and exact gcds. No prediction at 4545.|
|F4 restricted|Not an integral triple, much less ★, López or II₁. No restricted prediction at 409,2521,3361.|

All sampling, including the reciprocal sums of auxiliary primes, keeps p fixed. The large counts are of unpaid minima only. Even near squares, the tied divisor needed for a last payment is not inferred from a sign or a count of roots.

## 1. Weighted supply

Let p be prime in the six Mordell classes. At a direct `0<k<p`, `k≡3 mod 4`, `x=(p+k)/4`, use SIGN §1:

    T=1 or p,   G|x,   u>0,   k|T+4Gu²,   d=(u,x/G),   credit Gd,   debt u/d.

All variables are positive integers. A minimum is over **both** types and all lifts and credits at that k. Write

    L=log p,   w=log L,   X=p^.05,   a=.60,   D(a)=1−a+a log a.

Take fixed `0<η≤.01` and fixed integer `N≥1`. Partition `[0,1−η]` into N equal blocks of width `h=(1−η)/N` (right-closed except for admitting zero in the first). In the prime range

    M=[L²⁰,exp(L^{1−η})]

assign each prime r to the block of `(log log r)/w`. Call P profiled if it is squarefree, supported on M and has exactly `⌊a h w⌋` primes in each block. Set

    F(b)=b²+4p,    W(b)=max_{y>0} #{profiled P | F(b) : y<P≤2y},

where `P | F(b)` means divisibility. No splitting condition needs to be imposed in W.

Call b an arrival if for some H and primes q,t and profiled P we have two direct levels

    k₀=(p+4H²)/t,   k₁=(p+4H²b²)/m,   32X<m=Pq=4H−1≤64X,
    L⁸<t≤L¹⁶,     m|F(b),

with Type II (`T=p`) lifts `G=1`, `u=H,Hb` respectively attaining unrestricted minima, of `(credit,debt)=(1,H),(H,b)`. Thus for `X<b<2X` the entire first debt is credited and the minimum falls by a factor `>4`.

**Theorem.** Uniformly for integers `1≤B≤L^.15` and sufficiently large p (depending on η,N),

    ∑_{X<b<2X, B|b, b an arrival} W(b)
      ≥ (X/B) L^{−η−(1−η)D(a)+o(1)}  ≥ X/(B L^.10)   if η≤.005.   (1)

The first inequality holds throughout `0<η≤.01`; only the last uses `η≤.005`. Indeed `D(.60)=.09350…`. Unlike BIT's `≫1/w` of a fixed thin root set, (1) is measured on the scale `X/B` without a prescribed P. To use it one can exclude a bad set at **this same weight**. We do not replace W by 1 in (1).

## 2. One dyad per P

Fix a profiled P all of whose primes are split for `−p`, i.e. `(−p/r)=1`. Write `J=N⌊a h w⌋=(a(1−η)+o(1))w`. Here

    log P ≤ J L^{1−η}=o(L),    (P,B)=1,    Q=32X/P=p^{.05+o(1)}.

Use all split prime q in `(Q,2Q]`. We recall the estimates with the changed parameters. The classical GRH log-weighted prime error `O(√Y log²(DY))` for a nonprincipal character of modulus D at size Y, followed by partial summation, gives `≫Q/L` such q. Modulo P, and separately modulo each unit progression modulus used below for the old locks, they are equidistributed on units with relative error `p^{−.025+o(1)}`. In fact all these moduli are `p^{o(1)}` and coprime to p; projecting by the split sign introduces only twists ramified at p. The estimates are uniform in P.

**Old locks.** By BIT §2 a positive fraction of these q give `m=Pq≡3 mod 4` with `H=(m+1)/4` satisfying for some prime t

    L⁸<t≤L¹⁶,   t≡3 mod 8,   p+4H²≡0 mod t,   (H,(t+1)/4)=1.     (2)

Here are the details to check the interface. Use split primes t of that size and class with `∑_{r|t+1, r odd prime} 1/(r−1)≤C` for a large fixed C. They have reciprocal sum `≫1`: before the cutoff the sum is `(1/8+o(1))log 2` by GRH; primes `r>L` cost `O(1/L)` pointwise and for each odd `r≤L` the reciprocal mass of primes `t≡−1 mod r` in range is `≪1/(r−1)` by GRH. Summing with weights `1/(r−1)` proves the assertion. For each t pick a root in (2) with `4H−1` nonzero mod t, possible by the opposite signs. Modulo `4t rad((t+1)/4)`, demand that orientation, `m≡3 mod 4` and `m≠−1 mod r` for every prime `r|(t+1)/4`. These r are odd, and all prime factors of P exceed t. Among split prime q the fraction is asymptotic to

    1/(2(t−1)) ∏_{r|(t+1)/4} (1−1/(r−1)) ≫ 1/t

(product over primes), and `O(1/t)`; for distinct t,t′ the intersection is `O(1/(tt′))` by retaining just the orientations. Thus the number of admissible t per q has mean `≫1` and bounded second moment. Apply Cauchy–Schwarz and keep just one t per successful q.

**Root interval.** For each q sample all `2^{J+1}` roots `0<z<m` of `B²z²≡−4p mod m` uniformly. For `1≤j≤L`, the absolute Fourier coefficient at frequency j for `z/m` is at most

    ∏_{r|P} |cos(2π j z_r ((P/r)q)^{-1}/r)|,

with the inverse modulo r and `z_r` either local root. This is CRT with the last factor (at q) omitted. Over uniform units q mod P each factor has mean at most `1/√2` by its second moment since `r>L`; the factors are independent. Hence over **all** split prime q, before imposing (2), the mean absolute coefficient is at most `(1+o(1)) 2^{−J/2}`. Average Erdős–Turán over q **before** using Markov. The mean discrepancy is

    ≪ L^{−1} + (log L) 2^{−J/2} ≪ L^{−.20}.

Consequently all but `o(1)` of the q have discrepancy `≤L^{−.17}`. For the positive proportion also giving (2), the open interval `(X/(Bm),2X/(Bm))` for `z/m` has length `≥1/(64B)`, so there are `≫2^J/B` distinct `b=Bz` in `(X,2X)` with `m|F(b)`. This works for each P, even though its dyad for q changes.

**Minima.** Both displayed levels of §1 are integral, using `4H≡1 mod m` for the second; both are `3 mod 4` and in `(0,p)`. At the first, `t x₀=p(t+1)/4+H²`, so `(H,x₀)=1` by (2). At the second, `x₁=H I` with `m I=p+H b²`, giving `(I,b)=1`. Thus the displayed debt/credit values hold. For both, in CHARGE §3 notation `R≤p^{.2+o(1)}`, `x/k≤p^{.05+o(1)}`, debt `≤p^{.05+o(1)}`, `k≥p^{.95+o(1)}`. Hence both left sides in CHARGE (2) are `≤p^{.7+o(1)}` and the unrestricted lock applies.

## 3. Pooling, and exactly what can repeat

For each b all counted q are prime divisors of `F(b)≪p`, each `≥p^{.05−o(1)}`. Thus there are `O(1)` such q **over all P combined**. For a fixed q the possible P are profiled divisors of `F(b)` in `(32X/q,64X/q]`, hence number at most W(b). A tuple `(P,q,b)` was counted only once. The result so far is therefore

    ∑_{X<b<2X, B|b, b an arrival} W(b)
       ≫ (X/(BL)) ∑_{P profiled, split} 2^J/P.                     (3)

To estimate the sum, in each block the split primes in M have `∑ 2/r=(h+o(1))w` by GRH and partial summation. The first block loses only `O(log w)` from the lower cutoff, and the character error after reciprocal weighting from `L²⁰` is `o(1)` (integrate the GRH prime bound with modulus `4p`). For `j=⌊a h w⌋` ordered independent draws proportional to `2/r`, the probability of a repeated prime is `O(j²/(L²⁰ h w))=o(1)`. Dividing by `j!` thus gives block sum `(1+o(1))(∑2/r)^j/j!` over squarefree products. Multiplying the N block sums and using Stirling gives

    ∑_{P profiled, split} 2^J/P = L^{(1−η)a(1−log a)+o(1)}.

This proves (1). ∎

The saved power of L concerns an incidence count: if all actual arrivals were bad for a prospective exit, that bad set would have to support the left side of (1). Ruling this out requires a weight-compatible estimate, not the unweighted density of the bad set.
