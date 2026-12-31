# WEAVE — when a minus payment needs every root

## §0

Result: At a prescribed prime an integral VEER minus path paying **and covering its last debt** compresses to two individually funded roots (possibly a repeat). Without that last condition, even at `ω(R)=3` the shortest paying path can require arbitrarily many roots on **both X and Y**, against all rational reserves, individually funded roots, both global signs and repetitions. At a common R the two outcomes can also be opposite despite matching signs and all three-root incidence counts. The preliminary lifts can all be unrestricted minima; a separate rational version can even protect a terminal divisor.

Label: PROVED, elementary in §§1–2 and relative in §§3–5 to CRT, Bertrand, Linnik, Siegel–Walfisz and the elementary [TOLL](../z135/TOLL.md) §4 joint lock. No effectivity or priority claim.

Scope: Individual funding means a reserve separate from each root, not separate copies of the roots. One label, one face and one common reserve per path. The separating primes are constructed **last**, not an ES proof at an arbitrary prime. Other labels are not ruled out.

Review: none.

Triage: METHOD-CX / BARRIER-SCOPED.

STATUS delta: none.

F1: With an odd unit square in place of p and its letter kept intact, all budget primes (or that letter) have positive Jacobi sign at R, excluding the reserve, as in [VEER](../z134/VEER.md) §§4,6. No claim against scaling. F2: the shifts divide by four; in the simultaneous construction even the budgets are odd. No conclusion at 8/131 or 8/241. F3–4: prime p, no transfer at 4545, no insistence on ★, López or a single field at 409, 2521 or 3361. No distance from squares used in the pointwise results.

## 1. Exit and prices

Fix a prime `p≡1 (8)` and a positive `R≡3 (4)`. Write `B(a/b)=ab` for positive ratios in lowest terms. Use **one** row:

|face|N|budget Z|range|
|---|---|---|---|
|X|`(p+R)/4`|`pN`|`R<p`|
|Y|`(pR+1)/4`|N|all R|

A payment is a positive `w≡−1 mod R`, `B(w)|Z`. This gives ES(p) by VEER §6. In particular with `w=V/U>1`, `UV|N`, `A=N/(UV)`, `t=(U+V)/R`, use

    X: AUV, pAUt, pAVt;         Y: AUt, pAUV, AVt.

This orientation gives credit `AU=N/V`. A prescribed credit **divisor** b means `b|N/V`; `b B(w)|N` would impose more. On X if a p is used orient as `pU/V`, `A=N/(UV)`, `t=(pU+V)/R`, giving `AUV,pAUt,AVt`.

Here is the actual input sought. For some positive rational reserve M take positive rational roots

    r_i² ≡ −M mod R,          B(M) B(r_i) | Z     for each i.       (1)

Take a nonempty selection of successive edges in decreasing order of the roots. Their product P (multiply `r_i/r_{i+1}` on selected edges) is a product with exponents `0,±1` of sum zero. Its sign at each prime power of R is the product of those of the selected edges, since each ratio squares to 1. We seek **global minus** together with `B(P)|Z`; a sufficient test below uses local signs and prime **incidences**. No price on the running product of the path is assumed. The two-root tests compared are

    r ≡ −s: w=r/s,          r ≡ s: w=rs/M,          B(w)|Z,          (2)

with (1), including repetitions and allowing even one root 1. Two copies of 1 merely say M already pays and are not counted. Nor should one drop the separation between reserve and root in (1): an already paid `w=r/s` split into complementary subproducts would then trivially allow `M=rs`.

## 2. Why preserving the terminal debt matters

**Compression.** On either N alone let `M|N`, `D=N/M`, `r_i|D` be positive integers satisfying the root congruence, `r=r_n>1`. If `P=V/U>1` in lowest terms pays with

    UV | N,                 r V | N,                               (3)

then (2) works on N. One may take both roots different from 1. This includes the genuine last-debt requirement `e r V | N` of VEER §2, without assuming its running budget. When `r V|D` and `UV|D`, `r,rP` already do it with reserve M. In particular this works for squarefree N, even with unlimited re-entry.

**Proof.** If `UV∤D`, some prime q of P occurs to absolute exponent at least two: every prime of P must occur in D. Orient `w=P` or `1/P` to put that power upstairs. Then the repeat q with reserve `q²/w` pays that same w, since `q² B(q²/w)=UV`. Otherwise set

    h = r V / gcd(r V,D),        r′=r/h,        s′=r′P,       M′=M/h².

By (3) and `V|D`, `h|gcd(M,r)`, so `B(M′)|M`. Both `B(r′),B(s′)` divide D: `r′V|D` and `U|D`. The squares are `−M′` and the ratio is P. If `h<r` this proves the claim with the same payment. If `h=r`, we have `r|M` and `r|D`. The original r repeated pays `r²/M` under (1), even protecting r: `r B(r²/M)|N`, by `y+|2y−m|≤m+d` for `y=ν_q(r)≤min(m,d)` and `(m,d)=(ν_q(M),ν_q(D))` at every q. If one root 1 is allowed, the transformed pair still pays P itself. ∎

Thus the interest of unrestricted re-entry for **integral** roots is in getting a solution without preserving that debt. This is not a statement that one can find the pair from p alone. For rational roots even `B(r_n) V|N` does not force such compression, as follows.

## 3. Simultaneous separation theorem

Fix `n≥8` divisible by four. Prescribe hit or miss independently on X and Y. In either version below, for unbounded squarefree R with **`ω(R)=3`** there exist primes `p≡1 (840)`, `R≍(log p)^1000`, with the following simultaneous properties on the **full** X and Y rows, separately at that same R:

* Z is squarefree. There is a prime `M|N`, `M≢−1 mod R`, and a decreasing path of n roots in (1), all `>1`, `r_1²<M`. On both rows every other edge starting with the first gives global minus. The two paths even have the same residues and the same **three-root incidence tables**: on the primes occurring in at least one path root on that row, the joint counts of each signed valuation pattern at any ≤3 specified indices agree. Some prime with just one slot in N occurs in `n/4` separate runs in the path (unbounded excess entries, not a claim about the numerical size of the running product divided by D).
* On a hit row the alternating product P pays on N and is the **only** payment on Z up to inversion. All n distinct roots are needed in any paying minus product of root ratios from (1), even allowing repetitions, arbitrary exponents on the ratios and any rational reserve. On a miss row there is **no** payment on Z.
* No (2) works, except two copies of 1. Nor does any multiway **plus** recombination `r² P_+/J` with `P_+≡1` formed from ratios in the same family (1) at reserve J, except the all-unit case. On the third face S, budget `p(R+1)/4`, there is no payment at all at this R.
* **Integral version.** All n roots are odd integers and are debts at n distinct direct levels, each an unrestricted level minimum. Each of these preliminary lifts credits every debt in the path. On a hit the final payment does **not** credit the last debt.
* **Rational version** (different inputs). The n roots are genuine fractions. On a hit the payment protects `B(r_n)` in the sense `B(r_n) V|N`, `P=V/U>1`. This is a divisorial condition, **not** a path of CHARGE lifts.

The proof uses the cofactor deletion idea of [HELIX](../z135/HELIX.md) §§3–4. Here we must delete on both rows including the p-letter on X, prescribe a unique net dependence and still rule out **overlapping** rational pairs.

### 3.1 The planted factors

Write `σ_i=(−1)^{i+1}`, `1≤i≤n`. Call a set balanced if `Σ_{i∈S}σ_i=0`. Take the following **indexed** tags, keeping duplicates separate:

* Every balanced pair, every balanced four-set, and `S₀={i : i≡1,2 mod 4}`.
* Eight switches `S={5,6}∪A`, with A the subsets of `{1,2,3,4}` of **odd** size for a hit and **even** size for a miss.

Give each tag a different fixed prime `l_S>7`, matching the eight switches in any order across rows, and take one further fixed prime `c₀>7` distinct from those. Put `u_S=l_S` except on the switches, where `u_S=l_S^{60/|S|}` so `u_S^{|S|}` is identical on the two rows. Let L be 840 times the product of all these fixed primes. Use `R≡3 (8)` and `R≡1` at every odd prime of L, with three distinct prime factors larger than L (choose two primes `1 mod L` and vary the last in the required class). Partition the odd indices into two classes of odd size each and do the same for the even indices, using the same partition on the two rows. Use four sign vectors `ε_i` constant on these four classes, one each of `−++`, `+−+`, `++−`, `+++` at the primes of R. Thus `∏ε_i=−1` globally.

The following choices are made twice, once per row with **disjoint** primes. Put `δ_i=τ_S=1` in the integral version. In the rational version take `δ_i=−1` for even `i<n` and `+1` otherwise, `τ_{ {i,i+1} }=σ_i` for the balanced pairs with `1≤i≤n−2`, and all other `τ_S=1`. Choose primes `g_i,q_S,M` all above R with

    z_S:=q_S^{τ_S} ≡ u_S,       v_i:=g_i^{δ_i} ≡ 3 ε_i ∏_{S∋i} u_S       (mod R),
    T=3^{n−1} ∏_S u_S^{|S|},          M ≡ −T² mod R,     M ≡ 3 mod 4.

Write

    F=M ∏_i g_i ∏_S q_S,          r_i=∏_{j≠i} v_j ∏_{S∋i} z_S.

Then `r_i≡−T ε_i` and `F mod R` is a **fixed positive rational** `F_*` supported on `3,u_S`: the minus in M cancels `∏ ε_i`. We may require `r_1>…>r_n>1`, `g_n>∏_{i<n} g_i`, `M>r_1²`, with all the primes `R^{O_n(1)}`. For the integral case choose the tags first and then take each g sufficiently larger than all previous choices. For the rational case first take `g_1,…,g_{n−1}` with each exceeding the product of all previous ones, so `r_n>1`. Choose the tags other than the pairs `{i,i+1}`, `i≤n−2`. Among these remaining pairs take those with even i in **increasing** i, each sufficiently large, and those with odd i in **decreasing** i, each sufficiently large. Indeed in `r_i/r_{i+1}` for `i≤n−2` the only still adjustable pair tags have indices `i−1,i+1` when present. For odd i the tag of index `i+1` prevails upstairs, for even i that of index `i−1`. Now choose `g_n` large enough for `r_{n−1}>r_n` and the product condition; no earlier comparison changes. Each root has a denominator, even after omitting one g with negative digit. Lastly choose M. All lower bounds can be imposed by the reduced digit 1 at an auxiliary prime just larger than the bound, by Bertrand, CRT and Linnik; there are only boundedly many polynomial requirements at fixed n.

At any p placing F on the respective shift, (1) holds, and `M≢−1` for large R since `T>1` is fixed. The selected product is

    P=∏ r_i^{σ_i}=∏ v_i^{−σ_i} ∏ z_S^{Σ_{i∈S}σ_i} ≡ −1.

Only the switches have possibly nonzero exponents among tags. Their exponents are `±1` on a hit, but include 2 on a miss. In the integral case V contains every even-index g; in the rational case it uses only `g_n` among the g's. As no switch touches n, this gives the asserted credit distinction once Z is squarefree. The factor `q_{S₀}` has precisely the claimed runs. And the switches have identical joint counts at any three indices: at least one of the four variable membership bits is unspecified, so exactly half the assignments at the free bits have each parity. All other signed incidence columns agree by construction.

## 4. Fitting the full words at both shifts

Let `X₀=exp(R^.001)`. Seek primes `X₀<p≤2X₀` satisfying

    p≡1 (L),     p≡−R (F_X),     pR≡−1 (F_Y),     p≡4F_X c₀ (R),

with subscripts on the two planted F's. This is a reduced class modulo `K=L F_X F_Y R`, a bounded power of `log X₀` at fixed n. By Siegel–Walfisz there are `≫X₀/(K log X₀)` such primes. Write `N_X=F_X C_X, N_Y=F_Y C_Y`; in particular

    C_X ≡ c₀,      C_Y ≡ (4F_Y)^{-1}        (mod R).

For each row C runs over part of an arithmetic progression in `[Y,3Y]` of step H, with

    X: Y=X₀/(4F_X),       H=K/(4F_X);
    Y: Y=X₀ R/(4F_Y),     H=K R/(4F_Y).

Here Y as a scale in the proof is not the name of the row. `Y/H=X₀/K` in both cases. The progression is primitive. At primes of L this uses `p≡1`, `R≡1` at the odd primes and `R≡3 (8)` at 2; at the other F use that its primes exceed R and cannot divide `R²−1` (R is odd); at primes of R use the displayed classes.

Discard sharing of C with its own F, at cost `O_n(X₀/(KR)+1)` per row even counting all integers. For primes `7<l≤(log X₀)^3` outside K, the additional condition `l²|C` fixes one reduced class modulo `l²` for p. On either row these cost a fraction at most `∑_{l>7}1/φ(l²)+o(1)<1/7` by Siegel–Walfisz (take sufficient log saving). Larger squares outside K cost

    ≪ X₀/(K(log X₀)^3) + √Y

per row by counting terms of the progression. Thus both Z's are squarefree for a positive fraction of the original count. On X the extra p is a separate prime since `N_X<p`.

**Cofactor deletion.** On either Z consider every positive word `W≡−1 (R)` with digits in `−2,…,2` on each prime, including p on X. This covers payments and all `r²/J` from (1), even for rational r,J. Discard inputs admitting any such W with nonconstant digits on C. To bound this discard, group the primes of C by digit j into five products `C_j` with product C. Let h be the digit of a largest group, which has size `≥Y^{1/5}>H`. Substitute

    ∏ C_j^j = C^h ∏_{j≠h} C_j^{j−h}.

All factors outside the four smaller groups now have known residues modulo R given by a fixed positive rational times a sign vector: use the displayed congruences for C, the p-letter and the planted factors. There are only boundedly many possibilities at fixed n. At least one of the four smaller groups is `≥R^.01`. Otherwise squaring to remove signs and clearing gives a congruence with each side `O_n(R^.32)<R`, hence an equality of positive integers. But the nonempty smaller groups have primes prime to L and to one another, each occurring on just one side.

Fix which smaller group is that large, and the values of the other three. Modulo R the specified group is then in at most `4^{ω(R)}` classes by a power equation of degree at most four. The reciprocal mass of its choices through `3Y` is `≪4^{ω(R)}(R^{−.01}+log(3Y)/R)` by progression spacing. The three other groups each cost `O(log(3Y))` harmonically, and given product v of all four, the largest group is in **one class modulo H** at cost `O(Y/(Hv))` since C is a unit at H and the group exceeds H. Thus for each row, counting even all integers C, the discarded number is

    ≪_n (X₀/K) log³(3Y) (R^{−.01}+log(3Y)/R) = o(X₀/(K log X₀)).

There remain primes meeting all requirements. The use of H rather than just R permits the simultaneous deletion; no independence of the factorisations is assumed.

## 5. All remaining roots, payments and preliminary minima

For a remaining word constant on C, square out the signs again. The fixed positive rational must now equal 1 exactly, for R sufficiently large at fixed n. In Y the exponent at 2 forces the digit on C to be zero. In X it first forces zero on p and then the exponent at `c₀` forces zero on C. Thus write

    W=M^e ∏ v_i^{d_i} ∏ z_S^{f_S},                |e|, |d_i|, |f_S| ≤ 2.

The `3,l_S` exponents and the original **unsquared** signs give exactly

    Σ d_i + 2(n−1)e = 0,          f_S + Σ_{i∈S} d_i + 2|S|e = 0,
    e + Σ_{i∈C} d_i odd for each of the four index classes C.

Indeed the last rule follows at the three classes carrying minus signs, and then at the fourth by the first equation. Here `|e|=2` is impossible by size.

**Payments.** All digits must have absolute value at most one, so `e=0`. There are nonzero d's in each class, hence at least two of each sign since they sum to zero. No +1 occurs in both parities of index, since their balanced pair would give `f_S=−2`. Similarly for −1. Both parities are used, so up to inversion the nonzero digits are `σ_i`. There are equally many zero positions in each parity. If two or more, two positive positions padded by two opposite-parity zero positions give an impossible four-set tag. If exactly one in each parity, its class would have an even number of nonzeros (each class has odd size). Thus all digits are `σ_i` up to global reversal, and all tags are determined. This leaves just P and its inverse, affordable exactly on a hit.

**All roots.** For a root at reserve J, squarefreeness and (1) mean every word digit `2ν_l(r)−ν_l(J)` determines both valuations uniquely. Conversely J specifies *which* digits are odd and their signed values, in particular e. Fix J.

* At `e=0`, in each index parity some d is odd. For each even **digit** `d_i` choose an odd digit `d_j` of opposite **index parity**. Its pair tag has `f_S=−d_i−d_j` odd, hence known from J; so `d_i` is determined too. This gives at most one word.
* At `e=−1`, the deficits `2−d_i` sum to two. Two deficits of one fix the whole pattern by the known odd positions. Otherwise all g-digits are even, giving all 2 except one 0, so W is `r_i²/M` at that omitted index. Here `J=M`. At `e=1` take inverses.

Thus the only families with more than one root are exactly the displayed n roots at M and their inverses at `1/M`. A singleton family has no minus product; its plus payment would require `B(r²/J)|Z`, which in the squarefree budget under (1) forces `r=1`. In the two larger families a plus payment would have nonzero M-digit, impossible. Finally in a paying product of ratios the exponents sum to zero and the only possible result is P or its inverse. Looking at the g-digits forces those exponents to be `±(σ_1,…,σ_n)` up to one global sign. This proves noncompression on the full budgets, not only on the planted alphabet.

On S an opposite ratio not using p is impossible since two positive terms of product at most `(R+1)/4` have sum below R. With p oriented upstairs, write `p≡4F_*c₀=d/e′ mod R` for **fixed positive** integers d and e′. We would need `d a+e′ b=kR` with `4hab=R+1`, all positive integers. Here k is bounded. If b is the smaller term it is `O(√R)` and `(4khb−d)a=k+e′ b` forces a to be `O_n(√R)` as well, impossible; likewise in the reverse order.

**Integral version, actual lifts.** With `(h,v)=(1,R)` on X or `(R,1)` on Y put `d=4N/M`, `y=r_i`, `G=(M+y²)/(4R)`. This is integral by oddness of y and `M≡3 (4)`. Then

    x=Gdv,     k=4x−p=(v+d y²)/h,     u=d y.

Here `0<k<p` since `d(M−y²)>2v`, all `M,G,y,R=p^{o(1)}`, `k≥p^{1−o(1)}`, `gcd(y,Gv)=1`, `gcd(d,v)=1` and every prime of y occurs just once in d. Thus the elementary joint lock in [TOLL §4](../z135/TOLL.md) after (7) applies exactly: this Type II lift has debt y, credit Gd and unrestricted level-minimum debt. No profile or GRH input of TOLL is needed. The distinct y give distinct levels and all divide d. This proves the claimed whole transfers **before** the net payment. ∎
