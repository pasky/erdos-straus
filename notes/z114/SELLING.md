# SELLING — forcing thin members of the determinant-p genus

## §0

Result: Any two lattices of the genus **sharing** a primitive plane determinant `q<p` are cyclic neighbours of index `≤√q` under a suitable identification (§4); even from **price 3**, reaching price ≤2 can require total index `p^(1/2−o(1))`, the exponent of unrestricted reachability (§§6–9, including §9a).
Label: PROVED for the transverse move (§1, elementary) and plane move (ordinary Holzer lemma as in `../z110/HOLZER.md` §2), §§3–4 seed result PROVED rel. quadratic Dirichlet GRH (Lean-checked, unrefereed; `../z84/LIT_SCOUT.md` §2), the standard explicit formula, PNT and elementary Fourier inputs. §§10–12 general high-price result PROVED rel. classical inputs only (binary genus theory, Siegel class number bound, geometry of numbers, Montgomery zero density, Siegel–Walfisz, smoothed explicit formula, PNT, Erdős–Turán). §§6–9 PROVED rel. classical lattice inputs (§6), Brun–Titchmarsh and Siegel–Walfisz (§9); §9a additionally uses the finite integer bounds in `mass.txt` (computer-assisted; author C++ with exact upward rounding, RSELLING independent C check of both ranges). Other computations EVIDENCE, coverage §§1,2,5.
Scope: At every sufficiently large prime `p≡1 (8)`, one step gives price `≪(log p)^(39/40)` from designated binary seeds (§§3–4). From **every** input above `C p^(1/3−1/1500)`, a macro-step of index `≤p^0.49` gives a strict drop to at most this threshold (§§10–12); an exponent-level result only, not continuation to 2. §5 drops from every nonterminal class at four tested primes and the four named z113 traps, but shuffled labels also dropped at 102001: reachability evidence only. §6 lower bounds: positive proportions of primes, **only** starts with a plane of determinant 11 (explicit price-3 families) or prime determinant in a prescribed interval (separate population), product of indices, no restriction on intermediates. No proof of price ≤2 in general or of ES. No priority claim.
Review: live cross-model (Opus RSELLING, accept with fixes on `2a982b8da` §§1–3 and `767b924b1` §§4–5; fixes incorporated); §§6–9 live Opus review on `c9ac0f66d` (proof sketch plus; fixes incorporated); §§10–12 live Opus review on GRH version `8644b776c` (accept with fixes; incorporated), removal of GRH `604ba9b31` live Opus review (proof-sketch level, not line by line; fixes incorporated). §1 transverse test live Opus review on `a74f94807`, including independent verification of the ten hits. §§6,9a live Opus review on `89dd7cb87`, `36e561ad9` (accept; independent numerical checks through `w=10000000`, also replay of supplied engine).
Triage: BARRIER-SCOPED
STATUS delta: none

Throughout `p≡1 (8)` is prime, `χ=(·/p)`. A lattice has positive definite **integral Gram** matrix G, `det G=p`, and χ is −1 on the nonzero diagonal entries of `adj G` modulo p. This is well-defined: the adjugate has rank one mod p and the nonzero diagonal values all differ by square factors. Call such a value negative. The lattice condition is the variable determinant, negative genus of [CONSTRUCTIVE_ES](../../CONSTRUCTIVE_ES.md), not a fixed theta proxy. For odd primes away from p the lattices are unimodular with the same determinant; at p the nonsingular binary part has nonsquare determinant; the dyadic type follows by reciprocity and classification of odd unimodular 2-adic forms (equivalently the isotropic type in [ORDER](../z111/ORDER.md) §2). No genus-to-class transfer theorem will be used.

|Screen|Where used|
|---|---|
|F1 odd squares|A negative cofactor is required; the Jacobi analogue never holds at an odd square. §3 uses `χ(q)=−1` at an actual prime q; §§10–12 need not have prime q.|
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

  Here are the exact outstanding parity branches of the d test. We have `a` odd, `tb` even. If `t≡2 (4)` then `4∣b` pays and `b≡2 (4)` is impossible: `A≡3 (8)` and for `b=2B` with B odd the Jacobi symbol `(−b/A)=+1` by `A≡−1 (B)`. For b odd, `A≡1 (4)` gives `(−b/A)=(−1/b)`; hence `b≡3 (4)` is left over. For t odd, `16∣b` pays and `b≡2 (4)` requires `t≡3 (4)` by `(−b/A)=(2/A)(−1/(b/2))=(−1/t)`. At valuations 2 and 3 of b the sign is automatically negative by `A≡3,7 (8)` respectively. Necessity of the stated powers of two for **this d test** follows by valuations. The sign computed is χ(A) by reciprocity. Thus among admissible inputs the residual is exactly `t≡2 (4), b≡3 (4)` or `t` odd, `v₂(b)∈{1,2,3}`. The 102001 singleton below has `t=1379,b=2`. In contrast the 712321 singleton has `t=38,b=56` and **pays directly** with `d=2` even though it has no board down-edge.

### Transverse path move (all three patterns)

There is also a **direct subfamily exit** using one plane and a transverse line of the input. Take a basis `x,y,z`, with x,y spanning a plane of Gram U, and set

    q=det U,   c=(z,z),   f=−((x,z),(y,z))ᵀ,   S=qc−p=adj(U)[f].

For this move require the first two columns of the output path to span that rational plane, and its **last** column to lie on the rational line of z. The positive integer path sought has both links −1 and determinant p; no reduction of the input basis is needed. A necessary and sufficient test is `S>0` and

    m²∣c,     n²∣q,     (m,n)=1,      S∣w²q+1,      w=m/n>0.

It reaches `S,(w²q+1)/S,c/w²` at index `≤mn√S`. For a positive integral path with all letters ≥2 the row sums are nonnegative; letters 1 are decoded by §1. This gives an identity on the indicated subfamily, not a way to force the tied divisibility `S∣w²q+1`. The two rational subspaces are tied to the input basis.

**Proof.** Write `W=(f₂,−f₁)ᵀ`, `R=adj(U) f` in the plane basis. Then `W,R` are U-orthogonal, of squared lengths `S,qS`, with `det[W,R]=S`; they pair with z to `0,−S`. If `S=0`, the link to z is impossible. Otherwise, up to simultaneous negation, the last column must be `z/w` for rational `w>0`. The middle column therefore has R-coefficient `w/S`. The first column is a multiple of W, necessarily `±W` by the determinant-one-in-absolute-value condition. The remaining pairing forces the columns

    ±W,   (wR∓W)/S,   z/w.

They have the displayed diagonal. Its integrality (including integrality of the new principal minor `w²q`) is precisely the test. The negative character is preserved: the relative denominator computed below is prime to p whenever the bound is `<p`; even without this bound both lattices coincide at p by §2's integral-norm observation.

For the index note `RRᵀ+qWWᵀ=S adj(U)` and `WRᵀ−RWᵀ≡0 (S)`. Thus **every** entry of `(mR+nW)(mR−nW)ᵀ` vanishes modulo S. The gcds of S with the two pairs of entries multiply to a multiple of S. One sign therefore gives common denominator at most `mn√S`, and the local elementary-divisor symmetry in §4 gives the index bound. ∎

**Examples.** For the triangle use `S=a+b+2`, `q=ab−1`, `w=2` when `4∣c`. Since `4q=S(S−4)−(a−b)²`, it suffices that `S∣(a−b)²−1`. In particular **every triangle with two consecutive diagonals, smaller one even, pays by a 2-neighbour**: order them `a,b=a+1`. Then `q≡1 (2), S≡3 (4)` force `4∣c`. The basis `x−y,x+y,z/2` gives the path directly, e.g. `10,11,936 → 23,19,234` at 102001. For the 2,1 pattern take `q=at−4, c=b, S=a`: `w=2` works for `4∣b, a∣15` even when t is odd. On the parallel pattern with isolated unit and binary block `a,b;−3`, take the plane of the unit and the a-vector and z the b-vector. The earlier criterion with `q=a≡−1 (9)` then costs index at most three.

**All-bases test (EVIDENCE).** `scripts/z114_selling_transverse.py` uses all 53 price-3 inputs of §5. It gets a transverse path at `1/15, 2/10, 1/8, 6/19` of the four censuses respectively, and `0/1` at 712321; **none** of the four board traps. See `data/z114/selling/transverse.txt` for the successful rational lifts. For exhaustion, write the output as `S,T,C`. From `p+C=(TC−1)S` we have `S≤p+2` (if `T≥2` use `TC−1≥C`; if `T=1` use `(S−1)(C−1)=p+1`). Thus `qc≤2p+2`. Bound q by dividing this by the minimum cut (§2). Enumerate primitive plane normals by the box in §5 and Gauss-reduce each plane. After fixing one completion, z varies by an arbitrary plane vector; its new projection has squared length `S/q≤(p+2)/q`, giving the two coordinate bounds by inverse Gram. For each such pair test all square divisors; the script checks determinant, Gram, Smith divisors and bound on hits. RSELLING independently checked all ten hits (including negative sign and source price), not the absence of hits on the other 43 inputs. This is why the wider plane replacements in §4, which do **not** keep the transverse line, still matter.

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

## 3. Rebuild the short plane — sublogarithmic minimum price

**Theorem (inputs in §0).** There is an absolute C such that every sufficiently large prime `p≡1 (8)` has a negative determinant-p ternary lattice of price `≤C (log p)^(39/40)`. More precisely we can use **any** of `≫Q/log Q` auxiliary negative primes q at scale `Q=C₀ log²p`, for an absolute large C₀, as the determinant of the new plane. The output is constructed without a connecting walk or the input of another lattice. The direct seed `⟨1⟩⊕[[q,−u],[−u,(p+u²)/q]]`, `u²≡−p (q), 0≤u≤q/2`, only gives `O(Q)` for those q. Compare [GLUE](../z93/GLUE.md) §§9–11: HJ **length** can be made much smaller; a length-r word gives a rank-r lattice, not a price-r ternary construction.

**Plane and target.** Put `δ=39/160`, `X=Q^δ`. Use primes `q∈[Q,2Q]`, `q≡3 (4)`, `χ(q)=−1`. For such q we will find odd primes `d₁,d₂∈[X,2X]`, both squares mod q (diagonal pairs allowed throughout), and write `a=d₁d₂`. The only target needed is

    5X⁴ ≤ H ≤ 6X⁴,          H²≡−pa (q).                         (1)

Since each `d_i` splits for `−q` by reciprocity, take `k²≡−q (a)` (Hensel lift for a repeated prime). Choose `0<k<a, 0≤u<a` with `ku≡H (a)`; change k,u to `a−k,a−u` together if needed to have `k+u≤a`. Define

    b=(q+k²)/a,     v=(H−ku)/a,     c=(p+b u²+2kuv+a v²)/q.

Then v is a nonnegative integer since `ku≤a²/4≤4X⁴`, and `v≤6X²`. The identity `a(bu²+2kuv+av²)=H²+qu²` proves integrality of c. Now

    [ a  −k  −u ]
    [−k   b  −v ]
    [−u  −v   c ]

has leading minors `a,q,p`, and the one of value q gives the required negative character. Its row sums are nonnegative (`b≥Q/(4X²)≫X²`, `c≥p/(2Q)`, both ratios to X² tend to infinity). This frame has price at most `k+u+v≤10X²` and is obtuse without further reduction. In particular `v≥X²/4`, `b−k−v` and `c−u−v` tend to infinity. Every nonempty proper cut therefore has weight greater than 1 for large q: the only cut not automatically meeting one of those three edges isolates the first vertex, with weight a. The form does not represent 1, unlike the binary seed.

**Prime supplies.** For each p the required q number `≫Q/log Q`. Use a fixed nonnegative smooth weight supported in `(1,2)` with positive integral and the sign projector `(1−χ)(1−χ₋₄)/4` on primes. Each nonconstant term in the log-weighted sum costs `O(√Q log(4pQ))` by Dirichlet GRH and the classical smoothed explicit formula, as in [ALPO_TRANSFER](../z76/ALPO_TRANSFER.md) §6 (endpoint bridge): the Mellin transform decays faster than any power, the zero count per unit interval at height j is `O(log(4p(2+|j|)))`, prime powers cost `O(√Q log² Q)` which here is absorbed. The principal contribution is asymptotic to `Q∫w/4` by PNT. Choose C₀ large enough that the errors are smaller than half the main term. For each q the **same input** at `X` and conductor q gives `≫X/log X` eligible d, since `√X log²(2q)=o(X)`. No use of Burgess below its range.

**Root energy at the auxiliary primes.** In `F_q` choose one square root per eligible d, with arbitrary orientation, and call the set S. Its size N is `Q^(δ+o(1))`. Let `E₄(S)` count the tuples of eight elements whose first four sum to the same value as the last four. For all but `o(Q/log Q)` primes q we have `E₄(S)≪X⁴`, **uniformly** in S of this kind. Indeed tuples with every d occurring an even number of times number `O(X⁴)`. For any other eight primes from the interval, let `r₁,…,r_s` be the distinct primes. The ordinary algebraic integer `α=√d₁+…+√d₄−√d₅−…−√d₈` is nonzero: the prime squareclasses are independent so the multiquadratic field admits independent changes of signs, and some coefficient is odd. Its nonzero integer norm has size at most `(8√(2X))^256`. For every q admitting such a tuple, the homomorphism `ℤ[√r₁,…,√r_s]→F_q` sending each generator to the chosen root kills α. It exists since the squarefree monomials form a rational basis and multiplication uses just the square relations. All the conjugates are in this same ring by the sign changes, so the homomorphism kills their product. Hence q divides that norm. Each tuple costs `O(1)` primes at this scale. Summing the non-even part over q costs `O(X⁸)`; at most `O(X⁴)=o(Q/log Q)` exceed X⁴. This averaging is over free q, never over p. For comparison with averaged modular-root energies see [LITERATURE_AUTOMORPHIC](../../LITERATURE_AUTOMORPHIC.md), Kerr–Shkredov–Shparlinski–Zaharescu; only the elementary prime-tuple argument above is needed.

**Fourier step.** For any `t≠0 mod q` put `U=E_{x,y∈S} e_q(txy)` (uniform average). Write μ for the distribution on the field of `x₁+x₂−x₃−x₄` for four independent samples. Jensen gives

    |U|⁴ ≤ E_x |E_y e_q(txy)|⁴ = E_{z∼μ} E_x e_q(txz).

Taking fourth powers, applying Jensen to the last average over z and expanding over x gives

    |U|¹⁶ ≤ Σ_{z,w} μ(z)μ(w)e_q(tzw) ≤ √q · Σ_z μ(z)² = √q · E₄(S)/N⁸.

The middle inequality is Cauchy and finite Fourier Parseval, with no factor of q missing. Thus `|U|≤Q^((1−8δ)/32+o(1))=Q^(−19/640+o(1))`. Take a root R of `−p mod q`, possible by the two signs at q. The fractions `[Rxy]_q/q` consequently have discrepancy `≪Q^(−19/640+o(1))` by Erdős–Turán with cutoff, say, `⌊√Q⌋`, since every tested frequency times R is nonzero. The **same** interval works for all pairs: `(5X⁴/q,6X⁴/q)` has length `≫Q^(−1/40)`, larger than this discrepancy. This proves (1) at every good q. Finally `X²=Q^(39/80)≪(log p)^(39/40)`. ∎

**Gap.** The lower bound forces three controlled off-diagonal entries jointly, not three prescribed entries. For example setting `k=u=1,v=0` would need `a∣q+1` and `q∣pa+1`; it cannot be obtained by the discrepancy estimate. Even for a *single* auxiliary q, a uniform-in-the-phase hit by this size argument costs `X⁶≫q`: there are `O(X²)` pairs and `O(X⁴)` integers H in this range, each tuple fixing the phase `−p mod q`. This counting observation about all square phases does not bound what can be done **across** q for one p. The two large diagonal entries are free in the construction and need not themselves confer any extra divisibilities. Small price here is not a payment test. There is no fixed-level theta, signed transport, average over p, or use of a power-size main term for ES solutions (`FRONTIER.md` §§2–4, B1–B6).

## 4. A single cyclic move for an entire plane determinant

Here the choice of q comes **from the input lattice**. Let `n∈ℤ³` be primitive in dual coordinates. The plane `ker n` has Gram determinant `q=nᵀ(adj G)n`, by completing a basis of the kernel with a column of n-value 1. Its perpendicular projection of that column has squared norm `p/q`. A *cyclic z-neighbour* means a lattice in the same rational space for which both quotients by the intersection are cyclic of order z. Composite z, including even z, is allowed.

**Theorem.** Suppose `q<p`. Given **any** other integral positive ternary lattice of determinant p with a specified primitive plane of the same determinant q, identify the two rational planes and the perpendicular directions by an isometry so that the lattices are cyclic z-neighbours for some `z≤√q`. The choice of the image of the projection of the last column (the sign in the perpendicular direction) may be fixed. In particular at the negative primes of §3, **any** input with such a plane can move to the thin output by one step of this size. The input need not be the binary seed; conversely a general lattice need not represent those small q by its adjugate.

**Proof.** Complete the marked planes to bases. Write the Gram matrices in blocks

    [ U    f ]      [ U′    f′ ]         [ a  −k ]
    [ fᵀ   c ] ,    [ f′ᵀ   c′ ] ,  U′ = [−k   b ].

Thus `adj(U)[f]=q c−p` and similarly on the right, with square brackets denoting the quadratic evaluation. In particular both planes have primitive Gram entries, since a common prime would divide q and p. We can arrange `(a,q)=1`, with a odd if U′ is odd and `2∥a` otherwise. Indeed at each odd prime dividing q the reduction of U′ has rank one, with a vector representing a unit. At 2 if the plane is even then q is odd and one of the two basis vectors or their sum has norm 2 mod 4 (the pairing is odd); otherwise take an odd norm. Combine by CRT and lift to a primitive vector: keep one coordinate fixed nonzero, adjust the other by multiples of the modulus to avoid all additional primes of the fixed coordinate. Complete by Bézout. Put

    K = [ 0 −1 ],    J=K U,    h=k f′₁+a f′₂.
        [ 1  0 ]

We have `h²+q f′₁² = a adj(U′)[f′]`, so `h²≡−ap (q)` and h is a unit modulo q.

Seek an integral column t of length two and integer Z with

    U[t]=a Z²,     J t≡k t (a),      U(h t+a Z K f)≡0 (q).            (2)

The congruences, with a line choice at 2 below, cut out a sublattice of index `a q` on which the **pairing** of `U ⊥ ⟨−a⟩` vanishes modulo `a q`:

1. At each prime power dividing a, `J−k I` has determinant `q+k²=ab` and has a unit entry since its trace is `−2k` and k is a unit there, except possibly at 2. Thus its kernel there is a primitive line. If the matrix is zero mod 2 we have U even and can take any one line mod 2 since `2∥a`. On each line `det[t,J t]=U[t]` vanishes, and hence so do all the pairings on that cyclic module. The index is a in total.
2. At q the last congruence says `t≡−(a/h) Z K f` modulo the kernel of U on `(ℤ/q)²`. This condition has index q by Smith form `(1,q)` of U. Since `U[K f]=adj(U)[f]≡−p (q)`, with `h²≡−ap` the pairing vanishes here as well.

On this sublattice divide the form by `a q`: it is integral unimodular of signature `(2,1)`. The majorant obtained by replacing `−a` with `+a` before division is of determinant one. Apply the **ordinary** small-null-vector lemma (H) of [HOLZER](../z110/HOLZER.md) §2, which gives a nonzero null vector of majorant norm ≤2. Its majorant is `2Z²/q`, proving `0<Z≤√q` up to overall sign. We do not divide the vector by its content, which could lose the congruences.

Now set

    T = [ t , (Jt−kt)/a ],          F = (T adj(U′) f′ − Z adj(U) f)/q.

T is integral, `Tᵀ U T=Z² U′` (J scales norms by q and turns orthogonally), and `det T=Z²`. For F use `T adj(U′) f′ ≡ (h/a) Jt ≡ Z adj(U) f (q)` by (2) and `K U K=−adj(U)`. Consequently

    [ T/Z    F/Z ]
    [  0      1  ]

is a rational basis change of determinant one with all denominators dividing Z; the last column keeps its perpendicular projection and changes its in-plane projection to `(T/Z) U′⁻¹ f′`. Its Gram matrix is exactly the target. At each prime dividing Z, both lattices are unimodular because `Z<p`; by duality the relative elementary-divisor exponents are stable under negation, so are `−e,0,e`. This proves cyclicity, with index z dividing Z, not necessarily equal to Z. No assumption on how 2 splits in the plane entered. ∎

This controls the **entire** plane replacement, whereas §2's scalar sign flip keeps the rational plane basis itself up to the corresponding dual operation. The move is explicit: enumerate `1≤Z≤√q`, solving the binary norm equation in (2) and checking the congruences. No search in an unbounded neighbour graph. **Forced strict step from the binary seeds.** In fact at `≫Q/log Q` of the §3 primes, this is a price drop by a factor tending to infinity. In the seed with `u≤q/2` and `w=(p+u²)/q` the weights are `1,q−u,w−u,0,0,u` in masks 1 through 6, with the extra zero at 7. Every surviving triangle of dual masks sums to zero over `F₂`, so must meet `{2,4,6}` (the other four are odd); these three weights are ≥u since `w≥q` here. Thus its price is **exactly u**. At most `O(Q^(79/160) log p/log Q)=o(Q/log Q)` primes in this range have `u≤Q^(79/160)`: count prime divisors ≥Q of each `p+u²`. At every remaining good q the seed has the plane `⟨1,q⟩`, so a single cyclic move of index `≤√q` goes from price `>Q^(79/160)` to price `≤10 Q^(78/160)`. This concerns a chosen family of inputs, not a generic class and not continuation to price 2.

## 5. Forward rule and four sinks

Given a nonterminal lattice take all primitive n with `q=nᵀ(adj G)n<p`, in increasing q, one per q. Use the first q for which a replacement from §4 lowers the price. This is a proposed rule, not a theorem that it always succeeds. It tests a finite set of planes and determines the **entire** target shape before the index is needed:

* `n_i²≤q G_ii/p` by Cauchy. For each q reduce the new plane by Gauss, `0≤2k≤a≤b`, `ab−k²=q`, so `3a²≤4q`. The orientation is immaterial here.
* The cyclic group `ℤ²/U′ℤ²` has order q. Its generator can be chosen as `(1,j)` with `b+2kj+a j²` a unit mod q: avoid at most two roots at each odd prime (the Gram entries are primitive), and at 2 use that at least one of a,b is odd if q even. A unit adjugate norm proves order q. Hence enumerate `f′=t(1,j)` modulo `U′ℤ²` with `t²(b+2kj+a j²)≡−p mod q`. Each gives `c′=(p+adj(U′)[f′])/q`. Selling reduction and §2 canonicalization now give the actual price. Cache by q, not by input class.
* For a chosen frame, solve the two-plane lift in §4. In the numerical examples the given reduced bases themselves work without the Bézout adjustment for a. `scripts/z114_selling_lift.py` lets either orientation through and tests the actual matrix identity and Smith divisors, independently of the neighbour routine. A vertex at price ≤2 terminates before this rule.

**EVIDENCE, exact integer runs.** C++ `scripts/z114_selling_plane.h` included in `z114_selling_graph.cpp`, all classes of §2 except terminals. The last row is one additional class only.

|p|strict drops / tested|max first q|distinct q inspected|
|---:|---:|---:|---:|
|2521|164 / 164|1559|261|
|3361|217 / 217|1304|210|
|66529|4199 / 4199|15439|1756|
|102001|6434 / 6434|21717|1942|
|712321|1 / 1|53039|34|

**Explicit upgrades of the board traps.** Rows from `data/z114/selling/planes.txt` and `lifts.txt`. Each lift in the latter lists the three numerator columns in the src basis, divided by z. Their target is the **marked** Gram `(a,b,k,f′₁,f′₂,c′)` of the first file; `dst` is its reduced key. These files supply an explicit forward move for all three price-3 patterns on the census (53 lifts including the additional class), not just an index bound. RSELLING independently checked all 53 for Gram, determinant, sign, canonical target, strict drop, Smith form `(1,z,z²)` and `z²≤q`.

|p|source|n|q|z|reduced target|
|---:|---|---|---:|---:|---|
|2521|`3:6,15,29;0,2,1`|`1,−2,0`|999|18|`2:2,29,44;1,1,0`|
|3361|`3:2,27,64;1,1,1`|`0,1,−3`|586|17|`2:5,20,34;1,0,1`|
|102001|`3:2,37,1379;2,1,0`|`0,1,−1`|2823|22|`2:3,38,903;0,1,1`|
|712321|`3:38,56,335;0,2,1`|`0,2,1`|53039|130|`2:19,54,695;0,1,1`|

The restriction `q<p` does not permit an arbitrary target: e.g. at 66529, `39:9,84,104;35,3,1` and `2:3,55,406;0,1,1` have disjoint primitive plane supports below p (433 and 459 values, full box in the Python replay). Still, many different q are available: a successful finite rule may just be finding existing price-2 classes by a broad search. This census is evidence of **reachability only**. In a separate live null check at 102001, RSELLING reported that all five random reassignments of the price labels also gave a drop from every nonterminal class. A proof must supply the **drop**, not merely justify the index bound. In particular if a plane is to become the first two nodes of a path, its `q=at−1` must divide `pa+1`: this is the moving class test, not a local genus fact.

**Another attempted contraction (elementary).** I also tried to preserve an adjugate edge 1 and lower a root. Write `a d=q r²+1, q c=p+d`, with q negative. Then `q(ac−r²)=ap+1`; `r=1` pays. Choose `k r=1+a v` with `0≤v<r`, and `b=(q+k²)/a`. The Gram with diagonal `a,b,c` and upper entries `k,r,v` has determinant p, with `q(bc−v²)=bp+((d+v)/r)²`. If `d<r` this gives `v=r−d` by reduction modulo r. But it fixes q and c, hence d: the purported descent just reduces r modulo d. Reaching 1 by that rule already requires `d∣q+1` in the input, exactly the boundary condition that pays by the path with letters `d,(q+1)/d,c` (RSELLING also flagged the invariance). A real move needs to change the plane data; §4 does allow that but §5 has no universal supply theorem.

## 6. What index would suffice? The square-root scale

The aim here is to choose how far to jump **after** §4. The answer for the designated starts is that in the worst case the index must be as large in exponent as for arbitrary reachability. This is not inferred from a random model.

**Theorem.** Fix `C₀>0`, `0<ε<1/2`. For all sufficiently large P set `Q=C₀ log²P`. There are `≫P/log P` primes `P<p≤2P`, `p≡1 (840)`, with both properties:

1. A negative lattice of price ≤2 exists (we can require `p≡−1 (11)`).
2. From **every** lattice having a primitive plane of **prime** determinant `q∈[Q,3Q]`, every chain to **any** price ≤2 in this genus has product of indices `>p^(1/2−ε)`. For a step use the index of the common intersection in either lattice after any rational isometric identification. The assertion includes composite indices, plateaus, increasing steps and ℓ-neighbour chains.

**Price-3 variant (§9a, separate population).** For each `j=2,6` and all sufficiently large P, at least 5% of the primes in `(P,2P]`, `p≡1 (840), p≡j (11)` have a price-one class, yet the same lower bound holds from **every** class with a primitive plane of determinant 11. In particular this applies to **all three price-3 patterns** on their respective progressions, with these explicit starts:

* `j=2`: both the triangle `3,4,(p+9)/11` and the isolated unit with binary block `11,(p+9)/11;−3`;
* `j=6`: 2,1 path `a=(p+16)/11,t=3,b=4` in the notation of §1.

Indeed the determinants are p, and the plane of the two indicated small diagonals has cofactor 11 with `χ(11)=−1`. The isolated-unit start has price three by the binary seed calculation in §4 with `q=11,u=3`. For the triangle all six conorms are positive, with three links one. In the 2,1 path the three zero slots in §2 (middle spoke, missing link, extra zero) sum to zero over `F₂`, so after any permutation induced by a change of basis the two remaining zeros sum to the extra slot. No surviving triangle can include both, and the smallest two positive weights are 1 and 2. This proves the claimed price for large p. The two residues are also the exceptional branches at 11 in [Z68_SIGN](../../Z68_SIGN.md) §3, Prop. 7; no result there is required. The index assertion is **not** an obstruction to directly decoding a price-3 class into an ES triple by a different test.

This gives a sharp contrast **within this particular plane family**. From any input with primitive plane determinant 11 one can always reach price ≤3 at index ≤3, for large p. Indeed 11 must be negative; the other possible residues `7,8,10` already allow a terminal path `a,12/a,(p+a)/11` with `a=4,3,1` respectively, sharing that plane determinant. Apply §4 to these or the two starts just described. In residue 6 one can see the drop `4→3` directly: in the §4 binary seed of price `u=4`, write x,y for the orthogonal vectors of norms 1,11, z for the last column pairing with them by `0,−4`. The basis `z,(x+y)/2,−2x` is the claimed 2,1 path at index two. On the lower-bound population a strict further decrease has no such small-index guarantee.

**Non-vacuity of the first population.** We may simultaneously require `≫Q/log Q` eligible q with the strict §4 seed step, **unconditionally**. Here is why the start condition need not be vacuous even without GRH. For all but `o(Q/log Q)` integers `q≡3 (4)` in `[Q,2Q]`, plenty of primes d in the fixed interval `[X,2X]` of §3 have `(-q/d)=1`: by PNT there are `N≍X/log X` test primes and the sum over all q in the interval of the square of the sum of those N characters is `O(QN+X²N²)` by complete-period cancellation for distinct primes. Use Chebyshev and `X=Q^(39/160)`. Thus at `≫Q/log Q` primes q by fixed-AP PNT the d supply holds (reciprocity) and the §3 energy exception and §4 small-u exclusions cost only `o(Q/log Q)`. For the last exclusion, which depends on p, discard it **after** the next test. On the fixed list before this last exclusion, of size `J≫Q/log Q`, the same second moment over all integers in `(P,2P]` of the character sum over q costs `O(PJ+Q²J²)`. Thus all but `O(P/J+Q²)=o(P/log P)` of the p have at least `J/4` negative q before the small-u exclusion. This suffices without GRH on the §6 population, not pointwise for all p. There is no effective onset here (Siegel–Walfisz); small examples in §5 are not tests of the asymptotic. No obstruction is asserted for general starts, for price-unrelated exits, or for longer chains.

**Upper comparison (classical).** Any two specified classes in the genus can be placed as cyclic neighbours of index `<2√p`. Here are details so the comparison concerns exactly the cost above. By Hasse–Minkowski use a common rational quadratic space. Take their even Clifford orders Λ and Λ′ in its quaternion algebra. The reduced norm Gram on Λ is `⟨1⟩⊕adj G`: use the scalar and the three cyclic blades `e_i e_j−(e_i,e_j)` (see [CONSTRUCTIVE_ES](../../CONSTRUCTIVE_ES.md) §2). The orders are conjugate locally: an integral isometry induces an algebra automorphism, inner by Skolem–Noether. Write `Λ′_ℓ=h_ℓ Λ_ℓ h_ℓ⁻¹` with `h_ℓ=1` almost everywhere. On the full lattice with localizations `h_ℓ Λ_ℓ` (ordinary lattice patching), use reduced norm divided by the positive rational d having the valuations of the local reduced norms of `h_ℓ`. Locally this is a unit multiple of the original Gram, hence integral of determinant p² globally. Minkowski's four-dimensional ball gives a nonzero x with normalized norm `m<2√p` (the ball at equality has volume `2π²p>16p`). Then `m x Λ x⁻¹⊂Λ′`: write x locally as `h_ℓ y` with y in the order and `m/nrd(y)` a local unit, and use closure under quaternion conjugation. Restrict to trace zero, then dualize and scale the metric by p to return to the original lattices. Thus `m L′⊂φ(L)`, where φ is the identification induced by conjugation by x, since dualization reverses inclusion. This implies cyclic index dividing m by the elementary-divisor symmetry of §4 away from p, and at p the lattices agree since `m<p` and determinants agree. This comparison does **not** construct a terminal if it is not already supplied.

**Reduction for the lower bound.** Carry the starting rational plane through the identifications, taking its primitive section in each lattice. At a step of index z the intersection indices for these sections both divide z, by injection into the corresponding quotients. Thus after any number of steps its determinant has the form `q w²`, with w a positive rational whose numerator in lowest terms divides the product of indices. Integrality and squarefreeness of q force w integral. So, writing

    R = P^(1−ε),

a chain of cost at most `p^(1/2−ε)` would make the adjugate of a terminal primitively represent `N=q w²≤R`, for large P. We will exclude this for all q in the interval simultaneously, or for `q=11` in the separate variant. For primal G use one of the price ≤2 bases of §1, i.e. a path or a split binary frame. In either case `G` has bounded off-diagonal entries and the product of the three diagonals is `≍P`: in the path case the ratio of p to that product is `1−1/(at)−1/(bt)≥1/4` by positivity and `t≥2`. Consequently G is uniformly comparable with its diagonal as quadratic forms (normalize the diagonal and use the determinant and trace).

## 7. Counting tilted terminal planes

**Lemma.** For fixed prime `q∈[Q,3Q]` or `q=11`, among the primes in §6, those where `adj G` of some terminal primitively represents such N by a vector with **at least two nonzero coordinates** number at most

    P^o(1) (√(P R) + R).

Here and through §8, count frames as an upper bound for primes; `P^o(1)` may absorb logs, powers of q and divisor bounds on polynomial-size integers. Separate the bounded choices of off-diagonals and use dyadic ranges `a_i≍α_i²` for the three diagonal entries, `α₁α₂α₃≍√P` and `α_i≥1`. Write `η=√(R/P)`. The primitive vector n satisfies `|n_i|≪α_i η` by Cauchy. We are counting possible **obstructions to a small-index lower bound** on a population of primes; this is not an average used to infer ES at a prescribed prime.

**Two coordinates.** Set `n=(0,y,z)` after permutation and write `a,b,c` for the diagonal, `r,s,t` for entries 12,13,23. Then

    N = a(c y²+b z²−2t y z) − (s y−r z)².

For fixed `y,z,w` this leaves only divisor-many a and then `≪1+min(α₂²/y²,α₃²/z²)` pairs b,c by coprimality. Bound the minimum by `α₂ α₃/|yz|`, sum, and use `w≤√R` to get `≪P^o(1) √(P R)`.

**Three coordinates.** Put `M=|n₁ n₂ n₃|>0`. Take an integral basis matrix B of `ker n`, with two columns, and write its three rows as vectors `r_iᵀ`. Thus the signed minors are `±n_i`. Gauss-reduce the columns in the diagonal metric `diag(α_i²)`; write X,Y for their lengths in increasing order. Then

    1 ≤ X ≤ Y,    XY ≍ (α₁α₂α₃) (Σ n_i²/α_i²)^(1/2) ≪ √R.

This follows from the area formula and the lower bound on the reduced angle. Let `U=Bᵀ G B`, of determinant N. Its entries are primitive: if a prime divided all of them, completing B to a basis would show that prime divides p, impossible since `N<p`. Thus its discriminant group is cyclic of order `q w²` and the subgroup of order w is isotropic for the bilinear pairing modulo 1 (a multiple `q w` of a generator has integral pairing with itself). Adjoining it gives an integral binary overlattice V of determinant q. Use any Gauss-reduced basis of V. There are `q^O(1)` such Gram matrices, with entries `O(q)` and least eigenvalue bounded below. Hence

    U=Tᵀ V T

for an integral two-by-two T with column lengths `O(X), O(Y)` in ordinary coordinates. In counting T we recover the diagonal of G uniquely, since its variable part in U is

    Σ a_i r_i r_iᵀ,

and the three symmetric matrices are independent (evaluate on perpendiculars to each pair of rows). We claim the following first bound on the count per n:

    ≪ P^o(1) (Y² + R/M).                                         (3)

**Collision proof of (3).** Let Λ now denote the sublattice of integral symmetric matrices generated by the three `r_i r_iᵀ`. U belongs to a fixed translate of Λ. Completing the square in V gives

    V₁₁ U = u uᵀ + q v vᵀ,

where `uᵀ=V₁₁ T₁*+V₁₂ T₂*`, `vᵀ=T₂*` in row notation. Relax to two arbitrary integral vectors in a box of sides `O(qX),O(qY)`, keeping only membership of this sum in the resulting translate of Λ. Character orthogonality on the finite quotient followed by Cauchy bounds the count by the geometric mean of the collision counts

    #{u,u′ : j(uuᵀ−u′u′ᵀ)∈Λ},             j=1,q.

For `x=u+u′, y=u−u′` we have `uuᵀ−u′u′ᵀ=(xyᵀ+yxᵀ)/2`, so a collision implies `j(xyᵀ+yxᵀ)∈2Λ⊂Λ`. At each prime power exactly dividing M choose i with `n_i` a unit by primitivity, and denote the other indices by l,m. Evaluate on `r_l^⊥,r_m^⊥`: every element of Λ gives a multiple of `n_l n_m` and the two perpendiculars form a local basis since their determinant is `±n_i`. The resulting bilinear constraint has invertible matrix before multiplication by j (the middle matrix exchanges the two axes). Combining gives

    xᵀ C y ≡ 0 mod D,         D=M/gcd(M,j),    C invertible mod D.

In a symmetric integer box of radii `U₀≤V₀`, both ≥1, area scale `S=U₀ V₀`, the number of such pairs is `≪P^o(1)(V₀²+S²/D)`. To see this, recall that primitive vectors in a convex symmetric planar box or disk and in a lattice of covolume m number `O(1+area/m)` if primitive also in this lattice: consecutive rays give disjoint triangles of area ≥m/2, with at most two vectors in a collinear set. This applies also to plane sections in higher space. If neither vector lies on an axis, extract contents `d,e≤U₀`, say `d≤e`. There are `O(S/e²)` choices for the second primitive part. The first is cut by a linear congruence of index `D/gcd(D,de)` since the second part is primitive. Its count is `O(1+S gcd(D,de)/(D d²))`. Sum using `gcd(D,de)≤gcd(D,d)gcd(D,e)` and `Σ_{d≤V₀}gcd(D,d)/d≪τ(D)log(2V₀)`. If only the second is on an axis, there are `O(1)` choices per `e≤V₀` and the same bound on the first; use `Σ_{e≤V₀}gcd(D,e)≤V₀ τ(D)`. Both on axes or a zero vector costs `O(V₀²)`. This proves the box bound and (3).

**Summing (3).** The `R/M` term costs `≪R log³P`. For `Y²` separate dyads `X≍H`, so `Y²≪R/H²`, and write x for the first, shortest column of B. For fixed primitive x there are

    ≪ 1 + R/(√P H)

possible primitive n: the plane `n·x=0` has lattice covolume the Euclidean length of x. After scaling n-coordinates by `1/(α_i η)`, the covolume is `≍ H/(η²√P)` by the area formula, and the region lies in a bounded disk. If x has three nonzero coordinates there are `O(H³/√P)` choices for it, giving `O(H²)` choices of n in all since `H≪R^(1/4)` and `R≤P`. It cannot have just one since every `n_i≠0`. If it has just two, say the first two, there are `O(H²/(α₁α₂))` choices. The same `O(H²)` conclusion follows for `α₃≤H`. The exceptional aspect ratio `α₃>H` needs a different count.

## 8. The short two-coordinate column

Continue with `x₃=0, α₃>H`. Here the Y² error in (3) could be too large. Put

    g=gcd(n₁,n₂)>0,    x=±(n₂,−n₁,0)/g,     L=α₁α₂/H.

The second basis column has third entry `±g` by the minors. We have `L≫1`, `g≪L η` by the bounds on n and the fact `max(α₁|x₁|,α₂|x₂|)≍H`. We show that for each n the number of frames is

    ≪ P^o(1) (α₁α₂)² (1 + √R/(H² g)).                          (4)

Fix V and the first column h of T. `V[h]=U₁₁≍H²`. This fixes a linear combination of `a₁,a₂` with coprime coefficients `x₁²,x₂²`; hence `O(1+min(α₁²/x₂²,α₂²/x₁²))=O(L²)` choices. Neither `U₁₂` nor `U₂₂ mod g²` then depends on `a₃`. Write `h=d h₀` with primitive `h₀`, `j=gcd` of the entries of `V h₀`, so `j∣q` by the adjugate. For the other column w of T the equation `hᵀ V w=U₁₂` restricts w, if soluble, to an affine line with step `K V h₀/j` (K as in §4). The length of parameter interval allowed by `|w|≪Y` is `≪q^O(1) Y d/H`, since `|h|≫H/√q`. The second condition `V[w]≡U₂₂ mod g²` is quadratic with leading coefficient `F=q V[h₀]/j²`.

In any interval of length J this congruence has

    ≪ P^o(1) (1 + J √gcd(F,g²)/g)

solutions. Indeed work prime power by prime power. Remove the common content of all coefficients and the modulus (at most `gcd(F,g²)`). With unit leading coefficient complete the square: square roots modulo `ℓ^e` occupy at most four progressions of spacing at least `ℓ^(e/2)` by valuations and the unit-root bound, also at 2 using `(2Ft+B)²` modulo the extra factor 4 with the reduced coefficients. With nonunit leading coefficient a unit linear coefficient gives a unique lift, and otherwise a primitive constant gives no root. Combine by CRT.

The needed loss averages away:

    Σ_h d √gcd(F,g²) ≪ P^o(1) H².                              (5)

Here `gcd(F,g²)≤q gcd(V[h₀],g²)`. For fixed d and `e∣g²` the primitive `h₀` of length `≪H/d` with `e∣V[h₀]` number `≪P^o(1)(1+H²/(d² e))`. In fact they lie on `P^o(1)` projective lines mod e, each an index-e congruence to which the primitive planar bound applies. To check the line count, use the two charts of a primitive pair at each prime power. Off `2q` the binary norm has simple projective roots by its determinant. At q the diagonalized form has valuations `0,1`, so no primitive root lifts to `q²`. At 2 if V is odd diagonalize with a unit pivot and use the unit square-root bound; if even divide the polynomial by 2, its middle coefficient is odd, and simple roots in the charts lift with at most one extra binary digit. This proves the claimed bound. Only `e≪q H²/d²` can occur since the norm is positive. Multiplying by `√e`, summing over divisors and then weighting by d and summing `d≪H` proves (5).

Thus the line count summed over h and the `O(L²)` choices for `a₁,a₂` costs at most `P^o(1) L² H² (1+Y/(H g))`, giving (4). Finally there are `O(H²/(α₁α₂))` possible x, `O(√R/(α₁α₂))` possible `n₃`, and each g gives at most two remaining pairs of coordinates. Sum (4) up to `g≪Lη`. Its first term costs `≪P^o(1) R H/α₃`, and the second `≪P^o(1) R`. This completes the lemma for all aspect ratios. ∎

## 9. Avoiding the one-coordinate events

It remains to exclude principal cofactors on a positive proportion of primes. Here n is a signed coordinate vector. If `N=q w²` is one of the principal cofactors, p lies in one of `O(τ(N)+τ(N+1)+1)` classes mod N: in a path either `ab=N`, giving `p≡−a−b`, or `at−1=N`, giving `p≡−a` (or its reversal); in a split frame either `N=p` (impossible) or `p≡−j²` for link `j=1,2`. Only unit classes need be retained since `p>N`.

**Mass.** The sum over primes `q∈[Q,3Q]`, `w≥1`, `N≤R` of this bound divided by `φ(N)` is bounded absolutely, with the part `w>W` tending to zero as W tends to infinity uniformly in the limsup over P. Indeed `φ(qw²)≥(q−1)w φ(w)` and `τ(qw²)≤2τ(w²)`. For `w≤Q^(1/4)` sum `τ(q w²+1)` by divisors up to `√(3Q w²+1)≪Q^(3/4)`: each divisor l gives one reduced progression for q, or none. Brun–Titchmarsh and `Σ_{l≤T}1/φ(l)≪log(2T)` give `O(Q)` in total, uniformly in w. Now `Σ(1+τ(w²))/(w φ(w))` converges. Above `Q^(1/4)` use the elementary bound `N^(−1+1/20)` up to a constant for the entire weight; the sum is `o(1)`.

**Positive avoidance.** Work inside the single progression `p≡1 (840), p≡−1 (11)` of fixed modulus m. First keep `w≤W` for a fixed W. Sample uniform unit residues consistent with this progression, at all required moduli. Condition on the digits modulo `m·lcm(1,…,W)²`. For Q large, the remaining events are independent by q. Their probabilities `e_q`, each for the union at q, are individually `o_W(1)` by the divisor bound divided by `q−1`; their sum is `O_W(1)` for **every** conditioning by the same Brun–Titchmarsh divisor estimate just used. Its average is bounded independently of W by the mass bound times `φ(m)`. Therefore by Jensen the mean conditional probability of avoiding all these events is bounded below by an absolute positive constant independent of W: use `∏(1−e_q)≥exp(−2Σe_q)`.

Transfer this lower bound, up to a factor two, to primes in the progression in `(P,2P]`. Indeed on each conditioning use an odd-order Bonferroni lower bound; the difference from the independent probability is at most `(Σe_q)^(k+1)/(k+1)!` at order k. Take k sufficiently large depending on W. All resulting terms use moduli at most `m·lcm(1,…,W)² (3Q)^k` and there are at most a fixed power of `log P` of individual residue classes to count. Siegel–Walfisz therefore suffices. For `w>W` a union bound by Brun–Titchmarsh on p costs `O_ε(P/log P)` times the tail mass since `N≤P^(1−ε)`; take W sufficiently large first. The nonprincipal cases of §§7–8, even summed over `O(Q)` primes q, cost `o(P/log P)` by the power saving. This gives the claimed positive proportion. Finally `11∣p+1` supplies the price-one binary frame at all those primes. This proves §6. ∎

### 9a. Starting at price three: the fixed plane 11

**Proof of the variant, computer-assisted.** Keep `m=9240`, fix either progression in the statement, and work in relative prime measure there. The tilted events for `q=11` cost `o(1)` by §§7–8. The principal events must now be avoided at one **fixed** q. Independence in large q is no longer available. We instead bound their total mass strictly below one.

For `N=11w²`, consider shifts h in

    {1,4} ∪ {d : d∣N+1} ∪ {d+N/d : d∣N}.

By §9, `p≡−h (N)` is necessary for a principal event. Keep distinct residues coprime to N compatible with the progression modulo `g=gcd(N,m)`, and write B(w) for their number. Each retained residue has conditional mass `φ(g)/φ(N)` by CRT in unit classes. Explicitly this is `λ(w)/w²` where

    λ(w)=gcd(840,w²) ∏_{ℓ∣w, ℓ prime >11} (1−1/ℓ)^(−1).

Neither 1 nor 4 is compatible modulo 11. Among complementary divisors of `N+1` at most one is compatible, since their residues are inverses mod 11 and `−j` is not self-inverse; a square-root divisor is never compatible. For central shifts the unit condition requires the two factors coprime. Thus

    B(w) ≤ ⌊τ(N+1)/2⌋ + 2^ω(w).

**Finite bounds.** `scripts/z114_selling_mass.cpp`, integer replay `data/z114/selling/mass.txt`, rounds each term *up* in units `10^(−12)`. For `1≤w≤10000` the script enumerates the displayed shifts by divisor pairs, deduplicates and tests compatibility. The total weighted masses are `<0.711, <0.678` for j=2,6 respectively. Through `W=10000000` the remaining sum **with the upper bound** is `<0.044`, common to both. The engine sieves w for the weight and number of prime factors and sieves `11w²+1` on its root classes for primes `≤4W` (including 2 separately, no roots at 11, otherwise Euler's criterion and Tonelli–Shanks, both signs). After dividing out all powers the remaining factor is one or prime since `(4W)²>11W²+1`. The divisor counts are also checked by trial division on the initial range. No floating-point estimates enter the finite bounds. RSELLING's independent C runs gave `0.710156,0.677907` rounded to six places through 10000 and `0.043157925` for the second range (long double, independently sieved). The latter differs from the rigorous upward bound `0.043162946644` by less than `10^(−5)`, consistent with the per-term rounding. RSELLING also reproduced the full output by replaying the supplied engine.

**Tail.** For every n, `τ(n)≤9n^(1/4)`, by maximizing the local factors `(e+1)/ℓ^(e/4)` (only `ℓ=2,3,5,7,11,13` can exceed one, with maximizing exponents `5,3,2,1,1,1`). Similarly `2^ω(n)≤5n^(1/4)` using the same six primes. Hence `B(w)≤9√w` above W. Write `λ(w)=Σ_{d∣w} a_d` with nonnegative coefficients by multiplying the local increments. Then

    Σ a_d/d = (1+3/2+4/4)(1+2/3)(1+4/5)(1+6/7) ∏_{ℓ>11 prime}(1+1/(ℓ(ℓ−1)))
            ≤ 19.5 exp(1/12) < 22.

Since `Σ_{k>x}k^(−3/2)≤3/√x` for every `x>0` (first term plus integral), the tail after W is at most `9·3·22/√W<0.19`. The whole mass is therefore `<0.945` on either progression.

For clarity, transfer a **fixed** initial segment by PNT in progressions and bound the rest up to `N≤R` by Brun–Titchmarsh at `lcm(m,N)≤mR`, costing `O_ε(1)` times the tail mass in relative measure. For fixed ε send this cutoff (not necessarily W) to infinity after taking limsup. Thus the same upper bound applies to the limsup of the prime proportions; the tilted events are negligible. Finally the proportion with no price-one class tends to zero: test any finite set of primes `ℓ≡3 (4)` away from m for `p≡−1 (ℓ)`. The limiting probability of avoiding all is `∏(1−1/(ℓ−1))` by CRT and PNT in progressions, tending to zero by divergence of the reciprocal sum. A hit gives the negative binary block of link one and first diagonal ℓ as in §1. This leaves more than 5% for all sufficiently large P, proving the variant. ∎

**Implication for the search.** The local move of §4 has genuine small-index control on the thin inputs but cannot be iterated at small *total* index to settle the price target, even one unit above it. The lower bound allows arbitrary individual controls, even a sequence tailored to p and the input lattice. It is not a no-go for a rule reaching a square-root-scale product, for different starts, or for a different decoder. The argument counting obstructions in §§7–9 does not give a new lower tail for ES.

## 10. Below the reachability index, from every high-price input

**Theorem (classical inputs in §0, no GRH).** For an absolute C and each sufficiently large prime `p≡1 (8)`, from **any** negative determinant-p lattice one can make a chain of cyclic neighbour steps of product of indices `≤p^0.49` ending at price `≤C p^(499/1500)`. In fact one can take a single cyclic step of at most this index. This is a strict macro-step from any input above that price, not control of the intermediate price. Since `499/1500<1/3` this saves a power even relative to the balanced scale. Neither the index nor the price are claimed optimal. In particular it does not follow by composing the `<2√p` reachability comparison with existence of the §3 lattice.

**Calibration.** The gap `1/1500` in the power is tiny. The onset is ineffective (Siegel and Siegel–Walfisz); even a constant factor loss in the comparison `p/q` against `q^0.4985` at `q≍p^(2/3+0.0002)` can require astronomical p. In §12 the uniform estimate `2^ω(q)=o(Z^(10^(−7)))` for `Z=q^0.1995` uses `ω(q)≤(1+o(1))log q/log log q`, reaching doubly exponential scales in the reciprocal zero-strip width. The index bound is not expected to be near-optimal for this intermediate goal. Asymptotically it is a thin price range: for any fixed `0<η<1/3`, over `p∈(P,2P]`, all classes with price `≤P^(1/3−η)` together number `O(P^(2−3η) log²P)`. Indeed there are `O(P^(1−3η))` choices of the three surviving edges; the product of the three spokes with zeros replaced by ones is ≤2P since the nonzero spokes extend to a positive spanning tree. Sum the ordinary ternary divisor bound. For comparison the total number of classes over these primes `1 mod 8` is `≫P²/log P` by PNT in progressions and the classical supersingular count `p/12+O(1)` with the order correspondence of [CONSTRUCTIVE_ES](../../CONSTRUCTIVE_ES.md) §2 (the quotient there identifies at most four marked edges). This comparison is not used in the theorem.

The strategy is to manufacture many **distinct** small plane determinants from the input by preliminary neighbour steps. We balance the adjugate so the plane can also be chosen to avoid the conductors harmful to the prime supply. For each of these we know which binary residue class we need. Unlike §3 we cannot assume the moduli are prime or that we have a positive proportion of the moduli in a dyadic range. An asymmetric root construction below tolerates this loss.

**Producing the moduli.** Call the adjugate lattice M, i.e. the dual with metric multiplied by p. Its determinant p² gives minimum `q₀≪p^(2/3)` by Minkowski. Use every prime `d∈[D,2D]`, `D=p^0.154`. Take all `d+1` d-neighbours of M. These really are first steps on the original genus: dualize back and rescale; at d the lattices are unimodular and the duals have the same indices, elsewhere unchanged. The projective conic construction in §2 works over any such odd d (a nonsingular ternary has `d+1` projective zeros by splitting a hyperbolic plane over the finite field). Each line gives only one neighbour: the difference of two norm-zero lifts mod `d²` of a fixed line generator is d times a vector of the orthogonal kernel, by polarization. Distinct lines give distinct neighbours by reducing d times the new lattice mod d.

If any of these adjugates has squared minimum `q≤p^(2/3−0.0014)`, rebuild at q using the uniform fallback of §12 and we are done, at cost `d√q`. Otherwise proceed separately at each neighbour as follows.

**Balancing lemma.** Let `λ₁≤λ₂≤λ₃` be successive minima in **length**, A the least covolume (area) of a primitive plane section, and take potential `λ₁ A`. It is `≪p` by Minkowski's second theorem, and initially `≫λ₁³>p^(1−0.0021)` by the planar bound `area≥(1/2)·(product of planar minima)` (Gauss reduction). We can triple or more the potential by a 3-neighbour while either consecutive ratio exceeds 100. Here 3 is away from p. We use §2 on the adjugate, as above; reduction mod 3 of a primitive plane is a plane, and the conic of four lines is not contained in any plane.

* If `λ₂>100λ₁`, choose an isotropic line not perpendicular to the shortest vector x. The new lattice contains `3x` but not x; the new minimum length triples since outside this rational line all lengths are ≥`λ₂/3`. Every plane containing x has its old section cut to index three in the intersection, so its area cannot decrease (the other intersection index is ≤3). Every other plane had area at least `λ₂²/2`, and loses at most a factor three, so remains above `A≤λ₁λ₂`.
* If `λ₃>100λ₂`, use the plane of two independent shortest directions, of area `A≤λ₁λ₂` since any other plane has area at least `λ₁λ₃/2`. Choose an isotropic line outside its reduction and not perpendicular to the whole plane (excluding at most two plus one lines). No new vector appears within the plane, by reduction after multiplying by three, and the old section is cut to index three. Outside, lengths are at least `λ₃/3`, and all other plane areas are at least `λ₁λ₃/6` after the move. Thus minimum length does not decrease and least area triples.

Hence at cost `s=3^k≪p^0.0021` we reach an adjugate with a basis of lengths `≪p^(1/3)` and minimum length `≫p^(1/3)` (successive minima and the standard reduced-basis bound, or lift a Gauss basis in the projection perpendicular to the shortest vector and reduce along that vector). Its localization at d is still that d-neighbour of M.

**Avoiding sparse conductors.** Call a conductor `log p<r≤p` bad if some primitive quadratic character of conductor r has a nontrivial zero with `β≥1−10^(−7)`, `|γ|≤r`. In a dyad `[R,2R]` there are `≪R^0.000002` of these r: use Montgomery's bound `(U²T)^(3ν) log⁹(2UT)` for all primitive zeros with `β≥1−ν`, conductor up to U and height up to T, with `U=T=2R` (reference [WILD_ES](../z79/WILD_ES.md) §9.3). The odd part of each r is squarefree and `v₂(r)≤3`.

In the balanced basis choose a primitive v with coefficients in `[1,H]`, `H=⌊p^0.0001⌋`, not in the original M locally at d, and with squared norm q such that **no bad r divides `8q`**. Indeed a positive fraction of the box is primitive by the elementary union bound `Σ_{m≥2}m^(−3)<1`; the d condition excludes `O(H²)` by a nonzero linear equation modulo `d>H`. For each odd squarefree `m≤H` prime to p, the proportion with `m∣q` is `≪1/m` since there are exactly `m²` zeros modulo m by the conic count including the zero vector and CRT. Sum this over bad r with odd part `m≤H`: the cost is `o(1)` by the dyadic bound. For larger odd parts, if a prime factor exceeds `√H`, imposing just that prime costs `O(1/√H)` by the polynomial root bound on a grid (mod that prime the quadratic form is nonzero and the coordinates have maximum point mass `≤1/√H+1/H`). Otherwise a subproduct lies in `[√H,H]` and the preceding box estimate applies. Multiplying by the total bad count `≪p^0.000002` is harmless. Only `r∣8q` are relevant and `8q<p` since

    p^(2/3) ≪ q ≪ p^(2/3+0.0002).

This selection need not test zero-freeness algorithmically: try all the box vectors, checking the prime supplies and resulting frames directly.

**All the selected q are distinct**, one per d and line. Indeed for each, `n=d s v` belongs to M. A repeated q gives n,n′ whose inner product is congruent mod p to one of `±q d s d′ s′` because the adjugate has rank one mod p. But `q d s d′ s′≪p^(2/3+0.0002+2·0.1561)<p/2`, so by Cauchy equality holds over the integers. Thus `v=±v′` by their equal lengths. The local failure to belong to M at d forces `d=d′` (otherwise the other vector belongs there), and reduction of `d v` locally gives the same line.

These q are negative and primitive plane determinants in the corresponding lattices. In each dyadic range `[L,2L]` only `L^(0.456+o(1))` **clean** such integers q can fail our shape construction (§12). The summed loss is at most `p^(0.3041+o(1))`, strictly smaller than `≫D²/log D` by PNT. Once we have the shape, §4 costs at most `√q≪p^(1/3+0.0001)`. The product bound follows since `0.154+0.0021+1/3+0.0001<0.49`. Composing the identifications gives a single cyclic step of index dividing the product: the one-sided inclusions after multiplication by the indices compose, and the relative elementary divisors are symmetric as in §4.

## 11. Pointwise energy at the larger factor

Here is the input that lets the first step stay short. Use any large positive integer modulus q, any unit j modulo q and `Y=q^0.299`. For each of any selection of odd primes `a∈[Y,2Y]`, `a∤q`, take **one** root x of `x²≡ja (q)`, when available. Write S for the set of selected roots. We claim

    E₂(S) := #{x−y=z−w : x,y,z,w∈S} ≤ Y² q^o(1).                    (6)

All equations between field or ring elements here are modulo q. The point of proving this form is **composite q**, arbitrary twists and orientations. Compare Kerr–Shkredov–Shparlinski–Zaharescu Thm 1.1 at prime q (reference in §3); no extension of their theorem is assumed.

**Proof.** Fix a nonzero difference r with K ordered pairs. For each, `x²≡ja, y²≡jb` with distinct primes a,b. Set `t=r²/j` modulo q, `S₀=a+b, T₀=(a−b)²`. Then

    T₀≡2 t S₀−t² mod q.

Indeed `j² T₀≡r²(x+y)²`; we have **not** inverted r at this composite modulus. The integer points `(S₀,T₀)` are collinear: the doubled triangle area of any three is divisible by q and `O(Y³)<q`. Each gives at most two pairs. For any fixed `κ>0` we need only count `K≥q^κ`, since the lower multiplicities cost `≤q^κ |S|²` in energy. On such a line take the primitive integer direction `(n,m)` with `n>0` (equal S₀ gives equal T₀ by its range), writing `n T₀=m S₀+c`. Take g to be the gcd of q and all differences of the integer line parameters. Then

    n≪Y/(gK),   |m|≪Y²/(gK),    m≡2t n mod q/g,    gcd(n,q/g)=1.

The height bounds follow from the span of at least `K/2` distinct parameters spaced by multiples of g. In particular g is small. If `m=0` then `n=1` and `2t≡0 (q/g)` would give `q/g∣4T₀`, impossible since `4T₀≪Y²` and `q/g≫q/Y`. Also `c≠0`: otherwise `a+b` divides `n(a−b)²` and `gcd(a+b,a−b)=2` implies `a+b≤4n`, impossible for large K.

Put `H=Y⁴/q`. We get

    m²+4nc=h q/g,          0<|h|≪H/(gK²).

Divisibility follows by the last two congruences for m and T₀. The size follows from the line bounds and `|c|≪Y³/(gK)`. Vanishing would give `(m−2nS₀)²=16n²ab`, impossible for distinct primes. Write `D₀=gcd(m,q/g)`. The equation implies

    4n²(a−b)²≡h q/g mod |m|.

Since `(m,n)=1`, the square-root progression bound of §8 (or just valuation counting of square roots after removing a factor of at most 4) and `gcd(m,h q/g)≤D₀ |h|` give at most

    q^o(1) (1 + Y √(D₀ |h|)/|m|)

possible differences `a−b`. Each fixes the pair since `m≠0`. Thus `|m|≤q^o(1) Y √(D₀ H/g)/K²`.

Count r with multiplicity in a dyad `[K,2K)`. For each `g,D₀` (divisors of q), count multiples m of D₀ in that range of heights, then h, then `n∣(h q/g−m²)` (nonzero since `nc≠0`). Finally `2nr²≡jm mod q/g` gives at most `q^o(1) g √D₀` residues r mod q; factors at 2 only cost a constant. The product is

    ≤ q^o(1) · Y √(D₀ H/g)/(K² D₀) · H/(gK²) · g √D₀
    ≤ q^o(1) · Y H^(3/2)/K⁴.

Here the counted m,h are nonzero, so no additive 1 is needed. Sum over divisors and dyads with weight `O(K²)`. Since `Y H^(3/2)≤Y²` for `Y≤q^0.3`, and κ may be arbitrarily small, this proves (6). ∎

## 12. The second step: enforce the three short links

**Uniform fallback.** At any primitive plane determinant `q≤p^(2/3−0.0014)` we can reach price `≤q^(1/2+o(1))` for growing q and bounded price for bounded q. Write U for the plane Gram. The content g of its binary polynomial is one or two by primitivity of its Gram entries (§4). After removing g we have a primitive positive binary quadratic form of discriminant `Δ=−4q/g²`. By Gauss's genus theorem (proper classes modulo squares), the number of genera is `≤2^(ω(Δ)+O(1))`; by the class number formula for orders and Siegel's lower bound, each genus has `q^(1/2+o(1))` classes. Indeed passing from the fundamental discriminant to conductor f contributes `f∏_{ℓ∣f}(1−χ_Δ₀(ℓ)/ℓ)` up to a bounded unit factor, with `Δ₀` fundamental. These are classical, ineffective estimates. Return to Gram entries by multiplying the polynomial by g. For any fixed `η>0`, reduced matrices with first diagonal `a<q^(1/2−η)` number at most `q^(1/2−η+o(1))`: the off-diagonal satisfies `k²≡−q (a)`, `2|k|≤a` and hence has `≪q^o(1)√gcd(a,q)` choices by valuations. Sum by divisors of q. We may thus take a matrix U′ in the genus with all entries `≤q^(1/2+o(1))` by Gauss reduction.

Local integral equivalence gives a last column pairing f′ with `adj(U′)[f′]≡−p (q)`: transform the original f in each local basis and combine by CRT (the local basis-change determinants square to one). Complete as in §4 and reduce the in-plane projection of the last column to the fundamental parallelogram of U′. This is still the negative genus: the nonzero principal cofactor q retains its character at p and the dyadic type follows as in §0. Half the sum of the four superbase norms is then `p/q+O(q^(1/2+o(1)))` and decreases under Selling. Every superbase has a member outside the marked plane and hence of norm at least `p/q`. Subtracting the maximum vertex degree gives the assertion; at bounded q just use the reduced original plane. Since `(2/3−0.0014)/2<499/1500`, this fallback followed by the identification of §4 suffices.

**Larger q.** Take any clean q furnished by §10. We can demand an odd prime e in a dyadic interval of scale `Z=q^δ` for either `δ=0.1995` or `0.299`, in either of the following patterns:

* `e≡1 mod 8`, e a square at each odd prime dividing q;
* `e≡−p mod 8`, `−p e` a square at each odd prime dividing q.

Use units at each such prime. The supply is `q^(δ+o(1))`: expand the projector in quadratic characters (and the characters mod 8, also quadratic), with conductor dividing `8q`. The `2^(ω(q)+O(1))=p^o(1)` terms have the same absolute coefficient and distinct inducing primitives by CRT. With a fixed nonnegative smooth weight as in §3, the principal prime log-sum is `≍Z` by PNT, whereas the sum of the absolute errors of all the nonprincipal prime log-sums **before** multiplying by the coefficient is `o(Z)`:

* For conductors `r≤log p` use Siegel–Walfisz, losing at most a fixed power of `log p` in summation.
* At the other r, use the standard smoothed explicit formula as in §3, now without GRH. Zeros at heights at most r cost `O(Z^(1−10^(−7)) log(2r))` per character by cleanliness, the zero count per unit interval and rapid Mellin decay. Higher zeros cost `O(Z r^(−4))` each **character** by the same decay and zero count. This last estimate sums to `o(Z)` even taking all primitive characters, at most r per conductor. Prime powers, omitted primes dividing `8q`, trivial zeros and archimedean terms cost `O(√Z log²p)` per character.

In either pattern `−q` is square mod e. Indeed in the first case this is immediate by reciprocity; in the second `e≡7 (8)` gives `(-q/e)=−(p/q_odd)=−χ(q)=1`, using the full odd part with multiplicity. Hensel lifting and the mod 8 criterion give respectively roots of e and `−p e` modulo q itself.

**Energy and discrepancy.** Set `X=q^0.1995`, `Y=q^0.299`. Use primes of the first pattern at X and of the second at Y. Choose one root per prime as above and let S,T be the respective sets modulo q. As in §3, except at `L^(0.456+o(1))` integers `q∈[L,2L]`,

    E₄(S)/|S|⁸ ≤ q^(−0.456+o(1)).

Indeed the even-multiplicity tuples contribute `O(X⁴)`, negligible after normalization. For each other tuple the same nonzero integral norm, computed with primes in the combined interval for this dyad, must be **divisible by q**, not necessarily by a prime q. It has `L^o(1)` positive divisors by its polynomial size. Thus the nontrivial contributions summed over all moduli cost `≤L^(8·0.1995+o(1))`, giving the exception bound by Markov. Meanwhile (6) gives `E₂(T)/|T|⁴≤q^(−0.598+o(1))` at every clean q.

For frequencies `1≤j≤q^0.0035`, Jensen with powers four then two as in §3, now followed by Parseval modulo an integer, gives

    |E_{x∈S,y∈T} e_q(jxy)|⁸ ≤ [ q gcd(j,q) E₄(S) E₂(T) / (|S|⁸ |T|⁴) ]^(1/2).

Indeed expand the fourth power over x at y fixed, then the second over y at fixed signed four-sum. Each frequency after multiplication by j occurs at most `gcd(j,q)` times. Thus the absolute average is `≤q^(−0.0505/16+o(1))`. By Erdős–Turán the discrepancy is `o(q^(−0.003))`. Some pair of primes gives `a` equal to their product and `H²≡−pa (q)` with `5(XY)²≤H≤6(XY)²`, since this interval divided by q has length `q^(−0.003)`. The primes are distinct for large q, so take `k²≡−q mod a` by CRT. The construction of §3 works unchanged with the scale `X²` there replaced by `XY=q^0.4985`. The bounds for b and c both dominate `XY`, since `b≫q^0.5015` and `(2/3+0.0002)·1.4985<1`. The price is `O(q^0.4985)=O(p^(499/1500))`, proving §10. ∎

**Gap.** The preliminary moves use the given lattice to supply determinants, avoiding both exceptional conductors and high additive energy. The last move enforces the new pairings to a power tolerance. But the angular interval still has many residue classes. For an input already below the threshold no further decrease follows. In particular the §6 inputs already sit far below it; no contradiction with that lower bound arises.

## Replay

In the repository root, putting `tmp` at a scratch directory:

```sh
( set -eo pipefail; ulimit -v 900000
  timeout 60 g++ -std=c++17 -O3 -Wall -Wextra -fsanitize=undefined -fno-sanitize-recover=all scripts/z114_selling_graph.cpp -o "$tmp/graph"
  timeout 60 g++ -std=c++17 -O3 -Wall -Wextra -fsanitize=undefined -fno-sanitize-recover=all scripts/z114_selling_mass.cpp -o "$tmp/mass"
  timeout 120 "$tmp/mass" | diff -u data/z114/selling/mass.txt -
  timeout 60 "$tmp/graph" | diff -u data/z114/selling/census.txt -
  timeout 60 uv run --offline --no-project python -B scripts/z114_selling_screen.py | diff -u data/z114/selling/screen.txt -
  timeout 60 "$tmp/graph" all | diff -u data/z114/selling/planes.txt -
  timeout 60 uv run --offline --no-project python -B scripts/z114_selling_lift.py | diff -u data/z114/selling/lifts.txt -
  timeout 60 uv run --offline --no-project python -B scripts/z114_selling_transverse.py | diff -u data/z114/selling/transverse.txt -
)
```
