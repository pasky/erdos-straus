# ALLOY — the mixed letter on a disjoint root list

## §0

Result: A paying dependence on nontrivial disjoint rational roots compresses to two; S adds only repeats, but mixed X has an entire **distinct-root** branch at the even one-leg witnesses of either type. Outside that branch large X shifts with distinct pairs have a power tail.

Label: PROVED elementary (§§1–4, divisor sums in §4); no priority claim.

Scope: At a prime `p≡1 (8)`, [VEER](../z134/VEER.md) §6 with incoming `b=1`, arbitrary rational M and roots, actual product budget. Not overlapping paths, not a bare pair with independent signs, not the fractional inequality. Repetitions allowed, the rational 1 forbidden as a root. No supply at every prime.

Review: none.

Triage: BARRIER-SCOPED (with a positive exception to distinct-pair rarity).

STATUS delta: none.

**Actual exit.** It suffices to find *one* disjoint pair squaring to `−M` and equal or opposite **modulo the entire R**. This already captures the existence of any VEER list with a paying sign dependence, not only prime R. A simple exact supply is an even one-leg X hit (4) below. However, that exception still asks for an actual divisor, and the large-R tail for the remaining distinct X pairs is a bound **over** primes, not a route to existence at a prescribed prime. No lower bound is inferred from signs or generation.

|Screen|Where|
|---|---|
|F1 odd squares|At an odd square with p kept intact and R coprime, the negative Jacobi sign needed for M fails as in VEER §§4,6. No claim against scaled solutions.|
|F2 numerator eight|The 4 in `p≡4x` supplies the exact root 2. No assertion that the three slots can all be halved, in particular none at 131 or 241.|
|F3 composite|Prime p is an indivisible budget letter and forces the two types. No prediction for 4545.|
|F4 restricted|Neither type, ★, López A nor a fixed field is asserted universal. In particular (4) II is only a part of López A, absent at 2521.|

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

**Compression.** Such a list exists iff a pair exists in (1) with `r≡σs (R)`, `σ=±1`. In fact take one entry r of a dependence on `2m` entries; form s by multiplying m of the others and dividing by the remaining `m−1`. This gives the required congruence, `s²≡−M`, and can only reduce the cost by divisibility. It is possible to choose `s≠1`: otherwise (when `m≥2`) exchanging any two opposite exponents shows that all other entries are equal, and then s equals that common nonunit. For `m=1` use the other entry. Conversely a pair is already a dependence. The output w is

    σ=−1:  r/s,            σ=+1:  rs/M ;       w≡−1 (R),  B(w)|Z.     (2)

Thus VEER §6 gives a positive solution. This is an existence reduction, not a promise to retain pairwise distinctness or all earlier credits. If one also excludes `M≡−1`, the compression still works (M did not change).

**S is diagonal.** Each prime of `T=(R+1)/4` has Jacobi symbol +1 at R, by reciprocity for the odd primes and `R≡7 (8)` if T is even. By (1) M has Jacobi symbol −1, so it must spend p. Consequently `B(r/s)|T`. Two positive integers of product at most T have sum at most `T+1<R`. Thus the minus case is impossible and the plus case forces **r=s as rationals**. This does not exclude distinct representatives with no paying dependence.

## 2. Exactly which triples admit repeats?

Write an unordered solution in the following primitive coordinates, `U<V` coprime, `U+V=L t`:

    II:   AUV, pAUt, pAVt ;        4AUV=p+L,
     I:   AUt, AVt, pAUV ;         4AUV=pL+1.                         (3)

Here L is `3 mod 4`, and `U,V,t` are pairwise coprime. To see completeness, clearing denominators gives one or two multiples of p (not three). In II the p-free slot x satisfies `p/4<x<p/2` by the equation; write the other two as `pdU,pdV`. Then `L=4x−p` and `LdUV=x(U+V)`. In I write the two p-free slots as `dU,dV` and the other as `pz`. Then `p|4z−1`, `L=(4z−1)/p`, `LdUV=z(U+V)`. In either case `UV` divides x or z respectively, and `(L,x)=1` or `(L,z)=1` gives `d=At`. Equality `U=V=1` is excluded by `L|U+V`. In II `t≤U+V≤x+1<p`; in I `p∤zt` by the formula for z and the p-free slots. Thus `p∤AUVt` and A is the common gcd.

**Repeat criterion.** A solution (3) is the payment (2) of a repeated nontrivial rational root on at least one of X,Y,S iff for some prime q

    α + 2β ≥ 4,         α=ν_q(A),       β=ν_q(UVt).

Equivalently the integer `A(UVt)²` is not fourth-power-free. In fact prime roots alone suffice for this part. This criterion does not impose `M≢−1`.

*Proof.* At a fixed payment w, `M=r²/w`. At q let `z=ν_q(Z)`, `l=|ν_q(w)|`. For a root spending j positive slots at q the minimum cost, choosing the sign, is `2j+|2j−l|=max(l,4j−l)`. Thus a repeat is possible iff some q has `z+l≥4`; choose w or its reciprocal to take `r=q`. The p-letter cannot qualify. At X-II or Y-I the paying ratio in (3) is `U/V` at R=L; the budget away from p is `AUV`. At X-I the ratio is `pU/t`, budget `AUt`, and at S-II the ratio is `U/(pt)`, budget `AUt`, allowing the other leg whenever in range. These are exactly the dictionaries from (2) by VEER §6: taking the reduced ratio fixes the two exposed coprime factors and leaves A. Thus `z+l≤α+2β` always, and equality is available at each q: if necessary to expose t, use the smaller U in X-I or S-II. Indeed the extra shifts are respectively

    4AUt−p=(4AU²+1)/L < p,         4AUt−1=(p+4AU²)/L < p.

The first uses `4AU(V−U)>2`, the second `4AU²<p+L` and `L≥3`. The formulas give the required opposite residues directly. ∎

## 3. A distinct mixed pair with no rarity requirement

On X the following condition suffices:

    x=AV,     V even,        R | 1+V   (II)   or   R | p+V   (I).      (4)

It is just a reduced hit with U=1 on the corresponding X face (using V for the exposed p-free factor). The II case is the even-V part of [López A](../../B1_LINE.md). **Each** gives distinct nontrivial rational roots:

|case|r|s|M|
|---|---|---|---|
|II|`1/(V/2)`|2|`p/A`|
|I|`p/(V/2)`|2|`1/A`|

Indeed `r≡−s`, `−M≡4` by `p≡4AV (R)`, and `B(r)B(s)B(M)=px`. In II `V=2` would give `R=3` and `p≡5 (8)`. Moreover `R≡7 (8)` in (4), so neither root is even `±1 mod R`. In particular this is not the trick `M≡−1`.

## 4. Tail outside (4) on X

**Theorem.** For `P<p≤2P` and `T≥3`, the number of such primes admitting a **distinct** pair (1) with `r≡±s (R)` on X at some `R≥T` where (4) does not hold is

    ≪ P (log(2P))^C / T^(1/3)

for an absolute C. We exclude (4) only at that R. No primality of R or integrality of M is needed. The loss is deliberately not optimized.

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
