# WILD — pool a digit error with a dual variable

## §0

Result: Uniformly for primes `p≡1 (4)` and odd prime quadratic nonresidues q at p, as q grows, `λ(p) ≤ (C/π² + o(1)) log q log log q` with `C=36` without GRH, improved to `C=34.4` without GRH for `q≥(log p)^19` and for arbitrary q relative to Dirichlet GRH.

Label (§§1–4, 36): **PROVED** relative to [z93 GLUE](../z93/GLUE.md) §9.1 (digit-to-triple injection and small-k lattice count), §§9.3,10 (mixed prefixes, harmonic second moment (19), lower linear sieve (20)), [z86 WILD §2](../z86/WILD.md) (Aistleitner–Borda–Hauke Thms 1,6, Barkan–Hickerson and the two-block transfer), [Z68_SIGN Lemma 1](../../Z68_SIGN.md) (gluing), [DEDEKIND_ES §2 correction](../../DEDEKIND_ES.md) (length), Mertens, quadratic reciprocity, the divisor bound, Poisson summation, interval completion, the Ramanujan-sum bound, Weil's Kloosterman bound at primes extended by CRT to squarefree moduli and rational-function Weil at primes. No Katz–Deligne product estimate, Pólya–Vinogradov, Burgess, GRH, pointwise Zaremba or primes in varying progressions needed here.

Label (§5, 34.4): **PROVED** in the stated ranges relative to this note's §§1–3 (including the mixed-prefix and reciprocal-sum consequences), §4 join and the inputs above; [z128 WILD](../z128/WILD.md) §1 list restriction, §2 concentration lemma (including §2.1 metrical estimates, Dirichlet approximation, Erdős–Turán, Weil–Estermann and rational-function Weil) and §§3–5 screening. For the arbitrary-q extension also use the explicit formula under Lean-checked Dirichlet GRH for auxiliary characters (external verification reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed; deduction here not formalized). The inherited campaign arguments have internal reviews only, also unrefereed.

Scope: Negative continued fraction length only. The coefficient 36 supersedes both GLUE (21)'s `41.25` and z128's `39.954` in units of `1/π²`. The 34.4 result has a narrower no-GRH range than z128 (19 vs 17); on `(log p)^17 ≤ q < (log p)^19` without GRH use 36. For bounded q retain z86's order bound. No change of order or improvement to the p-only records, no uniform length bound and no effective onset. No ES or eventual ES conclusion. The director's limited literature search did not settle priority; no external priority claim.

**Leading-bound comparisons.** At `q=p^{t+o(1)}`, fixed `t>0`, a coefficient C here beats GLUE (11) below `t=21/(8√e·C)`, about `.04423` for 36 and `.04628` for 34.4. At `q=(log p)^{t+o(1)}` relative to GRH it beats GLUE (12) below `t=21/C`, about `.5833` and `.6105` respectively. The p-only bound wins above each crossover; no comparison at equality or of actual λ values.

Review: Cross-lab hostile Claude Opus, all **ACCEPT-WITH-FIXES**. Editorial, dependency and scope fixes below not separately re-audited. No full reproof of the inherited inputs, Lean audit or numerical verification of asymptotic savings.

* At `41333c8d9` (36 only): [A](../../data/z131/xreview/REVIEW_WILD_OPUS.md) `1602bbd32`, [B](../../data/z131/xreview/REVIEW_WILD_OPUSB.md) `29c904b91`, [C](../../data/z131/xreview/REVIEW_WILD_OPUSC.md) `4a928a3a9` checked §§1–4, including the pooled estimate, Poisson, exponents, supply and join; inherited small-k, sieve and metrical arguments checked for adaptation rather than re-proved. A replayed CRT, correlations, exponents and 242 joins; B tested CRT, correlations, two adversarial bilinear cases and reciprocity; C also tested 214 planted slopes, 1,859 joins and 18,093 length/inversion cases.
* At `f6c790e39`: [D](../../data/z131/xreview/REVIEW_WILD_OPUSD.md) `c992ddbd3` checked §5 and §0 changes line by line, §2 scale interface only, with exact exponent and toy screening checks. [E](../../data/z131/xreview/REVIEW_WILD_OPUSE.md) `5e176bd17` checked §§0–5 line by line and upstream interfaces, replaying exponents, CRT, correlations, discrete Fourier normalization, 1,810 joins, slope signs and a small separation test. Both took z128 §2 as input.

Triage: RECORD (repository q-coefficient only).

STATUS delta: In §1B and the corresponding FRONTIER passage retain z86's order bound and GLUE (11)–(12), replacing GLUE (21)'s `165/(4π²)` and the entire z128 RECORD clause (both `39.954/π²` ranges) by: “Uniformly as q→∞, `λ(p)≤(C/π²+o(1)) log q log₂q` with `C=36` without GRH, `C=34.4` without GRH for `q≥(log p)^19` and for arbitrary q rel. Lean-checked Dirichlet GRH for auxiliary characters (unrefereed; deduction not formalized). z131 RECORD, repository coefficient only; PROVED rel. `notes/z131/WILD.md` §0 inputs incl. ABH, Weil, lower linear sieve and for 34.4 z128 WILD §2; Opus-reviewed. GLUE (11)–(12) win above the §0 crossovers.”

|Screen|Check|
|---|---|
|F1 odd squares|The input q carries a negative quadratic sign; impossible for the Jacobi symbol at an odd unit square.|
|F2 numerator eight|The length-three decoder uses **four** in one of five slots ([DEDEKIND_ES Thm 4.5](../../DEDEKIND_ES.md)), not an extra factor two. No consequence at 8/131, 8/241 or the C-even zeros.|
|F3 composite zeros|Primality in the sign and gluing arguments; no prediction on composite lines e.g. 4545.|
|F4 restricted zeros|Not even a full ES conclusion, let alone ★, López or a single field at 409, 2521 or 3361.|

**Screen and route.** At fixed p a three-letter join in §4 would require `X′=Y′=1`, i.e. `X|p+Y` and `Y|p+X`. The estimates select opposite signs and control total length, not these two divisibilities. No average over p, assertion for a fixed finite set of slices, reflection, or transport of an unpaid word. Near squares are allowed. The improvement is a uniform short-list estimate. In the large-k step of GLUE §11, **do not** freeze the small error l of the convergent and the dual k-frequency h. After pooling `z=hl`, there is enough length to complete a product correlation over a proper factor of the modulus. The other factor is handled by grouping the *other* frequency; the diagonal and off-diagonal costs balance at the fifth root of the list length in the limiting application.

## 1. A pooled estimate

For squarefree `X=RM`, write

    Kl_X(z,j)=X^(−1/2) ∑*_{t mod X} e_X(zt+j/t),     e_X(w)=exp(2πiw/X),

with the sum over units. Write `d₀(n)` for the divisor function. For `Z,J≥1` at most polynomial in X, `R≤J`, arbitrary `|α_z|,|β_j|≤X^o(1)` and any unit A mod X,

    |∑_{0<|z|≤Z, 0<|j|≤J} α_z β_j Kl_X(Az,j)|
      ≤ X^o(1) ZJ [ (R/J)^(1/2) + M^(−1/4) + M^(1/4) Z^(−1/2) ].        (1)

**Proof.** By CRT the trace is `Kl_R(A_R z,j) Kl_M(A_M z,j)` for units `A_R,A_M` (multiply A by the inverse square of the complementary factor). In each class `j≡a mod R` move the R-factor outside the j-sum. Then `∑_{0<|z|≤Z}|α_z|² |Kl_R(A_R z,a)|² ≤ X^o(1) Z` uniformly in a: the local Weil bound gives `|Kl_R(A_R z,a)|≤2^ω(R) (z,R)^(1/2)` and `∑_{0<|z|≤Z}(z,R)≪Z d₀(R)`. The same estimate applies to the M-factor with weights one.

For `j≠j′` the M-factor correlation over `0<|z|≤Z` is

    ≪ X^o(1) (1+Z/M) √M (j−j′,M)^(1/2).                                (2)

Indeed, complete each of the two intervals in z. At a prime divisor r of M, the complete correlation with any additive twist becomes, after summing z, a sum over `t,t+v` both units of `e_r(c j/t−c j′/(t+v))`, for a unit c and some v. For `v=0` this is the Ramanujan sum `−1` if `r∤j−j′` and `r−1` otherwise. For `v≠0` and `r∤j−j′` at least one simple pole remains, so rational-function Weil gives `O(√r)` (allow a bounded number of omitted points). When `r|j−j′` use r by choice, also covering `r|j,j′`. Multiply by CRT, absorbing the product of absolute local constants `C^ω(M)` into `X^o(1)`. The geometric-series bound for the interval coefficients costs `O(Z/M+log(2M))`. This proves (2) without a coprimality assumption on j or z.

Apply Cauchy over `(a,z)` to the displayed sum in (1). The first squared norm is `≤ X^o(1) RZ`. The second, after expanding the j-sum, is at most

    X^o(1) [JZ + (J²/R)(1+Z/M) √M].

For the off-diagonal use (2), writing `j−j′=Rn`, `0<|n|≤2J/R`, and sum `(n,M)^(1/2)` by divisors since `(R,M)=1`. Take the square root and use `(1+Z/M)^(1/2)≤1+(Z/M)^(1/2)` to obtain (1), including its `M^(−1/4)` term. ∎

## 2. Short lists at one modulus

Fix `0<δ<.01`, `b=2.5+δ`, `U=⌊q^b⌋`, `τ=δ/100`, and let

    X=q u,   U/2<u≤U,   X squarefree with R|X, q^(.5−τ)≤R≤q^(.5+τ).

Assume `φ(X)/X=ρ` bounded below by a fixed positive constant. For a unit g modulo X require

    c≡g l mod X,  c l≠0  ⇒  |c l|≥q^(1+ξ)                                (3)

for some fixed `ξ>0`, on signed integers. For `1≤y≤U`, `(y,X)=1`, put `a=[−y/g]_X` (positive representative). For every fixed `ε>0`, a positive fraction of these y, depending only on ε, δ, ξ and the lower bound on ρ, have

    L(X/a) ≤ (6/π²+ε) W(X),       W(x)=log x log log x,                    (4)

where L is the length of the negative continued fraction with digits ≥2. All assertions are uniform in g subject to (3).

Use [GLUE §9.1](../z93/GLUE.md) with g in place of p. An even-indexed regular digit `≥T` of `a/X=[0;c₁,…]` has a preceding upper convergent `n/k`, hence `l=Xn−ak>0`, `kl≤X/T`, `ky≡g l mod X` and `(n,k)=1`. For fixed B, impose only `gcd(n,k,∏_{s≤B prime}s)=1` by inclusion-exclusion. The d-term for squarefree d supported there counts triples

    1≤y≤U,  (y,X)=1,  k,l≥1,  kl≤X/(T d²),  ky≡g l mod X,              (5)

since division by d in both n and k divides l too and the divided equation is exact, also at `(d,X)>1`. The inclusion-exclusion is on the enlarged candidate set, not just the convergents; use `k≤X`, allowing the boundary point.

We show for each fixed d and each fixed `η>0`, uniformly for `1≤T≤(log X)²`, that the count (5) equals

    ρ U/(T d²) [log X + O_d(1+log T) + O(η log X)] + O_{η,d}(U q^(−γ))   (6)

for some `γ>0` (implicit constants may also depend on fixed δ, ξ and the lower bound on ρ). Here and below `O(η log X)` has absolute constant for small η. For `k≤k₀=U q^(−τ)` use the small-k proof of GLUE (16). To specify the change: the rectangle count at k has error `O(d₀(X)(1+J_k))`, with `J_k` the largest number of positive multiples of a nonzero lattice vector fitting the symmetrized box. The terms `J_k≤q^(τ/3)` and axis terms save a power after summing. On the other lines the map `(y,l)→(ky,l)` in a dyad `k∼K` places the multiples in `|c|≤2KU, |l|≤X/K` of determinant X, with `X^o(1)` preimages per point by divisors. Lines with dyadic multiplicity N there account for `O(U/N+N)` points by the planar area argument of GLUE. Here `N≪√(UX/q^(1+ξ))≪U q^(−ξ/2)` by (3). Thus this range contributes `ρ U/(T d²) ∑_{k≤k₀}1/k` to power accuracy, as required.

### Large k

Use smooth rectangles for `k>k₀` so that both dual indices can be cut at their natural lengths. Here are details of the approximation. Put `P=X/(Td²)`. Split `[k₀,P]` at successive ratios `1+η`, using full cells up to the one containing P. Enlarge each cell for an upper bound and shrink for a lower bound with nonnegative smooth cutoffs of mass `(η+O(η²))K` on scale K, the left endpoint (transition width `η²K`; for a lower bound drop the final cell). Use constant l cutoff `P/K` or `P/((1+η)K)` respectively. On y use smooth majorant and minorant of `(0,U]` of masses `(1+O(η))U` with transition width `ηU`, allowing the majorant to extend to negative y. Endpoints in k can be assigned to half-open cells; the majorants include both ends, minorants vanish there. Derivative constants after rescaling depend only on η.

For one such rectangle let `H=X/K`, so `1≤H≪q^(1+τ)` and `l≤H`. Write `F(k/K), G(y/U)` for the weights and `F̂(s)=∫ F(t) exp(−2πist) dt`, likewise for G. By Poisson on k,y modulo X, summing over unit y and `k≡g l/y`, the weighted count is

    (KU/X^(3/2)) ∑_{l} ∑_{h,j∈ℤ} F̂(h/H) Ĝ(jU/X) Kl_X(g h l,j),            (7)

using `t=1/y` in the complete sum. The transforms are bounded by the rescaled masses, so `|F̂|≤1`, `|Ĝ|≤2` for small η. The zero pair gives `ρ/X` times the two weight integrals times the l count. Summing these over cells gives `ρ U/(Td²) [log(P/k₀)+O(η log X+1)]`: the floor errors cost `O(ρ U P/X)` by the geometric series. The missing last cell costs `O(η)` inside the bracket. This gives both sides of the claimed approximation.

Restrict `|h|≤H q^τ`, `|j|≤J=2q^(1+τ)` at negligible error by rapid decay and the trivial bound `|Kl_X|≤√X`. For just one vanishing frequency use the unnormalized Ramanujan bound `√X |Kl_X(0,w)|≤(w,X)` and symmetry. By divisor summation and `(hl,X)≤(h,X)(l,X)` the total of these axes is

    ≪ X^o(1) (KU/X²) H (H q^τ + J) = o(U)

with power room. For `hj≠0` combine h and l into `z=hl`; the resulting coefficient `α_z=∑_{hl=z} F̂(h/H)` on these ranges has absolute value at most `d₀(|z|)` since l is positive. Apply (1) with `Z=H² q^τ`, allowing zero coefficients, `A=g`, `M=X/R`. Here `R≤J` and `Z≪q^(2+3τ)<M` for large q. The error divided by U is at most

    X^o(1) /√X · [H q^τ √(RJ) + H q^τ J M^(−1/4) + q^(τ/2) J M^(1/4)].   (8)

Here `X≍q^(3.5+δ)`, `q^(3+δ−τ)≪M≪q^(3+δ+τ)`. In q exponents after division by `√X`, the first term is at most `−δ/2+3τ`, the second `≤−.49`, and the third at most `−δ/4+2τ`. Thus all errors save a power even summed over cells. This proves (6).

Finish as in GLUE §9.1: fix B large, then η small, so that the inclusion-excluded leading coefficient is at most `6/π²+ε/4` by `∏_{s prime}(1−s^(−2))=6/π²`. The number of unit y is `(1+o(1))ρU`. Sum over integer `T≤⌈W(X)⌉` to bound the mean truncated even digit sum by `(6/π²+ε/3)W(X)` for large X; the `O_d(1+log T)` terms contribute only `O_B((log log X)²)` to the mean. At the final T only `o(ρU)` inputs have any paid digit that large. Markov and the usual bound of L by one plus the even-index sum (canonical regular expansion, [DEDEKIND_ES §2 correction](../../DEDEKIND_ES.md)) give (4). ∎

## 3. Moduli with the required factor

Suppose on a sequence of the indicated p,q that `λ(p)/W(q)` exceeds `6(1+2b)/π²` by a fixed positive amount, where `λ(p)=min L(p/A)` over negative labels `1≤A<p` in the Legendre character `χ=(·/p)`. Bounded p is trivial as q grows. For `p→∞`, the uniform-unit metrical upper bound of [z86 WILD §2](../z86/WILD.md) (Aistleitner–Borda–Hauke Thms 1,6 and Barkan–Hickerson, as there), applied at p where half the units are negative, gives `λ(p)≤(6/π²+o(1))W(p)`. This suffices if `p≤2q U²`, including `q>p`. Thus we can assume `p>2q U²`. By the mixed-prefix argument of [GLUE §§9.3,10](../z93/GLUE.md) all growing prefixes through U have `o(1)` proportion negative: otherwise a mixed prefix through U would give a bound with coefficient `12b/π²` by the two-block transfer of z86 WILD §2. Here `p>2U²` suffices since we do not need distinct outputs. The harmonic second-moment proof of GLUE (19) therefore gives

    ∑_{s≤q^1.3 prime, χ(s)=−1} 1/s = o(1),

since `U/s≥q^(1.2+o(1))` in that argument. In detail the negative harmonic mass through U is `o(log U)` by partial summation; the weight counting such s dividing n has first moment on the negatives `≫D₁ log U` for D₁ the displayed sum, by taking `n=s m` with m positive in character, and full second moment `≪(D₁+D₁²) log U`. Apply Cauchy.

Use the separated supply of GLUE §10 with this change. Take `z₀=R z′` a product of two primes in `q^(.5−τ)…q^(.5+τ)` and `q^.62…q^.64` respectively. Each range has reciprocal mass bounded below by Mertens. Then `q^1.1≤z₀≤q^(1.14+τ)≤q^1.2`. Violations of (3) at `g=p, ξ=.01` already modulo `qz₀` have a unique rational slope, if any, since `|c₁l₂−c₂l₁|≤2q^2.02<qz₀`. Write `(c,l)=m(a₀,b₀)` with slope `a₀/b₀` in lowest terms. If q divided either coordinate it would divide both, forcing `|cl|≥q²`. Thus `q∤m` and `a₀≡p b₀ mod q`. Then `t=a₀b₀` has `(t/q)=(p/q)=(q/p)=−1` and `|t|≤q^1.01`.

Use exactly GLUE §10 (20): append a product D of distinct primes `q^.01<s≤q^1.3` with `χ(s)=1`, `(t/s)=−1`, excluding q and both factors of z₀, so `q^.51<D≤q^1.3`. Such D have reciprocal mass `≫1` uniformly: the cited lower linear sieve on the Jacobi-negative integers in `q^1.2…q^1.3` gives reciprocal mass `≫1` of eligible primes before the χ restriction, then delete negative χ and the three forbidden primes. If needed stop successive draws among primes below `q^.51` at the first product above it, as there; repetitions in at most 52 draws have probability `o(1)` since each prime is `>q^.01`. If `s|D` and `s|a₀−p b₀` then `(t/s)=(p/s)=χ(s)=1` by reciprocity, a contradiction. So `D|m` for any violation modulo `q z₀ D`, impossible since `|m|≤q^.505`. If there is no slope take D=1. Thus (3) holds on all multiples X of `q z₀ D`.

Take `u=z₀ D w` in `(U/2,U]`. Since `z₀≤q^(1.14+τ)` and `D≤q^1.3`, we have `z₀D≤q^2.45`, so the w interval grows by a power. A fixed positive fraction of w are squarefree and coprime to `qz₀D`, by the elementary squarefree count and deletion of boundedly many primes `>q^.01`. The reciprocal masses and bounded multiplicity (only boundedly many prime factors that large can divide u) give `≫_δ U` distinct u. Delete the `o(U)` negative u and retain `ρ≫_δ1` on `≫_δ U` of the rest by the bounded mean of `u/φ(u)`. These X are negative, as required.

## 4. Joining

For each selected X apply (4) with `g=p`, writing Y for the list variable y. Hence `≫_{δ,ε} U²` coprime pairs `X,Y` satisfy the first length bound. Delete `χ(Y)=−1` and `Y≤c U` for a sufficiently small fixed c, retaining the same order. For fixed Y the second label `−p/X mod Y` has bounded multiplicity among the u (`q∤Y`, interval of length ≤U). Hence the same metrical result as in §3 removes `o(U²)` pairs to obtain also `L(Y/[−p/X]_Y)≤(6/π²+ε)W(Y)`.

Put `X′=[−p/Y]_X`, `Y′=[−p/X]_Y`. Inversion preserves HJ length, so (4) gives the needed first length at X′. Join the reversal of `HJ(X/X′)`, the digit `(p+X′Y+XY′)/(XY)`, and `HJ(Y/Y′)` by [z86 WILD §2](../z86/WILD.md) and [Z68_SIGN Lemma 1](../../Z68_SIGN.md). The digit is integral by CRT and ≥2. The result is `p/A` with `XA≡Y mod p`, so A is negative. Its length is at most

    1+(6/π²+ε)(W(X)+W(Y)) ≤ ((6/π²+ε)(1+2b)+o(1)) W(q).

Taking ε small gives the contradiction. Let δ decrease to zero after the limsup. ∎

## 5. Using a second short list

We run [z128 WILD §§3–5](../z128/WILD.md) with one replacement. At the long modulus `X=qu`, instead of z128 §1's first moment requiring `V≥X^(.75+η)`, use this note's §2 with scale `Q=q^.946≍X/V`, list v and `g=p/r`. At the short modulus `Y=rv` keep z128 §2 unchanged, with list u and `g=p/q`. In these multipliers and the congruences (9)–(10) division is modular; symbols such as `(qAB/r)=−1` are Legendre symbols.

Use the following parameters in place of (5) there:

    U=⌊q^2.3115⌋,      V=⌊q^2.3655⌋,       q^.0543<r<q^.0544 prime,
    X=q u,              Y=r v,               U/2<u≤U,    V/2<v≤V.

Suppose `λ(p)/W(q)` exceeds `34.4/π²` by a fixed positive margin. As in §3, bounded p is trivial and we may assume `p≥q^(34.4/6)` by the metrical bound at p. By the mixed-prefix argument as in §3, all growing prefixes through `q^2.5` have negligible negative proportion, and negative primes through `q^1.2` have reciprocal mass `o(1)`.

For clarity we describe the two separation tests and account for every size change. Given **any** fixed positive accuracy and any prescribed positive-density subset of the v-interval, one can take r of positive sign so that, except for at most that fraction of the subset, `r∤v`, `q∤v` and

    c≡(p/q) l mod Y,  c l≠0  ⇒  |c l|>S=q^.1085.                          (9)

Indeed `2S²<v`, `S<q`, `√S<r`, so a violating pair modulo v has a unique reduced slope `A/B`, and if the violation persists at Y then `p B≡q A mod r`. Use the z128 §3 screening argument: slopes with subset weight exceeding a sufficiently small fixed τₛ are bounded in number, and one may require `(qAB/r)=−1` on all of them since each qAB has odd valuation at q, so no odd subproduct is a square. Under GRH this leaves a set of primes of positive reciprocal mass by the explicit formula as there. Remove negative primes by the preceding reciprocal sum. The congruence would then give `(qAB/r)=(pB²/r)=χ(r)=1`, a contradiction. Alternatively if `q≥(log p)^19`, just exclude the divisors of the nonzero `p B−q A` for these slopes, losing `O_{τₛ}(q^(1/19−.0543))`, and remove negative primes. For the other slopes the total weight passing the congruence is ≤`2τₛ` off `O_{τₛ}(1)` primes, by summing products of distinct weights over the prime divisors of the nonzero cross determinants as in z128. This proves (9). It gives the hypothesis of z128 (1) with exponent `.00002` since `Y/U≪q^.1084` and `Y≤q^2.4199`. In particular `Y^.955≤U≤Y` for large q, as `.955·2.4199=2.3110045`.

For every such positive-sign r, select `≫U` values u giving squarefree X, `(X,r)=1`, `χ(u)=1`, `φ(X)/X≫1` and

    c≡(p/r) l mod X,  c l≠0  ⇒  |c l|>q^.95.                             (10)

Require factors `R,z′|u` prime in the bands `q^(.473±.000002)` and `(q^.50,q^.51)` respectively, and take `z₀=R z′` in place of z in z128 §4. Thus `q^.97<z₀<q^.99` and `qz₀>2q^1.90`. If a violating slope `A/B` already occurs modulo `qz₀`, it is unique there and `(rAB/q)=−1`. Choose a further prime D in `(q^.51,q^.52)` with `(rAB/D)=−1` and `χ(D)=1` by the same GRH rule, or in the unconditional range just exclude divisors of `p B−r A` as in z128 §5 and require `χ(D)=1`. In either case `p B≢r A mod D` and `D>q^.475`, excluding (10) violations at all multiples of `qz₀D`. Without a slope take any such-size D of positive sign. Counting multiples as in §3, with `z₀D≤q^1.51`, gives the asserted supply uniformly in r.

**GRH boundary.** In the GRH version no relation between log p and q is required. The individual auxiliary characters `(qAB/·)` in the r-screen and `(rAB/·)` in the D-screen have conductors at most `4q^1.11` since `|qAB|≤q^1.1085` and `|rAB|≤q^1.0044` respectively. Products of a fixed number have polynomial conductor in q. The conditions `χ(r)=χ(D)=1` come from discarding the negligible negative reciprocal mass, **not** from a GRH bound with conductor p.

Apply §2 to X with list variable v and `g=p/r`. Its scale parameter is `Q=q^.946`, its list length V, and its δ is `2.3655/.946−2.5=.0005/.946`. Only `X≍QV` is needed, not primality of Q or `Q|X`. Indeed `k₀=VQ^(−τ)` gives `H≪Q^(1+τ)` and we may use `J≍Q^(1+τ)` with a large enough constant. The long-line bound is `≪√(VX/Q^(1+ξ))≪VQ^(−ξ/2)` and (8) uses `X≍Q^(3.5+δ)` and the R-band, which fits since `.946·δ/100=.000005`. The separation (10) gives (3) with room, e.g. `ξ=.004`.

As in z128 §1 we may use the half interval and require `(v,F)=1` for the product F of primes through any large **fixed** B₀. Write V₀ for this sieved v-interval. Subtract the counts (6) at the endpoints and apply inclusion-exclusion over divisors f of F coprime to X, using cutoff `V/f` or `V/(2f)` and multiplier `g/f`. The fixed rescalings change the bounds for H and J only by constants. Apply (10) to `fc,l` to get separation `>q^.95/f`, still sufficient. Take the smoothing tolerance in (6) sufficiently small after fixing F. The leading mass `ρ(V/2)∏_{s|F prime, s∤X}(1−1/s)` is also the main term for the number of v in V₀ coprime to X. Thus the leading coefficient in the unit-list mean remains at most `6/π²` in the limsup, while the unit fraction relative to V₀ is at least `φ(X)/X−o(1)`.

Consequently for any fixed ε>0 and every positive-sign r choice there are at least `c₀ U |V₀|` coprime pairs satisfying the first length bound of §4, with `c₀>0` independent of B₀,r. For the concentration lemma z128 §2 use accuracy below `min(ε,c₀/8)` and exponent `.00002`. Choose B₀ sufficiently large that removing nonsquarefree v and those with prime reciprocal sum above half the lemma's κ costs fewer than `c₀|V₀|/8` rows, possible by the `O(V/B₀)` tail bounds and Mertens as in z128 §4. Now choose r by (9) on V₀ with loss below `c₀/8` and use the u-supply for this r. Discard negative v at negligible cost. At each remaining Y, squarefree with prime reciprocal sum at most `κ/2+1/r≤κ`, apply that lemma with list length U and multiplier `p/q`: it loses fewer than `c₀ U/8` coprime u. Even charging U pairs per discarded row the total loss is at most `(3c₀/8+o(1))U|V₀|`. Thus both bounds hold on one pair with opposite signs. Since `34.4/6>5.7314`, we have `p>2XY` for large q. The join in §4 has coefficient at most

    (6/π²+ε)(3.3115+2.4199)+o(1),    6·5.7314=34.3884<34.4.

Taking ε small gives the contradiction. ∎
