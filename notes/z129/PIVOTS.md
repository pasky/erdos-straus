# PIVOTS — two decreases from jointly designed Type I projections

## §0

Result: At every sufficiently large prime `p≡1 (8)` three jointly chosen Type I projections below p have all prime signs and exact remainders `D₀,D₁,D₂` of sizes `p^(.2+o(1)), p^(.2+o(1)), p^(.16+o(1))`. Each later projection pays the previous remainder. The first decrease `D₁/D₀≤exp(−.001J)`, `J=⌊log p/(200 log log p)⌋`, saves only a subpower; the second saves a power but `D₂>1`. Including a supplied odd `1≤M≤E=exp(J/10⁶)` in the first payment is bookkeeping: `D₀≫M`, no earlier x or ratio is retained, and `M=1` loses neither decrease. Payments are **not cumulative**: M and d are required only on row 0, Q is paid on row 1 and need not be retained on row 2.

Label: PROVED rel. Dirichlet GRH (Lean-checked input reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2, unrefereed; deductions not formalized), the GRH prime-character estimate, reciprocity, Erdős–Turán, quadratic Gauss sums, Weil–Estermann, divisor bounds and elementary quadratic ideals. The short-root argument is adapted from [z128 DEFECT](../z128/DEFECT.md) §3, the form step from [z116 REMDESC](../z116/REMDESC.md) §17. No effectivity or priority claim.

Scope: At prescribed p, not from arbitrary starts or from any minimum. Compare [z128 DEFECT](../z128/DEFECT.md) §4 (two whole-cofactor transfers) and [z128 SWAP](../z128/SWAP.md) §§1–4 (joint old-price payment). Here M can be prescribed, all three levels are below p, and both the paid modulus and the remainder shrink from row 1 to row 2 via a binary form count. As in DEFECT, the comparison is with designed lifts, not least costs. No cap or ES conclusion.

Result (§4): For almost all input primes, uniformly in the launch, almost all eligible choices of R forbid the terminal equality for **every** B on that pivot, even though (1) is still available. PROVED: the `O(X/log⁴ X)` exceptional-set bound is unconditional and elementary (relative density by fixed-class PNT); only the lower count `E^(9+o(1))` of eligible R needs the GRH estimate in this comparison. Asymptotic, no numerical onset.

Scope (§4): One fixed R per pivot, any G,B; the obstruction applies only to exits requiring completion at one of R's three faces. It does not exclude adaptive R or other exits.

Result (§5): For each sufficiently large such p and each eligible R, almost none of the distinct B supplied allow any choice of U in (1)'s range to be wholly paid at a new level `UV` at price `g v≤U^.62`, even changing g and type. This tests short roots useful for §3's exponent 1.6. Larger prices, in particular `(U^.622,U)` relevant to cheaper refits, exceptional joint choices of B, partial payments and restarts are not excluded.

Label (§5): PROVED rel. §0 inputs: the supply lower bound uses §2's probability estimate, **not just (1)**, with Stirling and divisor bounds; §3 supplies the sign conditions. The upper count alone is unconditional and elementary. Asymptotic margin `p^.0003` up to subpowers; no effective onset.

Review: Cross-lab Opus A–D, all ACCEPT-WITH-FIXES.

* At `f1bceddb6`, [A](../../data/z129/xreview/REVIEW_PIVOTS_OPUS.md) `0432715b1` and [B](../../data/z129/xreview/REVIEW_PIVOTS_OPUSB.md) `7aa73e826` checked §§1–3 by hand, including the original §2 exponents and conditioning, §3 completion and gcd ranges. Toy replays: A 269 chains (levels above p), 1,806 payment identities, local and complete sums; B eight chains (ninth stopped above p), five complete-sum moduli and CRT cosine checks. Neither tested the short-root scales numerically.
* At `017f5b5ee`, [C](../../data/z129/xreview/REVIEW_PIVOTS_OPUSC.md) `27fe8210b` checked the §1 tie clarification and §4 supplement only, including the three slot counts and next-test algebra; replays included 2,889 two-divisor comparisons, 297 U=1 instances and 9,000 next-test trials. No recheck of the analytic supply.
* At `8d82cc109`, [D](../../data/z129/xreview/REVIEW_PIVOTS_OPUSD.md) `dec237fe9` checked §5, the §1 U-congruence and **re-parametrised §2** (`m=⌊J/10⌋`, `Y=(log p)^200`, conditional probability `1−o(1)`), not §3's count or §4. Replays: 35,594 two-type trials and 25 toy refits. All trials test algebra, not asymptotics. No independent Lean replay, explicit onset or external priority check. Corrections below, including §3's missing `(n,B)=1`, not re-reviewed.

Triage: NULL (positive partial step); §4 BARRIER-SCOPED (merge with the prescribed-label obstruction of SCARCITY §4 / z126 TWINS), §5 a scoped cost of non-adaptive choice.

STATUS delta: none

|Screen|Where|
|---|---|
|F1 odd squares|The negative prime G is essential. For a square unit p at an odd G prime, `(p/G)=−1` is impossible.|
|F2 numerator eight|The partial-payment mechanism is numerator-uniform in form (`4G` replaced by `mG` with adjusted signs); no 4-specific exit is shown. Only sufficiently large p are considered, with no `D=1` conclusion. No claim for 8/131, 8/241 or the C-even line. A continuation would need to distinguish numerators or justify a threshold.|
|F3 composite zeros|Primality gives the Legendre character and coprimality here. Analogous steps may survive at nonsquares with Jacobi `(G/n)=−1` and auxiliaries prime to n; no composite extension or exit is claimed. A restricted exit must respect the known composite zeros, including 4545.|
|F4 restricted primes|No positive integral triple is inferred, let alone ★, a López line or a fixed-gcd solution at 409, 2521 or 3361.|

## 1. What is actually paid

For odd prime G and `k≡3 mod 4`, `0<k<p`, take `x=(p+k)/4=Ga b` with a,b positive. The ratio

    W=p a/b ≡ 4G a² mod k

uses actual divisors: `(pa)b|px`. Since `(x,k)|p` and `k<p`, b is a unit mod k. Its **remainder** is `D=k/gcd(k,4Ga²+1)`, so the paid projection has modulus `k/D`, with valuations counted. The sign of W agrees with −1 at each prime of k if `−G` is square at each. Only `D=1` pays ES by this ratio: then with `j=(pa+b)/k` take `x, j px/(pa), j px/b`. This is the Type I test of [z120 LIULIFT](../z120/LIULIFT.md) §1, without insisting the gcd be exact.

**Theorem (rel. §0).** For every sufficiently large prime `p≡1 (8)` and every odd `1≤M≤E=exp(J/10⁶)`, there are an odd prime G, positive integers `(a₀,a₁,a₂)=(a₀,A,B)` and three levels `0<kᵢ<p`, `kᵢ≡3 mod 4`, with `xᵢ=(p+kᵢ)/4=Gaᵢbᵢ` for positive integers `bᵢ`, all the indicated signs, and

    k₀=d Q,    k₁=Q T,    k₂=T U,       M|d,
    D₀|Q,      D₁=T,      D₂=U,
    D₀=p^(.2+o(1)),   T≤D₀ exp(−.001J),   T=p^(.2+o(1)),   U=p^(.16+o(1)).      (1)

At each arrow the *full* previous remainder divides the next paid projection. Also `k₁=p^(.4+o(1))` and `k₂=p^(.36+o(1))` are in the ordinary range, not just formal projections above p. For example M may be the [z128 SMALL](../z128/SMALL.md) §8 level k at primes whose least nonresidue ℓ grows: [SMALL §7](../z128/SMALL.md) under the same GRH gives `log k≪(log log p)^51=o(J)`. Only the size matters; this does not preserve its ratio or x. The result changes level **and** budget and uses p as an actual factor of the numerator of the ratio. It uses no average over p, forced factorization model, or occurrence claim for the last divisor. Neither staying in [z86 PAYMENT](../z86/PAYMENT.md) A's prefix nor completing an old rich x of [z128 SCARCITY](../z128/SCARCITY.md) §§1–2 is required.

**The tie that makes (1) possible.** Write `N(a)=4G a²+1`. Use successive paid projections `Q=N(A)` and `T=N(B)/R`, with R a prime, `Rp≡−1 mod 4G`. Put

    P=(Rp+1)/(4G).

Since `Q≡1 mod 4GA` and `R(p+T)=4G(P+B²)`, the condition `4GA | p+Q T` is exactly `A | P+B²` if `(A,R)=1`. For the next row `RT≡1 mod 4GB`, so `4GB | p+T U` is exactly `U≡−Rp mod 4GB`. Thus taking U=1 in that row is **exactly** `B|P` (here `(R,B)=1` by `R|N(B)`). The short-root argument gives a smaller B for the first decrease. By design T then has the small root B needed for §3's second decrease. The resulting signs at U do not imply `B|P`.

## 2. Launch and short-root step

The class `1 mod 8` keeps the focus on hard inputs; the launch only needs `1 mod 4`. The scales are asymptotic and astronomical: even `E≥log²p` requires `log p≥4·10⁸(log log p)²`, not a practical cutoff. Choose primes G,c,R in dyads starting at `E⁴,E¹²,E¹³` respectively, imposing

    G≡−1 mod M,    (G/p)=−1,     d=M c≡−p mod 4G,     Rp≡−1 mod 4G.

Use the GRH prime theorem in classes, including the independent character mod p for G: log-weighted main terms at scale Y are of order `Y/φ(modulus)`, errors `O(√Y log²(pY))`. For the odd quadratic character `χ(n)=(−G/n)` on units mod `4G`, `χ(−1)=−1` and reciprocity gives `χ(p)=(p/G)=(G/p)=−1` since `p≡1 mod 4`. It follows that `χ(−p)=1` and `χ(R)=χ(d)=1`, and at every prime of M the sign is positive by construction, so `χ(c)=1`. Consequently `N(a)≡0 mod d` has a unit root h by CRT and lifting.

Take a prime `a₀` at scale `E³⁵` in one of `±h mod d` with

    (−d(p+d)/(4G) / a₀)=1                                  (Legendre symbol).

The negative integer in the numerator defines an odd quadratic character ψ, conductor `≤4d(p+d)/(4G)`. In the union of opposite classes the quadratic main contribution cancels: if induced modulo d then `ψ(h)+ψ(−h)=0`, otherwise there is no principal term. The same GRH error suffices. Avoid primes of `(p+d)P` (at most `O(log p)`). Now `p+d Q≡0 mod 4G a₀` holds if A has a prescribed unit class mod `a₀`: solve `A²≡−(p+d)/(4Gd)` there. The quotient `(p+d)/(4G)` is integral. Write `F₀=N(a₀)/d≤E⁷⁶` for large p. Then the first remainder is `Q/gcd(Q,F₀)`.

We construct `A=p^(.1+o(1))` in this class, `(A,2GRP)=1`, and B with

    A | B²+P,   R | N(B),   B≡1 mod 2G,
    A exp(−.001J) < B < 2A exp(−.001J).                       (2)

Here are details to specify the dependence on the possibly composite P. The §5 extension at `8d82cc109` changed the original J draws at `(log p)^20` to `m=⌊J/10⌋` independent primes ρ from `[Y,2Y]`, `Y=(log p)^200`, and uses success with conditional probability `1−o(1)`. Require `(−P/ρ)=1`, exclude divisors of `2G R P a₀` and weight by `log ρ` (unsmoothed; the stated GRH error suffices). Put `A=∏ρ`. The sign projector has positive main term since `−P<0`. For any nonprincipal character of odd modulus `L≤p^.03` coprime to `2P`, including products of distinct selected primes with `a₀`, the single-draw mean has size `O((log p)^−98)` by GRH: its twist by the quadratic character remains nonprincipal, and the excluded primes have negligible weight. For moduli containing some drawn primes, the principal mean is at most 1; for `L=a₀` it equals 1.

Condition on the prescribed product class mod `a₀`. Its probability is `(1+o(1))/φ(a₀)` by orthogonality since `(O((log p)^−98))^m=p^(−.049+o(1))`. The same estimate with `m−2` draws, after fixing a repeated pair, shows repeats cost `O(J² log Y/Y)=o(1)` conditionally. On distinct draws use all roots `z²≡−P mod A`, equally weighted, and choose a unit `b₀ mod H=2GR` giving the required R-root and the class 1 mod `2G`. The Fourier coefficient at j for the circle variable `[(z−b₀)/H]_A / A` (least nonnegative residue, modular division) has absolute value

    ∏_{ρ|A} |cos(2π j z_ρ (H A/ρ)⁻¹ /ρ)|,

with either local root `z_ρ`. Keep only the first `r=⌊m/8⌋` factors. Given the first r distinct primes of product V, the remaining product has probability at most `(1+o(1))/φ(Va₀)` at each unit class modulo `V a₀`, since `V a₀≤p^(.0126+o(1))` and the error is at most `p^(−.042+o(1))`. In bounding the conditional expectation set the coefficient to zero on any repeats; this allows restriction to unit classes. For the prescribed class of A modulo `a₀`, therefore, the inverses in the r factors can be averaged over independent uniform units up to relative `1+o(1)` after division by the conditioning probability. At `1≤j≤exp(.015m)` only `o(m)` primes can divide j. On each other factor the mean absolute cosine is at most `1/√2` by the second moment. The conditional expectation is thus `≤exp(−.04m)`. By Markov at `exp(−.02m)`, a union bound and Erdős–Turán, distinct draws with discrepancy `O(exp(−.015m))` have conditional probability `1−o(1)`. The interval (2) for `B=b₀+H[(z−b₀)/H]_A` with `1≤b₀<H` has normalized length `exp(−.001J)/H`, more than enough since `H≤E¹⁸`, `m∼J/10`. This proves (2).

## 3. Last refit, still not an exit

We need `U≡−Rp mod 4GB`, coprime to R, with `−G` square at every prime factor. In particular we may not take a least positive representative without testing its factors. Use

    U=X²+4G y²,      X=1+2G z,      z,y∈[Z,2Z],  R|z,y,
    (X,y)=1,         Z=B^.8.

This ensures `U≡1 mod 4G`, `U≡1 mod R`; every prime divisor is odd and avoids `Gy`, so the sign holds. We only need the congruence mod B. Here `B=p^(.1+o(1))`, `GR=B^o(1)` and B is prime to `2GRp`.

For `n≤B^.04` the count with `n|X,y` before primitivity is zero unless `(n,2GRB)=1`. Indeed X is a unit at every prime of `2GR`; a prime common to n and B would divide U, contradicting `U≡−Rp mod B` with unit target. Otherwise the count is

    (Z/(nR))² · C_B/B² + O(B^(.5+o(1))),
    C_B = B ∏_{l|B prime} (1−(−G/l)/l).

Indeed `X²+4G y²≡−Rp mod B` has `C_B` solutions by the elementary prime-field count and nonsingular lifting. Both progression steps in the two coordinates are units modulo B. For precision, its complete Fourier sum at `(h,j)` is `≪B^(.5+o(1)) (h,j,B)^(.5)` away from zero. Expand the congruence by additive characters; frequencies of exact modulus `b|B` contribute only for `B/b|h,j`. After reducing to b, completing two quadratic Gauss sums leaves a Kloosterman sum with unit first coefficient and multiplier of magnitude `B/b` (the two Jacobi twists cancel). Weil–Estermann then gives the bound on summing over b. Completion of the progression intervals costs only `B^o(1)` by summing the weights `1/(1+|h|)` in centered residues and similarly for j: for `m|B` and both frequencies multiples of m outside the zero pair the total weight is `≪log²(2B)/m`.

Möbius inversion through `B^.04` costs `≤B^(.54+o(1))` in summed Fourier errors. The truncated main term is positive of size `B^(.6+o(1))`: its Möbius factor differs by `O(B^−.04)` from `∏_{l∤2GRB prime}(1−1/l²)≥1/ζ(2)`. For larger common divisors n, write `U=n² u`, so `(n,B)=1`. For each u there are `B^o(1)` representations of u by `X'²+4G y'²` by counting ideals of norm u in the full integers of `ℚ(√−G)` and the at most six units. For `B^.04<n≤B^.51`, there are `O(1+B^(.6+o(1))/n²)` choices for u per n by its class modulo B. For `n>B^.51` one has `u≤B^(.58+o(1))` and `n²≡−Rp/u mod B` gives `B^o(1)` choices per u since `n≤y<B`. Thus even counting all large common divisors costs at most `B^(.58+o(1))`. A primitive pair exists.

Use `a=a₀,A,B` respectively in §1. The congruences prove all three factorizations of x; d,Q,T,U have split support. At row 1 the paid polynomial is exactly Q. At row 2 it is RT with `(R,U)=1`. This gives the exact remainders (1), since `T/Q≤5 exp(−.002J)` and `F₀≤E⁷⁶`. The growth after launch is important: the new unpaid Q-part dwarfs the original M. The final U, although smaller than T by a power, has **no supplied small root** of `N(a)≡0 mod U`. Using a generic root of order U and repeating §3 would cost up to `U^(1.6+o(1))`, not a decrease. No iteration to 1 follows.

## 4. The cost of the auxiliary prime R

The temptation is to refit B, still using `R|N(B)`, until U=1 becomes available. But **even arbitrary refitting**, without (2), faces a prior obstruction. If `B|P` and `R|N(B)` then `P/B≡−B mod R`, since `4G P≡1 mod R`. These opposite divisors would pay at the inverse face of R, with budget `(pR+1)/4=G P`. Thus solubility at that face is necessary for this exit, not asserted sufficient. This implication uses no other launch conditions from (2), not even `B≡1 mod 2G`. Choosing R at the start has already selected a label of the prospective solution, even if T would be huge compared with R.

**Quantitative test.** At all but `O(X/log⁴ X)` primes `p≡1 mod 8` in `(X,2X]`, **at most `log⁸ X` primes `R≡3 mod 4` below `X^.01`** have any ES solution at even one of the slots

    (p+R)/4,      p(R+1)/4,      p(pR+1)/4.                        (3)

The set of R soluble in (3) depends only on p, so this test is uniform in M, G and the launch. For each such p and each G as in §2 there are `≥E^(9+o(1))` eligible R by GRH, all eventually below `X^.01`. Only a vanishing fraction can be soluble, yet each eligible R allows the partial chain (1).

The scale of this bound is not new. Choosing a witness triple for each soluble (R, slot) gives a map at most three-to-one for fixed p: each denominator determines the slot and R, since in the last two slots `4x/p−1` is respectively R or `pR`, distinguished by divisibility by p. Elsholtz–Tao ([arXiv:1107.1010](https://arxiv.org/abs/1107.1010), Thm 1.1) give `Σ_{p≤N} f(p) ≪ N log² N log log N` for both types together, hence a better pair bound than `X log⁴ X`. The following direct check adapted from [SCARCITY](../z128/SCARCITY.md) §§1,4.1 does not need that input.

After subtracting the indicated term the coprime remainder is `R/N` with N equal respectively to `p(p+R)/4, p(R+1)/4, (pR+1)/4`. Thus we need two divisors of N with sum zero mod R, by factoring `(Ry−N)(Rz−N)=N²` and reducing `(Ry−N)/N`. For the middle slot, writing `A=(R+1)/4`, a ratio using only A is impossible: after cancellation its coprime pair satisfies `a b|A`, hence `a+b≤A+1<R`. Otherwise each of `≤τ(A)²` pairs of divisors fixes a p-class mod R, costing at most `X/R+1≪X/R` since `R≤X^.01`. The total is `≪X log⁴ X` by summing `τ(A)²/A` (bounded by the harmonic sum of the fourfold divisor function).

For the first slot write `abc=(p+R)/4`; after canceling and possibly reversing, either `R|a+b` or `R|pa+b`, the latter implying `R|4a²c+1`. For the third slot write `abc=(pR+1)/4`, `R|a+b`, so also `R|4a²c+1,4b²c+1`. Designate the largest variable w and the other two s,t. On the third slot one of the displayed divisibilities avoids w. Therefore for fixed s,t at most `O(log X)` primes R occur, by counting prime factors of that positive polynomial. For each of them `4stw≡1 mod R` gives one class, costing `O(X/(st))` possibilities since `w≪XR/(st)` and `XR/(st)≫(XR)^(1/3)≫R` in nonempty cases. On the first slot a divisibility avoiding w works the same way, without the progression condition since `w≪X/(st)`. Otherwise for each R the displayed polynomial determines at most two unit classes of w, costing `O(X/(Rst))` since `X/(st)≫X^(1/3)`. Summing the harmonic bounds gives `≪X log³ X` for these two slots. Markov proves the assertion. This obstruction also holds on soluble inputs: e.g. impose `p≡1 mod 840`, `p≡−3 mod 44`, so 11 pays at 3 and fixed-class PNT applies.

## 5. Even after varying the whole last level at fixed p

**Next test (Assessment).** A switch avoiding the fixed-R obstruction need not choose a new R first. Given a split U from §3, choose a root `v` of `N(v)≡0 mod U`, write `H=N(v)/U`, and refit at `U V` by `V≡−pH mod 4Gv`. To pay, the exact condition is `V|H`, not just split support or small V. In particular a direct exit demands `p(H/V)≡−1 mod 4Gv` (since `V` is a unit modulo `4Gv`). This gives a prospective label `H/V` not prescribed to be R. I do not have a way of forcing its occurrence.

**Sufficient condition for another decrease (PROVED rel. §3 inputs).** A root `v≤U^(.62)` with `(v,2GR)=1` would suffice for the norm argument. Note also `v≥U^(.5−o(1))` by `U|N(v)`. Take `V=R W`; since `H≡1 mod 4G` and `Rp≡−1 mod 4G`, we want `W≡p² mod 4G` and the unit class `−pH/R mod v`. Apply §3 with B replaced by v, `X=p₀+2Gz` where `1≤p₀≤4G` represents p mod `2G` and is a unit at R (one of two lifts works). Keep `R|z,y`. The same count works with any unit target modulo v. This gives all signs and a new remainder **exactly** `V/gcd(V,H)` since `N(v)=UH`, hence at most `V=v^(1.6+o(1))≤U^(.992+o(1))`. The signs at U alone supply no such short simultaneous root.

**A fixed-p sparsity test: lower bound (PROVED rel. §0 inputs).** For every sufficiently large prime `p≡1 (8)` under §0 and every launch through `a₀` as in §2, (2) supplies at least `p^(.0995−o(1))` distinct B. Indeed any squarefree product A in §2 has unconditioned mass at most

    m! (O(log Y/Y))^m ≤ p^(−.0995+o(1))

by Stirling, since `m∼log p/(2000 log log p)`. Conditioning multiplies this by `p^o(1)` only. Use the probability `1−o(1)` in §2, take one B per successful A, and bound the multiplicity at B by `τ(P+B²)=p^o(1)`. Every B gets §3's norm completion of the sign conditions.

**Upper bound (PROVED, elementary and unconditional).** At most `p^(.0992+o(1))` distinct B have **any**

    1≤U≤p^(.16+o(1)),    U≡−Rp mod 4GB,
    U | C+4g v²,    C∈{1,p},       g,v≥1,    g v≤U^.62,

where the upper bound on U may be any common bound of that order, in particular the uniform bound in §3. Choose `g v≤p^(.0992+o(1))`, split into g and v, then `U|C+4g v²`, then `B|U+Rp`, at subpower cost for all factorizations. This includes smaller U, imposes no signs and treats either type: at a new level `U V` with `x′=(p+U V)/4=g v b′`, payment at U by `p v/b′` or `v/b′` forces the displayed divisibility with `C=1` or p respectively (`b′` is a unit mod U since `4x′≡p mod U` and `U<p`). The count also rules out the preceding short-root step at the original G, since `G=p^o(1)` changes the bound `p^(.0992+o(1))` by a subpower only.

Thus all but a fraction `≤p^(−.0003+o(1))` of supplied B fail the price test at **every** allowed U. This is purely asymptotic. It tests only a refit wholly paying U on a level `U V`, not partial payments or restarts. With `U=B^(1.6+o(1))`, the 1.6 norm bound gives a power drop for `v≤B^(1−ε)` with fixed `ε>0`; `.62` tests a subrange of those short roots. The comparison already loses force at `.622` (threshold `.0995/.16=.621875`). Prices in `(U^.622,U)` and cheaper refits exploiting them stay open.

**Assessment.** This is a cost of choosing B non-adaptively, not a barrier to joint choice. If the two sets had the indicated sizes and behaved like independent subsets of a population of size `p^.1`, one might still expect about `p^(.0995+.0992−.1)=p^.0987` joint choices. Neither saturation of the upper bound nor independence is proved. A new small root would still not itself pay the last divisor.
