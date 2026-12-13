## §0
Result: A subpower saving exp(−(log p)^(1−o(1))) suffices for the order transfer; all proper subpatterns in a long alternating trace have the independent main term, leaving a positive full-return upper bound. On fully marked returns the chart product has power cancellation against centered tests modulo primes ≍p^20; this does not bound its untwisted mass. Label: PROVED reductions relative to `notes/z93/GLUE.md` §§1,13.3 (First reduction and Implication),14 (W), elementary continued fractions including Legendre's criterion, (§§3–4) Weil–Estermann, and (§5) `GLUE` §1 at the auxiliary prime. The saving itself is unproved.
Scope: Incomplete lane. Only the finished reductions through R1c are included. No new λ bound or ES claim.
Review: §§1–2 cross-model `data/z95/xreview/REVIEW_HOROCYCLE_OPUS.md` at ee0f71d09 (W1–W4 and central C1 incorporated); §§3–4 cross-model `data/z95/xreview/REVIEW_HOROCYCLE_R1B_OPUS.md` at c1d8e6686 (R1–R4 incorporated); §5 cross-model `data/z95/xreview/REVIEW_HOROCYCLE_R1C_OPUS.md` at 672d6ad48 (accepted as scoped).
Triage: NULL
STATUS delta: none

# Conditional mixing at the middle of a rational continued fraction

## 1. Cutting the cycle

Write X for the projective line at p, with uniform probability measure. Let U_j be translation by j on this line and V_j its conjugate by inversion (use the projective convention). Fix 0<δ<1/10. Use self-adjoint averages P,Q of the permutation operators of U_j,V_j respectively over 1≤|j|≤N, N=⌊p^δ⌋. Put K=PQ, J=projection to constants. Then ‖K−J‖≤p^(−c), c=c(δ)>0 after shrinking c, by `GLUE` §1 (insert inversion after P, change the signs of the shifts or reflect as needed). No assumption is made on p in its residue classes beyond primality.

For **any** real marker w:X→[−1,1], put A=P diag(w) Q. For every integer m≥1,

    ∑ s_i(A)^(2m) = tr (AA*)^m ≤ 1+p^(1−2mc).                            (H1)

Here the s_i are singular values. Indeed |A|≤K entry by entry, so the trace is at most tr(KK*)^m; the constant vector is a reducing unit singular direction of K, the rest cost at most p^(−c). In particular for m=⌈1/c⌉ the entire obstruction to any p^(−b) bound on the matrix coefficient is carried by ≤2p^(2mb) pairs of unit directions, for arbitrarily small fixed b>0. These directions can be chosen independently of **both** digital sets. Each such pair u,v (left and right) of singular value s obeys, in the uniform-probability normalization,

    max(‖u‖∞,‖v‖∞) ≤ 2s^(−2m).                                         (H2)

Indeed (AA*)^m u=s^(2m)u, and (KK*)^m|u| is pointwise at most E|u|+√(p+1)p^(−2mc); use K* for v. Thus directions with s≥p^(−b), b<1/(4m), if any, are spread out to within 2s^(−2m) in ℓ∞. None such are known here. For smaller s this statement can be vacuous.

There is a specific sufficient criterion for beating the logarithmic order here. Use W=W_{K₀,H} of `GLUE` §14 with p^(1/2−ε)≤K₀≤p^(1/2+ε), 2≤H≤(log p)², extended by zero to ∞, and w=W−E_X W. It is enough to get, for each arbitrarily small fixed δ, some fixed 0<ε<δ/100, positive integer m and a,b>0, uniformly in K₀,H,

    tr (AA*)^m ≪_δ p^(−a),        0<b<a/(2m).                            (H3)

Indeed E_X W≤2/H by counting pairs. Then ‖A‖≪p^(−b). Taking f=1_E, g=1_G∘inv with deep cylinder sets as in `GLUE` §13.3, both of density ≥p^(−d) with d sufficiently small relative to b,δ,ε and the other mixing exponents, P and Q can be inserted at cost O_M(p^(−δ)) in normalized first moment by counting boundaries. The constant term costs ≪|E||G|/H by `GLUE` (1) unsigned. This proves central (29), with absolute main constant. The off-centre reduction and the signed denominator count in §13.3 then give λ(p)=o(log p log₂ p), taking p→∞ first and δ→0 afterwards. Unlike (46), this sufficient condition is for arbitrary vectors and uses no independent real lattice. It is not asserted here.

More concretely (H3) is a signed sum of **closed** alternating shear paths. By cyclicity the step matrices between successive marks in the trace are Q²,P²,Q²,P²,…; every intermediate vertex contributes w. For comparison, if one contiguous gap of 2m steps has all marks omitted in a longer cyclic product, the whole gap can be replaced by J at error O((p+1)p^(−(2m−1)c)): for example (Q²P²)^m−J is a product on the orthocomplement containing 2m−1 transitions QP or PQ between unit contractions. Other factors have norm ≤1. In particular with just one retained mark and a long unmarked return, there is power cancellation since tr(diag(w)J)=0. This does **not** justify the same operation on a fully marked cycle: the intervening diagonal matrices prevent factoring out even one adjacent PQ. Nor does (H1) imply (H3): it leaves a unit budget and no decay of the top mode. Next question: can a large flat mode be amplified into more independent modes than this budget allows?

**Short-cycle self-attack.** In fact (H3) is impossible for fixed m with 2mδ≤1. For the box above, E_X W ≍ 1/H with 1−E_X W bounded away from zero: count coprime pairs (k,l) by Möbius inversion in the rectangle, giving p/(ζ(2)H)+O((K₀+p/(K₀H))log p) pairs; they determine distinct points by the determinant bound. In the sum for A each of (2N)² permutation matrices has an intervening diagonal weight w. The products U_j V_k are distinct projectively (one diagonal entry equals 1, and the off-diagonal entries recover both shifts), and any two can agree on at most two inputs. The diagonal terms of the squared Hilbert-Schmidt norm thus give (p+1)Var_X W/(2N)² with all off-diagonal terms together O(1). By the power-mean inequality,

    tr (AA*)^m ≥ (p+1) (c₀/(N² H))^m

with absolute c₀>0 for large p. This uses no positivity of an individual signed loop. Taking H=3 already gives the obstruction. The question concerns returns *after* this threshold.

**A localized obstruction (review C1, central range).** Let Σ={−k⁻¹ mod p: K₀≤k<2K₀}. It is a segment for V, all marked via l=1. In counting norm Q1_Σ differs from 1_Σ by O(√N) in ℓ². Therefore ‖A1_Σ‖≥(1−E_X W)‖P1_Σ‖−O(√N), and the diagonal terms alone in ‖P1_Σ‖² give ≥|Σ|/(2N). As N²=o(K₀), this gives ‖A‖≥(1−o(1))(1−E_X W)/√(2N). Likewise ‖K−J‖≥(1−o(1))/√(2N), since the ratio for J is √(|Σ|/(p+1)). This restricts b in (H3) to <δ/2; it does **not** preclude (H4). See §4.1 on removing such modes.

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

## 3. Arithmetic of a marked shear

**R1b.** Take 0<δ<1/100, 0<ε<δ/100, N as in §1. We prove that **every long trace monomial missing even one mark** gives the independent main term to power accuracy, not just paths with a long gap. Consequently it is enough to count **positive**, fully marked returns with an upper bound and the right leading constant. The following pair calculation, using only Weil–Estermann among complete sum bounds, will be used in the trace argument. It concerns a pair of *central marks*, not the pair of endpoint labels in `GLUE` (43).

Take p^(.5−ε)≤K₀≤p^(.5+ε), 2≤H≤L²; the same bounds hold for any rectangular subbox as in §4.1. Let β=E_X W for the box tested. Uniformly for p^(δ/2)≤|j|≤2N and S=U,V,

    E_X W(x) W(S_j x) = β² + O(p^(−δ/25)).                                 (H6)

In particular ‖P(W−β)‖₂+‖Q(W−β)‖₂ ≪ p^(−δ/50), by expanding the squares and treating the O(p^(δ/2)/N) fraction of short differences trivially. This rules out a large mode with one **constant** side at any central box, without restricting x to a digital cylinder. It does not rule out an exceptional pair in (H2).

**Proof.** Write I×J₀ for the box in positive unscaled integer coordinates. For the upper shear interchange the coordinates and use the inverse parameter, so in both cases a first vector (k,l) defines the point x by xk+l=0 mod p, and at the translated point the test is for a vector (k′,l′−jk′) in I×J₀ with xk′+l′=0 mod p. If needed replace j by −j. Both side lengths and both upper bounds are ≤2p^(.5+ε); the area is p/H. Delete the part k<p^(.5−δ/10) in either test: in the normalized pair count and the single mean this changes O(p^(−δ/10+ε)) by invariance and the count of integer points there. Use I henceforth for this shortened interval, A₀=|I||J₀|. In particular k is bounded away from zero relative to all the powers below. The indicators remain zero or one.

For each first primitive pair, (k,l) and (kθ,lθ+p/k) are a basis of the integral lattice at x, where

    θ = (−p l⁻¹ mod k)/k ∈ [0,1).

The second vector of this basis is integral of determinant p with the first; since k is a unit mod p, both lie in the claimed lattice. A putative marked second point has the form

    k′=t k,    l′−jk′=t(l−jk)+n p/k,    t=a+nθ,    (a,n)=1.                 (H7)

Primitivity in the lattice is equivalent here to integer primitivity: k′<p, and any common divisor is prime to p and divides the two basis coefficients, by the adjugate formula. The shear preserves primitivity. Conversely (H7) in the box gives a mark. We have |n|≪p^(δ+2ε) by the determinant, |a|≤|n|+O(p^(δ/10+ε)). The n=0 case is impossible since it would require a=1 and |jk|>2 sup J₀. This parametrization thus counts exactly once, with bounded ranges independent of the particular first point.

For fixed k,a,n≠0 (meaning n≠0, with a allowed to vanish), replace the sum over l∈J₀, (l,k)=1 of the test in (H7) by

    (φ(k)/k) ∫_{J₀} ∫₀¹ 1_{tk∈I, t(l−jk)+np/k∈J₀} dθ dl.                (H8)

Here φ is Euler's totient. We include the discrepancy details because both the box and j can grow with p. In any subrectangle in (l,θ) the discrepancy from (H8) is ≪p^(.26) for large p. Split l into O(1+|J₀|/k) periods or parts thereof, and on each complete both interval sums mod k. The zero frequencies have the stated area term up to O(1) rounding per period. At nonzero pairs the Weil–Estermann bound is τ(k)√(k gcd(h,h′,k)), since (p,k)=1, and the normalized interval coefficients cost O((1+|h|)⁻¹) on centered frequencies. Summing by common divisors costs k^o(1) after extracting √k (for d|k, multiples of d in at least one nonzero coordinate cost O((log k)²/d)). Thus the bound follows from k≤2p^(.5+ε), |J₀|/k≪p^(δ/10+ε). For (H7) the permitted θ interval at fixed l is cut out by constant bounds and two monotone functions of l of the form (C/(l−jk)−a)/n. No pole occurs. After clipping to [0,1] the boundary functions have bounded total variation. Partition J₀ into ⌈p^.08⌉ equal intervals and use inner and outer rectangles on each. The total area difference is O(|J₀|p^(−.08)) by the variation bound, and the sum of rectangle discrepancies is O(p^.34). This is O(p^.43) error per k,a,n. Summing over O(p^(.5+ε)) choices of k and O(p^(2δ+4ε)) choices of a,n, then dividing by p+1, costs O(p^(−.04)).

In (H8) we can restore the full sum over a and nonzero n (the size bounds still apply). On integrating θ and summing a coprime to n, the t-density is φ(|n|)/|n|, since a half-open interval of length |n| contains exactly that many coprime integers. For fixed k,l put

    F(y)=∫_{I/k} 1_{t(l−jk)+y p/k∈J₀} dt.

This is the length of overlap of two intervals sliding linearly, so has variation ≤2|J₀|/|l−jk|≪p^(−δ/2+δ/10+ε). Its support lies in |y|≪p^(δ+2ε). Since ∑_{n≤z}φ(n)/n=z/ζ(2)+O(log(2+z)) for positive n by Möbius inversion, partial summation on both half-lines gives

    ∑_{n≠0} φ(|n|)/|n| F(n) = (1/ζ(2)) ∫ F(y)dy + O(p^(−δ/3))
                             = A₀/(p ζ(2)) + O(p^(−δ/3)).

Finally ∑_{k∈I} (φ(k)/k)|J₀|/(p+1)=A₀/(p ζ(2))+O(p^(−.48)), the same as the shortened mean up to that error by counting primitive vectors. Combining these estimates and restoring the deleted strip proves (H6). In particular the anisotropy has been absorbed **before** sending δ to zero. ∎

## 4. All proper subpatterns cancel

Let T=P diag(W) Q, and let T* denote its adjoint. The exponents b in (H9)–(H10) and a in (H11) are local to this argument, not the b of (H3) or the integer a of (H7),(H13). Take m₀(δ)=⌈1/c⌉+1, above 1/(2δ) by C1. For an integer m≥m₀(δ) consider the alternating product of length 2m of T,T*, starting with T. Omit any marks by replacing the corresponding factors by K,K* respectively. For every pattern with r retained marks, **0≤r<2m**, the trace of the product is

    β^r + O(m p^(−b)),          b=b(δ)>0.                                    (H9)

The implied constant is independent of m. Indeed rotate the trace to start with an omitted mark. Replace K or K* there by J at error O(p^(−c)): the remaining product has bounded trace norm. To see the latter, split the remaining alternating string into two blocks of length ≥⌈1/c⌉. Each block has Hilbert–Schmidt norm ≤2 by entrywise domination by the analogous unmarked block, whose singular values off constants are ≤p^(−c times block length); now apply Schatten Cauchy. The trace with J inserted is the **open** coefficient between unit constants. At either orientation a marked factor sends 1 to β·1+O_{L²}(p^(−δ/50)) by (H6), and an omitted one fixes 1. All factors are contractions. Telescoping proves (H9) with b=min(c,δ/50).

Since A=T−βK, expanding the 2m centered factors now gives, for fixed m≥m₀ or m=L^o(1) above that threshold,

    tr (AA*)^m = tr (TT*)^m − β^(2m) + O(p^(−b/2)).                          (H10)

The binomial coefficients cost at most 4^m and all but the full subset contribute in total −β^(2m) in the main terms. Thus the needed positive estimate is just

    tr (TT*)^m ≤ β^(2m) + O(p^(−a))                                        (H11)

for some a=a(δ)>0 and one such m, uniformly in the central boxes at some ε per δ. This suffices by §1 for fixed m, giving (H3), or by §2 for m=L^o(1), giving (H4). Conversely a power estimate for the centered trace at such m implies (H11), and the reverse inequality with an O(p^(−b/2)) error is unconditional by positivity of the left side in (H10). There is no sign cancellation still being *assumed* among proper subsets in (H11).

For clarity, (H11) is a weighted count of explicit integral loops. Take 2m cyclically indexed primitive pairs (k_i,l_i) in the original rectangle. For each successive edge choose j_i with probability mass (1_{1≤|j|≤N}/(2N)) convolved with itself at j_i, independently. Impose

    p | k_i l_{i+1} − l_i k_{i+1} + j_i k_i k_{i+1}

on translation edges, interchanging k and l on the alternate edges (inverse translations). Sum the resulting probabilities over the pairs, **without** dividing by p+1. This is exactly tr (TT*)^m by cyclicity and the unique primitive mark, with the sign convention immaterial because the shift law is symmetric. Each displayed quotient by p is O(p^(δ+2ε)). This explains the local determinant parameters n in §3. They are not independent around the loop: in (H8) the initial phase θ is averaged, but after a marked step the next phase is tied to the previous one. (H9) releases this tie with just one omitted mark. Applying (H6) independently with *no* omission would be invalid.

**A smaller modulus on the next step.** For n≠0 in (H7) let l₂=t(l−jk)+np/k be the new marked height, k₂=tk. In the *interchanged* coordinates (l₂,k₂) the exact new phase is

    θ₂ ≡ −a⁻¹/n + 1/(nt) − p/(k₂l₂)       mod 1,                          (H13)

where a⁻¹ denotes any integer inverse modulo |n|, taking 0 for |n|=1. Indeed complete the coefficients (a,n) by a column (a′,n′) with an′−a′n=1. After shearing, this complementary vector has first-coordinate ratio (a′+n′θ)/t=n′/n−1/(nt), and second-coordinate ratio larger by p/(k₂l₂). Swapping the two coordinates reverses the determinant, so negate this complement. The first fraction in (H13) is therefore at a modulus of size at most O(p^(δ+2ε)), not √p. This is a place to try incomplete inverse sums on the transition coefficients, but t itself depends on the incoming phase; no cancellation around the closed loop follows formally.

### 4.1. Removing localized obstructions in operator norm

In fact if a bounded marker |d|≤1 is supported on a set of density α, then for some c′=c′(δ)>0

    ‖P diag(d) Q‖ ≤ √α + O(p^(−c′)).                                      (H12)

Indeed if the singular value in question exceeds p^(−b) then by (H2) both unit singular vectors u,v have sup norm ≤2p^(2mb) with m=⌈1/c⌉. By Cauchy and Jensen the square of the matrix element is at most

    α E[(P|u|²)(Q|v|²)] ≤ α(1+4p^(−c+4mb)),

by the `GLUE` §1 operator bound ‖PQ−J‖≤p^(−c). Choose b=c/(8m); the other singular values already save a power. Recentering costs at most α more. In particular one may ask for the savings only with K₀≤√p (use the smaller-coordinate orientation of §2) and with **both coordinates ≥p^(.5−ε)**. Removing the strip l<p^(.5−ε) there costs O(p^(−ε/2)+p^(−c′)) in operator norm by (H12). Thus the C1 test and indeed arbitrary exceptional sets of power-small density cannot be the obstacle to (H4), allowing harmless slack in η. It also suffices to test (H11) with these cutoffs: (H6)–(H10) still hold for the shortened interval (the proof works for interval subboxes, with β its own mean). The same-vector persistence length along V is now O(p^(2ε)), much shorter than N.

## 5. R1c: the closed product in the small-modulus coordinates

Here there is power cancellation on **fully marked** loops for a class of oscillations, including arbitrary mean-zero functions of the product of the chart changes modulo an auxiliary prime. But there is also a rigidity issue in using (H13) one inverse at a time. This calculation does **not** give (H11).

Use the cutoff in §4.1. At each step orient the current pair (k,l) so the outgoing shift is a translation. Use the integral basis

    B_i = [[k,kθ],[l,lθ+p/k]],    det B_i=p,

with 0≤θ<1 from §3. It depends only on the point and the orientation, has entries O(p^(.5+ε)), and its first column is uniquely determined by the mark. Shifting then interchanging coordinates gives

    B_{i+1} = L_{j_i} B_i C_i,    L_j = [[−j,1],[1,0]],    det C_i=−1.

Here C_i is integral, with first column (a,n) of (H7), and second column (b,d) where d≡−a⁻¹ mod |n| for n≠0; the choice of lift is exactly (H13). The matrix identity holds even for n=0. In particular with r=2m,

    F=L_{j_r}⋯L_{j_1},     D=C_1⋯C_r,      D=B_1⁻¹ F⁻¹ B_1                 (H14)

on a return. Both products have determinant one. In the fixed rather than alternating orientation, F is just the product of the ordinary lower and upper shears: the two consecutive coordinate interchanges conjugate one lower shear into an upper one.

**A cancellation estimate on the actual returns.** Let q be any auxiliary prime in [p^20,2p^20] (not the nonresidue parameter of the length problem), G=SL₂(F_q). For every sufficiently large fixed m in terms of δ, the sum in (H11) restricted by D≡g mod q is

    tr (TT*)^m / |G| + O(q^(−5)),              g∈G,                        (H15)

uniformly, and the same holds with F. In particular every bounded-by-one centered test of this **full** product gives O(q^(−2)). This holds even with arbitrary bounded-by-one real weights on the marks, adjusting the unconditioned trace accordingly. The bound is absolute, not a division by an unknown return probability.

**Proof.** Lift each elementary shear permutation on X by left multiplication by the corresponding integral shear modulo q on a second coordinate in G. Namely x↦x+j acts on column vectors by the lower shear with entry −j, and the inverse translation by the upper shear with that entry. Average for 1≤|j|≤N as usual to get self-adjoint lifted operators P̃,Q̃. They commute with the right regular action on G. Let R=P̃ diag(W) Q̃ (or use any mark weight bounded by 1). The q-only product of the two averages has norm ≤q^(−c₁) off constants by `GLUE` §1 at q, c₁=c₁(δ)>0: the shifts have length ≥q^(δ/21), and the same coset proof works at that length, with the upper/lower product equivalent to inserting a Weyl element up to endpoint permutations. For integer h≥⌈2/c₁⌉,

    tr (RR*)^h ≤ (p+1)(1+|G|q^(−2hc₁)).

Indeed replace mark factors by 1 in absolute value and forget the X-return: for any q-return there are at most p+1 starting points over it. The q-only return trace is bounded by the singular values just stated. On the subspace orthogonal to functions independent of G, each singular value of R that occurs has multiplicity ≥(q−1)/2 by commutation with right translations and the nontrivial dimension bound of `GLUE` §1. Hence on this subspace ‖R‖≤q^(−1/(3h)) for large p. The same holds for the adjoint, and separately for every other choice of mark.

To count with prescribed F take the product of 2m such lifted factors in the order of the path, cyclically placing the starts at mark vertices (adjacent half-steps combine into the squared shift law). More explicitly the kernel from mark vertex to mark vertex is a product of 2m squared averages separated by 2m diagonal weights. Group every interior diagonal with the two half-steps touching it, leaving the endpoint diagonal and two boundary half-steps. This gives at least 2m−1 factors of the R or R* type between contractions. On the nonconstant G part the norm is thus ≤q^(−(2m−1)/(3h)). Take m so this is ≤q^(−7). Read the matrix entry from (x,1) to (x,g) in counting coordinates. The constant G part gives exactly the ordinary closed kernel at x divided by |G|, and the error is ≤q^(−7). Sum over x. For prescribed D use (H14) to change g at each x to B_1 g⁻¹ B_1⁻¹ mod q; the entry error is uniform and B_1 is invertible there. This proves (H15). ∎

**Why the local inverse sum does not survive this conditioning.** Fix the first r−1 shifts and the single prefix product C_1⋯C_{r−1} mod q. Except on a set of first r−1 shifts of probability O(p^(−28)), this fixes at most one marked starting point. In particular even with the *last shift unspecified*, at most one completion can return, so there is no last complete inverse sum in (H13) in these fibers.

Indeed if two starts work, denote their basis sequences by B_i,B′_i. Then M_i=B_i adj(B′_i) has integer entries O(p^(1+2ε)), and for F₀=L_{j_{r−1}}⋯L_{j_1} one has

    M_r ≡ F₀ M_1 F₀⁻¹   mod q.

If M_1 is scalar mod q it is scalar over ℤ by its height, hence ±p I by determinant and then +p I by the positive first columns. The points coincide. Otherwise for fixed M_1,M_r the probability is O(q^(−2)) for uniform F₀ on its determinant coset: the centralizer of a nonscalar 2 by 2 matrix consists of linear polynomials in it (choose a cyclic vector), with at most 2q elements of determinant one by the monic quadratic in the constant term. The actual law has the same upper bound since the q-only expansion above on the paired steps (a squared upper average followed by a squared lower average contains the same upper-lower transition), followed by one extra shift and interchange, gives pointwise error ≤q^(−5) for sufficiently large m. There are O(p^(8+16ε)) pairs of possible integral matrices by height. The union bound proves the assertion. Even counting all starts the exceptional shifts contribute O(p^(−27)) to the full trace. The final shift taking a prescribed point back is unique since the marked points in both orientations are finite nonzero and 4N<p.

Thus the cancellation in (H15) really is global in the chart labels: freezing their prefix product at this resolution already freezes the remaining inverse. Conversely (H15) alone removes **no** error from the untwisted mass. For example, using a function of both F and D to force a special residue via conjugacy must preserve the exact identity (H14); these two products are not independently uniform. This leaves the trivial representation in (H15), precisely the mass needed for (H11).

## 6. Screens and replay

`FRONTIER.md` §§2–4, §7 item 14; `GLUE` §§1–2,13–17 and `data/z93/xreview/REVIEW_GLUE_R4_OPUS.md`. This is not a use of critical-window preprints or of unmarked mixing with a marker silently inserted. The cycle approach above is an alternative to (46); no joint eight-shift bound follows from (H1). The saving would be at a fixed p (B6), over variable numerator only, with growing CF cut, not a finite menu or product cover (B1,B4). Many long words are consistent with B3. An actual ES exit at p≡1 (8) needs length ≤3 plus decoding (`DEDEKIND_ES.md` Cor. 4.6), or e.g. at some first denominator x a divisor pair of (px)² in the required class −px modulo 4x−p (B2), not a sublogarithmic factor in the cost.

|`data/z58/screens`|logical test|
|---|---|
|F1 odd squares / T1,B5|The negative class on units disappears; the twisted signed count cannot be used.|
|F2 numerator 8 incl. 11,17,131,241 and `r8_zeros_1e10`|No long-word inference for either numerator. The five-slice decoder is specific to 4.|
|F3 `composite_zeros_le8e6`, 4545|Prime field expansion and projective fixed-point count; no composite conclusion.|
|F4 `star_prime_zeros`, `gstar_zeros`, 3361|No predicted hit on any fixed line, no three-letter contraction.|

Replay: mathematical proofs only, no computational inputs.
