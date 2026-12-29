# SWAP — paying the whole old cofactor at a much smaller direct level

## §0

Result: At each sufficiently large hard prime one can jointly choose a rigid old direct level and a much smaller one paying the first lift's whole price ℓW. The new debt is smaller by a factor at least `p^{ρ/2}`, `ρ=10^(−10)`, than the least old debt of either type at credit `≤p^c`. This comes from level size alone, not better payment relative to level size; new credit `≥W>p^.07` exceeds the old ceiling.

Label: PROVED relative to Dirichlet GRH (external Lean check reported, unrefereed, [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; deduction not formalized), Ankeny's GRH least-nonresidue bound, PNT and the GRH prime-character estimate for f, Linnik for t, reciprocity, van der Corput second derivative estimate and differencing, Erdős–Turán and Koksma, Mertens, Stirling and the fixed-dimensional lower fundamental lemma. Uses the mechanisms (including the short-interval moment) of [REVERSE](REVERSE.md) §§1–4, [RETUNE](RETUNE.md) §§1,3 and the level dictionary of [REMDESC](../z116/REMDESC.md) §1. The proof below includes the needed adaptations.

Scope: This is **one** move, not an iteration. The old root `u₀=W` is below half the old direct level `k₀`, but not below half the old Type I primary t. The new root `u=(PW/G)r` is a long lift modulo the new k since `u≥W>k` eventually. It too is below `k₀/2` eventually since `u<PWK` and `BtK=o(W)`. No guard against larger initial credits, including credits as large as the recipient's. No assertion for an arbitrary start; no requirement that the lifted root stay fixed or that this be a graph edge. No ES proof or disproof.

Review: Cross-lab Opus at `6fef52d9a`, all ACCEPT-WITH-FIXES. [A](../../data/z128/xreview/REVIEW_SWAP_OPUS.md) `6290de764`, [B](../../data/z128/xreview/REVIEW_SWAP_OPUSB.md) `806d8b6ac`, [C](../../data/z128/xreview/REVIEW_SWAP_OPUSC.md) `08df9de40` checked §§1–4 by hand, including the guard, discrepancy and sieve exponents and the thin variant. Toy checks of algebra only (A: 1,428 guard root classes and 242 new states; C: 182 guarded and 3,199 new levels; B §4 records the separate interrupted run, not counted). No analytic onset or priority check; wording and detail fixes below not re-reviewed.

Triage: NULL (positive partial step only).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|The small negative prime and the sign required of the auxiliary f do not exist; both signs are used.|
|F2 numerator eight|The calculation uses the square 4 and no even multiplier. No statement about 8/131 or 8/241.|
|F3 composites|Prime p enters the sign selection, the root units and the coprime budgets. No application at 4545.|
|F4 restricted|Even though the new level works for both types of partial payment, it predicts no integral triple, let alone a restricted one at 409, 2521 or 3361.|

**Choice order.** The old Type I primary is fixed first. A sparse sequence of divisors W of future denominators is then chosen on a reciprocal arc. By imposing a congruence and sieving a quadratic in W on the same arc we realize W as the *exact entire* old debt with a guard against reducing the old lift in place. The second level is much smaller than the first direct level and pays much more credit. These gains are spent, not reproduced. The last condition is the tied divisor event of FRONTIER §2, not a local sign or a prediction from an average over p.

## 1. Statement

Take p in the six Mordell classes. At a direct `k≡3 mod 4`, `0<k<p`, put `x=(p+k)/4`. Use

    T=1 (I) or T=p (II),     G|x,     k|T+4G u²,     u>0,
    d=(u,x/G),   credit=Gd,   debt=u/d,   price=Gu.                    (1)

G may be nonsquarefree in the comparisons. Paying the full price means `Gu|x`. Then `v=x/(Gu)` is integral; in II `k|u+v`, in I `k|pu+v` (multiply by `4Gu`). This suffices by the two-divisor criterion. In I the **direct** label k is secondary. For context only (not needed for the theorem), as in REVERSE §1 the constructed roots here give compact states: in II take the least nonnegative remainder `e=(x/G−uv₀)/k` with `v₀=jk−u`, `j=⌊(x/G+u²)/(ku)⌋`; in I put `t=(1+4Gu²)/k`, `j=⌊x/(Gu)⌋`, `v₀=jt−u`, `e=x/G−ju`. All states constructed below have `0≤e<u<v₀`, by substitution and `Gu²+Guk=o(p)` (in I use `t≥1` as well). We compare **debt**, not e.

**Theorem.** Write `Y=p^.07`, `ρ=10^(−10)`, `K=Y p^(−ρ)`. For some absolute `c>0`, at every sufficiently large such p there are at least `K p^{−o(1)}` distinct pairs of direct levels `(k₀,k)`, with both coordinates individually distinct, with the following properties:

* `k₀=p^{.14+o(1)}`; the old Type I root is `u₀=W∈(Y,2Y]`, `G₀=ℓ` the least nonresidue, credit ℓ, exact debt W. Its primary t is a fixed polylogarithmic prime common to the family. For **every** (1) at k₀, of either type, with credit `≤p^c`, the debt is at least `Y/(log p)^{O(1)}`.
* `K<k≤2K`. At the new direct denominator x the **whole** `ℓW` divides x and, for each T separately, we can choose a squarefree G and u in (1) with `W|d`, `ℓW|Gd`, `debt<k/2`. Thus the new debt is smaller by at least a factor `p^{ρ/2}` than the guarded minimum. This is simply the comparison of `K=Y p^{−ρ}` with `Y` up to log powers: the least positive representative up to sign gives the generic bound `<k/2` once signs are free. The old level was engineered to be rigid; the old bound is of square-root scale in its level, the new one merely linear. W and k have only prime factors exceeding `p^c`.

In particular the high-credit move does not require the old debt to be inserted by a long lift *modulo the old direct level k₀*, as in an arbitrary marker construction. The new lift at k does insert the marker by hand. The old primary is however tiny, and minimizing at it rather than at k₀ would change the comparison. The new direct denominator can be chosen with `τ(x)≤(log p)^C` in the variant at the end below; this extra feature is not needed for the theorem.

## 2. A guard for the old direct level

Write `L=log p`. We have `11≤ℓ≪L²` by the hard classes and the GRH least-nonresidue bound. Fix by Linnik a prime `t≡−1/p mod 24ℓ` of size `L^{O(1)}`. Then `M=(pt+1)/(4ℓ)` is divisible by 6, `t≡3 mod 4` and `(−ℓ/t)=1` by reciprocity and `(p/ℓ)=−1`. Choose an odd prime f of size `L^{O(1)}`, `f≡1 mod 4`, with `(ℓ/f)=1` and `(p/f)=−1`. Indeed at primes up to `L^8` expand the three signs by characters: all nonempty products are nonprincipal since ℓ,p are distinct odd primes and −1 is independent of them modulo rational squares. The GRH errors `O(L⁴ log²(pℓ L))` for log weights are negligible. These primes t,f are distinct, coprime to 6ℓ.

Choose one reduced class for W modulo `J=2t²f` such that W is odd,

    1+4ℓW²≡0 mod tf,            t² ∤ M+W².

Indeed the first roots exist, and at most one lift to `t²` must be deleted. Put

    k₀=(1+4ℓW²)/t,      x₀=(p+k₀)/4=ℓ Z,      Z=(M+W²)/t.

These are integral, `k₀≡3 mod 4`, and `Z` is a unit at 2,t,f (at f use `f|k₀`). We will require W and Z free of primes `≤p^c` and `(W,M)=1`. Then the credit of the old root is exactly ℓ because `(W,Z)=1`. For any competing credit `Gd≤p^c` at k₀, `Gd|ℓZ` forces `Gd|ℓ`. Type II is impossible since `−p/G` is nonsquare at f for either possible G. In I, `G=1` is impossible since `k₀≡3 mod 4` has a prime divisor `3 mod 4`. Hence `G=ℓ`, `d=1`, and `1+4ℓu²≥k₀` proves the lower bound. In particular it holds for every possible lift, not just the least one.

## 3. Paying W by choosing it on a reciprocal arc

Fix ρ as above, then `0<c<ρ` small enough that the dimension-four fundamental lemma with `s=ρ/c` gives at least half the main term. Take `n=⌈C₁ log L⌉`, C₁ sufficiently large that `2^n≫J L⁶` using the absolute log-power bound for J. The constants depending on c in the sieve product and rough-divisor counts change only the threshold for p, chosen last. Let B be **any** product of n distinct primes from `(L³,exp(L^.9))` not dividing `Jℓ`. Put `P=ℓ B=p^{o(1)}`. We seek

    Y<W≤2Y,     K<k=4P W V−p≤2K,     W in the chosen class mod J.    (2)

There is at most one integer V per W. With W,Z,k all free of primes up to `p^c`, there are

    ≫ K/(P J L⁴)                                                      (3)

such pairs, for sufficiently small absolute c. Here are details of the uniformity, adapting the two-rough-entry argument in REVERSE §2.

For `m,b≤p^{2ρ}`, on any progression modulo m of W, the normalized discrepancy of each sequence `(p+iK)/(4P b W)`, `i=1,2`, is `O(p^{−10ρ})`. Indeed for frequencies `1≤h≤p^{20ρ}` the progression length is `N≍Y/m`. The phase has size `H=h(p+iK)/(4P b Y)=N^{13.2857…+o(1)+O(ρ)}` (more precisely `13.28<log H/log N<13.30` eventually), with derivatives of order j comparable in magnitude to `H N^{−j}`. After 12 van der Corput differencings with positive shifts at most `N^.01`, the second derivative has size between `N^{−.8}` and `N^{−.5}` by repeated integration of the fourteenth derivative of constant sign. Thus its normalized exponential sum is `O(N^{−.2})` by the second derivative test. Taking the square roots back, with loss `O(N^{−.01})` inside each squared bound, gives `O(N^{−.01/4096})`; Erdős–Turán proves the stated discrepancy.

Restrict W modulo a squarefree `a≤p^ρ` coprime to J, and count (2) with `b|k`, `b|a` prescribed. For each fixed W-class giving `(4PW,b)=1`, V lies in one residue modulo b, and otherwise there are no solutions. Difference the two floors in this residue. By Koksma and the discrepancy bound, for each class the main term is `K log 2/(4P J a b)` and the error `O((Y/(Ja)) p^{−10ρ}+K/(P Y))` (there are `O(Y/(Ja))` terms, and the sum of `1/W` is `log 2/(Ja)+O(1/Y)`). For each prime `l|a` the event `l|W Z k` is tested at each W-residue by either no condition on V if W or Z vanishes, a single class if both are units and `l∤P`, or the empty set otherwise. Thus the local densities are

    β_l = h_l/l + (1−h_l/l) · 1[l∤P]/l,
    h_l = #{w mod l : w(M+w²)≡0 mod l}.

Here `h_l≤3`, and `h₃=1`. At primes of J there is no obstruction: k is odd, and at f or t it could vanish even though W,Z are units. To avoid it impose `k` nonzero there as well, by inclusion–exclusion on the two primes in V (still one class per imposed prime since `(PW,tf)=1`). This costs the constant factor `(1−1/t)(1−1/f)` and uses only `b≤p^ρ tf≤p^{2ρ}`. The V-residue remains fixed because W was fixed modulo J. For a given a there are at most a W-classes, each specifying a single b from the primes of a, then at most four terms from t,f. Summing `4a` over a and dropping the saving `1/(Ja)`, the total remainder through level `p^ρ` is `≪p^{2ρ}(Y p^{−10ρ}+K/(P Y))=o(K/(P J L^{10}))`. Mertens gives dimension at most four and lower product `≫L^{−4}`. The lower fundamental lemma at cutoff `p^c` gives (3).

Finally W has at most `O(1/c)` prime factors with multiplicity. Delete W sharing any prime l of M above `p^c`; there are `O(1/c)` such primes. For `l>p^{3ρ/2}` count `O(Y p^{−3ρ/2}+1)` multiples. For smaller l count W in the single progression combining its class mod J with `0 mod l` (or none if not coprime to J). By the same discrepancy bound with `m=Jl`, `b=1`, at most `O(K/(P J l)+Y p^{−10ρ}+K/(P Y))` pairs are lost. Both losses are negligible against (3).

## 4. Freeing the signs on the new direct level

For each survivor of (2) the primes dividing P give sign vectors in the coordinates at the distinct prime divisors of k. Failure to span would give a nonempty squarefree divisor h of k with all those letters square in Jacobi sign at h. For squarefree k we have `h≠k` since `(ℓ/k)=(p/ℓ)=−1`; otherwise `h≤rad(k)<k` automatically. The factors h and `k/h` need not be coprime. The smaller s of h and `k/h` is in `(p^c,√(2K)]`. For each prime b dividing B we have either all `(b/s)=1`, or all `(b/s)=(p/b)` by reciprocity and `k≡−p mod 4P`. At fixed s mod 4 this restricts s to at most `2φ(B)/2^n` classes mod B. Also `s|k`, `k≡−p mod 4P`. Summing the upper bounds `O(K/(sP))` over such s costs `O(K L/(P 2^n))` by dyadic summation, since `B=p^{o(1)}`. For each k there are `O_c(1)` W since W is a rough divisor of x. Taking C₁ large makes this negligible against (3).

At any remaining k and each `T=1,p`, pick `G|P` with `−T/G` square at each prime of k. It is a unit square mod k by lifting. Solve `4G(PW/G)²r²≡−T mod k`, `0<r<k/2`. Use `u=(PW/G)r` in (1), so `d=(PW/G)(r,V)`, `Gd=PW(r,V)`, debt `r/(r,V)≤r<K`. This proves the claimed drop, with `G u²+Guk≪(PWk)²=o(p)`. The old price `ℓW` is paid literally. Choosing distinct k costs at most the constant multiplicity above, and W determines k₀ injectively.

**Thin variant.** Sum (3), with the deletions above, over B. The harmonic sum of these B is at least `L^{−O(1)}`: the available primes have reciprocal mass `(.9+o(1))log L` by Mertens, prior choices cost `O(n/L³)` at each ordered draw, and the final division is by `n!`. Thus there are `≫ K/L^{C₂}` triples `(B,W,k)` for some absolute C₂. Each k has multiplicity `O_c(τ(x))`. By the short-interval second moment from REVERSE §4 (the identical block proof with `p^.04` instead of `p^.1`, using ≤51 blocks and exponent 102), `Σ_k τ(x)²≪ K L^{C₃}` on our interval. Hence we can discard `τ(x)>L^{C₂+C₃+2}` at negligible cost, retaining `≫K/L^{C₄}` distinct k. For a fixed W we have `4W|p+k`, and the k interval is shorter than W. Thus distinct k still give distinct W and old levels.

**Limit.** To get an actual solution we still need `r|V` for a new root, or another exit. Although the debt drops, credit rises from ℓ to at least W. Reapplying the argument would require a small Type I primary and the special factorization in §2 at the new level. It is not a descent from an arbitrary state or from a minimum over all levels.
