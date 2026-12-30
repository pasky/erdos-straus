# SIGNATURE — what has to survive cancellation to decode an integral term

## §0

Result: An auxiliary dyadic twist removes both the extra (H2) and the nonzero-L-anchor alternatives in the z59 fixed-level Waldspurger test on squarefree units; in particular a root number of −1 really does annihilate that whole local square class.

Label: PROVED rel. Waldspurger (1981) §§I.1–4 (including the Shimura and Flicker propositions), classical theta transformation, good Hecke formula, newform twists, Deligne and the root-number formula in [WALDS](../../Z59_WALDS.md) §2. No GLN or GRH input.

Scope: A necessary restriction on this source of signed terms. No prime-twist nonvanishing theorem, coefficient sign assertion, or payment at every prescribed prime. No priority claim.

Review: none.

Triage: BARRIER-SCOPED (merge with WALDS).

STATUS delta: none.

## 1. Before using a central value

Fix a prime `p≡1 (8)`. As in [GEOM_LATTICE](../z84/GEOM_LATTICE.md) §§2–4 a suitable term can supply positive `e,b,A` with

    A | p+4eb²,      A≡−1 mod 4eb.                                   (1)

Put `f=(A+1)/(4eb)`, `k=(p+4eb²)/A`, `d=fk−b`, `x=ebd=(p+k)/4`. Thus d is positive and `(x,p·ebf,p·edf)` pays Type II since `k f=b+d`. This is a direct output; no incoming debt or retained slot. In the lift notation of [KIT](../z132/KIT.md) §1, if `k<p` take `G=e, u=b, T₀=p`; indeed `k|p+4eb²`, the gcd in KIT is b, credit eb, debt one. The decoder does not require the old small-height coincidence of [HINGE](../z132/HINGE.md) §6. The open part is **making such a term survive**. A nonzero unmarked representation number or period is not a solution. In particular removing (H2) below changes only the test on the source, not this arithmetic condition.

| Screen | Use |
|---|---|
| F1 odd squares | (1) would force `(−e/A)=+1` by `−4eb²≡p mod A` at a unit square; `A≡−1 mod 4e` gives −1 by reciprocity. A square root of p is automatically a unit mod A in (1). For `p=m²+j` no such blanket vanishing is used. |
| F2 numerator eight | No even normalized level `e·gcd(b,d)²` is forced. The 4 decoder does not give 8 at 241 or 131 (the latter outside the prime class). |
| F3 composite | Only a strict-shape test. A nonzero automorphic coefficient by itself is not a claim about 105 or 4545. |
| F4 restricted | (1) allows full Type II, not just ★ (miss at 409), `b=1` (miss at 2521) or `II₁` (miss at 3361). No isolated level or sign is claimed to work. |

## 2. Remove the dyadic exception on squarefree units

Use [WALDS](../../Z59_WALDS.md) §§2–3, with odd `k=2h+1≥3`, weight `κ=k/2`, level N divisible by four, even nebentypus ψ (not necessarily quadratic). In this section k denotes a weight parameter, not (1)'s shift. Work in a fixed good-Hecke eigenspace V with Shimura newform φ of weight `2h`, character `ψ²`. At weight `3/2` take only the orthogonal complement of the unary theta space. Let `ψ₀=ψ·χ_{−4}^h`, `G=φ⊗ψ₀⁻¹` (primitive newform convention). Its central character is trivial. On any one class C of positive squarefree units t locally equal up to unit squares at all primes dividing N, there are a single linear functional K on V and a function B on C such that

    a_t(F) = K(F) t^((κ−1)/2) B(t),       F∈V,
    |B(t)|² = |L(1/2,G⊗χ_t)|.                                        (2)

Here L has Waldspurger's fixed archimedean normalization ([primary PDF](https://mate.dm.uba.ar/~nsirolli/files/waldspurger.pdf), pp. 376–379; compare the [z59 source log](../../data/z59/walds/lit_verify.md)); no factor of the conductor is included. K could be zero. Thus the restrictions form at most one line, and **if the line is nonzero** its nonzero locations are exactly the nonvanishings on the right. No assertion identifying the signs from central values.

**Proof.** Choose `Q=2^r` with `r≥5` and `r−1>v₂(N)`. Take an even primitive character η of conductor Q sending 5 to a primitive root of unity of order `2^(r−2)`; its square has conductor `2^(r−1)`. Twist **the half-integral form**:

    F′(z) = Σ_n η(n) a_n(F) exp(2πinz).

This is cuspidal of character `ψ η²` at level `NQ²`. Indeed write the twist as the sum of translates by `a/Q` with weights `conj η(a)` divided by the Gauss sum of `conj η`. For `γ=[u,v;c,d]∈Γ₀(NQ²)` move the translate past γ, obtaining a new translate by `a′/Q` on the right with `a′≡a d² mod Q`. The new integral matrix on the left has bottom row `(c,d−ca′/Q)`. Its lower-right entry agrees with d modulo N, 8 and all odd primes dividing c. Thus the theta multiplier has unchanged scalar by quadratic reciprocity (take `c>0` by changing lift; translations are immediate), and the linear factor at the translated argument is `cz+d`. Reindexing gives `η²(d)`. Rational translation preserves exponential decay at rational cusps after changing cusp chart, since in these charts the conjugated map fixing infinity is upper triangular.

At almost all odd primes ℓ the good `T(ℓ²)` eigenvalue becomes `η(ℓ)² a_ℓ(φ)` by the three-term Hecke formula. In weight `3/2` the twist still has no unary component: at sufficiently good primes the unary eigenvalues have absolute value `ℓ+1` (apply the formula to `Σ ξ(m)m q^{s m²}`), whereas these have absolute value at most `2√ℓ`. Use the Hecke-stable decomposition as in [TERNARY](../../Z58_TERNARY.md) §3. Hence the new Shimura form is `φ′=φ⊗η²`. If every F′ is zero, (2) is trivial with K zero. Otherwise the new space satisfies (H1) by Waldspurger's Prop. 2 (Flicker). Now `ψ′₀=ψ₀ η²` has conductor divisible by 16, so **(H2)(b) holds regardless of the initial local type at 2**. The compensating twist is exact:

    φ′ ⊗ (ψ′₀)⁻¹ = G.

Apply Waldspurger Thm 1 to the new space. The same function `A(t)` occurs throughout it and `A(t)²=L(1/2,G⊗χ_t) ε(1/2,(ψ′₀)⁻¹χ_t)`, the latter Dirichlet epsilon of absolute value one. At level primes the local factors are constant on C by unit-square invariance; no new level prime was introduced. Away from the level the factors are one for squarefree t, by pp. 377–379 (the newform level divides the level of any nonempty summand there). Thus a single scalar per F′ suffices after removing `A(t)t^((κ−1)/2)`. Take `B(t)=A(t)/η(t)`; the scalar is linear in F by evaluating at any t with `B(t)≠0`, and take K zero if no such t exists. ∎

**Consequence at the prescribed p.** Every t in the local class of 1 is `1 mod 8` and a unit square at the primes of the conductor of G. So `χ_t(−cond G)=1` and the sign of G is unchanged by twisting by `χ_t` (WALDS §2 (IK)). If the base sign is −1, (2) kills the entire class, with **no** additional (W-loc) assumption. If the class contributes but the coefficient at 1 vanishes, then the base central zero has even order at least two. This sharpens the qualifications in WALDS W1′, W3, W4 and [SIGNED](../../Z60_SIGNED.md) §5 for these unit classes. It does not upgrade W5 to validity or imply anything at p from the average over other twists. In particular a prime-dependent change of bad-prime set could move p outside the class; it would still require an independent source of (1). The auxiliary twist above does not change the odd support at all.

## 3. A one-sided test *after* all cancellations, avoiding even the square indices

The goal here was to realize a signed cusp coefficient as a charge on integral ES solutions. [SIGNED](../../Z60_SIGNED.md) §5 explicitly leaves independent validity of a weighted sum open. The natural strength of such an identity matters. Suppose it works on **squarefree arguments**, not just primes, and not necessarily at any square. There is a scale obstruction even to **one-sided** charging, and in rank three it rules out a fixed rational decoder for surviving terms even after arbitrary cancellations. Compare [SIGN_IDENTITY](../../SIGN_IDENTITY.md) Thm 2.2 (equality with four particular arithmetic functions), [POINTWISE_TERNARY](../../POINTWISE_TERNARY.md) §2 (power-size input supply; its `n^(1/4)` fibre loss at rank three would not suffice here). Neither a sign theorem on primes nor equidistribution of solutions is used.

**Setup.** Let F be a fixed holomorphic cusp form of weight `κ=h+1/2`, integer `h≥1`, on `Γ₁(N)`, `4|N`, with the usual theta multiplier; arbitrary mixtures of characters are allowed. At weight `3/2` take the orthogonal complement of unary thetas. Fix M divisible by `8N`, optionally also by 840, and restrict to `n≡1 mod M`. Let

    s=(κ−1)/2,      c(n)=a_n(F) n^(−s).

Require the coefficients on this progression to be real and not all zero at squarefree indices. This last condition is automatic if one of its primes contributes. One can instead start with a real part by conjugating Fourier coefficients and averaging. The unary part if present is to be dropped: on large squarefree inputs it is absent anyway.

**Claim.** For either choice of sign and every `ε>0`, at `≫_{F,M,ε} X^(1−ε)` squarefree `n∈(X,2X]`, `n≡1 mod M`,

    ±a_n(F) > X^(s−ε).                                              (3)

Consequently for any `δ>0` even the one-sided estimate

    a_n(F) ≤ C n^(s−δ) T(n),        T(n)=f_I(n)+f_II(n)               (4)

fails on `≫_{F,M,δ,C,ε} X^(1−ε)` such inputs for each `ε>0`. Here T counts **strict** Type I and II as in [Elsholtz–Tao](../../sources/elsholtz-tao-1107.1010.pdf) pp. 3–4, not all solutions of composite n. Indeed `Σ_{n≤2X}T(n)≪X log³X` by their Thm 1.1; use (3) with exponent loss less than `min(δ/3,ε)`. This is a falsifier for an arithmetic identity, **not** a transfer by averaging n to the prescribed prime.

**Inputs to (3).** In addition to §2: classical Rankin–Selberg unfolding and the simple Eisenstein pole at 1 on a fixed congruence group, Wiener–Ikehara, Petersson adjointness (normality) of the good half-integral Hecke operators, Heath-Brown's quadratic large sieve (1995 Thm 1), and the classical approximate functional equation for a primitive weight-`2h` newform twisted by a fundamental discriminant coprime to its level. The following proof gives the details of the restriction to one progression, nondegeneracy and the moment losses. No novelty is claimed for the sign estimate. Compare [the z59 source log](../../data/z59/walds/lit_verify.md) item 11 on a different sign-change problem.

### 3.1. Squarefree second moment

Project F to `n≡1 mod M` by averaging twists by characters modulo M. This gives another cusp form, at a fixed level with the same prime support as M. Indeed additive reindexing as in §2 works for any finite periodic twist by characters: for an imprimitive character use its finite Fourier expansion instead of the primitive Gauss formula; the translation coefficients transform by the same permutation. If necessary enlarge the level by an extra power of 2. Each original eigenspace remains cuspidal with cuspidal Shimura lift (as in §2). Write the projected form as the sum of components indexed by pairs of nebentypus and primitive Shimura newform, combining all copies for one pair. Each component is supported on units at the primes of M, since each character twist in the projection is. At least one component has some nonzero squarefree coefficient.

For fixed z remove all coefficients divisible **in index** by `ℓ²` for each prime `ℓ≤z`. This preserves these component labels away from the enlarged level: the complementary projection onto multiples of `ℓ²` is the equal average of translates by `j/ℓ²`, and commutes with the three-term Hecke action at all other good primes. It preserves the nebentypus inflated to the larger level by the permutation in §2. Distinct components remain Petersson-orthogonal, by diamonds and by normality at almost all primes with the good eigenvalues (a distinct newform pair with the same character differs at some such prime). For a fixed cusp form H let `c_H(n)=a_n(H)n^(−s)`. Rankin–Selberg gives

    Σ_{n≤Y} |c_H(n)|² = (R(H)+o_H(1))Y,

where R is a positive constant times the squared Petersson norm at the common level. This is the ordinary unfolding of `y^κ |H|²` against the real-analytic Eisenstein series at infinity; the Dirichlet series of the displayed nonnegative terms acquires just the pole at one on `Re z≥1`, with nonzero residue for `H≠0`. For the finitely sieved total the residues therefore add. No uniformity in the raised level is used.

For one component H of the projection before sieving, take z larger than all its exceptional primes. On writing `n=m² t` with t not divisible by any `ℓ²` for `ℓ|m` and all `ℓ|m` larger than z, the Hecke recurrence gives

    |c_H(n)| ≤ τ(m)² |c_H(t)|.

Indeed the normalized local generating function has denominator `(1−αU)(1−βU)` with `|α|=|β|=1`, numerator `1−bU` with `|b|≤ℓ^(−1/2)` (zero b if `ℓ|t`), by Deligne and the half-integral Hecke formula. The coefficient at degree j is bounded by `2(j+1)` for `j≥1`. Write `H_z` for the finitely sieved component. Among indices of `H_z` the nonsquarefree ones have `m>z`, where now `m²` is the largest square dividing n and t is squarefree. Their upper limiting second moment divided by Y is at most

    R(H_z) Σ_{m>z} τ(m)^4/m².

For each m bound the inner sum by the full second moment of `H_z` up to `Y/m²`; take limits by domination, since at fixed z that sum is `O_{H,z}(Y/m²)`. The tail factor is below `1/2` for fixed z sufficiently large. A component with a nonzero squarefree coefficient has `R(H_z)>0` for every z. Thus its squarefree second moment has positive lower limiting density. The squarefree second moment for the **sum** agrees up to `o(Y)` with the sum of the component moments: first compare the finitely sieved sums, then let z tend to infinity. The tails above tend to zero uniformly in limiting density since `R(H_z)≤R(H)` by deletion and the number of components is fixed. The same argument on `(X,2X]` gives `≫X`, taking the tail factor below `1/4` and using the upper cutoff `2X`.

### 3.2. Fourth and signed first moments

On the squarefree arguments of interest, (2) for the original components implies

    Σ_{X<n≤2X, sf, n≡1 (M)} |c(n)|⁴ ≪_{F,M,ε} X^(1+ε).             (5)

To spell out the analytic input, here `χ_n` is primitive of conductor n, coprime to `cond G`; the conductor of the newform twist in (2) is `n² cond G` by (IK). Its normalized central value is a bounded fixed multiple of a sum of two smoothed Dirichlet polynomials with coefficients `λ_G(j) χ_n(j)/√j` or conjugates, root numbers of modulus one, and weights of the form `V(j/(C_G n))`. Use the usual approximate functional equation with even auxiliary factor `exp(z²)`: shift the completed Dirichlet integral with `exp(z²)/z` from `Re z=2` to `−2`, and reflect using the functional equation. Thus the weights have rapidly decreasing Mellin kernels on any fixed positive line, and decay faster than every power at infinity. Cut the polynomials at `J=X^(1+η)` for arbitrarily small fixed η, with negligible error, and separate n by Mellin inversion on `Re z=η`. At any imaginary part the ℓ² norm over squarefree n in the progression of the resulting polynomial, before the factor `O(X^η)` from the weight, is

    ≪_ε (X+J)^(1/2) (XJ)^ε.

Indeed write `j=a² b`, b squarefree, and split off 2 from b if necessary. For each a take the norm only on `(a,n)=1`. The remaining odd squarefree variable `b₀≤J/a²` has character `(b₀/n)` by reciprocity; `χ_n(2)=1`. The squared coefficient norm is `≪_ε J^ε /a²` by `|λ_G(j)|≤τ(j)`. Apply Heath-Brown's quadratic large sieve on this variable and sum norms over a by triangle, absorbing logarithms. Integrate with the rapidly decreasing kernel and shrink η and ε as needed. This proves (5) without a prime-twist estimate.

For a fixed smooth W supported in `(1,2)` we have, for example,

    Σ_{n sf, n≡1 (M)} c(n) W(n/X) ≪_{F,M,W} X^(1−1/25).             (6)

Use the projected cusp form, and `μ²(n)=Σ_{d²|n} μ(d)`. For `d>X^.1`, there are `O(X^.9)` index–divisor incidences. By Cauchy, the unsieved second moment and the divisor bound their contribution is `O(X^(.95+o(1)))`. For smaller d impose divisibility by additive Fourier averaging at `a/d²`. Write `W(u)u^(−s) exp(2πu)` as a Fourier integral. This samples the cusp form at `a/d²+(v+i)/X`, times `X^(−s)`, with rapidly decreasing weight in v. Outside `|v|≤X^.1` use the global bound `O_F(X^(κ/2))`. Inside, upon moving the reduced cusp to infinity the imaginary part is at least `X/(d⁴(1+v²))≫X^.4`. Exponential decay in the finitely many cusp charts beats every power of X (the weight factor is polynomial). This proves (6).

Choose W nonnegative and equal to one on a closed subinterval of positive length. The argument in §3.1 gives `Σ W|c|²≫X` on the same restricted set (take z large depending on the interval). Interpolation with (5) gives `Σ W|c|≫_ε X^(1−ε)`; by (6) each sign contributes that order as a lower bound. Discard values `|c|≤X^(−ε/4)` using the preceding lower bound with exponent loss `ε/8`, then apply Cauchy and the second moment upper bound. This proves (3). ∎

## 4. What (4) costs a signed ternary decoder

Here is a concrete structural consequence for the scale of the uncancelled terms. Suppose `κ=3/2+j`, `j≥0` integral. At each squarefree `n≡1 mod M`, allow arbitrary cancellations and arbitrary side tests on a fixed finite collection of ternary shells

    Q(v)=a n+b,          v∈ℤ³,

with fixed rational positive-definite Q, fixed rational `a>0,b`; fixed lattice cosets are allowed by clearing denominators. Each surviving positive term has size `≤n^(j/2+o(1))` (e.g. a fixed harmonic polynomial of degree j), with at most `n^o(1)` copies per v. Require that their sum dominate `a_n(F)` **from above**. Require a strict Type I or II decoder for each such positive term by a fixed finite menu of rational functions in v,n of bounded degree with rational coefficients, with no restriction on the sets where the formulas are applied. Nonconstant-on-shell branches can even have n-dependent coefficients of bounded degree in v. These hypotheses are impossible if F is as in §3 with some nonzero squarefree coefficient in this progression, **taking M sufficiently divisible for the fixed constant branches**. In particular a candidate intended for every large hard prime cannot avoid the nonzero-coefficient test by this choice of M.

**Fibre bound.** For every fixed output, on one shell, one nonconstant branch uses at most `O_ε(n^(1/8+ε))` v, uniformly in the output and the branch coefficients. Take one nonconstant coordinate and clear its denominator in the fibre equation. The resulting polynomial cuts the irreducible quadric properly. By Bézout there are boundedly many irreducible curves of bounded degree. Components not defined over the reals have only boundedly many real points by intersecting with their conjugates. A real component has even degree: intersection at infinity counts its degree with multiplicity, and the definite ternary form permits no real point there. At degree at least four use [POINTWISE_TERNARY](../../POINTWISE_TERNARY.md) §2 input (P), Pila's affine curve bound, in the `O(√n)` box. A degree-two component is planar. Three noncollinear integral points determine a plane with integer coefficients of height polynomial in n (if absent there are at most two points). Eliminate one coordinate using the plane and clear denominators. Completing squares in the remaining two coordinates injects the integral points into solutions of `U²+D V²=B` with positive integer D and integer B both of polynomial height. Indeed the binary quadratic part is positive definite, and its matrix inverse times the linear part gives a rational translation of polynomial height; scale to integral coordinates before ordinary diagonalization. For `B>0` the principal ideals of `U+√(−D)V` in the maximal imaginary quadratic order divide `(B)` and have at most six generators each. Thus the count is `O_ε(n^ε)` by the divisor bound uniformly in D; `B≤0` is immediate. ∎

A fixed branch constant on infinitely many shells has output rational in n alone there, apart from finitely many n. For instance reduce numerator and denominator modulo the quadric by division in a coordinate with nonzero quadratic coefficient. Proportionality of the two remainder vectors specializes via polynomial minors, and their scalar ratio is rational in n. By fixing M suitably no such branch works at arbitrarily large `n≡1 mod M`: integrality infinitely often forces polynomials by division with remainder and bounded coefficient denominators. Then at 1 they have integral values if M clears those denominators. The reciprocal identity holds identically, and positivity extends down the positive ray since each positive denominator exceeds `n/4` throughout the connected interval of positivity from infinity (compare [CAT4](../z117/CAT4.md) §12). This is impossible at 1. As usual, **arbitrary n-dependent constants** are not covered.

Hence even allowing every strict solution in every ordering, total positive surviving weight is at most

    n^(j/2+1/8+o(1)) T(n),

where `s=j/2+1/4`. This would give (4), a contradiction. This is not a deduction from absolute multiplicity before cancellation; the hypotheses concern only what is left. For real quadratic-character theta-class mixtures with zero genus contribution on the unit-square class, the cusp input is exactly the regime left by [SIGNED](../../Z60_SIGNED.md) §§2–4 and [CAT4](../z117/CAT4.md) §7. Unary terms cannot affect the contradiction at large squarefree n. If the identity charges `R(n)` instead of strict solutions, the same proof applies with its elementary mean `Σ_{n≤X}R(n)≪X log²(2X)` by `uBC≪X` and divisor summation; do not identify starred terms with strict solutions at arbitrary composites.

**Limit.** The conclusion concerns identities or inequalities on the stated squarefree inputs. It does not exclude a prime-only decoder, a bare support implication with no multiplicity control, a growing level, an unbounded algebraic menu or a differently normalized weight. In particular the unweighted truth of ES at composites gives no such identity. There is no step here inferring a sign on the primes from a sign distribution on squarefree integers.
