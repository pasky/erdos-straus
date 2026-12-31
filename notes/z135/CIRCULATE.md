# CIRCULATE — projected cycles and their actual divisor costs

## §0

Result: At a prescribed prime, a single active edge on a squaring cycle of k disjoint blocks **in a quotient** either pays or enlarges a funded subgroup by a factor `2^k−1`; this can be iterated with common auxiliary slots. On some Y shifts forced by `p+1`, covering the remaining nonneutral prime classes by such demands suffices, without assuming any one-to-one assignment. An all-active exceptional cycle also resists splitting a block into factors in its own enlarged subgroup.

Label: PROVED elementary (trial division for the finite checks). No priority claim.

Scope: One actual divisor budget at a time. The initial subgroups in §4 are forced at p, the subsequent demands are not. No claim of ES at every prime.

Review: Independent hostile cross-lab [Opus ACCEPT-WITH-FIXES](../../data/z135/xreview/REVIEW_CIRCULATE_OPUS.md) `c0309cc4e` on `0e70aeb61`. Hand audit §§0–6, both numerical examples fully checked and sample residue tests for (1) and §5; no checks of OFFSET or priority. Scope and wording fixes not separately audited.

Triage: NULL (positive exits with unforced hypotheses).

STATUS delta: none.

**Exit first.** On any of the budgets below, find a funded subgroup as in §1 (possibly empty expenditure), and **one** cycle as in §2 with a nontrivial edge and with projected order below `2^k−1` or total product outside P. Alternatively, in the odd quotient of §3 even one fully represented active orbit with a duplicate suffices. Section 4 forces a starting subgroup on both moving faces at certain shifts. It also shows why the listed X,Y shifts alone cannot be the whole proof.

## 1. Spending a common reserve only once

Fix a prime `p≡1 (8)` and positive `R≡3 (4)`. Use just one of [VEER](../z134/VEER.md) §6's budgets:

    X: Z=p(p+R)/4, R<p;     Y: Z=(pR+1)/4;     S: Z=p(R+1)/4, R<p.

A slot is a prime occurrence of Z. A block a is a positive rational; use `B(a)=num(a)den(a)` reduced, requiring `∏ B(a)|Z` over disjoint blocks. Different occurrences of the same prime are allowed. Each block can be multiplied in, inverted or omitted. We seek `w≡−1 mod R`, `B(w)|Z`. This pays: after subtracting the unit fraction at respectively `(p+R)/4, pZ, Z`, the remainder is `R/Z`. Write `w=u/v` reduced; the denominators `(u+v)Z/(uR),(u+v)Z/(vR)` split it. A miss refers to the **whole** ratio box unless expressly restricted.

Write `G=(ℤ/R)×`. A dictionary on spent slots consists of subgroups

    P ≤ H ≤ G,   −1 ∈ H∖P,

such that **every** element of `H ∖ (−P)` has some signed representative using only spent slots. We need not know representatives simultaneously disjoint, or assume anything about other residues. The empty expenditure gives `P={1}, H={±1}`. In a miss, any signed product of unused slots whose residue is in H must lie in P: otherwise multiply by its negative inverse from the dictionary. Thus two unused ordinary subproducts agreeing modulo H must agree modulo P. Below the groups are multiplicative, so “modulo H” means in `G/H`.

**Changing bases.** Suppose some unused disjoint blocks have ordinary subset products mapping onto a subgroup `L ≤ G/H` (image exactly L). Write `H′` for the preimage of L. Under a miss these products define a section `σ:L→G/P` by the collision rule above. Define `P′` by

    P′/P = {σ(g) : g∈L,  σ(zg)=σ(z)σ(g) for every z∈L}.

These are the translations preserving the image of the section, hence a subgroup, intersecting `H/P` only at 1. In particular `−1∉P′`.

After spending the blocks the dictionary enlarges to `(P′,H′)`. Indeed in the fibre g the lifts modulo P by signed products of these blocks are precisely `σ(zg)/σ(z)` as z varies: differences of binary words use digits `0,±1`. For two distinct lifts, the old dictionary fills the **whole** H-coset since at most one lift leaves a desired correction in `−P`. If the lift is unique it is `σ(g)` and the old dictionary fills all but its negative P-coset. This argument uses a single old correction at the end; subgroup generation in place of actual subset coverage would not justify it.

## 2. A projected squaring cycle

Suppose unused disjoint blocks `a₀,…,a_{k−1}`, `k≥1`, cyclically indexed, satisfy

    e_i = a_{i+1}/a_i² ∈ H     in G.

An edge is **active** if `e_i∉P`. An active edge funds a reserve for `a_i` when `k≥2`: multiply `a_{i+1}` by `−1/e_i` from the dictionary to get `−a_i²`. Different edges can call on the same old slots. Every edge must have `e_i∈H`, but a single active edge suffices for the theorem.

**Theorem.** Under a miss, `∏a_i∈P`. If any edge is active then

    d := ord_{G/H}(a₀) = 2^k−1,          H′=⟨H,a₀⟩,       P′=P.      (1)

Thus the enlarged dictionary of §1 is available. The operation can be repeated until a projected cycle with an active edge is impossible: each such step under a miss has `k≥2` and multiplies `|H|` by at least 3. In particular choosing H of largest size for the fixed P, allowing the spent set to vary, leaves **no active projected cycle** on unused blocks.

**Proof.** In the quotient `a_i` is `a₀^{2^i}`, so `d|2^k−1`. The full product projects to 1, giving `∏a_i∈P` and also `∏e_i∈P`. Ordinary subset products already cover the subgroup of order d. Take any binary word with both bits present. Start at any 1-position i and move cyclically to any 0-position j. Subtract 2 at i, subtract 1 at each strictly intervening position, add 1 at j. The new digits are in `0,±1`; the lift changes by exactly the interval product `e_i⋯e_{j−1}`. For some pair this change is nontrivial modulo P. Otherwise all cyclic prefix products modulo P would agree: the pairs join every 1-position to every 0-position and `∏e_i∈P`. This contradicts activity.

If `d<2^k−1`, use the k-bit word for d. The two lifts of 1 in the quotient would differ modulo P, impossible by §1. At equality every nonidentity element of `H′/H` has such a mixed word, so within this subgroup **only** the identity has a unique lift modulo P. Hence `P′=P`, proving (1). ∎

**Relation to the ordinary cycle.** With the empty dictionary and `a_{i+1}=−a_i²` throughout, this recovers [COSTS](COSTS.md) §3: the only block-level miss has even k and `ord_R(−a₀)=2^k−1`. Indeed the product is `(−1)^k` and `−a₀` has odd order dividing `2^k−1`; at equality the only signed binary sums zero modulo that order are empty or all like signs. The point of (1) is that the edges need not be ordinary, nor even all active. One can also use an **open** projected chain of k blocks if d is odd and `<2^{k−1}`: the d-word starts with a low 1 and ends with a high 0. The nonwrapping pairs from 1 to 0 alone connect all positions, so any active internal edge pays.

## 3. Missing demands and compulsory totals

Let F be the product of the spent prime slots. For a cycle made from **ordinary products** of the unused slots (no inversions inside blocks), even one active edge forces, under a miss,

    Z/F ∈ H′  ⇒  Z/F ∈ P.                                           (2)

Indeed the product on the cycle lies in P, and if `Z/F∈H′` then so does the product of all remaining slots. That final product must then lie in P by the enlarged dictionary.

For the following orbit version assume `G/H` odd (automatic for prime-power R). Partition the unused slots into blocks and again consider ordinary products in each block. Ignore the identity class in `G/H`; in a miss every such block belongs to P. Call the other represented quotient classes T. Squaring permutes `G/H`.

* A full squaring orbit inside T is **active** if some successive representatives give an active edge. If its length is ≥2, choose one block per class using this edge. By (1), in a miss each class in this orbit must occur **only once**, since a second block left over is in `H′∖P`. Each class has order `2^k−1` where k is the orbit length, and the product on that orbit lies in P. Nonidentity orbits have length ≥2.
* If `P` has positive Jacobi sign throughout, a fully represented orbit containing any negative block is active. Indeed the edge **into** that block is active. Thus under a miss, after maximizing H for that P, every negative unused block has a missing class somewhere along its projected squaring orbit. This conclusion holds separately for every partition of the remaining slots. It does not assert a disjoint transversal from individual representations.
* Suppose each block outside H has a successor block with `a_{i+1}/a_i²∈H∖P`. These are **local** tests; targets need not have been chosen injectively. The finite set T is then a union of full active orbits. Multiplying gives `Z/F∈P` even without assuming `Z/F∈H′` for any single orbit. The same argument needs just closure under squaring and at least one active edge per orbit. This contrasts with simultaneous *exact* equations using one or two other blocks without a reservoir in [DEVIATE](DEVIATE.md) §§3–4. Here the demand can share a common auxiliary budget, but there is only one successor class.

## 4. Initial supplies at the prescribed p

**Cubic.** If `p+1` has a prime `l≡3 (4)`, ES already holds: in (★), `4uBC−u−B=p` (FRONTIER §2.1), take `u=1`, `B=2l`, `C=(p+1+B)/(4B)` (use `p≡1 (8)` and `l≡3 (4)`); then `4/p=1/(BC)+1/(pBC)+1/(pC)`. Otherwise take any `q>1` dividing `p+1`. Then `q≡1 (4)` or `q≡2 (8)`. Set

    R=q²+q+1,          P=⟨q⟩,          H=±P.

Here `R≡3 (4)`, `ord_R(q)=3`, and `q|Z` in Y, also in X if `R<p`. For the odd part use `p≡−1, R≡1 mod q`; for even q use `R≡7 (8)` so the factor 2 survives division by four. Spend F=q. The three words `1,q,1/q` supply P, precisely `H∖(−P)`. Thus in Y with `q>4` (equivalently `q≠2` here) and `G/H` odd (e.g. R prime), §3's local successor hypothesis suffices for payment: it would put `4∈P`, impossible since `1,q,q²` are distinct least positive residues. In X the necessary condition for a miss under that hypothesis is `p²/4∈P`. Even without odd quotient, by (2), **one** cycle of ordinary products with an active edge and `4∈H′` suffices in Y at `q>4`.

**Dyadic.** For `3≤j≤2v₂(p−1)−3`, set `R=2^j−1`, and use X in range or Y. With `a=⌈(j−1)/2⌉` one has `a+2≤min(j,v₂(p−1))`; thus `F=2^a|Z`. Its signed powers cover `P=⟨2⟩` of order j, with `H=±P` (Jacobi of 2 is positive). This also works in S at every j≥3 in range, by the explicit budget. At j=3 any negative remaining slot pays immediately since `H=G`. At larger j this need not be full coverage.

**A shared correction, not an ordinary cycle.** At `p=865201≡1 (840)`, `R=31` on X, use `F=4`, `P=⟨2⟩`, `H=±P`. Indeed `v₂(p−1)=4`, `Z=4·p·17·3181`; trial division through 930 suffices for primality. The three odd slots reduce to `22,17,19`. The first two give a projected 2-cycle, with **both** edge defects `−4`; each calls for the same two occurrences of 2 to correct by `1/4`. Here `H′=G` (22 is outside H and `[G:H]=3`), the cycle product is 2 in P, but `Z/F≡7∉P`. Thus (2) pays, e.g. `2·p·3181≡−1`.

There is no ordinary cycle `a_{i+1}≡−a_i²` of length ≥2 on any disjoint signed blocks here. Each block needs one of the only negative slots, 22 and 17, so length must be two. Each residue must then be in `{30,26,6}` by cubing. After inverting both blocks if necessary, the block not using 19 must be `22·2^t` or `17·2^t`, `−2≤t≤2`. The corresponding lists are `(21,11,22,13,26)` and `(12,24,17,3,6)`; either consumes both twos. The other block, up to inversion, is therefore in `(24,22,15)` or `(27,17,13)` by varying the exponent of 19. None works.

**Failure of these particular X,Y supplies as a universal menu.** At `p=12601≡1 (840)`, `p+1=2m`, `m=6301` prime (both primes by trial division through 112). S pays at `R=31` since `2p≡−1 (31)` and `2p|8p`; this example concerns X,Y only. The displayed X,Y dyadic range is just j=3. At `R=7`, also the q=2 cubic shift, X and Y have only positive Jacobi slots: `(p+7)/4=16·197`, `(7p+1)/4=4·37·149`, `p≡1 (7)`. The other cubic shifts q=m and `2m` exceed p. In Y at q=m write `Z=mF`, `F=(2R−m−1)/4<R−1`. No signed ratio from F alone reaches `−1`: the two terms sum to at most `F+1`. Using m would require a ratio `U/V≡−m`, `UV|F`, after inversion if needed. Write `U+mV=tR`. Then `V≥m`: otherwise `U+mV≤F/V+mV`, whose maximum on `[1,m−1]` is at an endpoint, both values below R. Now `U≤F/m<m`, and `t≤(F+mF)/R<m`. Reducing modulo m gives `U=t`, hence `V=t(m+1)`; but `m+1∤4F≡2 mod (m+1)`. For q=2m, `Z=2m³`, `R=4m²+2m+1`. No ratio reaches −1: after omitting factors or inversion the residues to test are `m^i`, `2m^i` or `m^i/2`, `0≤i≤3`. For `i≤1` this is clear by size, while `4m²≡−2m−1`, `8m³≡1 mod R` give the others directly.

## 5. Even a split slot can break a projected cycle

In (1) assume **all** edges active. Suppose one cycle block splits as `a=bc` by partitioning its oriented slots, with b in `H′` (so c too). Then on a miss **either b or c is in P**.

Rotate so `a=a₀`. Measure exponents in `H′/H` to the base a. With a removed, the other blocks on this cycle supply exponent `2m` by signed binary expression of m on `k−1` bits. In `−(2^{k−1}−1)≤m≤2^{k−1}−1` the exponents `2m` run through every class mod `d=2^k−1` exactly once. If `|m|` has a `01` among these bits then the exponent occurs in two lifts distinct modulo P: replace `01` by `1,−1`, inverting the words when m is negative. The lift ratio is an active edge defect or its inverse. All other `|m|` have the form `2^{k−1}−2^j`, `0≤j≤k−1`, including zero. Thus there are at least two lifts except possibly at exponents

    0,    ±(2^i−1)  for 1≤i≤k−1.

Each of b,c can still be spent once. It must agree modulo P with **every** lift of its exponent from the other blocks (take the ratio and apply §1). Thus both exponents must be in the display. Exponent zero gives membership in P. Otherwise the two exponents are odd, of absolute value at most `(d−1)/2`, and sum to 1 mod d. This forces both equal to `−(d−1)/2≡2^{k−1} mod d`. Hence b,c both agree modulo P with `a_{k−1}`, contradicting activity of the edge into a.

Thus if `H=±P` with P Jacobi-positive, **any positive-sign slot among the originally unused ones with residue in `H′∖P` forces payment**, even inside a block: all the cycle blocks have negative sign, and outside the cycle apply §1. For example take a cubic seed `q≡5 (8)` on Y with odd `G/H`. A projected cycle of **signed** blocks with all edges active and `4∈H′` pays: 2 is an unspent positive-sign slot before the cycle, lies in H′ by odd quotient order, and is not in P. Unlike (2), here inversion within a block is allowed.

**Ordinary cycles.** As in [COSTS](COSTS.md) §3, put `K_i=⟨−a₀⟩` on each ordinary cycle. On a miss these inject as a direct product K for pairwise disjoint cycles: by §2 starting empty each cycle realizes both signs of every nonidentity element of its `K_i`, so a nontrivial kernel tuple lets one sign flip pay. In particular two disjoint cycles pay for prime-power R because each order `2^k−1` is divisible by 3 (k even on a miss by §2). Any signed subproduct of outside slots lying in `±K` must be 1. Apply the split test with all other cycles spent first (`H=±∏_{j≠i}K_j`, `P={1}`; these supply the required dictionary by the sign rule). Thus even inside a cycle a split in `±K` must leave one factor equal to 1.

A Jacobi-positive slot with nonidentity residue in K is therefore impossible, whether outside or inside a cycle, since each ordinary cycle block is Jacobi-negative. In particular at `R≡7 (8)` all three budgets are even, so `2∈K` forces payment. On X the same holds if `p∈K` and `p≢1 mod R`. For prime-power R with `φ(R)/2=2^k−1`, k even, a k-cycle always pays: (1) would make its odd subgroup the full square subgroup, and `R=r^e`, e odd, gives `r−1≡φ(R)≡6 mod 8`, hence `R≡7 (8)` and `2∈K`.

## 6. Remaining gap and screens

A solution would follow by forcing one actual projected cycle that breaks (1) or (2), or §3's successor test at `Z/F∉P`, anywhere on the moving budgets. Even though §4 spends genuine factors of p-dependent shifts and §1 permits arbitrary changes of basis, neither ensures any negative class or its required successors among the remaining factors. Under a purported counterexample some orbits can fail to start, not merely fail to close. There is no averaging over p here.

* F1: At a unit odd square, keeping the input as one letter, all slots are Jacobi positive by reciprocity as in VEER §§4,6. The displayed seeds have positive P, so no active edge `e_i∈−P` there. No assumption on distance from a square.
* F2: The budgets and divisibility in §4 use division by four. No prediction of even denominators at 131 or 241.
* F3: Prime p is a single slot in X,S. No assertion for composite controls including 4545.
* F4: Neither ★, López nor a single field is required for the general test. No prediction of those certificates at 409,2521,3361.
