# z120 REGULATOR — a sharp height window that does select integral positive words

## §0

Result: A weighted pencil gives a sharp additive and, with pinning, fixed-relative regulator test for odd-C (★); there is an independent rational direction at every large prime 1 mod 4 but on a different specialization, at up to twice the leading target height.   Label: PROVED rel. inputs below; analytic substitutions in §§6,14 CONDITIONAL as there.
Scope: Pointwise selector, not pointwise supply **at the required cost**. Lower edge approached at almost all primes 1 mod 8 (constructed from words, §8); opposite sign attains the upper edge at odd squares (§7). In rank two the Γ test uses the full subgroup regulator; in higher rank the naive Hermite test is often vacuous (§6). No ES proof or disproof, no external priority claim.
Review: cross-model (Opus 5.5, scoped to the sections audited at `4e3cc6b04`: [REGULATOR](../../data/z120/xreview/REVIEW_REGULATOR_OPUS.md), [REGULATORB](../../data/z120/xreview/REVIEW_REGULATORB_OPUS.md)).

> **Erratum (z120, Dec 28):**
>
> * §§3,10: **x(4P)=1/m²−2k−kt/m**, not 1/m²−2k−k²t/m. The tangent at 2P has slope λ=1/m−kt; use λ²+ktλ−2k. At ℓ|k it is still a unit if ℓ∤m, otherwise has pole order 2 ord_ℓ m.
> * In §3 at ℓ|N use F_y(2P)=k²m when ℓ∤m and F_x(2P)=k²(ktm−1) otherwise, for F=left minus right of (1). For affine duplication, D=F_y² and T=F_x²−kt F_x F_y−(2k+2x)F_y² on the curve by tangent substitution, valid integrally. Thus T,D cannot both vanish at smooth reduction. These corrections preserve the local table.
> * Theorem A has **no effective onset**: retain the O(1/log m) projection correction; see the review's numerical caution at the §9 square, not a uniform finite cutoff. In §8 allow conditioning modulo any fixed integer supported on the excluded small primes, including powers; use Jarník for the convex arc bound.
> * §2 parity: the expression would be 0 mod 4 but equals m≡2 mod 4, a contradiction.
> * §13’s O(P^.995) proof as printed uses s=s₀, which holds for Theorem F. For arbitrary words (3) on G’s block, u+v<t would give kuvw≪P^(.256+3·.243)=o(P), impossible. Hence w≥(u+v)/2 and kuv(u+v)≪P. Order u≤v, sum v≪(P/(ku))^(1/2) up to u≪(P/k)^(1/3) to obtain O((P/k)^(2/3)) pairs. Summing over k,t gives O(P^(.256+.243+.496)) as claimed.
> * Include the fixed-AP PNT in E and Erdős–Turán and the k-th derivative test in G. Treat (29) as conditional on elliptic RH in addition to the classical explicit formula, modularity and Hasse; no elliptic RH input to (28).

Triage: TARGET (pointwise selection; §6 scoped barrier to one way of supplying it)
STATUS delta: none

Inputs: standard elliptic-curve group and nonsingular reduction, Mordell–Weil, canonical height for `2[O]` and its local parallelogram law; §6 also elementary lattice geometry (and, for a scale comparison, the usual component bounds from Tate's algorithm); §8 PNT in fixed progressions and Brun–Titchmarsh; §8.1 separately standard Kodaira fibres and Shioda’s height, rank and discriminant formulas for rational elliptic surfaces. No 387 claim is needed for the height theorems. §9 exact finite checks, author Python implementation, independent numerical controls in the review. Second author pass §§10–14: two squares, standard multiplicative local heights, divisor bound and quadratic ideal theory, van der Corput, lower linear sieve, Kummer theory, with separate analytic hypotheses in §14.

**Screen before transfer** (`../../FRONTIER.md` §§2–4). Stay at fixed n in the selector (§§2–6); §7 varies it for a falsifier. The family of fibres grows with n. No averaging, reflection, reduction to a fixed finite menu, or counting rational points as words in the selector. The class to be forced is an actual divisor `4uC−1` of `4Cn+1`, not just its squareclass. B2 remains in the *supply* of a very small second direction. The density proof (§8) averages the input prime and does not discharge that step.

|Screen|Outcome|
|---|---|
|F1 odd squares|By T1, on these inputs the projected minimum cannot beat the sign threshold β by a fixed amount in the limiting regime. Conversely even an arbitrarily small fixed relaxation above β fails there (§7); this is not just the presence of positive rank.|
|F2 numerator eight|The dyadic calculation forces **odd** C, not even C. At 131 and 241 there are odd-C words but no even-C ones (§9); the test gives no 8/p.|
|F3 composite zeros|At 4545 and all (★) zeros, including 1969, no decoded hit. The selector does not require primality, so the implication to a height exclusion is also valid on composite zeros in range.|
|F4 restricted primes|No hit at any of the fourteen (★) zeros, independently checked here. At 3361 the sole unordered word has `(u,v,C)=(5,34,5)`; the only weights k here are 1 and 5, forcing respectively `t=68,76`, far outside the small scaled interval. Neither absence disproves ES.|

## 1. Which operation from 387?

Source reading, **Assessment**, [openai/math 387](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/docs/387.md), pin `0364b3e06d1c`, cache indices as in `../z119/SWEEP.md` §3. Unrefereed TeX, selected arguments, no kernel or comparator audit. For 386 and the unweighted pencil see `../z113/LIT.md` §4 and `../../data/z113/xreview/REVIEW_LIT.md` §3.2; for the common-support issue see `../z117/MACH386.md` §§4,7.

* `paper4.tex` (Synthetic arithmetic cohomology III), lines 752–812, 865–934, 1047–1101, 1650–1705, 1803–1877: one can kill the finite norms of a lift in a Bloch extension by multiplying the marks sufficiently and rescaling each coordinate by a product of local powers. The resulting block after a real shear gives `(2m)^r R` times the identity-component period, in that paper's notation. This does **not** make a Weierstrass x-coordinate integral: the projection of bounded points onto the local abelian group is *surjective*. The finite-level descent sequence has a Sha term. Instead keep the local components and charge an explicit discrepancy even after projecting off a known rational point.
* `paper5.tex` (strong elliptic BSD), lines 9127–9174, 11032–11125, 12526–12610: the prescribed path concerns the parity projections of the period on a modular curve; the common denominator is for a **quotient** of higher L-values and punctured volumes relative to `y²=x³−x` along a subprogression. Eventual closeness to 1 then forces equality. It is not a bound on the denominator of a rational point. Lines 14377–14465, 14638–14693 give recovery from weighted local counts for a fixed curve (the exponential error constants can depend on the curve) and finite enclosures. The twist moment at 15411ff chooses new discriminants after fixing a form and a splitting modulus, not a second point on a chosen fibre.
* **Useful operation:** lines 14128–14263, the conductor-389 example. Primitive duplication gives a lower bound for heights, and rounding modulo known points puts the saturation problem below a discrete denominator threshold. Here the old point already undercuts every desired word. We must round only along that point. The usual loss of up to one quarter of its height **diverges**, whereas our sign gap is bounded. The local calculation below simultaneously bounds the off-diagonal pairing and detects the denominators. That changes the loss to `o(1)` at the relevant minimum.

## 2. Family and result

Let n be positive odd, `m=2n`, k odd positive squarefree with `k≤m`, t nonnegative divisible by 4, `N=m+t`, `(k,N)=1`. Define

\[
 K=(k^2m)^{1/3},\quad e=k/K^2,\quad \tau=kt/K=t(k/m)^{1/3},
 \qquad A=\log K-\tfrac12\log k=\tfrac13\log m+\tfrac16\log k.
\]

Use the displayed integral equation, not necessarily minimal,

\[
 E:\quad y^2+(ktx-k^2m)y=x(x+k)^2,\qquad P=(-k,0),\quad 2P=(0,k^2m).             \tag{1}
\]

Its discriminant is `−k⁷N²(−16+27km²+18kmt−kt²+k²mt³)`, nonzero in our asymptotic range. At each finite prime l let `E₀(l)` be the subgroup reducing to the nonsingular locus **in (1)**, including the origin. Put

\[
 \Gamma=\{R\in E(\mathbb Q):R\in E_0(l)+\mathbb ZP\text{ at every finite }l\}.
\]

This is finite index: each condition is an open subgroup of the compact local group, trivial at good primes of (1). Allowing the **whole cyclic subgroup** at each place is important. These are subgroup conditions, not tests of integrality in the affine chart.

Write H for canonical height normalized by `H=lim 4^(−j) h(x(2^j R))`, B for its bilinear pairing. In the regime of Theorem A below (large m and small τ), P is primitive in Γ and Γ torsion-free. Use the minimum

\[
 \mu=\min_{R\in\Gamma\setminus\mathbb ZP}
       \left(H(R)-\frac{B(R,P)^2}{H(P)}\right)                       \tag{2}
\]

(infinity for an empty set). Thus `H(P)μ` is the minimum Gram determinant of a pair through P, **ordinary subgroup regulator in rank two**. It is not the full determinant in arbitrary rank.

**Theorem A (pointwise; PROVED).** As `m→∞, τ→0`, uniformly in the parameters,

\[
 H(P)=A/2+o(1),\qquad \mu\ge A+\alpha-o(1),\qquad
 \alpha=\tfrac14\log((9/4)2^{2/3})=0.318257\ldots .
\]

There is an absolute constant `0.360<β<0.410` defined in §4. For **each** `c<β` there are `δ>0, m₀` such that if `0≤τ≤δ, m≥m₀`, then

\[
             \mu\le A+c\quad\Longrightarrow\quad
 n=4uvC-u-v,\qquad C=kw\text{ odd},\quad t=2(u+v-w),\qquad u,v,w\in\mathbb N.       \tag{3}
\]

Indeed every **nonzero** projected vector of squared length `≤A+c` decodes after rounding along P. This is a sufficient test for the (★) line, hence ES(n). The gap above α is real; for instance `c=.35` works asymptotically. Neither a numerical onset nor a claim at equality `c=β` is intended.

**Sharpness and occurrence.** §7 proves that along odd squares, `μ−A→β` is possible. §8 proves that for any fixed `ε>0` and integer `J>0`, at relative density one of primes `p≡1 (8)` there are at least J distinct k with `n=p`, some `0<τ<ε` and `|μ−A−α|<ε`. This last assertion is about two-point regulators, not the distribution of ranks. It also applies on every fixed reduced subprogression of these primes.

**Coordinates.** For `R≠O,±P` the inverse expressions

\[
 b=-\frac{y}{k(x+k)},\qquad a=\frac{y+ktx-k^2m}{k(x+k)},\qquad d=a+b-t
\]

give `x=−k²ab`, `y=k² b(kab−1)`, and

\[
 m=kabd-a-b,\qquad N=d(kab-1),\qquad d=-kN/(x+k),\qquad
 x(R-P)=k^2ad-k,\quad x(R+P)=k^2bd-k.                           \tag{4}
\]

These follow by substitution and the two chord slopes. Conversely any such rational word gives R. Positive integral a,b give `d>0` by N and the nonzero factor. Mixed parity is impossible since m is even. If a,b are odd then `(kab−1)(a+b)−kabt≡0 (4)`, impossible. Thus `a=2u,b=2v,d=2w`; substituting gives (3), and `u+v` is odd, so `w=u+v−t/2` is odd. The word yields denominators `uvC,nvC,nuC`.

## 3. Exact local cost

Use local heights `λ_v` for `2[O]`, normalized to differ from `log|x|_v` by a function tending to zero at O. Thus `H=∑λ_v`, and the local parallelogram identity is

\[
 \lambda_v(R+P)+\lambda_v(R-P)=2\lambda_v(R)+2\lambda_v(P)-2\log|x(R)+k|_v .     \tag{5}
\]

For clarity, these are the homogeneous duplication escape rates at `[x:1]`, **no discriminant constant**. Write `U=X+kZ`. The homogeneous pair is

\[
 T=U\{U(X-kZ)^2+k^3mtUZ^2-2k^4mNZ^3\},\qquad
 D=Z\{4XU^2+(ktX-k^2mZ)^2Z\} .                                 \tag{6}
\]

Iterate the pair, divide log max norm by `4^j` and take the limit. The limit exists by telescoping the bounded one-step error on projective space, uniformly on compact sets of smooth coefficients at infinity; at good finite places primitive vectors stay primitive. Summing gives H by the product formula. Equivalently (5) follows from the usual local Néron identity after normalizing at O. To see the normalization directly: with `D_R=D(x(R),1)`, the duplication rule is `4λ(R)=λ(2R)+log|D_R|`. In the difference of the two sides of (5), doubling both variables multiplies that difference by four, by

`D_{R+P} D_{R−P} (x(R)−x(P))⁸ = D_R² D_P² (x(2R)−x(2P))²`.

This identity follows by substitution or by divisors (`D_R` has order two at each nonzero 2-torsion point, pole six at O; let P tend to O to fix the constant). The difference is bounded: the log poles cancel by the divisor of `x(R)−x(P)` on the product, the two diagonals minus twice the two origin axes. Continuous extension and iteration give (5).

At a finite prime l write `b_l(R)=max(0,−ord_l x(R)/2)`, a nonnegative integer for affine R, and

\[
 \lambda_l(R)=(2b_l(R)-j_l(R))\log l.
\]

Here `j_l=0` on `E₀(l)`. Indeed in (6) at an integral nonsingular point the two values cannot both vanish mod l: D is the square of the y-partial, and when that partial vanishes T is the square of the x-partial. At a pole the normalized first output is a unit. Iterate in the subgroup, taking `[1:0]` at O. Further, `j_l` is constant on each nonidentity coset of `E₀(l)`. For singular reduction R and `S∈E₀(l)` affine one has `log|x(R)−x(S)|_l=2b_l(S) log l` since the singular x has a unique y in the reduced fibre. The parallelogram law implies that `j_l(R+iS)` is affine in i; it is bounded by the escape-rate construction. This argument also works on the nonminimal equation.

The only nontrivial local classes in Γ modulo the indicated nonsingular subgroups occur as follows:

|prime|class, given by a multiple of P modulo `E₀(l)`|`j_l`|
|---|---|---|
|`l∣N`|0, 1 mod 2|`0, ord_l(N)/2`|
|`l∣k`|0, 1, 2, 3 mod 4|`0, 5/4, 1, 5/4`|

Indeed P has singular reduction precisely at `l∣kN`, `D_P=k⁴N²`. At `l∣N` the point 2P is nonsingular (one partial is a unit; see §0 erratum). At `l∣k` the point 2P is singular; `x(4P)=1/m²−2k−kt/m` is a unit or a pole and `D_{2P}=k⁴m²`. The duplication rule gives the table, using `ord_l k=1` in the second row. No condition on the square factors of the rest of the discriminant is needed.

Now consider `F_v=λ_v(R)−(1/2)log|x(R)+k|_v` so `∑F_v=H(R)`. By (5),

\[
 F_v=\tfrac12\lambda_v(R)+\tfrac14(\lambda_v(R+P)+\lambda_v(R-P))-\tfrac12\lambda_v(P).
\]

Put `b₀=b_l(R), b₊=b_l(R+P), b₋=b_l(R−P)`, and set `w_l=b₀+(b₊+b₋)/2` plus, **only at `l∣k`**, the surcharge `(1/2,1/4,0,1/4)` in classes `(0,1,2,3)`. The table gives exactly

\[
 \sum_{l<\infty} F_l=-\tfrac12\log k+W,\qquad W=\sum_l w_l\log l\ge0,
 \qquad |\lambda_l(R+P)-\lambda_l(R-P)|/4\le w_l\log l.           \tag{7}
\]

In particular `W>0` costs at least `min((log 2)/2,(log 3)/4)=(log 3)/4`. This is the reason for the squarefree **weight** k. It permits unbalanced original letters, while making class 2 cheapest simultaneously at its primes.

**Decoding `W=0`.** All three x-coordinates in (4) are integral. Away from k, `d(d+t)` and `ab` are integral by (4), hence successively d, `a+b`, a and b are locally integral. At `l∣k`, `R=2P+S` with `S∈E₀(l)`. If `S=O` then `x(R)=0`; otherwise `x(S)=X` is a unit or a pole, and the chord formula gives

\[
 x(R)=k^2\{X-m y(S)-kmtX+k^2m^2\}/X^2.
\]

In both cases `ord_l x(R)≥2` (at a pole `ord_l y(S)=3 ord_l X/2`). Thus `ord_l(x+k)=1`, so `ab` and d are again integral there. This proves integrality, not the sign.

## 4. A real sign gap

Scale x by `K²` and y by `K³`. In `z=x/K²` the equation is `Y²+(τz−1)Y=z(z+e)²`. Denote the normalized real local height on this model by `L(z)`, and put

\[
        f(z)=L(z)-\tfrac12\log|z+e|.
\]

Scaling adds `2 log K` to L to recover `λ∞`; this also follows from (6). In particular (7) gives the **exact** identity

\[
                 H(R)=A+f(z)+W.                                     \tag{8}
\]

`L(z)−log⁺|z|` is bounded and jointly continuous on the real projective line and a compact smooth neighborhood of the limiting coefficients, by the uniformly convergent duplication series. Thus f diverges uniformly at its two ends `z=−e,∞`. As `(e,τ)→(0,0)` the limiting real domain is `z≥−r`, `r=2^(−2/3)`, and the limiting duplication pair is

\[
          T_0=X^4-2XZ^3,\qquad D_0=4X^3Z+Z^4.
\]

Write `L₀,f₀` for the limiting functions. The constant in (3) is

\[
        \beta=\min_{z>0} f_0(z).
\]

Here are details separating the two sides. On the max-norm unit sphere the norm of the last pair is in `[.7,5]`: for `|z|≤.36` use D, for `−1≤z≤−.36` use T, for `0≤z≤4` use D, and outside these ranges use T, normalizing by `max(1,|z|)^4`. Consequently

\[
 \log^+|z|+\tfrac13\log .7\le L_0(z)\le \log^+|z|+\tfrac13\log 5.
\]

For `z>0` the first D gives `f₀(z)≥(1/4)log(4z+z⁻²)+(1/12)log .7≥(1/4)log(3·2^(2/3))+(1/12)log .7>.360`. Four iterations at `[1:1]` give max norm `1227588382309992082193117593325144025925623251`, so `β≤L₀(1)≤(log(max norm)+(log 5)/3)/256<.410`.

For `z=−v`, `0<v<r`, the first T gives

\[
 f_0(-v)=\tfrac14\log(v^2+2/v)+\tfrac14\{L_0(Z)-\log Z\},
 \qquad Z=(v^4+2v)/(1-4v^3)>0.
\]

The braces are nonnegative. In fact for `Z>0` they are at least `.15/max(1,Z)²`. For `0<Z≤3` use `(1/4)log(4/Z+Z⁻⁴)+(1/12)log .7` and split at `1,1.5,2,3`. For `Z>3` apply the bound recursively at `Z'=(Z⁴−2Z)/(4Z³+1)<Z/4`. The new lower bound is at least

\[
 \tfrac14\log(1-2/Z^3)+\tfrac14\frac{9\cdot .15}{Z^2}
 \ge -\frac{.54}{Z^3}+\frac{.3375}{Z^2}\ge\frac{.15}{Z^2}.
\]

The recursion terminates. Since `v²+2/v` decreases up to r and the first double of `−r` is the origin, the negative-side minimum is exactly `α=f₀(−r)`.

Compactness now gives `f≥α−o(1)` on the whole real domain, `f≥β−o(1)` on `z≥0`. Indeed any sequence with f bounded above stays away from both ends, and any limiting z satisfies the limiting real inequality. Also `L(−e)=o(1)` because the limiting pair sends `[0:1]` to itself. Combining this with the finite table,

\[
 H(P)=2\log K+L(-e)-\tfrac12\log N-\tfrac54\log k
      = A/2+L(-e)-\tfrac12\log(N/m)=A/2+o(1).                   \tag{9}
\]

All the `o(1)` terms here and in §5 refer to `m→∞, τ→0`, enough for the asserted uniform small fixed δ by contradiction.

## 5. Rounding off the old section, without losing the sign gap

By (8)–(9) P has positive height, Γ is torsion-free and P is primitive there: every point except `O,±P` has height `≥A+α−o(1)`. The orthogonal projection away from P of Γ is a lattice in the complementary span (extend P to a basis). For a nonzero projected vector of squared length x write R for a lift minimizing H, and `b=|B(R,P)|`. Then

\[
      b\le H(P)/2,\qquad H(R)=x+b^2/H(P)\le x+b/2.
\]

The essential saving comes from **the same weights as in (7)**. At infinity,

\[
 |\lambda_\infty(R+P)-\lambda_\infty(R-P)|/4\le f(z)+O(1).
\]

Indeed the scaling constants cancel on the left. On the scaled model use (5) in the form `f=L(R)/2+(L(R+P)+L(R−P))/4−L(P)/2`; every L is bounded below uniformly and `L(P)=O(1)`. Together with the finite estimate this gives

\[
        b\le H(R)-A+O(1),\qquad b\le 2(x-A)+O(1).                \tag{10}
\]

Thus if `x≤A+O(1)`, then `H(R)=x+o(1)`, not merely `≤x+H(P)/4`. This proves the claimed lower bound for μ. If `x≤A+c`, `c<β`, then `W=0` by (8) since `α+(log 3)/4>β`, and `z<0` by §4. The integral a,b of §3 have `ab>0` and `d=N/(kab−1)>0` (the denominator cannot vanish). As `t≥0` they have positive sum. This proves Theorem A.

## 6. What strong BSD would have to supply; a rank obstruction

Write `r_E=rank Γ`, `h=H(P)` and `I=[E(ℚ)/tors : image Γ]`. Write `D_Γ` for the Gram determinant of Γ in the H normalization, and `T=|E(ℚ)_tors|`. For `r_E=2` we have `D_Γ=h μ`. Thus **conditional on the 387 leading coefficient formula** (`paper5.tex:178–205`), the test (3) in rank two is exactly

\[
   \frac{I^2 T^2 L^{(2)}(E,1)}{2\Omega_E\,\#\mathrm{Sha}\prod_l c_l}
                      \le h(A+c),                                      \tag{11}
\]

where the period and Tamagawa numbers use a minimal equation. In particular this implication does not need finding a second point given the inequality. A point-free but stronger bound can use `#Sha≥1` and replace I above by the product of `[E(ℚ_l):E₀(l)+ℤP]`, by the localization map. The full determinant and subgroup determinant must not be interchanged. It is the **leading-coefficient** identity, not merely equality of algebraic and analytic rank, that identifies the left side in (11) with `I² Reg_E`. There is no claim of an independent proof of 387.

**Scale (Assessment with elementary bound).** Even on the minimal displayed subfamily the stronger test with `#Sha` replaced by 1 requires `L''(E,1)/2 ≪ K⁻¹ m^{o(1)}`: the real volume is `O(1/K)` by scaling near the smooth limiting equation, `∏c_l=m^{o(1)}` by `c_l≤4+ord_l Δ` and the divisor bound on the polynomially bounded discriminant. The conductor bound at `paper5.tex:14149–14191` alone is not near this; the weighted product at 14377ff recovers the leading coefficient, not such an upper tail over the fibres of one n. With the actual Sha and I one needs a very different comparison: for a rank-two fibre (11) has a lower floor `h(A+α−o(1))` by §5. It is the **additive** closeness of the normalized regulator to that floor that matters.

**A second-direction gap (PROVED).** Suppose the projected rank `j=r_E−1≥2` and let `μ₁=μ, μ₂` be its first two *squared* successive minima. Uniformly as above,

\[
      \mu_1+\mu_2\ \ge\ 2A+\tfrac1{48}\log(k^4/m)-O(1).           \tag{12}
\]

In particular at `k≥m^{1/4+ε}` for fixed ε, no higher-rank test relying only on the ordinary Hermite upper bound for μ can reach (3) for all sufficiently large m in this regime. This does **not** preclude (3) from the actual projected minimum.

*Proof.* Take two independent projections, lift by rounding as above and put `s_i=a_i+b_i`, `f_i,W_i` as in (8). Then `s₁≠s₂`: equal s fixes nonzero `d=s−t` and `ab` by (4), hence the points coincide up to inversion. Equation (4) and the uniform lower bound for L give

\[
 |s_i|\ll (m/k)^{1/3}\exp(2f_i),\qquad \operatorname{den}(s_i)\le\exp(4W_i).
\]

For the second assertion, `s_i(s_i−t)=(x(R_i+P)+x(R_i−P)+2k)/k²`. Each denominator exponent of s is therefore at most `max(b₊,b₋)+ord_l k`. At `l∣k` in class 2, `ord_l(x+k)=1` by §3 regardless of other denominators, and (4) gives `s≡−m mod l` (use `x≡0 mod l²`). At all remaining primes of k the surcharge pays at least `1/4`. This proves the denominator bound. The common class-2 primes have product at least `k exp(−4(W₁+W₂))`, dividing the nonzero cross-multiplied difference. Thus

\[
  \tfrac13\log(k^4/m)\le 2\max f_i+8(W_1+W_2)+O(1)
    \le 16(\mu_1+\mu_2-2A)+O(1)
\]

for lifts realizing the two minima, using `f_i≥0`, (8) and (10). This proves (12).

Let `γ_j` be the optimal Hermite constant in dimension j. The projected Gram determinant is `D_Γ/h`. Compress perpendicular to a shortest direction by the factor `√(μ₁/μ₂)`. The minimum remains μ₁: every nonparallel vector had squared length at least μ₂. Hermite applied to the compressed lattice gives

\[
       \gamma_j(D_\Gamma/h)^{1/j}\ge (\mu_1\mu_2^{j-1})^{1/j}.
\]

For the indicated weights the right side is `≥(1+c_ε)A` with some `c_ε>0`, by (12) and Theorem A. The **left** side is the numerical upper bound one would otherwise try to use to force `μ≤A+c`. The obstruction holds even with perfect knowledge of the determinant, without assuming BSD. ∎

## 7. Sharpness against the odd-square falsifier

First a useful elementary membership check for either sign. Let `u,v,w` be nonzero signed integers, `a=2u,b=2v,d=2w`, `t=2(u+v−w)`, `n=4kuvw−u−v`, satisfying the parameter conditions of §2. Assume

\[
 (k,2uvw)=1,\qquad (2w,4kuv-1)=1,\qquad
 (u-v,\,4kv(w+u)-1)=1.                                        \tag{13}
\]

Then the point of (4) belongs to Γ and `W=0`. Indeed the three x-coordinates are integral. At `l∣k`,

`x(R−2P)=k²(x+my)/x²=(−a+m(kab−1))/(a²b)`

is a unit since `m≡−a−b`; thus the class is 2. At `l∣N=d(kab−1)` with `l∣d`, x is not `−k` mod l so R is nonsingular (the singular point is P reduced). At the other primes of N, `x(R−P)+k=k²ad` is a unit so `R−P` is nonsingular. At `l∤kN`, `x+k` is a unit. The inverse coordinate changes (4) are regular there. Singularity on `kab(a+b−t)−a−b=m` would force `a=b mod l` by subtracting the partials, since d is a unit. The first partial would then require `kb(d+a)=1 mod l`, forbidden by (13) (the prime 2 divides N).

**Theorem B (PROVED).** For every real `z₀>0` there is a sequence of odd squares n with `t=4`, `τ→0`, having a projected vector of squared length `A+f₀(z₀)+o(1)`. In particular `μ−A→β` is attained on a sequence of odd squares. This concerns the *minimum two-point* regulator, not the full rank or regulator of those examples.

*Proof.* Choose `ρ>0` with `ρ(1+ρ)=z₀³`. Let h run through increasing odd primes, choose positive `u∼ρh²` prime to h and put

\[
 v=-u-h^2,\quad w=-h^2-2,\quad M=4uvw>0,\qquad
 k=j(h+Mj/4),\quad n=(h+Mj/2)^2=Mk+h^2.
\]

Here `M/4` is even and `(h,M)=1`. We may choose j odd positive so k is squarefree and (13) holds. At each odd `l∣M`, `k≡hj` is prescribed nonzero; if `l∣w` also avoid `4kuv≡1`, possible since at most one more residue is forbidden. When `l∣u−v` and `l∣M`, coprimality of u,v forces `l∣w` and this same exclusion suffices. For each odd `l∣u−v` outside M choose `j≡l mod l²`; the second factor of k is then a unit because `l∤h` (h divides neither `2u+h²` nor M). At h avoid `j≡0`. This fixes a progression by CRT. Elsewhere at each odd l the two linear factors of k have distinct roots and one deletes only two classes mod `l²`. The density survives since the remaining product of `1−2/l²` is positive: among `j≤X` the discarded tail `l>Y` costs `O(X/Y)+O_{M,h}(√X)` by counting each linear factor up to its square-root bound, with M,h fixed. Thus arbitrarily large such j exist for each h.

Now (13) gives `W=0` and `z=−4uv(k/m)^{2/3}→z₀`, `τ→0`. Equations (8)–(10) (or the first bound of (10) before rounding) give `B(R,P)=O(1)` and projected height `A+f₀(z₀)+o(1)>0`. Choose a minimizer of β. Any subsequence with `μ−A≤β−ε` would yield (★) by Theorem A, impossible at odd squares by T1. In detail, at `n=h₀²`, a putative word gives `D=4uC−1`, `−h₀²≡u mod D`. Every odd divisor of `D+1` is a Jacobi residue modulo D by reciprocity, and if `ord₂ u` is odd then `D≡7 (8)` here since C is odd and u is even. This contradicts `D≡3 (4)`. ∎

The limiting sign price is therefore necessary for an input-blind threshold via this minimum. This does not refute a theorem specific to primes or a theorem using other data. It also shows why the old positive-rank control in `../z113/LIT.md` is too weak a falsifier for this use of 387: even an *independent* direction at the correct leading logarithmic height can be of the wrong sign.

## 8. The lower edge actually occurs at density one of primes

**Theorem C (PROVED rel. PNT in fixed progressions and Brun–Titchmarsh).** The occurrence assertion of §2 holds. One may additionally take `w` prime, `u<v` arbitrarily close in ratio, and `w/(u+v)` arbitrarily close to one from below. In this proof the direction is supplied from a word, **not** by an independent L-value bound. The density statement is not a bound for one specified prime.

Here is the proof; in particular marked factorization of C and the local restrictions in (13) are not assumed equidistributed in an existing word census. Compare the partial-period conditioning idea of `../z80/R_BELOW_619.md` §4.1; the extra factor w on the period needs control of repeated sums.

Fix a small `0<η<.01`, and a large cutoff B (here a number, not the pairing). Work conditionally on either class `p≡1,9 mod 16`, and even on any fixed unit classes modulo all odd primes `l≤B`. First use Haar measure on the profinite units subject to this conditioning, so unconstrained prime coordinates are independent. In each dyad `Y=10^i` (meaning a fixed-ratio scale here), take

\[
 \begin{split}
 &Y<u<(1+η)Y,\quad (1+2η)Y<v<(1+3η)Y,\\
 &(2-2η)Y<w<(2-η)Y,\qquad w\text{ prime}.
 \end{split}
\]

Require `u≡1 (16)`, `v≡6` or `14 (16)` so that `p+u+v≡8 (16)`, and `u≡1,v≡−1` at each odd prime `≤B`. Write `V=v/2`, `s=u+v`, `L=uVw`. Thus `p+s` has exact 2-part 8, and no small odd prime divides `L(v−u)(p+s)`. Keep triples with

\[
 (u,V)=1,\qquad \sum_{l\mid L(v-u),\ l>B}\frac1l\le B^{-1/2}                     \tag{14}
\]

(sums over l in this section use primes). Since `w<s<2w`, w is prime, and the endpoints are coprime of opposite parity, `(s,L)=1`. The basic atom is

\[
                    p\equiv-s\pmod L,
 \qquad \Pr(\text{atom})=1/\varphi(L),\quad k=(p+s)/(8L) .      \tag{15}
\]

The last expression is interpreted prime by prime on the atom. In particular k is odd. Each successful integer specialization will give `p=4kuvw−u−v`.

Let `M_Y` be the sum of atom probabilities. Then `M_Y ≍_{B,η}1/log Y` for all sufficiently large Y. Indeed the full boxes have `≍_{B,η}Y³/log Y` triples by PNT. For a uniform progression coordinate u or V the chance of divisibility by `l>B` is `≤1/l+O_{B,η}(1/Y)` and the coordinates are independent before (14). The same one-coordinate bound holds for `v−u` by fixing u. Summing to `O(Y)` shows the coprimality deletion costs `O(1/B)+o_{B,η}(1)` and the expected reciprocal sum is `O(1/B)+o_{B,η}(1)`, including the prime w. Markov leaves at least half the box. On retained triples `L/φ(L)≤exp(2/√B)`.

**Local losses.** Given the atom, at each `l>B` the variable k is Haar-uniform at `l∣L`, otherwise uniform with one residue mod l excluded. Enforcing squarefreeness of k costs at most `∑_{l>B}2/l²`. Coprimality with L, the extra exclusion `4kuv≠1 mod w` and the exclusion `4kv(w+u)≠1 mod l` for `l∣v−u` cost in total `O(1/√B)` by (14); the latter linear exclusions are either empty or single residues. Conditions at the smaller primes already hold. This gives (13) and `(k,N)=1`, since `N=2w(4kuv−1)`. These bounds are conditional individually on (15), not on any other success.

**Second moment of the basic atoms.** In any finite consecutive set of sufficiently large scales write `Z` for the total basic count and `M=∑M_Y`. We claim, with the small error made uniform by starting sufficiently far out for fixed B,η,

\[
     \operatorname{Var} Z\le O_η(B^{-1/2})M²+O_{B,η}(M).           \tag{16}
\]

For an ordered pair, condition on the smaller-scale atom, breaking ties arbitrarily. Denote the other scale by X, variables by primes, and `g=(L,L')`. A compatible pair requires `s≡s' (g)` and has conditional probability `φ(g)/φ(L')`. At `g=1` there is no covariance. For `s≠s'` one has `g≤4X`.

* For `1<g≤√X`, `w'>g`, so `g|u'V'`. Split g between the two coprime factors. There are `2^ω(g)` choices (ω counts distinct prime factors). Each fixes u' and V' separately modulo g, by `u'+2V'≡s`. Since g is prime to the fixed progression moduli, the number of such triples per split is at most an absolute constant times the **unrestricted progression box count** divided by g², uniformly for large X. Here the prime coordinate is untouched. Thus the sum of conditional probabilities over this range is

\[
      \ll_η M_X\sum_{1<g\mid L} 2^{\omega(g)}/g\ll_η M_X/\sqrt B
\]

by (14) and the Euler product. The ratio of the progression box count to the retained count is at most two, independently of B.
* For `√X<g≤4X`, split `g=g₁g₂g₃` into divisors of `u',V',w'`. Given this split, u' is fixed modulo `g₁g₂`, then V' modulo g, and `g₃|w'`. The number of triples is `O((X/(g₁g₂)+1)(X/g+1)X/g₃)=O(X³/g²)`, even dropping primality. Each conditional probability is `O(g/X³)`. Summing the splits and divisors of L gives `X^{−1/2+o(1)}` by the divisor bound (`L≪X³`), absorbable into `M_X/√B`.

For `s=s'` the scales coincide. Here `w,w'` exceed the endpoint factors. Put `h=(uV,u'V')`. For each divisor h of `uV` there are `O(2^ω(h)(1+Y/h))` possible endpoint pairs: the congruence fixes u' per split and then the sum fixes v'. After summing w' the conditional probability per endpoint pair is `O(h/Y²)`: there is the one possible equal w with extra gcd w and `O(Y/log Y)` other w'. Thus the conditional row sum is at most `Y^{o(1)}` and the part `h≤Y^{2−1/20}` is `O(Y^{−1/20+o(1)})`.

For `h>Y^{2−1/20}`, identical endpoint pairs cost `O(1)` per row including all w'. For distinct pairs, the ratio `u'v'/(uv)=d/e` is not 1 (the boxes are ordered), with `d,e≪Y^{1/20}` positive. For fixed s,d,e the points satisfy

\[
        e(s^2-(u'-v')^2)=d(s^2-(u-v)^2).
\]

There are `O(Y^{2/3})` integer pairs on this conic in the box: its positive quadrant in the differences `v−u,v'−u'` is a monotone strictly curved graph of length `O(Y)` since `d≠e`. Consecutive integer chord vectors have distinct slopes; `O(Y^{2/3})` can have length `≤Y^{1/3}` by counting vectors, and at most that many are longer by total length. Summing s,d,e gives `O(Y^{5/3+1/10})` exceptional first endpoint pairs, a power-saving proportion even after the fixed progression cuts. Their `Y^{o(1)}` conditional cost is harmless in the first-atom-weighted mean. This gives `O_{B,η}(M_Y)` from equal sums on the scale. Summing the bounds (or doubling for reversed ordering) proves (16).

**Returning to primes.** The means have divergent sum over i, so by Chebyshev and (16) we may make `Pr(Z<M/2)` as small as desired by taking first B and then M large. The expected number deleted by local losses is `O(M/√B)`, so by Markov at least `M/4` good atoms survive with probability arbitrarily close to one. For each fixed finite collection used here, these probabilities transfer to primes by PNT in fixed progressions. The only infinite condition is squarefreeness: for `p≤X₀`, a fixed atom and `l>Y₀` beyond its fixed divisors, `l²|k` gives one reduced class modulo `l²` (take `Y₀>|s|`). Up to `l≤X₀^{1/4}` Brun–Titchmarsh bounds the sum by `O(π(X₀)/Y₀)`; larger l cost `O(X₀^{3/4}+√X₀)` by counting integers. Let `Y₀→∞` after fixing the collection. Conditioning on fixed classes and finite unions causes no limit problem. The original small-prime conditioning can be averaged out (the box estimates were uniform in those classes).

For sufficiently large actual p all these k are positive and `≤m`. Distinct atoms give distinct k apart from finitely many coincidences: equality of the affine functions of p fixes L and s, hence w as the largest prime factor of L, then uv and the ordered endpoints. For these words `τ=O(η)` at large p, `m/k=8uvw+o(1)` as `p→∞` for each fixed atom, and `z=−4uv(k/m)^{2/3}` is within `O(η)+o(1)` of `−2^(−2/3)`. By (13), `W=0`. As η tends to zero (8) gives `H(R)=A+α+o(1)` and (10) before rounding gives `B(R,P)=O(1)`. Thus the projection is nonzero and the pointwise lower bound of §5 matches its height to `o(1)`. For a given ε choose η small enough first, then B, scales and finally the input-prime limit. Taking `M/4>J` proves the asserted density one. ∎

### 8.1. Are these just isolated small multiples in a larger lattice?

**Saturation at the specialized inputs (PROVED).** For any nonzero projection in §§7–8 with squared length `A+O(1)` along `m→∞, τ→0`, its representative R and P generate a saturated rank-two sublattice of Γ for sufficiently large m. Otherwise by primitivity of P the projected vector would be divisible by an integer ≥2 in the projection lattice, contradicting the lower bound in Theorem A. Thus in rank two one really has `D_Γ=det Gram(P,R)`; this does not assert saturation in the unrestricted local components of `E(ℚ)`.

**Generic comparison (PROVED rel. Kodaira–Néron classification, Shioda–Tate, Shioda's height and discriminant formulas).** Both the good families and the sign falsifiers above start with the **same full geometric regulator**, not just the same rank bound. Fix nonzero rational `a,b,d` with `a≠b`, `M=abd>0`, `t=a+b−d≥0`, `t²≠4ab`. Replace k by the indeterminate U and m by `MU−a−b` in (1). These hypotheses include the signed families of §7 and the narrow boxes of §8. Over `ℚ̄(U)` the full group is freely generated by P and the R of (4), with Gram matrix

\[
                    \begin{pmatrix}1/4&0\\0&1/2\end{pmatrix}.           \tag{17}
\]

Here the heights use the degree of the x-coordinate, not half that degree. This is a different pencil from the fixed-sum one of `../../BRAINSTORM/elliptic_fibration_es.md` §2 and the secant construction of `../z82/WALKS_FIBRES.md`.

*Proof.* The Weierstrass coefficients have degrees at most their weights. The discriminant polynomial has degree 12 with leading term `−M³(27M+t³)U¹²`; the model scaled at infinity by x divided by U² and y divided by U³ is smooth there. At zero its discriminant has order 7, `c₄=16U²+O(U³)`, giving `I₁*`. At `U=1/(ab)`, N has a simple zero, the last discriminant factor there is `−(4−Ut²)²≠0`, and the reduced cubic has a node (its completed-square polynomial is `(x+U)²(4x+U²t²)`). Thus the type is `I₂`. There are only three remaining discriminant degrees, so the global model is minimal. The associated regular elliptic surface has fundamental line of degree one over the projective line with section, hence is rational, with Picard number 10 and unimodular Néron–Severi lattice. The `D₅,A₁` root lattices already force geometric rank at most two.

The sections `P,R,R±P` have polynomial x of degree at most two, hence no intersections with O, also at infinity. At zero P generates the order-four component group: both P and 2P reduce to the singular point. R is in class 2 since `x(R−2P)` at zero is `1/a²`. At the `I₂` fibre P and R both reduce to the node. They are nonsingular on all remaining affine fibres by the partial-derivative test of §7 with `a≠b`. In the self-height formula `2−∑contr`, the `I₁*` corrections are `5/4` on component classes ±1 and 1 on class 2, and the `I₂` correction is `1/2` on its nonidentity component (equivalently the corresponding diagonal entries of the inverse Cartan matrices). This gives heights `1/4,1/2,3/4,3/4` respectively, proving (17). The rank bound is met, so no other root lattices occur. The trivial lattice has absolute determinant `4·2=8`. The discriminant formula gives full free regulator `(#tors)²/8`; (17) has determinant `1/8`. Both torsion order and free index are therefore one. ∎

Thus selecting on the *generic* determinant even at the exact minimum furnished by these generators would treat the false positives on the same footing as the hits. The archimedean constant after specialization is essential. There is no claim that rank stays two under specialization to integers or that these pencils can be chosen without already specifying the marked word.

## 9. Replay, limitations and the next pointwise question

```sh
. ~/.bashrc
ulimit -v 2700000
timeout 60 uv run --offline --no-project python -B scripts/z120_regulator.py
```

**CERTIFIED (finite only, one implementation, no independent replay).** Exact division enumerates the unordered words with `u≤v`, using `(hj u−1)v=n+u`, hence `hj u²≤n+2u` (`h=4,8`). This checks the controls named in §0, taking the fourteen primes from `../../data/z58/screens/star_prime_zeros.txt`. In addition, trial division and exact integer powers verify (13), the model identities and the following open intervals. The pairing column uses natural exponentials of B with `B(P,P)=H(P)`.

|n|k|`(u,v,w)`|`exp(H(R)−A)`|`exp(H(P)−A/2)`|`exp(B(R,P))`|
|---|---|---|---|---|---|
|7,659,352,681 (prime 1 mod 840)|13|419,420,837|(1.36,1.40)|(.99,1.01)|(.99,1.01)|
|2,535,687,601,880,585,218,991,401 (odd square)|796,192,125,401|5100,−15301,−10203|(1.48,1.51)|(.99,1.01)|(1.19,1.22)|

Thus even the displayed prime has a nonzero projection below `A+.35`. Neither row asserts a full-rank computation or an effective onset for Theorem A. To verify the intervals, `e,τ≤.01` on both examples. On the max-norm unit sphere the scaled pair differs coefficientwise in total absolute sum per output by `<.12` from `(T₀,D₀)`: the extra terms at `Z=1` are `(τ−2e²)z²+e⁴−e²τ−2e` and `(8e+τ²)z²+(4e²−2τ)z`, respectively. Hence its norm lies in `[1/2,16]`. After five **unreduced** iterations of (6) at `[x:1]`, with result `[X:Z]` and `h=4⁵`,

\[
   |\lambda_\infty(x)-h^{-1}\log\max(|X|,K²|Z|)|\le (\log 16)/(3h)
\]

by scaling and summing the truncation tail. Cubing removes the irrational K². The script compares powers using (8)–(9) and `4B(R,P)=λ∞(R+P)−λ∞(R−P)` since `W=0`. No floating-point comparison or unverified elliptic software.

**Gap (Assessment).** Neither 387 nor these bounds produce the small plane at a prescribed prime. In fact, for the near-upper weights of §8, (12) makes a full-determinant Hermite attempt in rank ≥3 fail even though many successful planes exist in the family. The construction of those planes uses the actual divisor `4ukw−1` and complementary factor `4vkw−1`; there is no extraction from a parity or subgroup statement. The strongest direct next test I see is **rank two**: on some moving fibre at a prescribed hard p, bound the *ratio* in (11), including the Sha and local-index terms, to within the additive normalized window of §2. An estimate for the mean leading coefficient or the root number cannot be substituted. Alternatively one needs information on small two-dimensional sublattices through P, not just the total volume. No named-conjecture implication or claim of feasibility of this lower tail is intended.

## 10. Second author pass: keep the missing local costs, allow arbitrary k

The first pass through §9 was pinned at `58d61f427`. Below there are three distinct advances on supply, **none** an ES proof:

* A rational independent direction at **every** large prime `p≡1 (4)`, on a fibre chosen from p alone, at most twice the target leading height (§11). This specialization misses even a `1.10` test at almost all these primes and cannot give the positive integral word of (3) at any prime. This is a bound for an explicitly corrected projection defined below, not an upper bound of that size in the original subgroup.
* A new choice of fibres where a **fixed relative**, not additive, error suffices (§12); many candidate fibres can be prepared at every p (§13). The preparation does not give the second direction. The restriction to just the prepared thin block is itself falsified as a universal target.
* A test with no supplied second point, unknown Sha size or unknown localization index in its hypotheses, using finite Selmer images and the count method in 387 (§14, conditional as there). No uniform reason found for it to pass.

The `s₀` congruence with `d₀` squarefree and the extension to nonsquarefree k were also proposed independently by the EQUIVAR author during this pass. This section and §§11–14 work over ℚ.

**Local extension (PROVED).** Now allow any positive odd `k≤m`, without `(k,N)=1`. At a prime `l∣k`, put `e_l=ord_l k, n_l=ord_l N`. P still has order four modulo `E₀(l)`: P and 2P reduce to the singular point, and `x(4P)=1/m²−2k−kt/m` is a unit or pole. Its four class corrections in §3 become

\[
 0,\qquad 5e_l/4+n_l/2,\qquad e_l,\qquad 5e_l/4+n_l/2.
\]

Indeed `D_{2P}=k⁴m²`, so the pole of 4P if `l∣m` cancels the `m²` contribution exactly in computing `j_l(2P)`. Then use `D_P=k⁴N²`. The surcharge of §3 at l is multiplied by `e_l` and **nothing** is added for `n_l`: its contribution cancels in each of (7)'s two tests. The class-2 congruence improves to `x(R)≡0 mod l^{2e_l}` by the same chord formula, hence `s=a+b≡−m mod l^{e_l}` by (4). Elsewhere use the original table at `l∣N`.

For actual rational supply we can also drop the subgroup restrictions away from `kN` by **charging**, not forgetting, their costs. Define

\[
 \Gamma^+=\{R\in E(\mathbb Q):R\in E_0(l)+\mathbb ZP\text{ for }l\mid kN\},\qquad
 J(R)=\sum_{l\nmid kN}j_l(R)\log l.
\]

Each term is nonnegative by the integral pair (6) on a primitive input. Put `j_l(O)=0`. The function J is constant on translates by P by §3. Since `j_l(R+P)=j_l(R−P)=j_l(R)` at these places, their contribution to the first formula of (7) changes by `−J(R)`, while the pairing estimate is unchanged. For `R∈Γ⁺` independent of P modulo torsion define

\[
   Q(R)=H(R)-B(R,P)^2/H(P)+J(R),\qquad \mu^+=\min Q(R),            \tag{18}
\]

using infinity as before. This minimum exists when finite: round along P, leaving bounded-height representatives at any bounded cost. It is not in general a regulator of the full group. On Γ (using the enlarged k range) the original test remains unchanged. For either test and a rounded lift write `b_*=|B(R,P)|`, `h=H(P)` and `L=H(R)+J(R)−A`. Then

\[
 h=A/2+o(1),\qquad L=f(z)+W,\quad b_*\le \min(h/2,L+O(1)),\qquad
 Q(R)-A=L-b_*^2/h.                                             \tag{19}
\]

The `L+O(1)` bound does not require rounding. Equations (8)–(10) with this correction prove Theorem A's implication and lower bound also for `μ⁺`. In the **unrelaxed subgroup** Γ the torsion-free and primitive conclusions and §6 continue to hold for arbitrary k as here. No primitivity in `Γ⁺` is needed.

## 11. A new small rational direction from p alone, and why it misses

**Theorem D (PROVED rel. two squares and standard local heights).** At every sufficiently large prime `p≡1 (4)` write `p=r²+s²`, `r>s>0`. In (1) take

\[
             m=2p,\quad k=1+2rs,\quad t=0,\qquad
             R=(-k^2,\,2k^2r^2).
\]

This R belongs to `Γ⁺`, is independent of P, and

\[
 Q(R)=2A-\frac{(\log(r/s))^2}{36h}+O(1),\qquad H(R)=2A-J(R)+O(1).
                                                                    \tag{20}
\]

In particular `μ⁺≤2A+O(1)` at the prescribed prime. Even Γ contains an independent point of squared projected length `≤m^{o(1)} A` (not necessarily `O(A)`). No word or other ES answer is an input.

*Proof.* `k≤p` since `p−k=(r−s)²−1`. Substitution in (4) gives `a=s/r,b=r/s,d=p/(rs)`. At every `l∣k` the formula `x(R−2P)=(−a+m(kab−1))/(a²b)` is a unit: `ab=1, m≡−a−b mod l`. This includes `k=p`. Thus R is in class 2. At 2 it differs from P or −P by a point reducing to O, since

\[
             x(R+P)=k²p/s²-k,\qquad x(R-P)=k²p/r²-k.
\]

At `l=p∤k`, `x+k=−k(k−1)` is a unit, so R is nonsingular. This proves membership, and `W=(log(rs))/2` since the two shifted denominators are precisely the squares of s and r. The scaled `z=−(k/m)^{2/3}` lies in a fixed bounded interval. As `|(x+k)/K²|=k(k−1)/K²`, (8) with its correction gives `H(R)+J(R)=2 log K−log k+O(1)=2A+O(1)`.

At primes outside `kN`, only multiplicative reduction can contribute to J: `c₄=16k²` here. At type `I_b`, the correction to the x-height is `i(b−i)/b≤b/4` on geometric component i (standard local Néron height formula, equivalently the inverse `A_{b−1}` Cartan diagonal). Consequently

\[
 J(R)\le\tfrac14\log(27km²-16)=3A/2+O(1),\qquad H(R)\ge A/2-O(1).
\]

The product of the orders of the images of R in these component groups is at most the divisor count of `27km²−16`, hence `m^{o(1)}`. Multiplying by this product puts R in Γ.

The corrections at `R±P` cancel in the difference, including at the class-2 places of k. Thus the finite part of `B(R,P)` is `(1/2)log(s/r)`. At infinity `x(R+P)/K² ≍ (r/s)^{4/3}` while `x(R−P)/K²=O(1)`; §4 gives archimedean part `(1/3)log(r/s)+O(1)`. Hence

\[
        B(R,P)=-\tfrac16\log(r/s)+O(1).
\]

Since `log(r/s)≤(log p)/2`, `A≥(5/12)log p−O(1)`, the squared projection **before** charging J is at least `(.42−o(1))A>0`. This proves independence and (20). ∎

**First loss.** At `t=0`, (3) would give `p=(u+v)(4kuv−1)`, impossible. In fact (20) cannot be repaired merely by a clever choice of a second direction on this same fibre:

**Theorem E (PROVED rel. elementary ideal theory in quadratic fields and PNT in fixed progressions).** For relative density one of the primes of Theorem D,

\[
                         \mu^+>1.10 A.                             \tag{21}
\]

This also excludes a relative `1.10` upper test in Γ. It does not assert that R is shortest.

*Proof.* In `X<p≤2X` discard `s<√X/(log X)^3` and `k=p`; the counts of pairs are `O(X/(log X)^3)` and `O(√X)` respectively. Thus `k=X^{1+o(1)}`, `A=(1/2+o(1))log X` and `(k,m)=1`. Suppose a rounded point of cost `≤1.10 A` exists. From (19), `L/A≤.225+o(1)` and `L/A≤.10+2(L/A)^2+o(1)`. The smaller quadratic root is `<.139`, so `L≤.071 log X` for large X.

Write `S=a+b=d` for **this** point (not the Gaussian R), `D₀,D₊,D₋` for the products of `l^{b₀},l^{b₊},l^{b₋}` over l respectively, and `D=D₊D₋`. Split k into whole prime powers: `g₀` on component zero, `g₁` on components ±1, and the rest on component 2. Then

\[
 D₀^4D^2g₀^2g₁=e^{4W}\le X^{.284},\qquad
 S=\pm 2^i p^j\frac{D₀^2g₀}{Dg₁},\quad i,j\in\{0,1\}.          \tag{22}
\]

To verify the second formula use `S=−km/(x+k)` and

`ord_l(x+k)=b₊+b₋−2b₀+j_l(R')+j_l(P)−(j_l(R'+P)+j_l(R'−P))/2`

for the point `R'` being tested, from (5). The correction after the b terms is 0 off `kN`, is 0 or `ord_l N` at `l∣N` in classes 0,1 respectively, and is `0,2e_l,e_l,2e_l` at `l∣k`. The estimate `|S|≪(m/k)^{1/3} exp(2f)≤X^{.142+o(1)}` and `Dg₁≤X^{.284}` force `j=0`.

Modulo `k/(g₀g₁)` we have `S≡−2p` by the class-2 congruence. Therefore

\[
   2p B_0+C_0=H_0 k,\qquad B_0=Dg₀g₁²,\qquad C_0=\pm 2^i D₀²g₀²g₁.
\]

There are `≤X^{.284+o(1)}` choices of the four factors by (22) and the divisor bound. Moreover `B₀≤X^{.568}`, `|C₀|≤2X^{.284}` and `0<H₀≤X^{.568+o(1)}`. For `H₀=2B₀` this implies `|r−s|≪X^{.142}`, only `O(X^{.642})` pairs in total. Otherwise

\[
    (2B_0r-H_0 s)^2-(H_0^2-4B_0^2)s^2=2B_0(H_0-C_0)
\]

has `X^{o(1)}` admissible pairs per choice. For zero right side the primitive ratio is fixed up to two choices; for square discriminant and nonzero right side use divisors. Otherwise factor as a norm in the maximal quadratic order. There are `X^{o(1)}` ideal divisors of the rational right side. Generators of a given ideal have polynomially bounded conjugates with polynomial reciprocal bounds, hence differ by `O(log X)` possible units by the absolute lower bound on real quadratic regulators and bounded torsion. This argument is uniform in the discriminant. The total additional count `≤X^{.852+o(1)}` proves (21). ∎

## 12. Positive pinning: convert a relative estimate to the exact word

For `m=2p` define `Y_k=(m/k)^{1/3}`. Choose a sufficiently small fixed `δ>0`, and take the **broad menu**

\[
 \begin{split}
 &m^{.256}\le k\le m,\quad k\text{ odd},\quad 0<t\le δY_k,\quad4\mid t,\\
 &1.5Y_k\le s_0\le2Y_k,\quad k\mid m+s_0,\qquad d_0=s_0-t\text{ positive squarefree}.
 \end{split}                                                       \tag{23}
\]

No hypothesis of a root, a factor pair, or even `d₀∣(m+s₀)/k` is used. Here `s₀` is integral and unique if it exists. In particular k is **not** preassigned as a factor of a known word. One may impose additional restrictions such as `16k∣m+s₀`. For sufficiently small fixed δ, §§4–5 and (19) have uniform `h=A/2+O(1)`, `f≥0` throughout this menu.

**Theorem F (PROVED).** For all sufficiently large m each of the following suffices on any fibre (23):

1. `μ⁺≤1.002 A`;
2. `μ⁺≤1.01 A` if all prime factors of k are `≥m^.016`;
3. `μ⁺≤1.10 A` if `k≥m^.9`.

Under any of them (3) holds with `2(u+v)=s₀`, `2w=d₀`. The same implications hold with μ in place of `μ⁺`. In each case any witnessing projection, after rounding, costs just `A+O(1)`. The broad menu is not vacuous even for genuine hits: §8 gives, at density one in `1 mod 8`, arbitrarily many such k in the third range with **μ** of this size (the prime variable there is w, so `d₀=2w` is squarefree; `s₀/Y_k` is close to `4^{1/3}`).

*Proof.* Take a rounded point with cost at most `(1+c)A`. Let `λ=L/A`. As in §11,

\[
 0\le\lambda\le c+1/8+o(1),\qquad \lambda\le c+2\lambda²+o(1).
\]

For `c=.002,.01,.10` respectively this gives `λ≤.0021,.0103,.139` for large m. Put `s'=a+b`. By (4), (7) and the §6 denominator argument, which still applies after charging J,

\[
 |s'|\ll Y_k e^{2f},\qquad \operatorname{den}(s')\le e^{4W}.
\]

On the class-2 part of k we have `s'≡−m≡s₀`; the product of those powers is `≥k exp(−4W)`. If `s'≠s₀` the nonzero cross-multiplied difference gives

\[
             \log(k/Y_k)\le 8W+2f+O(1)\le8L+O(1).               \tag{24}
\]

For `θ=log k/log m`, the ratio `log(k/Y_k)/A=(4θ−1)/(1+θ/2)` is increasing and exceeds `8·.0021` from `.256` on and `8·.139` from `.9` on. In case 2, if `θ≥.28` use the same test with `8·.0103`. Otherwise `L≤.0103(.38)log m<.004 log m`, so **all** primes of k are on class 2 by the surcharge. Now `den(s')≤exp(2W)` by §6 (no bad k part) and the left side in (24) is `≤2W+2f+O(1)=2L+O(1)<.008 log m` for large m. This contradicts `θ≥.256`.

Thus `s'=s₀`. Write `M₀=(m+s₀)/k`. The product `ab=M₀/d₀` has squarefree denominator. But a rational pair of integral sum has product with a **square** denominator: in lowest terms one endpoint `a=A₁/B₁` forces the other to have denominator `B₁`, and the numerator of the product is prime to `B₁`. Hence `a,b` are integral. Both are positive by their sum and product. Apply §2. Moreover x and both shifted x-coordinates are integral and `x≡0 mod k²`. At every prime of k this is class 2: it is not class 0, and class ±1 would have `ord_l(x+k)≥2e_l+n_l` by (5), not `e_l`. Thus `W=0`. Since `d₀≍Y_k`, (4) gives `|z+e|=N/(m(d₀/Y_k))≍1` and bounded z. This proves the last cost assertion. ∎

**Interpretation.** A fixed-factor improvement is possible because k already determines a rational sum of the right height. The output still has to use the exact divisor. In fact the *unconditional* elementary postfilter on (23) is

\[
      d_0\mid M_0,\qquad s_0^2-4M_0/d_0\text{ a nonnegative integer square}.
                                                                    \tag{25}
\]

If these hold, integral roots follow by parity, giving a word. We did not prove that the local subgroup test must accept every such word.

## 13. Many prepared fibres at every p — and an actual falsifier for this thin block

**Theorem G (PROVED rel. van der Corput derivative estimates, Erdős–Turán and the dimension-one lower linear sieve).** For every sufficiently large `m=2p`, p odd prime, put `X=m^.256, Y=m^.248, T=m^.243`. There are `≫Y/log m` squarefree k in `[X,1.01X]`, all of whose prime factors exceed `m^.016`, with `16k∣m+s₀` for some `1.8Y<s₀<1.92Y`. For **each** there are `≫T` positive multiples t of 4 up to T such that `d₀=s₀−t` and `N=m+t` are squarefree and `(k,N)=1`. All satisfy (23) and admit the `1.01` test of Theorem F. The preparation does not assume a known word; it also works for any large odd n in place of p. It does **not** assert even the first condition of (25).

*Proof, k.* Require the fractional part of `m/(16k)` in

\[
             (1-1.9Y/(16X),\ 1-1.8Y/(16X)).
\]

Taking the ceiling produces the desired s₀. Let the interval length be ι. For `q≤D=m^.035`, the count on `q∣k` is `.01Xι/q` plus an error. For clarity we check the total level error. Apply Erdős–Turán with `H=⌊m^.01⌋` on the index `k/q`, length `≍X/q`. At frequency j the fourth derivative has size `λ≍ j m q⁴/X⁵≍ j q⁴ m^{−.28}`. The standard fourth-derivative bound on an interval of length V is `≪ V λ^{1/14}+ V^{3/4} λ^{−1/14}` here. It follows by two van der Corput differences from the second-derivative bound `V√λ+1/√λ`: the third-derivative step with differencing length `λ^{−1/3}` gives `Vλ^{1/6}+V^{1/2}λ^{−1/6}`; in the fourth step use `λ^{−1/7}`. Derivatives have one sign and comparable sizes, and these differencing lengths fit (at the inner step use the corresponding differenced derivative). Summing the ET errors in q gives, up to logarithms,

\[
 X/H + X m^{-.27/14}D^{2/7}+X^{3/4}m^{.28/14}
             \ll m^{.24672} .                                    \tag{26}
\]

Indeed the first derivative-bound term sums `q^{−5/7}`, the second `q^{−3/4−4/14}`. Thus the summed errors are `o(Y/log m)`. Use the lower linear sieve with local densities `1/q` on squarefree moduli and sifting limit `m^.016`, so `log D/log z=.035/.016>2`. The standard dimension-one product hypothesis is Mertens' theorem, and the level D leaves fixed power slack in (26). This gives `≫ Y/log m` survivors. Removing all k divisible by a square of a larger prime costs `O(X m^{−.016}+√X)`, as required.

*Proof, t.* The even numbers N and d₀ have exact two-part 2. Deleting odd square divisors `l²`, `l≤m^.24`, from these two values costs at most

`(T/4)·2∑_{l≥3}1/l² + O(m^.24)`

possibilities (even summing over all integers `l≥3`, the factor is `<1`). Deleting `l∣N` for `l∣k` costs `O(Tm^{−.016}+1)` because k has boundedly many prime factors. There is no larger square threat to d₀.

Here are details on large `l²∣N` so no short-interval squarefree theorem is needed. Above `m^.40`, counting the cofactor `≤2m^.20` suffices: for each cofactor consecutive squares have spacing larger than T. In a dyad `l≍V=m^a`, `.24≤a≤.40`, require `‖m/l²‖≤T/V²` up to a constant. Use the nonnegative Fejér kernel of length `H≍V/m^.24`; it is `≫H` throughout this arc since `HT/V²=o(1)`. The count is bounded by `O(V/H)` plus `O(1/H)` times the sum of absolute exponential sums through H. For `a≤.28` use the third-derivative bound with `λ≍jm/V⁵`, getting

`≪ V/H + V(Hm/V⁵)^{1/6} + V^{1/2}(Hm/V⁵)^{−1/6} ≪ m^.24`.

For `.28≤a≤.40` use the second derivative with `λ≍jm/V⁴`, getting

`≪ V/H + V(Hm/V⁴)^{1/2} + (Hm/V⁴)^{−1/2} ≪ m^.24`.

Each large l costs at most one t; summing the dyads gives `o(T)`. This proves G. ∎

**Comparison loss (PROVED).** Even if a direction were found for every eligible value of d₀ after the first postfilter, each k permits `m^{o(1)}` t's from this block rather than `≫T`. More importantly, in an input dyad `P<p≤2P` at most `O(P^.995)` integers can have **any** word in G's block. For the s=s₀ case (3) and the block require `k≪P^.256`, `u,v≪P^.248`, `t≪P^.243`, and these four labels determine p. For arbitrary words use the unbalanced count in the §0 erratum. This rules out a universal rank-two or other forcing hypothesis **on G's block**, independently of all analytic assumptions. It is not a bound for the broad menu (23), which passes the density screen by §8. One must allow the full range of scales, rather than inferring that many preselected fibres give even one good plane.

## 14. Rank two: a finite independent test, no prior point or Sha order needed

**Normalization audit.** The TeX of `paper5.tex:12873–12919` says explicitly that the strict index cancels the `(2m)^r` factor of the pushed-out Bloch extension. Under the principal polarization the Poincaré line pulls back to the addition pullback of `[0]` minus the two coordinate pullbacks. The height of `[0]` is `H/2`, giving exactly `B(P,Q)=(H(P+Q)−H(P)−H(Q))/2`, not half B. Lines 13909–13926 give precisely the `4^{−j} h_x(2^j R)` limit, **all** real components, and the **square** of the sublattice index. Thus the manuscript's strong-BSD convention is the one in (11); equivalently a regulator using the half-height pairing instead would have to be multiplied by `2^{r_E}`. A rational change to a minimal equation changes `h_x` by a bounded amount at fixed curve, disappearing in the limit. The real period and Tamagawa factors still use the minimal equation; the following component quotient uses (1). This checks the manuscript, not the Lean comparator.

**Local index and descent (PROVED rel. Kummer theory, with eventual exactness conditional on finite Sha).** Work with Γ, not `Γ⁺`. Use the finite product

\[
   G=\prod_l E(\mathbb Q_l)/(E_0(l)+\mathbb ZP),\qquad e_G=\exp G,
   \qquad C_E=\prod_l c_l .
\]

Only bad primes of (1) enter G. If (1) is minimal then

\[
             |G|=C_E/(2^{\omega(N)}4^{\omega(k)})
\]

when `(N,k)=1`, by the actual component orders in §3. Even without minimality or coprimality the kernel of localization is exactly Γ. Thus its image has order `IT`, with I,T as in §6, since Γ is torsion-free in the regime here.

For **any** multiple b of `e_G`, project the finite `Sel_b(E)` by localization and inverse local Kummer into G. Write `g_b` for the order of this image. For rank two put

\[
        S_b=\frac{|\operatorname{Sel}_b(E)|}{b^2 |E(\mathbb Q)[b]|}.
\]

Then `g_b≥IT` and `S_b=|Sha[b]|`. If Sha is finite, **both are simultaneously exact** (`g_b=IT`, `S_b=#Sha`) whenever `b/e_G` is a multiple of the exponent of Sha. Indeed the map `Sel_b→Sel_{e_G}` induced by `[b/e_G]` kills the image in Sha at those levels; on point quotients it is ordinary reduction. The local point images in G agree through this reduction. This avoids inferring surjectivity of global points from finiteness of Sha at just one fixed descent level.

**Analytic finite test (CONDITIONAL on the unrefereed 387 leading-coefficient formula and rank/RH inputs as used in `paper5.tex:14565–14655`; no assertion about independent Lean verification).** Denote the conductor by `N_E`. For fixed integer `a≥1` set

\[
 F(z)=\left(\frac{\sqrt{N_E}}{2π}\right)^z\Gamma_{\rm Euler}(1+z)L(E,1+z),\qquad
 \log F(a\sqrt{1-u})=\sum_{j\ge0} b_j u^j.
\]

Use a positive root number and an index n with `−2n b_n<4`. The old point and rank equality give positive rank, the sign makes it even, and the noncentral zeros give `−2n b_n≥r_E`, so this certifies **rank two without exhibiting a second point**. With `v_j=−j b_j−1`, put

\[
      U_n=\exp\{b_0-2\log a-\sum_{j=1}^n v_j/j\}.
\]

The squared-variable expansion in the cited proof has `v_j=∑_{γ>0}(a²/(a²+γ²))^j` over noncentral ordinates. Thus `U_n` decreases to `L''(E,1)/2`, and in rank two the rank cutoff succeeds eventually. Each fixed truncation can be enclosed using finitely many local counts as there; upper/lower bounds with strict slack suffice. No uniform cutoff in m is asserted. In particular closure of the finite tests would not follow just from a fixed order of the moment method.

A sufficient hypothesis involving only these data on (23) is

\[
             \frac{g_b² U_n}{S_b\,\Omega_E C_E\,h A}<1+c,            \tag{27}
\]

for some b,n as above, with c equal to `.002`, `.01` or `.10` in the respective ranges of Theorem F. The old height h is independently computable; the `b_j` are Taylor coefficients, unrelated to the descent level b. There is no unknown second-point coordinate or assumed word in the inequality. In fact for a fixed rank-two fibre the **infimum** of the left sides over the allowable finite choices equals `μ/A` by (11) and the two limits. This is the least loss within this particular comparison, not a purported weakest hypothesis among all possible ones.

**Exact residual question (Assessment).** Does some fibre of the **broad** menu at every sufficiently large hard prime admit positive sign, a passing rank bound and (27)? Neither the main formula nor the count recovery gives this lower tail. One can avoid Selmer computations by setting `g_b=|G|`, `S_b=1` as upper and lower surrogates, but that can cost the entire square of the missed localization index times Sha. In fact, if this coarser test passes for large m, necessarily `|G|=IT` and `#Sha=1`: otherwise the left side is at least twice the true normalized minimum, and the latter is `≥1−o(1)` by (19). Consequently expecting the coarse test to be interchangeable with (27) would itself impose strong extra arithmetic assertions. The progress here is that relative precision can suffice, and a real second point can be produced uniformly on a different specialization, not that those two facts yet meet at a fibre.

### 14.1. How much does recovery lose at large conductor?

**A simpler sufficient test.** Elliptic RH and the moment method are not needed in principle. Under rank equality and strong BSD, on a positive-sign fibre of (23) it suffices to have

\[
        0<\tfrac12 L''(E,1)<(1+c)S_b\Omega_E C_E h A/g_b^2           \tag{28}
\]

for some b as above. Indeed the old point gives vanishing, the sign makes the order even, and nonzero second derivative forces order exactly two. This justifies the rank used in `S_b`. At any fixed curve strict inequalities can instead be certified to finite precision by the modular L-function integral split at the Fricke symmetry point and exponential tails (differentiate twice; the coefficient bound `|a_n|≤n` in `paper5.tex:14173–14188` suffices). No assumption on noncentral zeros is needed for this version. The equivalence with eventual finite success is only for the corresponding **strict** normalized inequality in rank two; the test does not handle higher-rank hits.

**Moment resolution barrier (CONDITIONAL on elliptic RH; also uses the classical explicit formula, modularity and Hasse; applies only to the 387 squared-variable rank test).** In a family of rank-two curves with conductor `N_E→∞`, the cutoff `−2n b_n<4` requires

\[
                     n\gg a²(\log\log N_E)^3 .                      \tag{29}
\]

In particular, following the *specific absolute tail prescription* at `paper5.tex:14638–14647` requires a prime-power cutoff X with `log X ≫ (log log N_E)³`. This is not a complexity lower bound for all ways of testing the rank. On G's prepared squarefree weights, `N_E≥k≥m^.256` because each `l∣k` has discriminant order 7 (minimal and bad).

*Proof.* Let `L=log log N_E` and `F(y)=(sin(Ly/2)/(Ly/2))²`. The standard explicit formula with the real zero ordinates γ (including the central multiplicity) gives

\[
 \sum_γ F(γ-u)=\frac{\log N_E}{L}
       + O\left(\frac{\log(2+|u|)}{L}+ e^{L/2}\right).
\]

Indeed the Fourier transform with phase `exp(−iyξ)` is the triangle of height `2π/L` supported on `|ξ|≤L`, up to the translating phase, or use the even part. The archimedean logarithmic derivative is `O(log(2+|y|))`, integrable against the translated test with the stated bound. Prime powers contribute at most a constant times `L⁻¹∑_{q≤exp L} (log q)/√q` by Hasse, even summing over all integers. Compare `../z116/REMDESC.md` §8 item 1; here use both upper and lower bounds. The kernel majorizes a positive constant on `|y|≤1/L`, so the formula at shifted centers bounds the number per such interval. Summing these bounds with weights `O(j⁻²)` on the jth interval either side of zero, the tail beyond `C/L` in the formula at zero costs `O((log N_E)/(CL))+o((log N_E)/L)` for large fixed C. Thus `≫(log N_E)/L` **positive** ordinates lie within `C/L`, since the central multiplicity is just two. Consequently

\[
 v_n\gg (\log N_E)L^{-1}\exp\{-C² n/(a²L²)\}.
\]

The rank test needs `v_n<1`, giving (29). The quoted tail bound imposes `(a+1/2)log X≥n`. ∎

**Final scope / falsifiers.** F1 still excludes (23) on odd squares even though the same preparation works there. F2 still uses only odd C. F3–F4 are not relaxed to signed or composite hits. The Gaussian supply at §11, including on the hard prime classes, is an independent rational point, **not** an integral word. The analytic question left is a one-prime minimum of (28) on (23) or a comparable small-plane supply. In particular no positive proportion of successes in the thin prepared family can be assumed as a substitute.
