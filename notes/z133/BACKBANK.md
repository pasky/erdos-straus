# BACKBANK — one-use products in the group of the actual payment test

## §0

Result: At each sufficiently large hard prime, one can arrange a locked arrival with a prime bank **on its own payment integer**, whose one-use products cover every quotient of order `≤exp(.2J)` separately, including the entire simultaneous small-prime part of the payment group. Here `J∼(log X)^(3/4)`, and X is the arrival scale in §1. One can actually credit a prescribed large factor and force a much smaller unrestricted minimum on a new level, **not** credit the whole debt. The full class would pay by §2.

Label: CONDITIONAL on Dedekind ERH for all number fields and the uniform Hecke explicit-formula input of [z132 KIT](../z132/KIT.md) §7.2 (including Dirichlet GRH; external verification reports as there, unrefereed; no formalization or independent verification here). Other inputs: elementary [CHARGE](../z129/CHARGE.md) §3, the Dirichlet GRH prime-character estimate as in [CUT](../z132/CUT.md) §§1–2, quadratic reciprocity, CRT, Kummer theory and conductor-discriminant as in KIT, finite abelian Fourier analysis, Erdős–Turán, the dimension-one lower linear sieve, Mertens, PNT, elementary moments and divisor bounds. No Hughes input. Sources at `64dabdfcc`. No effectivity or priority claim.

Scope: A new population, not KIT §1's concentrated alternative, and larger than its polylogarithmic scale. No passage from different subsets in every small quotient to one subset in the full group. No claim of ES, of a whole-debt transfer on the last move, or of a minimum over levels.

Review: none.

Triage: NULL (pointwise partial payment).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|Primes `3 mod 4` split for `−p` are needed in the bank and at launch; impossible for odd unit squares.|
|F2 numerator eight|The coefficient 4, its square property, and the label `4H−1` enter the locks and payment. No extra even coefficient assertion or prediction at 8/131 or 8/241.|
|F3 composites|Primality in gcds, p-twist and locks. No claim at 4545.|
|F4 restricted|Not even an integral solution is asserted, much less ★, López or II₁ at 409,2521,3361.|

All sampling, also near squares, fixes p. We use neither a positive-density assertion about p nor a pooled product across different shifts. The step beyond KIT's quotient result is to treat the **same** primes both as letters for characters of the target group and as moduli fixing two classes of its defining integer. The two classes kill a real twist that need not cancel on a single class (§5). This does not beat the full B2 test; see §6.

## 1. Statement and order of choices

Take p prime in `{1,121,169,289,361,529} mod 840`. At each direct `0<k<p`, `k≡3 mod 4`, set `x=(p+k)/4`. Minimize over positive integral lifts

    T=1 (I) or p (II),     G|x,     k|T+4Gu²,
    d=(u,x/G),     credit Gd,     debt u/d.

Take any real X with

    exp((log log p)^8) ≤ X ≤ p^.04,
    L=log p,   s=(log X)^(1/8),   J=2⌊s^6/2⌋,
    W=exp(10^−6 J),     K=exp(.2 J).

Thus `L≤exp(s)`; the estimates are uniform as s grows and numerically vacuous (even `log P/log X<.01` in the proof requires s above 2000). Use `P` for a product of J distinct primes `r∈(exp(20s),2exp(20s)]`, all `≡−1 mod 64`. We can choose these r and one more prime `h∈(exp(21s),2exp(21s)]`, `h≡p mod 64`, all split for `−p`, **before** choosing the arrivals. Set `A=hP`, `Q=1024X/A`. In particular `log A=(20+o(1))s^7`.

There are `≫ X 2^J/(A s^20)` pairs `(z,q)` of an integer `X<z≤2X` and a prime `Q<q≤2Q`, `q≡−1 mod 64`, with

    b=16z,   N=p+64z²,     m₀=Aq|N,      H=(m₀+1)/4.

They give the two Type II unrestricted minima of §2 with (exhibited credit, minimum debt) `(1,H) → (H,b)`, `H>4b`. The integer z is odd squarefree, free of primes `≤W`, with at least two distinct prime factors in `(W,W²]`. A given z has at most `O(L/log X)` such q, so there are `X^{1−o(1)}` distinct b.

**Tied coverage.** For a `1−o(1)` fraction of these pairs (uniform weights), put `G_z=(ℤ/z)^×`. For each `t=1,h` take the actual one-use divisors of N

    m=t q ∏_{r∈S} r,       S⊆{r:r|P},   |S| even.                      (1)

In **every** quotient of `G_z` of order `≤K` these products attain every class, with relative error `o(1)` from uniform under a uniform even subset. In particular use the projection to the product of **all** primary components of `G_z` at primes `≤exp(s)`, called B below. One may simultaneously prescribe the reduction modulo **any two** primes `u,v|z` in `(W,W²]`, subject only to compatibility with B. This is coverage on the quotient image, not independent values on a product with common factors. The subsets may depend on all these choices.

Thus at `t=h` one can force `m≡−p mod 64` and `−p` on B and at both u,v by a single subset. The other prime components are still open. At `t=1` one can force `m≡−1 mod 64`, `−1` on B and at u, but **not** `−1` at v. This gives another Type II minimum with credit `16d` and debt `z/d`, where `u|d|z` and `v∤d`. It reduces debt by a factor `16d>16W`, leaving at least v unpaid. The new credit is a proper divisor of the old debt; this is **not** another strict whole-debt drop in CUT's sense. No old denominator is required to remain fixed.

## 2. Arithmetic transfer, before any average

At each retained `(z,q)` we require some prime `L⁸<t₀≤L¹⁶`, `t₀≡3 mod 8`, with `t₀|p+4H²` and `(H,(t₀+1)/4)=1`. Then the first two levels and lifts are

    k₀=(p+4H²)/t₀,        G=1,   u₀=H,
    k₁=(p+4H² b²)/m₀,     G=1,   u₁=Hb.

Indeed `4H≡1 mod m₀` and `4N=4p+b²`. Both levels are `3 mod 4` and direct, with `H≥256 X`. We have `t₀ x₀=p(t₀+1)/4+H²`, and `x₁=H V`, `m₀ V=p+H b²`, giving the indicated credits and debts since `(b,V)=1`.

Here is the payment test for **any** m of (1). At `t=h`, `m≡−p mod 64`. A hit `m≡−p mod z` gives `m≡−p mod 4b` and hence, at

    k′=m,      x′=(p+m)/4,      G=16,     u′=z,

we have `b|x′`, `k′|p+4G(u′)²`. This is a Type II lift with exact credit b and debt one. Explicitly put `V′=x′/b`; then `k′|V′+z` by multiplying by `4b` and using `(m,4b)=1`. With `j=(V′+z)/k′`, the denominators are `x′, p b j, 16p V′ j`. Here `m≤2048 X<p` and `k′<k₁`. This is the complementary orientation of [z131 MICRO](../z131/MICRO.md) §5 (with the extra divisibility for credit b, as in the FREESLOT exchange).

At `t=1`, `m≡−1 mod 64`. Use instead

    k₂=N/m,      x₂=(p+k₂)/4,     G=16,     u₂=z.

Indeed `m x₂/16=p(m+1)/64+z²`, so `16|x₂` and `d=(z,x₂/16)=(z,(m+1)/64)`. This is a direct level since `m≥Q` and `N=p+o(p)`, and the lift has credit `16d` and debt `z/d`. Here too a full `−1 mod z` pays; the test forcing `u|d, v∤d` does not. For the latter the coefficient-one lift with root `4z` has exactly the same debt since `(4z,x₂)=4d`.

At all three large levels `k₀,k₁,k₂`, the unrestricted lock [CHARGE](../z129/CHARGE.md) §3 applies in the indicated unpaid cases to the coefficient-one lifts. In its notation `k≥p^{.96−o(1)}`, `x/k≤p^{.04+o(1)}`, `R≤p^{.16+o(1)}`, `W_lock≤p^{.04+o(1)}` and both left sides of (2) there are `≤p^{.56+o(1)}`. Thus the credit `16d` refers to an actual minimizer at k₂. There is no need to identify the minimum by a lock at the hypothetical paid level.

## 3. Arrivals for each choice of P

We adapt [KIT](../z132/KIT.md) §2 and [CUT](../z132/CUT.md) §2. We give the parameters to separate the incidence and ambient measures. There are enough r and h by the ordinary GRH weighted prime-character error `O(√Y log²(YD))` at scale Y and modulus D, projecting the fixed class and the splitting sign (the p-twist is nonprincipal, `L≤e^s`). The same projection and partial summation give `≫Q/log X` eligible q split for `−p` in their specified class, relatively equidistributed on units modulo A and separately at the odd launch moduli `≤L³²`. Relative errors are `≪(A+L³²)L²(log X)^{O(1)}/√Q=o(1)`; no independence between these two tests is used.

A positive fraction pass the `t₀` test of §2. As in CUT, the split primes `t₀≡3 mod 8` in the indicated range with bounded `∑_{l|(t₀+1)/4}1/(l−1)` over primes l have reciprocal mass `≫1`. Indeed the total mass before the restriction tends to a positive constant by GRH; primes `l>L` cost `O(1/L)` per t₀, and for `l≤L` the reciprocal t₀-mass in `−1 mod l` is `O(1/(l−1))` by GRH. At each t₀ choose a root `4H≡1+Aq` of `p+4H²≡0 mod t₀` avoiding the zero class for q (at most one orientation fails). Exclude `1+Aq≡0 mod l` at all `l|(t₀+1)/4`; l is odd and all primes of A exceed t₀. Thus the relative mass is `≫1/t₀` and the joint upper bound for two different t₀ is `O(1/(t₀t₀′))` keeping just their root classes. Cauchy–Schwarz proves the assertion.

For each integer `1≤d≤W^110` coprime to A, measure the discrepancy on `[0,1)` of the `2^(J+2)` roots `a/m₀` of `64d²a²≡−p mod m₀`. Averaged over the original eligible split q it is `O(W^−999)`. In fact in Erdős–Turán at frequencies through `⌈W^1000⌉`, omit the q and h factors of the absolute CRT cosine product. At most `O(J/s)=o(J)` primes r divide a frequency. On averaging over q modulo P the remaining cosine factors use independent uniform units up to relative `o(1)` in the nonnegative average. The multiplier d merely permutes them. At each r the average square is `≤1/2` by summing the nontrivial doubled frequency, so the mean product is `≤(1+o(1))2^{−(J−o(J))/2}`. This beats the asserted saving even with the harmonic frequency loss. Consequently off `o(Q/log X)` primes all these discrepancies are `≤W^−500` by Markov and a union bound. Intersect with the launch successes.

For each surviving q fix distinct primes `u,v∈(W,W²]`. Count z divisible by uv with `z²≡−p/64 mod m₀` in the interval of §1, sieving out prime divisors `≤W` not dividing A (the others are automatically excluded). For squarefree `a≤W^100` supported on these sieving primes the count at `d=uva` is

    2^(J+2) ( X/(m₀uva) + O(W^−500) ).

The dimension-one lower linear sieve at level `W^100` therefore gives `≫2^J/(uv log W)` survivors, using Mertens and the negligible summed error. Summing over unordered pairs costs a bounded reciprocal factor from below by Mertens. A survivor is counted `O(s⁴)` times at most since `Ω(z)≤2·10⁶ s²`. Thus there are `≫2^J/s^10` distinct z per q. This gives `≫X 2^J/(A s^18)` incidences, counting `(z,q)` once even if multiple launches work. For a fixed z the bound `O(L/log X)` on q follows from `q|N` by size.

For deletions use the ambient mass

    M=2^(J+1) X/A,      z∈(X,2X],   z²≡−p/64 mod A.                 (2)

The residue condition gives precisely `2^(J+1)` classes. A deletion of `O(M exp(−5s))` z costs `o(M/s^18)` pairs, including the full q multiplicity and without averaging p. We may restrict the ambient count to `W`-rough z (all prime factors `>W`) when convenient. We have **not** used the incidence bound for an average of a character on q chosen after z.

## 4. Regularity of the modulus z

Off `O(M exp(−5s))` ambient W-rough z, the following properties hold. Write y for prime factors of z.

1. z is squarefree; every divisor `d>√X` has a prime `y>A^10`.
2. For distinct `y,y′|z`, `(y−1,y′−1)≤exp(10s)`.
3. For each y the part of `y−1` supported on primes `≤exp(s)` is `<exp(s³)`.

**Proof.** Throughout, each class in (2) allows `≤3X/(Ad)` multiples of d when `(A,d)=1, d≤X/A`; otherwise a nonunit d gives no multiples. For squares `y²>X/A` use the absolute count `≤2X/y²` without classes. Summing these bounds proves squarefreeness off the allowed exceptions.

For the remaining assertion of 1, greedily extract a divisor of a putative smooth d between `X^(1/4)` and `X^(1/4)A^10≤√X`. Its reciprocal sum over all `A^10`-smooth integers that large is `o(exp(−10s))`: use Rankin with `α=log(s)/(2 log(A^10))`, obtaining

    X^(−α/4) ∏_{l≤A^10, prime} (1−l^{α−1})^−1.

The log of the product is `O(√s log s)` by Mertens, while `α log X≫s log s`.

For 2 we adapt KIT §7.1, allowing overlap with A. For integers `r> X^.05` the count of z having two distinct primes `1 mod r` costs `O(X^.95 (log X)²)` without classes, by `∑_{1<y≤2X, y≡1 (r)}1/y≪(log X)/r` even ignoring primality. For `exp(10s)<r≤X^.05` and dyads `y∼U, y′∼V` (`∼` means `(U,2U]`), put `D=UV≤2X`. If `D≤X/A`, use `O(U/r), O(V/r)` choices and count multiples of their product in each class. This costs `O(X/(A r²))` per class. Otherwise fix `e=z/(yy′)≤2X/D`, a unit mod A, and impose the product class on `yy′` by characters ψ modulo A, dropping distinctness and the size coupling **before** the expansion. If ψ is not induced from `gcd(A,r)`, the sum of ψ on primes in either dyad in `1 mod r` is `O(√U (log X)^3)` or the V analogue by GRH projection (all twists nonprincipal). At most `(A,r)` characters are exceptional. Thus the count per e and class is

    ≪ D (A,r)/(φ(A) r²) + √D (log X)^6.

Here `A/φ(A)=1+o(1)` and

    ∑_{r>exp(10s)} (A,r)/r² ≪ exp(−10s) + ∑_{a|A, a>1} 1/a ≪ exp(−10s)

by expanding the gcd. The square-root error summed up to `X^.05` is power-saving since `D>X/A` and `A=X^o(1)`. Sum over e and `O((log X)²)` dyad pairs, proving 2.

For 3, a violation supplies a smooth `d|y−1` with `exp(s³)≤d≤exp(s³+s)` and largest prime `≤exp(s)` by greedy extraction. Its reciprocal sum is `≪exp(−s²+O(log s))` by Rankin with `α=1/s` as above. Count y on each dyad `U≥W` (dyads starting at W). For `2U≤X/A` count multiples of y per class, with `O(U/d)` choices. Otherwise fix `e=z/y≤2X/U` and impose the class of y modulo A and `1 mod d`; they are coprime moduli. By GRH this costs `O(U/(φ(A)φ(d))+√U (log X)^3)` per e and class. The error survives summing over **all** `d≤exp(s³+s)=X^o(1)` and `d/φ(d)≪log X`. This proves 3. ∎

Call such W-rough z regular. Every divisor f of regular z satisfies, with λ the exponent of the unit group,

    φ(f)/λ(f) ≤ ∏_{y<y′ | f} (y−1,y′−1) ≤ exp(O(s^5))=exp(o(J)),      (3)

where the product uses pairs of prime factors (check prime valuations). Thus for a fixed order `j≤K` there are `≤j exp(o(J))` characters of order dividing j on f, by the cyclic factor of order λ(f). The full B of §1 has order `≤exp(O(s^5))` by 3. Its joint image with the u,v components has order at most `|B| W⁴<K`. For v the projection to the smooth part of `(ℤ/v)^×` has nontrivial kernel, by `v>W` and 3. Thus there are compatible prescribed values at u,v as claimed, including the choice different from `−1` at v.

## 5. The same primes on both sides of the character test

For each sign `ε=±1` put

    F_ε(χ)=∏_{r|P, prime} (1+ε Re χ(r))/2.

We show that P can be chosen so that over regular z in (2),

    ∑_z ∑_{χ mod z, 1<ord χ≤K} ∑_ε F_ε(χ)  ≤  M exp(−.28J).          (4)

Use the primitive conductor d of χ. Since z is squarefree this is the product of the primes with nontrivial local characters. All letters are units.

### 5.1. Small conductor

Draw the J primes r independently uniformly in the stated split class, conditioning on distinctness (probability `1−o(1)` for distinctness). Keep h fixed. For `1<d≤√X` restrict to possible d, hence coprime to A (all d-primes exceed W) and satisfying (3). Each primitive character χ of such d has mean `o(1)` on the prime pool by GRH: its conductor is odd coprime to p, and after the class and splitting projections each twist remains nonprincipal. The relative error is `≪exp(−10s)(L+log X)^2 s=o(1)`. Thus `E F_ε(χ)≤2^{−J}exp(o(J))`, using nonnegativity before conditioning. Regardless of P, at most `3M/d` ambient z are multiples of d. Divide by the P-dependent M **before** averaging. By (3) the number of characters per d to charge is `≤K² exp(o(J))`. Summing the harmonic cost gives the expected small-conductor part of (4), normalized by M, at most

    exp((.4−log 2+o(1))J).                                          (5)

The bound on d only uses necessary conditions independent of the random P.

### 5.2. Large conductor and the Kummer twist

Fix P. If `d>√X`, pick a prime `y|d`, `y>A^10`, by §4. Write `z=f y` and `χ=χ₀ θ`, with χ₀ modulo f and θ a nonprincipal character modulo y. We can sum over every such possible y. Fix `f≤2X/A^10` coprime to A satisfying (3), a character χ₀ of order dividing `j≤K`, and a local order `2≤a|j` for θ. The y-interval is `(U,2U]`, `U=X/f≥A^10/2`. Drop all regularity, coprimality with f and order restrictions other than these before the nonnegative upper count; extend the displayed products by the separate evaluations even if `y|f`.

Delete the factors at `r|a` in F (they are ≤1); the remaining index set I has size `J−o(J)` since `log a≤.2J`, `log r≥20s`. Expand the product on I. Its constant coefficient is `2^−|I|`, the sum of absolute coefficients is 1, and all nonconstant terms are phases times `θ(B_c)`,

    B_c=∏_{r∈I} r^{c_r},   c_r∈{−1,0,1},    c≠0.

We claim that summing each such term over y satisfying `(fy)²≡−p/64 mod A` and over local characters θ of order a costs in absolute value at most

    O(2^(J+1) √U exp(O(J))).                                        (6)

For `a>2` project each of the `2^(J+1)` classes by Dirichlet characters ψ modulo A. The needed input is the estimate of KIT §7.2 with a **change in nonprincipality**. Over `E=ℚ(ζ_a)` the a-th power residue symbol of `B_c` defines a Hecke character η of exact order a, since a prime of nonzero exponent is unramified in E and has valuation ±1 there. Its conjugate under complex conjugation of ideals is its inverse (rational radicand). But `ψ∘Norm` is invariant under that operation. Hence `η·(ψ∘Norm)` cannot be principal when `a>2`, **even though the primes in the radicand divide A**. As in KIT, prime ideals of degree one over an unramified y correspond to `y≡1 mod a` and enumerate all characters θ of exact order a on `B_c` including multiplicity.

For clarity we assume the uniform primitive nonprincipal Hecke GRH bound of KIT §7.2: the log-weighted sum over prime ideal powers in the dyad is

    ≪ √U (log(|disc E| Norm 𝔣)+[E:ℚ] log(2U))²

also on partial dyads, 𝔣 the conductor. Reducing the exponents mod a gives a positive integral radicand of log `O(a log A)`, so the relative discriminant has norm of log `O(a³ log A)` by the binomial polynomial discriminant. Conductor-discriminant, `log|disc E|≤a log a` and the norm-lift modulus `A𝒪_E` give a bound `√U exp(O(J))`. Removing prime powers, higher degrees and imprimitive or ramified factors and partial summation preserve this bound, as in KIT (at most `O(a√U log²(2U))` for powers and higher degrees; primes dividing aA are below U). This proves (6) in this case.

For `a=2` nonprincipality can fail. The summand is `(B_c/y)`. Split y into its two odd classes modulo 4 and apply ordinary reciprocity. In each class it is a constant sign times the product of `(y/r)` over the nonzero exponents. The allowed classes of y modulo A pair by flipping **one** of these local roots, keeping every other coordinate fixed. As `r≡3 mod 4`, this changes the sign. Thus the prime main terms modulo `4A` cancel and the GRH errors imply (6). This argument would not work on an arbitrary single root class.

For the constant coefficient there are at most a local characters, but the count uses also `y≡1 mod a`. To avoid any uniformity problem when `(a,A)>1`, delete from A the primes dividing a, leaving `A₀`. For an **individual class modulo A**, imposing `1 mod a` is either inconsistent or gives one class modulo `lcm(A,a)`. This can cost a factor `φ((A,a))` over the coprime estimate. We therefore account for that factor in the order sum below. The constant term costs at most

    2^−|I| 2^(J+1) [ O(U φ((A,a))/φ(A)) + √U exp(O(J)) ],             (7)

by ordinary Dirichlet GRH and exactly `φ(a)` characters at a prime `1 mod a`. The modulus is `≤AK` and the absolute error allows the character count.

For fixed f, summing over the possibilities `j,χ₀,a` costs `≤K² exp(o(J))` even **with** the weight `φ((A,a))`. Indeed by (3) and `τ(j)=exp(o(J))` uniformly for `j≤K`, it suffices to bound

    ∑_{j≤K} j (A,j) ≤ K ∑_{d|A, d≤K} d ⌊K/d⌋.

The number of such divisors is `exp(o(J))`: each uses `O(J/s)` primes out of `J+1`. This gives the claim. In (6)–(7) the square-root errors are power-saving relative to `2^(J+1) U/A` even after `exp(O(J))` losses since `U≥A^10/2`, `log A/J→∞`. Summing over f costs only `O(log X)` after division by M. This proves the bound (5) for large conductors uniformly in P. Together with §5.1 and `.4−log 2<−.29` this gives (4) for some choice of P. ∎

## 6. What is forced, and what is not

Use the P just selected. By (4) and Markov, off `M exp(−.04J)` regular z the **inner sum** is at most `exp(−.24J)`. Delete these and the exceptions in §4 by the incidence bound following (2). For any q at a retained z and either t, the Fourier coefficient of uniform (1) at χ has absolute square at most `2(F_+(χ)+F_−(χ))`: expand the even-subset projector into the two products with factors `(1±χ(r))/2`; the multiplier `tq` contributes only a unit phase. For each quotient of order `≤K`, all its nonprincipal characters pull back to the list in (4). Cauchy bounds the sum of the absolute nonprincipal coefficients by `√(2K exp(−.24J))=o(1)`. Orthogonality gives the relative error in §1. No averaging of the target class is needed. The choices of u,v, quotient, t and compatible classes can all follow the arrival. This completes the proof.

**Limit.** At `t=h` the full `−p` hit is sufficient for ordinary payment, but (1) supplies only `2^(J−1)=X^o(1)` choices while `φ(z)=X^{1−o(1)}`. Although one subset hits all the indicated small-prime components at once, an unfunded residual group of size `X^{1−o(1)}` remains. At `t=1` even the magnitude is an obstruction to the full `−1` hit here: `m≤2048X/h<z−1`. There is no such magnitude argument for the complementary target `−p` because `p mod z` is not controlled. The residual is a **single-class** question, not a request for surjectivity. No uniformity for rare concentrated z in KIT is inferred.
