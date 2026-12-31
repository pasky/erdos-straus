# LAND — how many different small prices can one static slot expose?

## §0

Result: At every sufficiently large prime in the six Mordell classes `{1,121,169,289,361,529} mod 840` a negative static slot has **two** different ordinary minimizers of price `≍ℓ`, ℓ the least nonresidue (astronomical possible constant, §2), but neither a cheaper split nor any independent third choice through `p^.29`. More generally, below a small power of the slot size, two splits not related by powers of `4H` need four large legs (sharp cube-root exponent), and at selected soluble primes **no marked static slot at any height** has such a pair.

Label: PROVED. Elementary including quadratic reciprocity and the divisor bound; §2 also Burgess, Mertens and fixed-progression PNT; §4 also Dirichlet, elementary quadratic ideal factorization and the unit theorem; §5 also fixed-progression PNT and Brun–Titchmarsh. No GRH or prime-tuples input. Internal; no priority or effective onset claim.

Scope: At fixed prime `p≡1 mod 8` a slot `pH` with `n=4H−1`, `p∤n`. Product of the two remaining **ordinary reduced numerators** including nonprimitive splits. Not square debt or a restriction to specified denominators. In §2 one minimizer uses an in-range direct slot; no claim it minimizes there. The all-height obstruction in §5 is on chosen primes and concerns mixing at the **same static slot**, not changing H. No ES conclusion.

Review: Independent hostile cross-lab [Claude Opus, ACCEPT-WITH-FIXES](../../data/z136/xreview/REVIEW_LAND_OPUS.md), `835dac088` on `80bca9861`, CARRY interface `fb77b64b8`. Hand audit of (1) and §§1–5; §5 BT compatibility and CRT union lower bound at sketch level. Symbolic (7), (8), Pell checks; 409, 400 small random split tests, λ=1 collision searches (including `65≤H<6000` through J=2), sharpness at t=105 and §2 parameter checks at three primes near `10²⁴`. No λ>1 collision stress test, full §2 numerical minimum check, SMALL comparison audit, asymptotic constants or reproof of Burgess. Fixes below not separately re-audited.

Triage: BARRIER-SCOPED (static mixing; compare [SMALL](../z131/SMALL.md), [CRUX](../z133/CRUX.md)).

STATUS delta: none.

Here ★ means `p=4uBC−u−B` for positive integers u,B,C ([FRONTIER](../../FRONTIER.md) §2.1). This supplies an ES solution, so §5 is a method barrier on **soluble** primes.

**Exit first.** Use only the identity in [CARRY](CARRY.md) (1), `git show fb77b64b8:notes/z136/CARRY.md`, allowing arbitrary positive integers `a,b,c,m` with

    H=ab,    n=4H−1,    p+ac=n m,    p∤ac.

There is no need to have reached c by a descent. Holding `pH`, any one of the following suffices:

    c | b;           4 | ac and c | 4a b²;          16H | ac and ac | 16H³.     (1)

The **necessity** assertion for their union is only for `H>2c⁸` (§3). It does **not** apply to CARRY's own descent steps: writing r for its incoming n, CARRY §§1,4 have `H≤r^1.01`, `c≍r/√log p`, `r≥p^η` for some fixed `η>0`, so `H≤c^(1.01+o(1))`. Nor do those steps require a mark. See CARRY §2 for its own exclusions. Our §2 below uses a different supply and proves (4) independently of the `H>2c⁸` condition.

For **sufficiency**, no such size inequality is needed. At a marked slot `(n/p)=−1` and `4|a`, **each** `c=1,2,3` pays. Indeed `(r/n)=1` for every prime `r|H` by reciprocity and the supplement at two; hence `(c/n)=1` by the displayed equation. At `c=2,3` this forces `c|H` (respectively `n≡−1 mod 8,12`); use the middle test. For two alone even `4|a` is unnecessary: if a is odd use `2|b`, otherwise use the middle test. For three the extra hypothesis matters: at `409+9=11·38, a=H=3`, the static slot misses since no `E|9` has `4E≡9 mod 11`.

|Screen|Check|
|---|---|
|F1 odd squares|The marked constructions use a negative character at p, impossible on square units. No claim for scaled solutions or exemption near squares.|
|F2 numerator eight|The shift by `4H`, the dyadic test in (1) and the smooth congruences in §2 use 4. No extra halving, no conclusion at 131 or 241.|
|F3 composites|p is prime in the single-letter split and the supply. No prediction for 4545.|
|F4 restricted|The retained-slot test is Type II, not a universal assertion on ★, López or a single field at 409,2521,3361. The independent ★ in §5 is imposed elsewhere.|

## 1. Ordinary splits and the elementary switches

Take p prime `1 mod 8`. At the slot `pH`, the remaining fraction `n/(pH)` is reduced. For the unordered pair of positive rational summands write their ratio as `i/j` in lowest terms, up to inversion. Its price, the product of their reduced numerators, is

    λ² J,    λ=n/(n,i+j),     J=ij/(ij,pH).                                      (2)

Indeed the summands are `ni/[pH(i+j)], nj/[pH(i+j)]`; see also CARRY §2. Price one is exactly a payment.

When `p|ij`, orient `i=p v, j=u` and call `ρ=u/v` the stripped ratio. Thus `p∤u`, `J=B(ρ)/(B(ρ),H)` with `B(ρ)=uv`. The test `λ=1` is `p v+u≡0 mod n`. In particular `ρ` and `4Hρ` have the same λ whenever both are admissible: cancellation uses a factor prime to n. A price-one split is equivalently

    E=Hρ ∈ ℕ,      E | H²,      4E≡−p mod n,                                     (3)

using `B(ρ)|H` iff both `Hρ,H/ρ` are integral. At price one a p-letter is compulsory by `H+1<n`. Conversely (3) gives denominators `x=(pH+E)/n`, `p(H+p H²/E)/n` together with `pH` (integrality follows by `16E·H²/E≡1 mod n` and direct substitution checks the sum). Applying this budget to the three ratios `ρ=ac/(4H)^j`, `j=0,1,2`, gives exactly (1).

**Small side guard.** At price `≤C` with `n>5C²` there must be a p-letter. Otherwise take `i≤j`, `T=JH/(ij)` integral. Then `j≥n/(2λ)`, `n|λ(4T i²+J)` by multiplying the sum by `4T i`. But `T i²≤(2JHλ/n)²`, making the positive multiple too small. This guard uses no mark. We will call two splits **related** if their stripped ratios differ by a factor `4H` or `(4H)²`, in either order.

## 2. Two real minima but no cheaper split at a prescribed prime

**Theorem.** For every sufficiently large prime in the six Mordell classes take its least nonresidue ℓ. One can choose data for the §0 identity, not necessarily CARRY's descent, with

    4|a,   b∈{1,2,4,8,32},    H≍p,      n<p,   (n/p)=−1,
    c=ℓ·3^α·7^β≪ℓ,           (c,H)=1,   d=(p+m)/a ∈ {625,3125}.

The **entire** list of splits at `pH` through price `p^.29` is

    ρ=ac,   c/(4b),   c/(16bH),             prices  c, c, 16bc.                  (4)

Thus even the full unrestricted minimum is c. The first is CARRY's `1/(mH)+c/(pmb)` after removing `1/(pH)`. The second is

    1/x + c/(p H d),    x=(p+m)/4=a d/4,    0<m=4x−p<p.

Here the same marked slot offers a new in-range integral denominator (the first `mH` need not be in range). The two opportunities share the whole missing factor c. The size `c≥ℓ` already follows in this shape from `nd=4bp+c` and `χ_p(d)=1` at a marked n. The **minimum** assertion requires checking all other ways to spend the budget.

**Choosing the smooth parameters.** The primes 2,3,5,7 have positive sign at p, so `ℓ≥11`. Choose `t` even if `(-1/ℓ)(ℓ/5)=−1`, odd otherwise. For even t take `d=5⁴, t∈{0,2}`; for odd t take `d=5⁵, t∈{1,3,5}`. Put `b=2^t`. We can choose among these so that

    (4bp+d, 3·7·ℓ)=1.

Indeed p is 1 mod 3 and b and d agree mod 3. Modulo 7, `4bp` is a square and `−d` a nonsquare in the even case; in the odd case the three b's are distinct mod 7. At most one option is lost at ℓ since the ratios of the different powers of two are 4 or 16 in one direction.

Now impose on c the reduced classes

    c≡12b−d mod 16b,      c≡−4bp mod d.                                           (5)

The subgroup generated by 3 and 7 modulo `16b d` is exactly the units z with `(-1/z)=(z/5)`. Both generators satisfy this condition. Modulo `2^{4+t}`, 3 has order `2^{2+t}` by successive squaring and 7 is outside its powers already mod 8, so the projection is onto. In the kernel of this projection, `3^(2^{2+t})` generates the subgroup 1 mod 5 on the d-side (3 is primitive mod 25, hence at all powers of 5). Also `7²` can be brought to 1 modulo `2^{4+t}` by multiplying by a power of `3⁴`, since `7²≡1 mod 16` and `3⁴` generates that subgroup. This gives a kernel element `−1 mod 5`. This proves the subgroup description. By (5), `(-1/c)=−1`, `(c/5)=(-1)^t`. Our parity choice thus puts `c/ℓ` in the subgroup, giving the required nonnegative bounded exponents (the moduli form a fixed list). Reducing each exponent modulo its order gives the crude absolute bound `c/ℓ≤21^1600000`, since `16bd≤1600000`. This is not a practical size guarantee: in the [review](../../data/z136/xreview/REVIEW_LAND_OPUS.md) §2 checks near `10²⁴`, the least c for the tested choices at ℓ=11 and 13 was about `8.4·10²⁷` and `3.8·10⁴⁵`, respectively, too large even for `n<p`. No effective onset is claimed.

Set `m=(c+d)/(4b)`, `a=(p+m)/d`. Then m is `3 mod 4`, a is integral and divisible by 4, `nd=4bp+c`. We have `(c,H)=1` by the avoidance above and `(n/p)=(c/p)=−1`. Use `ℓ≤p^.154` for large p by the classical Burgess bound with Mertens (as in [LEAST](../z127/LEAST.md) §2: above `p^.154` the reciprocal prime sum through `p^.251` is `<1/2`, whereas Burgess gives negative sign on half that interval up to `o(p^.251)` errors). Thus `c≪p^.154`, and `n<p` since `4b<d`.

**All splits, not only CARRY.** In (2) put `Z=p^.29`, require `λ² J≤Z`, and write `T=JH/(uv)` after the side guard. Then

    n | λ(4b u−c v)

by (5)'s construction of n. Equality to zero gives the middle ratio. Otherwise either `u≥n/(8bλ)` or `v≥n/(2cλ)`. In the first case multiply by `4T v`, giving `n|λ(4b J−4c T v²)`. In the second multiply by `4T u`, giving `n|λ(16b T u²−c J)`. In either case the absolute dividend is `O(c² Z²)=o(n)`, since `T v²≤(JH/u)²` or `T u²≤(JH/v)²`, respectively, and b is bounded. Vanishing gives the first or the last ratio in (4). All three have λ one and the stated prices by `4|a,(c,H)=1`. This proves the assertion. No estimate here uses an average over p.

**Many different receiving slots.** Separately one can multiply c before forming m by `s²`, for any prime `p^.019<s≤p^.02` equal to 1 mod `16bd`, omitting divisors of `4bp+d`. By fixed-progression PNT there are `≫p^.02/log p` choices (only boundedly many omissions). These give different H and (4) still holds with the new c: it is `O(p^.194)`, so `c² Z²=o(p)`. This is a supply of locked static minima, **not** of payments or of transfers to an arbitrary next slot.

## 3. Pointwise rigidity even for mixed prices

Take **any** two different splits at `pH` of prices `C₁,C₂`, both ≤C with `n>5C²`. Put `K=lcm(λ₁J₁,λ₂J₂)≤C₁C₂`. Suppose `n>K⁸`. Write

    ρ=u/v < ρ′=x/y

for the reduced stripped ratios. These letters x,y are now local to the ratios. Then either the splits are related, or

    H ≤ 2 K⁸ min(u,v,x,y)³.                                                        (6)

For the general identity of §0 compare the donor `ρ=ac` of price `c/(c,b)` with an actual retained-slot payment. Assume `H>2c⁸`: then `C=c` suffices, `K≤c`, and `n>5C², n>K⁸`. Now (6) excludes an unrelated payment because this donor has denominator one. The same donor or one of its two downward switches pays exactly under (1); upward switches cannot pay since they are integers `>H`. This proves necessity there. Under the same size, primality and `H=ab, p∤ac` assumptions, replacing `p+ac≡0 mod n` by `p ac+1≡0 mod n` and using the donor `1/(ac)` works identically by reciprocation for the budget. No restriction on the size of the **other** ratio enters this argument.

Compare the three positions in SMALL §2 for square-debt comparisons. Here the inputs are arbitrary mixtures of two-rational splits, with the size conditions above. In particular a prime of λ may divide the slot label and the two λ's can differ. The coefficient K is a common denominator for the price bookkeeping, not a condition on which legs spend the budget.

### 3.1 Integer identities

For each stripped ratio r of the two, `K H r` and `K H/r` are integers of product `(K H)²`, with

    4K H r≡−Kp,       4p K H/r≡−K  (mod n).

Indeed for `r=u/v`, `uv|J H`, multiply `λ(pv+u)≡0` by `4K H/(λv)` or `4K H/(λu)`, both integral. Thus the two first coordinates differ by an integer multiple of n, as do the second coordinates since `p∤n`. Write

    e=K H ρ,   f=K H/ρ′,   W=(K²H²−ef)/n,       U=W/e,   V=W/f.

Here U,V are **positive integers**: they are the differences in the second and first coordinates, respectively, divided by n. In particular `e,f|W`. Put

    r=K²H−4W,   D=4r+K²,   nD=16ef−K²,   K²ef=D W+r².                             (7)

These follow by substitution. If `D=0` or `r=0`, the ratios differ by `(4H)²` or `4H`, respectively. Otherwise D is positive by `n>K⁸`. Also `e,f|r²`, so `r<0` would give `−K²/4<r<0` and `n≤16ef≤16r⁴<K⁸`, impossible. Hence r is positive.

### 3.2 All four legs

Put `B=K H/(uv)` (an integer, distinct from the function `B(ρ)`), `z=K v−4uU`. Then

    e=B u²,       r=B u z,       f=U+H z/u,       z>0.

The formula for f uses the last equation of (7). Thus `K f=K U+B v z` and `f|W=B u² U` give `f|K u² U²`. From `f>H/u` (weak inequality suffices) and `4uU<Kv`, we get `H<K u³ U²≤K⁴v³/64`.

For u itself use `V f=U e` again. Put

    R=K²u−4V z,    T=R v−K u z.

Expansion using `4uU=Kv−z` gives

    B T=4K U V,        v(B u R−K² V)=K z(B u²−V).                                 (8)

Hence `T,R>0`, and `B u²>V` since `f>U`. If `B u R<2K² V`, then `B z<K⁴/2` by `4V z<K²u`, and the positive integer coefficient of v in (8) gives `v≤K z B u²`. Thus `H=Buv/K≤K⁸ u³`.

Otherwise (8) implies

    v≤2K z u/R,   H≤2B z u²/R,   U≤K² z/(2R),   V≤K² u/(4z),   B≤K⁵ u/(2R).

For `u≤2R²`, since `V≥1` we have `4z≤4Vz<K²u≤2K²R²`, giving `z≤K²R²/2` and hence `H≤K⁷ u³`. For `u>2R²` the two remainders cooperate: `u | 4K V T+R²`. Indeed modulo u, `KT≡R z`, `4V z≡−R`. Consequently `T>u/(8K V)` and

    B<32 K² U V²/u ≤ K⁸ u/(R z),

giving `H≤2K⁸ u³`. Finally replacing the ratios by `1/ρ′,1/ρ` just exchanges e,f in the integer identities; this gives the same bounds for x,y and proves (6).

## 4. Counting all possible exceptional collisions before choosing p

Take `N≤H<2N`, `1≤C≤N^.01`, and let N be sufficiently large. Count distinct tuples `(H,K,e,f)`, not `(p,slot)` pairs. An entry uses a positive integer `K≤C²` and two reduced positive ratios `ρ=u/v<ρ′=x/y` with `uv,xy|KH`. Require `e=KHρ≡KHρ′ mod n`, `f=KH/ρ′≡KH/ρ mod n` and `r>0` in (7). The congruences make `W/e,W/f` positive integers as in §3.1. This list, which contains every unrelated collision at price ≤C by §3, has size

    ≪ C¹⁴ N^(1/3+o(1)).                                                            (9)

For an entry to arise at a particular p requires `n|Kp+4e`. At fixed p this bounds an exceptional set of slots, not the slots of actual solutions. Compare CRUX §§3–4 for the exact recurrence when **both** prices are one. Here there is no assumption of integrality after dividing by K and no need to run an integral recurrence with a rational coefficient.

**Proof.** Use (7) with `r>0`. We have `K H/5≤W≤K²H` by `K²H²=n W+ef`, `e,f≤W`. For `r≥N^(2/3)` put `m=U V=W²/(ef)`. Then `m≤K² W/(4r)≪K⁴ N^(1/3)`. For each such m there are `N^o(1)` possibilities. Indeed with `L=m(4m+K²)` we have

    (2L H−2m²)²−L (2W+4m H−m)² = −K² m³,

by `W²+m n W=m K²H²`. For square L factor the difference of squares. Otherwise use the maximal order of `ℚ(√L)`: a principal ideal of a solution divides `(K²m³)`, with at most `τ(K²m³)²` ideal divisors by prime splitting. Both embeddings are polynomially bounded in N, hence also bounded below by an inverse polynomial in absolute value by the nonzero norm. Thus per ideal there are `O(log N)` generators in range: the absolute value of a real quadratic unit above one is at least the golden ratio by trace and norm. This is uniform in L. Each solution determines `H,W`, and `UV=m` gives only divisor-many choices for `e,f`.

For `0<r<N^(2/3)` instead put

    P₀=r⁴/(ef),        j=K²(16 P₀−K⁶)/D.

The first is integral since `e,f|r²`. For the second, modulo D we have `16r⁴=16ef P₀≡K²P₀` by (7), hence `16K²P₀≡256r⁴≡K⁸` using `4r≡−K²`. From `K²ef≥4rW` we have `P₀≪K r³/N`, so `|j|≪K⁶ N^(1/3)`. For `j≠0`, `4jr=16K²P₀−K²(K⁶+j)` gives

    P₀ | (K²(K⁶+j))⁴.

Here `j>−K⁶` since `D>K²`. Thus there are `N^o(1)` choices of `P₀` per j, determining r, then divisor-many choices of `e,f` and n from (7). At `j=0`, `16P₀=K⁶`, and (7) gives `n=s³−s²+s−1`, `s=4r/K²`. The rational s is integral by monicity, giving `O(N^(1/3))` choices and again divisor-many `e,f`. Summing the `O(K⁶N^(1/3+o(1)))` bound over `K≤C²` gives (9). ∎

**Sharpness in the slot height, even at price two.** For odd t divisible by 105 let `s=4t+1`, `H=t s(s+1)`, `n=4H−1=s³−s−1`. Take primes `p≡1 mod 840`, `p≡−2s² mod n`, arbitrarily large by Dirichlet since `(n,840s)=1`; one can additionally force `p≡−1` at a fresh prime `3 mod 4` for ★. Then `(n/p)=−1` since `n≡7 mod 8`. Use

    ρ=s/[2t(s+1)],        ρ′=2(s+1)/s.

Both have J two and λ one: `2Hρ=s²`, `2H/ρ′=t s²` and `4t s⁴≡1 mod n` by the cubic. Their ratio is between 1 and `4H`, and both are minimizers. Indeed if (3) paid, one of `2E, 2H²/E` would be ≤`2H<n`. Its residue would be `s²` or `t s²`, respectively, each odd and below `2H`, impossible. These give `≫N^(1/3)` different H per large dyad, with `min(u,v,x,y)≍N^(1/3)`. Thus neither the cube in (6) nor the exponent of N in (9) can be improved for fixed price two. The primes are chosen separately, not one prime realizing that count.

## 5. All heights at the same prime

**Theorem.** For every sufficiently large fixed T, a positive lower proportion of primes `p≡1 mod 840` have ★, `T<ℓ≤2T`, and the following simultaneous property. At **every** marked static slot, all splits of price `≤H^.005` are pairwise related. There are at most three such splits. In particular **two different marked price-two splits at one slot are impossible**, even if neither would pay. There is no upper cutoff on H.

Indeed if three ratios occur they are successive powers of `4H` times the smallest. For price two, `λ=1, J=2`; the absolute exponent of 2 in ρ is `ν₂(H)+1`, with every odd prime in the budget of H. Thus `(p/n)=−(2/n)` by `ρ≡−p mod n`, and a mark forces `n≡7 mod 8`, hence `h=ν₂(H)≥1`. The two extreme exponents differ by `2h+2`, neither `h+2` nor `2h+4`, proving the last clause once `H^.005≥2` (automatic for large T since a mark requires `n>T`).

**Supply of primes.** In `(P,2P]`, among the primes `1 mod 840`, impose positive signs through T. Its relative density tends to `Δ=2^(−#{7<q≤T prime})` by fixed-progression PNT and CRT. Also impose `p≡−1 mod q` for **some** prime `q≡3 mod 4` in `(T,2T]`, giving the required nonresidue and ★ via `p=4·1·((q+1)/4)·((p+1)/q)−1−(p+1)/q`. The relative density with this further condition is `≫Δ/log T` by CRT and fixed-AP PNT in the q interval. Take P sufficiently large after T.

Delete marked unrelated collisions under the sign conditions alone. By (9), in each dyad `N≤H<2N` there are `O(N^.42)` possible entries at the stated prices, since `C=(2N)^.005`. For `n≤P^.6` each entry's congruence fixes at most one class modulo `n/(n,K)` if consistent. Relative to all primes `1 mod 840`, with the sign conditions, it costs at most

    ≪ Δ · 2^ω(n) / φ(n/(n,K)) ≪ Δ N^(−.97).

Here ω counts distinct prime factors. Indeed apply Brun–Titchmarsh at the lcm with `840 ∏_{7<q≤T}q`, which is `<P^.7` for large P. In counting compatible classes the fixed 840 costs an absolute factor, and at most one factor two is lost per shared sign prime; `K≤(2N)^.01`. Summation over `N>T/8` (smaller dyads cannot meet a mark) costs `≪Δ T^(−.55)`.

For `n>P^.6`, an unrelated collision implies `H≤P^2.2` for large P. Indeed when `H≥p` put `l=(Kp+4e)/n≪K²` by `e≤W≤K²H`. Then `e=l H−(l+Kp)/4` divides `K² H²`, hence divides `K²(l+Kp)²`. Since `H≤e+l+Kp` it follows that `H≪K⁶ p²`, giving the bound. Counting all integers in the progression for p costs `O(1+P K/n)`. The total is

    ≪ ∑_{P^.6/8<N≤P^2.2} N^.42(1+P N^(−.99)) = o(P/log P)

on dyads. Both deletions together leave the asserted population. These prime averages only disprove universal supply of independent small splits at a common marked slot.

**Gap.** At the prescribed prime, varying `c` can produce many different slots in §2 and even **two** minimizers at one, yet the very same missing prime can remain in every cheap representation there. At the actual bottom, for `H>2c⁸`, (1) shows what must be supplied to finish this integral-ratio route at a static slot: a marked `p+ac=(4ab−1)m` with a payable divisor, e.g. `4|a, c≤3`. In §2 the sign of `nd=4bp+c` prevents such a small c as ℓ grows. I do not have a way to force an exit with a different d or H, or to make the direct slot `x=(p+m)/4` pay. Neither the rigidity nor the collision count excludes a *single* successful split on an unrelated label.
