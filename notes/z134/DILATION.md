# DILATION — what varying the whole tag product buys

## §0

Result: At a prescribed sufficiently large hard prime, **conditional on a supplied DIRECT §6 (KIT) bank and the TENSOR §9 inputs**, the thin law with `Y^.0015<P≤Y^.002` gives some bank label `M≡−1 mod y` except on absolute incidence mass `≤n^{−δ+o(1)}` at per-P multiplicity `I(P,y)≤n^{.998−δ}`, `0<δ<.998`. In the **thick** range the union over all Type II receivers with `ω(m)≥J` and `m≤2YU` has `Y exp(−J log J+O(J))` distinct strict arrivals (upper bound §2, matching lower bound §3). The upper bound extends with changed exponent to `m≤Y exp(βJ log J+O(J))`, `0≤β<1`. Neither count covers Type I receivers.

Label: **PROVED relative to** Dirichlet GRH, its prime character estimate, PNT, Mertens, Brun–Titchmarsh, linear sieve, CRT, Erdős–Turán, reciprocity, Stirling, Hölder and [CHARGE](../z129/CHARGE.md) §3 for §§1–3 and §4's incidence estimate (the upper bound §2 is elementary relative to PNT/Mertens). **CONDITIONAL** for §4's application to a supplied bank and §5's high-multiplicity alternative: additionally [DIRECT](../z133/DIRECT.md) §§6–6.2 and [TENSOR](../z133/TENSOR.md) §9, [SPLICE](../z133/SPLICE.md) §7.1 with its [BACKBANK](../z133/BACKBANK.md) §§9–11 inputs, including their Dedekind ERH, uniform Hecke explicit-formula, Kummer and Kneser inputs. Internal references at `2585d112f`; GRH verification reports as there, unrefereed. No Hughes input given the bank. No effective onset, priority claim or external verification.

Provenance and comparison: §3 adapts [CUT](../z132/CUT.md) §2 and [PINCH](../z133/PINCH.md) §§5,5.1, reproducing the needed arguments. DIRECT §6 (9) already gives the same bridge on its fixed `P₀=n^{o(1)}` law at cutoff `n^{1−δ}`, and SPLICE §5 gives the same two size thresholds for the veto in (10). The change here is the **per-P** cutoff `n^{.998−δ}` with power-sized variable P, plus (5) and (6), not a stronger join.

Scope: Two different earlier laws. The sharp count applies at PINCH's super-polylogarithmic scales, the bank test at `Y=(log p)^2000` with **fewer, larger tags**. The collision veto is not removed there. No unconditional existence of the bank, two-step join, third move or payment.

Review: Independent hostile cross-lab Opus [ACCEPT-WITH-FIXES](../../data/z134/xreview/REVIEW_DILATION_OPUS.md) (`f23f373b5`, link resolves on integration) on `df62f52e1`. Checked §§1–5 by hand including the launch, sieve, moments, Gram and veto arguments; checked TENSOR §9, DIRECT §§6–6.2, SPLICE §§1–2,7.1 and PINCH §§1,5,5.1 as interfaces at `2585d112f`. Scratch replays: (1) on 889 lifts, reduction on 2,644 raw lifts, 673 bridges, 233 openings and combinatorial/sign checks. Not a check of minimality, CHARGE §3, inherited bank or Hecke proofs, GRH/ERH, bank existence, onset or priority. Scope and presentation fixes not separately re-audited.

Triage: NULL (partial join and scope of the density loss).

STATUS delta: none.

## 1. Exit and laws

Fix a sufficiently large prime `p mod 840 ∈ {1,121,169,289,361,529}`. At a direct `0<k<p`, `k≡3 mod 4`, `x=(p+k)/4`, minimize over **both** `T=1,p`, all `G|x`, all positive u with `k|T+4Gu²`. Credit `Gd`, debt `y=u/d`, `d=(u,x/G)`. One strict whole drop means a smaller such minimum at a new level with an exhibited minimizer crediting a multiple of the entire preceding debt. Earlier credits and denominators may be released. Put `v=x/(Gd)`. In Type II (`T=p`) the equations include

    k h=v+d y²,   m=4Gdh−1,   m v=p h+d y²,   m | 4pG h²+y².       (1)

Indeed multiply by v and use `4x≡p mod k`, then substitute. Debt one pays: at `y=1` the denominators are `x,pGdh,pGvh`. In particular for `4g|b`, `X<b<2X`, `X=(log p)^1000`, `g=1,2`, a divisor `M≡−1 mod b` of `p+b²/(4g)` pays by taking `k=(p+b²/(4g))/M`, `G=g,u=b/(4g)` (here assume `k<p`; automatic by size and `M≥b−1`). Indeed `x=k(M+1)/4−g u²`. Our hit below is **not** this hit.

For a bridge fix one KIT bank of the [DIRECT](../z133/DIRECT.md) §6 variant, using `4g|b` as in KIT. It has n primes at b and its own common small tags. Its labels are DIRECT (8), using an odd subset of bank primes and an even subset of variable bank tags, times the fixed part. Each label M from DIRECT (8) divides `b²+4pg` and satisfies `M≡−1 mod 4g`, `log M=o(log p)`. At a **different**, odd `y>b`, one such `M≡−1 mod y` lets us append a strict arrow `y→b`: use `H=(M+1)/4`, level `(p+4H²b²/g)/M`, `G=g,u=(H/g)b`. Then `x=H V`, `M V=p+(H/g)b²`, `(V,b)=1`, credit H, and CHARGE §3 locks the minimum b. The level is direct by size and residues. This application uses a single label, not separate choices in projections.

Write `L=log p, t=log L, λ=log Y`. Two choices:

* **Thick tag count**: `10¹² t log t ≤ λ ≤ L^.01`, `J=2⌊.00005 λ/log λ⌋`, `Z=λ⁵`. This J is [PINCH](../z133/PINCH.md) §1's.
* **Thin tag count**: `Y=X²`, `w=log log X`, `J=2⌈w^1.16/2⌉`, `Z=exp(w^1.1)`, `a=w^1.2`, `n=⌈exp(a)⌉`.

Throughout take `U=exp(.001J)`. Choose `g₀=1` or 2 and a pool of primes `r≡3 mod 8` split for `−pg₀` in

    Y^(.0015/J) < r ≤ Y^(.002/J).                                 (2)

Use the **whole split subpool** for whichever choice has larger reciprocal sum. Its sum `A` is bounded above and below by positive constants by fixed-class Mertens since `(2/r)=−1`. For the thin count, §5 optionally deletes some tag products and prescribes one bit on q. Let P range over unordered products of J distinct pool members. Take primes q with

    Y U < Pq ≤ 2Y U,   q≡7 mod 8,     Pq | F(y)=y²+4pg₀,
    Y<y≤2Y,     y free of prime factors ≤Z.                         (3)

In the thin case we may further avoid **any prescribed ≤16 primes** in `(Z,n^55]` in y. Require that for `H′=(Pq+1)/4` there is some prime

    L⁸<s≤L¹⁶,    s≡3 mod 8,    s|p+4(H′)²,    (H′,(s+1)/4)=1.     (4)

Count each `(P,q,y)` once, with equal weights, not each s. This gives `(1,H′)→(H′,y)` in (credit, minimum debt). Indeed use the levels `(p+4(H′)²)/s` and `(p+4(H′)² y²/g₀)/(Pq)`, coefficients 1 and `g₀` respectively and roots `H′,(H′/g₀)y`. The second verification is the preceding bridge calculation, using `Pq≡7 mod 8`; the first uses `s x₀=p(s+1)/4+(H′)²`. Both are direct, `H′>4y` eventually, and the two left sides of CHARGE §3 (2) are `p^o(1)` against levels `p^{1−o(1)}`. Distinct debts force distinct levels, also after appending the bank.

## 2. A normalization that does not spread the arrival

In the thick range let `𝒟` be the set of distinct `y∈(Y,2Y]` reached by **any** one strict whole transfer with Type II receiver, `m≤2YU` in (1) and `ω(m)≥J`. No restriction on the preceding lift beyond the transfer definition. We have

    |𝒟| = Y exp(−J log J+O(J)).                                    (5)

For the upper bound we need not check either minimum. Strictness implies `Gd>y` and hence `m>4Y−1`. For each m there are at most `τ((m+1)/4)²` triples `(G,d,h)` and each allows at most `2^ω(m)` y: the last congruence of (1) is a unit square-root test since `m<p` and `(m,2Gh)=1`, and the interval is shorter than m. In particular no collision cap or density assumption at a **fixed** g was used.

This applies also if `x=G d v, k h=v+d B²` are initially written with a raw B, and one then divides out a gcd and removes squares in G. Namely write `G=G₀ c²`, `G₀` squarefree and `e=(B,c v)`. Replacing the coefficient by `G₀` and the root by `c d B` gives

    d′=c d e,   v′=c v/e,    y=B/e,    h′=c h/e,    4G₀ d′ h′−1=m.

Here `e|c h` by multiplying the raw equation by c and using `(e,k)=1` since `e|x`. Thus the label survives. Taking `c=1` in the same calculation with G unchanged covers plain gcd reduction. **Apply the bound to the lift claiming the strict credit**: a square removal need not keep that credit, nor must an unrelated minimizer at the level keep m. A raw dyad much larger than the reduced one is not covered if `m>2YU` after reduction.

By the elementary maximal-order divisor bound `τ((m+1)/4)²≤exp(O(J))`. To count even arbitrary tag selections, put `σ=1+1/log λ`. Then

    ∑_{m≤2YU, ω(m)≥J} 2^ω(m)
        ≤ (2YU)^σ J^(−J) ∏_{r prime}(1+2J/(r^σ−1))
        ≤ Y exp(−J log J+O(J)).

Through `√λ` the log of the product is `O(√λ log J)`; above it `∑ r^(−σ)=O(1)` by PNT upper bounds and the substitution `u=log r/log λ` in the partial summation integral. Also `λ/log λ=O(J)`. This proves the upper bound. The same proof for `m≤Y exp(β J log J+CJ)`, fixed `0≤β<1`, `C>0`, gives `Y exp(−(1−β)J log J+O_C(J))` as an upper bound: still `log m=O(λ)`, so the divisor and `σ−1` costs stay `O_C(J)` in the log. Thus even a root reduction that gains a fixed power of Y smaller than `.0001` in the ratio of label to debt cannot restore density `Y^{−o(1)}` in this range.

A tall-label qualification: suppose instead merely that m has at least J distinct prime factors, some J of which have product `≤Y` (as for any P here), allowing arbitrary size for m itself. If `min(Gh,Gd,dh)≤E`, there are at most

    O(E log(2E)) Y exp(−J log J+O(J))                              (6)

possible y. Indeed, fixing the corresponding small pair, at each of those primes impose respectively divisibility of `4pGh²+y²`, `p+4Gd² y²`, or `ph+d y²`, all by (1) and `4Gdh≡1 mod m`. Each gives at most two roots there. Count multiples of the root classes for each squarefree product `R≤Y` of J primes at cost `≤2Y·2^J/R`. Sum with `1/R≤Y^{σ−1}/R^σ` using the same Euler product. This last result is not a bound for unrestricted large changes of **all** the parameters.

## 3. Incidences and the matching lower bound

In either range the number W of triples (3)–(4) satisfies

    W ≥ Y exp(−J log J−O(J)).                                      (7)

We detail the variations on CUT §2 and PINCH §5, in particular since `P` can substantially exceed every opening s. For now take all products; the same proof permits §5's restricted products and sign. The smallest tag is `≥λ^14`, and the largest is `<L` eventually in both ranges. The product satisfies `Y^.0015<P≤Y^.002`. Thus `Q=YU/P≥Y^.998`. At a fixed P use primes `Q<q≤2Q` split for `−pg₀` in the indicated 8-class. They number `≫Q/λ`, and their unit classes mod P and separately modulo odd `D≤L³²` are relatively uniform (when using §5's sign, see below). This follows by the Dirichlet GRH log-weighted prime error `O(√Q L²)` per class and partial summation, since `P+L³²≤2Y^.016`, and p is outside all test moduli.

A positive fraction pass (4). In its s-range use primes in the stated class split for `−p`, with `∑_{r|(s+1)/4, r prime}1/(r−1)` bounded by a sufficiently large constant. Their reciprocal sum is `≫1`: GRH on dyads gives this without the bound, and the mean sum is bounded by Brun–Titchmarsh for `r≤√s` (sum `O(∑1/(r−1)²)`), trivially for larger r. For each s choose a unit orientation `Pq≡−1±2√(−p) mod s`; no s divides P. At each prime of `(s+1)/4` not in P omit `Pq≡−1` there; those dividing P are harmless. These tests give probability `≫1/s`, and distinct s have joint upper bound `O(1/(ss′))` using just orientations. Apply Cauchy. With §5's extra bit `(f_*/q)=1`, the pool is first cut in half up to relative `o(1)` by independent twists at 8, the odd squarefree `f_*>1`, and p. For the s tests remove s with `(s(s+1),f_*)>1`. Here all primes of `f_*` exceed Z and `f_*≤exp(.01J)=L^o(1)` in this use. The reciprocal cost is `o(1)` by BT on dyads, summing `O(1/(r−1))` over primes of `f_*`; thus the tests are coprime to this twist. For P projection it suffices to drop the sign, costing a bounded factor in pointwise upper bounds.

For the roots, test divisibility of y by each squarefree `d≤Z^10` on the odd sieve primes not dividing P (omit q, which exceeds the level), and separately the ≤16 extra primes. Shared factors with P forbid the event. In `y=1+2j` coordinates use the one class of odd multiples of d, writing `y=v_d+2d i`. For each q put uniform mass on all `2^(J+1)` CRT root choices for i modulo `Pq`. At each positive frequency `b≤exp(.03J)` their absolute coefficient is bounded by

    ∏_{r|P prime} |cos(2π b z_r (2d q P/r)⁻¹/r)|,

with `z_r` a root of F at r, inverses at r; drop the q factor. At most `o(J)` tags divide b. Averaging over the full q pool before (4), the independent uniform unit model on P bounds the mean up to a constant by `2^{−(J−o(J))/2}` by the second moment of cosine. Markov at `exp(−.1J)`, union over b and the `exp(o(J))` tests d, and Erdős–Turán give discrepancy `O(exp(−.03J))` simultaneously except on `o(1)` of the pool. This costs a negligible fraction before the positive-proportion launch restriction. The interval for i has normalized length `Y/(2dPq)` below one; thus the rooted count at d is `2^(J+1)` times this length up to `O(2^J exp(−.03J))`. The dimension-one lower linear sieve at level `Z^10` with densities `1/r` gives `≫2^J/(U log Z)` rough roots per retained q by Mertens; the total sieve error is negligible since `log Z=o(J)`. Each of the ≤16 extra primes ℓ can far exceed `exp(.03J)`, but the discrepancy at the single multiplier `d=ℓ` gives the needed **upper** bound `2^{J+1}(Y/(2ℓPq)+O(exp(−.03J)))=o(2^J/(U log Z))`, since `ℓ>Z` and `U=exp(.001J)` (as in PINCH §5.1 and DIRECT §6.2 (10)). Here also `log λ=o(J)`.

Consequently each P supplies `≫Y 2^J/(P λ log Z)` triples. The sum of `1/P` over products is `(1−o(1))A^J/J!`: independent reciprocal-weighted draws repeat with probability `O(J²/(A min r))=o(1)`. It suffices to keep a proportion `1−o(1)` in this weight. This proves (7).

For **both ranges** let `T(y)` count all pool primes dividing `F(y)`. At every integer `1≤j≤500J` we have

    ∑_{Y<y≤2Y} binom(T(y),j) ≤ 2Y (2A)^j/j!.                      (8)

Indeed each j-product is ≤Y and each has `2^j` root classes. Now pass to distinct y in the **thick** range. Each P has `O(L/λ)` possible q at a fixed y by size. On `T(y)≥2J`, use `binom(T,J)≤4^J binom(T,2J)`; (8) bounds the total incidences there by `Y exp(−2J log J+O(J))` since `t=O(J)`. Else the multiplicity is `≤exp(O(J))`. Thus (7) proves the matching lower bound in (5) with no assumption that the collision alternative fails. It even supplies rough debts using one common g₀.

## 4. A full-group test with power-sized progression products

In the **thin** range, fix any set `𝓔` of at most `Y n^{−1+o(1)}` integers in `(Y,2Y]`, allowed to depend on all data. Write `I(P,y)` for the number of q counted at this pair. Then for fixed `0<δ<.998` the uniform triple law of §3 satisfies

    Pr[y∈𝓔, I(P,y)≤n^(.998−δ)] ≤ n^{−δ+o(1)}.                       (9)

In particular the cutoff is **per P**, not an assumed bound on total multiplicity at y. This step uses no coverage or Hecke hypothesis.

**Proof.** With `T=T(y)` from §3, summing over `𝓔`,

    ∑ binom(T,J) ≤ |𝓔|^(499/500) (∑_{Y<y≤2Y} T(y)^(500J))^(1/500)
                  ≤ Y n^{−.998+o(1)}.

For the second inequality use `T^k=∑_{j=1}^k j! S(k,j) binom(T,j)` with `S(k,j)` Stirling numbers of the second kind. Bound `j! S(k,j)≤j^k` and apply (8) at `k=500J` and below: `O(k log k)=o(a)`. Multiply by the cutoff, then divide by (7), which here is `≥Y n^{−o(1)}`. This proves (9). The 500th moment of the **number of tag choices**, not of the q-count, is available because every product of 500 of the size budgets in (2) is still ≤Y. This is the reason for using variable tags rather than comparing one progression to ambient exceptions.

**Bank specialization.** Use DIRECT §6's destination and choose the ≤16 excluded primes of y in (3) to be its `ℰ`. For any one such supplied bank, the miss of **any unit** by its labels is contained in an ambient `𝓔` as above on these rough y. Indeed TENSOR §9 works on the whole rough interval, before weighting: off `≤Y n^{−1+o(1)}` integers it supplies a translate of the odd reserve image modulo a divisor `d_*≤n^55` with the whole inverse image covered by odd bank subsets. DIRECT §§6.1–6.2's even tag correction covers each unit there, since `d_*` avoids `ℰ` and is Z-rough. Multiplying by the fixed part and one correction gives the requested unit at y by the inverse image statement. These are **destination** tags, unrelated to (2). Thus a low-multiplicity mass `≥n^{−δ/2}` gives an actual strict chain `H′→y→b` for every such bank (the choice of an earlier triple may differ). This is not a uniform assertion conditional on the mass of any individual tag product. The price `P/2^J≥Y^{.0015−o(1)}` would exceed every fixed power of n if one simply threw away the progressions of a fixed P.

## 5. What a failed join still requires

The thin law in (9) can impose the following preparations, independently of the destination except for the ≤16 exclusions. If for a supplied bank there is **no two-drop chain to its b** with minimum debts `≤exp(C λ²)` for sufficiently large absolute C, then for every fixed `0<δ<.998`, outside `o(1)` of the law,

    I(P,y)>n^(.998−δ),
    ∃ i∈{0,1},  squarefree f|y,  f>exp(.01J),  y/f>exp(.5J),
          (−2^i f / z)=1   for every prime z≤Y² dividing F(y).       (10)

Symbols use the Legendre convention. This is an adaptive obstruction for the whole affordable list on **one** shift. Compare SPLICE §7, which has a different law with `P=n^o(1)`; the large P here does not justify omitting either the veto or the multiplicity threshold.

**Proof.** The count follows from (9). At such a pair the q's are distinct, `7 mod 8`, in `(L^1900,L^2001)`, and eventually outnumber `K+ω(y)+2` with `K=10⁶` from SPLICE §1. Apply SPLICE §7.1, first row with cutoff `L^4000=Y²`: this result requires no specific small tags, only these q's and the destination. Its sign-span success would give two strict drops to b with `log` opening size `O(λ²)`, under the inputs in §0. Thus there is the odd character in (10), initially just with squarefree `f|y`. All tested primes are odd and prime to y. In particular `(f/q)=−1` at every observed q and `(f/r)` is constant on P by their respective classes modulo 8.

For the promised preparations use the normalized reciprocal weights on (2)'s full `3 mod 8` class, then restrict to the split subpool of relative weight `c≥1/2`. For all odd squarefree `1<f≤exp(.01J)` the functions `(f/r)` have mean `o(1)` on the full class and pairwise inner products `o(1)` for distinct f. In this thin range even the smallest r exceeds `exp(J)` eventually. The GRH errors after partial summation are negligible since log conductors for these tests are `O(J)`, and the nontrivial odd ramification persists under twists at 8. This does **not** apply the same bound at conductor p. At most one `f_*` has split mean above .9 in absolute value: otherwise the squared projections of the split indicator minus c on two such functions sum to `≥2(.9c−o(1))²>(1+o(1))c(1−c)` by the two-vector Gram bound, a contradiction. Test only f supported above Z. For the exception impose `(f_*/q)=1` as in §3. Independently drawing J tags with the split reciprocal weights, the chance of any other such f having constant sign is `≤2 exp(.01J)·.95^J=o(1)`. Remove those products; by the repeat estimate the remaining products retain `1−o(1)` of the weight in §3. This proves the first size bound on f.

For the other bound, fix P, q and `e=y/f≤exp(.5J)`. At each r of P the two opposite roots for y have opposite Legendre signs because `r≡3 mod 4`. The common sign of `(f/r)` and e therefore determine one root per r, giving at most two possible vectors. There are two roots at q and the interval is shorter than `Pq`. So the total cost per P is `O(exp(.5J) Q/λ)` triples even using all primes q in the dyad. Compare the per-P lower bound `≫2^J Q/(λ U log Z)` in §3 to get `o(1)` relatively. This proves (10). ∎

**Gap.** The law that removes the power-sized progression loss uses `J log J=o(log n)` and does **not** pay the worst `O(L/λ)` q-multiplicity in the veto estimate. In the thick range the factor `exp(J log J−O(J))` in (5) exceeds every fixed power of the displayed n (even setting `λ=10¹² t log t`). No estimate of the form `Y/n^c` on a full interval there would suffice by mere subtraction; DIRECT itself was not applied at that Y. Neither comparison excludes finer estimates on the actual bank, taller labels outside (6), or direct payment. Even a successful application of (9) does not give the §1 divisor **modulo b**.

**Screens.** F1: `s≡3 mod 4` split for `−p` in (4) and `q≡7 mod 8` split for `−pg₀` are impossible at odd unit squares. F2: literal `4Gdh−1` and the square coefficient 4; no extra evenness and no assertion for 8/131 or 8/241. F3: p prime in sign twists, coprimality and the imported transfers, nothing inferred at 105 or 4545. F4: neither an integral solution nor ★, López or a single-field witness is forced at 409, 2521 or 3361. Every estimate is at a prescribed prime, including near squares. Summing over P counts actual separate launches; no products borrow primes from different shifts. The sharp upper bound is square-blind by design.
