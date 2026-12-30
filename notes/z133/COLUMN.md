# COLUMN — simultaneous columns on the actual third-step labels

## §0

Result: At each sufficiently large hard prime, on `≥X exp(−O(w²))` distinct end debts of BEND's **two** strict whole drops, almost every `j≤exp(c₀ w²/(log w)³)` has the following property. Existence of **any** Type II lift at the complementary label `4cj−1` suffices for a third strict whole drop at unrestricted minima, with a choice of short interval and next class. The sign test for existence has **no** nontrivial small annihilator through `X^{c₁/(log w)³}`. A restricted correction version can repeat for a growing number of rounds, conditional on signs only (§1).

Label: PROVED relative to [BEND](BEND.md) §§1–4 at post-review pin `70d8cff89` and its §0 inputs (including Dirichlet GRH, external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; Hughes [arXiv:2612.15815v1](https://arxiv.org/abs/2612.15815v1) proof internals through the adaptations there, both unrefereed), **including correctness of BEND's adaptation at the new multiplier range `S=⌊exp(2Z)⌋`** (PRIMITIVE reviews covered `S=L²`, not this change), [PRIMITIVE](../z131/PRIMITIVE.md) §1, [CHARGE](../z129/CHARGE.md) §3, the classical GRH prime-character estimate, reciprocity, CRT, Hensel, Mertens, PNT, Bonferroni and elementary moments. Pre-z133 sources at `64dabdfcc`. No INTERSECT, SIDESTEP or new signed estimate. Actual continuation beyond two drops CONDITIONAL on an available successful Jacobi test at each such step. No re-audit of the inherited inputs, effective onset, formalization or priority claim.

Scope: Prescribed p throughout, including near squares. The selection is **before** the third-step sign test. Almost every multiplier means in the integer interval, not among signs of either parity. No third strict move forced, no unrestricted minimum over levels, no payment or ES.

Review: Internal cross-lab Opus ACCEPT-WITH-FIXES at `6b5a8d9c3` ([report](../../data/z133/xreview/REVIEW_COLUMN_OPUS.md) `16f9c0640`; sibling note and review links resolve on integration). Checked §§0–5, including §§1–5 line by line: BEND interface, transfer and lock, both CRT moments, PRIMITIVE spacing handoff and large-g reduction, backwards readiness induction. Replayed 3,092 lifts at 60 toy labels, 1,502 position identities (593 passing the lock inequalities; no competitor enumeration), and parameter logs. Did not re-prove BEND §§2–4 internals, Hughes adaptations, PRIMITIVE §1 or GRH inputs, or check asymptotic onset, priority or formalization. These fixes have not been independently re-reviewed.

BEND had two Opus ACCEPT-WITH-FIXES reviews at `ef7026559` ([A](../../data/z133/xreview/REVIEW_BEND_OPUS.md) `5d2824f86`, [B](../../data/z133/xreview/REVIEW_BEND_OPUSB.md) `0684223cf`; coverage in BEND §0). COLUMN uses credit `bs` only for BEND's **displayed unreduced minimizer**, as clarified at `70d8cff89`.

Triage: NULL (partial descent). Proposed FRONTIER §7: at `X=p^.04` on the selected BEND two-drop population, COLUMN §1 (2) replaces BEND §5 (7) for **listed j only**, nearly all multipliers through `exp(Ω(w²/(log w)³))`. Further strict whole drops are CONDITIONAL on a successful test at each step. For the third, besides `(n/p)=−1`, only annihilating divisors between `X^{Ω(1/(log w)³)}` and `√n` need testing. When the columns span the valuation-parity hyperplane only that bit remains; neither genericity of this span on these arrivals nor a successful sign is proved.

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No split launch prime 3 mod 4 at an odd unit square. The mandatory negative bit (2) also fails there. The deletion arguments alone do not distinguish squares.|
|F2 numerator eight|The numerator 4 is used as a square and in `4cj−1` and the lock. No even-factor assertion or conclusion for 131,241.|
|F3 composite controls|Primality in launch twists and gcds. No prediction at 105,4545.|
|F4 restricted|Not even an integral solution, much less ★, López or II₁ at 409,2521,3361.|

**New step.** Instead of planting one switch bank *per multiplier* as in [HEIR](../z130/HEIR.md) §§2–3, we use one common divisor of c. Fresh marks come from the labels. For arbitrary correcting products we use the smaller side of a factorization of c when exposing their local residues (§4). To control rank on this sparse population we insert many annihilator tests successively, charging each new gcd overlap to the number of remaining multipliers in **one class** (§3). This beats a sparsity loss for two unsigned deletions, not the last tied divisor problem (B2); the many minima counted are unpaid. Compare [SEED](SEED.md) `495db1976` §§4–5 for one-label digit and column deletions on a launch progression; no use of its determinant improvement is necessary here.

## 1. Statement

Take p prime in `{1,121,169,289,361,529} mod 840`,

    L=log p,   X=p^.04,   w=log log X,   Z=10^(−24) (w/log w)²,
    R=⌊.1 log w / log log w⌋,         Y₁=X exp(−Z),
    z_i=Z/(10¹⁰ log w)^i,   T_i=exp(z_i),   J_i=⌊T_i⌋,
    Y_{i+1}=Y_i/T_i,         δ_i=exp(−z_i/(100w)),       1≤i≤R.

All logs natural. For a sufficiently large fixed constant B put

    H_i=⌈B 3^i w²/z_i⌉,     U_i=X^{1/(3H_i)}.

Uniformly `z_i≥w^1.8`, `H_i≤w^.3`, `Y_i=X^{1−o(1)}` eventually: `log z_R/log w→1.9` and `log H_R/log w→.1`. These comparisons require scales far beyond even BEND's opening constraint. The correction `.1 log(10¹⁰)/log log w` from the factor `10¹⁰` alone is of order `.1` at `log log w≈23`; even at `w=10^3000` both power comparisons fail (review R3). This is not an onset estimate. In particular `U₁=X^{Ω(1/(log w)³)}`. All constants, including those in BEND, are chosen independently of p.

At `0<k<p`, `k≡3 mod 4`, `x=(p+k)/4`, minimize over both types `T₀=1,p` and all positive integral lifts

    G|x,   k|T₀+4Gu²,   d=(u,x/G),   credit Gd,   debt u/d.

A step uses the credit of a **displayed minimizer**, which must be divisible by the previous minimum debt; it may release all old credit and slots. Only Type II (`T₀=p`) is used to exhibit minima.

For `i=1,…,R` choose a fixed squarefree product `D_i` of `⌈10⁴ z_i⌉` primes from `(z_i²⁰,2z_i²⁰]` as in §3. Put `A_i=∏_{h=i}^R D_h³`, `A_{R+1}=1`. There are sets of ready debts `c∈(Y_i,2Y_i)`, `A_i|c`. At least `X exp(−O(w²))` **distinct** ready debts at i=1 have actual BEND histories of (credit, minimum debt)

    (A₁,H) → (A₁H,b) → (bs,c),    H>4 exp(Z log Z)b,   X<b<2X,   s≤exp(2Z).

Every ready c has a list of at least `(1−δ_i)J_i` **different integers** `1≤j≤J_i`. For each such j put `F=cj`, `n=4F−1`. The list does not use a successful sign hypothesis. It has these properties:

* No squarefree `1<f≤U_i` dividing n has `(r/f)=+1` for every prime `r|D_i` (Jacobi symbols).
* For any squarefree `g|F` with `−pg` a unit square at every prime of n, one may append a strict step

      (F,y),       Y_{i+1}<y<2Y_{i+1},      c/y>T_i/2,                 (1)

  at the complementary label n, with coefficient `g a²` for some `a|D_i`. One may prescribe y modulo **any** `M≤T_i` prime to n and inside any open subinterval of that dyad of length `Y_{i+1}/T_i`. If `g≤exp(w²)` and the prescription ensures `A_{i+1}|y`, the resulting y is again ready (at `R+1` all debts in range are ready). This always permits the simple request `M=A_{i+1}`, `y≡0 mod M`. There are at least `⌊T_i/2⌋` different y for that request by disjoint subintervals.
* At a last move one may thus ask just for **any Type II lift** at this label, not necessarily minimizing, not necessarily crediting c. Equivalently for `P=rad F` the necessary and sufficient test is

      (n/p)=−1,
      (−p/f)=+1 for each squarefree f|n,   U_i<f≤√n,
                  with (r/f)=+1 for every prime r|P.                    (2)

  For continuation one can instead take **any** squarefree `D_i|P|F`, `P≤exp(w²)` after seeing j. Then (2) is equivalent to there being a valid `g|P`. In particular `P=D_i` works as a test menu, not an assertion that it passes. If n has a prime factor exceeding `n/U_i`, the bit alone suffices at this j.

Thus on these sets a sequence of available successful tests, e.g. with `P=D_i` until the last move, gives an actual chain of `2+R` strict whole moves. This is **not** an assumption about unrelated populations at the different scales. One needs just one working multiplier on the current list at each step. Even such a chain ends at debt `X^{1−o(1)}`.

## 2. Arithmetic transfer before averaging

For necessity, a direct II lift at n has `nk=p+4Gu²` and `k≡−p mod 4Gd`, so `n≡−1 mod 4Gd` by primality and `Gd≤x<p`. Thus `G|F`. Also `−pG≡(2Gu)² mod n`, a unit, so the squarefree part of G is a valid g. Conversely for any candidate P as above, consider the matrix of columns `((r/q))_{q|n}` over the distinct primes q of n, for primes `r|P`, identifying signs with bits. Solving for a subset with product g corrects `−p` iff every annihilating subset of rows has positive target product, precisely `(−p/f)=1` on the corresponding squarefree divisors. Each column has total Jacobi sign `+1` on n by reciprocity (`n≡−1 mod 4r`, including `n≡7 mod 8` when `r=2`). Thus the total parity test is necessary: `(−p/n)=−(n/p)=1`. Given total parity, any annihilator f above `√n` can be replaced by the squarefree part of `n/f` (kernel of its square class), keeping the target sign. The squarefree part 1 costs no test. By the first property of §1 this proves (2), also when n has repeated prime factors. The large-prime assertion follows by taking the complement whenever f includes that prime, since then the complement is `<U_i`.

The position claim proved below gives

    n|y²+4pg a²,   a|D_i,   (a,y)=1,   g a²|F

(the last follows from `D_i³|c` and squarefree g). Use `G=g a²`, `d=F/G`, `u=d y`, `k=(p+4Gu²)/n`. Multiplying by `4G` modulo n shows integrality; `n≡3 mod 4` gives `k≡3 mod 4`. We have `x=F V`, `n V=p+d y²`, so `(V,y)=1` and the credit and debt are exact. After square reduction to g with root `a u`, the gcd equals `ad·gcd(y,a V)=ad`; debt is unchanged. For the squarefree lift use CHARGE §3 (2): `Gu²≤F² y²≤p^(.16+o(1))`, `x/k≤p^(.04+o(1))`, `k≥p^(.96−o(1))`, `y≤p^(.04+o(1))` and `k<p` by the sizes and `n>1`. The lock left sides are `≤p^(.56+o(1))`. Hence the **unreduced** lift gives the promised credit at the unrestricted minimum. Strict decreases imply distinct levels.

## 3. No small extra annihilators: iterating a harmonic estimate

Fix a stage, abbreviate `z=z_i, J=J_i, δ=δ_i, U=U_i, H*=H_i, D=D_i`. First choose D so

    ∑_{f≤U} 1/f ≤ exp(−1000z),                                         (3)

where f ranges over odd squarefree integers `>1` with `(r/f)=1` at every `r|D` prime. Through `exp(10⁶ z log z)` use independent uniform draws in the dyad. Each nonsquare test costs probability at most `.51` per draw for large z by the GRH log-weighted prime-character error `O(z¹⁰ log²(2 z²⁰ f))` and partial summation for the nonprincipal character modulo f. Thus expected harmonic weight `≪ z log z·.51^⌈10⁴z⌉` and repeat probability `o(1)` suffice. Above that bound, `log D≤220000 z log z`. Counting periods modulo `4D` by reciprocity costs `O(2^−⌈10⁴z⌉)` per dyad; the `O(L)` dyads cost negligibly since `z≫w`. This proves (3). The sizes also give `log A₁≤.01Z`, `log A_{i+1}≤.01 z_i` uniformly by geometric summation.

For any integer c in the stage dyad call j bad here if some f of (3) divides `n_j=4cj−1`. We claim that more than `δ J/2` bad j occur at

    ≪ X exp(−900 z H*)                                                  (4)

integers c. A single first moment would not pay for the arrival loss. The moduli f need not be pairwise coprime.

**Overlap deletion.** At any c and any squarefree `Q≤X` there are `o(δJ)` multipliers j with `(n_j,Q)>J`. For a prime `r|Q`, `r>exp(3w)`, divisibility costs at most `J/r+1` choices. There are at most `log Q/(3w)` such primes, so the union has proportion `O((log X)(exp(−3w)+1/J))=o(δ)`. Otherwise a gcd exceeding J has a divisor d supported on primes `≤exp(3w)` in `[√J,J]` by taking successive factors, since `exp(3w)<√J` eventually. Each d costs at most `2J/d` choices. The harmonic tail over all such squarefree d is at most

    J^(−1/(6w)) ∏_{r≤exp(3w) prime}(1+r^(−1+1/(3w)))
      ≤ exp(−z/(6w)+O(log w)) = o(δ)

by Mertens. These bounds are uniform, including for Q depending on the previous choices and c.

For each c counted in (4) choose sequentially `H*` distinct bad j's with their witnessing f's, maintaining `(n_j,Q)≤J` when the running lcm Q of previous f's is used. There are at least `(δJ/4)^{H*}` ordered histories per such c by the deletion, since `Q≤U^{H*}=X^{1/3}`. Count instead in the other order. A history imposes at most one class on c modulo the final lcm, costing at most `2X/lcm`. Given the previous class modulo Q and the next f, let `d=(Q,f)`. Compatibility forces j into one class modulo d by `4cj≡1 mod d`; if `d>J` this insertion was forbidden. Thus summing j costs at most `2J/d`, and changing the reciprocal lcm multiplies by `d/f`. The product is at most `2J/f`, **without an extra overlap loss**. Iterating and using (3) gives at most `2X(2J exp(−1000z))^{H*}` histories with c. This proves (4).

## 4. Primitive spacing for all correcting products

Continue at one stage. Use the primes

    𝓡=(exp(L^.1),exp(L^.2)],     K=⌊.02w⌋.

Except on `X exp(−Ω(w³))` c, at most `δJ/2` multipliers lack K primes of 𝓡 dividing `n_j` exactly once. Indeed any square at such a prime for any j costs `O(J(X exp(−L^.1)+exp(L^.2)))` c, by counting progressions. For `t=⌈w²⌉` distinct multipliers the union of their hit classes at prime r in 𝓡 has size t since `r>J`. Let N count the hit primes. The t classes are disjoint at each `r>J`, and `2^−N=∏_r(1−½·1_{hit at r})` is bounded above by its even-order truncation by the sign of the Taylor remainder of `(1−x)^N` at `x=½` about zero. In the complete independent model the mean of `2^−N` is `∏(1−t/(2r))≤exp(−(.05+o(1))wt)` by Mertens. On the interval, upper Bonferroni through an even order near `100wt` gives the same upper bound up to negligible error: the independent remainder is at most `(.2wt)^m/m!` at the first omitted order m by the reciprocal prime sum; the total rounding cost before normalization is `exp(O(w³ L^.2))` by CRT. If all t fail then `N≤Kt`, costing `≪X exp(−.03wt)` by Markov off the squares. Count ordered t-tuples in both directions as in (4), losing at most `(4/δ)^t=exp(o(wt))`, proving the claim.

For the remaining labels we use PRIMITIVE §1 with parameter z, bank D, `K≥10⁵ log z`, and `r₁,…,r_K` the marked primes. In its notation, the **penultimate** probability bound, before coarsening to `T^−300`, is

    O(D T^20 T^(−200K)) ≤ exp(−100 K z),        T=exp z,

per `M≤T`, `0≤e<M`. This uses `K≫log z` with ratio tending to infinity and `r_i≥exp(z(log z)³)` eventually. It is simultaneous in translation and target interval. With a fixed local root `u_r²≡−4pg mod r`, the changes from individual switches are

    [−2u_r M⁻¹ (n_j/r)⁻¹]_r/r,

where brackets denote the least residue modulo r. Conditional on the exact single hits and a fixed orientation at each mark, uniform independent unit digits `n_j/r mod r` give precisely the needed punctured grids. Therefore, outside that error, PRIMITIVE (1)–(2) and its use give the desired `a,y` of §2 in every specified class and interval, since `M n_j T^−8≤8Y_i T^−6<Y_{i+1}/T`. The translate from the unlisted factor can be arbitrary; no sign test on it precedes this bound.

**Uniformity even for large g.** Factor `g=g₁ g₂` with `g₁|c`, `g₂|j`, allocating common primes arbitrarily. Record only `d=min(g₁,c/g₁)≤√(2X)` and which side it is. Conditional on `d|c` and the exact marked hits, at a mark r we know `g₁ mod r` in either case: it is d or `(4jd)⁻¹`, since `4cj≡1`. Necessarily `(d,∏r)=1`. We need not test squarefreeness or divisibility conditions on the omitted factor to majorize the exceptions. If local roots exist fix either orientation from these data. Now CRT modulo `d(∏r)²` gives independent uniform unit digits in the model. The number of bad c per record, j, list and `M,e` is at most

    O(X exp(−100 K z)/(d∏r)) + O((∏r)²).

Summing costs `O(log X)` over d in the main term, `≤exp(O(w log w))` in reciprocal list mass by Mertens, and `exp(O(z))` for `j,g₂,M,e`. In rounding there are `O(√X)` choices of d, and lists, their sizes and all other costs are `X^{o(1)}`. This deletes `≪X exp(−Ω(w z))` c for failure on even one marked label. In particular these two deletions and (4) together cost at most `X exp(−10 B·3^i w²)` for large p, since `z≥w^1.8` and `3^R=w^{o(1)}`. This proves the claimed properties at a single step before the readiness requirement on y.

## 5. Protecting all continuations and entering the sets

Declare everything ready at `R+1`. At i remove from the dyad of multiples of `A_i` the exceptional c in §§3–4. Also remove every such c admitting **even one** tuple `j,g,a,y` as in §2 with `g≤exp(w²)` landing on a previously removed multiple of `A_{i+1}` in the next dyad. Then every successful choice made in §1 with the size restriction and the prescribed divisibility stays ready, without making later success part of the definition.

By backwards induction there are at most `X exp(−B·3^i w²)` removed c at each stage. Indeed given y and `g,a,j`, the possible n are divisors of `y²+4pga²` coprime to `2pga`, and each determines c. The count of these divisors has second moment `≪X L^C` over `y≤2X`, for some absolute C. As in [COSINE](../z131/COSINE.md) §4 (7), the integer is `≤X²⁷`; factors above `X^{1/4}` have bounded total multiplicity, and the remaining prime factors, repeated with multiplicity, can be packed greedily into at most 120 blocks of product `≤X^{1/2}` (adjacent blocks have product larger than that cutoff). Bound the squared divisor count by a constant times the sum over its divisors `d≤X^{1/2}` of `τ(d)^240`, restricting throughout to the coprime part. Each d permits at most `2^{ω(d)}` root classes, so the Euler product for the sum after counting y is `≪X L^C` by Mertens. Thus by Cauchy, summing over at most `exp(w²+O(z_i))` possible `j,g,a`, the extra deletion costs

    ≪ X L^{C/2} exp(w²+O(z_i)−B·3^{i+1}w²/2),

which fits the induction with room. The initial c population is supplied by BEND §1 with `A=A₁` and `A|c`, using its distinct-c count at `X=p^.04`. Fix B sufficiently large against that absolute loss constant **before** choosing the banks (the BEND bound is uniform in A). The deletion at i=1 is negligible. This proves §1.

**What remains.** We have not forced (2) even once at these j. In particular the unweighted inverse-multiplier saving of the sign second moment, even ignoring all mark costs, would be of order `1/J₁=exp(−z₁+o(1))`, not small enough to compare with the available `exp(−O(w²))` density bound. The rank moment worked because divisibility admits a small compatible CRT modulus per test; the conductor-p bit and a balanced divisor of n do not have that property here. No claim follows about signs on the actual surviving lists.
