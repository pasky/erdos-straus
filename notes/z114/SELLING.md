# SELLING — forcing thin members of the determinant-p genus

## §0

Result: At every sufficiently large prime `p≡1 (8)` there is a positive integral ternary Gram matrix of determinant p with nonsquare adjugate pairing and Selling price `≪(log p)^(39/40)` (§3).
Label: PROVED rel. Dirichlet GRH (Lean-checked, unrefereed; `../z84/LIT_SCOUT.md` §2) and the standard explicit formula, PNT and elementary Fourier inputs in §3. Algebra below elementary unless stated. Computations EVIDENCE, coverage §2.
Scope: This gives a strict decrease **from above that bound**, by rebuilding a plane, not a local neighbour theorem. It improves on the immediate binary seed's `O(log²p)` bound under the same hypothesis. This is a new relaxation in this lane, not a bound for an existing STATUS quantity, and does **not** reach the sufficient price 2 or prove ES. No priority claim.
Review: none on the written note yet; live cross-lab feedback acknowledged in §2.
Triage: NULL
STATUS delta: none

Throughout `p≡1 (8)` is prime, `χ=(·/p)`. A lattice has positive definite **integral Gram** matrix G, `det G=p`, and χ is −1 on the nonzero diagonal entries of `adj G` modulo p. This is well-defined: the adjugate has rank one mod p and the nonzero diagonal values all differ by square factors. Call such a value negative. The lattice condition is the variable determinant, negative genus of [CONSTRUCTIVE_ES](../../CONSTRUCTIVE_ES.md), not a fixed theta proxy. For odd primes away from p the lattices are unimodular with the same determinant; at p the nonsingular binary part has nonsquare determinant; the dyadic type follows by reciprocity and classification of odd unimodular 2-adic forms (equivalently the isotropic type in [ORDER](../z111/ORDER.md) §2). No genus-to-class transfer theorem will be used.

|Screen|Where used|
|---|---|
|F1 odd squares|The construction needs `χ(q)=−1` at an actual prime q; the Jacobi analogue never holds at an odd square.|
|F2 numerator eight|The growth bound itself is numerator-blind. At termination only the five divisibilities by **4** in §1 are forced, not their versions with 8. At 241 the word `(4,2,35)` yields `(69,482,33258)` with odd first denominator; at 131 (outside our class) the elementary `(33,8646,8646)` likewise pays four only.|
|F3 composite zeros|Use primality both for the adjugate and the prime-character input. No claim about 4545, 105, or 897961.|
|F4 restricted zeros|Allow the whole negative word, including its boundary; not just `4∣t`, `8∣t`, or one level. `scripts/z114_selling_screen.py` checks the primality gate at the z58 composite list and odd squares to 199², and decodes exact rational triples at all primes in all three lists in `data/z58/screens/`, including primes `5 (8)` where the interior word decoder also works. Extra inputs include 193,2521,3361,66529,11119687681 and 6955940568721. This is direct word search, **not** a test of asymptotic forcing.|

## 1. Price and first local moves

Use an obtuse superbase `e₀+e₁+e₂+e₃=0` (any three form a basis, pairings of distinct vectors nonpositive). Write `w_ij=−(e_i,e_j)` and `W=Σ_{i<j} w_ij`. The Gram matrix after omitting vertex 0 has diagonal the degrees, off-diagonal the negatives of the edge weights. The price is the minimum over such superbases and omitted vertices of the sum of the three surviving weights. The sum of the four squared norms is `2W`. Selling's step on a positive inner product `(e_i,e_j)` negates `e_i`, leaves `e_j` and adds the old `e_i` to the two others, decreasing `W` (half sum of squared norms) by that positive integer. So a superbase exists. See [s4_selling_voronoi_wall](../../BRAINSTORM/s4_selling_voronoi_wall.md) and [the z113 board](../../data/z113/board/memo.md), astra-1. Price is not the price of an arbitrary marked frame.

**Decoder (board, including boundary).** At price ≤2 either we have the two-link path with diagonal `a,t,b`, both links −1, `p=atb−a−b`, or one coordinate splits off. For the path `at−1,tb−1` are both negative: their product is `pt+1`. The interior decoder is [DEDEKIND_ES](../../DEDEKIND_ES.md) §4: one of `a,t,b,at−1,tb−1` is divisible by four. A 1 in the word gives a negative divisor of `p+1` by the factorization. Such a divisor gives an odd factor `3 mod 4` by reciprocity (`χ(2)=1`); this gives the length-two boundary in that reference. In the split case the p-block has to be binary since a p-line would have square pairing; the isolated coordinate has norm 1. The binary determinant is `ab−j²=p`, `j=0,1,2`; zero is impossible by the same sign check. For `j=1,2`, a negative odd divisor of `p+j²` is again `3 mod 4`, giving respectively the boundary and the `p+4` Type II line. For the latter, use the test below with `E=d=1`.

**Price 3.** For a minimizing frame the following list exhausts the partitions of the surviving multiplicities. Whenever a new path has middle entry 1, use the boundary decoder rather than asserting the path frame is obtuse. All row sums must be nonnegative and all omitted-vertex alternatives must cost at least 3. These are moves on **subfamilies**, not an existence assertion at every such frame.

* Three parallel edges: isolated unit, `p=ab−9`. For any negative divisor `q∣p+9` with `q≡−1 (9)` take the path `9,(q+1)/9,(p+9)/q`. Its endpoint cofactor is q. The congruence, not just negativity, is needed here.
* Triangle of ones: `p=abc−a−b−c−2`. Fixing any pair `a,b` with `q=ab−1` negative, `p+S=cq`, `S=a+b+2`. If `S∣ab`, the new path `S,ab/S,c` has the same cofactor q and determinant p. This changes the binary plane, not just the superbase. The unrestricted triangle problem was already distinguished from the path in [z9_triangle_shapes](../../BRAINSTORM/z9_triangle_shapes.md).
* Two links 2,1: put `a` on the end with link 2, then `t,b`. Now

      p=atb−a−4b,        A=tb−1,        p+4b=aA.

  A is negative (it is a cofactor; if `p∣A` then `p∣b`, impossible). For `4∣t`, the basis change **of lattice** `x,z,y → x,z/2,2y` gives path `a,t/4,4b`, with the same cofactor A. This is an actual 2-neighbour. `t=4` gives a boundary word. More generally, if some `d²∣b` has `4∣td`, put `E=b/d²`, `f=td/4`. Then `A=4Edf−1` divides `p+4Ed²`. In general for `A=4Edf−1`, `m=(p+4Ed²)/A` integral, we have `B=fm−d=(fp+d)/A>0` and

      4/p = 1/(EdB) + 1/(p f E d) + 1/(p f E B).

  This is [GEOM_LATTICE](../z84/GEOM_LATTICE.md) §2, Type II. This last exit may pay directly rather than lower the price to two.

  Here are the exact outstanding parity branches of the d test. We have `a` odd, `tb` even. If `t≡2 (4)` then `4∣b` pays and `b≡2 (4)` is impossible: `A≡3 (8)` and for `b=2B` with B odd the Jacobi symbol `(−b/A)=+1` by `A≡−1 (B)`. For b odd, `A≡1 (4)` gives `(−b/A)=(−1/b)`; hence `b≡3 (4)` is left over. For t odd, `16∣b` pays and `b≡2 (4)` requires `t≡3 (4)` by `(−b/A)=(2/A)(−1/(b/2))=(−1/t)`. At valuations 2 and 3 of b the sign is automatically negative by `A≡3,7 (8)` respectively. Necessity of the stated powers of two for **this d test** follows by valuations. The sign computed is χ(A) by reciprocity. The outstanding cases do occur, for instance the 102001 singleton below has `t=1379,b=2` and the 712321 singleton has `t=38,b=56` (the latter **pays directly** with `d=2` even though it has no board down-edge).

## 2. Adaptive re-gluing and finite tests

**Re-gluing lemma.** Let v be a basis vector of norm D in any positive integral lattice, and `r²≡1 (D)`. Keep v and replace each other basis vector x by

    x′=x+(f′−f)v/D,     f=(x,v),   f′≡rf (D).

All pairings are integral: the change on x,y is `(f′g′−fg)/D`. This is a rational determinant-one change preserving the perpendicular projections. Different choices of the representatives give the same lattice. If `gcd(D,det G)=1` the pairing functional is primitive and the new lattice modulo its intersection with the old one is cyclic of order `D/gcd(r−1,D)` (read the added fractions mod 1); the reverse index is equal. For determinant p the p-adic lattice is unchanged. This works also on the lattice of Gram `adj G` (p times the dual metric), then return by `adj / p`; the integrality at p is unchanged and the two operations are inverse. This is a single lattice-dependent choice, including changes at many primes, with exact control of the new pairings before Selling reduction. It is not connectivity. At the ramified prime p alone no analogous nontrivial move is available here: locally diagonalize as a unimodular binary plane and p times a unit. The plane mod p is anisotropic since its determinant is negative and `χ(−1)=1`. Integrality of the norm forces both plane coordinates and the last coordinate integral by their different valuation parities. The lattice is already the whole integral-norm set in that space.

**Canonicalization (elementary).** On `L/2L` the minimum norm of a class x is the cut weight: in `Σ w_ij (x_i−x_j)²` take zero-one representatives with `x₀=0`. In dual masks `s∈F₂³−{0}` the six weights at `1,2,4,3,5,6` are respectively the three spokes and the links 12,13,23; put zero at 7. The cut function is `Σ w_s [s·x=1]`, so its Fourier coefficients recover the weights. Every change of binary coordinates with a zero at the new 7 is realized. Indeed one can move any missing edge to the extra zero slot: Selling's step at a zero pairing of vertices i,j makes the four new vertex residues precisely the four x with `s_ij·x=1` for the old missing-edge mask. Permutations of those vertices give the 24 possible orderings (the stabilizer of one nonzero functional in `GL₃(F₂)`). Thus minimizing over 168 dual permutations keeping a zero in slot 7 gives the true price, and breaking ties by the ordered entries of the resulting Gram gives an exact isometry key. No floating reduction tolerance.

**Exhaustion.** The determinant is the weighted tree sum by Cauchy–Binet on the reduced incidence matrix (the minors are ±1 on trees and zero otherwise). A maximum-weight spanning tree with weights `A≥B≥C≥1` has `ABC≤p`. Up to relabeling it is a star or a path with one of three ranks on the central edge. Bound each chord by the least weight of the path in the tree. Enumerate `C,B` using `C³≤p, B²C≤p`, enumerate chords, solve linearly with positive coefficient for A. This covers all ties. Test the sign and canonicalize.

**EVIDENCE.** `scripts/z114_selling_graph.cpp`, tuples `price:a,b,c;−G₂₃,−G₁₃,−G₁₂`. Numbers of classes:

|p|total|≤2|3|
|---:|---:|---:|---:|
|2521|166|2|15|
|3361|221|4|10|
|66529|4208|9|8|
|102001|6449|15|19|

The `board` lines take 3,5,7,11,13 and all odd primes dividing a nonzero `d±1`, d any edge, two-edge sum or cut, as in Astra R2 of z113. For each isotropic projective line v mod ℓ, lift to norm 0 mod ℓ², divide by ℓ and adjoin to the orthogonal kernel mod ℓ. Explicitly take `v_j=1`, `i≠j` with `w_i=(Gv)_i` a unit, k the other coordinate, lift by `ℓh e_i` with `2h w_i≡−G[v]/ℓ`. Use the divided lift, `ℓe_i`, `e_k−(w_k/w_i)e_i` with the ratio taken modulo ℓ; these generate by integrality and determinant. The projective lines are enumerated by solving quadratics. At `102001` on `3:2,37,1379;2,1,0` the only non-increases among 1084 neighbours are three self edges. At `712321` on `3:38,56,335;0,2,1` the only one among 1726 is a self edge. Live Opus reviewer RSELLING independently reproduced both sinks and the first two census rows (3-neighbour BFS and mass check). The reviewer also caught an earlier parity error about odd b in §1.

The `glue` test takes all `v∈{0,±1}³−{0}` in the canonical basis on G and separately on `adj G`, `p∤D`, all r as in the lemma (one of each ± pair by reflection). Among distinct nonself outputs at those same singletons, counts 27 and 35, best prices are 4 and 12 respectively. In contrast `3:3,4,307;0,2,1` at 3361 uses the second adjugate vector `D=917,r=132` and reaches `2:3,29,39;1,1,0`. This scope does **not** include arbitrary directions or allowing the price to increase before a net drop.

## 3. Rebuild the short plane — strict decrease down to a sublogarithmic bound

**Theorem (inputs in §0).** There is an absolute C such that every sufficiently large prime `p≡1 (8)` has a negative determinant-p ternary lattice of price `≤C (log p)^(39/40)`. More precisely we can use **any** of `≫Q/log Q` auxiliary negative primes q at scale `Q=C₀ log²p`, for an absolute large C₀, as the determinant of the new plane. Thus the price strictly decreases from any lattice above the bound. There is no necessity to find a connecting walk; this step constructs the result explicitly. The direct seed `⟨1⟩⊕[[q,−u],[−u,(p+u²)/q]]`, `u²≡−p (q), 0≤u≤q/2`, only gives `O(Q)` for those q. Compare [GLUE](../z93/GLUE.md) §§9–11: HJ **length** can be made much smaller; a length-r word gives a rank-r lattice, not a price-r ternary construction.

**Plane and target.** Put `δ=39/160`, `X=Q^δ`. Use primes `q∈[Q,2Q]`, `q≡3 (4)`, `χ(q)=−1`. For such q we will find odd primes `d₁,d₂∈[X,2X]`, both squares mod q, and write `a=d₁d₂`. The only target needed is

    5X⁴ ≤ H ≤ 6X⁴,          H²≡−pa (q).                         (1)

Since each `d_i` splits for `−q` by reciprocity, take `k²≡−q (a)` (Hensel lift for a repeated prime). Choose `0<k<a, 0≤u<a` with `ku≡H (a)`; change k,u to `a−k,a−u` together if needed to have `k+u≤a`. Define

    b=(q+k²)/a,     v=(H−ku)/a,     c=(p+b u²+2kuv+a v²)/q.

Then v is a nonnegative integer since `ku≤a²/4≤4X⁴`, and `v≤6X²`. The identity `a(bu²+2kuv+av²)=H²+qu²` proves integrality of c. Now

    [ a  −k  −u ]
    [−k   b  −v ]
    [−u  −v   c ]

has leading minors `a,q,p`, and the one of value q gives the required negative character. Its row sums are nonnegative (`b≥Q/(4X²)≫X²`, `c≥p/(2Q)`, both ratios to X² tend to infinity). This frame has price at most `k+u+v≤10X²` and is obtuse without further reduction. In particular `v≥X²/4`, `b−k−v` and `c−u−v` tend to infinity. Every nonempty proper cut therefore has weight greater than 1 for large q: the only cut not automatically meeting one of those three edges isolates the first vertex, with weight a. The form does not represent 1, unlike the binary seed.

**Prime supplies.** For each p the required q number `≫Q/log Q`. Use a fixed nonnegative smooth weight supported in `(1,2)` with positive integral and the sign projector `(1−χ)(1−χ₋₄)/4` on primes. Each nonconstant term in the log-weighted sum costs `O(√Q log(4pQ))` by Dirichlet GRH and the classical smoothed explicit formula, as in [ALPO_TRANSFER](../z76/ALPO_TRANSFER.md) §6 (endpoint bridge): the Mellin transform decays faster than any power, the zero count per unit interval at height j is `O(log(4p(2+|j|)))`, prime powers cost `O(√Q log² Q)` which here is absorbed. The principal contribution is asymptotic to `Q∫w/4` by PNT. Choose C₀ large enough that the errors are smaller than half the main term. For each q the **same input** at `X` and conductor q gives `≫X/log X` eligible d, since `√X log²(2q)=o(X)`. No use of Burgess below its range.

**Root energy at the auxiliary primes.** In `F_q` choose one square root per eligible d, with arbitrary orientation, and call the set S. Its size N is `Q^(δ+o(1))`. Let `E₄(S)` count the tuples of eight elements whose first four sum to the same value as the last four. For all but `o(Q/log Q)` primes q we have `E₄(S)≪X⁴`, **uniformly** in S of this kind. Indeed tuples with every d occurring an even number of times number `O(X⁴)`. For any other eight primes from the interval, let `r₁,…,r_s` be the distinct primes. The ordinary algebraic integer `α=√d₁+…+√d₄−√d₅−…−√d₈` is nonzero: the prime squareclasses are independent so the multiquadratic field admits independent changes of signs, and some coefficient is odd. Its nonzero integer norm has size at most `(8√(2X))^256`. For every q admitting such a tuple, the homomorphism `ℤ[√r₁,…,√r_s]→F_q` sending each generator to the chosen root kills α. It exists since the squarefree monomials form a rational basis and multiplication uses just the square relations. Hence q divides that norm. Each tuple costs `O(1)` primes at this scale. Summing the non-even part over q costs `O(X⁸)`; at most `O(X⁴)=o(Q/log Q)` exceed X⁴. This averaging is over free q, never over p. For comparison with averaged modular-root energies see [LITERATURE_AUTOMORPHIC](../../LITERATURE_AUTOMORPHIC.md), Kerr–Shkredov–Shparlinski–Zaharescu; only the elementary prime-tuple argument above is needed.

**Fourier step.** For any `t≠0 mod q` put `U=E_{x,y∈S} e_q(txy)` (uniform average). Write μ for the distribution on the field of `x₁+x₂−x₃−x₄` for four independent samples. Jensen gives

    |U|⁴ ≤ E_x |E_y e_q(txy)|⁴ = E_{z∼μ} E_x e_q(txz).

Taking fourth powers, applying Jensen to the last average over z and expanding over x gives

    |U|¹⁶ ≤ Σ_{z,w} μ(z)μ(w)e_q(tzw) ≤ √q · Σ_z μ(z)² = √q · E₄(S)/N⁸.

The middle inequality is Cauchy and finite Fourier Parseval, with no factor of q missing. Thus `|U|≤Q^((1−8δ)/32+o(1))=Q^(−19/640+o(1))`. Take a root R of `−p mod q`, possible by the two signs at q. The fractions `[Rxy]_q/q` consequently have discrepancy `≪Q^(−19/640+o(1))` by Erdős–Turán with cutoff, say, `⌊√Q⌋`, since every tested frequency times R is nonzero. The **same** interval works for all pairs: `(5X⁴/q,6X⁴/q)` has length `≫Q^(−1/40)`, larger than this discrepancy. This proves (1) at every good q. Finally `X²=Q^(39/80)≪(log p)^(39/40)`. ∎

**Gap.** The lower bound forces three controlled off-diagonal entries jointly, not three prescribed entries. For example setting `k=u=1,v=0` would need `a∣q+1` and `q∣pa+1`; it cannot be obtained by the discrepancy estimate. The two large diagonal entries are free in the construction and need not themselves confer any extra divisibilities. Small price here is not a payment test. There is no fixed-level theta, signed transport, average over p, or use of a power-size main term for ES solutions (`FRONTIER.md` §§2–4, B1–B6).

## Replay

In the repository root, putting `tmp` at a scratch directory:

```sh
( set -eo pipefail; ulimit -v 900000
  timeout 60 g++ -std=c++17 -O3 -Wall -Wextra -fsanitize=undefined -fno-sanitize-recover=all scripts/z114_selling_graph.cpp -o "$tmp/graph"
  timeout 60 "$tmp/graph" | diff -u data/z114/selling/census.txt -
  timeout 60 uv run --offline --no-project python -B scripts/z114_selling_screen.py | diff -u data/z114/selling/screen.txt -
)
```
