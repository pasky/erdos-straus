# SCARCITY — which starts can possibly finish on their own level?

## §0

Result: The same-rich-level question in FRONTIER §7 after z127 has a negative answer: outside a power-saving exceptional set of primes **no** ES solution contains **any** p-free denominator `x≤Cp` with as many distinct squarefree divisors as [BANK §8](../z127/BANK.md) supplies, and in fact almost everywhere all such denominators have only polylogarithmically many divisors.

Label: §§1–2 PROVED rel. the classical divisor bound, Mertens, Stirling, PNT in fixed progressions and the elementary moment of [z80 EXTREME §1](../z80/EXTREME.md). Credit: §§1–2 apply the sparse-set transfer from that section and its §7 coverage lemma; [z81 GEOM_COMB §7](../z81/GEOM_COMB.md) is a related gap application. No novelty claimed for reverse incidence. The conclusion is about transfers, not ES exceptions.

Scope (§§1–2): All positive triples, both types, any slot x≤Cp prime to p (C fixed). Not a theorem there about p times a slot, or a changing level with no richness requirement. No change to either LEAST record, BANK's supply or the implication from a paid root. In particular leaving the level, thinning it, or restricting to a sparse set of hard inputs are **not** ruled out. ES remains open.

Result (§3, PROVED rel. PNT, elementary divisor bounds, quadratic Gauss sums and reciprocity): With the odd primorial F through δ log X planted (`0<δ<1/4`), at almost all primes 1 mod 4 in `(X,2X]` the minimum Type II state cost is `F/2^{ω(F)}` up to log powers, with the lower bound covering every k with **F|x** and x≤Cp. This is a separate almost-all result (BARRIER-SCOPED; STATUS delta none).

Result (§4): Outside a power-saving exceptional set **no** mark even shares **one** label with **any** BANK §8 start of (9), for each of the three start labels and every mark role (PROVED rel. §2's subset and divisor bounds, Mertens, Stirling and quadratic ideal theory). Not a multi-step trap.

Review: Cross-lab Opus. The immediate §§1–2 target correction at `9d04ddbe1` preceded review. [A](../../data/z128/xreview/REVIEW_SCARCITY_OPUS.md) `debf895b2` and [B](../../data/z128/xreview/REVIEW_SCARCITY_OPUSB.md) `0535d6e9c` ACCEPT-WITH-FIXES, §§1–2 by hand, A tested 123,659 incoming pairs and B 5,278 small solutions. Neither re-audited the EXTREME moment proof or the construction in BANK. At `616bc4304` [C](../../data/z128/xreview/REVIEW_SCARCITY_OPUSC.md) `2b831fef6`, [D](../../data/z128/xreview/REVIEW_SCARCITY_OPUSD.md) `e673f8b4f` and [E](../../data/z128/xreview/REVIEW_SCARCITY_OPUSE.md) `c1d4ffb7c` checked §3, including the CRT and variance argument, ACCEPT-WITH-FIXES. Toy arithmetic checks only, no numerical test of the asymptotics. §3.2 makes the disjoint-interval reason for the original charge explicit in response to E F3.

Review (§4): [F](../../data/z128/xreview/REVIEW_SCARCITY_OPUSF.md) `a927e781f`, [G](../../data/z128/xreview/REVIEW_SCARCITY_OPUSG.md) `66ad6af43`, [H](../../data/z128/xreview/REVIEW_SCARCITY_OPUSH.md) `8e6697050`, [I](../../data/z128/xreview/REVIEW_SCARCITY_OPUSI.md) `80a3c230f`, independent Opus ACCEPT-WITH-FIXES at `10ae2ecab`. Hand checks through §4.3, symbolic and bounded replays (including F's 525 marks and I's 40,204 starts). Earlier inputs and numerical onsets not rechecked. Wording and scope fixes applied; see Limit for the qualification to I F4. Subsequent edits not independently re-audited.

Triage: §§1–2 REFUTATION of the proposed universal same-rich-level target (posed as a question, not a theorem), scoped to retention of the richness. No STATUS theorem downgraded. §§3–4 BARRIER-SCOPED, STATUS delta none.

STATUS delta: §4 retain one clarification. A recommended §6 alone; the director keeps the narrow correction because this was the explicit §7 target motivating the wave and could otherwise be inferred from the promoted records. The z127 question is preserved with a dated correction, not reclassified as a theorem.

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

since k determines p. This is precisely z80 EXTREME (1), here without requiring x to be the smallest; both arguments include both types. In particular `w(x)≤X^{o(1)}` uniformly by the divisor bound. For **any** set S of x up to `2CX`, at most `|S| X^{o(1)}` primes can pay at a member of S. One can choose x after seeing p provided S covers all possible choices.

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

**Quantitative change required for a planted alphabet.** Suppose `F=X^{β+o(1)}` is fixed on the dyad, `0<β<1`, and allow *any* starting x divisible by F. For fixed `0<η<β`, even a different p-free slot `x′≤Cp` within `X^{β−η}` of any multiple of F can occur on only `X^{1−η+o(1)}` primes. Indeed that neighborhood has this many candidates x′ before applying (1). Likewise retaining `gcd(x′,F)≥X^η` costs the same bound by a union over `τ(F)` divisors. This applies to the actual primorial in BANK §8: for p in a dyad take the common odd primorial up to its lower-end cutoff, dropping at most one prime (ℓ), so only `O(log X)` lists, all of the same exponent by PNT. It does not exclude a large change, nor does the restriction to `x′≤Cp, p∤x′` control all other slots.

## 3. How far is a typical primorial start from zero?

**Theorem (PROVED rel. §0 inputs for §3, including PNT for F and the sign sieve).** Fix `0<δ<1/4`, `C≥1`. Write

    L=log X,   Y=δ L,   F=∏_{3≤r≤Y prime} r=X^{δ+o(1)},   n=ω(F).

For a prime `p∈(X,2X]`, `p≡1 (4)`, minimize e over the following Type II states, with the convention that an empty minimum is infinity:

    k>0,  x=(p+k)/4≤Cp,   F|x,  G|x squarefree,
    x/G=uv+ke,   k|u+v,   0<u<v,   e≥0.                           (3)

Variables are integers. These are [REMDESC §1](../z116/REMDESC.md) states with `t=k`, **not** the cap of a rational denominator. We have `p∤x` automatically for large X, since p is coprime to F and F>C. Write the minimum as M. For every fixed `A>0` and `B=A+5`, all but `O_{A,C,δ}(X/L^A)` primes in this class have

    F 2^(−n) L^(−B) < M ≤ F 2^(−n) L^B.                          (4)

For the upper bound we can require `F≤k≤F L²`, `G|F`, `G≤F^.6`, `0≤e<u<k/2`. The lower bound charges *all* allowed k, all lifts and even all G, without requiring squarefreeness. The scale of the gain `2^n` is the size of the squarefree divisor family of F. It does **not** come close to paying F. This is a result over inputs; in particular, neither inequality is a pointwise guarantee at a hypothetical least failure. The upper construction uses a flexible composite k; it need not be the same k or have the prime structure of BANK §8. For `δ<min(1/(4√e)+ε,ε/.6)` the upper windows and G meet BANK's **size** constraints; F need not equal its alphabet. Analogous formulations at other alphabets are not asserted.

### 3.1 Lower bound: even with unplanted factors

Put `E=F 2^(−n) L^(−B)=F^{1−o(1)}`. For `u<F^.6`, enumerate the `O_C(X/F)` possible x. Per x there are `X^{o(1)}` choices of `G|x`, and per G,u we have `k|x/G+u²` and hence at most `X^{o(1)}` choices of k, each determining p. This costs `X F^{−.4+o(1)}` inputs, without imposing any bound on e.

For larger u put `j=(u+v)/k`, `g=(F,G)`, `D=F/g`. Write `G=gh` and `H=ujk−u²+ke`. Then `D|H` since F is squarefree and `(D,G)=1`, `H≥ujk/2` and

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

Here and below Legendre signs use componentwise multiplication. To discard any k with too many distinct factors, sum `2^{ω(k)}≤τ(k)` through `5FJ`, using the bound `O(FJ log(2FJ))` and charging `O(X/F)` inputs per possible k. Indeed the J ranges `[F+4Fi,5F+4Fi)` are disjoint, so k fixes i and k₀, hence p mod 4F; even an extra factor J here and in the large-d tail is harmless. The loss is smaller than every log power.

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

This is exactly the compact cost: the integer division by `u_i` has quotient `j_i≥1` since `G_i k²=o(X)`. Setting `v_i=j_i k−u_i` gives (3), `v_i>k/2`. Write `E′=F 2^(−n) L^B`. If any `u_i≤E′`, we are done on this entire class. Otherwise `e_i≤E′` selects `s_i=E′/d_i+O(1)` residues of t mod `r_i=u_i/d_i`, the inverse image of consecutive residues under an invertible affine map. Indeed the outputs are one fixed class mod d_i and, after subtracting its representative and dividing by d_i, the slope `(F/G_i)/d_i` is a unit mod `r_i=u_i/d_i` by the gcd definition. Thus the selected t-residues form an arithmetic progression with unit step, also a unit mod every divisor of r_i.

Take t uniform on the interval's integers. Put `P_i=s_i/r_i`. Its success probability is `P_i(1+O(r_i/N))`. For a pair of indices let `g=gcd(r_i,r_j)`. Each class mod g occurs among the selected residues of t mod `r_j` at most `s_j/g+1` times by the consecutive-residue description. Thus the joint probability is at most

    P_i P_j (1+g/s_j)(1+O(r_i r_j/N)).

Indeed count compatible residue pairs and use the common period `r_i r_j/g`. Uniformly `g/s_j≤F^{−.15+o(1)}` by (8), and `k²/N≪ F^{4+o(1)}/X` is power-saving by `δ<1/4`. Hence the variance of the number of successes is at most its mean plus `O(X^{−c_δ})` times the squared mean for some `c_δ>0`. The mean is `≫ 2^n E′/k ≫ L^{B−2}`. Chebyshev bounds the fraction of failures by `O(L^{2−B}+X^{−c_δ})`.

Sum over all m classes and selected k. For each k the discarded classes cost `O((X/F) F^{−.05+o(1)})` inputs; there are at most `4F` selected k since the choice depends only on p mod 4F. The failure fractions are uniform over these intervals of integers, so they also give the required **absolute count** of exceptional primes. As `F L²=o(X)`, the constructed x fits `x≤Cp`. This finishes (4). ∎

**Boundary of the result.** A positive cost is not an ES witness, even if it is an exponentially small fraction of k in n. The lower bound does not apply to weaker levels merely because they share *some* small primes. In particular (4) says nothing at F=1. It also does not deny that a specially selected divisor-rich start could help at a prime in the exceptional set or supply a move to an unrelated denominator. No extension of the almost-all argument to each p is used.

## 4. Even an exit at **any** of the three levels is typically impossible

**Theorem (PROVED rel. §2's count, Mertens, Stirling, divisor bounds and elementary quadratic ideal theory; we use REMDESC's definitions).** Fix `0<c<1`. Outside `O_c(X^{1−η})` primes p in `(X,2X]`, `p≡1 (8)`, with `η=min(c/40,.00002)`, the following exclusion holds simultaneously. Take any BANK-shaped II start (3) with

    k≤X^.16164,  G≤X^.010,  0≤e<u<k/2,  ω(x)≥c log X/log log X,     (9)

**dropping** `F|x` (no prescribed letters). None of the three labels

    k,   m=(p+4Gu²)/k,   W=(p+4Gv²)/k

is any label in **any** mark (state of either type at cost zero), in **any** position. For BANK §8 take `0<c<min(1,c_ε/log 2)` as in §2. For fixed `0<ε<.01` and sufficiently large X, `k≤(2X)^{1/(4√exp(1))+ε}≤X^.16164` and `G≤(2X)^ε≤X^.010`. The k margin at the endpoint is only about `7·10^(−6)`; no practical numerical onset. This is a one-step obstruction in the actual graph of [REMDESC §§1–3,11–13](../z116/REMDESC.md). Those sections, especially §12, are the source of the complementary-label, polynomial comparison and quadratic norm methods below. Here p varies without preparation, and the controlled family has polynomially large parameters. It is not a closed component theorem, does not bound the number of moves at a given cost, and does not obstruct ES on unrelated labels. The hypotheses on u and G are essential to the estimates.

**Mark dictionary.** Write a mark in the form

    4gab=P+ct′,   a+b=jt′,    (P,c)=(p,1) or (1,p),

with positive integers (here c is local and unrelated to (9)). Its labels are `t′, (P+4ga²)/t′, (P+4gb²)/t′`. Each secondary equals `4gja−c` or `4gjb−c`. All labels are `3 mod 4`. At a label z a mark gives an ES solution containing one of

    (p+z)/4,       p(z+1)/4,      p(pz+1)/4                        (10)

respectively for II primary or I secondary, II secondary, I primary. This follows by the denominators `(gab,pgja,pgjb)` in II and `(pgab,gja,gjb)` in I. We only need necessity. For `z<p` the residual numerators after subtracting these terms are z, with reduced denominators `p(p+z)/4, p(z+1)/4, (pz+1)/4`. Thus we can use the two-divisor criterion of §1 on those respective budgets. This is also the three-face split of REMDESC §22.1.

### 4.1 The small label k, and a useful progression count

From the primes counted in (9), we may charge a union over all odd squarefree f with

    f≤X^.06,   ω(f)=h=⌊(c/20) log X/log log X⌋,   f|x.

Indeed take the h smallest odd prime divisors: their geometric mean is at most that of all the odd prime divisors, giving the required size. In this union `Σ_f 1/f ≤ X^{−c/20+o(1)}` by the same unordered-subset argument as in §2. We have `p≡−k mod f` and `(k,f)=1`. In particular for each k any `X^{o(1)}` prescribed classes of p mod k (independent of p) contribute in total, over all f and k, at most

    Σ_f Σ_{k≤X^.162} X^{o(1)} X/(kf) ≤ X^{1−c/20+o(1)}.           (11)

All constants may depend on c. The first face of (10) at k was treated in §2, so in particular e>0 from now on. On the second face put `A=(k+1)/4`. A coprime pair in the ratio has `ab|A`; if p is absent, `a+b≤A+1<k`. Otherwise `k|pa+b`, covered by (11) since `(a,k)=1` and `τ(A)=X^{o(1)}`.

On the third face write `4abg=pk+1`, `k|a+b`. Fix f. Designate the largest of a,b,g by w, and the other two by s,t. Thus `w≫(Xk)^{1/3}`. For given s,t there are only `X^{o(1)}` choices of k: if w=g use `k|a+b`, otherwise take w=b by symmetry and use `k|4a²g+1`. The missing w lies in one residue mod k by `4stw≡1 mod k`, and in at most one class mod `f/(f,st)` by `4stw≡1−k² mod f`. The moduli are coprime, and `Xk/(st)≫(Xk)^{1/3}≫kf` in each nonempty case. Hence there are `≪X(f,st)/(st f)` possible w. Summing costs `X^{1+o(1)}/f` since

    Σ_{s,t≤X²} (f,st)/(st) ≤ (1+2 log X)² 3^ω(f):

expand by divisors of f and assign each prime in the divisor to s or t. This gives the same total as (11).

### 4.2 The middle label m

Keep k,u,G fixed, write `D=Gu²≤X^.334`. There are `O(X^.334)` such triples, `p=km−4D`, `m≍X/k`, `m<p`, `(m,D)=1`. We handle each face of (10) at m.

**First face.** Write `abg=(p+m)/4=(k+1)m/4−D`, using coprime a,b. If `m|a+b`, order `a≤b`. Then `b≥m/2`, `ag≪k` and `m|ga²−D`. Both `ga²≤(k+1)²/4` and `D≤X^.334` are below m, giving `ga²=D`, hence `a|u` by squarefreeness of G, `Gu|ga`. From `ga(a+b)=(k+1)m/4` we have `Gu|(k+1)/4`. But then `k≡−1 mod 4Gu`, so `m≡−p mod 4Gu`. This gives a II mark with primary m, coefficient G and arms `u,(p+m)/(4Gu)`: their sum is `jm` with `j=(k+1)/(4Gu)`. The secondary at u is `4Gju−1=k`. This was excluded in §4.1.

Otherwise take `m|pa+b`, so `m|b−4Da` and `m|4a²g+1`. We have `b<m` since `b≥m` would give `ag≪k`, impossible in the second divisibility. Equality `b=4Da` forces `a=1`, `4D|abg`, so `D|(k+1)/4` using `(m,4D)=1` (m is odd and `km=p+4D`, `p∤D`); the same transpose applies. Else `a≥m/(4D)` and `bg≪kD`. Since `m|b²g+4D²` (multiply `b≡4Da` by bg), these b,g give `≪X^{.496+o(1)}` choices of m per triple by the divisor bound.

**Second face.** Here `abg=(m+1)/4`, `m|pa+b` as on the second face at k. Again `m|b−4Da`. Equality gives `a=1`, `4D|(m+1)/4`, so `D|x=k(m+1)/4−D`, a paid root at k. Else `b<m` and `a≥m/(4D)`, so `bg≪D`, `m|b²g−D`. The nonzero differences cost `X^{.334+o(1)}` choices per triple. At zero, `b|u` and `Gu|bg`, so `Gu|x`; again impossible. In both cases `Gu|x` makes `u,x/(Gu)` opposite modulo k by the start's root congruence, giving a completion at x already excluded by §2.

**Third face.** Write `4gab=pm+1`, `a≤b`, `a+b=jm`. Then `gaj≤(pm+1)/(2m)≪X`. Two of a,g,j have product `≪X^{2/3}`. We count by those two.

* Fix a,g: `m|4ga²+1` leaves `X^{o(1)}` choices.
* Fix a,j: `b=jm−a` divides `k a²−4Dja+j²`, by multiplying `pm+1` by `j²`. Unless this vanishes we have the same bound. At zero `j/a` is a rational root of the monic polynomial `T²−4DT+k`, hence an integer divisor of k. Thus for each k only `X^{o(1)}` possible D occur in this degeneracy, with `p≡−4D mod k`; use (11) **instead** of counting triples.
* Fix g,j. Then

      km²−4(gaj+D)m+4ga²+1=0,
      (km−2gaj−2D)² = 4g(gj²−k)a²+8Dgj a+4D²−k.                  (12)

  For `gj²=k`, the equation `g(b−a)²=4Dm−1` bounds the choices by `O(1+√(DX/k))` per g,j, each difference fixing m. Here `D/k≤Gk≤X^.172`, and there are only `X^{o(1)}` such g,j per k. Otherwise write the right side of (12) as `Aa²+Ba+C`. Its discriminant is `16gk(gj²+4D²−k)`. At zero we have `A<0`, so only the double root can work. At nonzero discriminant the number is `X^{o(1)}`: complete the square to `z²−A w²=B²−4AC` with `z=2Aa+B`, `w=2(km−2gaj−2D)`. All quantities have polynomial size. For A a positive square use the divisor bound. Otherwise use the quadratic field of √A (A need not be squarefree; the full ring of integers contains `ℤ[√A]`); the principal ideal of `z+w√A` divides the nonzero rational right side, giving `X^{o(1)}` ideals by unique ideal factorization. Generators differ by units, with at most six in imaginary fields and `O(log X)` possible in the real case since the absolute values in both embeddings are polynomially bounded above, hence also below by inverse powers, and every real quadratic unit of absolute value >1 exceeds or equals the golden ratio. Each z,w gives at most one a,m.

The savings here are small. Use the actual triple count `O(X^{2·.16164+.010})=O(X^.33328)` from (9), rather than the rounded .334. There are `O(X^{2/3} log X)` possibilities for the two small coordinates. Thus apart from (11) and the explicitly counted `gj²=k` branch, this face costs `X^{.33328+2/3+o(1)}`, sufficient since `.33328+2/3=.99994666…<1−.00002`. The `gj²=k` branch costs at most `X^{.33328+.586+o(1)}`. The relaxed cutoff `.16164` covers BANK since `1/(4√e)+.01<.16164`.

### 4.3 The large label W

Here fix k,u,G **and e**. Put `l=4Ge−1≥3`, `R=4Dk`. Then `v=(p−lk)/(4Gu)` and

    R W = (p−lk)²+4Dp =: Q(p),        W = (1+o(1))p²/R.            (13)

There are `O(X^.496)` quadruples and `R≪X^.496` (rounding k up to exponent .162). We show `O(R log(2R))` inputs per quadruple by comparing quadratics in p. A nonidentity costs at most two inputs, whatever the coefficient sizes. Throughout `(k,D)=1`, by `4Gu²≡−p mod k`.

**II primary.** Impossible: for a mark `ab≥a+b−1≥t′−1`, so `t′≤(p+4)/3`.

**II secondary.** Take `a≤b`. Since `4gab=p+t′≪p`, the label at a is `O(p)`; W must be at b. Put `T=ga²`. Substitution gives

    4T t′ W = (p+t′)²+4Tp.

We have `T≪p`, hence `Tt′≪R`, enough for the count. Identity in p with (13) would require `Tt′=Dk`, `t′=lk` and `2t′+4T=4D−2lk`. Thus `D(l−1)=l²k`. But `l−1` is even and coprime to l, so cannot divide odd k.

**I primary.** For `a≤b` put `0<s=(1+4ga²)/t′=4gja−p≤p`, using `4gab=1+pt′` and integrality. With `t′=W` we have

    4g j² s W = (p+s)²+4g j².

Since `4g j²≤4g j² s`, this gives `g j² s≪R`, sufficient by summing reciprocal products. Identity would require `gj²s=Dk`, `s=2D−lk`, `s²+4gj²=l²k²`, hence `(lk−D)s=k`. Yet `(s,k)=1` and `s≡3 mod 4`.

**I secondary.** Again s at the smaller arm is at most p, so W is at the other arm. Directly

    s W = p² + 4g j² = p² + (p+s)²/H,      H=4ga².

Thus `s≪R` and

    (s−R)/R = (1+s/p)²/H + O(X^{.334−1}),

since `Q(p)/p²=1+O(X^{.334−1})` by (9). The left side is nonzero (s odd). The error is `o(1/R)`, so `s>R` and `H≪R/(s−R)`. Sum over s. A polynomial identity would require `s−R=R/H`, `2D−lk=R/H` and `l²k²=sR/H`. Substituting gives `D(2k+1)=lk(k+1)`, impossible since `k≥3` is coprime to D.

All large-label counts together cost `X^{.992+o(1)}`. Combining with §§4.1–2 proves the exclusion for every pair of roles. ∎

**Limit.** The large-label argument only needs positive e and the stated size bounds, not richness; for m the nondegenerate counts similarly do not need richness. We do **not** drop richness for all of §4.2 (review I F4): we used §4.1 on a transpose, the exclusion at x for a paid root, and (11) in a degenerate case. This does not say the intermediate states sharing a label are rare. In particular k is built to support many such states. It says that a path to a mark from *any* of these starting states must replace **all three** original labels; neither a single arbitrary refit at one of them nor choosing which start after seeing a target suffices on the density-one set. This leaves any path that actually changes all labels, in particular two or more incidence steps. No conclusion that a putative counterexample belongs to that density-one set is warranted.
