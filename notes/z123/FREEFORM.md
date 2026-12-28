# FREEFORM — rotating a long minimum to a shorter one

## 0. Status

Result: At every sufficiently large prime `p≡1 (8)` there are `>p^(1/4)` negative Fricke cells N with a genuine strict descent `r_N ≫ p^(1/4−ε) → r_M ≪ p^(31/368)` to their quarter-turn mates M, for any fixed ε>0. The upper bound holds on all but a power-saving exceptional set in the stated reservoir. No paid donor or loan is used.

Label: PROVED rel. [EISEN](../z114/EISEN.md) §§5,6,8,10,11, [MINWIND](../z115/MINWIND.md) §§5,8, [UNWIND](../z120/UNWIND.md) §§1–4 (including their congruence expansion and finite pressure inputs), [THREE](../z122/THREE.md) §8, Burgess, Siegel and elementary divisor bounds; ineffective. No GRH.

Scope: Shortest symmetric odd **through the specified cell**, and hence the upper bound also for the symmetric odd minimum. Not a strict drop from that global minimum. Not winding one, ES, or eventual ES. `p≡1 (8)` includes all Mordell hard primes. No priority claim.

Review: none

Triage: RECORD (new bound on a restriction of the odd-winding relaxation; not an improvement to the unrestricted `1/23`)

STATUS delta: optional addition to odd θ row after review: `At p≡1 (8), for >p^(1/4) negative Fricke midpoints one can achieve symmetric odd winding ≪p^(31/368) through the midpoint (z123 FREEFORM §§1–5, same pressure inputs plus Burgess and Siegel; ineffective).`

| Screen | Where used |
|---|---|
| F1 odd squares | The negative packet needs `−p` square modulo `U≡3 (4)`, prime to p. A square input cannot supply it. Odd winding itself changes the Jacobi sheet. |
| F2 numerator 8 | The shears have width 2. Symmetric cost one would give Type II with multiplier 1, not the extra even multiplier for 8. 131 is outside the domain; at 241 the symmetric pair `(1,9,62)` and its reverse works for 4 only. |
| F3 4545 | The relative row line uses a field and the compact comparison uses the prime-level private-slit geometry. Moreover `−4p` is fundamental here. No deduction from odd winding alone; at 4545 it need not descend to one. |
| F4 restricted | No ★ restriction. Even the symmetric **global** odd minimum is >1 e.g. at 193 and 3361 by `UNWIND` §6, and the argument neither assumes nor proves that it is always ≤3 at the `II₁` zeros. |

**Attribution.** The REDUCE lane and I independently used skew Fricke cells and the backwards bounded-digit construction. I use REDUCE's convenient choice of doing the vertical part in the second chart. The point here is that a large family of *different endpoints* amplifies this construction, and the reflected endpoints have a long forced alternating string. One cannot just change the endpoint in a congruence expansion estimate without controlling the overlaps.

## 1. The endpoints and the quarter-turn

Use the undeleted two-tessellation system of `EISEN` with `D=diag(p,1)`, `A=[[1,0],[2,1]]`, `B=[[1,−2],[0,1]]`, original second tape (forward letters `A⁻¹,B⁻¹`), `S=[[0,−1],[1,0]]`. The base cell O has matrix D. A cell in charts X,Y has matrix `Y⁻¹ D X` with the lifts whose diagonal entries are 1 mod 4. In the first local quadrangle coordinate f the second coordinate is the Möbius image g by this matrix.

Fix `H=p^(1/4+η)`, with η>0 a sufficiently small fixed constant to be specified in §5. Use **all**

    H/2<U≤H,    U≡3 mod 4,      0<z<U,    z even,     U | p+z²,
    K=(p+z²)/U,     ρ=z/U,      T=p/U²,
    M=[−U,z; z,−K],      R=[1,−1; 1,1],       N=R M R⁻¹.                 (1)

Here `[a,b; c,d]` is a matrix. These are negative Fricke cells, in the sense of `THREE` (16). Indeed `K≡3 mod 4`, and `K>U` at large p. The rotation gives

    N=[−(U+K+2z)/2,(K−U)/2; (K−U)/2,−(U+K−2z)/2].

The diagonals are 1 mod 4: `K≡U+4 (8)` if `z≡2 (4)` and `K≡U (8)` otherwise, since `p≡1 (8)`. Both diagonal magnitudes strictly exceed the even off-diagonal by `U±z`. Both matrices have determinant p. Neither operation identifies different input pairs since the relative matrix is an invariant and R is invertible. This rotation is used on charts, **not** claimed to be an automorphism on the original level quotient.

To recall the realization: choose X in the level-two shear group with bottom row spanning the matrix row line mod p. Then `Y=D X M⁻¹` is integral by that line, determinant one with the prescribed level and lift. The two open quadrangles meet at `f=ρ+i√T`, `Sg=f`. This proves existence, and transpose fixes the cell under Fricke. The same proof applies to N. By `EISEN` §8 there are directed paths J from O to each cell. Write `J*` for reversal with Fricke. By `THREE` §8, `J J*` has odd winding (the lifted symmetric matrix `Dγ` is negative definite) and every symmetric return with this midpoint has such a decomposition after retiming. Write `r_M,r_N` for the minima of these **whole** costs, and `r_sym` for the global symmetric odd minimum. If the total number of switches of J on its two tapes is d, then its double has winding in `[d/2,(d+1)/2]` by the two joins and the switch formula. On open paths d counts switches within each tape only.

## 2. Lower bound: any route to N contains a long alternating string

The map R really does preserve the **slit tessellation upstairs**. On primitive columns it interchanges color 1 with the union of the other colors: exactly the columns of color 1 get divided by two to make the image primitive, giving coordinates summing to an odd number. Thus the determinant of endpoints of a slit is preserved in absolute value, in both directions. R preserves the initial quadrangle, reverses every primal orientation and hence the dual directions. It turns repetitions into alternations in a local chart: projectively

    R A R⁻¹=A⁻¹ S,      R B R⁻¹=B⁻¹ S,

and S preserves the tile and interchanges A,B by conjugation. This holds for inverse strings too, with the appropriate initial phase. Consequently a path through n consecutive vertical sides going the same way, in one projection, has n alternating letters in the R-rotated projection. The same holds for `R S⁻¹` by the letter exchange.

Lift any directed path `O→N` and look from its terminal end. Call the local coordinates there `f_N,g_N`. Change both charts by setting `f=R⁻¹ f_N`, `y=S R⁻¹ g_N`. They now satisfy

    y=ρ−T/(f−ρ).                                                     (2)

The ending N tile pair becomes the two initial quadrangles. The starting O lift has a common *ideal endpoint* (take the image of 0 in its O charts). In the new coordinates its values x,y₀ are **finite real numbers**: in the terminal charts that endpoint has color 0 by level two on both projections, hence color 1 after the chart changes. Taking the boundary value in (2) gives `|x−ρ| |y₀−ρ|=T`. Thus one of `|x|,|y₀|` is at least `√T−1`. This uses a common endpoint of the starting tile pair, not a simultaneous limit supplied by an arbitrary pair of paths.

All odd vertical lines strictly between the initial strip `|Re|<1` (including its boundary lines when separating) and this real value separate the terminal tile from the starting tile in that projection. Indeed the starting tile has the indicated real point in its closure, and a quadrangle cannot cross a slit. These are a consecutive initial segment of the tree path *read from N*: the vertical strip tiles about infinity form a path from the initial tile and the projection itinerary is reduced. Thus `≥(√T−3)/2` consecutive same-direction vertical crossings occur. Returning to the original coordinates uses R or `R S⁻¹`, hence gives an alternating string of at least this length, on one of the original tapes. In particular

    r_N ≥ (√T−5)/4.                                                  (3)

No hypothesis of cheap even donors, nor any upper bound on the other tape, enters this inequality.

## 3. Many endpoints, without a prime of logarithmic size

There are `H p^−o(1)` pairs in (1). Here and below a lower bound of this form means `≫_ξ H p^−ξ` for every fixed ξ>0. We give details because a small *integer* nonresidue `3 mod 4` need not admit a square root of `−p`. Pollack's quarter-power prime bound (`CAP_DOWN` Cor. 2.1, detector in its introduction) gives one small prime with both conditions, but one is not enough for the amplification in §5.

Let `χ₄` be the nontrivial character modulo 4, `χ_p` the Legendre character, `χ=χ₄χ_p` of fundamental discriminant `−4p`. For odd n write `b(n)=Σ_{d|n}χ(d)` and `a(n)=#{z mod n:z²≡−p}`. For `n<p` one has

    b(n) = Σ_{j²|n} a(n/j²).

This follows at each odd prime by the two simple roots when split and no roots when inert (and `a(1)=1`). For `p^(1/4+η/2)≤X≤H`,

    Σ_{n≤X, n≡3(4)} b(n) = X L(1,χ)/4 + O_η(X p^−c)                   (4)

for some fixed c>0. Indeed use `Y=p^(1/4+η/4)` as the splitting point for d. The odd-n sum for `d≤Y` gives `X Σ_{d≤Y}χ(d)/d /2 + O(Y)`. Above Y the sums of χ over d up to `W≥Y` are `≪_η W p^−c` by Burgess; the same holds for `χ_p` restricted to odd d. One can use the classical cube-free conductor bound `W^(1−1/k) (4p)^((k+1)/(4k²)+o(1))` with large fixed k, using even-term subtraction for the odd restriction and periodicity for long intervals. Partial summation to `p²` (beyond the conductor apply Burgess to a partial period, or bound short remaining periods trivially), then periodicity bounding partial sums by `4p`, gives an error `O_η(p^−c)` for the omitted L-tail, decreasing c. Summing first in d for `d>Y` and then in its cofactor costs `≪_η X p^−c` after another decrease. The odd-n sum twisted by `χ₄(n)` has the same error with no main term: the d-coefficient is now `χ_p(d)` on odd d, and below Y the sum of `χ₄` on the cofactor is bounded. This proves (4).

Möbius-invert the square sum for odd `j≤p^(η/5)` using (4) at `X=H/j²,H/(2j²)`. The larger j cost `≪ H log H /p^(η/5)` by `b(n)≤τ(n)`. Since `Σ_{j odd}μ(j)/j²>0` and `L(1,χ)≫_ξ p^−ξ` by Siegel, the dyadic sum of a on the required progression is `≫_η H L(1,χ)`. All roots are units since `U<p` and the input is prime; each has one even lift in `(−U,U)` and negation pairs them without fixed points. This proves the claimed supply of actual M. All sums were at the given p.

## 4. The reverse anchors and their multiplicity

Use the finite bounded-digit limit set in `UNWIND` §4 and `MINWIND` §8.2, with a fixed pressure exponent `δ>19/23`, `δ<1`. It gives `≫T^δ` points x in a fixed compact subinterval of `(0,1)` with spacing at least `C/T` for any chosen fixed C, by the separated stopping rule in `EISEN` §11. They have uniform bad approximability `|n x−m|≫1/|n|` for nonzero integral n, and bounded runs of HJ digit 2. In (2) use this time **the actual charts at M**, `f,y=Sg`, and choose `y₀=−4+x`.

**Reverse leg.** Start at `f=y=ρ+i√T`. In y move horizontally left to `y₀+i√T`, then vertically down at that real part to height `t∈[L/T,2L/T]`, with L a sufficiently large fixed constant. The y itinerary is positive (as required for travel backwards on the original g tape): two B steps, then the bounded-digit itinerary starting A of x. This is the reflected reduced-ray calculation in `EISEN` §11 Step 3. There are `O(log p)` switches by exponential denominator growth. The first chart crosses only backwards B steps. Indeed by (2), `Re f` increases along both parts (differentiate on the first part, where `|ρ−Re y|≤5<√T`), while `Im f` is `≫L` throughout. On the second part this uses `Im f=T t/((ρ−y₀)²+t²)` and the two ends of the height interval traversed. Thus at the stopping point

    Re f = ρ+T/(ρ−y₀)+O_L(1/T),     2i=ρ+T/(ρ−y₀)+O(1)             (5)

for the translated f tile `B^(−i)`. One may perturb to miss vertices: the chart trees fix the reduced itineraries, and no common edge can be in them since the two required orientations there are incompatible.

**Strong anchors.** One can increase i by any bounded number `0≤j≤J₀` without changing the y tile, choosing the stopping height first. As in `MINWIND` §8.2 the segment at heights `[L/T,2L/T]` has a point a fixed positive hyperbolic distance from any slit for all large T. Indeed by bad approximation vertical rays here stay in a compact part modulo the level-two group below height one. Otherwise, if the whole height segment approached the slits, a limiting pointed geodesic would lie along a slit and its entire extension would stay in that compact part, impossible at its cusps. The displacement by `2j` to the right in f has hyperbolic length `O(J₀/L)`; take L large. The f endpoint after recentering lies in a fixed compact set.

In the shifted f chart the row lattice of `MINWIND` §8.1 is `p^(−1/2) ℤ² M B^(−i)` (include the bounded shift in i). Its vectors are

    (a, (2i−ρ)a−np/U)/√p,         a=U(−m+nρ),    m,n∈ℤ.

Uniformly these lattices stay compact and no limit contains a nonzero **vertical** row. In fact a bounded nonzero vector with `a=o(√p)` would give `n=o(√T)` by the second entry, then `|−m+n y₀|≪1/√T` by (5), impossible by bad approximation (and trivial at `n=0`). This also excludes shortest length tending to zero. Consequently at least one of the bounded shifts can be chosen in the strong core of `MINWIND` §8.1, uniformly in M. To spell out the dependence: take its walk length l first, `J₀=2|B_l|+1` in its notation. Condition 1 follows from compactness with this fixed list of shifts; the finite rational-up-to-scale neighborhoods of condition 2 can be avoided by the no-vertical limit property. For condition 3 a limiting lattice has at most two rational directions, since three would make it rational up to scaling. Each has an injective orbit under these B shifts by nonverticality, hence can meet the finite `B_l` on at most `|B_l|` shifts. Passing to limits for the bounded rows as in §8.2 gives the required uniform separation on some shift. Choosing C in the spacing condition large makes the possible indices distinct within M even after shifting. The reversed directed legs can be lifted from either lift of M in the χ cover.

**Different endpoints.** The f label downstairs is specified by the projective row line mod p, here `(1,2i−ρ)`. For a coincidence,

    2(i₁−i₂) U₁ U₂ = z₁ U₂−z₂ U₁+p h,          h∈ℤ.

But `i_j≪p/U_j²` and the U's are within a factor two, so **h is absolutely bounded**. Modulo `U₁` it gives `U₂≡h z₁ mod U₁`, since `p≡−z₁²` and `z₁` is a unit. There are O(1) choices of `U₂` per h, and at most `|h|` possibilities for `z₂` if `h≠0`, by the reversed congruence `U₁≡−h z₂ mod U₂`. At `h=0` the original equality gives `i₁=i₂`, `z₁/U₁=z₂/U₂` so both pairs are identical. For fixed M the indices used lie in `[1,p)` and are distinct, so each label is used O(1) times overall. This argument counts real shifted tile labels and not just ordered parameters for a collection of idealized rays.

## 5. The strict switch

Choose `η<min(ε,1/100)` small enough that

    1/4 + (1/2−2η)δ > 61/92 = 1/4 + (1/2)(19/23).

Take a fixed α strictly between `61/92` and the left side, below δ. For **any** family of at least `p^(1/4)` cells M in (1), choose one signed lift of each. By §4 we get `≫p^α` distinct backward strong anchors in the χ cover, joined to these lifts in `O(log p)` switches. We also have that many forward ones from `O₊` by `MINWIND` §8 and `UNWIND` §4. If the supplies meet on identical anchor cells there is already a short path; otherwise we use distance cuts.

Here are the changes to the cited `UNWIND` estimate (7), in particular why the smaller α here is allowed. Take D₀ there to be the least total switch distance from `O₊` and the upper terminal value to be the minimum D₀ of the chosen lifts. At each intermediate cut, omitting `O(log p)` levels at each end, the forward anchors are below and the backward ones above: appending the backward paths costs at most their switches plus two. If the same f label occurs on both sides, join its two compact anchors within that tile, as in the compact comparisons of `MINWIND` §8.3. More explicitly, on the retained-walk graph one can fix the forward anchors first. If at least half the backward labels also occur there, join each such pair inside the shared f tile, giving `≫p^α` cut crossings of bounded multiplicity. Otherwise use the disjoint backward labels with the forward list in the ordinary comparison. In either case all crossed segments have compact representatives and weight bounded below by the strong core proof; the finite ball and row bound for the comparisons are chosen large enough to include these within-tile joins. Discard O(1) comparisons incident to common slits as there.

For clarity, in `UNWIND` §§1–4 put `A=p^α`, `σ=(A/p)^(1/4)`. Its §§1–3 require only `p^(−1/4)≤σ=o(1)`, not the `4/5` anchor exponent displayed in §4. In the §4 proof the initial `Q(K₀)≫A` follows by the preceding comparisons, since only segments of weight ≥σ count in Q. The finite compactness hierarchy therefore gives at each cut some pair `K,K′` with `Q(K′)≤p^ξ Q(K)` for arbitrary small fixed ξ>0 (start at `≫A`, total `O(p)`, take more than `2/ξ` enlargements). The error `p^(1+ξ)σ³` in (2) there is `p^ξ A/σ`. With the high arc cutoff `σp^(−2ξ)` the estimates (4)–(6) there give two-way mass `P≫Q(K)` with a constant fraction outgoing and volume `O(P p^(2ξ)/σ)` on the selected side. For each fixed pair of cutoffs and dyadic P the outgoing tails at different distance levels are disjoint, since one step raises D₀ by at most one. They fit on the selected side of the last cut before its anchor median, or on the selected side of the first cut after the median (omit this one level), by nesting. Thus each bin costs `O(p^(2ξ)/σ)` levels. Summing as in (7) gives switch distance `≪_ξ p^(3ξ+(1−α)/4)` to at least one chosen cell. Take ξ small enough that this is `≪p^(31/368)`.

Double by Fricke. This proves that **fewer than `p^(1/4)`** cells M in the entire reservoir can have `r_M>C p^(31/368)`, for an absolute C. The reservoir has size `≫ H p^(−η/2)` by §3. Hence more than `p^(1/4)` matched pairs admit the strict drop of §0 by (3), for large enough p; the bound on `r_sym` also follows. The midpoint changes and no edge sharing with the old path is required. In particular the argument does not invoke `II₁` or the existence of any particular cheaper even return. The comparison is of actual minima, not of two supplied nonminimal paths.

**Gap.** R rotates back to the same pair up to color exchange (`R²=S`). This is one strict descent, not an iteration at the global minimum. A prescription to stay in the same fixed cell faces the power lower bound (3) at the long end; even the selected smaller minimum is not shown to be one. No constant-winding many-endpoint pigeonhole is implicit: the count in §4 is for anchors from which the remainder is still unrestricted.
