# RANKS — what mixed orientations cost

## §0

Result: On X, for every `B>0` there is C such that the primes `p≡1 (8)` in `(P,2P]` admitting even one mixed pair of actual rational roots, with arbitrary overlap, at **some** `(log P)^C≤R<p` number `≪_B P/(log P)^B`. Off a similarly small exceptional set, every such direct level has at most one unordered ES completion of each type, with an explicit criterion for both (§5). On Y there are exclusions for several list and path budgets (§4). Pointwise, (1) cannot hold on S with four or more distinct roots (§1).

Label: PROVED (elementary, with standard divisor bounds and Mertens; for the interpretation among primes in a fixed class, PNT in progressions). The bounds in §§3–5 are asymptotic with implicit constants; the X saving `T^{1/500−ε}` against unspecified log powers gives no practical numerical cutoff. No priority check (cf. Elsholtz–Tao solution counts).

Scope: Upper bounds on **root availability** and, in §5, on **multiplicity at a common direct slot**, not total ES counts. The tail results vary the prime and refute universal strategies requiring these large-R inputs; they do not prove a hit or its absence at a prescribed prime. No exclusion of small R, or of paying with a single root.

Review: Internal hostile cross-lab [Opus 5.5](../../data/z135/xreview/REVIEW_RANKS_OPUS.md), `9f4d83f4b`, ACCEPT-WITH-FIXES on `f5a0ead89..e78068b10` (`810def63b`, `e78068b10`). Checked the §0 sign recombination and §§1–5 line by line; replayed the 601 example, 240 random packing instances and 6,302 direct levels at primes below 1200 (reviewer enumeration, EVIDENCE). No re-audit of [VEER §6's output rule](../../data/z134/xreview/REVIEW_VEER_OPUS.md), F1–4 replay, numerical test of the X/Y tails, separate audit of fixed-class PNT, Lean or priority check. Scope and wording fixes below not separately reviewed.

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

Write `H` for the binary group of local signs at the distinct prime powers of R. Normalize by any one root to get elements of H. A list with affinely dependent images in `H/⟨−1⟩` pays (VEER §6): from an even nonempty sublist with normalized sign product `±1`, assign half the original roots exponent +1 and half −1. The signed product then represents this same `±1`. In the negative case it pays; for the positive case change one −1 exponent to +1 and divide by M. Thus the dependence can be used without knowing whether the product sign is positive or negative. A **mixed pair** here means two roots whose ratio in H is *not* `±1`. If no pair already pays by this list test, a dependence needs at least four distinct roots. The mixed-pair estimates below require no dependence at all; at X not even the joint cost condition of (1). They apply to any prime powers in R regardless of imbalance or any CRT conditions used to find them.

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

Consequently four distinct roots under (1) require at least `(R/2)²` in budget. On S remove the unique factor carrying p if present. If this is M use the first inequality on four roots, otherwise use the second on three with M. This would require `(R/2)^{3/2}≤(R+1)/4`, impossible for `R≥3`. Thus at **every** p and R in the S range there is no list under (1) with at least four distinct roots. This argument does not exclude pairs or triples. Similarly X needs `R≪p^{2/3}`, even `R≪√p` without the p-letter. Y requires `R²≤pR+1`, hence `R≤p`. These are pointwise restrictions, not a prime average.

## 2. Two counting facts

For the estimates below count possible primes `P<p≤2P` using positive integer boxes; R lies in `T≤R<2T` and is at most a fixed power of P in each application. Constants and log exponents are absolute. Dyadically partition the fixed number of integer variables into `[Y,2Y)` with `Y≥1`. This costs only powers of `log(2P)`.

* A rational `u/v` in lowest terms with `u∼U,v∼V` in a prescribed unit class modulo R has `O(1+UV/R)` choices. Distinct fractions have cross-determinant a nonzero multiple of R, so their spacing is at least `R/(4V²)` in an interval of length at most `2U/V`. In one variable `z∼Y`, a prescribed nonzero bounded power of z in the units costs `≪_ε T^ε(1+Y/T)` choices, by cyclicity at odd prime powers and the divisor bound. For two variables with two prescribed monomials of bounded exponents whose exponent matrix has nonzero determinant, the adjugate prescribes such powers of each separately.
* Fix a Laurent monomial `F=C ∏ y_j^{d_j}` in the box variables, with nonzero fixed rational C and bounded integer exponents. Count odd divisors R of the cleared `F−1`, only where this difference is nonzero and R is coprime to the variables and the numerator and denominator of C. Even when layers with different digits make variables share primes, the cleared value and the numerator of the reduced `F−1` have the same eligible divisors: cancellation removes only factors excluded by coprimality. Averaged over the whole box this costs `≪log^A(2P)` for some absolute A (for any of our bounded templates). To see this, take the largest-scale active variable `y∼Y` and fix the others. If none is active this is immediate. The nonzero cleared value has absolute size `≤(2Y)^D` for fixed D after ignoring inactive variables. Take its part supported on eligible primes. For `Y≥2` there are boundedly many prime factors above Y counted with multiplicity; group the smaller ones greedily into boundedly many blocks of product `≤Y` since two consecutive maximal blocks together exceed Y. Its divisor count is therefore at most a constant times `∑_{d≤Y} τ(d)^K` over eligible divisors d of the value, for fixed K (bound the product of the block counts by a power of their maximum). At d the y condition is a unit power congruence with `≤C_1^{ω(d)}` roots for a fixed `C_1`. Averaging over y costs `≪C_1^{ω(d)}/d`. The sum is log-power by the Euler product and Mertens. Bounded Y is immediate. The same proof bounds any fixed moment of the eligible divisor count, by increasing K. It also allows any bounded finite menu of F and deletions of inputs; the upper count is normalized to the *whole* box.

## 3. Mixed X even with arbitrary reuse

**Theorem X.** For positive rational `M,r_1,r_2`, require only

    B(M), B(r_1), B(r_2) each divide Z;    r_1²≡r_2²≡−M (mod R);
    r_1/r_2 not ≡ ±1 (mod R).

The number of possible p in the dyads of §2 on X is `≪_ε P T^{-δ} log^A(2P)` for `δ=1/500−ε`, any fixed `0<ε<1/500`, and absolute A. In particular for each fixed B there is C such that the count with **any** `R≥(log P)^C` is `≪_B P/(log P)^B`.

**Proof.** Write `N=(p+R)/4<p`. For each prime dividing N, split its exponent into unit layers. Record on a layer the signed uses of that prime by `r_1,r_2,M`, choosing the first `|ν|` layers with the sign of ν for each valuation ν. Group all layers having each pattern `e∈{−1,0,1}³` into a product `y_e` (empty gives 1). Then `N=∏ y_e`, and each rational is a monomial in these variables, times `p^j` with `j∈{−1,0,1}`. This allows complete overlap, not just nested or interval paths. Replace the p-letter by `4N`, equal to p modulo R. Denote the resulting positive rationals with tildes; put `t_i=ṙ_i²/Ṁ`. The `t_i` are fixed Laurent monomials with exponents bounded by 6 and constant `4^j`, `|j|≤3`, of cost at most `4³`. Both are `−1 mod R`.

They are multiplicatively independent as rationals. Otherwise their valuation vectors lie on a rational line (neither is 1). In the lattice of valuations at their finitely many primes take a primitive generator of the line. Its positive rational w generates both `t_i` and `ṙ_1/ṙ_2`, since the latter's square is `t_1/t_2`. Reduction is legal because all primes are units. But a cyclic group containing `−1` has no other element of order two, contradicting the mixed signs.

Some variable y occurring in `t_1` has size `≥T^{1/500}` for all large T: otherwise `B(t_1)≪T^{162/500}` whereas its numerator and denominator sum to at least R, forcing `B(t_1)≥R−1`. Fix its index and the other variables. If `a_i` are its two exponents, the monomial

    F=(t_1^{a_2}/t_2^{a_1})²

is independent of y, is 1 mod R and is not 1 as a rational by independence. Thus §2 counts possible R at log-power cost on average over the other variables. Given R, `t_1` restricts y to bounded-power classes saving `≫ T^{1/500−ε}` relative to its box size, up to constants. The product of all scales is `≪P`; the choices determine `p=4N−R`. This proves the dyadic bound (enlarge the constant for bounded T); summing proves the tail. ∎

This excludes even the input for a genuinely mixed-orientation VEER dependence in that range at most primes, including most in any fixed Mordell class. It does not exclude equal or globally opposite orientations.

## 4. Inverse face

**Theorem Y.** The dyadic bound `≪_ε P T^{-δ} log^A(2P)` and the corresponding log-power tail bound of Theorem X hold on Y in each of the following regimes, with ε fixed and small enough that `δ>0`:

1. Four distinct rational roots under (1), whether or not a dependence is present: `δ=1/8−ε`.
2. Three roots pairwise mixed with `B(M) lcm_i B(r_i) | Z` and `B(M)≥R/2`: `δ=1/500−ε`. This includes three such roots of a short VEER §§2–4 path, since `M>r_1²` and `R|M+r_1²`.
3. Three roots pairwise mixed with just `B(r_i),B(M)` each dividing Z, if `R≤P^{1/81}`: `δ=1/3000−ε`. Here the tail is only over `(log P)^C≤R≤P^{1/81}`.

Here `4Z=pR+1`; boxes of product `≪PT` require a saving *larger* than T. In case 2, `R≤P^{O(1)}` need not be imposed: `B(r_1/r_2)≥√R` since the ratio is a nonidentity involution. Hence `lcm_i B(r_i)≥R^{1/4}` and `R^{5/4}≪Z≪PR`.

**Proof, case 1.** Factor `Z=c B(M)∏_{i=1}^4 B(r_i)` and order by increasing B. Fix c, both terms of M and both of the first root. The nonzero cross-sum `b u_1²+a v_1²` restricts R at log-power cost on average by §2 (`F=−r_1²/M`). Each remaining root is in at most `2^{ω(R)}` classes. By §2 the combined saving up to `T^ε` is at least a constant times

    ∏_{i=2}^4 min(B(r_i),√(R/2)) ≥ (R/2)^{9/8}

by (2), omitting the smallest factor. Use a single compatible assignment to infer this lower bound on the product of truncated dyadic scales in each nonempty box. The data determine p, as required.

**Case 2.** Use the layer variables of §3 for `Z/B(M)` and the three roots, without a p-letter. The two monomials `h_i=(r_i/r_1)²` for `i=2,3` are 1 modulo R and multiplicatively independent: otherwise the two ratios would belong to a cyclic group, though they are distinct nontrivial involutions. Some variable of `h_2` has size `≥T^{1/500}` at large T because `h_2≠1` as a rational. Eliminate it by the same determinant step as in §3, using `h_2,h_3`. This fixes R at log-power cost on average, then saves a power of T in that variable. Finally `M≡−r_1²` gives the full further T saving by rational spacing and `B(M)≥R/2`. The box products are `≪PT` including the two variables of M; again the data determine p.

**Case 3.** Use at most 81 variables as in §3 for Z and all four rationals, without a p-letter. The three monomials `t_i=r_i²/M` are multiplicatively independent. In fact the saturation of the subgroup they generate in positive rational units at R (take all valuation vectors in their rational span) contains the two ratios `r_i/r_1` for `i=2,3`. Their images and `−1` are three independent involutions by pairwise mixedness. A finite abelian group generated by at most two elements has at most four elements killed by 2, proving independence.

Some variable y has size `≥T` at large P since `∏y_e=Z>P T/4` and `T≤P^{1/81}`. If it occurs in none of the `t_i`, apply §3's elimination and saving to another variable, using `t_1,t_2`. Then recover y with the additional saving T from `4Z≡1 mod R`.

Otherwise its column of exponents in the three monomials is nonzero. After permuting rows let `a_1≠0` in that column. The rational `t_1^{a_2}/t_2^{a_1}` is not 1, has exponents of size at most 18, and is `±1 mod R`. Its reduced numerator or denominator is `≥R/2`. Hence at large T it contains a variable z of size `≥T^{1/3000}`; the y,z columns are independent. Using their cross product as row coefficients and squaring gives a monomial F independent of both variables, 1 mod R but not rationally 1. Count R from the other variables by §2; then the two independent columns give combined saving `≫_ε T^{1+1/3000−ε}` by §2. This suffices. ∎

**Uncovered.** Beyond these regimes on Y the argument does not in general pay the extra T for `Z≍PT`; in particular it leaves arbitrary overlapping, long roots at large R. Nothing forces mixed orientations even if there is an ES payment, and none of these bounds prevent choosing a small R depending on the prime.

## 5. Rigidity at the direct slot, including equal orientations

**Theorem.** For every `B>0` there is C such that, except at `≪_B P/(log P)^B` primes as in §2, the following hold simultaneously on X for all `(log P)^C≤R<p`, `N=(p+R)/4`:

* Up to inversion, there is at most one positive rational t with `B(t)|4N²` and `t≡−1 mod R`. This larger budget itself need not pay.
* For each positive rational M, all positive rational r with `B(M)B(r)|N`, `r²≡−M mod R` agree up to the involution `r↔M/r`. At most one such r is integral. No distinct such pair `r,r′` has `B(M)B(r)B(r′)|N`. The p-letter is not admitted in this bullet.
* Off the exceptional set in the stated range, at most one unordered ES triple of each type contains N, and both occur only if

      m|N,      4|m,      R|m+1                                  (3)

  for some m. Conversely, **(3) implies both types at every p and R on X**, without a cutoff or deletion. This concerns the p-free direct slot, not the shared p-multiples of [CRUX](../z133/CRUX.md) §§1–3.

**Small-level warning (EVIDENCE).** The [reviewer’s exhaustive y-search](../../data/z135/xreview/REVIEW_RANKS_OPUS.md) among all 6,302 X levels at primes `p≡1 (8)` below 1200 found 140 levels with both types **without** (3) (largest R=103) and 89 with a repeated type (largest R=63). Neither necessity nor uniqueness is a pointwise identity.

**Proof.** Two multiplicatively independent t's incur the same dyadic bound as §3. Use a constant factor `2^j`, `|j|≤2`, and a digit in `−2,…,2` per prime occurrence of N for each t (the factor covers the extra allowance at 2). Group by the joint digits, hence at most 25 variables. With `B(t_1)≥R−1`, the same search for a large variable and elimination work verbatim: `25·2<500`.

If two t's distinct up to inversion are dependent, orient both above 1. They are positive powers of one primitive rational greater than 1. Its order h modulo R is even, and each exponent is `h/2 mod h`. Thus the larger exponent is at least three. In particular every prime in that t occurs in it to absolute valuation at least three. Let S be the product of the exact prime powers of N of exponent at least two. Every odd prime of t must occur in S, and only 2 can contribute to `B(t)` without being in S, with valuation then at most four. Thus

    R−1 ≤ B(t) ≤ 16 S².

Large squareful parts are rare even after counting all the slots. Indeed the count of `N≤2P` with `S≫√T` is `≪P T^{−1/4}` by summing reciprocal squareful divisors (there are `O(√X)` squareful numbers through X by writing them as `a² b³`). For each N count all choices of t with `B(t)|4N²` and of R dividing the sum of its reduced terms, with `(R,2N)=1`; call this weight W(N). Then

    ∑_{N≤2P} W(N)² ≪ P log^A(2P).

For clarity, as in the direct-slot moment of [SCARCITY](../z128/SCARCITY.md) §§1–2, use the single-t digits above to write `N=∏_{i=−2}^2 y_i`, `t=2^j ∏ y_i^i`. Overcount by all such words. Cauchy at N bounds `W(N)²` by the number of words times the sum over words of squared eligible divisor counts. The word count is at most `5τ(N)^5`. Sum over dyadic word boxes and apply Cauchy again: the fourth moment of the eligible divisor count costs log powers by §2 with `F=−t`, and the mean of `τ(N)^{10}` costs log powers by `τ(N)≤∏τ(y_i)` and the elementary divisor moment bound (sum `τ(n)^k/n` by Euler product). The claims follow since each box has size `O(P)`. The weight counts every relevant R, which fixes p given N. Cauchy on the sparse set now costs `≪P T^{−1/8} log^A(2P)`. This proves the first bullet by summing dyads.

For the second, `t=r²/M` qualifies. Two different roots could therefore only give inverse t's, forcing `rr′=M` as rationals and `r/r′≡−1`. We can retain the deletion above of hits with `S≫√T` (take threshold `√T/8`). If both roots are integers, each divides M, hence each square divides N. But `r+r′≥R` and thus `S≥max(r,r′)≥R/2`. Under the joint cost condition even for rational roots, every prime of `B(M)B(r)B(r′)` occurs at least twice in it, since `rr′=M`. Thus `S≥B(r/r′)≥R−1`, again impossible. Mere individual divisibility for rational roots does not give this last step.

For the last bullet, factoring `(Ry−pN)(Rz−pN)=(pN)²` shows that unordered completions are in bijection with positive `w≡−1 mod R`, `B(w)|pN` up to inversion, by `w=(Ry−pN)/(pN)`. Without a p-letter, `w=a/b`, `ab|N`, gives Type II; with a p-letter orient it as `w=pa/b`, `ab|N`, giving Type I (the factors `a,b` are coprime). Indeed `y=pN(1+w)/R`, `z=pN(1+1/w)/R`. Replace p by `4N`: the resulting t is respectively `a/b` or `4Na/b=4ca²`, `N=cab`, both covered by the first bullet. Within each type the substitution is injective up to inversion, since the second t is always greater than 1. If both types occur, `4ca²|N`, so `4a|b` and `a=1`, giving (3) with `m=4c`. Conversely (3) gives `w=m` and `w=p/(4N/m)` of the two types. ∎

**Example of the distinction.** At `p=601`, `R=55`, `N=m=164`, (3) gives both types, yet the enlarged t-box has only a single hit up to inversion. Indeed `t=2^i 41^j`, `|i|≤6, |j|≤2`; reduction modulo 5 and 11 requires `i≡2 (4)` and `i+3j≡5 (10)` respectively, giving only `±(2,1)` as exponent pairs. This just illustrates the algebra, not the asymptotic cutoff or the Mordell classes.
