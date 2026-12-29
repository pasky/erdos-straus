# MIN — simultaneous split optimizers, and how far a small-label argument must look

## §0

Result: Every antidiagonal minimum of a return is attained on one shuffle; across returns there is an exact exchange rule at a shared *oriented* residue. At a hypothetical hard prime with odd minimum ≥3, every three consecutive red splits and their two intervening splits on any shuffle of a minimum odd return cost ≥19 in half-label sums. At 4545 even **unit rectangles at three, with content-one middle optimizers**, coexist with no formal one. At primes chosen after the odd-depth box bound B (`p≫B`), conditional on Dickson its whole optimization can stop at three (§5); under Schinzel H even the three first-denominator tests `pX,Y,pS` miss at every `3 mod 4` even-depth label of every box shuffle at three (§6).

Label: PROVED §§1–2 rel. [TILT](../z124/TILT.md) §§1,3,4 and its positive-word inputs [EISEN](../z114/EISEN.md) §§5,6,8,10, [SWITCH](../z121/SWITCH.md) §1. §3 PROVED with the stated `r>1` hypothesis for price pressure, using the classical restriction of hard primes to `1 mod 24`; (4a) and its two consequences use a **supplied** K4 as in [MINWIND §1](../z115/MINWIND.md), not universal K4. Even-donor remark rel. [COST §§1–2](../z123/COST.md). §4: no formal one, unfiltered minima and no common optimizer PROVED rel. the elementary unit-label algebra of TILT §§1,3, EISEN §6 and trial division; also CERTIFIED, as are the unit census and table, by [z126_min.py](../../scripts/z126_min.py) and independent Opus B DFS (full unfiltered enumeration B only). CONDITIONAL §5 on Dickson's conjecture for finite admissible families of positive linear polynomials, §6 additionally on Schinzel H (degrees ≤2); both also use the §§1–2 inputs, Dirichlet and the seven-chart square-unit exclusion of [WILD_ES §6](../z78/WILD_ES.md) rel. Elsholtz–Tao Prop. 1.9.

Scope: r is the least **odd winding** of any O-return (`r>1` thus means `r≥3`), unless a restriction is explicitly imposed. Not the symmetric or a specified-center minimum. The box in §§5–6 restricts **all odd-depth minima on the input word**, not just the two labels currently charged. The constructed primes have unrestricted minimum **one** by ★ and EISEN §6. No proof or disproof of ES or of Type II at arbitrary or all sufficiently large primes. No priority claim.

Review: cross-model Opus 5.5, ACCEPT-WITH-FIXES on `6e991fc9f`. [A](../../data/z126/xreview/REVIEW_MIN_OPUS.md) `60f361a4e`: §§1–3,7 by hand, independent shuffle and walk checks at 73,97,193, §3 divisor checks through 300000 and sample constructions; no `r>1` prime tested. [B](../../data/z126/xreview/REVIEW_MIN_OPUSB.md) `ccfda4978`: §4 and interfaces, independent full 12-step DFS matching all 70 unit pairs, contents and optimizer sets, all 272696 unfiltered pairs (matrix/positivity rechecks sampled there), no one. [C](../../data/z126/xreview/REVIEW_MIN_OPUSC.md) `43e2bdc2f`: §§5–7 by hand, residue DFS at `(B,n)=(9,9),(12,9),(16,9),(13,13)`, exact ratio checks and local toy arithmetic; §4 author script replay and witness checks only. A F1–7, B F1–5, C F1–8 addressed (B supplies independent enumeration beyond C's coverage). Upstream inputs, priority and subsequent edits not independently audited.

Triage: METHOD-CX (§4, merge with 4545), BARRIER-SCOPED (§§5–6, merge with bounded windows under Dickson); NULL (§§1–3 structural lemmas)

STATUS delta: none

| Screen | Test |
|---|---|
| F1 odd squares | The odd input needs the nontrivial unit character, EISEN (5). In §5 it is the exceptional factor at `p+4n` that breaks specialization at 1. |
| F2 numerator eight | Width two in both tapes gives 4. No requirement of an even ET multiplier; no 8-payment at 241 or at 131 (outside the prime class). |
| F3 composite | The proposed implication from a unit odd rectangle at three to **any** formal one fails at 4545 (§4). The congruence `p≡1 (24)` used in §3 already fails there. The prime graph and no-wrap input are used at primes only. |
| F4 restricted | A one-turn output in §§1–3 would pay **full** Type II, not ★ or `II₁`. In particular 3361 has unrestricted minimum one despite the `II₁` miss. No claim that a restricted menu here suffices. |

One prescribed prime throughout each optimization; no average or use of generated subgroups instead of paid factors. The tie in (2) below is simultaneous at both ends, with the *full* factors of `p+4uv` allowed. The conditional stress test does not estimate a prime tail: its primes are chosen, soluble, and can be arbitrarily large for each fixed box.

## 1. There really is simultaneous minimization on each word

Use TILT's normalized positive tapes `F,G` with `H F=G H`, `H=[0,1;p,0]`. Lists here give **undoubled powers**, alternating from A to A, `A=[1,0;2,1]`, `B=[1,−2;0,1]`. On `0≤i<length(F), 0≤j<length(G)` put

    E_ij = K(F[:i]) K(G[:j]) − p K(F[1:i]) K(G[1:j]),

with half-open zero-based slices and the subtracted term zero if `ij=0`. K is the negative continuant of the **doubled** entries, `K(empty)=1`. Write `L=length(F)+length(G)−2=4ν`, the two terminal corners have value 1, all entries positive. At depth `s=i+j` let `h_s` be the minimum entry. A shuffle is any monotone unit-step route across this rectangle. It is not necessarily a physical retiming. At composites we use only the formal equations, defining cost by the switch count.

**Lemma.** On each antidiagonal at most two entries minimize, adjacent in case of equality. *Every* choice of one minimum at each depth gives a shuffle.

Choose a shuffle of minimum total sum with readings `d_s`. By [TILT §4](../z124/TILT.md),

    |d_s−d_{s−1}|<√p,           d_s² ≤ p+d_{s−1} d_{s+1}.            (1)

Only positivity, the adjacent determinant, doubled digits ≥2 and terminal 1's are used: at mixed steps the second inequality follows by swapping, and a rise of at least √p would persist to the end by either the mixed inequality or straight convexity. Reverse for a fall. At straight steps the second inequality is then **strict**, by convexity and `|d_{s−1}−d_{s+1}|<2√p`.

First go **one place** to the right of the path on each antidiagonal. With `d=d_s=E_ij` set

    a_s=E_{i+1,j−1},   U=E_{i+1,j},   V=E_{i,j−1},   d a_s=p+UV.

Whenever `a_s` exists, U is `d_{s+1}` or `a_{s+1}`, and V is `d_{s−1}` or `a_{s−1}`. These comparisons have no circular dependency: for the step from s to `s+1`, increasing j can make `a_s` depend on `a_{s+1}` but not vice versa, increasing i gives the reverse. Induction on this directed subgraph of a line, using (1), gives `a_s≥d_s` everywhere. Equality forces `U=d_{s+1}, V=d_{s−1}` and `2d>d_{s−1}+d_{s+1}`, the latter by (1) at equality and the strict bound on the difference. Thus the path entered by increasing j and leaves by increasing i: otherwise one of the two straight convexity inequalities through d with U or V contradicts this. So equality here is an actual tie on a flippable corner. The same applies on the left.

For **k places** to the right, `k≥2`, write `U_k=E_{i+k,j}`, `V_k=E_{i,j−k}`. Then

    d E_{i+k,j−k}=U_k V_k + p L_k R_k,

where `L_k,R_k≥k` are the two continuants of the `k−1` intervening doubled digits. Indeed in either axial recurrence the coefficient of the first neighbor in the k-th term is this intervening continuant (at least k by comparison with all twos). Multilinearity of the two-by-two determinant proves the identity from `d a_s−UV=p`. For `k√p≥d` this is strictly above `d²` by positivity. Otherwise convexity and the one-place result give

    U_k≥d+k(d_{s+1}−d)>0,    V_k≥d+k(d_{s−1}−d)>0.

With `b=d_{s+1}−d, c=d_{s−1}−d` the excess over `d²` is at least `k[d(b+c)+k(bc+p)]>0`, since the bracket at k=1 is nonnegative by (1) and `bc+p>0`. Reflect for the left side. This proves that the path is pointwise minimizing, with at most one alternative at a given depth. Ties cannot occur at consecutive depths: flipping one corner would make the next tied corner straight on another minimum-sum shuffle. All ties can therefore be chosen independently. ∎

## 2. Exchange across words

Work at a prime `p≡1 (4)`. Use all vertices `(u,z)` with `u>0`, `p∤u`, z a unit modulo `4u` congruent to 1 modulo 4. An odd-depth cut with `E_ij=2u` is oriented by exchanging the two tapes to have i odd. Take `x=E_{i−1,j}`, `y=E_{i,j−1}` in that order, including the boundary conventions of TILT (2). The state we need at depth s is

    (u,z),    z=ε x mod 4u,   mate w=ε y=p/z mod 4u,
    ε=(−1)^((s−1)/2),    z≡w≡1 mod 4.

Indeed `xy≡p mod 4u` by the adjacent determinant, `p∤u` by no-wrap, and the even-length continuants through `i−1,j` are alternating signs mod 4, with the twice-deleted product divisible by four. T denotes the terminal states `(u,1)` (not states with just the mate equal to 1).

Between `(u,z)` and `(v,Z)` use this symmetric test with `W=p/Z mod 4v`. A **red** edge asks for a positive `q≡3 mod 4` and sets `b=−q`; a **blue** edge asks for a positive `q≡1 mod 4` and sets `b=q`. Require

    q | u+v  or  q | p+4uv,
    (b mod 4u, b mod 4v) = (z,Z)  or  (w,W).                         (2)

These are the straight and crossed options, respectively, in the first line. Loops are allowed. The split cost is `u+v`, **half** TILT's label sum. The two integers are actual inventories, not generators. TILT (6) rescalings are themselves formal prefixes, so whenever used in a return they give ordinary walks, not extra graph moves.

A return of winding ν (either parity) with a shuffle gives an alternating walk of `2ν−1` edges, red first and last, from T to T. The edge from depth s is red for `s≡1 (4)`, blue for `s≡3 (4)`. Reversal keeps states because both ε and the neighbors mod `4u` change sign. Conversely **every** such walk gives a return, with precisely the listed odd-depth labels on a shuffle. To see the orientation, start with the digit `2u` and `x=1,y=p`. Apply TILT (7) forward: a first f step to q uses `q≡−x`, then a second f step reaches `2v` if `q|u+v`, and a g step reaches it if `q|p+4uv`. The new f neighbor is q after restoring i odd (swap tapes for the crossed case). Starting with g gives q as the new g neighbor. The other residue is automatic; all digits are positive even by TILT §3. Since ε changes sign, this gives exactly (2). At the final cut `x≡−1 mod 4u`; one more f step reaches 1 with both indices even, and TILT §1 closes the tapes. The walk need not be shortest in any directed geometric metric.

**Joint optimizer rule.** Fix ν, in particular the global odd minimum r. One may optionally restrict to words with `h_s≤2B` at **every odd s**, i.e. restrict vertices to `u≤B`. At each layer s keep the edges occurring at s in a full such walk, and among them mark all attaining the least price `λ_s`. For any chosen subset of layers, a single word attains their minima iff one can follow a walk with marked edges there. For consecutive layers this only requires a chain of marked edges with matching common vertices: arbitrary witnessing tails on the outside suffice. This tests matching of **residues**, not just numerical labels. Indeed the lemma of §1 realizes all of a word's minima simultaneously, so each actual simultaneous optimizer gives such a walk. Conversely replacing the exteriors gives a full walk, hence a word. Going to its pointwise minimum shuffle cannot improve a marked price by definition, or violate the optional bound. This proves both directions, including at ties and when both prefix contents are one. In particular any admissible proposed exchange between different optimizers lowering a price has to fail somewhere in (2) or in state matching. There is no assumption of a common optimizer.

## 3. Price pressure at the hypothetical first obstruction

Take `p≡1 mod 24` prime and suppose the **unrestricted** odd minimum `r>1`. In particular this covers a hypothetical hard prime failure of ES, even if Type I exits are not used in the proof. Consider any shuffle of any odd minimum word. Write `A=T₁=(1,1)`, and `D=(2,5)`, `E=(3,5)`, with the second coordinates modulo 8,12 respectively. At labels `u=1,2,3` the only other states are `T₂,T₃`. All mates coincide with their first residues here.

* Two consecutive T vertices are impossible. A red edge would pay Type II. At a blue edge the earlier vertex has `x≡−1`, hence can close to O in one step, and the later one can start afresh in one step. The two returns cost `(s+1)/4` and `(4r−s−1)/4`, both positive integers, so one is a cheaper odd return.
* Every red price is ≥3; price 3 means `A—D`. Every blue price is ≥4. Indeed `A—D` in blue needs a divisor `q≡5 mod 8` of `p+8` (the straight option 3 is impossible). But `3|p+8`. Multiplying by 3 if `3∤q` and dividing by 3 otherwise gives a divisor `7 mod 8`, a red `T₁—T₂` exit. Here the hard-prime congruence matters.
* A blue price 4 means `D—D` or `A—E`. Neither of these pairs can occur in **both** colors, even on different words. For `D—D` one would have factors `3,5 mod 8` of `p+16`; for `A—E` factors `7,5 mod 12` of `p+12`. The straight alternatives divide 4 and fail. In each case multiply the two factors after first dividing each by their gcd: the result divides the inventory, and is `−1` in the relevant modulus since unit squares are 1 there. This is a red `T₂—T₂` or `T₁—T₃` exit.

For **every three consecutive red edges and their two intervening blues** on one shuffle of such a minimum odd return, the floor 17 improves slightly:

    sum of the five prices ≥ 19.                                    (3)

Indeed three reds of price 3 are impossible: successive `A—D`'s must link by a blue `D—D`, as neither `A—A` nor `A—D` is blue on this walk. This would require both ends of the middle red to be D. For a sum ≤18 the only remaining price lists up to reversal are `(3,4,4,4,3)` and `(3,4,3,4,4)`. Taking successive differences from the initial half-label 1 or 2, the only positive half-label lists are respectively `(1,2,2,2,2,1)` and `(1,2,2,1,3,1)`. In the first, the 2's abutting the outside 1's are D and the two blue edges of price 4 force `D—D` on both colors. In the second the last three vertices require `A—E` on both colors. This proves (3). It is **not** a bound on the sum of five independently minimized prices.

**Forced exchange at three.** Set `r=3`, with split layers `1,3,5,7,9` corresponding to `1+9,3+7,5+5,7+3,9+1`. If `λ₅=3`, then

    λ₁=λ₃−1=3 attained jointly with λ₅
      iff  5 mod 8 occurs among divisors of p+16.                    (4)

More precisely the left side means one return has first three prices `3,4,3`. Indeed any adjacent price-3 reds need a blue `D—D`, exactly the divisor on the right. Conversely orient a middle optimizer so its layer-5 edge runs D (depth 5) to A (depth 7). Replace its prefix up to D by A—D (red, `q=3 | 1+2` straight), then the blue D—D loop, keeping its suffix from A by §2. By reversal the other three prices can be attained together too. In this case **all five independent minima are the trivial floors**, yet no word realizes even their three red minima simultaneously. This is an implication under the hypothetical failure, not an assertion that such a prime exists. It illustrates the problem with treating consecutive exchanges as a common optimization.

**When the low-price pattern is forced.** There is an input for this exchange independent of any optimizing word. Write S₅ for the states attainable from T by a red and then a blue edge. A red edge inside S₅ suffices for a three by §2. Here `E∈S₅` unconditionally via `A—D—E` with straight `q=3,5`. Suppose in addition there is a K4 representation `p=K(u,v,w,t)` in the undoubled-list notation here ([MINWIND §1](../z115/MINWIND.md)). Then **the full mate of T lies in S₅**:

    (m,p mod 4m) ∈ S₅   for every m>0 prime to p.                     (4a)

Indeed put `a=K(v,w,t)/2, b=K(u,v,w)/2`, `h=4vw−1`. The depth-four prefix lists `(a),(u,v,w)` have odd/odd label `4ab−ph=1` by the continuant determinant. Their axis continuants are units at p: `K(u,v,w)<p` and its nonempty shorter prefix values are smaller; also `2a<p`. Both tapes through this cut have a positive rectangle by TILT §1. A g step with digit `2m+y` (y the even g neighbor) gives label `2m` with new g neighbor 1. This proves (4a), in particular `A∈S₅`. This is an algebraic use of the *opposite* portal, not an O visit of cost one: take f first, then three g steps and the final g step, so the blue edge is straight with `q=1` from a state with mate 1.

Two consequences at a prescribed prime `1 mod 24` with K4:

* A divisor `5 mod 8` of `p+16` gives a three by `A—D—D` to one end and (4a) to A at the other. Thus either Type II already holds, or **r=3 and all five individual prices are the floors in (4)**, with the nonalignment proved above. In particular this applies at `p≡4 mod 5`, using 5 itself. The divisor without K4 already supplies an even donor by [COST §§1–2](../z123/COST.md); the conclusion here is odd and about the entire optimizer vector under a II miss.
* Likewise `q≡7 mod 12, q≡−1 mod 4m, q|p+12m` for any m in (4a) gives a three: join E to that state by the mate selector. Therefore if `r>3`, the **whole family** must miss. In particular every prime factor of `p+12` is `1 mod 4`: residue 7 mod 12 gives the test at `m=1` and 11 gives II via `T₁—T₃`. These conditions do not force K4 or a one.

## 4. A unit three with no formal one, and incompatible exact optimizer sets

At `N=4545` there is a formal pair

    F=(2,1,3,5,27,24,658),   G=rev F.

Direct multiplication gives `H F=G H` with N in H, and **every** rectangle entry is positive and coprime to N. Its pointwise profile is

    1,4,7,38,13,8,11,8,13,38,7,4,1.

Another symmetric example is `(1,3,7,1,1,10,1241)` with its reverse. An asymmetric one is `(1,2,11,2,3,9,1147),(1301,1,4,10,1,27,1)`. This strengthens the [EISEN §9](../z114/EISEN.md) obstruction: **an entirely unit odd input at three does not imply a cheaper odd formal output even if the output need not be unit**. By EISEN §6 the latter would be a formal one, hence `4Dab=N+(a+b)/c` in positive integers. There is none. For the short check order `a≤b`: `(4D−1)ab≤N+1` by `a+b≤ab+1`; enumerate `ab≤(N+1)/3` and `N<4Dab≤N+a+b` and test divisibility. This does not obstruct ES or the change of type; e.g. `4·148·14·17=31N+1` and `14+17=31` pay the Type I-shaped identity with denominators `2072,2516,160093080`.

**Full finite bound.** There are **70** ordered unit pairs of winding three. To obtain all of them, use (1) with N; enumerate both tapes of the first six steps allowing every change of absolute size at most `⌊√(N−1)⌋`. Start at `(d,x,y,z)=(1,0,0,−N)`, with z the diagonal neighbor here, and try every positive even digit b giving `d'=bd−x` or `bd−y` positive within the stated bound. This is finite, `b≤(d+⌊√(N−1)⌋+x)/d` on f, similarly on g. Keep unit labels. By reversal every needed other half occurs on this list too. Join at equal d, matching i and j parities, opposite neighbors mod `2d` by TILT (3); compute the two middle digits by addition and division. Taking a set removes duplicates from shuffling. The algebra of that join works at composite N; the code rechecks the matrix equation and *all* rectangle entries directly on every output. In fact units on one complete shuffle already force the whole rectangle to be unit since `E_ij ≡ K(F[:i]) K(G[:j]) mod N` and every i and every j occurs.

**Unit-only optimizer sets.** In the author's depth-six join engine with `|Δ|≤67`, the 340 distinct half word/state records occupy 202 residue states. The five minimum **doubled** prices are `(30,46,16,46,30)`. Grouping all ordered pairs by the exact set of attained minima gives

| layers attained | none | 1 only | 3,5,7 | 9 only |
|---|---:|---:|---:|---:|
| pairs | 46 | 4 | 16 | 4 |

All 32 depth-five exteriors at the middle optimizers have both TILT contents `g=h=1` after orientation. No unit pair attains the minima of layers 1 and 3 together, nor of 7 and 9. This table is for the **unit** family: at composite N replacement by a nonunit return need not preserve its secondary minimum. In fact without the unit filter all five doubled minima are **6**. At depth 3 the label 2 would complete a formal one by the terminal residue test, and similarly for depth 9. Two labels 2 in the middle would give red `T₁—T₁`, again impossible (equivalently q would divide 2 or the prime 4549). Only the T residues, the one-step closure and the red test (2) at the indicated **unit** labels are used here, valid by TILT §§1,3 with `gcd(N,ac)=1`. Neither prime no-wrap nor the joint optimizer rule of §2 is being invoked at 4545. The obstruction concerns odd outputs only: Opus B's independent DFS also finds 2897 formal twos, 8 all-unit. The profile of

    (1,1,1,4,40,1,1,1,1,163,1), (1724,819,1138)

has doubled prices `6,6,6,10,8`; use reversal too. No common optimizer for all five is possible, since the first and last two equalities force both middle labels to be 2. The finite counts and witnesses use

```sh
(ulimit -v 680000; timeout 12 uv run --offline --no-project python -B scripts/z126_min.py)
```

## 5. Even the whole restricted optimum can sit on a single short profile

The composite example leaves open whether a **prime** and the full set of small residues force an exit. Here is a different control, at hard primes. The only restriction is `h_s≤2B` for all odd s on each candidate word. There is *no* bound on its even-depth labels, its digits or the divisors tested in (2). Call this the B-box. In particular every unrestricted minimum that meets this bound is admitted. At the primes below it contains **no** global optimizer. The root cause is the bounded-window obstruction under Dickson: without a single engineered factorization, projection to parameter 1 would forbid every return in the box.

**Theorem (conditional on Dickson).** For every integer `B≥3` there are infinitely many primes `p≡1 (840)` with all of the following properties:

1. The minimum over **all nonempty** returns in the B-box is three. Every shuffle at this winding with odd-depth labels in the box has half-label list

       (1,2,3,3,2,1).                                                (5)

   Thus all five minima `(3,5,6,5,3)` are attained on **every** minimizing word. There is an attaining word with both TILT contents one at each of its two middle exteriors.
2. There is no `1+1` hit even if the second side uses any independent label through the box. All seven ET chart searches with period `≤B` ([WILD_ES §6](../z78/WILD_ES.md)) and all three windows `X,Y,S` at every `k≡3 mod 4`, `k≤B`, miss. Here and below a window tests the existence of opposite positive divisors modulo k of its indicated inventory:

       pX=p(p+k)/4,     Y=(pk+1)/4,     pS=p(k+1)/4.

   These tests cover both types at those first denominators (`X,pY,pS`, respectively; [PIVOT §5](../z121/PIVOT.md)).
3. Nevertheless ★ holds outside the box via the triple `(u,B,C)=(1,Z,(L₀+1)/4)` of §5.1 in the notation of FRONTIER §2.1, so unrestricted winding one holds by EISEN §6.

**Variant.** One can also get arbitrarily large exact odd minima in this restricted problem. For any prime `n≡1 (4)` with `4n+1` prime, `B≥n`, the same conclusions 2–3 hold and conclusion 1 is replaced by: the box minimum is `(n+1)/2`, with the **only** profiles `(1,n,n−1,…,2,1)` and its reverse. Both occur; the first and last split optimizers are disjoint. Dickson gives arbitrarily large such n by the two forms `4t+1,16t+5`. Again, no growth rate for B versus p is asserted.

### 5.1. Prime program

Use `n=9` in the main case, and the indicated prime n in the variant. Put `J=4n+1` (prime in both) and `R=2n+1`. Arrange

    p = J Q Q′ − 4n,     Q,Q′ distinct large primes ≡R mod 4n,
    p≡1 mod M,
    p+4m = (1+4m) C_m,   C_m prime,    1≤m≤B², m≠n.                 (6)

Here `M` is divisible by 840, every integer through B, `4m(1+4m)` for `m≤B²` and `k(k+1)` for every indicated k. Thus `C_m≡1 mod 4m`. Also require `(p+k)/(k+1)` and `(pk+1)/(k+1)` prime for those k. Each is 1 mod k, so the divisor residues of each inventory there reduce to divisors of `(k+1)/4`, too small even in pairs. The seven-chart misses use exactly the square-unit exclusion in WILD_ES §6. The congruence `p≡−1 mod L₀` at a further large prime `L₀≡3 (4)` gives ★ via `p+1=L₀ Z`, `p=4·((L₀+1)/4)·Z−1−Z`.

For admissibility take `M` a sufficiently high power of the product of primes through `100+10B²`, so the cutoff exceeds the sum of degrees of all required forms, including the additions in §6. First choose Q by Dirichlet large compared with M, `Q≡R mod 4n`. Then choose `L₀` sufficiently large compared with Q and M. In Q′ impose `Q′≡Q⁻¹ mod M` and the single class modulo `L₀` giving `p≡−1`. This gives (6)'s congruences since `R²≡1 mod 4n`. Apply Dickson to Q′ and the indicated linear functions (including p) of the progression parameter. All are integral with positive leading coefficients. At primes dividing M they take unit values, using sufficiently many powers before division. At Q, `p=−4n` gives nonzero values modulo Q in all forms involving p: `m=n` was excluded and the k's are odd. At `L₀`, `p=−1` also works and the imposed Q′ is nonzero. Elsewhere no polynomial vanishes identically since the linear coefficients are units there (all primes dividing any k are in M), and the degree bound applies. Repeated polynomials may be omitted. This proves admissibility.

### 5.2. A specialization with exactly one exceptional product

In the entire B-box, the congruence data of every state in (2) are the same as at parameter 1. The straight edges are unchanged. At `m=uv≠n` erase any factor `C_m` from a crossed q; what remains divides `1+4m` with exactly the same residues mod `4u,4v`. At `uv=n` the divisors of `JQQ′` have just residues 1 and R mod `4n`. The former also project to parameter 1. Call the latter *exceptional*. The distinction can be made on individual choices in (2), even if some edges have other realizations. Since u and v divide odd n, `R≡2u+1 mod 4u`, and similarly at v. The exception has `q≡R≡3 mod 4`, hence occurs only at `s≡1 mod 4` (red, ε=+1 before and −1 afterwards). In particular `n≡1 mod 4` in the variant makes `s=2n−1` red for the reversed profile. In **forward** TILT readings the effect is:

    before: d=2u,   x≡y≡d−1 mod 2d;
    after:  D=2v,   x≡y≡D+1 mod 2D.                                (7)

Indeed the first congruence uses `−q` and the second q, and both are self-inverse at the relevant moduli. Reversing the walk interchanges the roles. All this preserves the *actual* inventories, not just character parity: the assertions about ordinary edges are projections, not claims that one can use all such divisors at a general p.

Under parameter 1 start at `d=1,x=y=0` and take the ordinary steps. Every new label increases strictly, and its two neighbors are strictly less than the label. Indeed a step f with even digit b takes `d′=bd−x>d` and has neighbors `d,(1+d′ y)/d<d′`; similarly on g. In particular a return must use an exceptional transition. Immediately before the first one the two actual neighbors in the projected walk must equal `d−1`. This forces the entire projected prefix to be unit powers: the preceding label is `d−1`, the used digit must be 2 since its old neighbor was below `d−1`, and the two old neighbors are `d−2` by the rule just given. Induct. Hence the first exception starts at depth `2u−1`, with half-labels `1,2,…,u` up to it. The reversed statement holds at the last exception. Projection only requires the states modulo twice the label; (2) permits each new edge to be taken from *any* representative by adjusting the digits.

**No second exception at the asserted costs.** Let `L=4ν` be the total number of switches. Suppose first `n=9`, `L≤12`. The first exceptional product must be `1·9` or `3·3`, since starting at 9 would take depth 17. Suppose `1·9` first. The ordinary segment before a second exception starts at `D=18`; it has length `t≤6` (first exception ends at depth 3 and the next must start by 9). For the prime-n variant, `L≤2n+2` and a first exception `n·1` would already leave room only for the final switch. Thus for two exceptions the first must be `1·n`, `D=2n`, `t≤2n−4`.

In either `1·n` case start the ordinary segment at parameter 1 with `d=D,x=y=D+1` and diagonal neighbor `D+2`. These need not be based-prefix values: the two updates and congruence rule work from this representative since `xy−d(D+2)=1`, and the ordinary segment only has to reproduce the states. For j steps through `t≤D−2` one has

    d≥D−j,     max(x/d,y/d)≤1+1/(D−j).

In fact `d′/d≥1−1/(D−j)`, the new ratios are `d/d′` and `y/d+1/(dd′)` for f, and similarly for g. So the bound follows by induction. If (7)'s first condition holds at the end, both neighbors are exactly `d−1` by this bound. Back up one step: the preceding label is `a=d−1` and its first neighbor `ba−d=(b−1)a−1` on an f step. The ratio bound forces `b=2`, then both neighbors there are `a−1`. Iterating contradicts the initial `D+1`. This also excludes `t=0`.

For `n=9` the remaining first exception `3·3` ends at depth 7. A second exception could only start by 9, so the same argument applies with `D=6,t≤2`. Thus **only one** exceptional transition is possible at these costs. Its forced length is `L=(2u−1)+2+(2v−1)=2(u+v)`, giving just the stated profiles. They are attained: use f-only prefixes of `2u−1,2v−1` unit powers on each side before any exchange, and join via the crossed `q=Q` of TILT (7). Indeed the labels are `2u,2v`, first neighbors `2u−1,2v−1`. For (5) these prefixes both have both contents one. By §1 the pointwise minimum profile of any word admitted by such a shuffle is itself admitted, completing the proof. ∎

## 6. At three, even releasing the factors at the selected bridge labels

**Strengthening (conditional on Schinzel H).** In the main case of §5 one can simultaneously require that all three windows there miss at **every `3 mod 4` intervening q of every B-box shuffle of winding three**, including q unbounded with the prime. The restriction on the shuffle is only at odd depths; q is the even-depth label actually used between them. The assertion includes all selectors, not just the smaller factor. It does *not* cover arbitrary off-shuffle cells or unreduced traces.

By (5), (7) the middle q belongs to `Q,37Q,Q′,37Q′`. At either outside red edge the half-labels are `1,2` in one order; projection to 1 gives the forward or backward unit string with q residue 3 mod 8. The possibilities are 3 and `K₀=(p+8)/3=3 C₂`, by `p+8=9 C₂`. The two blue edges have no `3 mod 4` q.

We impose a few more prime values in §5.1. For `k=K₀` require S, X, Y prime:

    (p+11)/12,    (p+2)/3,    (p²+8p+3)/12.                        (8)

For each of the four middle k require the odd parts of `S,X,Y` prime. Choose `Q≡3 mod 64` as well as `Q≡19 mod 36`, so `Q′≡43 mod 64`. The valuations of the three integers at 2 for a common k coincide, and are ≤2, by `p≡1 mod 64` and these four residues for k. For all odd primes `l|M` choose Q a unit avoiding `−1,−37,−1/37` modulo l where defined. This keeps all four S and hence all X,Y nonzero there, also at 37. There is room already at 5, and Q≡1 mod 3 works as prescribed. Use Dickson first on Q and the odd parts of `S_Q,S_{37Q}` in this progression: admitted at the fixed small primes, and outside M at most three excluded residues. In particular Q can be as large as needed in §5.1.

In the second progression for Q′ include (8) and the remaining additional forms divided by the fixed powers of two. At primes of M the local checks above apply and (8) all specialize to 1 at `p=1`. At Q the fixed k's divisible by Q have `X≡−9, Y≡1/4`; for k involving Q′ the variable k is free modulo Q, `p≡−36`, and no polynomial vanishes identically. None of (8) vanishes at `p=−36`. At `L₀` the k's are `Q,37Q,35/(37Q),35/Q` modulo `L₀`, all different from ±1 for sufficiently large `L₀`, and (8) is nonzero at `p=−1`. All remaining local tests follow by the same degree bound; for special X with variable k the constant term before division by its dyadic part is −9 in the Q′ variable, and for Y it is `1/4`. The quadratic in (8) has nonsquare discriminant, and for the variable middle `k=aQ′`, `a=1,37`, the Y discriminant before division in `4Y=37Qa(Q′)²−36aQ′+1` is negative for large Q. All other added forms are nonconstant linear in the second stage, except S at the fixed k's already handled. Affine change to the progression preserves irreducibility over the rationals. This checks Schinzel H's hypotheses (integer coefficients after taking M sufficiently divisible).

Finally verify the window misses. At each middle k, the residues of `p,S,X,Y` are `−36,1/4,−9,1/4`. Each of S,X,Y is `2^a` times one prime, `0≤a≤2`. Opposite divisors would give −1 as a ratio with these fixed rational residues for the prime factors, including p when permitted. For Y all are positive. For pS the valuation at 3 forces the exponent of p to vanish. For pX it forces the exponents of p and the odd prime of X to sum to zero, giving a positive sign again. These contradictions over the rationals suffice modulo k: for these ratios and those at K₀ the absolute sum of the signed numerator and positive denominator after reduction is at most 2303 (Opus C §1), and `Q,Q′,K₀>2303` can be imposed. All rational residues in these tests are units also modulo `37Q,37Q′,K₀=3C₂` (the last test uses only dyadic ratios). At K₀, `p≡−8` and `S,X,Y≡1/4,−2,1/4`. For pS the only negative candidates are `−8` times `1,4,1/4` and their reciprocals, none −1. For pX a negative ratio uses just one of −8,−2 to exponent ±1; for Y the sign is positive. Thus even both moving outside options and all four middle options miss. ∎

## 7. Remaining gap

**Conditional on Dickson (§5):** the winning ★ cannot be recovered by exchanging **only** exterior prefixes with odd-depth labels still in the box, despite having all five optima aligned in (5). This is the bounded-window root cause, with the single exceptional product `JQQ′` permitting returns where full specialization to 1 would forbid them all. **Assessment:** unithood of every cut alone cannot substitute for prime input (§4); a box bound independent of p, even with those unbounded bridge windows under Schinzel H (§6), is insufficient in this test. No exclusion here applies when `B` already contains all global minimizers, for instance the `O(r√p)` full search from TILT §4; the construction can make p arbitrarily large compared with B.

A sharper next test at a putative global three: at a layer with `λ₅=3`, one exterior realizes the depth-five state A, the other D. Whenever `p+16` has a divisor `5 mod 8`, (4) **replaces the entire D exterior** by two fixed-price edges. One must still exploit the A exterior, not force the five prices onto one walk: that would contradict (3). Look for a Type I transfer on the A approaches, including the content-one case. In the complementary direction (5) and §6 show, conditionally on Schinzel H, that even a *common* optimizer need not pay at any of the three windows of any of its `3 mod 4` bridge labels. An exchange that detects escape from the box would have to involve states outside the family of optimized walks, or a new arithmetic test away from its bridge labels. I do not have such a supply theorem at a prescribed prime.
