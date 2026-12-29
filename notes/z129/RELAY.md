# RELAY — prescribed exact debts down to one, off a small exceptional set

## §0

Result: Outside `O(H exp(−(log H)^((3−α)/4−η)))` exceptions per H consecutive integers the direct debt graph at primes `p≡1 (4)` contains every arrow `D→h` on `[1,(log H)^α]`, `0<α<3`, with the entire incoming D in the actual gcd, the outgoing h an **unrestricted minimum**, and the previous credit released (§1).

Label: PROVED rel. Bombieri–Vinogradov (BV), Brun–Titchmarsh (BT), Mertens, the elementary divisor bound and [CHARGE §3](CHARGE.md) (`8c30c331b`); uses the private-prime and conditional moment methods of [z120 LIULIFT §§3,4,6](../z120/LIULIFT.md), including the interval transfer after Liu II §§6.3,9.5. Ineffective, no external priority claim.

Scope: Almost all only. The graph permits **any** strictly decreasing itinerary from any in-range exact debt to 1, online on the same p. Its last arrow alone gives an ES solution. Each intermediate receiving level with debt >1 admits **no** ES completion. This does not start a pointwise proof, improve the known ES exceptional exponent, give compact REMDESC states or keep the same lift.

Review: none

Triage: NULL for STATUS (positive almost-all descent on a new graph).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|At the private prime r, `p≡−4Gd²h² (r)`; globally `m≡−1 (4G)` and `(−p/m)=1` in Jacobi notation by the square congruence and reciprocity. Impossible at a unit square.|
|F2 numerator eight|The coefficient 4 is square; the construction enforces no extra even divisor. No assertion at 131 or 241.|
|F3 composites|Counted over integers but asserted only at primes. No Type II conclusion at 4545.|
|F4 restricted|G, the extra gcd factor a and the third parameter j can all vary, with no ★, López, `II₁` or other fixed-family assertion at 409, 2521 or 3361.|

**Screen.** This uses growing periods and actual divisibility. It solves the tied test for the last arrow only off the exceptional set. Sampling p in an interval (not averaging labels at the given p) is essential. There is no near-square guarantee, no reflection or inference from a generated subgroup. No power-count of solutions.

## 1. Statement and arithmetic

Fix `0<α<3`, `0<η<(3−α)/4`. Put `U=log H`, `Y=U^α`, `L=U^((1+α)/4)`, `Z=exp L`. Discard `p≤Z^100` as well, at negligible cost. At a direct `k≡3 (4)`, `0<k<p`, put `x=(p+k)/4`. We compare all positive lifts

    G|x,   k|T+4Gu²,   T=p (II) or 1 (I),   d=(u,x/G),   credit=Gd,   debt=u/d.

No credit ceiling. At every nonexceptional prime in §0, **simultaneously** for every `1≤D,h≤Y` there is an arrow of the following table:

    d=D a,   u=d h,   G squarefree,   m=s r=4Gd j−1,   p≡−4Gd² h² mod m,
    k=(p+4Gd² h²)/m,   x=Gd C,   C=(p j+d h²)/m,   (h,G a C)=1,         (1)
    Z^.01≤a,G≤Z^.02,   s≤Z^.002,   Z<r≤Z² prime,   (G,a)=1.

Each such table arrow **obtained by §§2–3** permits any next request `h→h′`, `1≤h′≤Y`, with `r′≠r` and

    (Gd,x′/h)=1.                                                       (2)

In particular the gcd of the old spent credit with the next direct denominator is precisely `(Gd,h)`; an overlapping factor may be required back as debt. The **whole** previous debt divides `d′=h a′`, not just the portion on some preselected small primes. The first arrow can be taken from any supplied state of exact debt D; no coprimality with that external donor's credit is needed or guaranteed. One may also preassign a single forbidden integer `M≤Z^.05` in advance of the interval experiment, requiring `(M,x/D)=1` on that first arrow. Exceptions can depend on this M; the continuation claim (2) is simultaneous without preassignment. All these assertions have the §0 exception bound.

Indeed `k≡3 (4)` lies strictly between 0 and p, and `4Gd j=m+1` gives the displayed formula for x, hence C is integral by `(m,4Gd)=1`. Then `d=(u,x/G)` literally and

    4/p = 1/x + 1/(pGd j) + h²/(p G C j).

The last numerator is reduced since `m C=p j+d h²` gives `(h,j)=1`. Thus the terminal arrow `D→1` gives ordinary ES, including a solution whose two displayed integral slots have common divisor `D a G`. With `R=Gu²≤Z^.07`, `x/k≤Z³`, `h≤Y`, `k≥p/Z³`, both inequalities (2) of CHARGE §3 hold by size. That lemma gives at h>1 the exact minimum h against **all** credits and both types, hence no ES at this x; at 1 minimality is automatic. A strictly decreasing chain never repeats k and needs no marking by a lift larger than a cheaper one at that level. In particular one may ask for `⌊Y⌋,⌊Y⌋−1,…,1` as successive exact minima. The old price `Gdh` is **not** carried cumulatively. Opposite auxiliary levels m are much smaller than k. The direct levels do not decrease by a prescribed scale factor; the minimum debt does.

## 2. A lower bound uniform in the small digits

Use a current request D,h and forbid `M≤Z^.05` (`M=1` allowed); let `W=rad(Mh)`. Sample p first as a system of integer CRT digits, with all prime powers needed below at primes ≤Z exposed. For the lower bound assume these digits are units. The estimates are uniform in these digits; the upper bound needs no such assumption. Use a,G,s in (1), each coprime to `2D W`, pairwise coprime, G squarefree, s positive. Impose

    p≡−4Gd² h² mod s,   s r≡−1 mod 4Gd,   (p j+d h²,W)=1.            (3)

These tests don't use p mod r. They imply all the secondary requirements in (1) and `(x/D,M)=1` once the private event `p≡−4Gd²h² mod r` holds. The total conditional mean Λ sums `1/r` over the indices satisfying (3). We may exclude one prescribed private r throughout. For an absolute B,

    L³/(D (log L)^B) ≪ Λ ≪ L³ (log L)^B/D.                             (4)

For fixed s,a coprime to the required factors, the first test puts G in one unit class mod s (or is impossible in the upper bound). In its range the unrestricted harmonic sum is `≪L/s` by progression counting. **With** the restrictions on G it is `≫ L/(s log L)`: writing `N=2D W a`, retain squarefree G prime to N. On each dyad of size V, sieve by inclusion–exclusion over divisors of N and impose squarefreeness by Möbius inversion on `b²|G` with `(b,Ns)=1`. The main term is `≫ V φ(N)/(sN)`, with absolute error `O(√V τ(N))` including the tail. Here `s≤Z^.002`, `V≥Z^.01`, `N≤Z^.08`, so this suffices by Mertens and the divisor bound. The a harmonic sum with its coprimalities is `≫L/log L` by the same elementary count, and likewise for s (use just `Z^.001<s≤Z^.002`). Upper bounds `O(L)` suffice for the last two. This explains the three logarithms.

At fixed s,a,G discard the final coprimality in (3) for the upper bound. BT and partial summation over r give `≪1/φ(4Gd)≪(log L)/(Gd)`, proving the upper half of (4). For the lower bound the second test fixes a unit class modulo `b₀=4Gd`. At a prime `l|W`, if `l|b₀` then one of l lifts of this class modulo `b₀l` is forbidden by the last test: j varies with invertible slope s on these lifts. Otherwise `l≥3` and at most one unit class modulo l is forbidden. Thus the reciprocal prime main term after inclusion–exclusion is

    (log 2)/φ(b₀) · ∏_{l|W}(1−δ_l),   δ_l=1/l at l|b₀,   δ_l≤1/(l−1) otherwise.

The product is `≫(log L)^{−2}` by Mertens, splitting prime factors at L (there are `O(L)` with multiplicity). Combining with the previous harmonic lower bounds proves the desired scale for the main term.

Here are details on uniformity of the error. Moduli `q=b₀ c, c|W` are `≤Z^.11`; for fixed s each q has multiplicity at most `τ(q)^2`, since `q/(4D)=G a c`. There is at most one class per intersection. For reciprocal primes on `(Z,Z²]` the maximal unit-class error E(q) from `log 2/φ(q)` has `Σ_{q≤Z^.11} E(q)≪_A L^{−A}` for every fixed A by maximal-endpoint BV, dyadic decomposition and partial summation. Also `E(q)≪1/φ(q)` by BT. To absorb the sum over s, let V(G,a) count all eligible s passing the first test. If T(q) is the total multiplicity at q, Cauchy gives

    T(q)² ≤ τ(q)² Σ_{G a c=q/(4D), c|W} V(G,a)²

with the original G,a ranges. Thus `Σ T(q)²/φ(q)≪ L^{O(1)}`: replace `1/φ(q)` by `O((log L)/q)`, open the sum, and apply Cauchy to separate the divisor weights from `V⁴` with measure `1/(G a c)`. The divisor moments are logarithmic by Euler products and submultiplicativity (`D≤Y≤L^3` for large H). For the V moment fix a and expand over four s's. Each tuple leaves at most one class for G modulo their lcm `l≤Z^.008` by the first test, so costs `O(L/l)` in harmonic mass. There are at most `τ(l)^4` tuples per l, giving another log power. This works even for arbitrarily large p. Hence `Σ T(q) E(q)≪_A L^{−A}` by Cauchy and BV. Deleting any one private prime costs `O(Z^{.042}/Z)` by the trivial index bound. This proves (4).

## 3. Simultaneous online transitions

At each private r the possible successful indices for one request are disjoint. Indeed the residue `−4Gd²h²` determines that positive magnitude by size, hence G by squarefreeness and a by d. Now s is fixed modulo `4Gd` and smaller than it. Thus conditionally on the small digits the number N of successful indices is a sum of independent Bernoulli variables of total mean Λ. With `J=⌊U^((3−α)/4−η)⌋` its centered moment of order `2J` is at most

    [C₀ (J Λ_max+J²)]^J,

where `Λ_max` is the upper bound in (4). This follows by integrating the two-sided tail `2 exp(−c min(t²/Λ_max,t))` from the centered exponential moment at argument `|v|≤1`, bounded by `exp(C v² Λ_max)`. Write b for the lower bound in (4). Then `J Λ_max/b²+J²/b²=o(1)` uniformly by the power slack η. Markov at b therefore costs at most `exp(−3J)` for large H.

This controls failure `N=0` at prime inputs even though Λ may vary with all the small digits: the centered variable uses **the actual function Λ**. Each centered factor is a sum over `Z^{O(1)}` indices of bounded functions of period dividing `sWr` (j is fixed per index). Transfer the expanded moment to the uniform integer interval of length H. Each product costs at most twice its period divided by H in expectation error, hence total error `Z^{O(J)}/H=H^{−1+o(1)}`. This proves the claimed exception bound for the first requests, taking the union over D,h. The CRT model uses a common multiple of the indicated periods, with uniform digits, not prime sampling.

For adaptive continuation consider **each** potential old index i on any one of these tables, including the tables with a previous M. Keep its event `A_i` with (3)'s last test weakened to W=rad(h) and with no exclusion of any r; the remaining eligibility conditions may also drop the old M. This enlarged list has polynomial-in-Z size even over all first requests. Its total probability for each request is bounded by the upper half of (4). For its successor take `M=Gd≤Z^.05` from i, exclude its private r, and request `h→h′`. Multiply the successor's centered moment by `1[A_i]`. Conditional independence of the successor private events from `A_i` after exposing the small digits bounds the model moment by the preceding bound **times** `Pr(A_i)`. The same interval transfer costs `H^{−1+o(1)}` even summed over all i and h′, since each event contributes just one more polynomial-size period and `log Z=o(log H)`. Markov and summation now lose only a power of U on the model term. Enlarging constants absorbs this into the §0 exception bound. Every actual successor belongs to the enlarged list for the following step. No predetermined path length or union over itineraries is needed. ∎

**Limit.** The private digit at r is an actual congruence of p, not forced by its sign. This proof shows existence of the individual arrows by averaging over inputs; deleting the rest of the graph does not spoil a last arrow to 1. It is not a reduction of pointwise ES to an easier average.
