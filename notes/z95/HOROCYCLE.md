## §0
Result: The full-cycle approach leaves a small exceptional space; a subpower saving exp(−(log p)^(1−o(1))) suffices for the order transfer, even with no fixed density exponent. Label: PROVED reductions relative to `notes/z93/GLUE.md` §1 and elementary continued fractions; the saving itself is unproved.
Scope: Partial work at a prescribed prime; no new λ bound or ES claim.
Review: none
Triage: NULL
STATUS delta: none

# Conditional mixing at the middle of a rational continued fraction

## 1. Cutting the cycle

Write X for the projective line at p, with uniform probability measure. Let U_j be translation by j on this line and V_j its conjugate by inversion (use the projective convention). Fix 0<δ<1/10. Use self-adjoint averages P,Q of the permutation operators of U_j,V_j respectively over 1≤|j|≤N, N=⌊p^δ⌋. Put K=PQ, J=projection to constants. Then ‖K−J‖≤p^(−c), c=c(δ)>0 after shrinking c, by `GLUE` §1 (insert inversion after P, change the signs of the shifts or reflect as needed). No assumption is made on p in its residue classes beyond primality.

For **any** real marker w:X→[−1,1], put A=P diag(w) Q. For every integer m≥1,

    ∑ s_i(A)^(2m) = tr (AA*)^m ≤ 1+p^(1−2mc).                            (H1)

Here the s_i are singular values. Indeed |A|≤K entry by entry, so the trace is at most tr(KK*)^m; the constant vector is a reducing unit singular direction of K, the rest cost at most p^(−c). In particular for m=⌈1/c⌉ the entire obstruction to any p^(−b) bound on the matrix coefficient is carried by ≤2p^(2mb) pairs of unit directions, for arbitrarily small fixed b>0. These directions can be chosen independently of **both** digital sets. Each such pair u,v (left and right) of singular value s obeys, in the uniform-probability normalization,

    max(‖u‖∞,‖v‖∞) ≤ 2s^(−2m).                                         (H2)

Indeed (AA*)^m u=s^(2m)u, and (KK*)^m|u| is pointwise at most E|u|+√(p+1)p^(−2mc); use K* for v. Thus even a concentration argument using both sets has to contend with *flat* exceptional directions, not just cusp spikes.

There is a specific sufficient criterion for beating the logarithmic order here. Use W=W_{K₀,H} of `GLUE` §14 with p^(1/2−ε)≤K₀≤p^(1/2+ε), 2≤H≤(log p)², extended by zero to ∞, and w=W−E_X W. It is enough to get, for each arbitrarily small fixed δ, some fixed m and a,b>0 with ε<δ/100, uniformly in K₀,H,

    tr (AA*)^m ≪_δ p^(−a),        0<b<a/(2m).                            (H3)

Indeed E_X W≤2/H by counting pairs. Then ‖A‖≪p^(−b). Taking f=1_E, g=1_G∘inv with deep cylinder sets as in `GLUE` §13.3, both of density ≥p^(−d) with d sufficiently small relative to b,δ,ε and the other mixing exponents, P and Q can be inserted at cost O_M(p^(−δ)) in normalized first moment by counting boundaries. The constant term costs ≪|E||G|/H by §1 unmarked expansion. This proves central (29), with absolute main constant. The off-centre reduction and the signed denominator count in §13.3 then give λ(p)=o(log p log₂ p), taking p→∞ first and δ→0 afterwards. Unlike (46), this sufficient condition is for arbitrary vectors and uses no independent real lattice. It is not asserted here.

More concretely (H3) is a signed sum of **closed** alternating shear paths. By cyclicity the step matrices between successive marks in the trace are Q²,P²,Q²,P²,…; every intermediate vertex contributes w. For comparison, if one contiguous gap of 2m steps has all marks omitted in a longer cyclic product, the whole gap can be replaced by J at error O((p+1)p^(−(2m−1)c)): for example (Q²P²)^m−J is a product on the orthocomplement containing 2m−1 transitions QP or PQ between unit contractions. Other factors have norm ≤1. In particular with just one retained mark and a long unmarked return, there is power cancellation since tr(diag(w)J)=0. This does **not** justify the same operation on a fully marked cycle: the intervening diagonal matrices prevent factoring out even one adjacent PQ. Nor does (H1) imply (H3): it leaves a unit budget and no decay of the top mode. Next question: can a large flat mode be amplified into more independent modes than this budget allows?

**Short-cycle self-attack.** In fact (H3) is impossible for fixed m with 2mδ≤1. For the box above, E_X W ≍ 1/H with 1−E_X W bounded away from zero: count coprime pairs (k,l) by Möbius inversion in the rectangle, giving p/(ζ(2)H)+O((K₀+p/(K₀H))log p) pairs; they determine distinct points by the determinant bound. In the sum for A each of (2N)² permutation matrices has an intervening diagonal weight w. The products U_j V_k are distinct projectively (one diagonal entry equals 1, and the off-diagonal entries recover both shifts), and any two can agree on at most two inputs. The diagonal terms of the squared Hilbert-Schmidt norm thus give (p+1)Var_X W/(2N)² with all off-diagonal terms together O(1). By the power-mean inequality,

    tr (AA*)^m ≥ (p+1) (c₀/(N² H))^m

with absolute c₀>0 for large p. This uses no positivity of an individual signed loop. Taking H=3 already gives the obstruction. The question concerns returns *after* this threshold.

## 2. Trading a subpower saving against the **sum**, not the maximum

Write L=log p. In (H3) we can allow the m-th root of the trace to save merely exp(−L^(1−o(1))), with the o(1) uniform in the boxes at each fixed δ. More precisely, it suffices to ask, for every arbitrarily small fixed η>0 and δ>0, for some fixed 0<ε<δ/100, for

    ‖A‖ ≤ exp(−L^(1−η/2))                                                   (H4)

throughout the central range. For example, power cancellation of the trace for one m=m(p)=L^o(1) suffices. Here is a separate proof tracking constants. The issue is that choosing M≫log₂ p to outrun the error and then bounding a protected cost by O(M L) would not work.

Take 0<η<1/4, M=⌈L^η⌉, T=p^(1/2−δ). On (0,1) select ordinary CF cylinders through the first denominator ≥T with digits ≤M **and digit sum ≤D L log M**, where D is a sufficiently large absolute constant. Call this union E; take the same set for G. The stopping time τ is ≤C₀ L by Fibonacci growth. Conditional on every prefix, the next digit has probabilities ≤C₁/n² at n by the distortion ≤4 of the fractional linear parametrization. The mass surviving the cap is ≥(1−C₂/M)^(⌈C₀ L⌉)≥exp(−C₃ L/M). Moreover

    E[1_{digit≤M} exp(digit/M) | prefix] ≤ 1+C₄(log M)/M

by exp(t)−1≤2t on [0,1]. Multiplying up to τ (use factor 1 after stopping) and applying Markov bounds the discarded capped mass by exp(−(D−2C₀C₄)L log M/M). Thus |E|≥exp(−C₅ L/M). The cylinder lengths are ≥1/(2(M+1)²T²), so integer rounding and insertion of P,Q cost O((M+1)²p^(−δ)) in normalized first moment. By `GLUE` (1) with fixed s=δ, the proportion of sign-negative points x with x/p, x⁻¹/p∈E is ≫|E|². By (H4) and the trivial mean bound on W, the unsigned central marked proportion is O(|E|²/H) with an absolute constant; all error terms are little-oh of this benchmark, even for H≤L².

For precision, consider any paid digit c≥3 of x/p, and its preceding upper convergent n/k with l=pn−xk>0. Then (k,l)=1, and c≤p/(kl)≤c+2 by the convergent formula. If k<T this digit is included in the first endpoint's sum. If l<T, then (x⁻¹l+k)/p divided by l (x⁻¹ taken as a positive representative) is a reduced fraction within 1/(3l²) above x⁻¹/p. Hence it too is a convergent, with following digit c′≥c−2. Distinct original convergents give distinct inverse fractions: the reduced inverse numerator and denominator recover k,l, hence n. They lie in the protected prefix on the inverse side, so these two cases together cost O(L log M). Both expansions use the canonical rational convention, and fractions at denominator 1 obey the same convergent bounds. Digits below 3 cost O(L) altogether. This argument avoids an O(M L) loss on either side.

For k,l≥T, treat both orientations of the smaller coordinate, writing k for that coordinate. For k≥√p p^(−ε) both coordinates are central, so use (H4) with dyadic lower edges starting at √p p^(−ε) up to √p. Otherwise on K≤k<2K, T≤K≤√p p^(−ε), each reduced rational n/k relevant to a digit c≥H≥3 gives an interval of length at most p/(HK²) in integer units. Cover it by cells of a fixed grid of length ⌈p^ε⌉ (merge the last short cell); the resulting length is O(p/(HK²)) since p^ε=o(p/(HK²)). The possible rationals for a cylinder C lie within 1/K² of C, so by spacing there are at most O(1+|C|K²) of them. Summing over cylinders bounds the normalized total cover length by

    O( |E| (1+(M+1)²(T/K)²) / H ).

Apply unmarked (1) to the grid union and the opposite endpoint, with s=ε/2 and either sign. There is at most one primitive mark per point per box by the determinant bound. Summing geometrically and over the two orientations, the mean number of remaining paid digits ≥H among the selected negatives is therefore

    ≤ C (δ L + M² + 1)/H,                                                  (H5)

with absolute C for all sufficiently large p depending on the fixed parameters. All unmarked power errors are negligible after summing and dividing by |E|². At H=⌊L²⌋ this discards o(1) of the negatives. Summing (H5) to that truncation and using the protected bound proves

    limsup λ(p)/(L log L) ≪ η+δ,

by the elementary even-index digit formula (`ZAREMBA_TRANSFER.md` §2). This proves the claimed order transfer under (H4). No expansion exponent uniform as δ→0 is required. The argument also permits replacing (H4) by that bound for the single normalized bilinear coefficient between these two endpoint indicators. A log-power saving, or exp(−L^θ) with just one θ<1, has not been shown sufficient for little-oh.

## 3. Screens and replay

`FRONTIER.md` §§2–4, §7 item 14; `GLUE` §§1–2,13–17 and `data/z93/xreview/REVIEW_GLUE_R4_OPUS.md`. This is not a use of critical-window preprints or of unmarked mixing with a marker silently inserted. The cycle approach above is an alternative to (46); no joint eight-shift bound follows from (H1). The saving would be at a fixed p (B6), over variable numerator only, with growing CF cut, not a finite menu or product cover (B1,B4). Many long words are consistent with B3. An actual ES exit at p≡1 (8) needs length ≤3 plus decoding (`DEDEKIND_ES.md` Cor. 4.6), or e.g. at some first denominator x a divisor pair of (px)² in the required class −px modulo 4x−p (B2), not a sublogarithmic factor in the cost.

|`data/z58/screens`|logical test|
|---|---|
|F1 odd squares / T1,B5|The negative class on units disappears; the twisted signed count cannot be used.|
|F2 numerator 8 incl. 11,17,131,241 and `r8_zeros_1e10`|No long-word inference for either numerator. The five-slice decoder is specific to 4.|
|F3 `composite_zeros_le8e6`, 4545|Prime field expansion and projective fixed-point count; no composite conclusion.|
|F4 `star_prime_zeros`, `gstar_zeros`, 3361|No predicted hit on any fixed line, no three-letter contraction.|

Replay: mathematical proofs only, no computational inputs.
