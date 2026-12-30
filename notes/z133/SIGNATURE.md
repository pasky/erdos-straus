# SIGNATURE — what has to survive cancellation to decode an integral term

## §0

Result (§§2,5–7): For a finite menu under signed T1 as in §5, every member F with nonzero Eisenstein vector has `a_p(F)<0`, cusp included, on a common set of primes `p≡1 mod M` of positive lower relative density among all primes; a zero vector leaves only even-order base central zeros for contributing squarefree cusp lines on this progression.

Result (§§3–4): For a fixed nonunary cusp form contributing on the squarefree progression, one-sided small-multiplicity charging to strict ES witnesses or raw Type I/II tuples fails even after cancellation. This excludes §4’s fixed finite rational-function menu on definite ternary shells of weight `3/2+j`, with surviving terms of size `≤n^(j/2+o(1))` and `n^o(1)` copies per vector, **on squarefree inputs** `n≡1 mod M` with M sufficiently divisible after fixing the menu, not on primes alone.

Label: PROVED rel. Waldspurger (1981) §§I.1–4 (including the Shimura and Flicker propositions), classical theta transformation, twisting (compare Shimura 1973 Lemma 3.6), Shimura’s good `T(ℓ²)` formula, cuspidality off unary theta at weight `3/2` (Niwa via TERNARY §3), newform twists, Deligne (weight two in §2) and the root-number formula in [WALDS](../../Z59_WALDS.md) §2. §§3–4 also use Deligne in weight `2h`, Rankin–Selberg unfolding and Eisenstein pole, Wiener–Ikehara, Heath-Brown’s quadratic large sieve (1995 Thm 1), approximate functional equation, Elsholtz–Tao Thm 1.1, Pila 1995 Thm A and elementary conic and ideal estimates. §§5–7 additionally use §5’s fixed-level spectral inputs, Dirichlet L-functions, PNT, Siegel–Walfisz, Pólya–Vinogradov, Deligne and standard and contragredient Rankin–Selberg L-function holomorphy/nonvanishing at one for arbitrary nebentypus (simple diagonal pole; Jacquet–Shalika, Ogg/Shahidi); §7 uses §2. No GLN or GRH input.

Scope: No prime-twist nonvanishing theorem, prime-only cusp sign assertion, or payment at every prescribed prime. No priority claim. §1 restates the Type II decoder and identifies its KIT lift. §2 removes (H2)/anchor in the one-line test on any squarefree unit class; the root-number conclusion is for the class `𝒞₁` of 1 (local squares at every level prime). §§5–7 do not require a quantitative identity.

Review: independent cross-lab Opus, all ACCEPT-WITH-FIXES. Pins identify the note reviewed and each report. No external review, Lean check or priority audit; `a18687c5b` and later editorial fixes not included.

* [A](../../data/z133/xreview/REVIEW_SIGNATURE_OPUS.md) (`1c5173cca`) on `d5079e0e6` §§1–2: Waldspurger pp. 376–379 statements, dyadic twist and decoder by hand, replay of 925 Type II solutions at 86 primes `1 mod 8` through 2600 plus 3361. Not the source proofs, Shimura lemma text or IK formula afresh.
* [B](../../data/z133/xreview/REVIEW_SIGNATURE_OPUSB.md) (`210c2e811`) on `4df970878` §§1–4: hand review of moments and rational fibres, bounded decoder checks at primes `1 mod 8` below 20000, conic sanity check at 2017 (larger toy hit its memory limit). Checked ET statement, not the other analytic source texts or numerical moments.
* [C](../../data/z133/xreview/REVIEW_SIGNATURE_OPUSC.md) (`839648624`) and [D](../../data/z133/xreview/REVIEW_SIGNATURE_OPUSD.md) (`c596df893`) on `5db77630f` §§5–7: spectral argument, cusp matrices, local factors, prime tail and §7 by hand, symbolic/numerical matrix and Gauss-sum checks and three-square comparisons. Compactness sketch plausibility only; no coset modularity or Waldspurger re-audit.
* **Sign gap and recheck:** C and D independently found the reversed h-one sign in §6 (12)–(13) of the §§5–7 proof. At `A=0,e≠0` the old quadratic target `1−δ` gave a **positive** main term, not negative. `38a5aaa63` corrects to `R(c²)≤−|R(c)|`, a strictly negative quadratic sum and target `1+δ`. [E](../../data/z133/xreview/REVIEW_SIGNATURE_OPUSE.md) (`b6f600fdf`) on `38a5aaa63` confirmed the fix, full §6 logic incl. (14) and mixed menus, and the `d5bbae881` additions in §§1,4 incl. raw tuples. Replays: six tuples, `b=1` miss at 2521 and the mod-56 sign check. Not a re-audit of §§2–3,5,7 or the other restricted misses.

Triage: BARRIER-SCOPED. §2 upgrades WALDS W3 and removes W1′/W4’s qualification for the modulus test only. Merge §§3–4 with POINTWISE_TERNARY/SIGNED, §§5–7 with SIGNED/CAT4; coset scope in §5.

STATUS delta: none.

## 1. Before using a central value

Fix a prime `p≡1 (8)`. As in [GEOM_LATTICE](../z84/GEOM_LATTICE.md) §§2–4 a suitable term can supply positive `e,b,A` with

    A | p+4eb²,      A≡−1 mod 4eb.                                   (1)

Put `f=(A+1)/(4eb)`, `k=(p+4eb²)/A`, `d=fk−b`, `x=ebd=(p+k)/4`. Thus d is positive and `(x,p·ebf,p·edf)` pays Type II since `k f=b+d`. This is a direct output; no incoming debt or retained slot. In fact `k≤kf=b+d≤2bd≤2ebd=(p+k)/2` gives `k≤p`, with equality only if `e=b=d=f=1`, impossible for our primes. In the lift notation of [KIT](../z132/KIT.md) §1 take `G=e, u=b, T₀=p`; indeed `k|p+4eb²`, `k≡3 mod 4`, `d_KIT=gcd(b,x/e)=b` (not the d here), credit eb, debt one. The decoder does not require the old small-height coincidence of [HINGE](../z132/HINGE.md) §6. The open part is **making such a term survive**. A nonzero unmarked representation number or period is not a solution. In particular removing (H2) below changes only the test on the source, not this arithmetic condition.

| Screen | Use |
|---|---|
| F1 odd squares | For an odd square `n=m²` in place of p, (1) is impossible: `gcd(A,4eb)=1` and `−4eb²≡m² mod A` force `(−e/A)=+1`; `A≡−1 mod 4e` gives −1 by reciprocity. For `p=m²+j` no such blanket vanishing is used. |
| F2 numerator eight | The decoder outputs only `4/p`. The normalized level is `e·gcd(b,d)²`, the multiplier after reducing b,d by their gcd. It must be even to halve all three denominators (GEOM_LATTICE §4). No such parity is forced, and no `8/p` output is predicted at 241 or 131 (the latter outside the prime class). |
| F3 composite | The raw shape need not be strict. A nonzero automorphic coefficient by itself is not a claim about 105 or 4545. |
| F4 restricted | (1) allows full Type II, not just ★ (miss at 409), `b=1` (miss at 2521) or `II₁` (miss at 3361). No isolated level or sign is claimed to work. |

For direct checks, the tuples `(p;e,b,A;k,d)` can be taken as `(409;1,1,7;59,117)`, `(2521;11,2,87;31,29)` and `(3361;5,5,99;39,34)` respectively. The near-square `241=15²+16` has `(241;1,1,7;35,69)` and 131 has `(131;1,1,3;45,44)`; none of those five demonstrations uses an even normalized level. The same algebra at `(105;3,3,71;3,3)` gives `x=27`, **not** coprime to 105. The raw Type II criterion itself fails at 4545 ([FRONTIER](../../FRONTIER.md) §4.14). These are decoder checks by substitution or cited controls, not sources of new terms.

## 2. Remove the dyadic exception on squarefree units

Use [WALDS](../../Z59_WALDS.md) §§2–3, with odd `k=2h+1≥3`, weight `κ=k/2`, level N divisible by four, even nebentypus ψ (not necessarily quadratic). In this section k denotes a weight parameter, not (1)'s shift. Work in a fixed good-Hecke eigenspace V with Shimura newform φ of weight `2h`, character `ψ²`. At weight `3/2` take only the orthogonal complement of the unary theta space. Let `ψ₀=ψ·χ_{−4}^h`, `G=φ⊗ψ₀⁻¹` (primitive newform convention). Its central character is trivial. On any one class C of positive squarefree units t locally equal up to unit squares at all primes dividing N, there are a single linear functional K on V and a function B on C such that

    a_t(F) = K(F) t^((κ−1)/2) B(t),       F∈V,
    |B(t)|² = |L(1/2,G⊗χ_t)|.                                        (2)

Here L has Waldspurger's fixed archimedean normalization ([primary PDF](https://mate.dm.uba.ar/~nsirolli/files/waldspurger.pdf), pp. 376–379; compare the [z59 source log](../../data/z59/walds/lit_verify.md)); no factor of the conductor is included. K could be zero. Thus the restrictions form at most one line, and **if the line is nonzero** its nonzero locations are exactly the nonvanishings on the right. No assertion identifying the signs from central values.

**Proof.** Choose `Q=2^r` with `r≥5` and `r−1>v₂(N)`. Take an even primitive character η of conductor Q sending 5 to a primitive root of unity of order `2^(r−2)`; its square has conductor `2^(r−1)`. Twist **the half-integral form**:

    F′(z) = Σ_n η(n) a_n(F) exp(2πinz).

This is cuspidal of character `ψ η²` at level `NQ²` (compare Shimura, *On modular forms of half integral weight*, 1973, Lemma 3.6; locator not independently rechecked). Indeed write the twist as the sum of translates by `a/Q` with weights `conj η(a)` divided by the Gauss sum of `conj η`. For `γ=[u,v;c,d]∈Γ₀(NQ²)` move the translate past γ, obtaining a new translate by `a′/Q` on the right with `a′≡a d² mod Q`. The new integral matrix on the left has bottom row `(c,d−ca′/Q)`. Its lower-right entry agrees with d modulo N, 8 and all odd primes dividing c. Thus the theta multiplier has unchanged scalar by quadratic reciprocity (take `c>0` by changing lift; translations are immediate), and the linear factor at the translated argument is `cz+d`. Reindexing gives `η²(d)`. Rational translation preserves exponential decay at rational cusps after changing cusp chart, since in these charts the conjugated map fixing infinity is upper triangular.

At almost all odd primes ℓ the good `T(ℓ²)` eigenvalue becomes `η(ℓ)² a_ℓ(φ)` by the three-term Hecke formula. In weight `3/2` the twist still has no unary component: at sufficiently good primes the unary eigenvalues have absolute value `ℓ+1` (apply the formula to `Σ ξ(m)m q^{s m²}`), whereas these have absolute value at most `2√ℓ`. Use the Hecke-stable decomposition as in [TERNARY](../../Z58_TERNARY.md) §3. Hence the new Shimura form is `φ′=φ⊗η²`. If every F′ is zero, (2) is trivial with K zero. Otherwise the new space satisfies (H1) by Waldspurger's Prop. 2 (Flicker). Now `ψ′₀=ψ₀ η²` has conductor divisible by 16, so **(H2)(b) holds regardless of the initial local type at 2**. The compensating twist is exact:

    φ′ ⊗ (ψ′₀)⁻¹ = G.

Apply Waldspurger Thm 1 to the new space. The same function `A(t)` occurs throughout it and `A(t)²=L(1/2,G⊗χ_t) ε(1/2,(ψ′₀)⁻¹χ_t)`, the latter Dirichlet epsilon of absolute value one. At level primes the local factors are constant on C by unit-square invariance; no new level prime was introduced. For `ℓ∤N` we have `ℓ≠2`, local exponent zero in each summand, `ℓ∤cond ψ′₀`, and `ℓ∤M(φ′)` since the newform level `M(φ′)` divides `NQ²/2`. Thus pp. 377–379 give the general-case factor `c_ℓ⁰(t)=1` at `v_ℓ(t)≤1`. Thus a single scalar per F′ suffices after removing `A(t)t^((κ−1)/2)`. Take `B(t)=A(t)/η(t)`; the scalar is linear in F by evaluating at any t with `B(t)≠0`, and take K zero if no such t exists. ∎

**Consequence at the prescribed p.** Every t in the local class of 1 is `1 mod 8` and a unit square at the primes of the conductor of G. So `χ_t(−cond G)=1` and the sign of G is unchanged by twisting by `χ_t` (WALDS §2 (IK)). If the base sign is −1, (2) kills the entire class, with **no** additional (W-loc) assumption. If the restriction of F to this class is nonzero but its coefficient at 1 vanishes, then the base central zero has even order at least two. This sharpens the qualifications in WALDS W1′, W3, W4 and [SIGNED](../../Z60_SIGNED.md) §5 for these unit classes. For W4(b) this is the **modulus** statement `|B|²=|L|`, not the original epsilon phase: the auxiliary twist changes the Dirichlet epsilon and B includes division by η. It does not upgrade W5 to validity or imply anything at p from the average over other twists. In particular a prime-dependent change of bad-prime set could move p outside the class; it would still require an independent source of (1). The auxiliary twist above does not change the odd support at all.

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

with fixed rational positive-definite Q, fixed rational `a>0,b`; fixed lattice cosets are allowed by clearing denominators. Each surviving positive term has size `≤n^(j/2+o(1))` (e.g. a fixed harmonic polynomial of degree j), with at most `n^o(1)` copies per v. Require that their sum dominate `a_n(F)` **from above**. Require a strict Type I or II decoder for each such positive term by a fixed finite menu of rational functions in v,n of bounded degree with rational coefficients, with no restriction on the sets where the formulas are applied. Nonconstant-on-shell branches can even have n-dependent coefficients of bounded degree in v. These hypotheses are impossible if F is as in §3 with some nonzero squarefree coefficient in this progression, **taking M sufficiently divisible for the fixed constant branches**. If the charging identity is required on all those squarefree n and the source is intended to contribute at every large hard prime, it cannot avoid the nonzero-coefficient test by this choice of M (Dirichlet).

**Fibre bound.** For every fixed output, on one shell, one nonconstant branch uses at most `O_ε(n^(1/8+ε))` v, uniformly in the output and the branch coefficients. Take one nonconstant coordinate and clear its denominator in the fibre equation. The resulting polynomial cuts the irreducible quadric properly. By Bézout there are boundedly many irreducible curves of bounded degree. Components not defined over the reals have only boundedly many real points by intersecting with their conjugates. A real component has even degree: intersection at infinity counts its degree with multiplicity, and the definite ternary form permits no real point there. At degree at least four use [POINTWISE_TERNARY](../../POINTWISE_TERNARY.md) §2 input (P), Pila's affine curve bound, in the `O(√n)` box. A degree-two component is planar. Three noncollinear integral points determine a plane with integer coefficients of height polynomial in n (if absent there are at most two points). Eliminate one coordinate using the plane and clear denominators. Completing squares in the remaining two coordinates injects the integral points into solutions of `U²+D V²=B` with positive integer D and integer B both of polynomial height. Indeed the binary quadratic part is positive definite, and its matrix inverse times the linear part gives a rational translation of polynomial height; scale to integral coordinates before ordinary diagonalization. For `B>0` the principal ideals of `U+√(−D)V` in the maximal imaginary quadratic order divide `(B)` and have at most six generators each. Thus the count is `O_ε(n^ε)` by the divisor bound uniformly in D; `B≤0` is immediate. ∎

A fixed branch constant on infinitely many shells has output rational in n alone there, apart from finitely many n. For instance reduce numerator and denominator modulo the quadric by division in a coordinate with nonzero quadratic coefficient. Proportionality of the two remainder vectors specializes via polynomial minors, and their scalar ratio is rational in n. By fixing M suitably no such branch works at arbitrarily large `n≡1 mod M`: integrality infinitely often forces polynomials by division with remainder and bounded coefficient denominators. Then at 1 they have integral values if M clears those denominators. The reciprocal identity holds identically, and positivity extends down the positive ray since each positive denominator exceeds `n/4` throughout the connected interval of positivity from infinity (compare [CAT4](../z117/CAT4.md) §12). This is impossible at 1. As usual, **arbitrary n-dependent constants** are not covered.

Hence even allowing every strict solution in every ordering, total positive surviving weight is at most

    n^(j/2+1/8+o(1)) T(n),

where `s=j/2+1/4`. This would give (4), a contradiction. This is not a deduction from absolute multiplicity before cancellation; the hypotheses concern only what is left. For real quadratic-character theta-class mixtures with zero genus contribution on the unit-square class, the cusp input is exactly the regime left by [SIGNED](../../Z60_SIGNED.md) §§2–4 and [CAT4](../z117/CAT4.md) §7. Unary terms cannot affect the contradiction at large squarefree n. More generally (4) and this argument work with any nonnegative T having `Σ_{n≤X}T(n)≪_ε X^(1+ε)` for all ε. This includes the raw Type II tuples in (1) (and ★), and the analogous raw Type I tuples `d(4ebt−1)=n(b+t), k=(4ebt−1)/n∈ℕ` of [GEOM_LATTICE](../z84/GEOM_LATTICE.md) §2. For II, `n=4ebd−k≥2ebd` and `f|b+d`. For I take `b≤t` by symmetry: `n≥d(4ebt−1)/(2t)≥3ebd/2`, `m=4ebd−n` satisfies `mk=4eb²+1` since `dk=b+t`. Thus in each case `ebd≪X` and a divisor choice determines everything else. This proves the claimed total by the divisor bound. Do not identify these tuples with strict solutions at arbitrary composites.

**Limit.** The ternary decoder obstruction is for **rational functions** on the stated squarefree inputs. It does not cover arbitrary outputs depending on n alone and ignoring v, nor operations selecting divisors, gcds or factorizations of polynomial values in v outside that menu. In particular it says nothing against producing (1) from ternary data by such a divisor choice. It does not exclude a prime-only decoder, a bare support implication with no multiplicity control, a growing level, an unbounded algebraic menu or a differently normalized weight. In particular the unweighted truth of ES at composites gives no such identity. There is no step here inferring a sign on the primes from a sign distribution on squarefree integers.

## 5. Beyond lattice thetas: the full half-integral Eisenstein term

The other potential source is a *signed* combination at fixed level whose main term sees primes and odd squares differently. Here one can handle also nonquadratic characters, without assuming the coset Siegel formula (SWc) of [SIGNED](../../Z60_SIGNED.md) §4.2. The following §§5–7 are independent of (3)–(5). They require signed T1 but no bounds on multiplicity and not even a proposed decoder. Their negative conclusion is **not** a sign theorem about the remaining cusp forms.

**Theorem.** Take any finite menu of holomorphic forms F as in §3, but **not necessarily cuspidal**, weight `κ=h+1/2` with integer `h≥1` possibly different per member, real Fourier coefficients and

    a_{m²}(F) ≤ 0   for every sufficiently large odd m.               (7)

Each member is a form on `Γ₁(N)` in the theta convention, allowing arbitrary nebentypus mixtures at its one weight; take a common N divisible by four. For M any fixed multiple of `840N`, each member has one of two types:

* It has a nonzero Eisenstein vector e defined below. There is a **common** set of primes of positive lower relative density among all primes, inside `1 mod M`, where every such member satisfies `a_p(F)<0`.
* `e=0`. On `n≡1 mod M` only a cusp form remains. At squarefree n in this progression, apart from finitely many fixed indices, only components with base central zero of even order at least two can contribute, in the sense of §7.

In particular the first type alone cannot supply a positive term at every large hard prime even with a finite choice of signatures. Compared with [CAT4](../z117/CAT4.md) §7 this includes the weight-`3/2` and higher nonquadratic cases together, but yields a positive-density set rather than eventual negativity on a progression for the joint assertion. Finite support-proxy tests can use both signs in the menu when there is equality at squares. **Assessment (cosets):** the theorem applies to a fixed coset theta if placed at an integral Fourier index on such a group; no general coset modularity statement is used or proved. No assertion for sums of different weights *within* one signature, varying levels, arbitrary multipliers, integral weight (see CAT4 §13), weight `1/2`, weakly holomorphic, mock or general nonholomorphic forms. There is no separate treatment of indefinite lifts or Fourier–Jacobi sections (see SIGNED §§4.3–4.4).

**Inputs.** We use the classical theta transformation, Shimura’s `T(ℓ²)` formula, cuspidality of the Shimura lift off the unary space at weight `3/2` (Niwa via TERNARY §3), Deligne, elementary spectral theory of the weight-κ Laplacian (details below), the quadratic Gauss sum, Dirichlet L-functions including nonvanishing at 1, fixed-AP PNT, Siegel–Walfisz, Pólya–Vinogradov, and Rankin–Selberg unfolding for cusp forms. §7 uses §2 (including Waldspurger and Flicker) and the Rankin–Selberg moments in SIGNED §2 with contragredients. Specifically, in unitary normalization for weight-`2h` primitive newforms with arbitrary nebentypus, `L(z,φ)` is holomorphic and nonzero on `Re z=1` (Jacquet–Shalika), as is `L(z,φ×φ̄′)` for distinct systems (standard Rankin–Selberg theory and nonvanishing, Ogg/Shahidi; compare Sarnak, *Nonvanishing of L-functions on Re(s) = 1*, §1, cited in SIGNED §2), with a simple pole at one for identical systems. Only the behavior at one is needed here. No GLN assumption. The expansion is derived to specify the exact character and unit restrictions; no priority claim for it or for the underlying Eisenstein theory.

### 5.1. Expansion needed on the progression

Put `S={ℓ:ℓ|M}`, `U=(ℤ/M)^×`. Every nebentypus ψ here is even, by the action of `−I` in the theta convention. Write `L^S` for omission of Euler factors at S. We will have `F=E+H`, H a cusp form at the original level, and constants `e_ξ` indexed by characters of U with `ξ(−1)=(−1)^h`. Take `e_conj(ξ)=conj(e_ξ)` by taking real parts on coefficients, so E,H have real coefficients. The exact formulas on the progression are

    a_n(E)/n^(κ−1) = Σ_ξ e_ξ V_ξ(n),                                  (8)
    V_ξ(p) = L^S(h,ξχ_p)/L^S(h,ξ),                     p prime,
    V_ξ(m²) = ∏_{ℓ|m} (1−ξ(ℓ)ℓ^(−h)+ξ(ℓ)²ℓ^(1−2h)),    m squarefree.

The coefficients `e_ξ` can vanish, and `e=0` gives `a_n(E)=0` on the **whole progression**, not just the two displayed cases. We prove (8) next. The term `ξ²` cannot generally be dropped.

### 5.2. Getting the cusp constants into a Fourier series

Treat one nebentypus ψ by diamond decomposition. For reduced `x=a/q`, `q>0`, put `C(x)=lim_{y↓0} y^κ F(x+iy)`, and `C(∞)` the ordinary constant at infinity. Here temporarily F denotes just this component. C is 1-periodic at finite x and `|C(x)|≪q^(−κ)` by the finite cusp charts. Write `r=κ/2`. Work in unitary weight with the function `y^r F(z)`, `z=x₀+iy`. Form, initially for `Re w+r>1`,

    E_w(z) = C(∞) y^(w+r)
       + y^(w+r) Σ_{x=a/q∈ℚ} C(x) ((z−x)/i)^(−κ) q^(−2w) |z−x|^(−2w).

The branch is in the right half-plane. This absolutely convergent sum has the same transformation law as `y^r F`. Indeed the terms at w zero transform by transport of the principal term at the corresponding rational cusp: in a unimodular chart sending infinity to that cusp this is a constant times `y^r` in unitary slash notation, and the displayed scalar is fixed by the vertical limit. Explicitly the holomorphic factor is a constant times `(qz−a)^(−κ)`; under an integral fractional linear substitution it has the same shape with the primitive pair transformed, and comparing vertical leading terms fixes the scalar (the constant term of F in the chart is independent of real part). The extra factor is the w-th power of the chart height `y/|qz−a|²`. This argument also applies at infinity, without summing at w zero. In any cusp chart the leading term is its corresponding constant times `y^(r+w)`, the rest `O_w(y^(1−r−Re w))` at large y, by summing absolute values over numerators first.

Here are details justifying use at `w=0`, especially at weight `3/2`. The unitary operator

    Δ=−y²(∂ₓ²+∂ᵧ²)+iκ y ∂ₓ,        λ(w)=(r+w)(1−r−w)

satisfies `Δ−λ(0)=L*L` with `L=−iy∂ₓ+y∂ᵧ−r`, by integration by parts in hyperbolic measure (L lowers the weight by two). Use the Friedrichs realization on the finite-area quotient. Its bottom is at least `λ(0)`, and the kernel there consists just of `y^r` times holomorphic cusp forms: the first-order equation is holomorphy after untwisting, and the constant is not square integrable for `r>1/2`. Conversely such cusp forms are in the domain by exponential decay. This part of the spectrum is isolated from the rest since `λ(0)<1/4`. For clarity, compactly supported functions far in a cusp have quadratic form at least `1/4` times their squared norm: separate Fourier modes, including the fixed multiplier shift. The horizontal potential for frequency t is `(2πty)²−2πκty`, nonnegative sufficiently far out uniformly in the discrete frequencies, and the vertical part gives `1/4` by Hardy's inequality. This gives discreteness below `1/4` by compactness on a truncated surface. Indeed an orthonormal sequence in a spectral subspace cut off strictly below `1/4` has vanishing local L² mass by interior H¹ bounds and Rellich compactness. Localize with a smooth partition of squared sum one, into a compact piece and cusp tails. The form error is bounded by the mass on fixed transition strips times a constant, by expanding derivatives, a contradiction. These form bounds pass from compactly supported sections by closure.

Cut off the leading terms in disjoint cusp charts with smooth cutoffs equal to one high in each cusp, zero below, writing the resulting section P(w). Nonzero constants occur only with trivial cusp translation multiplier. Then `R_spec(w)=(Δ−λ(w))P(w)` is compactly supported and orthogonal to the holomorphic cusp kernel for all w: pair by parts, using exponential decay and the zero constant of each such cusp form. Initially `E_w−P(w)` is square integrable and satisfies `(Δ−λ(w))(E_w−P(w))=−R_spec(w)` by the termwise eigenfunction equation. For real w sufficiently large this gives

    E_w = P(w) − (Δ−λ(w))⁻¹ R_spec(w)

with inverse on the complement of that kernel. To see the domain statement directly, in the cusp tails the absolute convergence bound above also holds after one hyperbolic derivative, by termwise differentiation, so the difference is in the form domain by cutting off at growing heights, and its distributional Δ is in L². The formula continues locally analytically along real `w≥0` because `λ(w)<λ(0)` for w positive and the complement has a gap at zero parameter. Local smoothness and extraction of a Fourier coefficient at a fixed height follow by interior elliptic regularity (or first integrate on a compact height interval). At `w=0`, `y^rF−E_0` is in the kernel: it is in the operator domain by the same cutoff argument for `y^r F−P(0)`, and its eigen-equation follows from the formula. Thus `E=y^(−r)E_0` differs from F by a holomorphic cusp form. This does not contradict Zagier’s nonholomorphic weight-`3/2` example: here the constants came from a holomorphic F, not from arbitrary boundary data.

### 5.3. Good and bad denominator factors

The nth Fourier coefficient (`n>0`) of `E_w` in the initial range is the product of a common archimedean integral and

    Σ_{q≥1} q^(−2w) Σ_{a mod q}* C(a/q) e(−na/q),       e(x)=exp(2πix),

where the star denotes units (one term at modulus one); `e(x)` is the additive exponential in this subsection, not the vector in (8). The letters A, J and the Gauss sums `H_t` below are local to §5.3. The integral is `y^(w+r)` times the Fourier transform at n of `(y−iu)^(−κ) |y−iu|^(−2w)` in u. It converges locally around `w=0`, where it is `y^r (2π)^κ n^(κ−1) exp(−2πny)/Γ(κ)` by the gamma integral.

Write `q=b t`, b supported on S and t coprime to M. Split the argument as `A/b+B/t` in reduced parts modulo one. Writing `ε_t=1,i` according as `t≡1,3 mod 4`, the exact transformation is

    C(A/b+B/t) = C(A t²/b) t^(−κ) ψ(t) ε_t^(−2κ) (−B/t),             (9)

where the last parenthesis is Jacobi. To verify (9) take `A′=A t²`, choose the representative A negative and choose a positive multiple J of `8N` with `J≡−(B b²)⁻¹ mod t` (vacuous for t one). A determinant-one matrix mapping the primitive column `(A′,b)` to `(At+Bb,bt)` has bottom row and top-left entry

    c=b²J,    d=t−bJ A′,    u=(1+bJ(At+Bb))/t.

Indeed its top-right entry `(At+Bb−u A′)/b` is integral. The denominator at `A′/b` is t. Thus `ψ(d)=ψ(t)` and `(c/d)=(J/d)=(J/t)=(−B/t)` by reciprocity and the residue of J. The scalar in the theta transformation is `ψ(d) ε_d^(−2κ)(c/d)` and the height change contributes `t^(−κ)` in the leading coefficient. This proves (9).

For unit n the bad sum `Σ_A* C(A/b)e(−nA/b)` vanishes unless `b|M`. Indeed if `v_ℓ(b)>v_ℓ(M)` translate A by `b/ℓ` to A′ (now just for this check). One can send `(A,b)` to `(A′,b)` with lower row `(bJ,1−JA)` by taking

    J≡(A′−A)/(AA′) mod b,      J≡0 mod 8N,

possible by the valuation assumption. The top entries are `1+JA′,(A′−A−JAA′)/b`. All primes of b divide J, d is one modulo 8, and `(bJ/d)=1`; one can take A negative and J positive. The denominator at `A/b` is one and C is unchanged, whereas the exponential changes by a nontrivial ℓ-th root. This argument also works with n multiplied by any unit mod b. Consequently for `n≡1 mod M` the bad sum in (9), after changing A to `At²`, depends only on `t mod M`, via `t^(−2) mod b`. Expand it on U in **even** characters ν. The remaining factors `b^(−2w)` are a finite sum.

Set `H_t(n)=ε_t⁻¹ t^(−1/2) Σ_B* (B/t)e(nB/t)`. It is multiplicative in odd t by CRT and reciprocity, and (9) after replacing B by −B produces precisely

    Σ_{(t,M)=1} ξ(t) H_t(n) t^(−h−2w),      ξ=ψν χ_{−4}^h.           (10)

For `ℓ∤Mn`, the local series is `1+ξ(ℓ)(n/ℓ)ℓ^(−h−2w)` by the Gauss sum (higher powers vanish). At a good prime ℓ of valuation one in n the local polynomial is `1−z²`, `z=ξ(ℓ)ℓ^(−h−2w)`; at valuation two in a square n it is `1+(ℓ−1)z²+ℓ z³`. These follow by summing first over lifts mod ℓ for odd prime powers and using the Ramanujan sum for even powers. The remaining local series for any fixed n are also finite by the same summation.

For continuation to `w=0`, away from the finite set of primes dividing Mn the Euler product is `L(h+2w,ξχ_n)/L(2h+4w,ξ²)` with those primes omitted, using the square-class character `χ_n(ℓ)=(n/ℓ)` there. At h one the numerator character is odd, hence no pole; the denominator is nonzero. Thus (10) continues along the required real segment. Normalize at `n=1` by the nonzero factor `L^S(h,ξ)/L^S(2h,ξ²)`, absorbing this and the archimedean and bad scalars at zero into `e_ξ`. At a prime index p the special factor relative to 1 is `1−z` at ℓ=p, exactly the omission of p in the numerator L-function in (8). At square index with `ℓ∥m` divide the valuation-two polynomial by `1+z` to get `1−z+ℓz²`. This proves (8), also showing why zero e kills every coefficient on that progression. ∎

## 6. Turning the signed square constraints against the prime main term

For one member write

    A=Σ_ξ e_ξ,     R(c)=Σ_ξ e_ξ ξ(c)       (c∈U).

These are real. Use squarefree m made from sufficiently good primes outside S (exclude also all exceptional Hecke primes and all unary support and conductor primes). For a further good prime l tending to infinity with `ml≡±1 mod M`, (7) and (8) imply

    Σ_ξ e_ξ V_ξ(m²) ≤ 0.                                             (11)

Indeed divide by `(ml)^(2κ−2)`; the new Euler factor tends to one, and for `κ>2` the cusp term vanishes by the elementary Fourier bound `a_n(H)≪_H n^(κ/2)`. At weight `3/2` the nonunary part is `O_m(√l+1)` before division, by the Hecke recurrence and Deligne. The possible unary part divided by ml is an odd periodic function of ml: only the scale-one series can contribute. Take the two progressions so ml is ±1 also modulo its period, then average the inequalities. The same choice of excluded primes works for a finite menu.

Thus `A≤0` by m one. If `A=0`, take m a large prime in the class c and multiply (11) by `m^h`. By (8) the result is `−R(c)+m^(1−h) R(c²)≤0`. Hence, letting m tend to infinity,

    h≥2:     R(c)≥0 for every c;
    h=1:     R(c²)≤R(c),   so R(c²)≤−|R(c)| for every c.             (12)

Indeed at h one the same bound at −c has right side `R(−c)=−R(c)` by oddness. For any nonzero e at `h=1,A=0`, character orthogonality and Fourier inversion give

    Σ_{ξ²=1} e_ξ = avg_{c∈U} R(c²) ≤ −avg_{c∈U}|R(c)| < 0.           (13)

This also covers a mixture of complex characters for which simple quadratic-character isolation would not apply. For odd `h≥3`, the `A=0` case instead has R both odd and nonnegative by (12), so `e=0`.

**Primes for `h≥2`.** Choose, for each class c, a distinct prime `q_c∈[Y₀,2Y₀]` in that class for large fixed Y₀. Require all to be inert (`(p/q_c)=−1`). Require p split at every other prime outside S up to `Y₀³`, and `p≡1 mod M`. These are reduced CRT conditions. Uniformly at such large p, the absolute Euler product in (8) gives

    Σ e_ξ V_ξ(p) = A − 2 Σ_c R(c)/q_c^h + O_{F,M}(Y₀^(−2h)+Y₀^(3−3h)).

Here the forced inert ratio is `(1−ξ(q)q^(−h))/(1+ξ(q)q^(−h))`. The error is `o(Y₀^(−h))`. If e is nonzero and A is zero, some `R(c)>0` by (12) and Fourier inversion. If A is negative nothing further is needed. Thus the main term is strictly negative by a fixed normalized margin, simultaneously for these members, independent of **all further** Legendre prescriptions. For `h≥2` the cusp bound `O_H(p^(κ/2))=o(p^(κ−1))` even yields strict negativity at all sufficiently large primes of any one such fixed progression, before prescribing the h-one targets.

**Primes for `h=1`.** Take a sufficiently small fixed `0<δ<1` and prescribe target vectors

    v_ξ=1+δ  for ξ²=1,       v_ξ=1  otherwise

on the odd characters. Then `Σ e_ξ v_ξ = A + δ Σ_{ξ²=1} e_ξ`. This is strictly negative by (13) if `A=0` and e is nonzero. When `A<0` it stays strictly negative for sufficiently small δ by continuity. The same δ works for the finite menu. We need arbitrary fixed accuracy, not convergence in probability to this vector. We show that on a positive proportion of primes the ratios in (8) **approximate this target simultaneously**, even continuing the fixed preliminary prescriptions above.

First use finitely many more signs. The desired truncated products are

    P_Y(ξ)=∏_{ℓ≤Y, ℓ∉S} (1−σ_ℓ ξ(ℓ)/ℓ)⁻¹,       σ_ℓ=(p/ℓ),

where `Y>Y₀³` denotes a new cutoff. We can make them arbitrarily close to `v_ξ L^S(1,ξ)` at all odd characters with Y arbitrarily large. Take logarithms, choosing conjugate target logarithms for conjugate characters and real ones for real characters (the L-values there are positive). Beyond an arbitrarily large fixed preliminary cutoff, reached if necessary by any extension, the logarithmic increment is

    Σ_{c∈U} ξ(c) Σ_{ℓ≡c (M)} σ_ℓ/ℓ

up to an arbitrarily small error from squared reciprocal primes; the inner sums refer only to the new primes. Every conjugate-symmetric vector of logarithmic differences is such a Fourier transform of **real** coordinates, extending it by zero on even characters. In each class independently the reciprocal sum diverges and the terms tend to zero. Assign each next sign towards its real target, reaching arbitrary precision and then staying within it. This proves the finite approximation.

**Tail check on primes in the resulting progression.** Fix Y and the chosen signs, and one reduced progression modulo `M∏_{ℓ≤Y,ℓ∉S}ℓ` realizing them. Give its primes in `(X,2X]` equal mass and take X to infinity with this modulus fixed. For each odd ξ,

    limsup E |L^S(1,ξχ_p)−P_Y(ξ)|² ≪ |P_Y(ξ)|²/Y.                    (14)

The constant does not grow with the progression. Here is an elementary verification. Truncate the L-series at `X^(3/4)` by Pólya–Vinogradov, with uniform error `O_M(X^(−1/4) log X)` (the character is nonprincipal; remove the fixed missing primes). Above `T=(log X)^5` the truncated tail has mean square `o(1)` over these primes: majorize its *sum of squares* by that over all integers `X<k≤2X`, replacing `χ_p(n)` by `(k/n)` on the odd n coprime to S. In the expansion, pairs with `mn` square cost

    ≪ X Σ_{a sf} a^(−2) (Σ_{b>√(T/a)} b^(−2))² ≪ X log(2T)/T.

Other pairs cost `O_ε(X^(3/4+ε))` in total by the character bound `O_ε((mn)^(1/2+ε))` and the `1/(mn)` weights. Divide by the progression count `≫_{M,Y}X/log X`.

For `n≤T`, the first and absolute second moments of the truncated sum match to `o(1)` the random model with the fixed signs through Y and independent fair signs at the remaining primes. Indeed expand, using Siegel–Walfisz in moduli bounded by the fixed progression modulus times `T²`; the total absolute coefficient weight is `O_{M,Y}(log²(2T))` and CRT gives precisely those expectations. In this model the Dirichlet series converges at 1 in L² to the corresponding Euler product: write n as a Y-smooth part times the remaining part, and use absolute summability over smooth parts and `Σ_{m,n:mn square}1/(mn)<∞` on the rest. The random Euler tail differs from 1 by `O(Y^(−1/2))` in L², since both its mean and its absolute second moment equal `1+O(Σ_{ℓ>Y}ℓ^(−2))` by independence and expansion of each factor. This proves (14).

Take the accuracy first, then Y sufficiently large for both the approximation and (14). Markov's inequality and a finite union give a fixed positive proportion of primes in that progression with **all** the required approximations and hence all the strict negative margins. If there are no `h=1` members needing control, just use the earlier progression. Finally the cusp part cannot reverse a margin of size `c_F p^(κ−1)` except on `O_F(X^(2−κ))` primes in the dyad, by the ordinary Rankin–Selberg second moment over **all integers**. This is negligible even at `κ=3/2`. This proves the first assertion of §5, not a prime distribution theorem for cusp signs. ∎

## 7. What remains on the hard progression

If `e=0`, project H to `n≡1 mod M`. Call this cusp form J; it still has real coefficients, (7) holds also at indices projected away, and its level has no prime outside S. At weight `3/2` discard unary terms at scales other than one for good unit indices; the scale-one part vanishes by taking good prime squares tending to infinity in opposite classes as in §6, now without a main term. In detail the odd periodic coefficient is nonpositive on every unit class and hence zero. Whatever unary coefficients remain at nonunits have no role below. The finite exception allowed in §5 refers only to the finitely many unary scales t: an index `n=t·u²` of such a series can be squarefree only when `u=±1`. In fact any such `t>1` supported on level primes is already excluded on our unit progression.

Separate J into good components `(φ,ψ)` as in §2, at the common enlarged level. Writing `c_{φψ}` for their coefficients at one and `D_ψ(m)=ψ(m)χ_{−4}^h(m)`, put

    A_{φψ}(1)=1,      A_{φψ}(m)=a_m(φ)−D_ψ(m) m^(h−1)

for good primes m. Fix m equal to one or such a prime. At a fresh good prime l, (7) and the good Hecke formula at `(ml)²` give

    Σ_φ C_φ(m) a_l(φ)/l^(h−1/2) ≤ O_{J,m}(l^(−1/2)),
    C_φ(m)=Σ_ψ c_{φψ} A_{φψ}(m).

The sum is real: conjugation on Fourier coefficients exchanges the conjugate systems by the Hecke formula and orthogonal decomposition. As in CAT4 §7, weight over l by `log l/l^z`, `z↓1`. The positive part has bounded sum by this inequality; the signed sum stays bounded by standard L-function nonvanishing at one, so the absolute first moment stays bounded. By Deligne so does the second moment. But the coefficient of `1/(z−1)` in the **absolute** second moment is `Σ_φ |C_φ(m)|²`, by the simple diagonal Rankin–Selberg poles and nonvanishing for distinct systems against the contragredient; higher prime powers are bounded. Hence every `C_φ(m)=0`. First take m one, then all good primes m: character independence and Dirichlet give each `c_{φψ}=0`.

All squarefree n on the progression are in the local class of one. Apply §2 to each component. For a contributing line its base central value must vanish, and its base root number must be +1. This proves §5. In particular (3)–(4) apply to this remaining source as soon as its nonunary restriction contributes at one squarefree index, even if its nebentypus mixture arose by projection from coset thetas. ∎

## 8. Proposed export text (director only)

Line numbers below refer to `64dabdfcc:FRONTIER.md`. Keep the older stronger restrictions where they apply. In particular do **not** export the modulus calculation as an unqualified epsilon-phase formula, or the progression result as all of `𝒞₁`. The anchor alternatives in [the z59 source log](../../data/z59/walds/lit_verify.md) (last paragraph) and [SIGNED](../../Z60_SIGNED.md) §5 are superseded in this scope, not errata to those files.

**§3, WALDS, replace lines 726–733:**

> * W1′, W3, W4 (z133 upgrade, PROVED rel. `notes/z133/SIGNATURE.md` §2 incl. Waldspurger 1981 Thm 1 and Flicker). On each squarefree unit square-class at the level primes, a fixed nonunary Shimura system and nebentypus give at most one line, without (H2) or an L-anchor. A nonzero restriction on squarefree `𝒞₁(2N)` has `g(p)≠0` iff `L(½,G_φ⊗χ_p)≠0` there. The dyadic twist gives `|B(t)|²=|L(½,G_φ⊗χ_t)|`, not W4(b)’s original phase. On the class of **one** the root number is constant; sign −1 kills that class without (W-loc). Thus a contributing W1 line needs a base zero of even order ≥2. Several lines still need non-cancellation; only validity implies R-positivity, and one nonzero coefficient at a squarefree R-zero invalidates a single-line proxy.

**§3, SIGNED:** replace “Non-genus Eisenstein / general polynomial-growth objects are not classified” (780–781) by “The broader holomorphic case on a hard progression is below; general polynomial-growth objects are not classified.” Replace “Non-quadratic nebentypus: Assessment only” and the coset passage before Lemma S4 (787–789) by:

> * (z133, PROVED rel. `notes/z133/SIGNATURE.md` §§2,5–7 incl. spectral theory, Dirichlet L-functions, Siegel–Walfisz, Rankin–Selberg and Waldspurger.) For a finite menu of real-coefficient holomorphic `Γ₁(N)` forms in the theta convention (`4|N`), one weight `h+1/2` per member (integer `h≥1`), arbitrary nebentypus mixtures, under signed T1 at all large odd squares: members with nonzero Eisenstein vector (8) have `a_p<0` together on a set of positive lower relative density among primes inside `1 mod M`, `840N|M` (for `h≥2` even eventually on a further progression). With zero vector, on that progression of integers `1 mod M` only a cusp part remains, and at large squarefree indices only lines with even-order base central zeros ≥2. No prime-only cusp sign conclusion.
> * Cosets: this applies **if** at an integral Fourier index on such a group, without (SWc); no general coset modularity claim. SIGNED §4.2’s genus and termwise-recipe conclusions remain CONDITIONAL on (SWc), class by class in their original scope.

In S5 (795) replace “Under W1′'s non-zero-L-anchor / (H2) hypotheses, with Λ the full” by “By z133 SIGNATURE §2, with Λ the full”; keep **both** the full-span and `W=0` conditions. In lines 747–748 replace “(E-b) coset thetas; (E-c) mixed ψ signed combinations; (E-d) higher half-integral weight” by “(E-b)–(E-d) residual cusp/validity questions after z133 SIGNATURE (below)”. At 805 replace “non-quadratic characters; coset cusp parts” by “surviving cusp parts including non-quadratic and coset inputs in the z133 scope”.

**§4 checklist, item 1:** replace “non-genus Eisenstein / general polynomial-growth objects are not classified. So for a signed proxy, name which of these classes it is in” (952–953) by:

> general polynomial growth is not classified. **(z133, PROVED rel. `notes/z133/SIGNATURE.md` §§2–7.)** For a fixed holomorphic half-integral menu as in §3, test the full Eisenstein vector (8), even with nonquadratic characters. Nonzero-vector members fail together on a positive-density hard prime set. For the residual cusp, name the independent decoder: is it prime-only, or does it charge strict witnesses on squarefree inputs? In the latter case test its post-cancellation positive weight against (4); central nonvanishing gives no mark or sign.

**§6, merge in place:** at 1493 replace the anchor/(H2) parenthesis by “(z133 `notes/z133/SIGNATURE.md` §2, PROVED rel. Waldspurger and twisting, modulus only)” and the last sentence by “For the surviving escapes see §7 item 19.” At 1498 replace the sentence starting “Non-genus Eisenstein” by:

> (z133 `notes/z133/SIGNATURE.md` §§2–7, PROVED rel. cited inputs) For arbitrary nebentypus on the fixed holomorphic menu in §3, nonzero Eisenstein vectors force common prime failures; a contributing nonunary cusp of weight `3/2+j` cannot be majorized on all squarefree `n≡1 mod M` by `O(n^(j/2+1/4−δ))` per strict solution or raw ET tuple (`δ>0`). In §4’s definite ternary rational-function menus even after cancellations the fibre costs at most `n^(1/8+o(1))` vectors per output at term size `n^(j/2+o(1))`; not prime-only or arbitrary divisor decoders.

**§7:** in item 19 (2521–2522), replace (E-b)–(E-d) up to the semicolon before (E-e) by:

> (E-b)–(E-d) cosets, mixed characters and higher half-integral weights: seek residual cusp validity or a source outside the fixed holomorphic menu (`notes/z133/SIGNATURE.md` §§5–7, PROVED rel. cited inputs; for cosets only when realized on that group, not a proof of (SWc));

In item 20 (2543), replace “under W1′'s non-zero-L-anchor / (H2) hypotheses, with Λ” by “by z133 SIGNATURE §2, with Λ”. At 2546 replace the question before the z117 parenthesis by “whether a surviving half-integral cusp sum can be positive at all large `𝔐`-primes, and a prime-only or sufficiently high-multiplicity decoder (`notes/z133/SIGNATURE.md` §§3–7)”; at 2547 remove the standalone “non-quadratic nebentypus;”. Keep S5’s general linear condition, the conditional termwise coset caveat and the existing variable-level qualifications.
