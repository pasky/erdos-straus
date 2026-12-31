# WEAVE — when a minus payment needs every root

## §0

Result: At a prescribed prime an integral VEER minus path paying **and covering its last debt** gives two individually funded roots (possibly a repeat, with a possibly rational new reserve). Without that last condition, even at `ω(R)=3` the shortest paying path can require arbitrarily many roots on **both X and Y**, against all rational reserves, individually funded roots, both global signs and repetitions. At a common R the two outcomes can also be opposite despite matching root residues and all three-root incidence counts on the displayed paths. The preliminary lifts can all be unrestricted minima. For rational roots the separation holds even at **prime R** while protecting a terminal divisor.

Pointwise: §6 gives ES(p) when the mixed signs generate global minus and the scaled lattice basis has nonzero maximal minors all `±η` with `η c_l≤d_l`; allowing even one minor of absolute value 2 in the unit case can fail. At the selected BANK label of §7 every X payment must split the unplanted cofactor, and every (4)-lattice there has codimension at least `|V|+1` in the full prime coordinates.

Label: §§1–2 and the §6 theorem and fourth-moment identity PROVED elementary. §§3–5 and the §6 example PROVED relative to CRT, Bertrand, Linnik, Dirichlet, Siegel–Walfisz and, for the minima, the elementary [TOLL](../z135/TOLL.md) §4 joint lock (imported, not re-audited here). §7 PROVED relative to [BANK](../z127/BANK.md) §§1–6 including its §0 inputs (Burgess, Mertens, PNT, Brun–Titchmarsh, primitive large sieve, reciprocity, Gallagher (G0),(G1) including Landau–Page); BANK's own reviews were ACCEPT-WITH-FIXES, later edits not independently re-audited. No effectivity or priority claim.

Scope: Individual funding means a reserve separate from each root, not separate copies of the roots. One label, one face and one common reserve per path. The separating primes are constructed **last**. At a given prime §6 pays under a maximal-minor condition; §7 gives a simultaneous price restriction on a fully generating window and multiples of a component. Neither supplies a payment at an arbitrary prime.

Review: Internal hostile cross-lab Opus, all ACCEPT-WITH-FIXES. [A](../../data/z136/xreview/REVIEW_WEAVE_OPUS.md) `38bc5e398` on `069f34234`: §§0–5 base by hand including deletion and TOLL interface; n=8 word census (three partitions), n=8,12,16 rational order and n=8 residue checks. [B](../../data/z136/xreview/REVIEW_WEAVE_OPUSB.md) `2fc0226dc` on `949f7d96b`: additions since A, §§5.1–7 by hand with BANK selection spot-check; n=10 words and families, n=8 payments, n=4 minors/cosets and 856 lattice tests. [C](../../data/z136/xreview/REVIEW_WEAVE_OPUSC.md) `e53a135b3` on `949f7d96b`: §§1–2, §3.1 algebra, §5 classification, §5.1 threshold/payments, §§6–7 against BANK, §4 size checks; n=8 tables and families, n=10 payments, n=4 minors/cosets and planted residues, 4000 lattice tests. No full prime construction replay, reproof of imported TOLL or BANK inputs, priority check or independent review of these fixes and the new [small replay](../../scripts/z136_weave.py).

Triage: METHOD-CX / BARRIER-SCOPED.

STATUS delta: none.

F1: With an odd unit square in place of p and its letter kept intact, all budget primes (or that letter) have positive Jacobi sign at R, while (1) forces `(M/R)=−1` for the reserve, impossible as in [VEER](../z134/VEER.md) §§4,6. No claim against scaling. F2: the shifts divide by four; in the simultaneous construction even the budgets are odd. No conclusion at 8/131 or 8/241. F3–4: prime p, no transfer at 4545, no insistence on ★, López or a single field at 409, 2521 or 3361. No distance from squares used in the pointwise results.

## 1. Exit and prices

Fix a prime `p≡1 (8)` and a positive `R≡3 (4)`. Write `B(a/b)=ab` for positive ratios in lowest terms. Use **one** row:

|face|N|budget Z|range|
|---|---|---|---|
|X|`(p+R)/4`|`pN`|`R<p`|
|Y|`(pR+1)/4`|N|all R|
|S (comparison)|`(R+1)/4`|`pN`|`R<p`|

A payment is a positive `w≡−1 mod R`, `B(w)|Z`. This gives ES(p) by VEER §6. On S the p-letter is necessary since `N+1<R`; orient as `w=U/(pV)`, set `A=N/(UV)`, `t=(U+pV)/R`, and take `AUt,pAUV,pAVt`. On X and Y with `w=V/U>1`, `UV|N`, `A=N/(UV)`, `t=(U+V)/R`, use

    X: AUV, pAUt, pAVt;         Y: AUt, pAUV, AVt.

This orientation gives credit `AU=N/V`; on X one can also exchange U and V for credit `N/U`. Neither orientation on X covers the last debt in §3's integral hit. A prescribed credit **divisor** b in the displayed orientation means `b|N/V`; `b B(w)|N` would impose more. On X if a p is used orient as `pU/V`, `A=N/(UV)`, `t=(pU+V)/R`, giving `AUV,pAUt,AVt`.

Here is the actual input sought. For some positive rational reserve M take positive rational roots

    r_i² ≡ −M mod R,          B(M) B(r_i) | Z     for each i.       (1)

Take a nonempty selection of successive edges in decreasing order of the roots. Their product P (multiply `r_i/r_{i+1}` on selected edges) is a product with exponents `0,±1` of sum zero. Its sign at each prime power of R is the product of those of the selected edges, since each ratio squares to 1. We seek **global minus** together with `B(P)|Z`; a sufficient test below uses local signs and prime **incidences**. No price on the running product of the path is assumed. The two-root tests compared (r,s with the **same** reserve M) are

    r ≡ −s: w=r/s,          r ≡ s: w=rs/M,          B(w)|Z,          (2)

with (1), including repetitions and allowing even one root 1. Two copies of 1 merely say M already pays and are not counted. Nor should one drop the separation between reserve and root in (1): an already paid `w=r/s` split into complementary subproducts would then trivially allow `M=rs`.

## 2. Why preserving the terminal debt matters

**Compression.** On X or Y using N alone let `M|N`, `D=N/M`, `r_i|D` be positive integers satisfying the root congruence, `r=r_n>1`. If `P=V/U>1` in lowest terms pays with

    UV | N,                 r V | N,                               (3)

then there is a positive rational reserve `M′` with `B(M′)|N` and two roots different from 1 satisfying (1) on N whose (2) value pays. The input includes paths with the stronger last-debt condition `e r V | N` of VEER §2, without assuming its running budget. When `r V|D` and `UV|D`, `r,rP` already do it with reserve M. In particular under (3) for squarefree N, `UV|D` and `(r,V)=1` are automatic since the primes of P occur in D, so `rV|D` as well.

**Proof.** If `UV∤D`, some prime q of P occurs to absolute exponent at least two: every prime of P must occur in D. Orient `w=P` or `1/P` to put that power upstairs. Then the repeat q with reserve `M′=q²/w` pays that same w, since `q² B(M′)=UV`. This is just re-expressing an existing payment, possible whenever its cost has a squared prime. The structural compression is for `UV|D`; set

    h = r V / gcd(r V,D),        r′=r/h,        s′=r′P,       M′=M/h².

By (3) and `V|D`, `h|gcd(M,r)`, so `B(M′)|M`. Both `B(r′),B(s′)` divide D: `r′V|D` and `U|D`. The squares are `−M′` and the ratio is P. If `h<r` this proves the claim with the same payment. If `h=r`, we have `r|M` and `r|D`. The original r repeated with the original reserve changes the output to `r²/M` (not necessarily P), still protecting r but not asserting the extra e: `r B(r²/M)|N`, by `y+|2y−m|≤m+d` for `y=ν_q(r)≤min(m,d)` and `(m,d)=(ν_q(M),ν_q(D))` at every q. If one root 1 is allowed, the transformed pair still pays P itself. ∎

Thus the interest of unrestricted re-entry for **integral** roots is in getting a solution without preserving that debt. This is not a statement that one can find the pair from p alone. For rational roots even `B(r_n) V|N` does not force such compression, as follows.

## 3. Simultaneous separation theorem

Fix `n≥8` divisible by four. Prescribe hit or miss independently on X and Y. In either version below, for unbounded squarefree R with **`ω(R)=3`** (`R≡3 (8)`, `R≡1` at the odd primes of L from §3.1, all three prime factors `>L`) there exist primes `p≡1 (840)`, `R≍(log p)^1000`, with the following simultaneous properties on the **full** X and Y rows, separately at that same R:

* Z is squarefree. There is a prime `M|N`, `M≢−1 mod R`, and a decreasing path of n roots in (1), all `>1`, `r_1²<M`. On both rows every other edge starting with the first gives global minus. The two paths even have the same residues and the same **three-root incidence tables**: on the primes occurring in at least one path root on that row, the joint counts of each signed valuation pattern at any ≤3 specified indices agree. Some prime with just one slot in N occurs in `n/4` separate runs in the path (unbounded excess entries, not a claim about the numerical size of the running product divided by D).
* On a hit row the alternating product P pays on N and is the **only** payment on Z up to inversion. All n distinct roots are needed in any paying minus product of root ratios from (1), even allowing repetitions, arbitrary exponents on the ratios and any rational reserve. On a miss row there is **no** payment on Z.
* No (2) works, except possibly two copies of 1. Nor does any multiway **plus** recombination `r² P_+/J` with `P_+≡1` formed from ratios in the same family (1) at reserve J, except possibly the all-unit case. On the third face S, budget `p(R+1)/4`, there is no payment at all at this R.
* **Integral version.** All n roots are odd integers and are debts at n distinct direct levels, each an unrestricted level minimum. Each of these preliminary lifts credits every debt in the path. On a hit the final payment does **not** credit the last debt: `g_1|U`, `g_2|V` and `g_1g_2|r_n`, so neither `N/V` nor the other X orientation `N/U` covers `r_n`.
* **Rational version** (different inputs). The n roots are genuine fractions. On a hit the payment protects `B(r_n)` in the sense `B(r_n) V|N`, `P=V/U>1`. This is a divisorial condition, **not** a path of CHARGE lifts.

For integral roots three prime components are minimal for hit-row noncompression; the rational version also works at prime R with `n≡2 (4)`, `n≥10` and `(n−2)/4` runs (§5.1).

The proof uses the cofactor deletion idea of [HELIX](../z135/HELIX.md) §§3–4. Here we must delete on both rows including the p-letter on X, prescribe a unique net dependence and still rule out **overlapping** rational pairs.

### 3.1 The planted factors

Write `σ_i=(−1)^{i+1}`, `1≤i≤n`. Call a set balanced if `Σ_{i∈S}σ_i=0`. Take the following **indexed** tags, keeping duplicates separate:

* Every balanced pair, every balanced four-set, and `S₀={i : i≡1,2 mod 4}`.
* Eight switches `S={5,6}∪A`, with A the subsets of `{1,2,3,4}` of **odd** size for a hit and **even** size for a miss.

Give each tag a different fixed prime `l_S>7`, matching the eight switches in any order across rows, and take one further fixed prime `c₀>7` distinct from those. Put `u_S=l_S` except on the switches, where `u_S=l_S^{60/|S|}` so `u_S^{|S|}` is identical on the two rows. Let L be 840 times the product of all these fixed primes. Use `R≡3 (8)` and `R≡1` at every odd prime of L, with three distinct prime factors larger than L (choose two primes `1 mod L` and vary the last in the required class by Dirichlet). Partition the odd indices into two classes of odd size each and do the same for the even indices, using the same partition on the two rows. Use four sign vectors `ε_i` constant on these four classes, one each of `−++`, `+−+`, `++−`, `+++` at the primes of R. Thus `∏ε_i=−1` globally.

The following choices are made twice, once per row with **disjoint** primes. Put `δ_i=τ_S=1` in the integral version. In the rational version take `δ_i=−1` for even `i<n` and `+1` otherwise, `τ_{ {i,i+1} }=σ_i` for the balanced pairs with `1≤i≤n−2`, and all other `τ_S=1`. Choose primes `g_i,q_S,M` all above R with

    z_S:=q_S^{τ_S} ≡ u_S,       v_i:=g_i^{δ_i} ≡ 3 ε_i ∏_{S∋i} u_S       (mod R),
    T=3^{n−1} ∏_S u_S^{|S|},          M ≡ −T² mod R,     M ≡ 3 mod 4.

Write

    F=M ∏_i g_i ∏_S q_S,          r_i=∏_{j≠i} v_j ∏_{S∋i} z_S.

Then `r_i≡−T ε_i` and `F mod R` is a **fixed positive rational** `F_*` supported on `3,u_S`: the minus in M cancels `∏ ε_i`. We may require `r_1>…>r_n>1`, `g_n>(∏_{i<n} g_i)(∏_{switches S} q_S)`, `M>r_1²`, with all the primes `R^{O_n(1)}`. For the integral case choose the tags first and then take each g sufficiently larger than all previous choices. For the rational case first take `g_1,…,g_{n−1}` with each exceeding the product of all previous ones, so `r_n>1`. Choose the tags other than the pairs `{i,i+1}`, `i≤n−2`. Among these remaining pairs take those with even i in **increasing** i, each sufficiently large, and those with odd i in **decreasing** i, each sufficiently large. Indeed in `r_i/r_{i+1}` for `i≤n−2` the only still adjustable pair tags have indices `i−1,i+1` when present. For odd i the tag of index `i+1` prevails upstairs, for even i that of index `i−1`. Now choose `g_n` large enough for `r_{n−1}>r_n` and the product condition; no earlier comparison changes. Each root has a denominator, even after omitting one g with negative digit. Lastly choose M. All lower bounds can be imposed by the reduced digit 1 at an auxiliary prime just larger than the bound, by Bertrand, CRT and Linnik; there are only boundedly many polynomial requirements at fixed n.

At any p placing F on the respective shift, (1) holds, and `M≢−1` for large R since `T>1` is fixed. The selected product is

    P=∏ r_i^{σ_i}=∏ v_i^{−σ_i} ∏ z_S^{Σ_{i∈S}σ_i} ≡ −1.

Only the switches have possibly nonzero exponents among tags. Their exponents are `±1` on a hit, but include 2 on a miss. In the integral case V contains every even-index g; in the rational case it uses only `g_n` among the g's. On a rational hit the strengthened product condition ensures `P>1` even accounting for all switches downstairs. As no switch touches n, this gives the asserted credit distinction once Z is squarefree. The factor `q_{S₀}` has precisely the claimed runs. And the switches have identical joint counts at any three indices: at least one of the four variable membership bits is unspecified, so exactly half the assignments at the free bits have each parity. All other signed incidence columns agree by construction.

## 4. Fitting the full words at both shifts

Let `X₀=exp(R^.001)`. Seek primes `X₀<p≤2X₀` satisfying

    p≡1 (L),     p≡−R (F_X),     pR≡−1 (F_Y),     p≡4F_X c₀ (R),

with subscripts on the two planted F's. This is a reduced class modulo `K=L F_X F_Y R`, a bounded power of `log X₀` at fixed n. By Siegel–Walfisz there are `≫X₀/(K log X₀)` such primes. Write `N_X=F_X C_X, N_Y=F_Y C_Y`; in particular

    C_X ≡ c₀,      C_Y ≡ (4F_Y)^{-1}        (mod R).

For each row C runs over part of an arithmetic progression in `[Y₁,3Y₁]` of step H, with

    X: Y₁=X₀/(4F_X),       H=K/(4F_X);
    Y: Y₁=X₀ R/(4F_Y),     H=K R/(4F_Y).

Thus `Y₁/H=X₀/K` in both cases. The progression is primitive. At primes of L this uses `p≡1`, `R≡1` at the odd primes and `R≡3 (8)` at 2; at the other F use that its primes exceed R and cannot divide `R²−1` (R is odd); at primes of R use the displayed classes.

Discard sharing of C with its own F, at cost `O_n(X₀/(KR)+1)` per row even counting all integers. For primes `7<l≤(log X₀)^3` outside K, the additional condition `l²|C` fixes one reduced class modulo `l²` for p. On either row these cost a fraction at most `∑_{l>7}1/φ(l²)+o(1)<1/7` by Siegel–Walfisz (take sufficient log saving). Larger squares outside K cost

    ≪ X₀/(K(log X₀)^3) + √Y₁

per row by counting terms of the progression. Thus both Z's are squarefree for a positive fraction of the original count. On X the extra p is a separate prime since `N_X<p`.

**Cofactor deletion.** On either Z consider every positive word `W≡−1 (R)` with digits in `−2,…,2` on each prime, including p on X. This covers payments and all `r²/J` from (1), even for rational r,J. Discard inputs admitting any such W with nonconstant digits on C. To bound this discard, group the primes of C by digit j into five products `C_j` with product C. Let h be the digit of a largest group, which has size `≥Y₁^{1/5}>H`. Substitute

    ∏ C_j^j = C^h ∏_{j≠h} C_j^{j−h}.

All factors outside the four smaller groups now have known residues modulo R given by a fixed positive rational times a sign vector: use the displayed congruences for C, the p-letter and the planted factors. There are only boundedly many possibilities at fixed n. At least one of the four smaller groups is `≥R^.01`. Otherwise squaring to remove signs and clearing gives a congruence with each side `O_n(R^.32)<R`, hence an equality of positive integers. But the nonempty smaller groups have primes prime to L and to one another, each occurring on just one side.

Fix which smaller group is that large, and the values of the other three. Modulo R the specified group is then in at most `4^{ω(R)}` classes by a power equation of degree at most four. The reciprocal mass of its choices through `3Y₁` is `≪4^{ω(R)}(R^{−.01}+log(3Y₁)/R)` by progression spacing. The three other groups each cost `O(log(3Y₁))` harmonically, and given product v of all four, the largest group is in **one class modulo H** at cost `O(Y₁/(Hv))` since C is a unit at H and the group exceeds H. Thus for each row, counting even all integers C, the discarded number is

    ≪_n (X₀/K) log³(3Y₁) (R^{−.01}+log(3Y₁)/R) = o(X₀/(K log X₀)).

There remain primes meeting all requirements. The use of H rather than just R permits the simultaneous deletion; no independence of the factorisations is assumed.

## 5. All remaining roots, payments and preliminary minima

For a remaining word constant on C, square out the signs again. The fixed positive rational must now equal 1 exactly, for R sufficiently large at fixed n. In Y the exponent at 2 forces the digit on C to be zero. In X it first forces zero on p and then the exponent at `c₀` forces zero on C. Thus write

    W=M^e ∏ v_i^{d_i} ∏ z_S^{f_S},                |e|, |d_i|, |f_S| ≤ 2.

The `3,l_S` exponents and the original **unsquared** signs give exactly

    Σ d_i + 2(n−1)e = 0,          f_S + Σ_{i∈S} d_i + 2|S|e = 0,
    e + Σ_{i∈Γ} d_i odd for each of the four index classes Γ.

Indeed the last rule follows at the three classes carrying minus signs, and then at the fourth by the first equation. Here `|e|=2` is impossible by size.

**Payments.** All digits must have absolute value at most one, so `e=0`. There are nonzero d's in each class, hence at least two of each sign since they sum to zero. No +1 occurs in both parities of index, since their balanced pair would give `f_S=−2`. Similarly for −1. Both parities are used, so up to inversion the nonzero digits are `σ_i`. There are equally many zero positions in each parity. If two or more, two positive positions padded by two opposite-parity zero positions give an impossible four-set tag. If exactly one in each parity, its class would have an even number of nonzeros (each class has odd size). Thus all digits are `σ_i` up to global reversal, and all tags are determined. This leaves just P and its inverse, affordable exactly on a hit.

**All roots.** For a root at reserve J, squarefreeness and (1) mean every word digit `2ν_l(r)−ν_l(J)` determines both valuations uniquely. Conversely J specifies *which* digits are odd and their signed values, in particular e (the only allowed even value of e is zero). Fix J.

* At `e=0`, in each index parity some d is odd. For each even **digit** `d_i` choose an odd digit `d_j` of opposite **index parity**. Its pair tag has `f_S=−d_i−d_j` odd, hence known from J; so `d_i` is determined too. This gives at most one word.
* At `e=−1`, the deficits `2−d_i` sum to two. Two deficits of one fix the whole pattern by the known odd positions. Otherwise all g-digits are even, giving all 2 except one 0, so W is `r_i²/M` at that omitted index. Here `J=M`. At `e=1` take inverses.

Thus the only families with more than one root are exactly the displayed n roots at M and their inverses at `1/M`. A singleton family has no minus product; its plus payment would require `B(r²/J)|Z`, which in the squarefree budget under (1) forces `r=1`. In the two larger families a plus payment would have nonzero M-digit, impossible. Finally in a paying product of ratios the exponents sum to zero and the only possible result is P or its inverse. Looking at the g-digits forces those exponents to be `±(σ_1,…,σ_n)` up to one global sign. This proves noncompression on the full budgets, not only on the planted alphabet.

On S an opposite ratio not using p is impossible since two positive terms of product at most `(R+1)/4` have sum below R. With p oriented upstairs, write `p≡4F_*c₀=d/e′ mod R` for **fixed positive** integers d and e′. We would need `d a+e′ b=kR` with `4hab=R+1`, all positive integers. Here k is bounded since `a,b≤(R+1)/4`. If b is the smaller term it is `O(√R)` and `(4khb−d)a=k+e′ b`. A nonpositive coefficient on the left is impossible; otherwise it is at least 1, so `a=O_n(√R)` as well. This contradicts `R≤kR=da+e′b=O_n(√R)`; likewise in the reverse order.

**Integral version, actual lifts.** With `(h,v)=(1,R)` on X or `(R,1)` on Y put `d=4N/M`, `y=r_i`, `G=(M+y²)/(4R)`. This is integral by oddness of y and `M≡3 (4)`. Then

    x=Gdv,     k=4x−p=(v+d y²)/h,     u=d y.

Here `0<k<p` since `d(M−y²)>2v`, all `M,G,y,R=p^{o(1)}`, `k≥p^{1−o(1)}`, `gcd(y,Gv)=1`, `gcd(d,v)=1` and every prime of y occurs just once in d. Thus the elementary joint lock in [TOLL §4](../z135/TOLL.md) after (7) applies exactly: this Type II lift has debt y, credit Gd and unrestricted level-minimum debt. No profile or GRH input of TOLL is needed. The distinct y give distinct levels and all divide d. This proves the claimed whole transfers **before** the net payment. ∎

### 5.1 Why a prime label can already separate rational paths

For **integral** roots at a single reserve on any Z with `ω(R)≤2`, every globally negative product of ratios contains a paying opposite pair (2). Indeed the group of local signs modulo global sign has order at most two. Normalize the roots by a common root. In any negative product of ratios, the indices occurring to odd multiplicity have even total size and meet each class modulo global sign evenly. Without two globally opposite roots, their signs would therefore multiply to +1. For **integral** roots each opposite pair automatically pays: the cost of the reduced ratio divides the lcm of the two, which fits. This explains the component threshold.

For **rational** roots keep the rational construction with the following changes. Take `n≡2 (4)`, `n≥10`, and R itself prime `3 mod 8`, `1` at the odd primes of L. Use `ε_i=σ_i`, so `∏ε_i=−1` since `n/2` is odd. Take `S₀` only through index `n−2` to keep the run marker off n as in §3, giving `(n−2)/4` runs; the truncation is not needed for balance or credit. Keep the other tags and add these signed tags:

* For each ordered choice of distinct odd indices i,k and distinct even indices j,l, give the four positions weights `(+1,−1,−1,+1)` respectively, zero elsewhere. Reverse all weights if necessary to make the weight at n nonnegative.

Write `α_{S,i}` for the weights (ordinary membership for the old tags). In the recipes for `v_i,r_i` use the corresponding powers of `u_S,z_S` instead of ordinary membership. In T use the exponent `Σ_i α_{S,i}` instead of size. Give each new tag its own fixed prime as before, `τ_S=1`. Each new tag has total weight zero and alternating weight zero. Thus both the root residues `−T ε_i` and the formula for P hold with no contribution of the new tags to T or P. The order proof works by choosing these extra tags before the adjustable consecutive pairs; none decreases `r_n`. Keep the same strengthened lower bound on `g_n` including the switch product, so `P>1` on a hit. The credit, matching tables and deletion are unchanged.

In §5 the second equation becomes `f_S + Σ_i α_{S,i}(d_i+2e)=0`, and the only sign rule is `e+Σ_{i even} d_i` odd. At `e=0` this still gives an odd d somewhere in **each** parity by `Σd_i=0`. Thus the uniqueness proof at fixed J with the ordinary balanced pair tags still applies, and the argument at `|e|=1` is unchanged. For payments the pair tags again make the nonzeros alternating by index parity, up to inversion. If any entries are zero, take a nonzero i and a zero k among odd positions and a nonzero j and a zero l among even positions. Their new tag forces `|f_S|=2`, impossible. Hence **all n** are required again. On a hit row every adjacent edge already has residue −1, yet no such edge individually pays. ∎

## 6. Attack at a prescribed prime: balance a lattice of mixed signs

Return to §1 with p **given**, no restriction on `ω(R)` or on multiplicities in Z. Here is a sufficient condition using no paid ratio as input. Take a collection of positive rational numbers `a_i` supported on Z whose classes are **mixed** involutions modulo R (square 1, but not globally `±1`). For example take ratios of roots from (1), with re-entry unrestricted. Neither the individual ratios nor products of them are assumed to fit Z. Require:

1. The local sign vectors generate global minus; this is binary linear algebra. It suffices to take any subcollection generating it.
2. For each prime l of Z choose a positive integer `c_l≤d_l=ν_l(Z)` dividing every `ν_l(a_i)`. Form the lattice in the prime coordinates spanned **over the integers** by the columns `(ν_l(a_i)/c_l)_l`. Use a basis matrix B of this lattice, not its saturation. For some integer `η≥1`,

       every nonzero maximal minor of B is ±η,        η c_l ≤ d_l     (4)

   on every active coordinate (omit zero rows).

**Then ES(p) holds.** Every sign in the generated group has a representative in the actual budget. This criterion applies also on N alone. It does not claim that a representative is a selected subproduct of a decreasing path; powers and inverses of ratios are allowed in the deduction. The n=4 case below shows it can work when no two-root method (2) works on the row.

**Proof.** We use the standard conformal decomposition for a totally unimodular matrix, proved here, then group at index η. Write `Λ=B ℤ^m`, m the column rank. Project onto any set of m independent rows I. Put `Q=B B_I^{-1}`; its I-rows are the identity and its nonzero maximal minors are ±1. Thus Q is totally unimodular (each nonzero smaller minor extends by identity rows). The lattice `Λ′=Q ℤ^m` is integral by Cramer, contains Λ, and `Λ′/Λ` has order η by projection to I.

Any nonzero `x∈Λ′` is a sum, without sign cancellations in any coordinate, of vectors of `Λ′` with entries `0,±1`. Indeed intersect the real span with coordinate intervals from 0 to `sign(x_l)`. It contains a nonzero point by scaling x. In the Q-coordinates it is a bounded polytope whose vertices are integral by the maximal minor condition. Take a nonzero vertex and subtract it from x, inducting on the sum of absolute values. For `x∈Λ`, group the resulting summands into zero sums modulo Λ of length at most η: as long as at least η remain, use two equal partial sums among the first `η+1` including the empty sum; the final remainder itself sums to zero there. This is a decomposition in Λ without sign cancellations, now with coordinates bounded by η.

Choose x in Λ realizing the desired sign under `x↦∏ l^{c_l x_l} mod R` with minimum sum of absolute values. For any grouped summand y above, `x−2y` has the same sign since Λ maps into involutions. No absolute coordinate increases, and one strictly decreases if two summands meet there. Hence the summands are disjoint in support, so `|x_l|≤η` and (4) pays. In fact the same minimum argument works in every coset of `2Λ` in Λ. ∎

**Sharp at one versus two.** For unbounded R apply the construction of §§3–5 in the integral version at `n=4`, four singleton sign classes, with the following replacement of the entire tag list (no switches or `S₀` required):

    X: {1,2}, {1,3}, {1,3};     Y: {1,2}, {1,3}, {1,4}.

Again give the three tags distinct `u_S=l_S` on each row, matching across rows. The order and prime choices, the simultaneous cofactor deletion and the word equations are unchanged. At `e=0` all four d's must now be odd and hence ±1, two of each. On X the only affordable split up to inversion is `(+ − − +)` (a product of ratios, not alternating along the displayed order); on Y none is affordable. For a fixed J at `e=0` all d's are fixed by J, and at `|e|=1` use exactly §5. Thus no nontrivial (2) pays on either row.

On each take the three mixed ratios `r_i/r_4`, `i=1,2,3`. Their product has global minus. With `c_l=1` their columns already form a basis, since the first three g-rows give `−I`. The fourth g-row is `(1,1,1)` and the tag rows are `(1,1,0)`, `(1,0,1)` and either a duplicate of the latter or `(0,−1,−1)`. Direct expansion gives nonzero maximal minors of absolute value 1 on X, and 1 and 2 on Y (the three tag rows). Thus saturation alone (gcd of maximal minors 1) does not suffice: even **one** exceptional maximal minor of absolute value 2 can spoil the unit case. The positive test here does not need the word classification; that is used to separate it from pairs.

**What about three-root information?** On squarefree Z, if a proposed minus combination has exponents `b_i` on the roots, put `f_l=Σ b_i ν_l(r_i)`. Then

    Σ_l (f_l⁴ − f_l²) = 0

is necessary and sufficient for affordability, since all summands are nonnegative integers. Expanding, the joint incidence tables through four roots determine this check. Thus the loss between three and four in §3 is exact for knowing the outcome of that given combination from the root residues and those tables (no individual prime identities provided). This identity is not a way of forcing the combination.

**Small replay (EVIDENCE).** `ulimit -v 850000; timeout 60 uv run --offline --no-project python -B scripts/z136_weave.py` checks the n=4 minors and cosets, the n=8 planted payment and root-family classification for one class partition and all incidence triples/quadruples, and the n=10 prime-label planted payments. It checks the finite exponent equations, not cofactor deletion or actual prime realizations.

## 7. Trying the full-generation input at the given prime

Notation resets: L and D are now log scales, T a prime dyad (not BANK's small-prime cutoff), k the BANK label, e Euler's number. The §6 minor remains η.

At **every sufficiently large prescribed prime** `p≡1 (8)` we can keep full generation and still force any payment to split the unplanted cofactor. Fix `0<ε<.01`, put `L=log p`, `D=√(L log L)`. There is a label `k≤p^{1/(4√e)+ε}` (`e` Euler's number) as in [BANK](../z127/BANK.md) §§1–6, a product of two or three distinct primes, `k≡3 (4)`. Its X integer N has prime factors generating all units modulo k; even the squares of the planted set V generate the square subgroup there. Here `|V|` is `2⌈L/D⌉` or `4⌈L/D⌉` and each v in V lies in `[L^100,2L^100]`. We can require that each `v∥N`, and that **one prime component t of k** in `(T,2T]`, `log T ≍ D`, has all of the following properties. In particular `F=∏_{v∈V}v≤T^{1/12}`.

**Restrictions at every multiple.** Use **any** label `R≡3 (4)` divisible by t, with X,Y as in §1 (so `R<p` on X), or S with `R<p`. Write `Z=p^ι N` and `4N≡p^δ (R)`, with `(ι,δ)=(1,1),(0,0),(1,0)` on X,Y,S respectively; here `N=(R+1)/4` on S. In particular `p∤N`.

* For `b=1,2`, take **any** `w≡−1 (R)`, `B(w)|Z^b`. Distribute its prime exponents among the individual occurrences of primes in N with digits `−b,…,b`, keeping the possible p-letter separate. For **each digit** j the product of occurrences **not** assigned j is greater than `T^{1/(3b)}`. Thus on X at R=k, even arbitrary digits on all the primes of F and on p, with a single digit on the unsplit cofactor `N/F`, cannot pay even with doubled exponents. This excludes even one root in (1) if both it and its reserve use only those blocks, by using `w=r²/M`.
* For any `W|N`, `W≤T^{1/12}`, `gcd(W,C)=1` where `C=N/W`, compare two doubled words (`b=2`). If their valuation vectors on primes of C differ by an integer multiple j of the valuation vector of C, then their quotient is **exactly** `(4N/p^δ)^j`. For odd W it must be 1. In particular at `k,W=F` every family (1) at fixed reserve injects into the valuations on the unplanted part modulo this whole-cofactor direction.
* On X at k, **every** sign lattice passing (4) projects injectively onto the prime coordinates off `pF`. Its codimension among all Z coordinates must therefore be at least `|V|+1`. The same is true within any coordinate inventory including `pF`. This eliminates applying (4) to the full lattice of sign relations, even with adaptive scaling. It is not a failure of payment.

**Choice of t.** In BANK §§4–5 choose both auxiliary dyad constants above 10000 and sufficiently large as there. Take t to be the **last** auxiliary prime: h of §4 or the last `t_i` of §5; T denotes X or X′ there, not the small-prime cutoff. After fixing the other components the proof leaves `≫T/(φ(m)log T)` choices in one class modulo `m<T^.1`: use BANK §3 (2), nondeficiency and the §3 exclusions of common order factors with the earlier components (their B costs sufficiently small). The factors of V are outside the small cutoff and exclude the least nonresidue; each occurs exactly once in m. In §4 take V to be the first bank as in that proof. Since `k=t k′` with `gcd(k′,v)=1`, `v²|p+k` would require one extra digit of t at v. Removing those choices costs `O(∑_{v∈V}(T/(mv)+1))`, negligible since `|V| log T ≪ L` and `v≥L^100`. The protected product bound uses `log F≤(400+o(1))D`.

Also discard every t dividing `a p^u ± b′` for positive integers `a,b′` with `ab′≤T^{3/4}` and `1≤u≤8`. The dividends are nonzero since `T=p^{o(1)}`. At most `O(T^{3/4} log T · L)` primes are discarded, by counting pairs and then prime divisors, still negligible. For the surviving t the implication is

    (p^u a/b′)² ≡ 1 mod t,    |u|≤8,   ab′≤T^{3/4}
        ⇒   u=0,    a=b′.                                           (5)

Indeed invert for negative u; at zero use `a+b′<t` and primality of t. No averaging over p or change to the square-group argument of BANK §6 is used.

**Proof of the restrictions.** In the first bullet call the exceptional product W and put `C=N/W`, with no coprimality needed. Write `w=p^i C^j a/b′`, `|i|,|j|≤b`, `ab′≤W^b`. Substitute `C≡p^δ/(4W)` modulo t. If `W≤T^{1/(3b)}`, the residual fraction has cost at most `4^b W^{2b}<T^{3/4}`. Thus (5) forces residue +1, a contradiction. In the second bullet do this on the quotient with `b=4`; the hypotheses give exactly this representation (C exceeds 1). The substituted ratio must be 1 **in the rationals**, hence the displayed quotient. For odd W the terms a and b′ are odd, so `a/b′=(4W)^j` forces `j=0`. With the same J in (1), equality of `r²/J` identifies r; valuation differences of roots proportional to the cofactor remain so after doubling.

Finally, a nonzero lattice vector killed by the projection in the third bullet decomposes as in §6 into nonzero valuation vectors **in the lattice**, bounded by η and still supported on `pF` (no sign cancellations). Restoring the scales `c_l`, each gives a nonidentity positive rational `p^i a/b′` with `|i|≤1`, `ab′≤F` since the planted slots are single. Its square is 1 modulo k, impossible by (5). ∎

**Gap.** The pointwise exit asks for neither a paid input nor full divisor coverage. But I cannot force a lower-rank mixed collection with good minors, or actual balance, on the unplanted factors here or at some other label. At one supplied trajectory even the entire sign data and three-root incidence tables need not settle that balance.
