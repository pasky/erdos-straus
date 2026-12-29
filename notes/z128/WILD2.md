# WILD2 — smaller prime donors with four freely chosen valuation changes

## §0

Result: At every sufficiently large hard prime p, unless a boundary ★ already pays, there are short prime levels with a growing set of actual valuation-one letters such that **any four** of them suffice to fund a root for every eligible pair `(G,W)` simultaneously at a smaller prime with matching small digits elsewhere (§1).

Label: PROVED rel. Dirichlet GRH (external Lean checks reported in [z84 LIT_SCOUT §2](../z84/LIT_SCOUT.md), unrefereed; this deduction not formalized), the standard smoothed Dirichlet explicit formula and zero count, PNT including fixed progressions, Mertens, the dimension-one lower linear sieve, quadratic reciprocity and Minkowski's second theorem. The transfer in §4 is elementary.

Scope: Prescribed p, sufficiently large, no numerical onset. The paid lifts are at **smaller primes**, not at p. Only four primes can overrun the budget on the short factor of the split; there is no assertion that the whole denominator at the donor differs in only four valuations. No proof of ES or eventual ES; no priority claim.

Review: none

Triage: NULL (positive donor supply; no forced transfer)

STATUS delta: none

| Screen | Check |
|---|---|
| F1 odd squares | The sign projector at p is essential and vanishes on unit arguments for a square. No denial of scaled solutions. |
| F2 numerator eight | The construction has `k≡3 mod 8`, `p,q≡1 mod 8`; neither `(p+k)/8` nor `(q+k)/8` is integral. No 8/131, 8/241 or even-C claim. |
| F3 composites | The sign supply and the every-solution analysis use prime inputs. No formal Type II at 4545. |
| F4 restricted | The donor construction uses Type II; the requested ascent allows both full types and a changed offset. No assertion of ★, `II₁` or the López line at e.g. 409, 3361 or 2521. |

## 1. Statement

A least ordinary failure would be prime by scaling. I tried replacing the unavailable divisors in [BANK §8](../z127/BANK.md) by *honest* solutions below p, without asking the smaller input to be solved by an adversarial oracle. The numbers of letters, levels and primes are unbounded, unlike [z126 WILD3 §5](../z126/WILD3.md). The following uses new levels, not the specific primorial levels of BANK. The estimates average auxiliary choices at fixed p only.

Let `p≡1 (8)` be prime. If a prime `r≡3 (4)` divides `p+1`, the ★ identity `p=4abC−a−b` holds at `a=1, b=(p+1)/r, C=(r+1)/4`. Assume not. Set

    L=log p,   K=L^2.1,   T=⌊L^.87⌋,   D=L^.9.

**Theorem.** For sufficiently large p there are at least `L^2.097` primes `K<k<2K`, `k≡3 (8)`, `(p/k)=−1`, with the following property. At `x=(p+k)/4` there is a set J of `≫log L/log log L` distinct primes in `[log L,2 log L]`, each exactly dividing x (valuation one). Put `F=∏_{w∈J} w`. For **any** four-element subset S of J:

1. Every square unit modulo k is `∏_{w∈S} w^(2e_w)` with `0≤e_w≤T`.
2. There is a prime `exp(4D)<q<2 exp(4D)<p` congruent to p modulo k and **every prime power ≤D** except powers `w^i` with `w∈S, i≥2`. At `x'=(q+k)/4`, every `w∈S` has valuation exactly `2T+1`; every `w∈J∖S` still has valuation one. In particular q is in the same class mod 840 as p.
3. For each `G|F` with `(G/k)=+1` and **every** `W|F/G`, there are positive integers

       u = W ∏_{w∈S} w^(2e_w),    0≤e_w≤T,      v=x'/(Gu)>u,     j=(u+v)/k

   giving the actual Type II triple `(x', qGju, qGjv)` for `4/q`. The same q works for all these choices. Thus at least `3^|J|/2` distinct unordered solutions have `Gu` made **entirely of primes already in x**, and every exponent of `Gu` outside S is funded in x. These are lifts in the root classes, not necessarily the least representatives.

The size relation is important: `log u=o(D)` despite the uniform coverage in 1. The proof combines the rough half-order and collision ideas of [SYNTHETIC §5](../z120/SYNTHETIC.md) with a four-dimensional lattice estimate. That note uses near-linear levels and aims at long *injective* boxes. Here the desired covering has to fit inside the smaller prime donor, with the letters preassigned by the **target**. We use only the analytic inputs in §0, not a primitive-root conjecture.

## 2. Level supply

Take `n=⌊.0005 log L/log log L⌋` primes `w≡3 (4)` in `[log L,2 log L]` by fixed-AP PNT. Let A be their product, `A=L^(.0005+o(1))`. None divides `p+1`. Impose

    k≡4A−p mod 8A²,     (k/p)=−1.

The class is reduced, gives the required valuation-one digits and avoids `1 mod w` throughout A. By reciprocity it gives the sign in §1. We can require in addition that all primes of `(k−1)/2` exceed `z=L^.005`.

In detail, weight primes by `log k` times a fixed nonnegative smooth bump of positive integral I supported in `(1,2)` at `k/K`. For squarefree `d≤L^.02` prime to `2A`, adding `k≡1 mod d` gives weighted mass

    I K/(2φ(8A²) φ(d)) + O(√K L).

This is the single-log estimate as in [EQUIVAR §5](../z120/EQUIVAR.md) (here the imposed progression also includes A). Indeed the progression indicator and sign projector have character expansion of bounded absolute coefficient sum, and every p-twist is nonprincipal. The smoothed explicit formula under GRH gives `O(√K log(2p K A d))` from the zeros by the unit-interval zero count and rapid Mellin decay. Prime powers cost `O(√K log² K)`; imprimitive omissions also fit. The summed errors are `O(L^2.07)`. The local densities `1/(l−1)` at odd primes off A satisfy the dimension-one product bound by Mertens, with deleting primes only improving the bound. The lower linear sieve with `log(L^.02)/log z=4` therefore retains weight `≫ K/(φ(8A²) log z)`. Primes of A already miss `k−1`, and `k≡3 (8)`. Dividing by the maximum weight gives at least `L^2.098` such primes eventually.

## 3. From long orders to four letters

Write H for the squares modulo k. On any fixed s of the n primes use the homomorphism `Z^s→H`, `b↦∏ w^(2b_w)`. For any nonzero vector of sup norm ≤B, the equality to 1 modulo k forces k to divide a **nonzero** difference of positive integer products by unique factorization. The difference has log absolute value `O_s(B log log L)` at most, so costs `O_s(B)` primes in the dyad. Across all s-subsets and all such vectors this costs `O_s(n^s B^(s+1))` primes.

* At `s=3000` take `B=L^(2.096/s)`. Every remaining s-subset generates H. Indeed a proper subgroup has index `>z`, hence size `<L^2.095`; the more than `L^2.096` vectors in `[0,B]^s` would give a collision. The deletion cost is `L^(2.096(1+1/s)+o(1))=o(L^2.098)`.
* At `s=4` take `B=L^.415`. This costs `L^(2.075+o(1))` more.

Fix any surviving k. H is cyclic with at most 421 prime divisors of its order by roughness. Each corresponding maximal proper subgroup contains `w²` for fewer than 3000 of the letters. After deleting a bounded number of letters each remaining `w²` generates H individually. These remaining letters are J; the assertion on its size is asymptotic only.

For any four of them the kernel lattice has determinant `|H|<K` by surjectivity. Its first minimum for the sup unit ball exceeds `L^.415`. By Minkowski's second theorem its fourth minimum is at most `K/L^(3·.415)=L^.855`. Four independent kernel vectors within that bound suffice: rounding in their real basis places a representative of every coset in `[-2L^.855,2L^.855]^4`, whether or not they are a lattice basis. Translating this cube by one common integer vector preserves surjectivity and puts it in `[0,T]^4` eventually. This proves 1 for every choice of S.

## 4. The paid donor and the open ascent

Let M be `k·lcm(1,…,⌊D⌋)` with the valuation at each prime of S lowered to one. Impose

    q≡p mod M,       q≡−k+4w^(2T+1) mod w^(2T+2)   (w∈S).

The common first digits agree and are units. The combined modulus has logarithm `(1+o(1))D` by PNT and `T log log L=o(D)`. The GRH prime number theorem in a reduced progression at `exp(4D)` gives a prime in the stated dyad: the main log weight is `≥exp((3−o(1))D)` against error `O(exp(2D)D²)`. This proves 2.

For 3, `−p/(4G)` is square mod k. Of the two roots exactly one, r, has `r/W` square since `k≡3 (4)`. Apply 1 to `r/W` to obtain u. As `GW|F` and the extra exponents are at most `2T` at S, `Gu|x'`. Also `u=exp(o(D))` and `G≤F`, so `v>u`. Now `x'/G≡p/(4G)≡−u² mod k`, giving the required j. Adding the reciprocals verifies the triple. Its smaller q-multiple determines the ratio `u/v` by comparison with the larger. Thus it determines `x' u/v=G u²`, recovering G and u by squarefreeness, then W as the squarefree kernel of u. The number of pairs is `(3^|J|+∏_{w∈J}(2+(w/k)))/2` by the sign projector.

**Where the lift stops.** Keeping `k,G,u` and recomputing v at p works precisely when `Gu|x`. For these donors that means **all** `e_w=0`: no higher copies on S are funded. Merely choosing another four-element set need not change whether `W≡±r mod k`. In fact here `G W²≤F²` and `k>F²`, so even this particular zero-extra test is sparse: it requires `k|p+4G W²`, giving only `L^(1+o(1))` possible k over all the pairs on A, by counting prime divisors. We could have discarded every such k in §3. This says nothing against other roots or other slots.

**A concrete different-slot test.** On the constructed q allow *every* triple, not just 3. In usual ET letters the two cases are

    ce=a+b,   4abd=q+e  (II)   or   4abd=qe+1  (I).

Indeed in II reduce the q-multiples to `qga,qgb` with `(a,b)=1`; clearing gives `ab` dividing the q-free denominator, say `dab`, then `d|g`, say `g=dc`. In I write the q-free pair `ga,gb` in the same way; `ab` divides the remaining denominator stripped of q, say `dab`, and `(4dab−1)g=qd(a+b)` gives `g=dc` and the claimed equation. The cases exhaust prime inputs by clearing modulo q and `4>3`.

Either `4ab|p−q` or `4ab|pq−1` pays upstairs, retaining or interchanging the type and recomputing d from the displayed formulas ([AMPLIFY_EXCEPTION §2](../../AMPLIFY_EXCEPTION.md)). The first condition includes `4ab|M` automatically. This need not retain k or x. The test only on periods dividing M would be reversible and already decided by p's digits. A less redundant next test is to use factors outside M, e.g. seek a donor solution with `4ab∤M` but `4ab|pq−1` on some q of §4, allowing all primes in that progression and dyad. I cannot force such an overlap. Leastness alone gives a solution at each q, not control of its period; even the simultaneous funded lifts above do not supply that control. Ordinary ES remains open.
