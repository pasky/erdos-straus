# VEER — a parity test that spends the last debt only once

## §0

Result: At one prescribed prime, on either shift `p+R` or `pR+1`, a repeated-factor Type II path funds a terminal Type II or Type I payment respectively unless an odd character of 2-power order modulo R is constant on the normalized roots **and** the successive ratios at the funded cuts increase binary rank modulo sign. In particular at most `ω(R)−1` such cuts can survive. The payment credits the entire last debt, even if it did not occur in the dependency.

Further result (§6): Under a miss at prescribed credit divisor b, on **each of the three faces**, no list of `s+1` signed divisor ratios representing roots of `−M mod R` fits the product budget, repetitions allowed (`s=ω(R)`, sharpened by the actual sign rank). A fitting list appends payment to b without any prehistory or root-height restriction. The equivalent price and quadratic load inequalities (7)–(8) are a strictly weaker fractional corollary, separately for each M and face.

Label: PROVED elementary (§§1–4,6). For the interpretations at unrestricted minima use [PUSH](../z132/PUSH.md) §1 and [HINGE](../z132/HINGE.md) §2; for the prime examples (§§5–6) also Dirichlet and CRT. Internal only, no priority claim.

Scope: A common factor `m` and **actual** divisor budget on one of two specified shifts, no pooling across shifts. Nonminimal representatives allowed; §4 gives sufficient conditions for minima throughout. The rank veto is exact for two recombinations, not for the unrestricted divisor test. No guarantee of the hypotheses at every prime, no ES conclusion outside the test.

Review: Internal hostile cross-lab [Opus](../../data/z134/xreview/REVIEW_VEER_OPUS.md) `33c23a4e8`, ACCEPT-WITH-FIXES on the combined note at `2a3a645c8` (not `17376cade` separately). Main deductions §§1–6 by hand, HINGE/PUSH at the interfaces; replays of 288 randomized §2–3 instances, the §5 block example and its payment (not minimality), and 1,639 toy §6 face outputs at b=1. No fresh proof audit of HINGE/PUSH/STABLE, no §4 converse or §7 comparison review, no STABLE specialization replay, no priority check. These fixes including the §6 strictness example not separately reviewed.

Triage: NULL (prescribed-prime sufficient test on a restricted population).

STATUS delta: none.

|Screen|Check|
|---|---|
|F1 odd squares|At an odd unit square all factors of N in §1 have positive Jacobi sign at R, excluding the negative root target (§4); in §6 keep the p-letter intact.|
|F2 numerator eight|The two shifts use division by four and the sign of `−1` at `R≡3 (4)`. No divisibility of all three slots by two is obtained; no prediction at 131,241.|
|F3 composites|Prime p in the direct range and slot tests. No assertion for 4545.|
|F4 restricted|We require no ★, López or particular single-field solution. No claim for those tests at 409,2521,3361.|

**Gap first.** For ES it would suffice at the given p to have even *one* of the dependencies below with enough valuation budget. We do not obtain that supply. The threshold is `s=ω(R)` funded **cuts** (e.g. `s+1` roots with every cut funded), **not** a count of roots of a congruence, levels, lifts, or histories. We send ratios of adjacent debts into a group of exponent two and read them back as ratios of *actual divisors*, not just products of quadratic signs. No estimates over p enter this implication, even near squares. The last operand is the opposite-residue test of [LAST](../z132/LAST.md) §§1,3; the unpaid levels need not themselves admit *any* completion.

## 1. Payment before the path

Fix a prime `p≡1 (8)` and a positive `R≡3 (4)`. Use either row, with the restriction shown. All divisors, debts and denominators are positive integers.

|row|`N`|receiving slot|payment|
|---|---|---|---|
|X, `R<p`|`(p+R)/4`|`N`|II|
|Y|`(pR+1)/4`|`pN`|I|

We want `U,V` with

    U<V,    UV|N,      R|U+V,      b|N/V.                          (1)

Write `A=N/(UV)`, `t=(U+V)/R`. The two triples, in the order direct denominator, integral p-slot, remaining denominator, are

    X:   AUV,    pAUt,   pAVt;
    Y:   AUt,    pAUV,    AVt.

Direct substitution gives `4/p`. In the [CHARGE](../z129/CHARGE.md) convention a lift at `0<k=4x−p<p` has `G|x`, `k|T+4Gu²` for `T=p` (II) or `1` (I), gcd `d=(u,x/G)`, credit `Gd` and debt `u/d`. Here take `G=A,u=U` in both rows. In X, `k=R` and `p+4AU²=4AU(U+V)−R`; in Y,

    k=(4AU²+1)/R < p=(4AUV−1)/R.

Thus the gcd is U, debt one is automatically minimal, and the credit `AU=N/V` contains b. Ordering matters: in Y one cannot simply swap U,V to protect the credit. In that row `p∤N` and `p∤t` since `AUt<p`, so it really is Type I.

## 2. A test on one trajectory

Here is the normalized arithmetic, independent of how the lifts were found. Take `M|N`, `D=N/M`, a positive multiplier `e`, and

    r₁>r₂>...>r_n>0,     r_i² ≡ −M mod R,     r₁²<M.                 (2)

The debts will be `y_i=e r_i`, with `y_n=b>1`. For the X row alone the size bound in (2) can be dropped if the orientation `U<V` is dropped in (1). Define

    W_j = r_j ∏_{i<j} r_i/(r_i,r_{i+1}),      e W_n | D.           (3)

The divisibility in (3) is a hypothesis. The W's are integers increasing by divisibility: `W₁=r₁`, `W_{j+1}/W_j=r_{j+1}/(r_j,r_{j+1})`. Thus all prior roots divide `W_j`. It equals their lcm if at every prime power its occurrences form an interval of indices: its valuation counts entries into each such interval, including at the first index. This includes nested divisor paths. Repeated exit and re-entry can cost extra.

Call a cut after j **funded** when

    e W_j r_{j+1} | D.                                                (4)

In particular every coprime consecutive pair gives such a cut. Define `z_i=r_i/r_{i+1}` as a unit modulo R; indeed `(N,R)=1` and (2) holds. These are involutions (including the identity). Let `H` be the group of all square roots of 1 in the units modulo R. It is a binary vector space of dimension `s=ω(R)` by the signs at the distinct odd prime powers.

**Theorem.** Either of the following tests supplies (1) with `b=e r_n`:

* A. `−1∈span{z₁,…,z_{n−1}}` in H.
* B. At **any one** funded cut j, the image of `z_j` in `H/⟨−1⟩` lies in the span of the preceding images (the empty span is trivial).

Consequently **s funded cuts suffice**. For example `e∏r_i|D` and `n≥s+1` suffice. There is no requirement that the path be made of distinct primes or even that its members be squarefree.

**Proof.** Products in the binary span use subsets, not multisets. For a subset J of edges put

    P_J=∏_{i∈J} (r_i/r_{i+1})

as an actual positive rational. For any prime, abbreviate `a_i=ν(r_i)` and `w_j=ν(W_j)`. We have

    w_j=a_j+Σ_{i<j}(a_i−a_{i+1})₊=a₁+Σ_{i<j}(a_{i+1}−a_i)₊ .      (5)

For A take a subset giving −1. In lowest terms `P_J=V/U>1` by strict decrease and nonemptiness. Its numerator has valuation at most `w_n−a_n`, its denominator at most `w_n−a₁`. Hence `UV|W_n` and `r_n V|W_n`. This proves (1), including the **last** credit even when the last several edges were not selected.

For B take a subset J with `max J=j` giving ±1. The minus case is A. In the plus case change the representative nonlinearly:

    T = r_{j+1}² P_J = r₁ r_{j+1} ∏_{i<j, i∉J} (r_{i+1}/r_i).

It satisfies `T≡−M mod R` and `0<T≤r₁ r_{j+1}<M`. Thus `U/V=T/M` in lowest terms has the correct orientation. The positive valuation of T is at most `a_{j+1}+w_j` by using `T=r_{j+1} r_j P_{J∖{j}}` and (5). Its negative valuation in absolute value is at most `w_n−a_n` by the displayed complementary product. Thus if `T=L/B` in lowest terms, `e L|D` by (4), `e r_n B|D` by (3). Since `(L,B)=1`, `L B|D`; hence `UV|M L B|N` and `e r_n V|M e r_n B|N`. This proves (1). In X alone take the same `U/V=T/M` without comparing sizes. It cannot equal 1 by the residue. ∎

The cut condition is a sufficient test, not the exact cost of a particular plus dependency. The two valuation inequalities can instead be tested on that T directly. The use of a *square* of the next root does not spend that root twice: the descending edge into it cancels one copy. Merely having a long chain of edges with all `z_i=1` need not give a single funded cut.

## 3. Exact character alternative for these two tests

Both tests fail iff the following hold together:

1. Some odd character of 2-power order modulo R is constant on the `r_i`.
2. At every funded cut j there is an **even** character of 2-power order modulo R, constant on `r₁,…,r_j` but taking the opposite value at `r_{j+1}`.

Here opposite means multiplication by −1, and odd/even means value −1/+1 on −1. Characters may change with j in 2. Indeed the first is separation of −1 from the edge span, and the second is separation of `z_j` from the preceding span together with −1. Every binary functional on H extends to such a character: on each cyclic odd-prime-power unit factor of order `2^a u`, u odd, send a generator to a primitive `2^a`-th root for the selected places, and to 1 elsewhere. This restricts to −1 on the selected local involutions. Conversely restrict a character to H. This is finite linear algebra, not a prime-distribution or Kummer input. Ordinary Legendre symbols suffice when all prime divisors are `3 mod 4`; at `1 mod 4` they are trivial on the local involution and cannot implement that bit.

In the product-budget case `e∏r_i|D`, there is an exact block interpretation. Count a block as each `r_i` and M, each usable once with sign or omitted. Put `t₀=r₁ mod R`. If `ord(t₀ mod H)>n+2` (order of its coset in the quotient of the unit group by H), A or B succeeds **iff** a signed block product equals −1 mod R. In fact the constructions use only such products: adjacency exponents telescope to `0,±1` and the exponent of `r_{j+1}` in T is 1. Conversely write `r_i=t₀ σ_i` with `σ_i∈H`, `M=−t₀²`. In a hitting product with exponents `c_i,c_M∈{0,±1}` the coset forces `Σ c_i+2c_M=0`. Thus the nonzero root support has positive even size and its σ-product is ±1. Pair consecutive members of that support in index order: the product of z's on the intervening disjoint edge intervals equals that σ-product. Minus gives A; plus gives B at its last edge, since all cuts are funded. Without the order hypothesis there may be other hits. Even with it this is **not** a characterization of the full divisor box if factors can be split or there are other letters.

## 4. Obtaining the input from actual lifts

The same arithmetic applies on two different loci. Use one row only:

|row|`h` (quotient)|`v` (uncredited)|`4N=hp+v`|
|---|---|---|---|
|X|1|R|`p+R`|
|Y|R|1|`Rp+1`|

Take a positive factorization `4N=m d`, and strictly decreasing debts `y_i>1` such that

    m+y_i²=4R G_i,      G_i>0 integral,       d(m−y_i²)>2v.          (6)

In X the inequality reads `d(m−y_i²)>2R`, in Y `d(m−y_i²)>2`. The Type II lifts are

    k_i=(v+d y_i²)/h=4G_i d v−p,   x_i=G_i d v,    u_i=d y_i,
    credit G_i d,    debt y_i.

Indeed `h v=R`, `p h+v=m d`; expanding gives the identity for `k_i`, with (6) exactly the upper direct bound. Since `(m,R)=1`, every `y_i` is a unit modulo R, giving the claimed gcd. Also `p+4G_i u_i²≡4G_i d(v+d y_i²)≡0 mod k_i`. Conversely, for a Type II lift with this h,v and common gcd d, `x_i=G_i d v` and `h k_i=v+d y_i²` give `hp+v=4hG_i d v−h k_i+v=d(4R G_i−y_i²)`. Thus `m=(hp+v)/d` is common and the direct range gives (6). A common shift after cancelling `g=(h,v)` can be used if the **reduced** quotient or uncredited factor is 1: since `(y_i,v)=1`, `g|d`; replace `(h,v,d,G_i)` by `(h/g,v/g,d/g,g²G_i)`. This keeps `x_i,k_i,y_i` and increases credit by g. Apply the hypotheses to the resulting data, not to the old d.

**Normalization.** All `y_i` have the same parity. Put `e=1` if odd and `e=2` if even. Then

    M=m/e²,      D=d e²/4,       r_i=y_i/e

are integers: odd debts give m odd and `4|d`, even ones give `4|m`. We have (2). The further condition (3) is exactly the requirement that the path cost `y_n∏_{i<n} y_i/(y_i,y_{i+1})` divide D. In particular every debt divides d, so every displayed credit covers **all** the debts and the path transfers are whole, including on the partial-credit X side. For an interval path just `y_i|d` for all i suffices (the debts are odd if `D=d/4`). The preceding credit itself need not persist. Tests A or B now append a whole transfer to a levelwise minimum one. Even if no intermediate lift was minimal, the final payment still works. In X, the final direct level R is below all `k_i`; in Y no distinctness of the final level is required for nonminimal starts.

**Actual minima.** For example, at sufficiently large p take `m≤p^.06`. In X, if each `G_i` is squarefree and prime to R, the hypotheses of [HINGE](../z132/HINGE.md) §2 hold since `R,G_i,y_i≤m`: each displayed lift is the unique unrestricted minimum. In Y take odd debts with `(G_i,y_i)=1` and no prime of `y_i` dividing `d/4` twice. In [PUSH](../z132/PUSH.md) §1 both costs are `y_i` (the square-part correction of `d/4` is coprime to `y_i`). Its inequality (2) holds: `x_i/k_i ≤ G_i R/y_i² ≤ m/(2 y_i²)`, `G_i≤m`, `k_i≥p y_i²/m`, so the ratio of the left side to `k_i` is `O(m⁵ y_i²/p)=o(1)`. Thus all displayed debts minimize over both types without any credit guard, and the final level must be new. An even `y_i` in Y cannot be minimal: `G=d,u=y_i/2` gives I with debt at most `y_i/2`. Oddness of the roots was not needed in §2. Oddness of R was used for the sign group and `R≡3 (4)` is essential to these receiving slots: for `p≡1 (8)` neither row even defines an integer N otherwise. In particular the quotient-five population of PUSH §5 is **not** an instance.

**Square check.** At an odd square in place of p with R coprime to it, every odd prime l of N has `(-R/l)=1` by the respective shift, hence `(l/R)=1` by reciprocity. Also `2|N` implies `R≡7 (8)`. But (2) forces `(M/R)=−1`. This uses prime-power CRT signs for the actual test and only Jacobi for the control. There is no assertion about scaled solutions at squares.

## 5. Sharpness on the block budget and a four-root example

For each s take a squarefree `R≡3 (4)` with s prime divisors, one `3 mod 4` exceeding `2^{2(s+3)}`, the others `1 mod 4`. Take an odd `t₀≡2 mod R`; then its order modulo H exceeds `s+3`, by reducing `2^{2j}−1` at the large prime. Use H-sign vectors `σ_i` with zero bit at that prime; on the other `s−1` places take first zero, then each standard basis vector. These s vectors are affinely independent even modulo global sign. One can add a further vector with zero bit at the large prime (even a repeated vector). Choose distinct primes `y_i>7` representing `t₀ σ_i` modulo R in strictly decreasing order, choosing from the end by Dirichlet. Choose a prime `m>y₁²` with `m≡−t₀² mod 4R`.

In Y impose `p≡1 mod 840` (a Mordell-hard class; only `1 mod 8` is needed for the test), `Rp≡−1 mod m` and `Rp≡−1 mod y_i` to valuation exactly one in `Rp+1` at the `y_i`. These are compatible reduced classes by CRT (take m also above 7). There are arbitrarily large prime p, treating the labels as fixed. For them (6) holds since `d=(Rp+1)/m` grows; (3) and all cuts hold by distinctness, and the Y minimum conditions hold since no `y_i|m`. The first s roots admit **no** signed block hit together with M by §3; with the additional root the theorem pays on the same path. This is optimal only on the block budget: other divisors of N are completely free. No period lower bound is inferred.

For explicit smaller parameters use

    R=195=3·5·13,     m=414131,       (y₁,y₂,y₃,y₄)=(643,397,163,97).

These m and debts are primes (trial division through 643 suffices); `G_i=(1061,733,565,543)`. Here `t₀=7` gives the four sign patterns with first bit zero, and order 6 modulo H (order 12 at 13). For at most three roots `6>n+2`, so §3 rules out every signed block hit with m: any nonempty even subset would be a pair with different images modulo global sign. For all four `6=n+2`, so the §3 iff does **not** apply. Instead their σ-product is +1 and §2 directly at the cut `j=3`, `J={1,3}` gives

    U=643·163·97=10166473,    V=414131·397=164410007,    t=895264.

Consequently for any `p≡1 mod 840` satisfying the Y divisibilities above, `N/V` covers 97 and the §1 triple pays; the sufficient minimum test requires `p≥m^{1/.06}` (order `10^94` here) and p sufficiently large. In this example `t₀` need only be the reference root in §3, not necessarily the first one: ratios of roots belong to H. The 5 and 13 signs are invisible to Legendre tests on these ratios.

## 6. A pointwise test with arbitrary incoming debt and arbitrary root heights

Here **change the budget**. Fix any b (including 1), and allow M and all root representatives to be positive rationals. For `w=a/c` reduced let `B(w)=ac`. Take one row, requiring `(b,p)=1` (automatic for debts below p):

|face|budget Z|range|receiving slot|
|---|---|---|---|
|X|`p(p+R)/4`|`R<p`|`(p+R)/4`|
|Y|`(pR+1)/4`|any|`pZ`|
|S|`p(R+1)/4`|`R<p`|`Z`|

**Output rule.** A positive ratio `w≡−1 mod R` with `b B(w)|Z` gives a direct payment with credit divisible by b. In Y use (1) on orienting with the smaller term first. In X if no p occurs in `B(w)` do the same, using `(b,p)=1`. Otherwise write the two terms as `pU,V` and set `A=(p+R)/(4UV)`, `t=(pU+V)/R`. The direct lift at R is I with `G=A,u=U`: indeed `R|1+4AU²` by multiplying by the unit V, and its triple is `AUV,pAUt,AVt`. In S the two terms must include p, else their sum is at most `(R+1)/4+1<R`. Write them as `U,pV`, `A=(R+1)/(4UV)`, `t=(U+pV)/R`. The triple is `AUt,pAUV,pAVt` from II with `G=A,u=U`: `k=4AUt−p=(p+4AU²)/R` is below p since `4AU²≤(R+1)²/4<p(R−1)`. In both new cases `b|A` and the credit is `AU`. This is just the elementary opposite-divisor reading, not the supply. For the square control keep p as a single letter as at the prime input: it would itself be a square, and each odd prime l of `R+1` has `(-R/l)=1`, with `2|(R+1)/4` again requiring `R≡7 (8)`. No separate use of factors of a composite p is authorized by the prime proof.

**List exclusion.** A miss for this rule implies the following simultaneously for all `M,D` with `b B(M) D|Z`, D a positive integer. Neither M nor the root set needs to be chosen independently of p. Write

    ℛ = {r∈ℚ_{>0}: B(r)|D,  r²≡−M mod R},   a_l(r)=|ν_l(r)|,   d_l=ν_l(D)

for primes l dividing D; all denominators here are units modulo R. No list of more than `s=ω(R)` members of ℛ, **repetitions allowed**, has `∏ B(r)|D`. On any nonempty subfamily one can replace s by

    1 + dim span{ class(r/r′) : r,r′ in the subfamily } in H/⟨−1⟩.

**Price test (weaker corollary).** Write ℛ and s for the chosen family and its bound, including the subfamily variant. There are nonnegative real prices `λ_l` such that

    Σ_l d_l λ_l² ≤ s,        Σ_l a_l(r) λ_l ≥ 1  for every r∈ℛ.       (7)

Equivalently for **every probability law** on the family,

    Σ_l (𝔼 a_l(r))²/d_l ≥ 1/s.                                      (8)

By scaling, (8) bounds the total mass `Σ_r w_r` of any nonnegative fractional weights by `√s` when `Σ_l (Σ_r w_r a_l(r))²/d_l≤1`. This is a quadratic load bound, not the ordinary linear fractional matching problem.

For example at squarefree D the summands are the squares of the actual incidence probabilities `Pr(l|B(r))`. A violation gives an honest payment crediting b. This applies just as well when b is a minimum at another level as when it is a deliberately long or partially credited debt. One must reserve b in `b B(M) D|Z`; unlike §2 this version does not recover its cost by orienting the path.

**Proof.** No list of `s+1` members of ℛ, allowing repetitions, can have `∏ B(r)|D`. Indeed two copies r already give `r²/M≡−1`, with `B(r²/M)|B(M)B(r)²`. For distinct members, place them in decreasing order. Form the adjacent involutions as in §2. Some image depends on its predecessors modulo global sign, so some nonempty edge subset J gives ±1. The proof of §2 gives `P_J` in the minus case or `r_{j+1}² P_J/M` in the plus case (`j=max J`). The root exponents are still `0,±1` by telescoping, so in either case the reduced ratio has cost dividing `Z/b`. No size restriction remains. In particular 1 cannot belong to ℛ (already `M≡−1`). For the strengthened bound use exactly the same dependence test in the indicated span, so a list longer than the replacement bound is impossible. In the rest of the proof use s for either bound.

Give l exactly `d_l` distinct slots. After choosing r from the law, choose uniformly an `a_l(r)`-subset of its slots, independently across l. In the finite graph of these nonempty selections join two vertices if their slot sets are disjoint. A clique has size at most s by the list exclusion. Thus two independent selections meet with probability at least `1/s`: for the maximum edge probability over vertex laws one can take support on a clique (for two nonadjacent positive-weight vertices merge them into the one with larger neighbour mass, never decreasing the edge probability); on a clique use Cauchy. But the expected size of the intersection is exactly the left side of (8). This proves (8).

Equation (7) implies (8) by Cauchy. Conversely the empty family needs no prices besides zero; otherwise minimize the left side of (8) over the compact simplex, with value f and means `u_l` at a minimizer. Mixing this law with an infinitesimal positive mass at any r gives `Σ_l u_l a_l(r)/d_l≥f` by the one-sided derivative. Hence `λ_l=u_l/(f d_l)` works at cost `1/f≤s`.

**Strict loss.** In X take `R=11, M=29, b=1` and D a product of four distinct primes above 29, each `2 mod 11`. These budgets occur for arbitrarily large prime `p≡1 mod 840`, `p≡−11 mod MD` by CRT and Dirichlet. Each pair of the four primes has product `4 mod 11`, a root of `−M≡5`. Thus two disjoint pairs violate list exclusion (`s=1`). Yet no root uses fewer than two slots: the empty and singleton residues `1,2,6` are not roots. Prices `1/2` at each prime satisfy (7), even on every subfamily. Hence (7)–(8) cannot replace list exclusion without loss.

**Join after a supplied long root.** At any direct level `R<p`, write `x=(p+R)/4=Gdv`, `u=dy`, with a lift of type T. Multiplication by v gives `R|v+(p/T)d y²`. Thus in X take `M=v/((p/T)d)` and, for any incoming `b|G`, take `D=G/b`. Indeed `b B(M) D|px` even without reducing the fraction for M first. This includes the full-credit levels of [STABLE](../z133/STABLE.md) with `v=1,d=g`. The *integer y need not divide anything*. Seek signed ratios supported by D representing the same square, after any changes of signs or representatives. Even just two representatives `r,r′≡y mod R` with `B(r) B(r′)|D` pay by `r r′/M`, including when neither equals the original y. If only a distribution is supplied, (8) applies with the dimension of its actual signs. A failure at the prescribed credit b forces (7) for every such choice of M; there is no assertion of one common price vector as M varies.

This implication tests a *distribution among funded representatives*, not the incidence of split prime signs or the number of shifts. The price bound by itself is not a certificate of a miss, nor is the converse from payment to a violation asserted.

## 7. What remains at prescribed p

For the proof search one can reverse the order. At a given p choose R and one row of §1, inspect factors `M|N` with `−M` a unit square at R, and look for roots in `D=N/M` **itself**. Distinct supported roots with no double expenditure (3) and s cuts (4), or one of the weaker tests, suffice. The X version does not even need short roots for payment. Choosing M and roots before p in §5 proves sharpness, not this existence assertion.

One possible shortcut is very limited: for R a prime power, *one* funded pair suffices (equal or opposite roots); for larger R the binary rank test deals with mixed orientations. However if a prescribed path reuses just one prime of d in all debts, to its full valuation, every cut can fail (4). A constant odd character is then a real obstruction to test A. Conversely on a selected shift where the roots are in many different signs, (3) cannot be inferred merely from their individual divisibilities. For prime-power R the first two distinct roots also have `r₁+r₂≥R` by the two orientations; small roots from an unrelated progression cannot substitute.

The earlier schedules [HOP](../z133/HOP.md) §7 and [BACKBANK](../z133/BACKBANK.md) §§14–17 change their labels, and [STABLE](../z133/STABLE.md) §§1–4,8–9 changes the direct level and allows long roots that need not divide the new complementary factor. Their counts do not give (3) at a common shift. Nor is `p+16` in [LAST](../z132/LAST.md) an eligible X shift. The unresolved supply is of reusable divisors under (3) on **one and the same** integer, not of even dependencies among unrelated labels. There is no argument here that all failures of ES at a prescribed prime would contradict the character and valuation restrictions together.
