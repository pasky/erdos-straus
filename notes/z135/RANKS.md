# RANKS — what mixed orientations cost

## §0

Result: On X even one mixed pair of actual rational roots, with arbitrary overlap, is rare at large R. On Y there are similar exclusions for several list and path budgets. A packing inequality applies pointwise, including at the static face S.

Label: PROVED (elementary, with standard divisor bounds and Mertens; for the interpretation among primes in a fixed class, PNT in progressions).

Scope: Upper bounds on the **availability of the roots**, not on the number of ES solutions. The tail results vary the prime and refute universal strategies requiring these large-R inputs; they do not prove a hit or its absence at a prescribed prime. No exclusion of small R, or of using only one orientation modulo global sign.

Review: none.

Triage: BARRIER-SCOPED

STATUS delta: none.

**Exit first.** Fix a prime `p≡1 (8)` and a positive `R≡3 (4)`. Use [VEER](../z134/VEER.md) §6 with credit 1:

| face | Z | range |
|---|---|---|
| X | `p(p+R)/4` | `R<p` |
| Y | `(pR+1)/4` | any |
| S | `p(R+1)/4` | `R<p` |

For a positive rational `r=u/v` in lowest terms let `B(r)=uv`. An actual `w≡−1 mod R` with `B(w)|Z` pays ES(p). In particular suppose positive rationals `M,r_i` satisfy

    r_i² ≡ −M (mod R),          B(M) ∏ B(r_i) | Z.                 (1)

Write `H` for the binary group of local signs at the distinct prime powers of R. A list with dependent affine images of the roots modulo global sign pays (VEER §6): from an even nonempty sublist with sign product `±1`, assign half the roots exponent +1 and half −1. A negative product modulo R pays; for a positive product change one −1 to +1 and divide by M. Thus the dependence can be used without knowing whether the product sign is positive or negative. A **mixed pair** here means two roots whose ratio in H is *not* `±1`. If no pair already pays by this list test, a dependence needs at least four distinct roots. The mixed-pair estimates below require no dependence at all; at X not even the joint cost condition of (1). They apply to any prime powers in R regardless of imbalance or any CRT conditions used to find them.

**Gap.** Neither a distribution of local signs nor many roots modulo R supplies the actual `r_i`. The estimates do not rule out obtaining roots at small moduli; a cap on R in terms of `log p` does not give a fixed finite menu. No ES conclusion at an arbitrary p.

| Screen | Check |
|---|---|
| F1 odd squares | Upper bounds only. For the payment test at an odd unit square, keep p as a single letter; all budget letters have positive Jacobi sign at R, excluding M as in VEER §§4,6. |
| F2 numerator eight | No numerator-uniform implication; the budgets use division by four. No statement at 8/131 or 8/241. |
| F3 composites | Prime p, in particular a single letter in the X and S factorizations. No claim for 4545. |
| F4 restricted | No requirement on ★, López or a single field, hence no such assertion at 409, 2521 or 3361. |

## 1. Packing before signs

Take n **distinct as rationals** roots of `−M` modulo R, all units. Write `L=log(R/2)`. Then

    ∏ min(B(r_i), exp(L/2)) ≥ exp((n−1)L/2),
    √B(M) ∏ B(r_i) ≥ exp(nL/2).                                  (2)

Indeed put `x_i=log r_i`, `b_i=log B(r_i)`, `x_0=(log M)/2`, `b_0=(log B(M))/2`. For any two different indices `i,j≥1`,

    b_i+b_j+|x_i−x_j| ≥ L.

The cross-difference `(u_i v_j)²−(u_j v_i)²` is a nonzero multiple of R and each term is at most the exponential of the left side. For the pair `0,i` use the positive cross-sum `b u_i²+a v_i²`, `M=a/b`: each term is at most `exp(b_0+b_i+|x_0−x_i|)`. The intervals centered at the `x_i` with radii `L/2−b_i`, omitting nonpositive radii, have disjoint interiors in `[−L/2,L/2]` since `|x_i|≤b_i`. Sum their lengths, without and then with index 0. This proves (2), even allowing the same truncation at index 0 in the second bound.

Consequently four distinct roots under (1) require at least `(R/2)²` in budget. On S remove the unique factor carrying p if present. If this is M use the first inequality on four roots, otherwise use the second on three with M. This would require `(R/2)^{3/2}≤(R+1)/4`, impossible for `R≥3`. Similarly X needs `R≪p^{2/3}`, even `R≪√p` without the p-letter. Y requires `R²≤pR+1`, hence `R≤p`. These are pointwise restrictions, not a prime average.

## 2. Two counting facts

In the rest, count possible primes `P<p≤2P` using positive integer boxes; R lies in `T≤R<2T` and is at most a fixed power of P in each application. Constants and log exponents are absolute. Dyadically partition the fixed number of integer variables into `[Y,2Y)` with `Y≥1`. This costs only powers of `log(2P)`.

* A rational `u/v` in lowest terms with `u∼U,v∼V` in a prescribed unit class modulo R has `O(1+UV/R)` choices. Distinct fractions have cross-determinant a nonzero multiple of R, so their spacing is at least `R/(4V²)` in an interval of length at most `2U/V`. In one variable `z∼Y`, a prescribed nonzero bounded power of z in the units costs `≪_ε T^ε(1+Y/T)` choices, by cyclicity at odd prime powers and the divisor bound. For two variables with two prescribed monomials of bounded exponents whose exponent matrix has nonzero determinant, the adjugate prescribes such powers of each separately.
* Fix a Laurent monomial `F=C ∏ y_j^{d_j}` in the box variables, with nonzero fixed rational C and bounded integer exponents. Count odd divisors R of the cleared `F−1`, only where this difference is nonzero and R is coprime to the variables and the numerator and denominator of C. Averaged over the whole box this costs `≪log^A(2P)` for some absolute A (for any of our bounded templates). To see this, take the largest-scale active variable `y∼Y` and fix the others. If none is active this is immediate. The nonzero cleared value has absolute size `≤(2Y)^D` for fixed D after ignoring inactive variables. Take its part supported on eligible primes. For `Y≥2` there are boundedly many prime factors above Y counted with multiplicity; group the smaller ones greedily into boundedly many blocks of product `≤Y` since two consecutive maximal blocks together exceed Y. Its divisor count is therefore at most a constant times `∑_{d≤Y} τ(d)^K` over eligible divisors d of the value, for fixed K (bound the product of the block counts by a power of their maximum). At d the y condition is a unit power congruence with `≤C_1^{ω(d)}` roots for a fixed `C_1`. Averaging over y costs `≪C_1^{ω(d)}/d`. The sum is log-power by the Euler product and Mertens. Bounded Y is immediate. This argument also allows any bounded finite menu of F and deletions of inputs; the upper count is normalized to the *whole* box.

## 3. Mixed X even with arbitrary reuse

**Theorem X.** For positive rational `M,r_1,r_2`, require only

    B(M), B(r_1), B(r_2) each divide Z;    r_1²≡r_2²≡−M (mod R);
    r_1/r_2 not ≡ ±1 (mod R).

The number of possible p in the dyads of §2 on X is `≪ P T^{-δ} log^A(2P)` for absolute `δ>0,A`. In particular for each fixed B there is C such that the count with **any** `R≥(log P)^C` is `≪_B P/(log P)^B`.

**Proof.** Write `N=(p+R)/4<p`. For each prime dividing N, split its exponent into unit layers. Record on a layer the signed uses of that prime by `r_1,r_2,M`, choosing the first `|ν|` layers with the sign of ν for each valuation ν. Group all layers having each pattern `e∈{−1,0,1}³` into a product `y_e` (empty gives 1). Then `N=∏ y_e`, and each rational is a monomial in these variables, times `p^j` with `j∈{−1,0,1}`. This allows complete overlap, not just nested or interval paths. Replace the p-letter by `4N`, equal to p modulo R. Denote the resulting positive rationals with tildes; put `t_i=ṙ_i²/Ṁ`. The `t_i` are fixed Laurent monomials with exponents bounded by 6 and constant a power of 4. Both are `−1 mod R`.

They are multiplicatively independent as rationals. Otherwise their valuation vectors lie on a rational line (neither is 1). In the lattice of valuations at their finitely many primes take a primitive generator of the line. Its positive rational w generates both `t_i` and `ṙ_1/ṙ_2`, since the latter's square is `t_1/t_2`. Reduction is legal because all primes are units. But a cyclic group containing `−1` has no other element of order two, contradicting the mixed signs.

Some variable y occurring in `t_1` has size `≥T^{1/500}` for all large T: otherwise `B(t_1)≪T^{162/500}` whereas its numerator and denominator sum to at least R, forcing `B(t_1)≥R−1`. Fix its index and the other variables. If `a_i` are its two exponents, the monomial

    F=(t_1^{a_2}/t_2^{a_1})²

is independent of y, is 1 mod R and is not 1 as a rational by independence. Thus §2 counts possible R at log-power cost on average over the other variables. Given R, `t_1` restricts y to bounded-power classes saving `≫ T^{1/500−ε}` relative to its box size, up to constants. The product of all scales is `≪P`; the choices determine `p=4N−R`. This proves the dyadic bound (enlarge the constant for bounded T); summing proves the tail. ∎

This excludes even the input for a genuinely mixed-orientation VEER dependence in that range at most primes, including most in any fixed Mordell class. It does not exclude equal or globally opposite orientations.

## 4. Inverse face

**Theorem Y.** The same dyadic and tail bounds as Theorem X hold on Y in each of the following regimes:

1. Four distinct rational roots under (1), whether or not a dependence is present.
2. Three roots pairwise mixed with `B(M) lcm_i B(r_i) | Z` and `B(M)≥R/2`. This includes three such roots of a short VEER §§2–4 path, since `M>r_1²` and `R|M+r_1²`.
3. Three roots pairwise mixed with just `B(r_i),B(M)` each dividing Z, if `R≤P^{1/81}`.

Here `4Z=pR+1`; boxes of product `≪PT` require a saving *larger* than T. In case 2, `R≤P^{O(1)}` need not be imposed: `B(r_1/r_2)≥√R` since the ratio is a nonidentity involution. Hence `lcm_i B(r_i)≥R^{1/4}` and `R^{5/4}≪Z≪PR`.

**Proof, case 1.** Factor `Z=c B(M)∏_{i=1}^4 B(r_i)` and order by increasing B. Fix c, both terms of M and both of the first root. The nonzero cross-sum `b u_1²+a v_1²` restricts R at log-power cost on average by §2 (`F=−r_1²/M`). Each remaining root is in at most `2^{ω(R)}` classes. By §2 the combined saving up to `T^ε` is at least a constant times

    ∏_{i=2}^4 min(B(r_i),√(R/2)) ≥ (R/2)^{9/8}

by (2), omitting the smallest factor. Use a single compatible assignment to infer this lower bound on the product of truncated dyadic scales in each nonempty box. The data determine p, as required.

**Case 2.** Use the layer variables of §3 for `Z/B(M)` and the three roots, without a p-letter. The two monomials `h_i=(r_i/r_1)²` for `i=2,3` are 1 modulo R and multiplicatively independent: otherwise the two ratios would belong to a cyclic group, though they are distinct nontrivial involutions. Some variable of `h_2` has size `≥T^{1/500}` at large T because `h_2≠1` as a rational. Eliminate it by the same determinant step as in §3, using `h_2,h_3`. This fixes R at log-power cost on average, then saves a power of T in that variable. Finally `M≡−r_1²` gives the full further T saving by rational spacing and `B(M)≥R/2`. The box products are `≪PT` including the two variables of M; again the data determine p.

**Case 3.** Use at most 81 variables as in §3 for Z and all four rationals, without a p-letter. The three monomials `t_i=r_i²/M` are multiplicatively independent. In fact the saturation of the subgroup they generate in positive rational units at R (take all valuation vectors in their rational span) contains the two ratios `r_i/r_1` for `i=2,3`. Their images and `−1` are three independent involutions by pairwise mixedness. A finite abelian group generated by at most two elements has at most four elements killed by 2, proving independence.

Some variable y has size `≥T` at large P since `∏y_e=Z>P T/4` and `T≤P^{1/81}`. If it occurs in none of the `t_i`, apply §3's elimination and saving to another variable, using `t_1,t_2`. Then recover y with the additional saving T from `4Z≡1 mod R`.

Otherwise its column of exponents in the three monomials is nonzero. After permuting rows let `a_1≠0` in that column. The rational `t_1^{a_2}/t_2^{a_1}` is not 1, has exponents of size at most 18, and is `±1 mod R`. Its reduced numerator or denominator is `≥R/2`. Hence at large T it contains a variable z of size `≥T^{1/3000}`; the y,z columns are independent. Using their cross product as row coefficients and squaring gives a monomial F independent of both variables, 1 mod R but not rationally 1. Count R from the other variables by §2; then the two independent columns give combined saving `≫_ε T^{1+1/3000−ε}` by §2. This suffices. ∎

**Uncovered.** Beyond these regimes on Y the argument does not in general pay the extra T for `Z≍PT`; in particular it leaves arbitrary overlapping, long roots at large R. Nothing forces mixed orientations even if there is an ES payment, and none of these bounds prevent choosing a small R depending on the prime.
