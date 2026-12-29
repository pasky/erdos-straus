# SCARCITY — which starts can possibly finish on their own level?

## §0

Result: The same-rich-level question in FRONTIER §7 after z127 has a negative answer: outside a power-saving exceptional set of primes **no** ES solution contains **any** window denominator with as many distinct squarefree divisors as [BANK §8](../z127/BANK.md) supplies, and in fact almost everywhere all linear-size denominators have only polylogarithmically many divisors.

Label: PROVED rel. the classical divisor bound, Mertens, PNT in fixed progressions and the elementary moment of [z80 EXTREME §1](../z80/EXTREME.md), with [z81 GEOM_COMB §7](../z81/GEOM_COMB.md) a related gap application. No novelty claimed for reverse incidence. The conclusion is about transfers, not ES exceptions.

Scope: All positive triples, both types, any slot x≤Cp prime to p (C fixed). Not a theorem about p times a slot, or a changing level with no richness requirement. No change to either LEAST record, BANK's supply or the implication from a paid root. In particular leaving the level, thinning it, or restricting to a sparse set of hard inputs are **not** ruled out. ES remains open.

Result (§3, PROVED rel. PNT, elementary divisor bounds, quadratic Gauss sums and reciprocity): With the odd primorial F through δ log X planted (`0<δ<1/4`), at almost all primes 1 mod 4 in `(X,2X]` the minimum Type II state cost is `F/2^{ω(F)}` up to log powers, even allowing all p-free levels with x≤Cp for the lower bound. This is a separate almost-all result, not a STATUS record.

Review: none yet; cross-review requested.

Triage: REFUTATION of the proposed universal same-rich-level target (posed as a question, not a theorem), scoped to retention of the richness. No STATUS theorem downgraded.

STATUS delta: §4 record the distinction between the false target and the valid construction.

|Screen|Where|
|---|---|
|F1 odd squares|Upper bounds only. The splitting of divisors of px into factors of x and at most one p uses prime p; there is no demand for a strict witness at a square.|
|F2 numerator eight|The same reverse counting idea for other numerators would not imply positivity at 131 or 241. The starts in question use 4.|
|F3 composite|No claim at 4545 or for general composites.|
|F4 restricted|All ES solutions are counted, so a restriction can only decrease the number of inputs. No restricted minimum or zero is assumed.|

There is no transfer of an average to every p: an upper count of the primes where a construction **can** pay suffices to refute its universality. No finite menu, character-to-divisor inference, independence of shifts or heuristic factorization model.

## 1. Reverse the direction of the count

Fix `C≥1`. Let `p∈(X,2X]` be prime, and suppose a positive ES solution has a denominator `x≤Cp`, `p∤x`. Write `k=4x−p>0`. Then `(k,px)=1` (p odd). A completion forces two divisors of px whose sum is 0 mod k. Indeed

    (ky−px)(kz−px)=(px)²

and dividing the first positive factor by px gives a ratio of two divisors of px, congruent to −1. Cancel common factors in the ratio. Its terms are now coprime. Up to order they are either `a,b` or `pa,b`, with `ab|x`. Write `x=abc`. In the first case `k|a+b`. In the second, `p≡4x mod k` and `(b,k)=1` give `k|4a²c+1`. For any fixed x the number of possible p is therefore at most

    w(x)=Σ_{abc=x} (τ(a+b)+τ(4a²c+1)),                           (1)

since k determines p. This is precisely z80 EXTREME (1), here for arbitrary such slots without sorting or discarding Type I. In particular `w(x)≤X^{o(1)}` uniformly by the divisor bound. For **any** set S of x up to `2CX`, at most `|S| X^{o(1)}` primes can pay at a member of S. One can choose x after seeing p provided S covers all possible choices.

For log-scale estimates use `Σ_{x≤Z} w(x)² ≪ Z log^B(2Z)` for an absolute B, proved in EXTREME §1 for exactly this function. Briefly Cauchy over factorizations and then triples reduces to the third moment of the ternary divisor function and fourth moments of the two polynomial weights in dyadic boxes. Average in the larger active variable of scale V. The first is a shifted divisor moment. For the second, values are `O(V³)` with at most two roots mod each prime power; split factors greedily into boundedly many blocks of product ≤V after discarding O(1) primes >V. A largest divisor count among the blocks bounds the original fourth power by a constant times a fixed power of the block's divisor count. Sum over divisors ≤V using the root counts and Mertens. This gives only log-power losses; see the cited proof for details.

## 2. Consequences for all the starts at once

**Theorem.** For any fixed `0<c<1`, at most `X^{1−c+o(1)}` primes in the interval have such an x with

    ω(x) ≥ c log X / log log X.                                  (2)

For every fixed A there is B′ such that outside `O_{A,C}(X/log^A X)` primes every such x satisfies `τ(x)≤log^{B′}X`.

For (2), put `h=⌈c log X/log log X⌉`. Count numbers up to `2CX` with h distinct prime divisors by summing over their unordered h-subsets. Their number is at most

    2CX (Σ_{r≤2CX prime} 1/r)^h / h! ≤ X^{1−c+o(1)}

by Mertens and Stirling. Apply (1). For the second claim the number of eligible x violating the bound is `≪X log^{1−B′}X` by the elementary mean of τ. Apply Cauchy with the second moment above and take `B′>B+1+2A`. ∎

**What this refutes.** At `p≡1 (8)` and small fixed ε, BANK §8 supplies one `k≤p^{1/(4√e)+ε}`, `x=(p+k)/4`, with `≥exp(c_ε log p/log log p)` distinct squarefree `G|x` admitting roots `4Gu²≡−p mod k`. Hence `2^{ω(x)}` is at least this large. At **any** level with these size and count conditions (not just one chosen by the proof), (2) applies with any `0<c<min(1,c_ε/log 2)`. On all but `X^{1−c+o(1)}` primes there is no completion at any of them, including via different G, nonleast lifts, or the other type. In particular no `0<u<k/2` as in BANK §8 can divide `x/G`: otherwise `v=x/(Gu)` satisfies `k|u+v`, giving a completion. PNT in fixed classes gives the refutation even in each hard class.

Take `p≡1 mod 840`, `p≡−3 mod 44` (compatible modulo 4). Then `x₃=(p+3)/4` is divisible by 11, and `11≡−1 mod 3` pays: take `y=4px₃`, `z=y/11`. These primes have positive relative density in the class. Thus the same-rich-level proposal fails on soluble inputs, not merely on hypothetical counterexamples.

**Quantitative change required for a planted alphabet.** Suppose `F=X^{δ+o(1)}` is fixed on the dyad, `0<δ<1`, and allow *any* starting x divisible by F. For fixed `0<η<δ`, even a different p-free slot `x′≤Cp` within `X^{δ−η}` of any multiple of F can occur on only `X^{1−η+o(1)}` primes. Indeed that neighborhood has this many candidates x′ before applying (1). Likewise retaining `gcd(x′,F)≥X^η` costs the same bound by a union over `τ(F)` divisors. This applies to the actual primorial in BANK §8: for p in a dyad take the common odd primorial up to its lower-end cutoff, dropping at most one prime (ℓ), so only `O(log X)` lists, all of the same exponent by PNT. It does not exclude a large change, nor does the restriction to `x′≤Cp, p∤x′` control all other slots.

## 3. How far is a typical primorial start from zero?

**Theorem (PROVED, elementary apart from PNT for the scale of F).** Fix `0<δ<1/4`, `C≥1`. Write

    L=log X,   Y=δ L,   F=∏_{3≤r≤Y prime} r=X^{δ+o(1)},   n=ω(F).

For a prime `p∈(X,2X]`, `p≡1 (4)`, minimize e over the following Type II states, with the convention that an empty minimum is infinity:

    k>0,  x=(p+k)/4≤Cp,   F|x,  G|x squarefree,
    x/G=uv+ke,   k|u+v,   0<u<v,   e≥0.                           (3)

Variables are integers. These are [REMDESC §1](../z116/REMDESC.md) states with `t=k`, **not** the cap of a rational denominator. Since the window is intended to be p-free, require `p∤x`. Write the minimum as M. For every fixed `A>0` and some `B=B(A)`, all but `O_{A,C,δ}(X/L^A)` primes in this class have

    F 2^(−n) L^(−B) < M ≤ F 2^(−n) L^B.                          (4)

For the upper bound we can require `F≤k≤F L²`, `G|F`, `G≤F^.6`, `0≤e<u<k/2`. The lower bound charges *all* allowed k, all lifts and even all G, without requiring squarefreeness. The scale of the gain `2^n` is the size of the squarefree divisor family of F. It does **not** come close to paying F. This is a result over inputs; in particular, neither inequality is a pointwise guarantee at a hypothetical least failure. The upper construction uses a flexible composite k; it need not be the same k or have the prime structure of BANK §8. With δ small enough the displayed upper windows and G meet the BANK size constraints. Analogous formulations at other alphabets are not asserted.

### 3.1 Lower bound: even with unplanted factors

Put `E=F 2^(−n) L^(−B)=F^{1−o(1)}`. For `u<F^.6`, enumerate the `O_C(X/F)` possible x. Per x there are `X^{o(1)}` choices of `G|x`, and per G,u we have `k|x/G+u²` and hence at most `X^{o(1)}` choices of k, each determining p. This costs `X F^{−.4+o(1)}` inputs, without imposing any bound on e.

For larger u put `j=(u+v)/k`, `g=(F,G)`, `D=F/g`. Write `G=gh` and `H=ujk−u²+ke`. Then `D|H`, `H≥ujk/2` and

    h ≤ 4CX/(g u j k),      (k,F)=1.                              (5)

For fixed `g|F`, j,k, and a dyadic interval `[U,2U)` with `U≥F^.6`, the number of `(u,e)` with `0≤e≤E` and `D|H` is `≪UE/D`. If `E≥D`, count e directly. Otherwise `D>E=F^{1−o(1)}`, and

    e ≡ k⁻¹u²−ju mod D.

For clarity, count by additive character orthogonality. The zero frequency contributes `O(UE/D)`. For `0<l<D`, completing the u-interval gives an upper bound

    ≪ (1+U/D) log(2D) √(D gcd(l,D))

for the absolute value of the quadratic sum. Indeed a complete sum with any linear twist has magnitude ≤`√(D gcd(l,D))` by squaring and summing the linear phase at each difference (D odd); the normalized Fourier 1-norm of a remaining interval is `O(log(2D))` by the geometric series. The e-interval contributes `≪D/min(l,D−l)`. Thus, including the normalization, all nonzero terms cost

    ≪ (1+U/D) √D τ(D) log²(2D) = o(UE/D),

since `Σ_{l≤D/2} √gcd(l,D)/l ≪ τ(D) log(2D)` by summing over divisors. This proves the claimed bound with room to spare.

Use (5) for every counted pair. The upper bound for h may be used without a rounding term since h is positive. We get `≪_C XE/(Fjk)` per U,j,k,g. Summing over `O_C(L)` intervals and `j,k≪_C X` and `2^n` choices of g gives `≪_C X L^{3−B}`. This proves the lower half of (4) with `B>A+4`. It did not use any randomness of remainders.

### 3.2 Upper bound: finding full sign rank in a few adjacent progressions

Let `J=⌈log Y⌉`. For p as above take the unique `k₀∈[F,5F)` congruent to `−p mod 4F`, and try `k_i=k₀+4Fi`, `0≤i<J`. All are odd and coprime to F. Except at `O_A(X/L^A)` inputs there is one k on the list with

* `ω(k)≤n/20`;
* the sign vectors `((r/t))_{t|k prime}`, for primes `r|F`, span the full binary sign space.

Here and below Legendre signs use componentwise multiplication. To discard any k with too many distinct factors, sum `2^{ω(k)}≤τ(k)` through `5FJ`, using the bound `O(FJ log(2FJ))` and charging `O(X/F)` inputs per possible k. The loss is smaller than every log power.

Failure of sign rank implies an odd squarefree `d>1` dividing k with `(r/d)=1` for every prime `r|F` (Jacobi symbol). Thus `d>Y`; call all such possible d bad, requiring `(d,F)=1`, `d≤5FJ`. On each dyad `[T,2T)` meeting that range there are at most

    ≪ T exp(−c log T/log log T)                                  (6)

bad d with absolute `c>0`. Indeed use just the odd primes up to `(log T)/4≤Y`, product `≤T^.4` eventually by PNT. For d of either fixed odd class modulo 4, reciprocity prescribes one sign at each such prime, cutting the number of CRT classes by at least the factor two per prime. Count full periods and at most one more. Consequently `R=Σ_{bad d} 1/d ≪ exp(−c′ log Y/log log Y)` by dyadic summation (reduce c′ if needed).

For `d>exp((log Y)²)` this reciprocal tail is smaller than every negative power of Y by the same estimate, so counting all multiples through `5FJ` and charging `O(X/F)` inputs each disposes of these d. For the remaining d, if every k fails, choose a bad `d_i|k_i` for each i. These d's are pairwise coprime: any common prime exceeds Y and divides `i−j` at two different indices. Their product is at most `exp(J(log Y)²)<F`. For each such tuple, k₀ is in one class modulo that product, costing `≪F/∏d_i` choices. The union costs `≪X R^J ≪_A X/L^A`. This proves the assertion. **All these counts are over integers** before restricting to primes. Choose the first good i deterministically in each remaining class p mod 4F.

### 3.3 Upper bound: many short lifts, then a second moment

Fix a selected k. Write `x=Fm` so `p=4Fm−k`. Work first with a fixed residue of m modulo k, coprime to k as it must be at prime inputs. For every such residue at least `2^{n−2}` distinct pairs `(G,u)` satisfy

    G|F,   G≤F^.6,   0<u<k/2,       Gu²≡−Fm mod k.                 (7)

Indeed reserve `s=ω(k)` primes of F whose signs are a basis. For at least half the subsets of the other primes, their product is ≤`√F` by pairing complements. Adjust each by a subset of the reserved primes to make `−Fm/G` square at each prime of k. This costs a factor at most `Y^s≤F^{.05+o(1)}` by PNT. Each G has `2^s` roots, by lifting at each odd prime power, half in the required interval. This proves the count. Use **all** pairs in (7).

Except for at most `k F^{−.05+o(1)}` residue classes m mod k every such pair has `d_i=(u_i,F/G_i)≤F^.05` (subscripts i now index pairs). Indeed for every possible G and divisor `d|F/G` above the bound there are at most `k/d` multiples u, each specifying one m mod k. There are `≤4^n=F^{o(1)}` choices of G,d. Further, for two distinct pairs,

    gcd(u_i,u_j) ≤ √(k F^.6) ≤ F^{.8+o(1)}.                       (8)

Dividing the congruence `G_i u_i²≡G_j u_j²` by the square of the gcd is legal since both are units at k. The divided integer difference is nonzero by squarefreeness and positivity, and at least k in absolute value. This gives (8).

In one remaining class put `m=m₀+kt` and vary t in the interval prescribed by `X<4Fm−k≤2X`, of length `N≍X/(Fk)`. For each pair let `e_i` be the residue in `[0,u_i)` of

    ((F/G_i)m₀+u_i²)/k + (F/G_i)t   mod u_i.

This is exactly the compact cost: the integer division by `u_i` has quotient `j_i≥1` since `G_i k²=o(X)`. Setting `v_i=j_i k−u_i` gives (3), `v_i>k/2`. Write `E′=F 2^(−n) L^B`. If any `u_i≤E′`, we are done on this entire class. Otherwise `e_i≤E′` selects `s_i=E′/d_i+O(1)` residues of t mod `r_i=u_i/d_i`, the inverse image of consecutive residues under an invertible affine map. Indeed the outputs are one fixed class mod d_i and, after subtracting its representative and dividing by d_i, the slope is a unit mod r_i.

Take t uniform on the interval's integers. Put `P_i=s_i/r_i`. Its success probability is `P_i(1+O(r_i/N))`. For a pair of indices let `g=gcd(r_i,r_j)`. Each class mod g occurs among the selected residues of t mod `r_j` at most `s_j/g+1` times by the consecutive-residue description. Thus the joint probability is at most

    P_i P_j (1+g/s_j)(1+O(r_i r_j/N)).

Indeed count compatible residue pairs and use the common period `r_i r_j/g`. Uniformly `g/s_j≤F^{−.15+o(1)}` by (8), and `k²/N≪ F^{4+o(1)}/X` is power-saving by `δ<1/4`. Hence the variance of the number of successes is at most its mean plus `O(X^{−c_δ})` times the squared mean for some `c_δ>0`. The mean is `≫ 2^n E′/k ≫ L^{B−2}`. Chebyshev bounds the fraction of failures by `O(L^{2−B}+X^{−c_δ})`.

Sum over all m classes and selected k. For each k the discarded classes cost `O((X/F) F^{−.05+o(1)})` inputs; there are at most `4F` selected k since the choice depends only on p mod 4F. The failure fractions are uniform over these intervals of integers, so they also give the required **absolute count** of exceptional primes. As `F L²=o(X)`, the constructed x fits `x≤Cp`. This finishes (4). ∎

**Boundary of the result.** A positive cost is not an ES witness, even if it is an exponentially small fraction of k in n. The lower bound does not apply to weaker levels merely because they share *some* small primes. In particular (4) says nothing at F=1. It also does not deny that a specially selected divisor-rich start could help at a prime in the exceptional set or supply a move to an unrelated denominator. No extension of the almost-all argument to each p is used.
