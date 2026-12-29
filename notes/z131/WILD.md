# WILD — pool a digit error with a dual variable

## §0

Result: Uniformly for primes `p≡1 (4)` and odd prime quadratic nonresidues q at p, as q grows,

    λ(p) ≤ (36/π² + o(1)) log q log log q.

Label (§§1–4): **PROVED** relative to the gluing, metrical, small-k lattice and sieve inputs below, including ABH, Barkan–Hickerson, Mertens, quadratic reciprocity, the lower linear sieve, rational-function Weil at prime moduli and the divisor bound. No GRH, pointwise Zaremba or result on primes in varying progressions needed.

Extension (§5): **PROVED** coefficient `34.4/π²+o(1)` without GRH if `q≥(log p)^19`, also for arbitrary q relative to Dirichlet GRH (external Lean verification reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed; deduction here not formalized). Uses also [z128 WILD](../z128/WILD.md) §§1–5, including its short-list concentration lemma (Weil–Estermann, rational-function Weil, metrical estimates, Erdős–Turán and cited inputs), screening and explicit formula under GRH in that case.

Scope: Negative continued fraction length only. Repository improvement in the arbitrary-q coefficient from `41.25` ([z93 GLUE §11](../z93/GLUE.md)), also below `39.954` in both ranges of [z128 WILD](../z128/WILD.md), in units of `1/π²`. No improvement to the p-only records of GLUE §9, no change of order, no uniform length bound, external priority or effective onset claimed. In particular no ES or eventual ES conclusion.

Review: none (cross-review owed).

Triage: RECORD (repository q-coefficient only).

STATUS delta: Replace only the arbitrary-q upper coefficient in §1B by `36/π²+o(1)` unconditionally, `34.4/π²+o(1)` without GRH for `q≥(log p)^19` and for arbitrary q relative to Dirichlet GRH (PROVED rel. §0, `notes/z131/WILD.md` §§1–5).

|Screen|Check|
|---|---|
|F1 odd squares|The input q carries a negative quadratic sign; impossible for the Jacobi symbol at an odd unit square.|
|F2 numerator eight|The length-three decoder uses **four** in one of five slots ([DEDEKIND_ES Thm 4.5](../../DEDEKIND_ES.md)), not an extra factor two. No consequence at 8/131, 8/241 or the C-even zeros.|
|F3 composite zeros|Primality in the sign and gluing arguments; no prediction on composite lines e.g. 4545.|
|F4 restricted zeros|Not even a full ES conclusion, let alone ★, López or a single field at 409, 2521 or 3361.|

**Screen and route.** At p fixed I sought very short HJ words by joining two coprime blocks of opposite sign. For the three-letter target the two inner residues in §4 would both have to be one: the tied divisibilities are `X|p+Y` and `Y|p+X`, not supplied by a negative sign, a bounded prefix, or bounds on the sum of the digits. The counting here only selects much longer words. No average over p, assertion for a fixed finite set of slices, reflection, or transport of an unpaid word. Near squares are allowed. The improvement is a uniform short-list estimate. In the large-k step of GLUE §11, **do not** freeze the small error l of the convergent and the dual k-frequency h. After pooling `z=hl`, there is enough length to complete a product correlation over a proper factor of the modulus. The other factor is handled by grouping the *other* frequency; the diagonal and off-diagonal costs balance at the fifth root of the list length in the limiting application.

## 1. A pooled estimate

For squarefree `X=RM`, write

    K_X(z,j)=X^(−1/2) ∑*_{t mod X} e_X(zt+j/t),     e_X(w)=exp(2πiw/X),

with the sum over units. For `Z,J≥1` at most polynomial in X, `R≤J`, arbitrary `|α_z|,|β_j|≤X^o(1)` and any unit A mod X,

    |∑_{0<|z|≤Z, 0<|j|≤J} α_z β_j K_X(Az,j)|
      ≤ X^o(1) ZJ [ (R/J)^(1/2) + M^(−1/4) + M^(1/4) Z^(−1/2) ].        (1)

**Proof.** By CRT the trace is `K_R(A_R z,j) K_M(A_M z,j)` for units `A_R,A_M` (multiply A by the inverse square of the complementary factor). In each class `j≡a mod R` move the R-factor outside the j-sum. Its mean square summed over z is `≤X^o(1) Z`, uniformly in a: the local Weil bound gives `|K_R(A_R z,a)|≤2^ω(R) (z,R)^(1/2)` and `∑_{0<|z|≤Z}(z,R)≪Z τ(R)`. The same estimate applies to the M-factor.

For `j≠j′` the M-factor correlation over `0<|z|≤Z` is

    ≪ X^o(1) (1+Z/M) √M (j−j′,M)^(1/2).                                (2)

Indeed, complete each of the two intervals in z. At a prime divisor r of M, the complete correlation with any additive twist becomes, after summing z, a sum over `t,t+v` both units of `e_r(c j/t−c j′/(t+v))`, for a unit c and some v. If `r∤j−j′`, the phase has a simple pole, also for `v=0`, so rational-function Weil gives `O(√r)` (allow a bounded number of omitted points). Otherwise use r. Multiply by CRT and use the geometric-series bound for the interval coefficients. This proves (2) without a coprimality assumption on j or z.

Apply Cauchy over `(a,z)` to the displayed sum in (1). The first squared norm is `≤ X^o(1) RZ`. The second, after expanding the j-sum, is at most

    X^o(1) [JZ + (J²/R)(1+Z/M) √M].

For the off-diagonal use (2), writing `j−j′=Rn`, `0<|n|≤2J/R`, and sum `(n,M)^(1/2)` by divisors since `(R,M)=1`. Taking the square root gives (1). ∎

## 2. Short lists at one modulus

Fix `0<δ<.01`, `b=2.5+δ`, `U=⌊q^b⌋`, `τ=δ/100`, and let

    X=q u,   U/2<u≤U,   X squarefree with R|X, q^(.5−τ)≤R≤q^(.5+τ).

Assume `φ(X)/X=ρ` bounded below by a fixed positive constant. For a unit g modulo X require

    c≡g l mod X,  c l≠0  ⇒  |c l|≥q^(1+ξ)                                (3)

for some fixed `ξ>0`, on signed integers. For `1≤Y≤U`, `(Y,X)=1`, put `a=[−Y/g]_X` (positive representative). For every fixed `ε>0`, a positive fraction of these Y have

    L(X/a) ≤ (6/π²+ε) W(X),       W(x)=log x log log x,                    (4)

where L is the length of the negative continued fraction with digits ≥2. All assertions are uniform in g subject to (3).

Use [GLUE §9.1](../z93/GLUE.md) with g in place of p. An even-indexed regular digit `≥T` of `a/X=[0;c₁,…]` has a preceding upper convergent `n/k`, hence `l=Xn−ak>0`, `kl≤X/T`, `kY≡g l mod X` and `(n,k)=1`. For fixed B, impose only `gcd(n,k,∏_{r≤B prime}r)=1` by inclusion-exclusion. The d-term for squarefree d supported there counts triples

    1≤Y≤U,  (Y,X)=1,  k,l≥1,  kl≤X/(T d²),  kY≡g l mod X,              (5)

since division by d in both n and k divides l too and the divided equation is exact, also at `(d,X)>1`. The inclusion-exclusion is on the enlarged candidate set, not just the convergents; use `k≤X`, allowing the boundary point.

We show for each fixed d and each fixed `η>0`, uniformly for `1≤T≤(log X)²`, that the count (5) equals

    ρ U/(T d²) [log X + O_d(1+log T) + O(η log X)] + O_{η,d}(U q^(−γ))   (6)

for some `γ>0` (implicit constants may also depend on fixed δ, ξ and the lower bound on ρ). Here and below `O(η log X)` has absolute constant for small η. For `k≤k₀=U q^(−τ)` use the small-k proof of GLUE (16). To specify the change: the rectangle count at k has error `O(τ(X)(1+J_k))`, `τ(X)` here denoting the divisor function, and `J_k` the largest number of positive multiples of a nonzero lattice vector fitting the symmetrized box. The terms `J_k≤q^(τ/3)` and axis terms save a power after summing. On the other lines the map `(Y,l)→(kY,l)` in a dyad `k∼K` places the multiples in `|c|≤2KU, |l|≤X/K` of determinant X, with `X^o(1)` preimages per point by divisors. Lines with dyadic multiplicity J there account for `O(U/J+J)` points by the planar area argument of GLUE. Here `J≪√(UX/q^(1+ξ))≪U q^(−ξ/2)` by (3). Thus this range contributes `ρ U/(T d²) ∑_{k≤k₀}1/k` to power accuracy, as required.

### Large k

Use smooth rectangles for `k>k₀` so that both dual indices can be cut at their natural lengths. Here are details of the approximation. Put `P=X/(Td²)`. Split `[k₀,P]` at successive ratios `1+η`, using full cells up to the one containing P. Enlarge each cell for an upper bound and shrink for a lower bound with nonnegative smooth cutoffs of mass `(η+O(η²))K` on scale K, the left endpoint (transition width `η²K`; for a lower bound drop the final cell). Use constant l cutoff `P/K` or `P/((1+η)K)` respectively. On Y use smooth majorant and minorant of `(0,U]` of masses `(1+O(η))U` with transition width `ηU`, allowing the majorant to extend to negative Y. Endpoints in k can be assigned to half-open cells; the majorants include both ends, minorants vanish there. Derivative constants after rescaling depend only on η.

For one such rectangle let `H=X/K`, so `1≤H≪q^(1+τ)` and `l≤H`. By Poisson on k,Y modulo X, summing over unit Y and `k≡g l/Y`, its count is

    (KU/X^(3/2)) ∑_{l} ∑_{h,j∈ℤ} F(h/H) G(jU/X) K_X(g h l,j),            (7)

where F,G are the Fourier transforms of the rescaled smooth weights. The zero pair gives `ρ/X` times the two weight integrals times the l count. Summing these over cells gives `ρ U/(Td²) [log(P/k₀)+O(η log X+1)]`: the floor errors cost `O(ρ U P/X)` by the geometric series. The missing last cell costs `O(η)` inside the bracket. This gives both sides of the claimed approximation.

Restrict `|h|≤H q^τ`, `|j|≤J=2q^(1+τ)` at negligible error by rapid decay and the trivial bound `|K_X|≤√X`. For just one vanishing frequency use the unnormalized Ramanujan bound `|S(0,w;X)|≤(w,X)`. By divisor summation and `(hl,X)≤(h,X)(l,X)` the total of these axes is

    ≪ X^o(1) (KU/X²) H (H q^τ + J) = o(U)

with power room. For `hj≠0` combine h and l into `z=hl`, so their weight in (7) is `≪_η X^o(1)` by divisors. Apply (1) with `Z=H² q^τ`, allowing zero coefficients, `A=g`, `M=X/R`. The error divided by U is at most

    X^o(1) /√X · [H q^τ √(RJ) + H q^τ J M^(−1/4) + q^(τ/2) J M^(1/4)].   (8)

Here `X≍q^(3.5+δ)`, `q^(3+δ−τ)≪M≪q^(3+δ+τ)`. In q exponents after division by `√X`, the first term is at most `−δ/2+3τ`, the second `≤−.49`, and the third at most `−δ/4+2τ`. Thus all errors save a power even summed over cells. This proves (6).

Finish as in GLUE §9.1: fix B large, then η small, so that the inclusion-excluded leading coefficient is at most `6/π²+ε/4` by `∏_r(1−r^(−2))=6/π²`. The number of unit Y is `(1+o(1))ρU`. Sum over integer `T≤⌈W(X)⌉` to bound the mean truncated even digit sum by `(6/π²+ε/3)W(X)` for large X; the `O_d(1+log T)` terms contribute only `O_B((log log X)²)` to the mean. At the final T only `o(ρU)` inputs have any paid digit that large. Markov and the usual bound of L by one plus the even-index sum (canonical regular expansion, [DEDEKIND_ES §2 correction](../../DEDEKIND_ES.md)) give (4). ∎

## 3. Moduli with the required factor

Suppose on a sequence of the indicated p,q that `λ(p)/W(q)` exceeds `6(1+2b)/π²` by a fixed positive amount, where `λ(p)=min L(p/A)` over negative labels `1≤A<p` in the Legendre character `χ=(·/p)`. By the uniform-unit metrical upper bound of [z86 WILD §2](../z86/WILD.md) (Aistleitner–Borda–Hauke Thms 1,6 and Barkan–Hickerson, as there), applied at p where half the units are negative, we can assume `p>2q U²`. By the mixed-prefix argument of [GLUE §§9.3,10](../z93/GLUE.md) all growing prefixes through U have `o(1)` proportion negative: otherwise a mixed prefix through U would give a bound with coefficient `12b/π²` by the two-block transfer of z86 WILD §2. Here `p>2U²` suffices since we do not need distinct outputs. The harmonic second-moment proof of GLUE (19) therefore gives

    ∑_{s≤q^1.3 prime, χ(s)=−1} 1/s = o(1),

since `U/s≥q^(1.2+o(1))` in that argument. In detail the negative harmonic mass through U is `o(log U)` by partial summation; the weight counting such s dividing n has first moment on the negatives `≫D log U` for D the displayed sum, by taking `n=s m` with m positive in character, and full second moment `≪(D+D²) log U`. Apply Cauchy.

Use the separated supply of GLUE §10 with this change. Take `z=R z′` a product of two primes in `q^(.5−τ)…q^(.5+τ)` and `q^.62…q^.64` respectively. Each range has reciprocal mass bounded below by Mertens. Then `q^1.1≤z≤q^1.2`. Violations of (3) at `g=p, ξ=.01` already modulo qz have a unique rational slope `a/c` in lowest terms, if any, since the cross determinant is smaller than qz. Neither coordinate of any violating pair can be divisible by q, and `t=ac` then has `(t/q)=(p/q)=−1` and `|t|≤q^1.01`.

Use exactly GLUE §10 (20): append a product D of distinct primes `q^.01<s≤q^1.3` with `χ(s)=1`, `(t/s)=−1`, excluding q and both factors of z, so `q^.51<D≤q^1.3`. Such D have reciprocal mass `≫1` uniformly: the cited lower linear sieve on the Jacobi-negative integers in `q^1.2…q^1.3` gives reciprocal mass `≫1` of eligible primes before the χ restriction, then delete negative χ and the three forbidden primes. If needed stop successive draws among primes below `q^.51` at the first product above it, as there; repetitions in at most 52 draws have probability `o(1)` since each prime is `>q^.01`. For any such D, the common multiplier of a violating pair would be divisible by D by reciprocity, impossible since its absolute value is at most `q^.505`. If there is no slope take D=1. Thus (3) holds on all multiples X of `q z D`.

Take `u=z D w` in `(U/2,U]`. Since `zD≤q^2.45`, the w interval grows by a power. A fixed positive fraction of w are squarefree and coprime to `qzD`, by the elementary squarefree count and deletion of boundedly many primes `>q^.01`. The reciprocal masses and bounded multiplicity (only boundedly many prime factors that large can divide u) give `≫_δ U` distinct u. Delete the `o(U)` negative u and retain `ρ≫_δ1` on `≫_δ U` of the rest by the bounded mean of `u/φ(u)`. These X are negative, as required.

## 4. Joining

For each selected X apply (4) with `g=p`. Hence `≫_{δ,ε} U²` coprime pairs `X,Y` satisfy the first length bound. Delete `χ(Y)=−1` and `Y≤c U` for a sufficiently small fixed c, retaining the same order. For fixed Y the second label `−p/X mod Y` has bounded multiplicity among the u (`q∤Y`, interval of length ≤U). Hence the same metrical result as in §3 removes `o(U²)` pairs to obtain also `L(Y/[−p/X]_Y)≤(6/π²+ε)W(Y)`.

Put `X′=[−p/Y]_X`, `Y′=[−p/X]_Y`. Inversion preserves HJ length, so (4) gives the needed first length at X′. Join the reversal of `HJ(X/X′)`, the digit `(p+X′Y+XY′)/(XY)`, and `HJ(Y/Y′)` by [z86 WILD §2](../z86/WILD.md) and [Z68_SIGN Lemma 1](../../Z68_SIGN.md). The digit is integral by CRT and ≥2. The result is `p/A` with `XA≡Y mod p`, so A is negative. Its length is at most

    1+(6/π²+ε)(W(X)+W(Y)) ≤ ((6/π²+ε)(1+2b)+o(1)) W(q).

Taking ε small gives the contradiction. Let δ decrease to zero after the limsup. ∎

## 5. Using a second short list

We apply exactly the same pooling on the long modulus in [z128 WILD §§3–5](../z128/WILD.md), taking the short modulus estimate from its §2 unchanged. This improves the coefficient to `34.4/π²+o(1)` in the two regimes of §0. In particular at `q=p^{t+o(1)}`, t fixed positive, the new q-bound beats GLUE (11) for `t<21/(8√e·34.4)`; at `q=(log p)^{t+o(1)}` relative to GRH it beats GLUE (12) for `t<21/34.4`. These compare the upper bounds, not actual λ.

Use the following parameters in place of (5) there:

    U=⌊q^2.3115⌋,      V=⌊q^2.3655⌋,       q^.0543<r<q^.0544 prime,
    X=q u,              Y=r v,               U/2<u≤U,    V/2<v≤V.

Suppose `λ(p)/W(q)` exceeds `34.4/π²` by a fixed positive margin. We may assume `p≥q^(34.4/6)` by the metrical bound at p. By the mixed-prefix argument as in §3, all growing prefixes through `q^2.5` have negligible negative proportion, and negative primes through `q^1.2` have reciprocal mass `o(1)`.

For clarity we describe the two separation tests and account for every size change. Given **any** fixed positive accuracy and any prescribed positive-density subset of the v-interval, one can take r of positive sign so that, except for at most that fraction of the subset, `r∤v`, `q∤v` and

    c≡(p/q) l mod Y,  c l≠0  ⇒  |c l|>S=q^.1085.                          (9)

Indeed `2S²<v`, `S<q`, `√S<r`, so a violating pair modulo v has a unique reduced slope `A/B`, and if the violation persists at Y then `p B≡q A mod r`. Use the z128 §3 screening argument: slopes with subset weight exceeding a sufficiently small fixed τ are bounded in number, and one may require `(qAB/r)=−1` on all of them since each qAB has odd valuation at q, so no odd subproduct is a square. Under GRH this leaves a set of primes of positive reciprocal mass by the explicit formula as there. Alternatively if `q≥(log p)^19`, just exclude the divisors of the nonzero `p B−q A` for these slopes, losing `O_τ(q^(1/19−.0543))`. Remove negative primes by the preceding reciprocal sum. For the other slopes the total weight passing the congruence is ≤`2τ` off `O_τ(1)` primes, by summing products of distinct weights over the prime divisors of the nonzero cross determinants as in z128. This proves (9). It gives the hypothesis of z128 (1) with exponent `.00002` since `Y/U≪q^.1084` and `Y≤q^2.4199`. In particular `Y^.955≤U≤Y` for large q, as `.955·2.4199=2.3110045`.

For every such positive-sign r, select `≫U` values u giving squarefree X, `(X,r)=1`, `χ(u)=1`, `φ(X)/X≫1` and

    c≡(p/r) l mod X,  c l≠0  ⇒  |c l|>q^.95.                             (10)

Require factors `R,z′|u` prime in the bands `q^(.473±.000002)` and `(q^.50,q^.51)` respectively, and take `z=R z′` in z128 §4. Thus `q^.97<z<q^.99` and `qz>2q^1.90`. If a violating slope `A/B` already occurs modulo qz, it is unique there and `(rAB/q)=−1`. Choose a further prime D in `(q^.51,q^.52)` with `(rAB/D)=−1` and `χ(D)=1` by the same GRH rule, or in the unconditional range just exclude divisors of `p B−r A` as in z128 §5 and require `χ(D)=1`. In either case `p B≢r A mod D` and `D>q^.475`, excluding (10) violations at all multiples of qzD. Without a slope take any such-size D of positive sign. Counting multiples as in §3, with `zD≤q^1.51`, gives the asserted supply uniformly in r.

Apply §2 to X with list variable v and `g=p/r`. More explicitly, its scale parameter is now `Q=q^.946` (the q of §2 need not be prime), its list length is V, and its δ is `2.3655/.946−2.5=.0005/.946`. The proof only needs `QV/3≤X≤2QV`, not `Q|X`: replace `H≪Q^(1+τ)` and `J=2Q^(1+τ)` by the same bounds with any necessary constant factors. The R-band fits because `.946·δ/100=.000005`. The separation (10) gives (3) with room. As in z128 §1 we may use the half interval and require `(v,F)=1` for the product F of primes through any large **fixed** B: subtract the counts (6) at the endpoints and apply inclusion-exclusion over divisors d of F coprime to X, using cutoff `V/d` or `V/(2d)` and multiplier `g/d`. These fixed rescalings change the bounds for H and J only by constants and cost at most fixed factors in separation. Take the smoothing tolerance in (6) sufficiently small after fixing F. Thus the leading coefficient in the unit-list mean remains `6/π²` in the limsup, while the unit fraction relative to this sieved v-interval is at least `φ(X)/X−o(1)`.

Consequently for any fixed ε>0 and every positive-sign r choice there are at least `c₀ U |V₀|` coprime pairs satisfying the first length bound of §4, with `V₀` this sieved v-interval and `c₀>0` independent of B,r. Now choose r by (9) on `V₀` with loss below `c₀/8`. For the concentration lemma z128 §2 use accuracy below `min(ε,c₀/8)` and exponent `.00002`. Choose B (before choosing r) sufficiently large that removing nonsquarefree v and those with prime reciprocal sum above half the lemma's κ costs fewer than `c₀|V₀|/8` rows, possible by the `O(V/B)` tail bounds and Mertens as in z128 §4. Discard negative v at negligible cost. At each remaining Y apply that lemma with list length U, multiplier `p/q`: it loses fewer than `c₀ U/8` coprime u. Thus both bounds hold on one pair with opposite signs. The join in §4 has coefficient at most

    (6/π²+ε)(3.3115+2.4199)+o(1),    6·5.7314=34.3884<34.4.

Taking ε small gives the contradiction. ∎
