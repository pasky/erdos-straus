# RARETAIL — a fixed-prime test for the short Hardy exit

## 0. Checkpoint

Result: The independent-coordinate Hardy target at score 1/2 has at most `p^{1+o(1)}` cells; even optimal uniform short-frequency matrix estimates used blockwise cannot certify a grid minorant there.  Label: PROVED (elementary below, relative to `notes/z116/WINDSEMI.md` §§5,7,18 for interpretation).
Scope: Signed grid minorants and the specified rate envelopes only, not graph-only inequalities or a theorem about ES. ES is OPEN.
Review: none
Triage: BARRIER-SCOPED
STATUS delta: none

`W` denotes `notes/z116/WINDSEMI.md`. Work at one prime p ≡ 1 mod 8. No averaging over p. First screening (`FRONTIER.md` §§2–4, `notes/z119/SWEEP.md` §3):

| Screen | Where it enters |
|---|---|
| F1 odd squares | `H_p(y)=−1` requires negative Jacobi, impossible on square units (W §5). |
| F2 8/131, 8/241 | W §18 uses the 2-by-2 shear steps and p ≡ 1 mod 8 (not 131); no extra even multiplier for 8 at 241. |
| F3 4545 | Not prime; the score is not a Type II decoder alone (W §18 reports the I peak at 41). |
| F4 14 ★ misses, 3361 | Both I and II allowed. Not asserting ★, `II₁`, or a prime-modulus certificate. |

## 1. How sparse is the Hardy test before inversion?

Set `D={1,…,p−1}`; x and y range independently over D. The actual graph is `4xy≡1 (p)`. With W's notation set

    j=J_y(p),  k=J_x(p),  F=x+pk,   E=(4yF−p²−1)/p.

Allow E rational. Let T consist of the pairs satisfying

    H_p(y)=H_p(x)=−1,    j>0,     2j(E+2y−j) ≥ (y+1)².                 (1)

Requiring the second H loses nothing on the graph by W §7. Hence a graph hit in T is sufficient for ES by W §18.

**Lemma.** For `Y≤p` one has `∑_{y∈D, Y≤y<2Y}|J_y(p)| ≤ Y p^{o(1)}`. Consequently `|T|≤p^{1+o(1)}`.

Indeed `J_y(p)=−∑_{1≤b<y}(−1)^floor(pb/(2y))`. Expand the sign function on residues mod `4y`, taking values +1 on `[0,2y)` and −1 elsewhere. Its mean is zero, and coefficients on positive or negative frequency h with `1≤|h|≤2y` are `O(1/|h|)` by the geometric series. Summing over b costs `O(Y/r)` with `r=|hp|_{4y}` the least absolute residue, `1≤r≤2y` since `(p,4y)=1`. For fixed positive h and r, each such y divides `hp±r`, of size `O(p²)`. If `hp=r` then h=1 since `r≤2y<2p`, and `4y | hp−r=0` gives no bound. In **this** case sum directly: `O(Y/p)` per y for h=1, hence `O(Y)` total. For all other cases use the elementary divisor bound then sum `O(Y/(hr))` over `1≤h,r≤4Y`, at cost `Y p^{o(1)}`.

By (1), `4y(k+x/p) ≥ p+1/p+j−2y+(y+1)²/(2j)`. The right side is at least `c(p+y²/j)` for an absolute c>0: reserve `y²/(8j)` and bound `j+3y²/(8j)≥√(3/2)y` with `y<p`. Thus `1+|k| ≫ y/j`. For each y the first moment over x bounds the number of partners by `p^{1+o(1)}j/y`; sum dyadically using the lemma. This uses actual arithmetic of J even though inversion has not yet been imposed.

## 2. A dual obstruction even for sums of low-rank tests

For a prime p, write `P` for uniform product measure on `D²` and `O` for uniform measure on `4xy≡1`. Consider real functions f, required to be nonpositive **everywhere off T**, not necessarily bounded on T. Allow an arbitrary function of x plus an arbitrary function of y for free. Allow an arbitrary finite sum of complex products `a(x)b(y)` beyond these, real in aggregate. For a product with discrete Fourier supports in intervals of lengths `M,N` mod p, charge

    d(M,N) ‖a‖₂ ‖b‖₂,       ‖a‖₂²=p⁻¹∑_{x mod p}|a(x)|²,                (2)

using any extensions at zero. Here `d` is any valid uniform upper bound for the absolute covariance `|(O−P)(a b)|/(‖a‖₂‖b‖₂)` for such intervals, **uniform in their translates**. It can even be the optimum. This permits nuclear norm cost by singular-value decomposition on any such frequency rectangle. A blockwise certificate would be `Pf > total charge`.

**Theorem.** No such certificate exists at large p. More generally the same holds whenever `T⊂D₁×D₂`, with `D_i⊂D`, `|D_i|≤(1−c)|D|`, c fixed positive, and `|T|=o(p^{4/3})`.

*Proof.* First `d(M,N) ≫ √(max(M,N)/p)`. Indeed in discrete additive characters the covariance matrix is the Fourier change of basis of the centered permutation on D multiplied by `p/(p−1)` with zero rows and columns padded at residue 0 in physical space. Its squared Frobenius norm is `(p−2)(p/(p−1))²`. The mean squared Frobenius norm on translated blocks is therefore `≫ MN/p`. Divide by the rank bound `min(M,N)` and take square roots. The same lower bound holds for the common bandwidth version with one frequency interval centered at zero excluding its zero mode and the other allowed to translate: every nonzero frequency row has squared norm `≍1` by Parseval (its restriction to D has mean `−1/(p−1)` and variance `1−1/(p−1)²`). This covers the row restriction of Kim–Lee Prop. 3.3, not just translated boxes.

Delete the mass of each forbidden pair from P. Per deleted unit at `(x,y)` add the laws of `(x,Y)` and `(X,y)` and subtract the law of `(X,Y)`, with X,Y independent uniform on `D∖D₁,D∖D₂` respectively. This keeps both marginals, and gives a probability Q supported off T since the subtraction in the safe rectangle costs only `O_c(ρ)` of each entry, `ρ=|T|/|D|²`. Relative to P the signed change has `L¹` norm `O(ρ)`, `L∞` norm `O_c(1)` and hence `L²` norm `O_c(√ρ)`. For any product in (2), Cauchy and separately the supremum bound from Fourier support give

    |(Q−P)(a b)| ≪_c min(√ρ, ρ√(MN)) ‖a‖₂ ‖b‖₂.

Relative to (2) this is `O_c(√p ρ^{3/4})=o(1)` by taking the geometric mean of the two bounds. So `Qf≤0` implies `Pf≤o(1)·total charge`. For T in §1 the projections lie in the negative Legendre half, by W §5. ∎

**Variation is different.** With fixed `0<θ<1`, one may also allow a product of two bounded functions with variation `≤p^θ` after normalizing each to supremum one, charged the uniform supremum-norm covariance rate for this class. Even the optimal such rate is `≫p^{θ−1}`: take the indicators of `⌊p^θ/3⌋` points and their graph partners, interpolated on the circle. Their covariance is `(1+o(1))⌊p^θ/3⌋/(p−1)`. For T in §1, the change to Q against any such normalized test is `≤4ρ=p^{−1+o(1)}` as an upper bound. This permits mixing these products with the matrix terms (finitely many fixed θ's). Allowing auxiliary residue tests in a uniform class does not decrease its optimal rate. The same argument applies after fixed permutations of the coordinates, e.g. rescaling to `AB≡−1`, if the estimates are taken in those coordinates.

**Comparison (Assessment).** El-Baz–Strömbergsson–Wu, arXiv:2612.39726v1 Thm 1.2, supplies a power saving for the primitive-pair Kloosterman matrix on short translated intervals; at prime modulus only `(0,0)` is removed, with axes handled directly. Kim–Lee, arXiv:2612.32020v1 Prop. 3.3, concerns short frequency support, whereas Thm D (3.6) uses bounded variation with fixed auxiliary level, after Fejér approximation. Neither paper's claims are assumed for this obstruction. Compare `Z60_DYNAMICS.md` §5 Prop. 3 (Fourier ℓ¹ and ★), `notes/z117/CAT4.md` §§2–4,12 (carry polynomials and algebraic decoders). Our dual measure is **not** on the inverse graph. It excludes only the specified blockwise estimates for grid minorants, not graph-specific cancellation, conditioning on exact common H, or finding a different thick set f positive on no false **graph** point.

## 3. Simultaneous positive tails **on** the inverse graph

Here the large terms needed in the score can actually be made to occur together. They come from different lines in the cotangent sum. It is important to bound *all other lines on those same labels*, not just to find the two distinguished ones. Write `χ=(·/p)`.

**Theorem A (PROVED relative to the classical cotangent formula for Dedekind sums, `notes/z115/LADIC.md` §6, W §§5,7,11, Weil and the Katz–Deligne input of `notes/z93/GLUE.md` §13).** Fix `0<η<1/32`, `M=p^{1−η}`. Among the labels with

    m=4y−p ∈ [M,2M],       v=4x−p ∈ [M,2M],       4xy≡1 (p),       χ(y)=−1,

all but a vanishing fraction satisfy simultaneously

    J_y(p) ∼ p/(4m),          J_x(p) ∼ p/(4v),          |H_p(y)|=o(p^η),
    R = J_y(p)(E+2y−J_y(p))/(y+1)² ∼ p/(mv) ≍ p^{−1+2η}.                (3)

There are `∼M²/(32p)` such labels. At `η<1/64` the errors in the first two estimates (additive) and `|H_p(y)|` can all be bounded by `O(log²p)` on a positive proportion. In particular these are polynomial tails of **both** J-values with their signs prescribed, at one specified denominator p. They are not two marginal tail estimates. The restriction `H_p(y)=−1` is **not** obtained (`H_p(y)≡−1 mod 4` is). The exponent of the score can approach `−15/16`, still very far from 0. No claim that these are the maxima, and no implication for ES at this threshold.

### 3.1. A bilinear marked count

This ingredient modifies the shifting argument of `GLUE` §13, (25)–(26). We take the moment of an interval test with the **inverse** interval centered, not the moment of one arbitrary Fourier mode. Centering in the wrong variable could leave purely linear relations among eight distinct shifts. We need the savings from the densities even on repeated shifts. No fixed-denominator limit law or preprint estimate is used.

Let `δ=p^{−η}` with `0<η<1/32`. For intervals I,J in `F_p` of length `O(pδ)` and `c∈F_p^×`, count the pairs of positive integers

    k∈[K,2K),  l∈[L,2L),     k/l∈I,     cl/k∈J               (mod p),

with `p^η ≪ L ≤ K ≤ p/8`, `K L ≪ p`. For any fixed `ε>0` and `V=⌈p^{1/4−3η/2}⌉`, provided `K≥2V`, their number is

    ≪ δ² K L  +  p^ε K L (p V/(K² L))^(1/8).                         (4)

Bounds allow absolute constant factors in the interval lengths and the product condition.

Set `β=|J|/p`, `F(z)=1_I(z)(1_J(c/z)−β)`, with `F(0)=0`. For `(x,y)∈F_p×F_p^×` use the eighth moment

    ∑_{x,y} |∑_{b=1}^V F((x+b)y)|⁸ ≪ p V⁸ log^{16}(2p).               (5)

Indeed, for each tuple let b run over the s distinct shifts with multiplicities `d_b`. Exclude `x=−b`. Expand by normalized additive Fourier series the factors `1_I` and `(1_J−β)^{d_b}`. Each has Fourier ℓ¹ norm `O(log(2p))`, supremum of coefficients `O(δ)`; the latter constant mode vanishes for `d_b=1`. For frequencies `u_b,w_b` respectively the phase is

    y A(x)+B(x)/y,      A(x)=∑ u_b(x+b),     B(x)=c∑ w_b/(x+b).

If just one of A,B vanishes identically, summing over y costs `O(p)` in total including the bounded number of zeros. If `AB` is nonconstant, the cost is `O(p)` by the same input as in (26) of `GLUE` §13: the y-sum off zeros is √p times the normalized rank-two Kloosterman trace at `AB(x)`. The bounded-degree map is separable for large p. Removing finitely many branch values gives a finite étale pullback, so geometric monodromy is still Zariski dense in connected `SL₂`; hence no top cohomology. Rank and conductor are absolutely bounded here (tame map of bounded degree at large p); Deligne and the trace formula give `O(√p)` for the normalized trace sum. This is the untwisted case only. If `AB` is a nonzero constant then B has at most one pole and thus at most one `w_b` is nonzero. All other shifts are repeated, so `s≤4`. This case costs `O(p^{3/2}V⁴)` before the log factors by ordinary Weil, within (5).

Finally if `A=B=0` identically then every shift repeats, all `w_b=0`, and their coefficients cost `O(δ^s)`. The two independent affine sums `∑u_b=∑b u_b=0` fix two frequencies given the others when `s≥2` (one for `s=1`), costing another `O(δ^{min(s,2)})` up to logs. Thus this diagonal costs up to logs

    ≪ p² ∑_{s≤4} V^s δ^{s+min(s,2)} ≪ p² V⁴ δ⁶ ≪ p V⁸,

since `Vδ²≥1`. This proves (5).

For the positive count enlarge the k interval to `[K/2,2K)` and translate by `ab`, with `1≤a≤D=⌊K/(2V)⌋` and `1≤b≤V`: each translated interval covers the original one. There is **no** signed shift error at the endpoints. Split the product of indicators on these larger boxes as `β 1_I + F`. For fixed l the first interval test on `k'/l` has `O(δK)` successes in `[K/2,3K]`: writing `k'=lt−np` for `t∈I` gives `O(1+δL)` choices of n, then `O(K/L)` integers t per n. A cyclic interval can be cut at zero. This proves the main upper bound.

In the F sum put `x=k/a, y=a/l` modulo p for the **unshifted** k. The multiplicity function μ has `∑μ ≪ KLD`, `∑μ² ≪ KLD log(2p)`. Indeed equality of `xy=k/l` for a second pair implies `kl′−k′l=np` for `O(1)` integers n. For each n the second pairs lie on one line with spacing `(k,l)/gcd(k,l)` as a vector, so there are `O(gcd(k,l))` choices. The second a is then fixed by y. Sum gcds by divisors. Apply Hölder to μ and the inner sum of (5), using exponents `3/4,1/8,1/8` on `∑μ,∑μ²` and (5), and divide by `DV`. This gives (4).

### 3.2. Using the marked count on the Hardy sums

Let `S(a)=s(a,p)` be the classical Dedekind sum. By `LADIC` (8) and inversion,

    J_y(p)+y/p−1 = 4S(4y)−2S(2y),     J_x(p)+x/p−1 = 4S(y)−2S(2y),
    2H_p(y)−2 = 4(5S(2y)−2S(y)−2S(4y)).                              (6)

For the last identity use W §11 at `2y` and expand the two factors by `(-1)^a=2(P(a)−2P(a/2))` for least positive unit a, `P(a)=a/p−1/2` on those representatives and division modulo p. This third combination will kill both large terms.

The full box in (3) has the claimed signed count `M²/(32p)+O(1+√p log² p)` by ordinary and quadratically twisted Kloosterman completion: lengths `M/4+O(1)`, Fourier ℓ¹ norms `O(log p)`, sign factor `(1−χ)/2`. No sign is needed on the upper-error counts. For `c=1,2,4` use

    S(cy) = (4p)⁻¹ ∑_{l≡cyk (p)} cot(π k/p) cot(π l/p)

with nonzero centered representatives. Consider the lattice `s≡yr (p)` with coordinates `(r,s)=(ck,l)`. Its two lines

    (4,m),         (v,1)

are distinct; both vectors are primitive in the ordinary integer lattice. Indeed `v y≡1` and m,v are odd. Their contributions in `(k,l)` use precisely the nonzero multiples in the centered box of `(4/c,m)` and `(v,c)`, respectively. On any such line generated by a positive `(a,b)`, one coordinate bounded, the sum equals `p/(12ab)+O(1)` by `cot t=1/t+O(t)` on this range, summing to `(p−1)/(2 max(a,b))` and bounding the remaining inverse-square tail. Hence

    S(cy) = pc/(48m) + p/(12cv) + error.                              (7)

Here and below we estimate the error absolutely **after** singling out both lines.

In the cotangent sum those terms with `|r|` or `|s| > p/16` cost `O(log p)` by the permutation of the two coordinates modulo p. For the other lines, pass to primitive directions `(r,s)` by ordinary gcd (the common divisor is prime to p). The sum of absolute contributions per direction is `O(p/|rs|)`, by summing inverse squares even without retaining `c|r`. Every remaining direction has

    4s≡mr,      4r≡vs   (mod p),     |r|,|s| ≫ p^η.

Indeed equality over the integers in the first or the second congruence would be a distinguished line; otherwise each difference has magnitude at least p.

Group `|r|,|s|` dyadically with larger and smaller scales K,L and write `Z=KL`. If `Z≥p`, there are `O(Z/p)` primitive directions in the box per label. To see it, the rectangle enlarged to contain its negative and zero has area `O(Z)`; triangulate the hull of its lattice points with all points as vertices, using that each triangle has area at least `p/2`. If collinear there is just one primitive direction. This costs `O(log²p)` per label over such boxes.

For `Z<p` count the directions **and** the labels using (4), dropping primitivity. Given a pair, the label is fixed by `y=s/r`; in the reverse orientation `r/s=4x` ranges in `[M,2M]` modulo p. Absorb signs in the intervals. The other interval is a test on the reciprocal up to a constant. For `Z≤p^{1−2η−ξ}` the trivial pair count is enough, where ξ is a sufficiently small fixed positive number. Otherwise `K≥√Z≥2V`. From (4) and `K≥√Z`, for `Z=p^ρ` the upper count is

    ≪ δ² Z + Z p^{ε−b(ρ)},     b(ρ)=(3ρ/2−5/4+3η/2)/8.               (8)

In particular `b(1−η)=1/32`. Choose ξ,ε sufficiently small that `b(1−η−ξ)−ε>η` (and `>2η` if `η<1/64`). The number of labels admitting any such remaining direction with `Z≤p^{1−η−ξ}` is `o(pδ²)` by (8), using that `ρ−b(ρ)` increases, and summing the trivial boxes too. Discard these labels. For `Z>p^{1−η−ξ}`, multiply (8) by `O(p/Z)` and sum. Dividing by the original signed population gives the mean absolute error bound on retained labels

    O((1+p^{2η+ε−b(1−η−ξ)}) log²p) = o(p^η).

Markov and (6)–(7) now give (3), with the smaller-η version by the same argument. In the score `y∼p/4`; the additive corrections of bounded size in `E/(4y)` are negligible, as is `j/y`. ∎

## 4. An exit at the **same test** without exact H

**Theorem B (PROVED relative to W §§5,7,18 and the finite integer check below).** For `p≡1 (24)` prime (includes all hard classes), `1≤y<p`, keep x, j and the score of §1. Then

    χ(y)=−1,      j>0,      R≥57/121                ⇒           ES(p).          (9)

In fact the core of W §18 is necessarily three positive digits and `H_p(y)=−1`. The constant `57/121` is the sharp supremum of R over longer cores under the first two conditions, even with p restricted to `1 mod 840`. Thus the polynomially small score in §3 lacks just a **size** condition in (9), not also an exact lattice equality. A sign-free use of the positive tail without a gap argument would not have justified this change. No assertion about extracting by other means from longer cores.

### 4.1. Core calculation

Set `H=H_p(y)`, so `H≡3 mod 4` by W §5. In the normalized matrix Z of W §18 we now have `α=H−j, β=H, Ω=2H−1`, by W §7. Strip the outer B powers as there. Write the core exponents as `−z₁,…,−z_n` with signs `σ_l=sgn z_l`. Then n is odd, the core lower left is `2y`, and the same multiplication and sign rule as in W (28) give

    H=(1−∑σ_l)/2,     j=H+∑_{odd l} z_l,     ν=H+∑_{even l} z_l,
    E=4yν−tr(core).                                                    (10)

Here ν is a local scalar, **not** the winding. Indeed the outer B exponents sum to ν. The absolute trace is `<4y` by strict growth of the absolute continuants. As in W, with `|z_l|=1+t_l`, t nonnegative, the polynomial y has nonnegative coefficients. For a product of b distinct excesses its coefficient in `2y` is `2^b` times the product of the complementary absolute continuants at unit magnitudes; this follows by diagonal expansion of the tridiagonal determinant. The absolute unit continuant of h letters is at least

    h+1 + 2∑ d(h−d),

the sum over switches after position d inside that string, by the first-difference argument in W §18.

The n=1 case is impossible by H mod 4. For n=3 all signs are positive, with `H=−1`. Write the digits as `u,v,w`. The identity and extraction of W (29) apply unchanged. When `u,w≥2`, `R<(u+w−1)/(uw)`; both ≥4 would give `R<7/16`. Thus one endpoint is 1, 2 or 3. For an endpoint 3, write `p=16tuvw−4(tu+tw+vw)+1`. Since `3|tu+w(t+v)`, either `w=3` and `w|tu`, or `u=3` and `u|w(t+v)`. For 2 use the same test modulo 2 by `p≡1 (8)`. An endpoint 1 is automatic. This gives precisely the two sufficient divisibilities of W §18; their decoding proof does not need `R≥1/2` once one divisibility holds.

### 4.2. Excluding longer cores

If `j>0, R≥57/121`, the strict trace bound implies

    y < C(8ν+12)j,        C=121/114.                                 (11)

In particular the two factors on the right are positive. Dropping the excesses at **negative** positions on that right side only increases it. Write `j₀=(1+∑(-1)^{l−1}σ_l)/2`, the unit value; `ν₀=1−j₀`. The right-side polynomial after dropping has constant `C j₀(20−8j₀)≤12C`. At positive positions it has linear coefficients `C(20−8j₀)` for odd l and `8C j₀` for even l, and mixed coefficients `8C` between opposite parities. The corresponding left mixed coefficients between **any** two positions are at least `2(n−1)` by (10)'s continuant rule. The linear coefficient at l is at least `l(n−l+1)`.

For `n≥13` a switch gives constant ≥`(3n−1)/2`. If there are b switches strictly internal to the two subwords on either side of l, the linear coefficient is at least `l(n−l+1)+2(n−2)b`: a switch in a subword of length h adds at least `2(h−1)(n−h)`. The absolute alternating sum over the two subwords is ≤`b+2`. For `σ_l=1`, therefore, the right linear coefficient is at most `C(20+4b)` on odd l and `C(8+4b)` on even l. This suffices at interior positions (`2(n−1)≥24`) and at either end for `b≥1`. At an end with `b=0` the other subword is constant of even length, `j₀=1`, so `12C<13` suffices. With no switches at all, all negatives give `j≤0`; all positives have `n≡3 mod 8`, `j₀=1`, `y₀=(n+1)/2`. The only possible constant deficit in this range is `n=19`, more than compensated by any one positive excess (linear surplus `≥19−12C`). An all-unit positive string with `n≡3 mod 8` and positive lower left has `p≡−n mod 4y`, `y=(n+1)/2` by multiplication, impossible modulo 8. This handles `n≥13`.

**Short check.** `core_checks()` in `scripts/z120_raretail.py` enumerates exactly `6,28,120,496` sign patterns with `H≡3 mod 4` at `n=5,7,9,11` respectively. At `n=7,9,11` it tests the constant and linear comparisons above (mixed ones already automatic), using exact complementary continuants. The only exceptions are `(+−−−−−−)` and its reverse at 7, and all positives at 11. For those two length-seven patterns and the five length-five patterns with one negative, interpolate

    57(y+1)²−121 j(E+2y−j)

on `{0,1,2}` in each excess, i.e. at most `3⁷` values per pattern. The degree is at most two in each by multiaffinity and disjoint parity supports in (10). All constant coefficients are positive and all coefficients nonnegative: minima `2672,2672` at seven and `0,7520,4000,7520,0` at five in order of negative position. The sixth length-five pattern has `j≤0`.

At eleven all positive, the constant deficit in (11) is `12C−6<7` and each endpoint linear deficit is `12C−11<2`. An interior excess contributes a linear surplus at least `20−12C>7`; coexistence with any endpoint excess is more than paid for by mixed surpluses `≥20−8C>11`. Two endpoint excesses alone also compensate all deficits since their mixed coefficient is ≥20. With just one endpoint excess `t≥1` the exact score is `(t+1)(33+41t)/(7+11t)²`, below the cutoff by `1936t²−176t−1200>0` after clearing denominators. The all-unit case was excluded modulo 8. This proves (9). ∎

**Sharpness (PROVED relative also to Dirichlet).** Use digits `(T,1,1,1,−1)` with `T≡3 mod 210`. Then `y=11T−4`, the top left of the core is `−11`, `j=T−1`, `H=−1`, and

    R = (T−1)(57T−9)/(11T−3)² → 57/121.

Indeed `p≡−11 mod 4y` allows that first column by prepending the required B power; the lift is unique up to a right B power. The congruence is compatible with `p≡1 mod 840` since `(y,210)=1`, and `(11,y)=1`. Take arbitrarily large such primes for each T. These off-peak labels cannot be W §18's `(1,y)` solutions by the equivalence there. This is sharpness for **core selection**, not a negative result on another pair.

**Checks (EVIDENCE for the controls, one engine).** Run `ulimit -v 900000; timeout 60 uv run --offline --no-project python -B scripts/z120_raretail.py`. In addition to the proof checks, direct floor sums on all unit labels give `(passes,peaks)` at threshold (9) of `(5,4)` at 241, `(7,5)` at 409, `(11,9)` at 577, `(4,3)` at 193, `(3,3)` at 3361. No negative labels at 9,25,49,121,625; `(0,0)` at 105 and `(2,2)` at 4545 (no prime theorem invoked there). The script uses no arrays larger than `O(n)` at level n in the controls, and `3⁷` interpolation cells at most for the proof.
