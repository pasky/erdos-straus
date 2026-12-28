# RARETAIL — a fixed-prime test for the short Hardy exit

## 0. Result

Result: At one prime the character-only Hardy score has a sharp long-core cutoff `57/121` sufficient for ES on the hard classes, and a forced lower bound `exp(−O((log²p log log p)^{1/3}))` relative to Dirichlet GRH, **not** the cutoff.  Label: PROVED relative to inputs in §§3–4,6–8; separate §§5,9 CONDITIONAL on (S3).
Scope: Polynomially rare simultaneous tails unconditionally (§3), subpower cost at small nonresidue (§6), one-sided short-core decoding (§4), and scoped tests of possible transfers (§§2,8). No ES or eventual ES proof. ES is OPEN.
Review: cross-model (Opus 5.5, scoped to the sections audited at `4e3cc6b04`: [RARETAIL](../../data/z120/xreview/REVIEW_RARETAIL_OPUS.md)).

> **Erratum (z120, Dec 28):**
>
> * §2 dual obstruction PROVED for the stated grid tests only. In §4 the all-unit positive n=11 and n=19 cores have scores 33/49 and 57/121, but both force p≡5 (8). Thus the sharp long-core assertion and non-strict cutoff need the mod-8 restriction.
> * §5 the per-positive-odd-r term is **2Q/(π² m r²)**, yielding Q/(4m)=y/m as used.
> * §§6–7 use q≪log²p by Ankeny/Bach for the all-prime variant relative to Lean-checked Dirichlet GRH (reported, unrefereed; deduction not formalized). The lower half of (25) also uses §§6–7 (PNT, Erdős–Turán, (22)); §§5,9 remain conditional on S3.

Triage: TARGET (untracked relaxation, FRONTIER §7); BARRIER-SCOPED (§2); METHOD-CX (§8)
STATUS delta: none.

**Read §§4 and 6 first.** For `p≡1 (24)` prime define `R_H` as the maximum of the W §18 score over negative-character unit labels in `[1,p)` with positive J. This is **not** the (★) count. Theorem B: `R_H≥57/121 ⇒ ES(p)`; the exact equality of a second Hardy sum is no longer an additional requirement. Theorem D: at least `≫T/(q log T)` distinct such labels have score `≫log T/T`, where `q≤p^c` is the least nonresidue and `log T=C(log²p log(2q log p))^{1/3}`. Relative to the Dirichlet GRH input in `STATUS.md` §1B this applies at every sufficiently large prime in the class. Theorem A: without a small-nonresidue hypothesis `R_H≫_ε p^{−15/16−ε}`; §5 gives a separate conditional improvement without using GRH. Constants are not computed; no external priority claimed. Theorem D does **not** depend on the conjectural input of C, the preprints, or A's bilinear estimate. Theorem F: for `q=p^{o(1)}` the number of labels at score `≥p^{−β}` is `p^{β+o(1)}` for each sufficiently small fixed `β>0` (upper bound conditional on S3, lower independent of S3).

`W` denotes `notes/z116/WINDSEMI.md`. Work at one prime p ≡ 1 mod 8. No averaging over p for the lower bounds; §8 averages only for a falsifier. First screening (`FRONTIER.md` §§2–4, `notes/z119/SWEEP.md` §3):

| Screen | Where it enters |
|---|---|
| F1 odd squares | `H_p(y)=−1` requires negative Jacobi, impossible on square units (W §5). |
| F2 8/131, 8/241 | W §18 uses the 2-by-2 shear steps and p ≡ 1 mod 8 (not 131); no extra even multiplier for 8 at 241. |
| F3 4545 | Not prime; the score is not a Type II decoder alone (W §18 reports the I peak at 41). |
| F4 14 ★ misses, 3361 | Both I and II allowed. Not asserting ★, `II₁`, or a prime-modulus certificate. |

## 1. How sparse is the Hardy test before inversion?

Set `χ=(·/p)` and `D={1,…,p−1}`; x and y range independently over D. The actual graph is `4xy≡1 (p)`. With W's notation set

    j=J_y(p),  k=J_x(p),  F=x+pk,   E=(4yF−p²−1)/p,    R=j(E+2y−j)/(y+1)².

Allow E rational. Let T consist of the pairs satisfying

    H_p(y)=H_p(x)=−1,    j>0,     2j(E+2y−j) ≥ (y+1)².                 (1)

Requiring the second H loses nothing on the graph by W §7. Hence a graph hit in T is sufficient for ES by W §18.

**Lemma.** For `Y≤p` one has `∑_{y∈D, Y≤y<2Y}|J_y(p)| ≤ Y p^{o(1)}`. Consequently `|T|≤p^{1+o(1)}`.

Indeed `J_y(p)=−∑_{1≤b<y}(−1)^floor(pb/(2y))`. Expand the sign function on residues mod `4y`, taking values +1 on `[0,2y)` and −1 elsewhere. Its mean is zero, and coefficients on positive or negative frequency h with `1≤|h|≤2y` are `O(1/|h|)` by the geometric series. Summing over b costs `O(Y/r)` with `r=|hp|_{4y}` the least absolute residue, `1≤r≤2y` since `(p,4y)=1`. For fixed positive h and r, each such y divides `hp±r`, of size `O(p²)`. If `hp=r` then h=1 since `r≤2y<2p`, and `4y | hp−r=0` gives no bound. In **this** case sum directly: `O(Y/p)` per y for h=1, hence `O(Y)` total. For all other cases use the elementary divisor bound then sum `O(Y/(hr))` over `1≤h,r≤4Y`, at cost `Y p^{o(1)}`.

In fact enlarge T to the grid target `χ(y)=χ(x)=−1, j>0, R≥57/121` of Theorem B. Then `4y(k+x/p) ≥ p+1/p+j−2y+57(y+1)²/(121j)`. The right side is at least `c(p+y²/j)` for an absolute c>0: reserve `y²/(8j)` and use `j+(57/121−1/8)y²/j≥2√(57/121−1/8)y` with `y<p`. Thus `1+|k| ≫ y/j`. For each y the first moment over x bounds the number of partners by `p^{1+o(1)}j/y`; sum dyadically using the lemma. This uses actual arithmetic of J even though inversion has not yet been imposed.

## 2. A dual obstruction even for sums of low-rank tests

For a prime p, write `P` for uniform product measure on `D²` and `O` for uniform measure on `4xy≡1`. Consider real functions f, required to be nonpositive **everywhere off T**, not necessarily bounded on T. Allow an arbitrary function of x plus an arbitrary function of y for free. Allow an arbitrary finite sum of complex products `a(x)b(y)` beyond these, real in aggregate. For a product with discrete Fourier supports in intervals of lengths `M,N` mod p, charge

    d(M,N) ‖a‖₂ ‖b‖₂,       ‖a‖₂²=p⁻¹∑_{x mod p}|a(x)|²,                (2)

using any extensions at zero. Here `d` is any valid uniform upper bound for the absolute covariance `|(O−P)(a b)|/(‖a‖₂‖b‖₂)` for such intervals, **uniform in their translates**. It can even be the optimum. This permits nuclear norm cost by singular-value decomposition on any such frequency rectangle. A blockwise certificate would be `Pf > total charge`.

**Theorem.** No such certificate exists at large p. More generally the same holds whenever `T⊂D₁×D₂`, with `D_i⊂D`, `|D_i|≤(1−c)|D|`, c fixed positive, and `|T|=o(p^{4/3})`.

*Proof.* First `d(M,N) ≫ √(max(M,N)/p)`. Indeed in discrete additive characters the covariance matrix is the Fourier change of basis of the centered permutation on D multiplied by `p/(p−1)` with zero rows and columns padded at residue 0 in physical space. Its squared Frobenius norm is `(p−2)(p/(p−1))²`. The mean squared Frobenius norm on translated blocks is therefore `≫ MN/p`. Divide by the rank bound `min(M,N)` and take square roots. The same lower bound holds for the common bandwidth version with one frequency interval centered at zero excluding its zero mode and the other allowed to translate: every nonzero frequency row has squared norm `≍1` by Parseval (its restriction to D has mean `−1/(p−1)` and variance `1−1/(p−1)²`). This covers the row restriction of Kim–Lee Prop. 3.3, not just translated boxes.

Delete the mass of each forbidden pair from P. Per deleted unit at `(x,y)` add the laws of `(x,Y)` and `(X,y)` and subtract the law of `(X,Y)`, with X,Y independent uniform on `D∖D₁,D∖D₂` respectively. This keeps both marginals, and gives a probability Q supported off T since the subtraction in the safe rectangle costs only `O_c(ρ)` of each entry, `ρ=|T|/|D|²`. Relative to P the signed change has `L¹` norm `O(ρ)`, `L∞` norm `O_c(1)` and hence `L²` norm `O_c(√ρ)`. For any product in (2), Cauchy and separately the supremum bound from Fourier support give

    |(Q−P)(a b)| ≪_c min(√ρ, ρ√(MN)) ‖a‖₂ ‖b‖₂.

Relative to (2) this is `O_c(√p ρ^{3/4})=o(1)` by taking the geometric mean of the two bounds. So `Qf≤0` implies `Pf≤o(1)·total charge`. For either target in §1 the projections lie in the negative Legendre half, by W §5 or the definition. ∎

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

    4s≡mr,      r≡vs   (mod p),     |r|,|s| ≫ p^η.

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

## 5. Converting a conditional **upper** bound into a single-prime **lower** bound

A stronger route uses a different part of the same inverse graph. It does not need Kloosterman estimates or the preprint limit laws. The key is to apply an upper bound for **all numerators** not at p and not to the putative ES solutions, but at many *smaller auxiliary indices times p*, to rule out cancellation by other Hardy frequencies.

Write (S3) for `F₃^±(n)≪_ε n^ε` for every ε, in the notation of `notes/z108/HU.md` §4 Extension S: the total over all nonzero integral numerators of representations at denominator n by three signed unit fractions without a vanishing subsum. This is **CONDITIONAL** on the rational truncated Vojta input and Hu's unrefereed deduction of his Thm 2.2 (`hexagon:2612.02171v1`), with the internal signed extension there; see `STATUS.md` §1B on verification scope. Only (S3) itself is used here.

**Theorem C (CONDITIONAL on S3, relative also to Burgess, Mertens, van der Corput and Erdős–Turán).** For each fixed ε>0, at every sufficiently large prime `p≡1 (8)` there are at least `p^{c(ε)}` labels x in `[1,p)` with `χ(x)=−1`, `J_x(p)>0` and the score of W §18, **at x**, at least `p^{−1/(4√e)−ε}`. The partner `J_y(p)` can simultaneously exceed a fixed positive power of p depending only on ε. Neither `H_p(x)=−1` nor the fixed rate in (9) is asserted.

### 5.1. Dilution bound for the unwanted harmonics

In §§5.1–5.3 take `p^a≤Y≤p^{1/5}` for any fixed small `a>0`, `Δ=p^{−γ}` with `0<γ<a/4`. Allow `Y≤y<4Y` (constant enlargement is harmless). Write

    Q=4y,          m=−p mod Q in [1,Q),        Δ≤m/Q≤2Δ.              (12)

Since `m≡3 (4)`, on this panel

    ∑_y |J_y(p)−y/m| ≪ Y Δ p^{o(1)}.                                 (13)

All subpower notation permits every fixed positive loss exponent. Moreover, for any `1≤T≤Y` the number of these y with some

    1≤r≤Q/2,    1≤|d|≤Q/2,    d≡mr mod Q,    d≠mr,   r|d|≤T

is `≪TΔ p^{o(1)}`. For the latter bound, in fact count all triples `(y,r,d)`.

**Proof.** Put `b=(mr−d)/Q`. For these off-line points b is a positive integer `≤2Δ r+1/2`, hence `≤4Δr`. We have two divisibilities,

    r | Qb+d,              Q | pr+d.

Consequently `Qr | d(d+Qb+pr)` by multiplying and subtracting the `p b Q r` term. Put `U=Qb, V=pr, W₀=d` and `w=d(d+U+V)/(Qr)`. Then

    w/(d² b p) = 1/(UV) + 1/(W₀ U) + 1/(W₀ V).                       (14)

There is no vanishing subsum: `U,V>0`, `U+d=mr>0`, `V+d>0` and `U+V+d>0`. For each fixed b,d the signed ordered denominators recover U,V and hence y,r. Thus (S3) bounds the number for each b,d by `p^{o(1)}`; the denominator `d²bp` has polynomial size. Since `b|d|≤4ΔT` this proves the counting assertion by the elementary hyperbola bound. This use of (S3) is uniform also for `T≤Q²` by the same proof.

For (13), `J_y(p)=∑_{1≤t<y} B(mt)`, where B on residues mod Q is 1 on `[0,Q/2)` and −1 on the other half. Its normalized Fourier coefficient for centered odd r is `4/(Q(1−e(−r/Q)))`, and zero otherwise (`e(z)=exp(2πiz)`). Pair the two signs of r. At `r>0` let d be the centered residue of `mr`; absolute cost per pair after summing t is `O(Q/(r|d|))`. Off the line `d=mr` the sum over the panel is at most

    ≪ Y p^{o(1)} ∑_{b,|d|≤O(Y), b>0, d≠0} Δ/(b|d|) ≪ YΔ p^{o(1)},

by (14). On the line, the leading term per positive odd r is `2Q/(π² m r²)`: the coefficient is `2/(π i r)+O(1/Q)` and the sum over t is `Q(e(d/4)−1)/(2π i d)+O(1)` by the geometric series. Take twice the real part, since d is odd. The total on this line for each y is `y/m+O(log p)` by summing positive odd reciprocal squares through `Q/(2m)` and bounding the tail. There are at most `YΔ p^{o(1)}` labels needed for this last error: in fact for each `m≪YΔ`, `Q|p+m` gives `p^{o(1)}` choices. This proves (13). ∎

### 5.2. Why the score is read at the inverse

Suppose a subpanel of (12) contains `≥YΔ p^{−λ}` distinct y of negative character, with `0<λ<γ/4` fixed. By (13) almost all such y have `J_y(p)∼y/m`. Also, for almost all, `x=(4y)⁻¹ mod p` satisfies `x≥p^{1−γ/2}`. Otherwise `h=(4yx−1)/p ≪ Y p^{−γ/2}` gives an off-line point `r=h,d=1` above since `mh≡1 (Q)` and `m>1`. The count is `≪YΔ p^{−γ/2+o(1)}`.

For the other J-value, uniformly here,

    J_x(p)=p/(4y)+O(Y log p).                                         (15)

For instance apply (6) to `4S(y)−2S(2y)`. The slope `l=cyk` in the centered cotangent sum contributes `p/(12cy)+O(1)` for c=1,2. For all other points `|k|≥p/(2cy)`, so the sum of absolute contributions is `O(Y log p)` by summing `1/|l|`. This gives (15). Now `χ(x)=χ(y)` and `J_x>0`. The score with the roles interchanged satisfies

    R_x = J_x (4x(J_y+y/p)−p−1/p+2x−J_x)/(x+1)²
        ∼ p/(mx) ≥ (1+o(1))/m.                                      (16)

Indeed `xJ_y≫p^{1+γ/2}` dominates the additive terms. Reading instead at y could **cancel** the main term in (15) against `−p`. The switch and the control of small x are essential.

### 5.3. Supply without a least-nonresidue hypothesis

Write `θ=1/(4√e)` with e Euler's number. Choose fixed `κ>0` with `5κ<ε`, `θ+5κ<1/5`. We need a negative population of **positive proportion** somewhere, not just one negative integer. Here are details (compare `notes/z93/GLUE.md` §9.3). Put `N=p^{θ+3κ}`, `N₀=p^{θ+κ}`. The negative primes ℓ through `N₀` have reciprocal mass `≫_κ 1`. Indeed Burgess gives `(1/2+o(1))p^β` negative integers through `p^β` at any fixed `β>1/4` sufficiently close to `1/4`. Removing multiples of primes above `N₀` costs at most `(log(β/(θ+κ))+o(1))p^β` by Mertens, strictly less. Every remaining negative has some negative prime factor.

It follows that there is a dyadic interval of scale `p^κ≪A≤N` with `≫_κ A` negative integers. If not, along a sequence all such intervals have `o(A)` negatives uniformly. On the interval `(N/2,N]`, for every negative `ℓ≤N₀`, the multiples `ℓn` with n positive in character comprise `(1/2+o(1))N/ℓ` integers by the interval assumption (`N/ℓ≥p^{2κ}`). Each is negative. With `w` counting distinct such prime factors and H their reciprocal mass, one gets `∑_{χ(j)=−1, j≤N} w(j) ≫ NH`, already on the top half, and `∑_{j≤N} w(j)²≤N(H+H²)`. Cauchy contradicts the top-half assumption. Intervals may here have arbitrary real starting point and ratio 2, or be covered by a bounded number of dyadic pieces, truncated to `[1,N]`.

A dyadic interval `p^{κ/4}≪B≤p^κ` has `≫B` positive-character integers: the harmonic mass of positives to `p^κ` is at least `(1/2+o(1))κ log p` by `1*χ≥0` (sum that convolution and remove floor errors), so discard through `p^{κ/4}` and pigeonhole. Form products y of negative integers in the A interval with positives in the B interval, so `Y=AB≤p^{θ+4κ}` and `Y≤y≤4Y`. With multiplicities, fractions `p/(4y)` have normalized discrepancy `O(p^{−c})` for some `c=c(κ)>0` even on these two sign lists. Indeed for `1≤h≤p^{κ/8}` use Cauchy on the A variable, removing its bounded weight, and open the square in the B variable. The diagonal is negligible by the B length; each off-diagonal phase in the A variable z is

    h p (1/b−1/b')/(4z),            b≠b' in [B,2B].

Its size parameter F is between `≫p/(AB²)` and `O(p^{1+κ/8})`, hence between fixed positive powers of A. This gives a uniform power saving by the differencing argument below. Apply Erdős–Turán, and take `0<γ<min(κ/8,c/2)`. There are `≫YΔ` products with (12) counted with multiplicity; each y occurs at most `p^{o(1)}` times by the divisor bound. Thus §5.2 applies and (16) gives the claimed exponent.

For these reciprocal phases of scale X with `F=X^u`, u bounded above and bounded away from 0, choose the nonnegative integer l nearest to `max(0,u−1)`. Apply l differencings with positive shifts up to `X^τ` for a sufficiently small fixed τ. Then `u−l` lies between a fixed positive number and `3/2`. The second derivative after differencing has size comparable to `F h₁⋯h_l/X^{2+l}` by the repeated integral formula (constant sign, `z≍X`). This is between `X^{−2+c'}` and `X^{−c'}` for fixed `c'>0` on taking τ small enough. The standard second derivative bound `O(X√Λ+1/√Λ)` on any subinterval gives a uniform power saving. Iterate the van der Corput inequality back l times, each time with diagonal cost `O(X^{−τ})` in the normalized square. The orders l are bounded uniformly. ∎

## 6. Eliminating S3 in the small-nonresidue range

**Theorem D (PROVED relative to elementary Hardy/Dedekind identities as in (6), classical Dedekind reciprocity, PNT, Erdős–Turán and the power-sum estimate proved in §7).** Write `L=log p`, let q be the least nonresidue at a prime `p≡1 (8)`. There are absolute constants `C>0, c>0` such that, if `q≤p^c` and p is sufficiently large, put

    T = exp(C (L² log(2qL))^{1/3}).                                   (17)

There are `≫ T/(q log T)` distinct negative-character labels x in `[1,p)` with `J_x(p)>0` and

    R_x ≫ (log T)/T.                                                 (18)

In particular no Vojta or all-numerators input is needed for `R_x≥p^{−o(1)}` when `q=p^{o(1)}`. Relative to the Dirichlet GRH input of `STATUS.md` §1B, `q≪L²` and the score is at least `exp(−O(L^{2/3}(log L)^{1/3}))` at **every** large prime in that class. This is a lower bound for the score in (9), not for the number of hits in (9).

For each fixed ε>0 one can alternatively take `T=p^{ε'}` with fixed `0<ε'<min(ε,1/K₀)` and `q≤p^{c₀(ε)}` for sufficiently small `c₀(ε)>0`. The bound (22) then saves a fixed power `c₁(ε')³`, giving `p^{c₂(ε)}` labels at score `≥p^{−ε}` without S3. This version only needs ordinary fixed-order differencing as at the end of §5.3.

The trick changing §5 is to make the nonresidue switch on the **large cofactor**, not the short axis. Then no mean estimate for J is necessary. Moreover there is an explicit integer h with `h R_x→1` uniformly on the supplied labels; see §6.2 for the exact extraction and what is missing.

### 6.1. Reciprocal arcs and switching

Choose C sufficiently large, then c sufficiently small that `K=L/log T` is always above the large absolute constant of §7; in particular `q≤T`, `q T⁴=o(p)`. For integers `T≤t<2T` consider `p/(4qt)`. Its fractional parts have normalized discrepancy `o(1/(q log T))`. Indeed for `1≤a≤(q log T)²` use §7 with phase `ap/(4qt)`. The saving is `exp(−c₁ log T/K²) = exp(−c₁ C³ log(2qL))`. Choose `c₁ C³>10` and apply Erdős–Turán with that frequency cutoff.

Write `G=log T`. On an arc `[1−2/(qG),1−1/(qG)]` we get `≫T/(qG)` integers t with

    p = 4qt z − m,       4T/G ≤ m ≤ 16T/G.

Use `(u,y)=(qt,z)` or `(t,qz)` according as `χ(z)=−1` or `+1`. In either case `p=4uy−m`, `χ(y)=−1`, `m=o(u)`, `m²=o(y)` and `(u,m)=1`. Also `y=⌈p/(4u)⌉` since `m<4u`. Distinct t give distinct y: the u ranges are disjoint (`q≥3`), and the real numbers `p/(4u)` are separated by more than one throughout this range. Thus also the partner x labels are distinct.

### 6.2. The reciprocal cost and the transfer that is missing

Since `p≡−m mod 4y` we have `J_y(p)=y/m+O(m)`. Indeed in §5.1's wave sum the intervals of constancy give total rounding error `O(m)`, and its integral from 0 to y equals `y/m` since `m≡3 mod 4`. Define

    x=(4y)⁻¹ mod p,      h=(mx−u)/p,      e=(4hy+1)/m.

Here `mx≡u mod p`, `1≤h<m` by `(u,m)=1`, `m>1` and `u<p`. In particular `(h,m)=1`; substitution gives `4xy=pe+1` and `x+h=ue`, so e is a positive integer (or reduce `hp+u=mx` modulo m). Also `χ(x)=χ(y)`. The following identity is exact:

    J_x(p)=u−h/m−4s(y,m)+2s(2y,m) = u+O(m).                          (19)

Indeed in (6) use classical Dedekind reciprocity `s(a,b)+s(b,a)=(a/b+b/a+1/(ab))/12−1/4` first on `S(y), S(2y)` and then on `s(m,y),s(m,2y)` using `p≡−m mod 2y`. This gives

    4S(y)−2S(2y)=(p+m)/(4y)+(1/p+1/m)/(4y)−1−4s(y,m)+2s(2y,m).

Use `x/p=h/m+u/(pm)` and the trivial bound for the short Dedekind sums. Thus `J_x(p)∼u>0`; also `x≥p/m` makes `x J_y(p)≫p y/m²≫p` with the last ratio tending to infinity. Substituting into the score gives, uniformly,

    R_x ∼ 4uy/(mx) ∼ 1/h.                                           (20)

This proves Theorem D. ∎

**Actual extraction (PROVED).** A sufficient condition at any of the supplied labels is

    h | u²y = u(p+m)/4.                                              (21)

Indeed put `g=gcd(x,h)=gcd(u,h)` since `x+h=ue` and `(e,h)=1`. Let `a=x/g`, `b=h/g`. Since `e|x+h` and `(e,g)=1`, `c'=(a+b)/e` is positive integral. Moreover `D=xy/(ab)=g²y/h` is integral **iff** (21), since `(h,g²)=(h,u²)`. Then `4Dabc'=p(a+b)+c'` is W (2) I. Equivalently `(a,b)` gives opposite divisors at the **same** Type I window `e=(4xy−1)/p`. This works for composite h as well: requiring `h|uy` would have been stronger than needed. In particular, at `p≡1 (24)` even `h≤3` always pays, without asymptotics. Indeed `χ(y)=(y/m)` by quadratic reciprocity: on odd factors use `p≡−m mod y`, `m≡3 mod 4`; if y is even then `m≡7 mod 8`. Thus `−1=χ(y)=(−h/m)`, since `4hy≡−1 mod m`, giving `(h/m)=+1`. At h=2 this forces `m≡7 mod 8`, hence `2|uy`; at h=3 it gives `(m/3)=−1`, hence `3|uy`.

**Replay (EVIDENCE).** The §4 script checks (19) by direct integer-scaled Dedekind sums over all unit labels on the same twelve inputs, and checks the Type I equation at every success of (21). In the raw test over all y (not just §6.1's arc), the first unpaid negative h is 4 at each of 193,241,409,577,3361 and 4545. This is a failure of (21), not an obstruction to other solutions.

**Gap.** The arc forces `h≪T/log T`, not (21) nor bounded h. Explicitly `h` is the least positive representative of `−u/p mod m`. The test `h|u(p+m)/4` still requires an *actual divisor* at this tied residue. It is not a matter of making the leading coefficient in (20) larger: if h grows then (20) cannot reach (9). This distinction survives arbitrarily good estimates on the *count* of t in §6.1.

## 7. A uniform reciprocal-phase bound used for the rate in (17)

Here are details to avoid any assumptions on uniformity in a growing exponent-pair order. This is a classical Vinogradov-style argument, no novelty claim. Write `G=log T`, `K=(log p)/G`. Suppose `K≥K₀` for an absolute large constant and `G/(K log(2K))→∞`, as in (17). For `1≤a≤(qG)²`, `log(qG)≤G/20` one has

    T⁻¹ |∑_{T≤t<2T} e(ap/(4qt))| ≤ exp(−c₁ G/K²)                   (22)

for some absolute `c₁>0` and large p, provided `G/K²→∞` (also true in (17)). We may ensure `log(qG)≤G/20` there by the choices of c and C.

### 7.1. Classical power-sum moment with a fixed fractional deficit

Fix `δ₀=10^{-6}`. Let r be even and `log X` sufficiently large compared with `r log(2r)`, X a positive integer. Write `D=r(r+1)/2`. For some even `s≍r²` the number `J_s(X)` of equal sums of like powers 1 through r between two ordered s-tuples in `[1,X]` satisfies

    J_s(X) ≤ exp(O(r³ log(2r))) X^{2s−D+δ₀r²}.                       (23)

All constants here are absolute as the deficit is fixed. Here is a derivation. Start with `J_r≤r! X^r` by Newton's identities, deficit `D−r`. An increment `s→s+r` multiplies the deficit by `1−1/r`. Iterate `⌈Ar⌉` times for sufficiently large absolute A. To justify the increment, use `f(α)=∑_{x≤X}e(∑_{j=1}^r α_j x^j)` with torus integration giving `J_v=∫|f|^{2v}`. Put `v=s+r`. Tuples with repeated entries among the first r on the first side contribute at most `r² X J_v^{1−1/v}`: for each equality use `|f(2α)|≤X` then Hölder. If this exceeds half of `J_v`, then `J_v≤(2r² X)^v`, already sufficient (the target exponent is ≥v by induction, since each deficit drop is ≤D/r≤r).

Otherwise, for tuples with r distinct entries, there is a prime ℓ in `[X^{1/r},2X^{1/r}]` where those entries are distinct modulo ℓ. Use a list of `O(r³)` primes by PNT: their pair-difference product has at most `r·binom(r,2)` such prime divisors. For each ℓ write `f_good` for `f^r` restricted to distinct residues. By Cauchy applied to `∫ f_good f^s conjugate(f^v)` the required `J_v` is bounded by `O(r⁶)` times the largest `∫|f_good|² |f|^{2s}`. Splitting f into residue classes w modulo ℓ and applying Hölder bounds this by `ℓ^{2s}` times the maximum such integral with the **last** 2s variables restricted to one residue w.

Translate by w. For fixed first r variables the r on the opposite side have specified power sums modulo `ℓ^j` for each j. There are `ℓ^{r(r−1)/2}` choices to complete these sums modulo `ℓ^r`. Each completion gives at most `r!` residue vectors: Newton modulo `ℓ>r` and unique successive lifts by the invertible Jacobian (Vandermonde times `r!`). Each vector gives at most one actual tuple since `ℓ^r≥X`. The remaining variables, scaled by ℓ after translation, have prescribed power-sum differences, giving at most `J_s(⌈X/ℓ⌉)` by the absolute integral bound (include zero by translating the common interval). Hence

    J_v(X) ≪ r⁶ r! ℓ^{2s+r(r−1)/2} X^r J_s(⌈X/ℓ⌉).

Substitution gives the stated deficit update; enlarging ℓ or rounding by factors ≤2 costs `exp(O_A(r²))` per step. Across the recursion the log scale remains at least `(1−1/r)^{⌈Ar⌉} log X−O_A(r)`, enough for the prime choices if the initial constant is large. This proves (23).

### 7.2. Double shifts and the tensor bound

Set `W=⌊T^{1/10}⌋` (local to this section), `r=2⌈K⌉`, s from (23) at X=W. Translate t by `uv`, `1≤u,v≤W`, and average, paying `O(W²/T)` in (22) by endpoints. At any one t, write `F=ap/(4qt)`. Taylor expansion in `uv/t` gives nonconstant coefficients `α_j=F(−1/t)^j`, `1≤j≤r`, at error `O(F(W²/T)^{r+1})≪p^{−1/3}`. There are at least `K/50` integer j in `[1.08K,1.12K]`; for them

    W^{−3j/2} ≤ |α_j| ≤ W^{−j/2}

since `log F/G=K−1+O(1/4)` and `log t/G=1+O(1/G)`. Here and below `K₀` may be increased by an absolute amount.

Let `S=W⁻²∑_{u,v}e(∑_j α_j u^j v^j)`. Let `R(n)` count ordered s-tuples of integers in `[1,W]` with power-sum vector n using signs plus on the first half, minus on the last. Then `∑R=W^s`, `∑R²=J_s(W)`. Hölder first in v, expanding the even power in u, and then Hölder with weight R and expansion in v, give

    |S|^{s²} ≤ W^{−2s} ∑_{n,m} R(n)R(m)e(∑_j α_j n_j m_j).

The matrix on the right is a tensor product over the coordinate boxes `|n_j|,|m_j|≤N_j=sW^j`. For a selected j write `N=N_j`, `α=|α_j|`. Its factor has operator norm squared

    ≪ ∑_{|h|≤2N} min(N,1/‖hα‖) ≪ (1+Nα)(N+α⁻¹ log(2N)),

by Schur on the Gram matrix and grouping into runs between consecutive integers in `hα`. Thus the norm is `≪ N W^{−j/6}`; here logarithms are absorbed since `log W/(r log(2r))→∞`. At other j use `3N_j`. The total norm is at most

    (O(s))^r W^{D−K²/300}.

Indeed the selected j contribute at least `K²/300` in the exponent saved. Combining with (23) yields `|S|^{s²}≤W^{−c₂ K²}` for some absolute `c₂>0`: `δ₀ r²` is strictly smaller than `K²/300`, and `O(r³ log(2r))=o(K² log W)`. Taking roots proves (22), including the smaller Taylor and translation errors. ∎

## 8. Stress test: full supply on a thinner arc, no direct payments

**Theorem E (PROVED relative to §7, Erdős–Turán and fixed-progression PNT).** Fix A>0. Write `L=log X`, take `T=exp(C(L² log L)^{1/3})` with C sufficiently large depending on A, and `B=A+10`. Run the following variant of §6 simultaneously for all primes `p≡1 (840)` in `(X,2X]` and any negative prime `q≤L²`, including the least one if in range. Use just

    T ≤ t < T(1+L^{−B}),

and keep the same arc `[1−2/(q log T),1−1/(q log T)]`. For **each** such p and q there are `≫ T/(q L^B log T)` negative-character labels with both J tails and (20) as before. Yet at all but `o(X/log X)` such p, simultaneously for *all* these q, **none** of those supplied labels has `h≤L^A` or satisfies (21). This is nonvacuous even at fixed least nonresidue 11: take a reduced subprogression imposing a nonsquare at 11. There is no assertion of failure for the original longer interval of t, every arc, or other ES decoders.

**Proof.** The pointwise double-shift estimate of §7 works unchanged over this shorter t interval: the shift endpoint loss relative to the shorter length is `O(L^B T^{−4/5})`; the inner estimate was uniform for each t. Increasing C gives the needed logarithmic savings in Erdős–Turán. The parameter `log p` differs from L by `O(1)`. This proves the claimed supply.

For the negative test, count even integers **and** odd integers in the input interval satisfying the necessary residue conditions for the prime outputs. For fixed `q,t`, take `u=t` or `qt`, `4T/log T≤m≤16T/log T` odd with `(m,u)=1`, `1≤h<m`, `(h,m)=1`. We need

    p≡−m (4u),     hp≡−u (m).

Adding (21) replaces u in the first modulus by `u h/gcd(h,u²)`. Thus for the small h test the population is `O(X/(um)+1)` per choice, and for (21) it is `O(X gcd(u²,h)/(u h m)+1)`. The +1 terms summed over all choices cost `X^{o(1)}`. Sum `1/m` over the indicated band at bounded cost. For h up to `L^A` the count per q after summing t is `O(X L^{A−B})` apart from those +1 terms. For (21) use `∑_{h≤16T} gcd(u²,h)/h ≪ τ(u²) log T` by summing divisors, `τ(u²)≤3τ(t²)≤3d₃(t)`, and `∑_t d₃(t)≪T L^{−B} log² T` on this interval. Indeed order the three factors, fix the smaller two of product `≪T^{2/3}` and sum the interval bound on the largest; rounding costs `O(T^{2/3} log T)`. The count per q is thus `O(X L^{−B} log³ T)`. Even summing over `L²` choices proves the theorem. Only this test of a *transfer*, not any positive lower bound above, averaged over the input. ∎

**Where the live gap is (Assessment).** The most concrete next target from §6 is (21) on a family allowing many log scales of `t` **and** `m`, not just arbitrarily good decorrelation of a single inverse arc. For fixed `u` the exact lines to keep in an amplification are `p≡−m mod (4u h/gcd(h,u²))`, `p≡−u/h mod m`, with `h<m`. The sign switch gives no control over this last residue. At `m≪u` and `m²≪y` the two large Hardy values have already become automatic. An extraction should therefore use information *besides* the large values and their number; even `p^{o(1)}` genuinely distinct simultaneous returns with the correct sign and both tails can miss (21) together by Theorem E. Nothing here proves that a single hit at fixed rate is forced.

## 9. The conditional tail order on power scales

**Theorem F (CONDITIONAL on S3 of §5; otherwise classical Dedekind identities as in §§3,6).** At a single prime `p≡1 (8)` the score on the inverse graph satisfies

    ∑_{1≤y<p} |R_y| ≪ p^{o(1)},                                      (24)

where `R_y` denotes the raw formula of §1 evaluated at y, **without** any sign or H cut. Consequently, if `q=p^{o(1)}`, for any fixed sufficiently small `β>0`,

    #{y : χ(y)=−1, J_y(p)>0, R_y≥p^{−β}} = p^{β+o(1)}.                (25)

Indeed the upper bound follows by Markov. For the lower bound take `T=p^β` in §6; (22) then saves a fixed power while `q log T=p^{o(1)}`. The lower bound in (25) itself does not use S3. The match in exponents does **not** extend to a positive count at β=0.

**Proof of (24).** Write `J=J_y(p)`, `C_y=E/(4y)` for E of §1. Dedekind reciprocity in (6) gives the correction on precisely the **moving modulus**:

    C_y = 1/2 + 2s(p,2y) − 4s(p,y).                                 (26)

Since `|J|≤y`, it suffices to bound `∑ |J|(1+|C_y|)/y` by `p^{o(1)}`. Set `n=2y` (thus §5.1's Q is `2n`). As in §5.1 the Fourier expansion of J, pairing frequency signs, has summands bounded by `O(y/(r|d|))` for

    1≤r≤n odd,     d≡p r mod 2n,      1≤|d|≤n.

In particular d is odd. Using the centered cotangent formula at n and n/2,

    C_y−1/2 = (2n)⁻¹ ∑_{e≡ps (n)} (1−4·1_{2|s}) cot(πs/n) cot(πe/n),

where s,e are nonzero centered representatives. This follows by doubling both indices in the sum at n/2. We can take s positive with a factor two (half-period terms vanish). Absolute cost per term is `O(y/(s|e|))`.

For either expansion the first absolute moment divided by y and summed over y is `p^{o(1)}` even using these individual bounds: each pair of indices restricts n to divisors of `pr−d` or `ps−e`, and summing the reciprocal products costs logarithms. The only possible zero of a difference is `r=1,d=p`, costing `O(1)` in total after division by y. For the product estimate also set aside J terms with `|d|≥p/2`: these total `O(log p)` at each y and so are handled by the first moment for `C_y`. Now both `|d|,|e|<p`.

*Same line.* Fix a J frequency `(r,d)`. Do **not** take absolute values yet on the C terms on that line in the lattice `b≡pa (n)`. Its generator `(a,b)` with `a>0` has both coordinates odd since `(r,d)` is an integer multiple of it. All the parallel C terms correspond to positive multiples j up to `n/(2 max(a,|b|))` (including zero-weight boundary terms). Their total is `O(1)` because

    ∑_{j≥1} (1−4·1_{2|j})/j² = 0.

In detail, replace each cotangent by its reciprocal argument. With `M=max(a,|b|)` the omitted inverse-square tail costs `O(M/|ab|)` after multiplication by the prefactor `O(n/|ab|)`. The Taylor errors summed through the cutoff cost `O((a/|b|+|b|/a)/M)`. Both are bounded absolutely, also for an empty range. Thus the same-line terms cost only the first moment of J. This cancellation avoids paying a large square of a single cusp peak.

*Distinct lines.* Let `s d−r e=k n` with k nonzero. Exchange the frequency pairs if necessary so `|s d|≥|r e|`, retaining `s,r>0`. Both congruences still hold modulo n. Therefore

    d | r e+k n,           n | p r−d.

Multiplying gives `d n | r(p r e+p k n−e d)`. Put

    U=p k n,    V=−e d,    N=p r e,    w=r(N+U+V)/(dn).

We have another all-numerators representation:

    −w/(p² r² e² k) = 1/(UV)+1/(NU)+1/(NV).                          (27)

All relevant sums are nonzero: `N+V=e(pr−d)`, `N+U=p s d`, `N+U+V=d(ps−e)`; `U+V≠0` since p divides U and not V. For fixed r,e,k the signed ordered denominators recover U,V and hence n,d,s. Thus only `p^{o(1)}` terms occur by S3 (polynomial-sized denominator; change the numerator sign if k is negative). But each costs, after dividing by y,

    O(y/(r |d| s |e|)) = O(1/(r |e| |k|))

as `s|d|≥|k| n/2`. Sum harmonically in the three fixed indices, allowing the two orientations. This proves (24). ∎
