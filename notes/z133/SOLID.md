# SOLID — what concentration would force below the launch threshold

## §0

Result §§1–6: For **one fixed destination bank** at one sufficiently large hard prime, either a two-drop bridge among unrestricted minima exists, or its exceptional set captures almost the full **off-diagonal** second moment of the count of low-pool prime divisors (primes `≍√(Y/P₀)/U`), even on labels `≍Y/U²` too small to launch. Almost every such root progression has almost all its rough members in the exceptional set. For each ordering of the roots fixed before sampling, outside an exceptional event depending on that ordering, the per-debt counts are large and balanced simultaneously in the classes of §1 and both orientations (§5).

Result §§7–8: If no §1-type bridge exists for the §7 tests, a common high half transfers saturation in total variation to **many arities** (including 2 and 3) on the same B. In the absence of a two-drop chain to b with all minimum debts `≤exp(C l²/w^1.1)` (including the adapted [SPLICE](SPLICE.md) §§1–3 chains), almost all those observations have a single quadratic veto and `≥exp(.01J₀)` low-3 primes `7 mod 8` in `(L^600,L^700)` (`K_sp=4·10⁶`). The first prime moment (8) on the veto set is exponentially small in `J₀`, not the factorial third moment. The cubic and cross-arity laws and multiplicity bound complement SPLICE §7.2; we do not get its all-factor character (12) or its high-prime sign. The director suggested testing the varying factorizations; §8 gives the diagonal limitation, including the director's diagnostic.

Label: CONDITIONAL on [TENSOR](TENSOR.md) §§3,7–8 (`79f073293`, including Dedekind ERH, Kummer theory and the primitive Hecke explicit formula there), [KIT](../z132/KIT.md) §2 / [CUT](../z132/CUT.md) §§1–2 and [CHARGE](../z129/CHARGE.md) §3 at `64dabdfcc`, Dirichlet GRH and the classical prime-character error there (including the p-twist with `O(L⁶)` per index at `L⁸` in §3), quadratic reciprocity, the lower linear sieve, Mertens, PNT, Bonferroni, CRT, Erdős–Turán, Chebyshev, Markov, Cauchy–Schwarz, Hölder, weighted AM–GM and Gram/Bessel. Stronger size parameters for [DIRECT](DIRECT.md) §7's modified bank (`b0a25950d`) relative also to that section and TENSOR §9 (`79f073293`). Section 8 additionally uses SPLICE §§1–3 and §5's Gram/tag method (`141cdf529`), [BACKBANK](BACKBANK.md) §§9–11 (`7b98c2cae`) and their inputs including the unsifted Hecke GRH estimate. The updated interfaces were rechecked: TENSOR's absolute bounds and DIRECT's single-target argument still apply with the partition fixed before B; SPLICE §§1–3 and BACKBANK §§9–11 retain the statements used here (`v|a` and y a unit mod `4a` in SPLICE; `4g|b` in BACKBANK). External Lean verification reports: [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2 and [z99 LIT_UPDATE](../z99/LIT_UPDATE.md) §1; unrefereed; deductions not formalized. No Hughes input **given** the bank, no new diffuse-branch assertion. Sibling links resolve on integration.

Scope: New earlier labels and a new launch rule, not a bound for the old `I(B)`. No proof of a hit, no exclusion of high multiplicity, no payment or ES conclusion, no effective onset or priority assertion. Numerically vacuous: §2's `40w^1.18 log w < .5w^1.2` comparison alone needs `log w` around 534 on the large branch. In §7 `K≥100` requires `log w≥200 log 10≈460.5`, and the discrepancy budget has only a `w^.005` power margin.

Review: Internal cross-lab Opus, both ACCEPT-WITH-FIXES. Post-review edits, including the §7 high class correction, not separately audited.

* [A](../../data/z133/xreview/REVIEW_SOLID_OPUS.md) `cd161245a` on `9be5d09a5`: §§0–6 line by line, TENSOR §8 absolute count at this P₀ and KIT, TENSOR §9 and DIRECT §§6–7 interfaces. Toy level-0/1 identities and gcds, launch classes, CRT Fourier and saturation checks, onset estimates. Not a reproof of the lock, TENSOR (7), TENSOR §9 or DIRECT §7.
* [B](../../data/z133/xreview/REVIEW_SOLID_OPUSB.md) `7f46661a4` on `c876dbe31`: §§7–8 and §0 additions line by line, SPLICE §§1–3 interface, §5 Gram method and §7.2 comparison. Replayed the failed and corrected §7 congruences, size, diagonal, AM–GM, root signs and model checks. Structure/exponent checks only for the many-factor launch and discrepancy adaptations. Neither review re-proved inherited analytic inputs or external formalizations, or tested actual-scale concentration or priority.

Triage: NULL (rigidity of a remaining alternative).

STATUS delta: none.

## 1. Conditional conclusion and the actual transfers

Fix `p mod 840 ∈ {1,121,169,289,361,529}`, p prime. Write

    L=log p,   X=L^1000,   l=log X,   w=log l,   Y=X²,
    n=⌈exp(w^1.2)⌉,   Z=exp(w^1.1),   U=exp(w^1.14),   ε=exp(−w^.04).

Use a KIT §1 bank at `X<b<2X`: one `g∈{1,2}` with `4g|b`, a common odd P supported below Z, `P=X^o(1)`, and n distinct primes `X^.9<q<64X` satisfying `Pq|b²+4pg` and `Pq≡−1 mod 4g`. No averaging over banks is needed. The available destination labels are `m=P∏_{q∈S}q` for an odd subset S. Set

    E = {Z-rough Y<B≤2Y : no available m equals −1 mod B}.

Here Z-rough means all prime factors exceed Z. At the special bank of DIRECT §7 we can instead use its labels (8), allowing an even subset of variable tags with the specified parity and launch sign; E then uses that larger choice. Nothing in the construction of the earlier arrows depends on the bank or its failure.

**Earlier test.** Take `J₀` the smallest even integer `≥w^1.18`. Fix `g₀∈{1,2}` and a product `P₀` of `J₀` distinct primes `w^40<r≤2w^40`, of class `3 mod 8`, split for `−pg₀`. This is possible by fixed-AP PNT and pigeonhole since `(2/r)=−1`. Thus `P₀≡1 mod 8`, `P₀=n^o(1)`. Let J be the product of `⌈10w⌉` distinct odd primes in `(w^5,2w^5]`. Put

    D=4g₀J,   Q=√(Y/P₀)/U,   R=√(Y/P₀) U²,
    F(B)=B²+4pg₀,   Ω={Z-rough Y<B≤2Y : P₀|F(B)}.

Choose any unit class a modulo D and set `a′=−(P₀a)⁻¹ mod D`; these classes differ modulo 4. Use two pools of primes splitting for `−pg₀`:

    low:  Q<s≤2Q, s≡a mod D;        high: R<r≤2R, r≡a′ mod D.

The cross label `M=P₀sr` satisfies `YU<M≤4YU` and `M≡−1 mod D`. Write `H=(M+1)/4`. Call the pair live if for some `j|J` there is a prime `L⁸<t≤2L⁸`, `t≡3 mod 8` with

    A=H/j,       t|p+4A²,        (A,(t+1)/4)=1.                    (1)

In particular `A>4B` for every `B∈Ω` since `log J=O(w log w)=o(log U)`. Unlike the single-q launch we allow **any** of these A in the first lock.

**Transfer before counting.** At direct `0<k<p`, `k≡3 mod 4`, `x=(p+k)/4`, minimize over `T=1,p`, all `G|x`, all positive u with `k|T+4Gu²`. The credit is `Gd` and the debt `u/d`, `d=(u,x/G)`. Given a live pair with `sr|F(B)` at some `B∈Ω` outside E, the following lifts with `T=p` attain the unrestricted minima at their respective levels:

    k₀=(p+4A²)/t,          G=1,   u=A,           (credit,debt)=(1,A),
    k₁=(p+4H²B²/g₀)/M,     G=g₀,  u=(H/g₀)B,    (H,B),
    k₂=(p+4C²b²/g)/m,      G=g,   u=(C/g)b,     (C,b),   C=(m+1)/4.

Here choose m **after** B, so `B|C`; `A|H`, `B/b>X/2`. The old credit H need not divide C, and no denominator is retained by requirement. At the first level `t x₀=p(t+1)/4+A²`, so (1) gives the gcd. At the second `4H≡1 mod M` and `M|F(B)` give integrality, and `x₁=H V`, `M V=p+(H/g₀)B²`, `(V,B)=1`. At the third use the same calculation with `m|b²+4pg`, `m≡−1 mod 4g` by parity. All levels are `3 mod 4` and direct, with `Gu²,x/k` and debts `p^o(1)` versus `k=p^{1−o(1)}` since `log m=O(nl)=o(L)`; the squarefree coefficients and debts greater than one permit CHARGE §3 (2). The distinct debts also distinguish the levels. Thus a single such hit suffices for two strict decreases. It does **not** solve the payment test at b.

**Alternative if there is no such hit.** Take all ordered distinct low prime pairs `s,s′` and `B∈Ω` with `ss′|F(B)`, counting each triple once. Write `N(B)` for the number of low primes dividing F(B) and `N′(B)` for the high count. Fix any ordering of the two roots at each pool prime **before** drawing the triples. On their uniform law, outside an event of probability `O(ε)` which may depend on that ordering, simultaneously:

* `B∈E` and `N(B),N′(B) ≥ Z^.05` (at the special bank replace `Z^.05` by `n^.48`);
* for each `h≤exp(w^.02)` coprime to D, every unit class modulo h, and each of the two positions in that fixed ordering, the number of low primes counted at B with that class and orientation is `(1+O(ε)) N(B)/(2φ(h))`. Likewise high with `N′(B)`; moreover `N′(B)=(1+o(1))N(B)`.

An orientation specifies which position the root B occupies; no common good set for all orderings is asserted. The event also includes the existence at B of a live cross pair. Thus this concerns actual earlier locked debts, not just integer candidates. In addition, for all but an `O(√ε)` fraction of the progressions obtained by taking the low pair and one of the `4·2^J₀` roots modulo `P₀ss′`, **all but an `O(√ε)` fraction of the rough members** in `(Y,2Y]` meet these conclusions. Each such progression has `≫U²/log Z` rough members. This last assertion is about nearly full progressions after sieving, not all consecutive terms. The low-low labels have `P₀ss′≤4Y/U²` and cannot provide the exhibited initial strict drop themselves.

The idea is to force the cross term close to equality in Cauchy **on the exceptional set**, paying for the large diagonal on that set only. The price of reaching this endpoint is that the two pools must have nearly equal logarithmic sizes. We next justify the sparsity, the launch, and all three moments in that order.

## 2. Absolute sparsity input

Put `D₀=2^J₀`, `ρ=∏_{z≤Z, z prime, z∤P₀}(1−1/z)`, `W=Y D₀ ρ/P₀`, so `ρ≫1/log Z`, `W=Y n^{−o(1)}`. We use

    |E∩Ω| ≤ W Z^−.115,      or ≤ W n^{−1+o(1)} for the special bank.      (2)

For clarity, the first is the absolute part of TENSOR §8 **without converting to incidence mass**. Its proof works at the present P₀: the `D₀` classes modulo P₀ are units, and `log P₀=O(w^1.18 log w)=o(log n)`. In detail, discard nonsquarefree B at cost `O(D₀Y/(P₀ Z)+D₀√(Y/P₀)+√(YP₀))` (including per-class rounding) by counting multiples of `z²` in each class for `Z<z≤√(Y/P₀)` and ignoring classes for larger z. At squarefree B a miss forces the near character of TENSOR §§1,7, omitting at most four bank primes dividing B. For conductor `d≤Y/P₀`, writing `d=uv` with v an active prime, use its (7) for each u and dyad of v, with `≤3Y/(P₀d)` multiples per class. This costs `(D₀Y/P₀) Z^{−1/6+o(1)}` by harmonic summation. At larger d, if an active prime `v>n⁴` occurs apply (7) at `u=B/v` without imposing classes, at cost `Y n^{−1/2+o(1)}`. Otherwise the `n⁴`-smooth divisor count of §8 costs `Y exp(−c l/log n)` for some absolute c by Rankin, since `log(Y/P₀)∼2l`. These are sufficient for (2). For the second version DIRECT §7 with TENSOR §9 gives the absolute bound `Y n^{−1+o(1)}` on Z-rough B: it spends the tags on the residual divisor with one prescribed sign. No use is made of the incidence cutoff there.

## 3. Activating almost every cross label

For each s and even if r is additionally restricted to one unit class modulo `h≤exp(w^.02)`, `(h,D)=1`, all but a proportion `O(exp(−.4w))` of the high primes in that class give a live pair. We will not require any prime distribution after imposing `sr|F(B)`.

Use primes t in (1) split for `−p` with `(t+1)/4` free of primes `≤Z`. Their reciprocal mass is `≫1/(l log Z)`. Indeed the class `3 mod 8` makes the quotient odd. On an odd squarefree index `d≤L` the extra condition `d|t+1` has main density `1/φ(d)` in this split class and GRH error `O(L⁶)` per index, by projection in the class and the twist ramified at p. The total error `O(L⁷)` is negligible against `L⁸/(l log Z)`; use the lower linear sieve with odd-prime densities `1/(z−1)` and `log L/log Z→∞`. This is the same GRH estimate as CUT §1, here with the plus sign in the sieve.

For each t and `j|J` choose one reduced residue

    M≡−1±2j√(−p) mod t.

One orientation at least is nonzero. These `τ(J)` residues are distinct even allowing different signs because `2J<t`. They are unit conditions on r as `t∤P₀s`. Over r in the chosen pool and class, each event has probability `(1+O(X^−.3))/(t−1)`, and for two distinct t the joint probability is the product of the main probabilities up to the same relative error. Indeed `D h t t′≤X^{.016+o(1)}` up to absolute constants, `R=X^{1+o(1)}`, the splitting twist is nonprincipal at p and the GRH log-weighted error `O(√R L²)` per class permits this relative precision also after partial summation. Distinct choices at the same t are disjoint. The expected number is `≫τ(J)/(l log Z)`. Since `τ(J)=2^{⌈10w⌉}` and `l=e^w`, the mean is `≥exp(5w)` for large p. Variance bounded by the mean plus `O(X^−.3)` times its square implies a miss probability `O(exp(−5w))` by Chebyshev.

For each occurrence the gcd exclusion in (1) fails only at primes `z|(t+1)/4`, all `>Z`. Such a z is coprime to `D h P₀ s t` by size and asks for `M≡−1 mod z`. The same GRH calculation with z instead of the second t bounds the probability by `O(1/(tz))`. Summing over `O(l)` prime factors and over all t,j costs `O(τ(J)l/Z)` even using `∑1/t=O(1)`. This proves the assertion, including for any restriction on s.

## 4. Counting the two primes at the CRT endpoint

We use cells i consisting of one pool, an optional additional reduced class modulo `h≤exp(w^.02)` coprime to D, and one root orientation or both. Write `c_i∈{1,2}` for the number of orientations, `X_i(B)` for the count of allowed primes dividing F(B) at those orientations, and

    λ_i = ∑_{s in the cell's prime set} c_i/s.

By the GRH prime count as in §3, `λ_i≍1/(φ(D)φ(h)l)` with h=1 if unrestricted. Within each pool the ratio to its full λ is `(1+O(X^−.3)) c_i/(2φ(h))`; the two full λ's have ratio `1+o(1)`. In particular `λ_i≥exp(−O(w log w))`.

For any two cells, counting **distinct primes only**, the total number of ordered pairs at all `B∈Ω` is

    (1+O(ε^10)) W λ_i λ_j.                                          (3)

This applies to two low, two high or one of each. The high–high case is needed for the high-cell `S_j` upper bound in §5. In the cross case it still holds after restricting to live pairs. We give the root estimate to check the high-high case where the label can exceed Y by a factor `4U⁴`.

Fix the two primes `s,r` distinct for the moment, the two selected roots, and write `M=P₀sr`. For each `d≤Z^{⌊w^.06⌋}` prime to P₀ count `d|B` in the interval before rough sieving. The roots for `B=d y` fix one class at each s,r and vary over all `D₀` sign choices at P₀. Ignoring the fixed phases at s,r, the absolute value of the normalized Fourier coefficient on `y/M mod 1` at frequency j is the product over `z|P₀` prime of

    |cos(2π j α_z (d (M/z))⁻¹/z)|,

where `α_z` is a unit root of F modulo z. Take `T=exp(w^1.17)` and `1≤j≤T`; at most `O(w^1.17/log w)=o(J₀)` of those z divide j. Omit also the factors `z|h`, where h is the extra modulus of the r-cell: there are `O(w^.02)=o(J₀)` of these. With s fixed, r in its cell is equidistributed on units modulo the remaining part of P₀ with the relative GRH error of §3 (`D h P₀=X^o(1)`, and D is coprime to P₀). The average of the nonnegative product is at most `(1+o(1)) 2^{−(J₀−o(J₀))/2}`: each inverse at a surviving prime is uniform independently in the complete model, and the cosine second moment there is at most `1/2`. Dropping `r=s` for an upper bound is harmless since the product itself is defined also at that value. The estimate does not need an orientation equidistribution theorem at s or r.

By Erdős–Turán and Markov, outside a proportion `O(T^−.4)` of prime pairs, discrepancy is `≤T^−.4` simultaneously at all d (there are `exp(O(w^1.16))` choices). Count whole turns and the remaining interval separately if `Y/(d M)>1`. The count for each such d equals

    D₀ (Y/(d M) + O(T^−.4)).

No P₀-prime divides B. Truncate inclusion-exclusion on the remaining primes through Z at the last even and odd orders `≤⌊w^.06⌋`. By Mertens the sum of densities is `O(log w)` and the alternating bounds differ by at most `(C log w)^k/k!` for `k=⌊w^.06⌋`. This is `o(ρ ε^10)`. The accumulated discrepancy error is `o(D₀ ρ ε^10/U⁴)`. Thus the desired count for each orientation is `(1+O(ε^10)) D₀ ρ Y/M`. At the discarded prime pairs the trivial bound is `D₀(1+Y/M)` per orientation, still negligible on average since `Y/M≥1/(4U⁴)`. Omitting the diagonal from the product of reciprocal sums costs relative `X^{−1+o(1)}` or less. In a cross cell the proportion failing §3 is `O(exp(−.4w))`; on the good-discrepancy pairs we charge the above **relative** count (sizes within dyads vary by bounded factors), not the trivial `D₀` bound. This proves (3).

## 5. Forcing equality on a sparse set

Suppose there is no hit in §1. Let `E₀⊆E∩Ω` consist of B with `sr|F(B)` for at least one live cross pair. **Every** live cross observation is at such a B by the arithmetic transfer, so (3) gives for any low i, high j

    ∑_{B∈E₀} X_i(B) X_j(B) ≥ (1−O(ε^10)) W λ_i λ_j.                 (4)

For each cell write `S_i=∑_{E₀} X_i²`. By (3) for the same cell twice,

    S_i ≤ (1+O(ε^10)) W λ_i² + √(|E₀| S_i).

The second term charges the diagonal **on E₀**, not on the ambient interval where it could dominate. By (2), `√(|E₀|/W)/λ_i=o(ε^10)`. Solving the inequality gives `S_i≤(1+O(ε^10))Wλ_i²`. Cauchy in (4) forces the matching lower bound for each cell. Thus, writing `L_i=X_i/λ_i`,

    ∑_{E₀} (L_i−L_j)² ≪ ε^10 W

for opposite pools, hence for any two cells by the triangle inequality. Moreover the whole diagonal on E₀ is `o(ε^10 W λ_i²)` by the same estimate, so almost all the **factorial** moment (3) for each cell is on E₀. This last transfer to a single pool is not an assumption that same-pool labels can be activated.

Use i the full low pool and weight by `N(B)(N(B)−1)` as in §1. The probability outside E₀ is `O(ε^10)`. Within E₀ and `N>0`, the probability of `|L_j/L_i−1|>ε` for any fixed j is `O(ε⁸)` by the last square bound, since `N(N−1)≤λ_i² L_i²`. There are `O(exp(2w^.02))` cells, absorbed by the announced error. The cost of `N<2 Z^.05` on E₀ is `≤4Z^.1 |E₀|`, negligible against `ε W λ_i²` by (2); the same is true with `n^.48` for the special bank. This proves the multiplicities and class assertions.

Finally for a fixed low pair and each root class, the progression count is `(1+o(1))ρ Y/(P₀ss′)` uniformly: use the same elementary Bonferroni argument at order `⌊w^.025⌋`, with rounding at most `Z^{⌊w^.025⌋}=o(ρ U²)`, since `Y/(P₀ss′)≥U²/4`. Thus converting from the triple law to equal weights on the progressions loses at most an absolute factor for the mean exceptional fraction. Markov gives the last assertion.

## 6. Gap and screens

Even counting factorial moments now places almost **all** the second moment in the exceptional set under nonexistence of a bridge. It does not show the concentration impossible. At B the size bound still permits `O(L/l)` low primes, far above both lower cutoffs. The product of three low primes has size `Y^{3/2−o(1)}` and the extra discrepancy margin `T^c` here is only `Y^o(1)`. Thus this argument cannot simply take one more such factor. A useful sufficient test is to prevent this much concentration **on just the subcritical low-low list**, even one fixed cell, by a relative loss larger than the errors in §5. No relative independence with the bank test is proved.

F1: The launch t split for `−p` at `3 mod 4` fails at an odd unit square. F2: The coefficient 4 and label `4H−1` are literal; no extra even-factor target or conclusion for 8/131 or 8/241. F3: Primality enters the sign twists and the gcds; nothing predicted at 4545. F4: These are unpaid locks, not ★, López or II₁ and not a restricted hit at 409,2521 or 3361. All estimates including the near-square case keep p fixed. Both sets of primes in an actual label divide one and the same quadratic; the only factors used at the destination come from its own bank. The step beyond absolute receiver-density counting is the transfer (4) back to a **different**, unlaunched and subcritical moment. It does not break the final tied-divisor condition at b.

## 7. A common half: transfer across arities

Use the **ordinary** fixed bank and E of §1. Make a fresh choice of earlier law, keeping `L,X,l,w,Y,n,Z,ε,J,J₀` as there. For §§7–8 put

    U=exp(w^1.155),   K=⌊w^.01⌋,   D=8J,   P_*=(w^40)^J₀,   V=Y/P_*.

We take p sufficiently large, in particular `K≥100`. Use an even number `J₀` of tags of class `3 mod 8` as in §1 but in the shorter interval `(w^40,w^40(1+w^−2)]`, so `P₀/P_*=1+o(1)`. Choose g₀ among 1,2 with at least half the tag class split, then the tags as in §8. The simultaneous transfer includes at least `2,3,6` and every multiple of 4 up to 100; it includes larger arities through K subject to the pool condition below. A pigeonhole in the small-prime dyads alone could give one g₀ for at least half of them but need not give this **same** g₀.

Define low dyads `(V^{1/r}/U,2V^{1/r}/U]` of primes split for `−pg₀` in the following classes:

* `r=2`: `1 mod D`; `r=3,6`: `−1 mod D`;
* `4|r`, `4≤r≤K`: `3 mod 8`, `1 mod J`, retaining the pool if it has at least a quarter of the untwisted count in this class.

After fixing P₀ take the high pool in the dyad starting at `V^{1/2} U^{2K}` in class `−P₀⁻¹ mod D`, split for `−pg₀`. This unit class is `7 mod 8` since `P₀≡1 mod 8`, but we need not have `P₀≡1 mod J`. Assign it order 2; give low r order r. Write `N_i(B)` for the number of primes in pool i dividing `F(B)` and `λ_i=∑2/s` over that pool. Use Ω, W as earlier for the new P₀. The low r law weights B in Ω by the falling factorial `(N_r(B))_r`, counting ordered distinct primes, and the high law weights by `(N_+(B))₂`. Here `(m)_r=m(m−1)…(m−r+1)`.

**Transfer.** If the following live tests have no bridge to b, every one of these low laws has total variation distance `O(ε⁵)` from the same high law:

    one high, together with either
        one low 2,    or one low 3 and one low 6,    or r/2 distinct low r (4|r).

Use as M the product of those primes times P₀. Each low product is 1 modulo D: for the last case each prime is 1 modulo J and their number r/2 is even, giving 1 modulo 8 as well. Thus `M≡P₀·(−P₀⁻¹)≡−1 mod D` and `Y U < M ≤ Y U^{3K}`. In particular `J|H`, as required for (1). The high class is fixed before sampling, coprime to D, and `D` is coprime to P₀ and all launch t. Hence the projections on units modulo P₀ and on the launch classes in §§3–4 still apply; the high–high moment needs no launch. The transfer arithmetic of §1 is unchanged. The high prime has scale `X^{1+o(1)}`. For the small low factors the prescribed class without the split test has the usual PNT size by Dirichlet GRH since `log D=O(w log w)` and `log(V^{1/r}/U)≫l/K`. For `r≤100` the split test itself gives half asymptotically by the same GRH estimate at p (`V^{1/r}/U≥L^{20−o(1)}`). For larger r no such estimate at p is made. In all retained pools `λ_i≥exp(−O(w log w))`.

**Proof.** For every low r,

    ∑_{B∈Ω} (N_r(B))_r = (1+O(ε^10)) W λ_r^r.                       (5)

Indeed, the product of r distinct low primes times P₀ is `≤2^{r+1}Y/U^r`. Each root progression has normalized length `≥U^r/2^{r+1}`. In the last Bonferroni argument of §5 use order `⌊w^.05⌋`: its rounding `≤Z^{⌊w^.05⌋}` is `o(ρ ε^10 U²)`, and its factorial error is `o(ρ ε^10)`. The error of removing repeats from the product of reciprocal sums is negligible: at most `O(K² max_s(2/s)/λ_i)` relatively in one pool. The mixed live and high-high counts have the corresponding same asymptotic, with product of the respective λ's. To see it fix all but the high prime (one high in the high-high case). For the mixed test use (1) as in §3, omitting t equal to a fixed factor, at most K deletions costing `O(K/L⁸)` in reciprocal mass. Each remaining t gives the same distinct unit prescriptions. When a fixed factor divides `(t+1)/4`, the gcd exclusion is automatic at that prime; all other exclusions have the §3 bound. The estimate of §4 uses only equidistribution of the last high prime mod P₀. All fixed pool primes are above `Z^{⌊w^.06⌋}` by size. Its discrepancy bounds still suffice since `4K log U=o(w^1.17)` even at the high-high product. Every orientation gives the same estimate, so there is no loss from summing them. A fraction `O(exp(−.4w))` of launch misses for each fixed tuple costs the same order relatively on the good-discrepancy pairs. This proves the claimed mixed counts.

Let `E₁⊆E∩Ω` contain just the B occurring for any live mixed test (all must be in E by nonexistence of a bridge). For pool i of order r put `T_i=(N_i/λ_i)^r`, `S_i=∑_{E₁} T_i/W`. Since `m^r−(m)_r≤r²m^{r−1}`, (5) and Hölder give

    S_i ≤ 1+O(ε^10) + r² λ_i^−1 (|E₁|/W)^{1/r} S_i^{1−1/r}.

The coefficient of the last term is `o(ε^10)` even at `r=K` by (2): `log Z/K≥w^1.09` whereas `log(1/λ_i)=O(w log w)`. Thus `S_i≤1+O(ε^10)` and the diagonal on E₁ is negligible. For each mixed test denote by `a_i` the proportion of its total reciprocal order contributed by pool i (multiplicity divided by order). These weights sum to 1, are at least `1/6` when positive and equal `1/2` for the high pool. The live count gives

    ∑_{E₁} ∏ T_i^{a_i} ≥ (1−O(ε^10))W.

Arithmetic-geometric mean forces `S_i=1+O(ε^10)` for each participating i. Moreover the pointwise gap between the weighted arithmetic and geometric means is at least `∑_{i<j} a_i a_j (√T_i−√T_j)²`, by applying the same inequality to the square roots. Thus every participating low i has `∑_{E₁}|T_i−T_+|≪ε⁵ W` by Cauchy. Removing the diagonal there and inserting the missing factorial mass off E₁ costs `O(ε^10 W)` in these normalized densities, proving the total variation assertion. Hence any event on B of probability `1−O(ε)` under one law holds at that probability under every other. At each low r it also holds on all but an `O(√ε)` fraction of the rough members in all but an `O(√ε)` fraction of the progressions: use (5) and Markov as in §5, now with reciprocal product weights on prime tuples and uniform weights on roots.

In particular there is genuine proportionality across those log sizes. Under the high law use the high value `T_+(B)`. Except with probability `O(ε)`, simultaneously over participating low r,

    N_r(B)/λ_r = (1+O(ε/r)) T_+(B)^{1/r}.

Indeed off E₁ the high factorial mass is negligible. On E₁ the high factorial density is bounded by `(1+o(1))T_+/W`, so the last absolute-difference bound controls `|T_r/T_+−1|>ε` at cost `O(ε⁴)` per r. Now take r-th roots and use `K ε⁴=o(ε)`.

## 8. The quadratic veto on the cubic law

Here N denotes the low-3 count `N₃` of §7, not §1's low count. Suppose there is no chain of two strict drops to b with all minimum debts `≤exp(C l²/w^1.1)` for a sufficiently large absolute C. This implies §7's no-bridge hypothesis: the largest debt of any such §1-type bridge in §7 is `≤Y^{1+o(1)}`. For a suitable choice of the tags the following then holds under **each** law of §7 with probability `1−O(ε)`:

    N≥exp(.01J₀),  and there is a squarefree d>1 dividing B such that
    (d/r) is constant over r|P₀ prime,    (d/q)=−1 for all N low-3 primes q at B.      (6)

Compare [SPLICE](SPLICE.md) §7.2 (`141cdf529`), which uses a modified low-pair law and obtains one odd character (12) on all prime factors through the corresponding cutoff, including a sign at every incident high prime. We do not obtain those stronger sign conclusions here. The additions here are the cubic and cross-arity laws, the lower bound on N in (6) and the veto first moment (8).

Here SPLICE §§1–3 applies with the low-3 primes, which are `7 mod 8` and in `(L^600,L^700)`. To check the changes take its even `K_sp=4·10⁶`: (8) there still needs only `K_sp+ω(B)+1` distinct primes if no veto exists. Its product m has `L^{600 K_sp}<m≤L^{701(K_sp+ω(B)+1)}`. This suffices for `y²=o(m)`, `G/D₀>y`, since `600 K_sp>2·355000000+4011` with SPLICE's notation, and for `log G≪l²/w^1.1`. The q's are again above BACKBANK's primes and the tags below. No use of the incoming launch is needed for this splice: it replaces B by y. The remaining congruences, sign argument and unrestricted locks are exactly SPLICE §§2–3. Thus lack of such a path implies a veto when `N≥K_sp+ω(B)+2`. Smaller N cost `o(ε)` on the cubic law: outside E₁ use §7, inside use (2), `ω(B)≤log(2Y)/log Z` and (5).

**Choosing the tags.** The short interval for tags has the ordinary class size by Dirichlet GRH, and at least half the class is split for the chosen g₀. For all squarefree `1<d≤exp(w³)` supported above Z, the functions `(r/d)` on the whole tag class have mean `o(1)` and pairwise inner products `o(1)` uniformly. Indeed the twists at 8 remain nonprincipal, and even the full-interval GRH errors `O(w^20 (w³+log w)^2)` in log weights are negligible at length `w^38`. As in SPLICE §5, projecting the centered indicator of the split subpool of relative size c onto any two such functions shows at most one d has split mean above .9 in absolute value: `2(.9c−o(1))²>(1+o(1))c(1−c)` for `c≥1/2`. Call it `d_*` if present. Draw the tags independently from this subpool. Repeats cost `o(1)`. For any other d the probability of constant sign is `≤2(.95)^J₀`; reciprocity only introduces a common sign. Summing with weights `1/d` costs `O(w³(.95)^J₀)`. Thus distinct tags can be fixed with

    ∑_{1<d≤√(2Y), d≠d_*, constant sign} 1/d ≤ exp(−.04J₀),           (7)

restricting d to squarefree integers supported above Z. Indeed beyond `exp(w³)` the same bound follows deterministically with room: count complete periods modulo P₀ with at most `2^{1−J₀}φ(P₀)` classes and use dyadic summation (`log P₀=o(w³)`, `log Y=2l`). Delete B divisible by one fixed prime of `d_*` at cost `o(ε)` in the cubic law: each low triple progression has length `≫U³` and the proportion is `O((1/Z+1/U³)/ρ)` by counting before sieving, or zero when that prime divides the modulus. Call the remaining set of B in Ω admitting (6)'s veto V₀, without any requirement on N.

**First moment.** We have

    ∑_{B∈V₀} N(B) ≪ W λ₃ exp(−.035J₀).                             (8)

For `d≤√(2Y)` fix one low q and impose `d|B` in the `2D₀` root classes of B mod `P₀q`. A common prime with d is impossible. The rounding is absorbed since `d P₀q≤Y^{5/6+o(1)}`. Sum using (7). For larger d write `e=B/d≤√(2Y)`. At each prime r of P₀ the two roots for B have opposite Legendre signs as `r≡3 mod 4`. Fixing e and the common sign of `(d/r)` prescribes the root at every r by `(B/r)=(d/r)(e/r)`. Thus at most four classes modulo `P₀q` survive for each e, with the same rounding bound when imposing `e|B`. Summing the harmonic cost gives `O(Y λ₃ l/P₀)`. Both costs fit (8) since `D₀=2^J₀` and `log(l/ρ)=O(w)=o(J₀)`. This avoids the missing range near `d≈√Y` that would occur with the low primes of §1, where `P₀Q>√Y`.

On V₀ the part `N<exp(.01J₀)` of the factorial third moment now costs at most `exp(.02J₀)` times (8), negligible relative to `Wλ₃³`. This proves (6) on the cubic law and then on the others by §7. Also `#{B∈V₀:N≥1}≪W λ₃ exp(−.035J₀)` by (8), sparser than the ordinary-bank bound (2) but still giving only a power of w in the logarithmic saving. The estimate (8) only used the tag half of the test; it does not rule out a single adaptive veto on all the observed primes.

**Where the arity transfer stops.** For log sizes `Y^{α_i+o(1)}` and multiplicities `m_i` the endpoint `∑m_i α_i=1` leaves no room in this use of Hölder: moment orders `r_i` with `α_i r_i≤1` and `∑m_i/r_i=1` require equality in every occupied coordinate. Interpolating moments by their two adjacent integer estimates still needs the upper order, beyond the CRT range unless there is slack. Even at exact reciprocal exponents, the diagonal in §7 needs `r log(r²/λ_i)` smaller than the available log sparsity. To reach `log q=w^{O(1)}` at this Y would require `r≥l/w^{O(1)}`, exponential in w, against only powers of w in that sparsity. Even using the special-bank bound or a bank threshold `exp(w⁴)` in place of `exp(w^1.2)` would not by that substitution alone change the mismatch. No use of a changed bank theorem in the proof.

For a mixed product with a tiny bin, squaring it can simply repeat the same tiny prime. At a putative normalized occupancy `λ_i δ^{−α_i}<1` the neglected diagonal cannot be small: `N_i²≥N_i` pointwise. As a diagnostic on *factorial moments alone*, put a set of probability δ in an abstract model and, there, independent Poisson variables of means `λ_i δ^{−α_i}`, zero off the set. Every nonempty mixed factorial moment is exactly `δ^{1−∑m_i α_i}∏λ_i^{m_i}`. All exactly critical ones agree with the full-model main terms despite total concentration. This is not a model for the actual root progressions, extra marks or the measured errors at slightly shifted scales. The current AP assertion has no bound precluding exceptionally many repeated intersections. A transfer against the adaptive `(d/q)` signs on the **third** moment, rather than a fixed partition test or (8), is still missing.
