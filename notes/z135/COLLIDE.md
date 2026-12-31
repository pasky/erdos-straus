# COLLIDE — signed circuits and the price of insisting on two different roots

## §0

Result: Above `(1+2/log₂ 3) log₂ φ(R)` nontrivial prime occurrences a payment on one shift forces a two-root payment outside the global signs (distinct roots on squarefree selections, logarithmic order necessary); quotient tests plus packet sizes can force this without assuming a payment, yet every nontrivial square can be just one occurrence short at the same miss.

Label: PROVED elementary in §§1–3,5–6 (Dirichlet and CRT for planted subbudgets), §4 relative to Kneser's theorem. CERTIFIED: only the two full X cells of §§3–4 (exact Python replay below and independent Opus checks). Simultaneous full-shift constructions of §§5–6 CONDITIONAL on Dickson's conjecture, also using Dirichlet, CRT and standard divisor/totient bounds. Internal, no priority claim.

Scope: One VEER §6 budget at a prescribed prime. No assertion that a dense or well-distributed budget occurs at every prime, no proof of ES or of its prime tail.

Review: Internal hostile cross-lab [Opus](../../data/z135/xreview/REVIEW_COLLIDE_OPUS.md), `db62d9b58` on `99d664af3`, ACCEPT-WITH-FIXES. Whole note by hand including Dickson admissibility and §7 controls. Independent Python: §3 cell incl. all `7^5` allocations and both root orientations; §4 cell incl. Pocklington, signed support and exhibited pair. Additional spot tests only (§5 three levels, §6 nine d=2 levels, (3) 530 random hit multisets); no planted-prime replay, larger-d tests, prior-source audit beyond PC/FC definitions or priority check. Post-review edits and inline replay not separately reviewed; §3 distinguishes the two sign conventions in fix 1.

Triage: BARRIER-SCOPED (incidence near-misses; §§2–4 give pointwise criteria, not uniform supply).

STATUS delta: none.

**Exit and gap.** At the given prime take one shift, not a population averaged over primes. Seek two positive rationals `r,s` and a positive rational `M` with

    r ≡ s ≢ ±1,     M ≡ −r² (mod R),     B(r) B(s) B(M) | Z,       (1)

where `B(a/c)=ac` in lowest terms. This gives `rs/M ≡ −1` with cost dividing `Z`. In the squarefree selection below `r≠s` as rationals. At prime powers neither a root nor `M` already has residue `−1`. At other moduli (1) excludes global signs as roots but permits mixed involutions, for which M itself pays. A missing input is enough *actual* directions at one shift, e.g. the block sizes and quotient probes of §4. In the high-occurrence regime the extra demand (1) is not in itself a new obstacle. Barely missing it can be simultaneous in every nontrivial square class (§5).

## 1. Set-up

Fix a prime `p≡1 (8)`, an integer `R≡3 (4)`, `R>0`, and take one of the following budgets, with the displayed restrictions:

|X|Y|S|
|---|---|---|
|`p(p+R)/4`, `R<p`|`(pR+1)/4`|`p(R+1)/4`, `R<p`|

Use any divisor `Z` of the budget. A **hit** means `w≡−1 mod R`, `w>0` rational, `B(w)|Z`. This is a sufficient condition for ES(p) by [VEER §6](../z134/VEER.md), with `b=1` (or any coprime-to-p credit dividing the budget divided by Z). Take the first denominator `(p+R)/4`, `p(pR+1)/4`, `p(R+1)/4` in X,Y,S respectively; the remainder is `R/(full budget)` in all three cases. For `w=a/c`, `a+c=tR`, the other denominators are `t·(full budget)/a, t·(full budget)/c`.

Each prime occurrence in Z is a slot; a signed product uses each chosen slot once with exponent `1` or `−1`. Divisibility in (1) follows from using disjoint slot sets. The residue group is `G=(ℤ/R)^×`, `m=|G|`, and projection denotes passage to `G/{±1}`. Its order is `h=m/2`. Call a slot active if its residue is outside `{±1}`; write `n` for their number with multiplicity. For a conclusion with **distinct rational representatives**, work on a squarefree divisor of the budget, counting just its active slots and requiring the hit (or the hypotheses forcing one) there.

## 2. Turning a hit into a pair

**Theorem.** Suppose a hit exists, but (1) does not. Choose a signed hit `W` occupying as many slots as possible. Let `u` count the unused active slots. Partition W, with orientations as chosen, into inclusion-minimal nonempty blocks of product `±1` modulo R. Write `k_i` for the sizes of the blocks of size ≥2. Then

    2^u ≤ m,        ∏ᵢ (2^{k_i}−1) ≤ m.                             (2)

In particular (1) follows from a hit if

    n > (1 + 2/log₂ 3) log₂ m,                                    (3)

with logs to base 2. In (1), the three ratios may be formed just by grouping, omitting and inverting slots of W. No ordering by height is needed.

**Proof.** No unused slots can give a nonempty signed product of residue 1: adjoin it to W. Thus the usual `2^u` subset products are distinct **as residues in G**, proving the first inequality. This argument maximizes *slot support*, not the cost of the reduced rational after cancellations.

The partition exists by peeling off a minimal block; the residue of the remainder stays a sign. Singletons are precisely the inactive slots of W. Regard every slot of W as already oriented. Whenever two disjoint subproducts have the same residue `a≠±1`, take them as `r,s` and take `M` as the inverse product of all remaining slots of W. Indeed the remaining product is `−a^{−2}`. This chooses M **after** the collision.

Here is the crossing rule needed when an apparent collision is only at a global sign. If two subsets `B,X` of W have sign products `σ,τ` respectively, and their intersection has product `a≠±1`, the four cells of the partition by membership in B and X have products

    a,    σ/a,    τ/a,    −a/(στ).

If `σ=τ` the middle two coincide. Otherwise the first and last coincide. Either gives (1).

Choose a proper subset, possibly empty, of each nonsingleton block, and take their union. The products of these unions are distinct in G: otherwise cancel the common slots of two unions. If the two residual products agree outside the signs, we are done. If both are signs, a nonempty residual set X meets some block B in a nonempty proper subset of B. By minimality its product is outside the signs, so apply the crossing rule. This proves the second inequality. Since `2^k−1 ≥ 3^{k/2}` for `k≥2` (equality at 2; successive ratios exceed 2), and `n=u+Σ k_i`, (3) follows. ∎

Thus on a fixed squarefree selection satisfying (3), a hit and (1) with different representatives are equivalent. Here PC/FC below refer to [SUMPROD_EXPAND §4](../z84/SUMPROD_EXPAND.md): PC asks for more than h distinct ordinary divisor residues, FC for the signed products to fill G; PC implies FC by pigeonhole. With repeated prime slots the theorem does not impose `r≠s` in ℚ; the equal-representative shortcut from a repeated exponent in a hit alone would not prove the squarefree assertion.

## 3. The shortest hit

For a different, local bound let W now be a shortest signed hit, of length k. Assume (1) fails. Then

    2^k ≤ h + 2^{ω(R)−1},       in particular 2^k − 1 ≤ h at prime powers.    (4)

Indeed its oriented subset products can collide **in projection** only in complementary pairs projecting from square roots of 1. After cancelling common slots, a nontrivial projected collision cannot involve an empty side: a proper nonempty sign subproduct gives a shorter hit, directly or upon deletion. For two nonempty sides of the same residue use the §2 construction. Opposite residues would give a shorter hit by division unless the two sides together exhaust W. In that case the product of the sides is `−1`, so if the residues are `a,−a` then `a²=1`. There are only `2^{ω(R)−1}` such projections by CRT, including that of the empty/full pair. At prime powers all proper nonempty subset products must therefore avoid the projection of the signs and be mutually distinct in projection.

**An arithmetic exclusion at equality.** At prime-power R with `2^k=h+1`, every active slot, not just those of W, must generate the whole projected group. Indeed the subset products of W project once to each nonidentity class and twice to the identity. If the projection of a W-slot generates a proper subgroup, every coset has even total multiplicity by toggling that slot. This is impossible on a nonidentity coset since h is odd (`R≡3 (4)`). For an active slot outside W choose its orientation so that its true residue equals that of a proper nonempty subproduct of W: in projection match that subproduct and, if the sign is wrong, use the inverse slot and the complementary subproduct of W. Replacing the subproduct by the slot shows by minimality that it is a singleton.

Consequently **equality is impossible in the full X and Y budgets at primes `R>7`**. It would require `R=2^{k+1}−1`, hence `k≥3`. Both budgets contain 2 since `R≡7 (8)`. This active slot has order `≤k+1 < h`. For contrast, in a *subbudget* at any such Mersenne prime take k distinct odd primes above R in the classes `g^{2^i}`, `0≤i<k`, g primitive. Their product divides `x=(p+R)/4` at infinitely many `p≡1 (840)` by Dirichlet and CRT, choosing the primes above 7 as well. A signed hit on these slots needs the sum of exponents to be `±h`, so all signs are aligned and no two disjoint nonempty subproducts of that hit are equal in residue. If (1) held, the signed hit `rs/M` would contain two such subproducts, impossible.

**A full X cell; FC does not force the pair (CERTIFIED).** Take

    p = 1961163121 ≡ 1 (840),     R=43,     x=(p+43)/4=29·67·167·1511.

Primality here follows by trial division through 44285 (for the small entries through their square roots). To base 3 of order 42 modulo 43 the logs of `p,29,67,167,1511` are `41,41,40,4,28`. After independently inverting slots the weights are `1,1,2,4,14`. All signed sums fill the group (the interval `[-8,8]` and its translates by `±14`), i.e. FC in [SUMPROD_EXPAND §§3–4](../z84/SUMPROD_EXPAND.md). But an actual hit needs sum `±21`, so it uses exactly one 1 and all of `2,4,14`, aligned. In particular `k=4=⌊log₂(h+1)⌋`. Subset sums of these hit slots are `0..7,14..21`, all distinct as true residues, so (1) is impossible. For opposite roots `s≡−r` the hit is `r/s`, leaving just one slot of weight 1. In the VEER variant we still require `r²≡s²≡−M`, so `rs/M≡+1`, **not** `−1`. Thus M is a nonsquare and uses that slot; writing j for the exponent of r gives `2j≡±1 mod 21`, requiring `j≡10` or `11 mod 21`, absent in either orientation of the hit. If instead one imposes `rs/M≡−1` as in the review's proposed replacement, then `M≡r²` is a square. The spare slot has odd exponent, so `M=1` and `r≡±1`, also excluded. This squarefree example distinguishes genuine two-root supply even from full unit coverage, not just from PC.

## 4. Forcing without an assumed hit (rel. Kneser)

Take `R` a prime power, `h>1` (odd). For any packet A of slots write `T(A)` for its signed products modulo R, allowing zero uses, and `T` for the whole budget. A hit is `−1∈T`; FC would require `T=G`. Test the following small list of *other* classes:

    For every prime l | h,   −t_l ∈ T   for some t_l of order l.     (5)

These are actual ratios, not generation, and they may use overlapping slots. Equivalently for each l request one `M≡−a²` with a of order l: squaring permutes the odd subgroup. Here one is not yet asking for representatives of a. A hit in **every proper quotient** of G suffices for (5) if there is not already a hit, by using the subgroup of order l as kernel. Conversely (5) pays in each proper quotient: every nontrivial kernel either contains `−1` or contains one of the tested odd prime-order subgroups.

**Packet criterion.** Under (5), take any nonempty sublist A of active slots, partition it into packets `A_i`, put `L=⟨A⟩`, and let

    S = Σ_i ( |T(A_i)| − 1 ).

A hit is forced if `S>|L|−2`. At `S=|L|−2`, if a packet is a singleton generating L with residue g, a hit is still forced if some packet has signed set not an interval along g (cyclic consecutive powers). If all are intervals at equality, A itself misses. In these tests the hit implies (1) provided (3) holds on the budget. The packet sizes depend on the *actual* classes; this is not an entropy estimate on the number of formal divisors.

**Proof.** On a miss, the stabilizer H of T is trivial. Indeed `1∈T` gives `H⊂T`, so `−1∉H`. Every nontrivial possibility contains the subgroup of order l for some odd prime l, contradicting (5) by translation. Each `T(A)` also has trivial stabilizer since `T=T(A)T(rest)`. Thus `T(A)≠L`, and Kneser's theorem gives `1+S≤|T(A)|≤|L|−1`.

At equality the same lower bound applies after first grouping any packet with the g-slot. Adding `1,g,g^{−1}` to a noninterval increases size by at least three if the resulting set is proper: there are at least two complementary runs and one has length at least three. This contradicts equality on a miss of the **whole** budget. Conversely, if all are intervals at equality, they are proper. Each contains 1 and is inverse-closed, so its exponents can be written `−j,…,j` (the two runs extending out from 0 to the first holes have equal length). Thus S is even and L has even order; their product misses the unique involution `−1` in L at equality. ∎

**Sharp one-slot form.** Under (5), `n≥h−1` forces a hit **unless** `n=h−1`, all active slots have residues `g` or `g^{-1}` for a single primitive g, and no slot has residue `−1`. This exception always misses. To prove necessity on a miss, take singleton packets on all active slots. Then `2n≤|L|−2`, forcing `n=h−1` and `L=G`. There is a nonsquare slot c by (5); it has even order `d≥6`. Combining it with any other active slot v must produce a signed set of size at most five, by the packet inequality. Outside `⟨c⟩` there are at least two distinct translates of `{1,c,c^{-1}}` in disjoint cosets. Inside, if `v≠c^{±1}` its exponent up to sign is `2≤j≤d/2−1`. The three intervals of radius one about `0,j,−j` cover at least six places (their successive centre gaps `j,d−2j,j` are at least two). Thus all are `c^{±1}`, as claimed. Conversely with only these active slots the exponent interval is `−h+1,…,h−1`, missing h.

This adapts the stabilizer test of [SUMPROD_EXPAND §4, P2](../z84/SUMPROD_EXPAND.md) to actual probes rather than assuming high cardinality in every quotient, and uses the surplus to force a *pair* via §2. **(5) alone** is not a suitable target for closing ES: compare the prescribed proper-quotient successes at actual misses in [CAT4 §9](../z117/CAT4.md).

**Full X example below PC and FC (CERTIFIED).** For `R=211` take `x` the product, in order, of

    199 269 359 593 691 967 1621 1811 2281 2309 2731 2801 2887 3313 197 23 25318973
    p = 4x−211 = 3952873088513859166846699397825411545220639848214745841 ≡ 1 (840).

To primitive base `g=149` the exponents of these slots followed by p are

    90 150 30 60 150 120 180 120 60 90 90 150 180 30 175 21 51 29.

The first fourteen lie in the order-seven subgroup and their signed products fill it (already three copies of 90 suffice). Modulo 30 the last four are, up to inversion, `5,9,9,1`. Their signed sums miss just `±2 mod 30`, by adding `0,±5` and `0,±1` to `0,±9,±18`. Thus `|T|=196<210`, so FC and hence PC fail at this cell. All odd exponents occur, giving (5). The first fourteen as singletons give `S=28>7−2`; `n=18>(1+2/log₂ 3) log₂ 210`. Hence there are **distinct** roots in (1). Explicitly use `r=199, s=2309, M=197·23·p·593`: the root exponents are 90 and `175+21+29+60≡75 mod 210` gives M. One can also pay directly using the order-seven subgroup. This illustrates the high-occurrence conversion, not a necessity for using it instead of direct search.

Numerical checks here need only modular powering and trial division. For a primality certificate let `P=141468212978907069624491075896131310304737`. Then `P|p−1`, `P²>p` and

    P−1 = 2^5·3·7·43·139·60161·349697·1159279275311·1444146704837.

The displayed factors and the slots of x pass trial division through their square roots. For `(N,a)=(P,5),(p,2)`, `a^{N−1}=1 mod N` and `gcd(a^{(N−1)/l}−1,N)=1`, for l each displayed prime factor of `P−1` in the first case, just P in the second. Hence the order at each prime divisor is a multiple of `P−1` or P respectively, giving primality.

**Replay of the two CERTIFIED cells only.**

```bash
ulimit -v 850000
timeout 90 uv run --offline --no-project python -B - <<'PY'
from itertools import product
from math import gcd, isqrt, prod

def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))

def cell(R, g, p, X, logs):
    assert prime(R) and all(map(prime, X)) and 4*prod(X) == p+R and p%840 == 1
    assert len(set(X+[p])) == len(X)+1
    table = {pow(g,i,R): i for i in range(R-1)}
    assert len(table) == R-1 and [table[x%R] for x in X+[p]] == logs
    T = {0}
    for i in logs:
        T = {(a+b)%(R-1) for a in T for b in (-i,0,i)}
    return T

p = 1961163121
assert prime(p)
logs = [41,40,4,28,41]  # p last
assert len(cell(43,3,p,[29,67,167,1511],logs)) == 42
for choices in product(range(-3,4), repeat=5):  # unused, or signed r,s,M
    r,s,M = [sum(w*(1 if c>0 else -1) for w,c in zip(logs,choices)
                 if abs(c)==i)%42 for i in (1,2,3)]
    if r%21 and (s-r)%21 == 0:  # same or opposite
        assert (M-2*r)%42 != 21  # M = -r² excluded
        assert (r+s-M)%42 != 21  # rs/M = -1 also excluded

p = 3952873088513859166846699397825411545220639848214745841
P = 141468212978907069624491075896131310304737
F = [2]*5+[3,7,43,139,60161,349697,1159279275311,1444146704837]
assert prod(F) == P-1 and all(map(prime,F)) and (p-1)%P == 0 and P*P > p
for n,a,factors in [(P,5,F),(p,2,[P])]:
    assert pow(a,n-1,n) == 1
    assert all(gcd(pow(a,(n-1)//l,n)-1,n)==1 for l in factors)
X = [199,269,359,593,691,967,1621,1811,2281,2309,2731,2801,2887,3313,197,23,25318973]
logs = [90,150,30,60,150,120,180,120,60,90,90,150,180,30,175,21,51,29]
T = cell(211,149,p,X,logs)
assert len(T)==196 and T == {i for i in range(210) if i%30 not in (2,28)}
r,s,M = 199,2309,197*23*p*593
assert (p*prod(X))%(r*s*M)==0 and r%211 == s%211 not in (1,210) and (M+r*r)%211==0
print('Both X cells verified')
PY
```

## 5. All classes barely short, on the same budget

At the last possible missing length of §4 take `h−1` distinct primes (possibly including p in X), each of residue `g^{±1}` with g primitive. There are exactly h ordinary divisor classes (PC fails by one: it needs more than h), `|T|=2h−1` and no hit. A stronger extremum concerns the **disjoint** incidences with variable M. Every nontrivial projected class has a representative `g^j`, `0<|j|≤(h−1)/2`. To realize `r≡g^j`, spend any `|j|` slots, oriented accordingly. To realize `M≡−g^{2j}`, spend any `h−2|j|` other slots, oriented with the opposite exponent sign. Thus:

* Every square `g^{2j}≠1` receives an actual root and matching M from disjoint factors. Their union leaves `|j|−1` unspent slots. In fact **any** disjoint choices of the two indicated sizes work with the appropriate orientations.
* Even the two-root incidence is short by **exactly one** slot, simultaneously for every such square. Any one new slot from `g^{±1}` suffices for all of them (separate witnesses). It can instead be an extra use of any specified old slot, assigned once to M and once to a root. The two roots still use disjoint sets and are distinct positive rationals. Without that extra use no reallocation, cancellation or choice of M can work since even the full signed box misses.

This also attains (5). The tradeoff is location, not the number of root classes or the possibility of choosing M adaptively. At a fixed prime level R this pattern on a **subbudget** is unconditional: choose the `h−1` distinct primes in the indicated classes above `max(7,R)` by Dirichlet and impose divisibility of `(p+R)/4` by their product in addition to `p≡1 (840)`. This does not control any unused factors.

**Actual full X and Y, simultaneously (CONDITIONAL on Dickson).** Given any `J≥1` and prefix bound `T₀≥3`, choose J distinct arbitrarily large primes `q_i>T₀`, `q_i≡3 (8)`. They can be chosen so that for infinitely many primes `p≡1 (840)` with ES(p) solved at a fresh level `R_*`:

* at every `R=q_i` the two **full**, squarefree X and Y budgets both have the preceding extremal form (allowing different orientations), with p primitive mod `q_i`; S misses;
* at every `R≡3 (4)`, `3≤R≤T₀`, all three budgets miss.

Here is the construction, adapting the small-prefix argument of [SUMPROD_EXPAND §4A](../z84/SUMPROD_EXPAND.md). Let K denote the prefix levels. Take W divisible by 840, every `k(k+1)` for `k∈K`, and every `l(k+1)` for those k and primes `l≤D=1+2|K|+2J`, with extra powers at 2 if necessary. Enlarge it to include all `l(k+1)` for primes l dividing W (no new prime support). Take each `q_i≡1` at the odd part of W, `3 mod 8`, above W by Dirichlet. Impose `p≡1 mod W` and `p≡g_i mod q_i`, choosing primitive `g_i` as follows:

1. Avoid `−k,−1/k` for all other chosen and prefix levels k, and avoid `−4`.
2. Put `F_i=(q_i+1)/4`. Avoid the negatives of all signed products from `F_i`. Their number is at most `τ(F_i²)=q_i^{o(1)}`, whereas there are `φ(q_i−1)=q_i^{1−o(1)}` primitive choices. This ensures an S miss: signed products of `F_i` alone cannot hit, since the two reduced terms have sum `≤F_i+1<q_i`; with p, the forbidden list covers both orientations.

Fix one of these q and write `h=(q−1)/2`, `g=g_i`, `4=g^a mod q`, a even. For X we want `h−2` primes of `(p+q)/4` with orientations `±1` summing to `1−a mod 2h`; p supplies the other slot. All odd exponents except h are attained since the sums range from `−h+2` to `h−2` in steps of two, and `1−a=h mod 2h` would give `g=−4`. For Y we want `h−1` primes of `(pq+1)/4` with orientations summing to `−a mod 2h`. Every even exponent occurs. Plan these lists; all but the last prime of each are planted by Dirichlet in the chosen classes, distinct and larger than W, D, all chosen q and all absolute pair determinants of the linear forms `p,p+k,kp+1` over the prefix and chosen levels. Require each planted prime to divide its intended form exactly once by one CRT condition modulo its square. The residual cofactor in each chosen list automatically has the desired final class modulo q.

On the resulting progression ask Dickson for p and each of the remaining factors to be prime. These are the chosen forms divided by four and by their planted products, and for prefix levels the forms divided by `k+1`. For ES(p) elsewhere also impose that a fixed fresh large prime `d≡−1 mod R_*` divides `p+R_*` at a fresh level `R_*≡3 (4)` above the chosen and prefix levels. Choose d above all new determinants as well and outside all previous moduli. This is a unit condition modulo d with no other form zero; it pays in X at `R_*` for large p.

The D requested prime forms are integral affine with positive slopes and distinct roots in the progression parameter. At primes dividing W the prefix cofactors are 1 modulo those primes, and the chosen forms after division are units (`p=q_i=1` at odd primes; `p≡1,q_i≡3 mod 8` at 2). At each `q_i` the unit checks follow from the primitive choice; at planted primes from exact valuations and the determinant exclusion. Elsewhere the prime exceeds D and each form has at most one root. This verifies admissibility. Taking p sufficiently large ensures all requested primes are distinct from each other and the planted ones. At a prefix level k, the remaining prime factors of `(p+k)/4` or `(pk+1)/4` after removing `(k+1)/4` are 1 modulo k, as is p. The same small-sum calculation as for `F_i` excludes every hit. This proves the claimed simultaneity, **not** absence of hits between the prefix and the chosen primes. ∎

## 6. The logarithm in (3) cannot be removed

First a sharper bound on repeated directions **outside any one hit**. Keep the slots of that hit in reserve. Group the remaining active slots by common residue up to inversion. If (1) fails, each class has size at most three: four copies oriented alike give two equal roots, with the other two and the reserved hit paying M. If the nonsingleton sizes are `d_i`, then

    ∏ᵢ (d_i+1) ≤ m,        Σᵢ d_i ≤ (3/2) log₂ m.                    (6)

Indeed, orient each such class alike. Two distinct choices of counts in `[0,d_i]` with equal product would give a nonzero signed relation of residue 1. If all its nonzero coefficients have magnitude one, double the relation, still within budget. Now two slots in one class agree in orientation. Adjoin the reserved hit and apply §2 to these two singleton subproducts. This proves injectivity; `d≤(3/2)log₂(d+1)` for d=2,3 gives the second bound. This is not a bound on the remaining singleton classes.

**Example.** For large prime `R≡3 (4)` let `u` generate the order-h subgroup of squares, and `d=⌊log₄ h⌋`. Use `3d` distinct primes, three per direction

    u^{4^j},     0≤j<d.

Inversion is immaterial. Give two slots at `j=0` a minus sign (i.e. their residues are `−u` up to inversion); all others are positive lifts. These are all active. There is a hit of length two, yet **no two nontrivial disjoint roots even allowing opposite residues**, with any M funded on the remainder.

In projection a signed relation to zero has *all* net coefficients zero: the exponent sum has magnitude at most `4^d−1<h`, and then successively reduce modulo 4. In (1), this applies both to `rs/M` and `r/s`. If the two root coefficients at j are a and b, that of M must therefore be `2a` and `b=a`. The cost at j would be at least `4|a|`; only three slots exist. For opposite roots, `r/s` still gives `a=b`; hence `|a|≤1`. If `a≠0`, at most one slot is left there for M. Consequently the projected relation `r²/M` has coefficients of magnitude ≤3 everywhere, so again the M coefficient must be `2a`, impossible. Thus in either case the roots project to zero. This also shows that the coefficient `3/2` in (6) is asymptotically attained: reserve the two-slot hit, leaving at least `d−1` triples. For (3) it establishes the order of magnitude, **not** the optimal constant.

This works unconditionally as an X subbudget at infinitely many primes `p≡1 (840)` for each R, by the same Dirichlet planting as in §5. It can also be the **full X and Y budgets at the same R and p**, CONDITIONAL on Dickson, for unbounded R and infinitely many primes `p≡1 (840)` at each such R. The selected budgets have a hit but no (1); p itself is ES-soluble. Here are the details to enforce the arithmetic total products, which are not arbitrary.

Take `R≡3 (8), R≡1 (105)` prime, arbitrarily large. Put `e=h/ord_R(4)`. Since `ord_R(4)≥log₄(R+1)`, eventually `e<4^d`. Choose u so `u^e=1/4`: both have order `h/e` for a suitable generator (in a cyclic group, the units mod h project onto the units mod `h/e` by CRT). The odd integer e equals `Σ c_j 4^j` with `c_j∈{−3,−1,1,3}`: expand `(e+4^d−1)/2` in d base-four digits, double each digit and subtract three. Thus the orientations of the three slots in each direction can realize these coefficients. The two negative signs cancel. For Y the required product is `1/4` modulo R. For X the product of the x-slots times the **inverse** of the p-slot is also `1/4`; prescribe p modulo R so that its inverse is one designated negative slot. Impose `p≡1 (840)`.

For each budget plant all the slots other than p and one unplanted prime per shift in those residue classes, as in §5. The final classes follow from the product equations. Ask Dickson just for p and the two residual cofactors: the three slopes are positive with distinct roots. At 2,3,5,7 and R the two divided shifts are units by the stated congruences, at planted primes by exact valuations and determinant avoidance, and elsewhere there are fewer forms than residues. Taking p sufficiently large yields the two squarefree budgets.

## 7. Scope at prescribed p

The sharp one-slot rule is expensive. `n≥h−1` forces `R≪ log p` on prime powers in any of the three faces since `R≪h`, `2^n≤Z≤p²R` (absorb `log R`); for a squarefree selection `n!≤Z` even gives `R≪ log p / log log p` as p grows. Packets may instead work inside a small subgroup, e.g. §4. Neither a supply of (5) with enough such growth at **one prescribed p**, nor a contradiction from their simultaneous failure, is established. The §§5–6 constructions choose p last and do not exclude an exit elsewhere. No estimate averaged over p enters a forcing implication.

* F1: At an odd square in place of p, keeping that letter intact and assuming a unit level, each odd prime l on the other part of any face satisfies `(-R/l)=1`; by reciprocity `(l/R)=1`. A 2 there requires `R≡7 (8)`. Thus the whole signed box has Jacobi sign + and misses `−1`, and (5) fails at prime powers `h>1`.
* F2: The group test alone does not distinguish numerators. The budgets use division by four; changing to eight removes levels and can remove a dyadic occurrence even at a common level. No supply at [8/131, 8/241](../z84/SUMPROD_EXPAND.md) (§5.1 V5), nor any universal numerator law, is inferred.
* F3–4: No composite or restricted-line assertion (in particular none for [Type II at 4545](../../Z58_STRUCT2.md), Thm 4.1). At 409, X at `R=7`, `x=104` funds (1) with `r=1/2, s=4, M=1/409`. At 2521, Y at `R=15` has `29|9454`; at 3361, X at `R=3` has `29|841`; both are direct hits. The latter checks make no claim of two nontrivial roots.
