# ALLOY — the mixed letter on a disjoint root list

## §0

Result: Paying dependences on disjoint rational roots compress to pairs. S pays only repeats. On X at `R≥T` outside (4), distinct pairs occur at `≪P(log(2P))^C/T^(1/3)` primes `P<p≤2P` (§4); see [OFFSET](OFFSET.md) §1 for the separate Y bound. On Type II triples with smaller static label `m=4AUt−1` (the S shift) satisfying `p≥(m+1)^7`, the exact §5 list-output test is **repeat or even one-leg** (`U=1`, V even, the even branch of López A). Both success and failure can occur at the same hard prime.

Label: PROVED elementary (§§1–6, §4 also Mertens' estimate); §7 additionally relative to PNT in fixed progressions and Brun–Titchmarsh. No priority claim.

Scope: At a prime `p≡1 (8)`, [VEER](../z134/VEER.md) §6 with incoming `b=1`, positive rational M and roots, actual product budget. Only dependence outputs (§5), not arbitrary spending of leftover letters, overlapping paths, a bare pair with independent signs, or the fractional inequality. Repetitions allowed, the rational 1 forbidden as a root; residues `±1` and `M≡−1` allowed. No supply at every prime.

Review: Internal hostile cross-lab [Opus](../../data/z135/xreview/REVIEW_ALLOY_OPUS.md) `29adc0ad2`, ACCEPT-WITH-FIXES at `12eacb0d3`. Hand audit §§1–7; independent scratch replay of the repeat and letter tests on 2,572 triples (1,015 non-repeat) at all 86 primes `p≡1 (8)` through 2,593, 12 targeted §6 cases, three §7 primes, §§1,3 controls and 1,229 S pairs below 1,500. No check of §4's explicit constants/log powers, the CRUX comparison, priority or the underlying VEER, DEDEKIND, OFFSET and standard analytic inputs. OFFSET §1 interface read at `332125421`; [separate review](../../data/z135/xreview/REVIEW_OFFSET_OPUS.md) `d0cbf452d`, current OFFSET pointer `9900ebd3d`. Post-review clarifications not separately re-audited.

Triage: BARRIER-SCOPED (with a positive exception to distinct-pair rarity).

STATUS delta: none.

**Actual exit.** It suffices to find *one* disjoint pair squaring to `−M` and equal or opposite **modulo the entire R**. This already captures the existence of any VEER list with a paying sign dependence, not only prime R. A simple exact supply is an even one-leg X hit (4) below. However, that exception still asks for an actual divisor, and the large-R tail for the remaining distinct X pairs is a bound **over** primes, not a route to existence at a prescribed prime. No lower bound is inferred from signs or generation.

|Screen|Where|
|---|---|
|F1 odd squares|At an odd square with p kept intact and R coprime, the negative Jacobi sign needed for M fails as in VEER §§4,6. No claim against scaled solutions.|
|F2 numerator eight|The 4 in `p≡4x` supplies the exact root 2. No assertion that the three slots can all be halved, in particular none at 131 or 241.|
|F3 composite|Prime p is an indivisible budget letter and forces the two types. No prediction for 4545.|
|F4 restricted|Neither type, ★, López A nor a fixed field is asserted universal. In particular (4) II is only a part of López A, absent at 2521. See §3 for the controls.|

## 1. Compression and the static face

Use `R≡3 (4)`, positive, and these budgets Z:

|face|Z|range|
|---|---|---|
|X|`px`, `x=(p+R)/4`|`R<p`|
|Y|`(pR+1)/4`|any R|
|S|`p(R+1)/4`|`R<p`|

For a positive rational w put `B(w)=num(w) den(w)` in lowest terms. A list has

    r_i ≠ 1,      r_i² ≡ −M (R),       B(M) ∏ B(r_i) | Z,             (1)

all entries and M positive rationals. Units at R are automatic. A paying dependence here means a nonempty even sublist whose product, with half the entries inverted, is `±1 mod R`. The signs of `r_i/r_1` at the odd prime powers of R show that the choice of half to invert does not matter. This is precisely affine dependence modulo global sign over the binary field, hence includes VEER's `ω(R)+1` test and its dimension refinement. We do **not** call two independent sign patterns a payment.

**Compression.** Such a list exists iff a pair exists in (1) with `r≡σs (R)`, `σ=±1`. In fact take one entry r of a dependence on `2m` entries; form s by multiplying m of the others and dividing by the remaining `m−1`. This gives the required congruence, `s²≡−M`, and can only reduce the cost by divisibility. It is possible to choose `s≠1`: otherwise (when `m≥2`) exchanging any two opposite exponents shows that all other entries are equal, and then s equals that common rational, not 1. For `m=1` use the other entry. Conversely a pair is already a dependence. The output w is

    σ=−1:  r/s,            σ=+1:  rs/M ;       w≡−1 (R),  B(w)|Z.     (2)

Thus VEER §6 gives a positive solution. This is an existence reduction, not a promise to retain pairwise distinctness or all earlier credits. If one also excludes `M≡−1`, the compression still works (M did not change).

**S is diagonal.** Each prime of `T=(R+1)/4` has Jacobi symbol +1 at R, by reciprocity for the odd primes and `R≡7 (8)` if T is even. By (1) M has Jacobi symbol −1, so it must spend p. Consequently `B(r/s)|T`. Two positive integers of product at most T have sum at most `T+1<R`. Thus the minus case is impossible and the plus case forces **r=s as rationals**. In fact **at most two distinct roots** can fit. If `r>s>u`, then `num(r)den(s)>√R` since the nonzero difference of its square and `den(r)²num(s)²` is divisible by R. Similarly `num(s)den(u)>√R`. Their product divides T, impossible. Every paying S list therefore already contains a duplicate.

**The independent pair on S.** Even its possible ratio is rigid. For `r>s` put `r/s=a/b` reduced and `T=hab`. Then

    a²−b² = R,        (a,b)=(F_(2j+2),F_(2j+1))   for some j≥0,
    F₀=0,    F₁=1,    F_(n+1)=4h F_n+F_(n−1).

Indeed write `a²−b²=k(4hab+ε)`, initially `ε=−1`, `k≥1`. Then `k<a/3`. Put `c=a−4hkb`, so `ac=b²+εk`. Thus `0≤c<b`, using `b²/a≤b−1/2`. If positive descend to the coprime pair `(b,c)` with `b²−c²=k(4hbc−ε)`. At zero `ε=−1`, `k=b²`, `a=4hkb`, forcing `b=k=1` by coprimality. Invert the even number of descents to obtain the displayed sequence. Thus `a−b` and `a+b` are the two coprime sign blocks of R. This is a necessary ratio condition, not a way of forcing M. Compare the different alternating descent for shared slots in [CRUX](../z133/CRUX.md) §3. Two distinct roots really can fit: `p=41,R=15,M=41,r=2,s=1/2`, with no paying dependence in that pair.

## 2. Exactly which triples admit repeats?

Write an unordered solution in the following primitive coordinates, `U<V` coprime, `U+V=L t`:

    II:   AUV, pAUt, pAVt ;        4AUV=p+L,
     I:   AUt, AVt, pAUV ;         4AUV=pL+1.                         (3)

Here L is `3 mod 4`, and `U,V,t` are pairwise coprime. To see completeness, clearing denominators gives one or two multiples of p (not three). In II the p-free slot x satisfies `p/4<x<p/2` by the equation; write the other two as `pdU,pdV`. Then `L=4x−p` and `LdUV=x(U+V)`. In I write the two p-free slots as `dU,dV` and the other as `pz`. Then `p|4z−1`, `L=(4z−1)/p`, `LdUV=z(U+V)`. In either case `UV` divides x or z respectively, and `(L,x)=1` or `(L,z)=1` gives `d=At`. Equality `U=V=1` is excluded by `L|U+V`. In II `t≤U+V≤x+1<p`; in I `p∤zt` by the formula for z and the p-free slots. Thus `p∤AUVt` and A is the common gcd.

**Repeat criterion.** A solution (3) is the payment (2) of a repeated nontrivial rational root on at least one of X,Y,S iff for some prime q

    α + 2β ≥ 4,         α=ν_q(A),       β=ν_q(UVt).

Equivalently the integer `A(UVt)²` is not fourth-power-free. In fact prime roots alone suffice for this part. This criterion does not impose `M≢−1`.

*Proof.* At a fixed payment w, `M=r²/w`. At q let `z=ν_q(Z)`, `l=|ν_q(w)|`. For a root spending j positive slots at q the minimum cost, choosing the sign, is `2j+|2j−l|=max(l,4j−l)`. Thus a repeat is possible iff some q has `z+l≥4`; choose w or its reciprocal to take `r=q`. The p-letter cannot qualify. Here are **all** presentations up to inverting w, with `W∈{U,V}` and the range in §1 enforced:

|presentation|R|w|Z away from p|
|---|---|---|---|
|X-II|L|`U/V`|`AUV`|
|Y-I|L|`U/V`|`AUV`|
|X-I|`4AWt−p`|`pW/t`|`AWt`|
|S-II|`4AWt−1`|`W/(pt)`|`AWt`|

These follow in both directions from (2) by VEER §6: taking the reduced ratio fixes the two exposed coprime factors and leaves A. The receiving slot is the unique p-free slot in X-II, the unique p-multiple in Y-I, either in-range p-free slot in X-I, or either in-range p-multiple in S-II. Thus `z+l≤α+2β` at each `q≠p`; equality is attained for primes of U and V by X-II or Y-I, for primes of t by S-II or X-I with `W=U`, and for other primes away from p in every presentation. Indeed with `W=U` the shifts in X-I and S-II are respectively

    4AUt−p=(4AU²+1)/L < p,         4AUt−1=(p+4AU²)/L < p.

The first uses `4AU(V−U)>2`, the second `4AU²<p+L` and `L≥3`. With `W=V` the X-I shift exceeds p, while the S-II shift is included only if below p. The formulas give the required opposite residues directly. ∎

## 3. A distinct mixed pair with no rarity requirement

On X the following condition suffices:

    x=AV,     V even,        R | 1+V   (II)   or   R | p+V   (I).      (4)

It is just a reduced hit with U=1 on the corresponding X face (using V for the exposed p-free factor). The II case is the even-V part of [López A](../../B1_LINE.md). **Each** gives distinct nontrivial rational roots:

|case|r|s|M|
|---|---|---|---|
|II|`1/(V/2)`|2|`p/A`|
|I|`p/(V/2)`|2|`1/A`|

Indeed `r≡−s`, `−M≡4` by `p≡4AV (R)`, and `B(r)B(s)B(M)=px`. In II `V=2` would give `R=3` and `p≡5 (8)`. Moreover `R≡7 (8)` in (4), so neither root is even `±1 mod R`. In particular this is not the trick `M≡−1`.

**Join with Y.** In (3) I, if `U=1` then **every** such witness has a distinct pair. If t is even use X-I with the exposed factor t in (4). If t is odd then V is even; use the [OFFSET](OFFSET.md) §1 exception on Y at `R=L`:

    r=V/2,     s=1/2,     M=A.

Here `4A≡−1 (R)`, `r≡−s`, and `R≡7 (8)` since `pR+1=4AV` and `p≡1 (8)`. Again `V=2` is impossible as it would require `R=3`. Thus at `p=409,2521,3361` one can use respectively `(A,V,L,t)=(26,59,15,4),(326,29,15,2),(173,34,7,5)`. These examples need no census.

Together (4) and the Y exception are precisely the **odd middle letter** portion of the five-slice word test of [DEDEKIND_ES](../../DEDEKIND_ES.md) §§4.2,4.5–6. More explicitly take positive letters `p=ijk−i−k`, j odd, allowing 1, with 4 dividing at least one of `i,j,k,ij−1,jk−1`. Up to reversing, the cases are:

* `i≡j≡3 (4)`: in I take `L=j`, `U=1`, `V=jk−1`, `A=(ij−1)/4`, `t=k`. Conversely set `i=4At−p`, `j=L`, `k=t`. In the word-to-I direction `jk−1≥2`, and `4AV=pj+1` follows by expansion. A multiple of four `ij−1` forces `i≡3 (4)` since `p≡−i (4)`.
* `4|k`: then `i≡3 (4)`; take in II `L=i`, `U=1`, `V=ij−1`, `A=k/4`, `t=j`. Conversely use those letters whenever U=1 and V even in II.

There can be overlap. This is a sufficient family, not a necessity statement for all pairs. [OFFSET](OFFSET.md) proves a separate large-R tail for Y outside its even-V branch; we need only the elementary construction here.

## 4. Tail outside (4) on X

**Theorem.** For `P<p≤2P` and `T≥3`, the number of such primes admitting a **distinct** pair (1) with `r≡±s (R)` on X at some `R≥T` where (4) does not hold is

    ≪ P (log(2P))^C / T^(1/3)

for an absolute C. Here distinct means `r≠s` as rationals and the budget requires `B(r)B(s)B(M)|px`. We exclude (4) only at that R. No primality of R or integrality of M is needed. Compared with the prime count, the bound is nontrivial only once `T^(1/3)≫(log P)^(C+1)`; C is not computed.

**Proof.** Write `x=abcdefh`, `r=a/b, s=c/d, M=e/f` apart from the one p, which may be unused. If used, by swapping the roots and inverting both roots and M together if needed, insert p in the numerator of M or r. Each displayed ratio is reduced. All variables and 2 are units modulo R. Below congruences are modulo R and `σ=±1`.

* If p is unused, `ad≡σbc`, with `ad−σbc≠0` by distinctness. Some `z∈{a,b,c,d}` is `≥(R/2)^(1/2)`. For z in the first root recover R as a divisor of `c²f+d²e`, then z in one class by `ad≡σbc`. For the other root swap.
* If `M=pe/f`, still `ad≡σbc`, so by swapping take a or b large as above. Substituting `p≡4x` into `r²≡−M` and using the first congruence gives `4b²d²e²h≡−σ`. For large a this gives R by divisors. For large b eliminate b to get `R | 4a²d⁴e²h+σc²`. Either way z is again in one class. The last integer could vanish only if `σ=−1`, `h=v²`, `d=1`, `c=2aev` (use `(c,d)=1`). Then `R|1+2bev` by `ad≡−bc`, and `x=(a²efv²)(2bev)` gives (4) II.
* If `r=pa/b` the equations give

      4a²d²efh≡σ,        c²f+d²e≡0.

  Thus some z among c,d,e,f is `≥(R/2)^(1/3)`. For c recover R from `4a²d²efh−σ`; for d or e from `4a²c²f²h+σ`; for f from `4a²d⁴e²h+σc²`. All are nonzero except possibly the last with exactly the same exceptional parameters. There `R|p+2bev` by the sign relation and we get (4) I. Otherwise z is in at most `2^ω(R)` classes from the second congruence (unit squares at an odd modulus).

For clarity we give the uniform divisor loss. Use dyadic boxes on the seven variables. In each case R divides a nonzero binomial D independent of z. For each R we pay at most `O(2^ω(R) Z₀/T^(1/3))` choices of z of scale `Z₀≤z<2Z₀`, by the lower bound on z and `R≥T`. Only R coprime to twice the product of the other variables are counted. The total divisor weight on average over the other six variables is `≪log^C(2P)`:

Choose a variable y of largest dyadic scale Y **occurring in D**. Fix the others. Then `D=A₀y^j±B₀`, `1≤j≤4`, positive coefficients which are units modulo every eligible R, and `|D|≤(2Y)^K` for an absolute K. For `Y≥2` take n to be the part of `|D|` coprime to `2A₀B₀`; ignore zeros of D. The weight over R is at most `τ(n)^2`. This is bounded by

    ≪_K  ∑_{m|n, m≤Y} τ(m)^J

for some absolute J: remove the `O_K(1)` prime factors larger than Y and group the rest greedily into products ≤Y. Each two successive groups have product >Y so there are `O_K(1)` groups, and the largest divisor count raised to a bounded power suffices. For each m there are at most `4^ω(m)` roots by cyclicity at odd prime powers. Thus the mean over y is bounded by `≪∑_{m≤Y} τ(m)^J 4^ω(m)/m ≪ log^C(2Y)` by the Euler product and Mertens' estimate. Bounded Y is harmless. Summing over boxes (`abcdefh=x<P`) costs further log powers only; each x,R determines p. ∎

## 5. Exact test on a given ET witness

Here **output** of a list means using VEER §6's dependence itself: multiply evenly many selected roots with exponents `±1` summing to zero for a minus product, or summing to two and divide by M for a plus product. These are precisely the exponent counts in its telescoping constructions after zeros are removed. A witness obtained by spending unrelated leftover letters instead is not the output being classified. Either orientation of the final ratio gives the same triple. Repeats include the two-term plus output `r²/M`. As in (1), roots may be `±1` modulo R but may not equal 1 as rationals. If that trivial root were allowed, **every** presentation would qualify by `r=s=1`, `M=1/w`.

**A pair suffices even for a specified output w.** In the minus case split off a factor r of exponent +1 and take `s=r/w` as the complementary signed product. It has `s≡−r` and is disjoint from r in the budget sense. If necessary invert the expression for w by reversing the exponent signs. Should every split give `s=1`, the m positive-exponent roots were all w and the m negative-exponent roots all `1/w`, implying `w=w^(2m)`, impossible. In the plus case write `E=Mw`; there are `m+1` positive and `m−1` negative exponents. Split off a positive-exponent root r and use `s=E/r`, so `s≡r`. If no such split works, all positive-exponent roots equal E, which is not 1, and the product of the negative-exponent roots is `E^m`. This requires `m≥2` and spends at least `2m+1≥5` slots at any prime of `B(E)`. By §2 a repeat then pays w (possibly changing M). This refinement concerns (1) without an extra ban on `M≡−1`.

**Letter test.** Check the repeat criterion first. If it fails on the triple, try each of its allowed face presentations in §2. At one presentation take the reduced paying ratio w, with slack `C=Z/B(w)`. For clarity, on X-II the slack is **pA**; on the other presentations it is A. By the failed repeat test we have `z+l≤3` at every prime in the notation of §2. In particular w uses each of its letters `q^{ν_q(w)}` only once. The presentation is obtainable iff either of the following holds.

1. **Equal sign.** Make two nonempty products r,s using disjoint subsets of the letters of w in their given directions. In forming them one may additionally use each prime q with `q²|C` and `q∤B(w)` once with either direction on either side, or once on each side in opposite directions. Require `r≡s (R)`. Nonemptiness refers to the final products.
2. **Opposite sign.** Split the letters as `w=u v` with both products nonempty. Require `−u²` modulo R among the ratios of divisors of C. There is also the endpoint alternative: C itself funds a repeat, i.e. `B(c)² B(M)|C`, `c²≡−M`, `c≠1` for some c,M. This alternative can be omitted when testing for existence of **any** payable triple at p, since its repeat already pays one by §2.

Indeed in 1 take `M=rs/w`. At q put `i=ν_q(r), j=ν_q(s), n=ν_q(w)`. The condition is `|i|+|j|+|i+j−n|≤z`. For `n=±1`, `z≤2` forces the left side to be 1 by parity, giving exactly the directed rule. For `n=0`, `z≤3` forces it to be at most 2, giving exactly the additional rule. In 2 use `r/s=w`; at a prime of w there is no room for overlap since `z≤2`. Elsewhere the root exponents agree. Thus `r=cu, s=c/v`, with `B(c)²B(M)|C`. If both u,v are nonempty we may replace M by `M/c²` and c by 1. If either is empty then `c≠1` and `c²≡−M`. Conversely the endpoint uses `r=cw,s=c` and the other case uses `r=u,s=1/v`. The ratio-of-divisors condition is exactly `B(M)|C` after reduction. All these operations preserve the required output. ∎

Thus to test existence across **all** solutions one needs no separate search over M or square roots: test (3) for repeats and otherwise test signed subproducts and divisor residues on each eligible presentation. This is a recognition test, not a way of forcing the first solution.

## 6. A pointwise short-label dichotomy for Type II

**Theorem.** For a Type II triple in (3) put `m=4AUt−1`, the smaller static label (the S-II shift with `W=U`). If

    L > 28 A⁴ U⁶ t²,       in particular if p ≥ (m+1)^7,              (5)

then the triple is obtainable as a list output in the sense of §5 (VEER §6 dependence output, not a witness obtained by spending leftover letters) iff

* `A(UVt)²` is divisible by a fourth power of a prime, **or**
* `U=1` and V is even.

The height version uses `p=mL−4AU²`. This is a restriction on the **triple paid**, not on the prime's other solutions. It holds with no bound on R chosen by the constructor, root heights, rank or list length.

*Proof.* Sufficiency is §§2–3. Assume no repeat and consider a pair as in §5. S is excluded by §1, Y is Type I. In X we must use `R=L`, `w=U/V` (invert or exchange as needed), `x=AUV=AUtR−AU²`. Write `H=AUt`.

First, if `N>D`, `ND|x`, and `N≡D (R)`, put `N=D+jR`, `x=hND`. Then `hD<H` and

    (H−hjD)R = AU²+hD²,

so `R≤AU²+hD²<2H²`. This is impossible in (5). In the plus case `r/s≡1` gives exactly such a ratio (up to order): r,s are distinct, and neither can use p since w does not and (1) has only one p-slot.

In the minus case, including endpoints, the proof of §5 gives `r₀=u=U/B`, `s₀=1/v=V/B` after removing the common factor c, for a divisor B of `UV`. Indeed B uses the omitted factors of U and selected factors of V. Put `C₀=UV/B`. We have `r₀²≡−M₀`, `B(M₀)|pA`. Replacing `r₀,s₀,M₀` by `1/s₀,1/r₀,1/M₀` preserves w and exchanges B and `C₀`, so any p may be taken upstairs in `M₀`.

If `M₀=e/f`, `ef|A`, the congruence gives `eB≡fC₀` using `UV≡−U²`. The product divides x. Unequal terms have just been excluded. Equal terms require `UV|ef` as UV is squarefree; thus `R=(U+V)/t≤UV+1≤A+1`, also impossible.

Otherwise `M₀=pe/f` with `ef|A`; put `D=Ae/f`, an integer dividing `A²`. Then `p≡−4AU²` gives

    4D B² = 1+kR,            C₀² = 4D U⁴+lR.                         (6)

Here k is positive, and `R>4DU⁴` gives `l≥0`. If `l=0`, then `2U²|C₀|UV`, forcing `U=1` and V even. Otherwise multiply (6) and use `BC₀=UtR−U²` to get

    (4DU²t²−kl)R = 8DU³t+4DU⁴k+l.

Consequently both k and l are below `4DU²t²`, and `R≤28A⁴U⁶t²`, a contradiction. ∎

## 7. Both outcomes together on hard primes

There is a positive lower relative density of primes `p≡1 (840)` with **two** Type II triples in the range of (5), neither admitting repeats: one is paid by a distinct disjoint pair, the other by no disjoint list. This concerns only list outputs in the sense of §5 (VEER §6 dependence outputs, not witnesses obtained by spending leftover letters). In particular the linear scale in the exception to §4 is real even on witnesses without repeats, and not every ET witness can serve as that terminal payment.

Take

    p = 19V−5,       W=(p+1)/11,
    V≡354 (2520),    V≡1 (19),     V≡6 (121),

and require V and W squarefree. These congruences give `p≡1 (840)` and a reduced progression for p; in particular `p≡−1 (11)` and `p≡−5 (19)`. At primes `2,3,5,7,11,19` both V and W are free from squares by the displayed classes (`19·6−4=110`). For any other prime q the two squares to avoid remove at most two of the `φ(q²)` reduced classes for p. Through any fixed cutoff the PNT in progressions and CRT therefore leave a proportion bounded below independently of the cutoff. Above a large cutoff J through `P^(1/4)` the union over forbidden classes for `P<p≤2P` costs `O(P/(J log P))` by Brun–Titchmarsh; larger q through `O(√P)` cost `O(P^(3/4))` by counting integers. Taking J large proves the density assertion.

The two sets of `(A,U,V,t)` coordinates in (3) II are

    (1,5,V,1),                 (3,1,W,1).

Indeed the first has `L=V+5`, the second `L=W+1`; the static labels m are 19 and 11. Both pass the no-repeat condition (`5∤V`). For sufficiently large p, §6 now excludes every list output for the first, while (4) pays the second with distinct roots since W is even. This argument plants p last, to test the universality of a method on individual witnesses. It supplies no choice of witness at an arbitrary prescribed prime.
