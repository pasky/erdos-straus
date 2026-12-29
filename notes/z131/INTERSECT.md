# INTERSECT — an extra sieve on the two-shift determinant

## §0

Result: The signed large-prime estimate of WIDE remains available with a bounded Boolean mask on **another polynomial**, e.g. the block counts of primes dividing the arrival polynomial `b²+4pg₀`.

Label: PROVED relative to Hughes [arXiv:2612.15815v1](https://arxiv.org/abs/2612.15815v1) §§4–9 **proof internals**, as adapted in [CORREL](CORREL.md) `48288297a`, [WIDE](WIDE.md) `643c46606` §§2,7 and below, and their inputs including Dirichlet GRH (external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; both unrefereed). Also elementary finite probabilities, CRT, Mertens, Cauchy, Schur. No effective onset. For review: Hughes PDF and text at `/home/pasky/projects/math/erdos-straus-claude/.pi/side-agents/campaign-z131/h.{pdf,txt}`; hash in WIDE §0. Not a quotation of Hughes's theorems as stated or an invocation of a formalization.

Scope: A weighted off-diagonal estimate, **not** by itself a third strict drop. In particular it does not estimate a sign conditionally on the existence of a large prime divisor of `b²+4pg₀`. Only small-prime masks. The error is absolute in the mask. No ES result.

Review: none.

Triage: NULL for STATUS (pointwise partial-transfer input).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|The distinguished prime twist must stay nonprincipal at p; a unit square does not provide it.|
|F2 numerator eight|The analytic result is not 4-specific; the intended labels `4bs−1` use the square coefficient 4 and its product parity. No prediction at 131,241.|
|F3 composites|Prime p used to retain the large conductor. No prediction at 4545.|
|F4 restricted|Not even an integral solution, much less ★, López or II₁ at 409,2521,3361.|

All sampling, also at near squares, fixes p. We count correlations of partial tests, not hits in the final tied divisor class.

## 1. Statement

Let p be a large prime, `L=log p`, `w=log L`. Use the variables of WIDE §7 with

    x=MN′ ∈ [p^.049,p^.051],   M,N′≥x^{1/(2w²)},   0<|ν|≤L,
    J=⌊exp(w^.8)⌋,   R=⌈exp(w^.86)⌉,   K=⌈w^.3⌉,
    w₁=exp(w^.7),   w_{i+1}=16w_i,    f=exp(w₁),    U=L^300.

Let `𝒜` be products of one prime from each of the K bands `(exp(w_i),exp(2w_i)]`. Use arbitrary 1-bounded α,γ, and `ξ(a)=∏_{r|a} ξ(r)` with arbitrary `|ξ(r)|≤1` on band primes. On `(N′,2N′]` take β supported on primes in an interval and one class modulo `d≤L^10`, equal there to `(−pg/k) k^{−σ+iτ}`, where `g≤L^10` is a positive integer, `0≤σ≤1, |τ|≤x⁵`. As in WIDE the sum is over `M<m≤2M, N′<k≤2N′`.

Let 𝓛 be **any** primes in

    [L^{10⁹}, exp(L/exp(w^.98))] outside the K bands.

For each `r∈𝓛` mark at most three distinct residues C modulo r with `C(C+ν)≠0 mod r`. Write `F(t)` for **any Boolean function** of the list of marks met by t (prime and class, not just counts). Then

    ∑_{a∈𝒜,h≥1} ξ(a) γ(h) ∑_{mk+ν=ah} α_m β_k F(mk) ≪ x L^{−200}.     (1)

For example take `u,s≤L` different positive integers, `ν=u−s`, `mk=u(4bs−1)` so `mk+ν=s(4bu−1)`. To test the prime lists in 𝓛 dividing b and `b²+4pg₀` for one fixed `1≤g₀≤L^10`, use the at most three residues `C=4su b−u` from those equations. Exclude factors of `1+64pg₀s²` and `1+64pg₀u²`; if using all these multipliers one may exclude the union in advance. This variant does not need the marked primes below the band primes. An individual progression of b of large modulus would not be covered: the number of marks allowed at a prime and the absolute error matter.

## 2. Reduction to a raw operator with a centered edge factor

Here and below references like (8.3), Lemma 31 and §5 without a note name are to Hughes. In particular **b in the rest of the proof denotes a second band product**, not an arrival. We use `a,b` as in his Cauchy square, and write `m,k,m′,k′` for the two pairs. All estimates on the real root are uniform.

First the **unweighted** Cauchy square `Q_Y` of p. 30 on every dyad `Y` of a (with the normalizing `∏V_i^{-2}`) is `≪xY U^{−210}`. This uses WIDE §§2,7 at the moment parameters above. We record the uniformity checks to avoid assuming variable-exponent uniformity of a fixed-parameter theorem:

* `log Y≫exp(w^.7)`, `log Y≤exp(w^.75)`, `log d₀≪J exp(w^.75)` on auxiliary product dyads. The ordered-list factors in WIDE §2.1 still cost `exp(O(K))=U^{o(1)}`. With `T=U^1000` the clean bound is `U^{−1000+o(1)}` as there, and `K log(J+1)∼w^{1.1}≫log U+log R`, `K log(KR)=o(log f)` give the dirty bounds there. In particular the **raw** dirty sectors of Hughes (5.2) compressed at `KR` have absolute Schur norm bounds smaller than any fixed inverse power of L in the line-basis lift (5.5)–(5.6), by Lemma 27 with the `2^K` factors detailed in WIDE. The raw clean sector has absolute Schur bound `O(1)` by (7.2),(4.2). These absolute bounds need no comparison term.
* `k>exp((log x)^.95)` automatically. For the arithmetic trace, `K(J+1+2R)exp(w^.75)` and the log absolute path-mass bound of WIDE §2.2 are `o((log x)/w²)`, as are the logs of the boundary counts and derivative bounds there. In particular `K log(J+1)=o(log f)` leaves the `w_{i_*}/6` cutoff unchanged. Use WIDE §7's cube side `x^{−1/(2000w²)}`. The saving `x^{−1/(3000w²)}` is still negligible against `U^{−1900R}`. Also `log(d₀Y)+K(J+1)w=o(R)` as needed in (8.11).
* For WIDE (7), with `j=⌊log(x²)/log(4Y)⌋`, the losses in the logarithm are `O(log Y+j(log U+K w))=o((log x)/w²)`; the large-prime saving there is unchanged as χ twisted by `−g` and the small-modulus characters is still ramified at p. The remaining major-arc argument costs fixed powers of U as in WIDE, with arbitrary U-power savings. This proves the claimed unweighted bound using the estimates **before** the last Cauchy step of WIDE. We may also assume ξ unimodular in the coprime part by the randomization on p. 31; shared-prime terms are negligible by p. 30 for any bounded mask.

Let μ be the mean of F on independent uniform residues at the primes of 𝓛. Take Cauchy in h exactly as for `Q_Y` and subtract `μ² Q_Y` from the masked square. Thus on the **raw** equation only we have the extra factor

    H=F(mk) F(m′k′)−μ².                                               (2)

It is enough to bound this difference by `≪ xY L^{-1000}`: Cauchy costs `x/Y` on squaring, dyads cost `O(L)`, and `∏V_i^{±1}=L^{o(1)}`. No weighted major arcs will be needed.

Use the arithmetic operator on pp. 31–35 with raw kernel times (2). For joined states at positions `P=(Dbm,k′), Q=(Dam′,k)` the two arguments of F modulo a marked prime are

    t=P₁Q₂/(Db),        t′=Q₁P₂/(Da),       b(t+ν)=a(t′+ν).           (3)

The quotients use field inverses, possible since the marked primes are outside the bands. Formula (3) defines the extra kernel at every raw edge, whether or not its endpoints carry nonzero coefficients. The endpoints (8.3) themselves do not change. Bad states cost less than every fixed log power, using (8.7) absolutely on raw entries since `|H|≤1`.

The model at a real root now has **extra independent variables** `g_r` uniform in `SL₂(𝔽_r)`, one at each marked prime r, independent also of all band lines. For model edge `z,z′` in (8.2) evaluate (3) using `P=g_r E z, Q=g_r E z′`, `E=diag(1,−ν)`. Use only the reduced position set of Lemma 31 as on p. 33. Define the model operator by multiplying the good raw kernel by H, acting by multiplication on these new variables. We will prove

1. the model moment, summed over individual starting lists as in (8.8), is `≪L^{−8000R}`;
2. (8.6) transfers with additional normalized error `≪L^{−8000R}`.

These imply (1): in (8.10) take `L^{-7000R}` in place of `L^{-2RE*}`, then (8.11) gives `≪d₀Y x L^{-3400}` including the `O(L)` overlap loss. The passage through (8.12) to the raw sum loses only `O(L)` dyads and a negligible error: the auxiliary harmonic list avoids repeats and the primes of a,b except for `O(K(J+1)²/f)`, and the absolute raw sum is `≪xY L^{O(1)}` by p. 30. Primitivity is unchanged as `0<|ν(a−b)|≪LY`. Thus the desired difference estimate follows.

## 3. Local estimates

For fixed edge, say r **hits** if t or t′ meets any mark there. The probability is `≤12/r`. Here is the local count (corrected after REGISTER's observation at `23d29bcd8`). If `Dν(a−b)≠0 mod r`, the pair `(P,Q)` is uniform among the `r(r²−1)` matrices of this determinant. For a mark `t=C≠0` there are `r−1` choices of `P₁`, each fixing `Q₂=Db C/P₁`, and

    P₂Q₁=D[b(C+ν)−aν].

Thus there are `(r−1)²` matrices if the right side is nonzero, but `(r−1)(2r−1)` if it vanishes, i.e. `t′=0`. In the first case the probability is `1/r+O(1/r²)`; in the second it is only bounded by `2/r`. If `r|a−b`, Q is a fixed nonzero multiple of the uniform nonzero vector P, giving probability `(r−1)/(r²−1)=1/(r+1)` for each nonzero mark. Interchanging P,Q and a,b gives the corresponding counts for t′. The union bound over the six possible marks gives the asserted `12/r`, including on exceptional edges.

For the clean old-band sector (both S and I empty in (5.2)), use the positive Schur weights of (7.1). Fix the input `z′,G′` and an omission a (thus D) in the forward sum (7.2). The possible b lie in `[Y,4Y]` with individual weight `≪2^K/Y` from `m(b)`, and there are at most 16 positions per b by (4.2). The omission sum is an average. We need two estimates, also valid backwards by interchanging endpoints.

**Mean.** The clean positive Schur row or column sum with extra factor `|𝔼 H|` is

    ≪ 2^K ∑_{r∈𝓛} (1/r²+1/(Yr)) ≪ L^{-10⁸}.                         (4)

Indeed compare the two lists to independent uniform digits. Call a class exceptional if `b(C+ν)=a(C′+ν)` modulo r, where each of C and C′ is either a mark **or zero**, and at least one is a mark. This includes both a simultaneous hit and either exceptional one-point case above. There are at most 15 classes of b for fixed a, or of a for fixed b, since neither shifted value can vanish. Outside them each one-point mark probability differs from `1/r` by `O(1/r²)` and simultaneous hits are impossible, versus total probability `≤9/r²` in the independent model. Thus the local mark-pair total variation error is `O(1/r²)` there; on exceptional classes it is `O(1/r)` by the hit bound. The exceptional classes have total Schur weight `≪2^K(1/r+1/Y)` by counting b in the interval, also in reverse. Summing and using the product-law total variation bound proves (4). Zero is not itself a mark in the observation, so (5) and the later `12/r` hit estimates are unchanged.

**Fixed fields.** If `g_r` is fixed for all r in a nonempty set J₁ of marked primes, the same positive Schur row or column sum restricted to hits at every r in J₁ is

    ≪ 2^K 6^{|J₁|} (1/∏_{r∈J₁}r + Y^{−.1}).                        (5)

Indeed write `z=h z′+D(a−b)w_{z′}` as in Hughes p. 28 (`det(z′,w_{z′})=1`). At fixed r put `Q=g_r E z′`, `W=g_r E w_{z′}`. Each test in (3) becomes a nontrivial affine linear congruence in `(h,a−b)`. For t, `Q₂=0` is impossible on a hit; if `Q₁≠0` the coefficient of h is nonzero. If `Q₁=0` the constant term from `Db C` at `a−b=0` is nonzero, so there is either no solution or a genuine restriction. For t′, `Q₁=0` is impossible, and when `Q₂=0` the coefficient of `a−b` is nonzero by invertibility. The reversed argument is identical. By the reduction (6.1) at the good position `z′`, the pairs `(h,a−b)` lie after a unimodular change in a box of sides `A′,B′` with product `≍Y`, each in `[Y^.1,Y^.9]` up to constants. Each nontrivial congruence remains nontrivial. Group primes whose second-coordinate coefficient vanishes into modulus d, the others into e. The count is `≪(1+A′/d)(1+B′/e)`, by first fixing the first coordinate. Summing the at most six choices at each r proves (5).

## 4. The extra registers in the model

Use the old register isometry of Lemma 25, tensored with identity on the new independent variables. Call the resulting operator with mask H, on the good raw edges, A. Compress the old sectors at `KR` as in (5.3); this never affects a word of length at most R from the vacuum. On each dirty old sector term one can just bound the new multiplication operator at a given edge by 1. Indeed (5.5) becomes a matrix of blocks on the new space with operator norms bounded by the absolute raw entries, so the same Schur bound works. The sum of `4^K` dirty bounds is negligible to any fixed log power. The whole old-compressed operator has norm `O(1)` by the raw clean bound too. This last assertion holds also for the absolute raw kernel **without** H (before old register isometry, in line variables).

In the new space `⊗_{r∈𝓛} L²(SL₂(𝔽_r))` use normalized uniform measures. Decompose each factor into the constants P and their orthogonal complement Q. Call the set of factors in Q the active set; degree is its cardinality. Write Π for the projection through degree

    B=⌈10⁸ R w⌉.

We show that on the clean old sector the operator sandwiched by Π has norm `≪L^{−10000}`. Work separately at each fixed old excited set, where the old matrix is scalar tensored with an identity, with old lists restricted to avoid that set (§6 of Hughes). We use only positive old Schur row and column estimates, no Fourier diagonalization on the new variables.

### 4.1. Polynomials in hits

At each prime the local observation is the pair of mark outcomes (blank allowed); call the pair of blanks the zero outcome. For any bounded function with absolute value ≤1 of the observations, subset inversion gives an expansion by sets J₁ of primes. The summand depends only on observations at J₁, vanishes unless each prime there hits, and has absolute value `≤2^{|J₁|}`: alternate over erasing subsets to zero. At Ht successful primes, truncation through order `<T₁=⌈10⁶ w⌉` is exact for `Ht<T₁`, otherwise the absolute error is at most

    (1+3^{T₁}) binom(Ht,T₁).                                       (6)

Indeed `binom(Ht,j)≤binom(Ht,T₁)binom(T₁,j)` for `j≤T₁≤Ht`.

We detail the matrix estimates for these truncated sums. Besides the original clean old edges, the estimates hold with **both ends placed at the input state**, weighting each loop by the positive forward Schur summand of that edge, or with both at the output using the backward one. In either loop case one sums over the omitted neighbor. The forward and backward Schur bounds for such a loop sum both use the same fixed-end neighbor count (5).

Use the frame in Hughes (5.5)–(5.6) also on the new Q factors: at r these are `Q|g_r⟩` where `|g_r⟩` is the normalized point vector. Give each active r the additional Schur weight `|SL₂(𝔽_r)|^{-1/2}`. This is a Parseval frame on Q, so compression of the matrix lifted to these labels cannot increase norm. For a summand on J₁, coordinates not in J₁ are unchanged (identity in the frame lift, including on common active coordinates). On J₁, evaluate the multiplication function at the point labels of the active coordinates at **either** end, requiring agreement when both active; average on the coordinates constant at both ends. The factor at each change between active and constant is `|SL₂(𝔽_r)|^{-1/2}`. These entries follow by taking matrix elements before applying Q at each active side, precisely as in the line-basis lift; the Q's are restored by the frame maps. This description uses a simultaneous average for the whole summand and does not assume factorization of its values.

For the forward Schur sum let I be the intersection of J₁ with the active set of the fixed input. At a prime of I the input point is fixed and one must have a hit there; the output may retain it or release it, with net weight 1 either way. At the other primes of J₁ we pay at most `12/r` whether the output is constant (average) or active (sum over its points with net weight the uniform probability). Thus including the subset coefficient and both output choices costs at most

    4^{|I|} ∏_{r∈J₁∖I} (48/r)

besides requiring the hits on I. The same bound holds backwards, with I referring to the fixed output. For all terms with `I≠∅` the total in that direction is

    ≪ L^96 2^K ∑_{i=1}^{T₁} binom(B,i) 24^i (L^{−10⁹ i}+Y^{−.1})
    ≪ L^{−10⁸}.                                                      (7)

Here use (5), `∑_{r∈𝓛}1/r≤2w`, `log B=o(w)`, and `T₁ log B=o(log Y)`. When `I=∅` the absolute sum is `O(L^96)`, or `≪(96w)^{T₁}/T₁!` for just order `T₁`, by the clean raw row bound. These estimates apply to the summands of `binom(Ht,T₁)` as well, even after multiplying that order by `1+3^{T₁}` (in this last case multiply the stated bounds by this factor).

Separate terms meeting an active input, and of the rest terms meeting an active output. In each part one Schur direction has (7) and the other costs at most `O(L^96)`. Their geometric mean is negligible even after the last factor in (6). In the remaining part **neither end** has active coordinates on J₁, so we obtain exactly the mean of that summand on the edge, with the same active set at both ends, provided it avoids J₁. Including also J₁ meeting this common active set in the mean costs negligibly: for any such set the extra sum is bounded by `O(L^96 B L^{−10⁹})` using `12/r` for every required hit, and the same optional multiplier for order `T₁`.

It follows in particular that the positive **loop operator** with coefficient (6), compressed at Π, has norm `≪L^{−20000}` in either direction: for the mean use `(1+3^{T₁})(96w)^{T₁}/T₁!`. Thus truncating H on the clean edges costs `≪L^{−20000}` in the compressed pairing, by Cauchy with (6) on each side and the two reciprocal Schur weight ratios. Explicitly, on a scalar edge of magnitude c from t to s with error majorant Z in (6), the two squared terms use `c Z g(s)/g(t)` on the input and `c Z g(t)/g(s)` on the output, with g the old positive weights; integrate on the extra variables and sum. For the truncated operator the preceding estimates leave just the mean of the truncated H, up to negligible error. Its difference from `𝔼 H` is uniformly `≪L^{−20000}` by (6) and independence across primes. Now (4) proves the claimed bound on `Π A Π` including the dirty old terms.

### 4.2. Why degree B suffices

Let the start be the individual list vector of (8.8) with constants on the extra space. The old band-line representation **before** Lemma 25 is convenient. Along any fixed path of length `j≤2R` the product of H factors has absolute value at most 1. For a marked prime the observation is now the vector of all its outcomes along this path; the probability of a nonzero observation is `≤12j/r`. Different primes are independent, with no assertion of independence between edges. Write N for the number of primes with nonzero observations. Subset inversion on the **union** through order `<B` has absolute error at most `(1+3^B)binom(N,B)` as in (6), with squared mean at most

    4 9^B 2^{-B} 𝔼 8^N ≤ 4 (9/2)^B exp(336 R w)

if one only uses a factor 2 for the tail. Instead use the sharper factor `1000^{-B}`: since `binom(N,B)≤2^N 1_{N≥B}`, the squared mean is at most

    4 (9/1000)^B 𝔼 4000^N ≤ 4 (9/1000)^B exp(4000·48 R w)
       ≤ L^{−10⁷ R}.                                                 (8)

The polynomial has degree `<B` in the extra sectors. In particular projecting any such path product above B has `L²` norm `≤L^{−5·10⁶ R}`.

For each word of length `≤R` applied to the start, the norm of the component above B is thus at most `L^{−5·10⁶ R}` times the norm of the corresponding word with **absolute raw** kernels and no H, applied to the positive start. Indeed at each endpoint and fixed old lines apply the triangle inequality over paths in the extra `L²` space, then take the remaining norm. The absolute word costs `O(1)^R` times the starting norm by the old compression bound. Consequently we may insert Π after each step with total error in vector norm `≪L^{−10⁶ R}` times starting norm, by telescoping using `‖A‖=O(1)` on the old compression. The projected word has norm at most `(O(L^{−10000}))^R` times that norm. Squaring, then summing the starting norms squared as on p. 35 (sum at most one), proves claim 1 of §2.

## 5. Arithmetic transfer of the marked trace

Use (8.8)–(8.9) on closed paths with the same position, goodness and list-coherence tests. Transfer the union polynomial of §4.2 **and** the positive error majorant `(1+3^B)binom(N,B)`. For each set of at most B extra primes this is a function of the additional `SL₂` residues of the root matrix of p. 31. By (8.2) the arithmetic positions are exactly `gEz` at that root. Modulo these primes the function is consequently exactly the one in our model, whether or not intermediate positions have nonzero endpoint coefficients. At band primes only the original line conditions are needed, disjoint from all extra primes. By CRT the model gives precisely the product of the uniform extra matrix laws and the old line laws. No estimate for a shift of the root box or for isolated short intervals of these residues is required.

More explicitly, expand into individual classes at the extra primes, including for the error majorant. The log of the joint modulus, the log of the number of choices including subsets and residue classes, and the log absolute coefficients added by this expansion are

    O(B log(2 max(𝓛∪{2}))) = o((log x)/w²),

since `log B=w^.86+O(log w)`. These are additional to the old costs checked in §2. Thus the same Lemma 35 and cube count still give total normalized error `≪x^{−1/(3000w²)}`. The bounds for intervals and boundary cubes are used with the same goodness tests as before: the new factors impose only residue conditions. In the model the positive majorant has mean `≤L^{−5·10⁶ R}` at each path by (8). Its total cost including absolute weights is `≤O(1)^{2R}L^{−5·10⁶ R}` since the sum with absolute raw edge weights is the corresponding unmasked absolute model trace, bounded by the old-sector argument of §4. Use this same positive comparison in transferring the majorant from model to arithmetic. This proves claim 2. ∎

**Limit.** The extra observation is evaluated on actual integers only through the specified residues. In particular (1) does not give arbitrary dependence of `α_m,β_k,γ_h` on the observed list. The use of a bounded edge function independently of those coefficients is essential to this proof.
