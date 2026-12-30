# SOLID — what concentration would force below the launch threshold

## §0

Result: For **one fixed destination bank** at one sufficiently large hard prime, either a two-drop bridge among unrestricted minima exists, or its absolute exceptional set must capture almost the full **off-diagonal** second moment of a much smaller prime-divisor count, even on labels `≍Y/U²` too small to launch. Almost every such root progression has almost all its rough members in the exceptional set. On the resulting pair incidence law the per-debt prime counts are large and balanced, even for prescribed classes and root orientations (§§1,5).

Label: CONDITIONAL on [TENSOR](TENSOR.md) §§3,7–8 (`f0cc18dc8`, including Dedekind ERH, Kummer theory and the primitive Hecke explicit formula there), [KIT](../z132/KIT.md) §2 / [CUT](../z132/CUT.md) §§1–2 and [CHARGE](../z129/CHARGE.md) §3 at `64dabdfcc`, Dirichlet GRH and the classical GRH prime-character error used there, the lower linear sieve, Mertens, PNT, Bonferroni, CRT, Erdős–Turán and elementary inequalities. Stronger size parameters for [DIRECT](DIRECT.md) §7's modified bank (`daa9aac62`) relative also to that section and TENSOR §9. External Lean verification reports for the two GRH inputs: [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2 and [z99 LIT_UPDATE](../z99/LIT_UPDATE.md) §1; unrefereed; deductions not formalized. No Hughes input **given** the bank. Sibling links resolve on integration.

Scope: New earlier labels and a new launch rule, not a bound for the old `I(B)`. No proof of a hit, no exclusion of high multiplicity, no payment or ES conclusion, no effective onset or priority assertion.

Review: none.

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

**Alternative if there is no such hit.** Take all ordered distinct low prime pairs `s,s′` and `B∈Ω` with `ss′|F(B)`, counting each triple once. Write `N(B)` for the number of low primes dividing F(B) and `N′(B)` for the high count. On the uniform law of these triples, outside probability `O(ε)`, simultaneously:

* `B∈E` and `N(B),N′(B) ≥ Z^.05` (at the special bank replace `Z^.05` by `n^.48`);
* for each `h≤exp(w^.02)` coprime to D, every unit class modulo h, and **each** choice of root orientation, the number of low primes counted at B with that class and orientation is `(1+O(ε)) N(B)/(2φ(h))`. Likewise high with `N′(B)`; moreover `N′(B)=(1+o(1))N(B)`.

At each prime s the two roots of `F≡0 mod s` may be ordered in any fashion **before** drawing the triples; an orientation specifies the root of B. The event also includes the existence at B of a live cross pair. Thus this concerns actual earlier locked debts, not just integer candidates. In addition, for all but an `O(√ε)` fraction of the progressions obtained by taking the low pair and one of the `4·2^J₀` roots modulo `P₀ss′`, **all but an `O(√ε)` fraction of the rough members** in `(Y,2Y]` meet these conclusions. Each such progression has `≫U²/log Z` rough members. This last assertion is about nearly full progressions after sieving, not all consecutive terms. The low-low labels have `P₀ss′≤4Y/U²` and cannot provide the exhibited initial strict drop themselves.

The idea is to force the cross term close to equality in Cauchy **on the exceptional set**, paying for the large diagonal on that set only. The price of reaching this endpoint is that the two pools must have nearly equal logarithmic sizes. We next justify the sparsity, the launch, and all three moments in that order.

## 2. Absolute sparsity input

Put `D₀=2^J₀`, `ρ=∏_{z≤Z, z prime, z∤P₀}(1−1/z)`, `W=Y D₀ ρ/P₀`, so `ρ≫1/log Z`, `W=Y n^{−o(1)}`. We use

    |E∩Ω| ≤ W Z^−.115,      or ≤ W n^{−1+o(1)} for the special bank.      (2)

For clarity, the first is the absolute part of TENSOR §8 **without converting to incidence mass**. Its proof works at the present P₀: the `D₀` classes modulo P₀ are units, and `log P₀=O(w^1.18 log w)=o(log n)`. In detail, discard nonsquarefree B at cost `O(D₀Y/(P₀ Z)+√(YP₀))` by counting multiples of `z²` in each class for `Z<z≤√(Y/P₀)` and ignoring classes for larger z. At squarefree B a miss forces the near character of TENSOR §§1,7, omitting at most four bank primes dividing B. For conductor `d≤Y/P₀`, writing `d=uv` with v an active prime, use its (7) for each u and dyad of v, with `≤3Y/(P₀d)` multiples per class. This costs `(D₀Y/P₀) Z^{−1/6+o(1)}` by harmonic summation. At larger d, if an active prime `v>n⁴` occurs apply (7) at `u=B/v` without imposing classes, at cost `Y n^{−1/2+o(1)}`. Otherwise the `n⁴`-smooth divisor count of §8 costs `Y exp(−c l/log n)` for some absolute c by Rankin, since `log(Y/P₀)∼2l`. These are sufficient for (2). For the second version DIRECT §7 with TENSOR §9 gives the absolute bound `Y n^{−1+o(1)}` on Z-rough B: it spends the tags on the residual divisor with one prescribed sign. No use is made of the incidence cutoff there.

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

This applies to two low, two high or one of each. In the cross case it still holds after restricting to live pairs. We give the root estimate to check the high-high case where the label can exceed Y by a factor `4U⁴`.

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
