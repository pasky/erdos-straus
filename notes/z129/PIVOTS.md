# PIVOTS — carrying the entire unpaid modulus into a different divisor box

## §0

Result: At every sufficiently large prime `p≡1 (8)` any supplied odd `M≤exp(J/10⁶)`, `J=⌊log p/(200 log log p)⌋`, can be paid inside a Type I projection. The whole remaining modulus is then paid at a second level, and the second remainder at a third; the three exact remainders decrease strictly and all prime signs hold. The launch increases the size from M. The last remainder is not 1.

Label: PROVED rel. Dirichlet GRH (Lean-checked input reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2, unrefereed; deductions not formalized), the GRH prime-character estimate, reciprocity, Erdős–Turán, quadratic Gauss sums, Weil–Estermann, divisor bounds and elementary quadratic ideals. The short-root argument is adapted from [z128 DEFECT](../z128/DEFECT.md) §3, the form step from [z116 REMDESC](../z116/REMDESC.md) §17. No effectivity or priority claim.

Scope: Three jointly constructed levels at prescribed p, not arbitrary launches, not a descent from a minimum. No cap or ES conclusion.

Result (§4): For almost all input primes, uniformly in the launch, almost all eligible choices of R forbid the terminal equality for **every** B on that pivot, even though (1) is still available. PROVED by elementary counting (relative density by fixed-class PNT; counts of eligible R by the same GRH estimate). The same obstruction applies at a supplied R irrespective of the next search method **if it requires a completion on any of R's three faces**. Not an exclusion of choosing R adaptively.

Result (§5, PROVED rel. (1) and divisor bounds): Even at **each** prescribed p and R, almost none of the many distinct B supplied admit any choice of U in the size range of (1) with a next root of price `g v≤U^.62`, even changing g and type. Exceptional B and larger prices are not excluded.

Review: none

Triage: NULL (positive partial step)

STATUS delta: none

|Screen|Where|
|---|---|
|F1 odd squares|The negative prime G is essential. For a square unit p at an odd G prime, `(p/G)=−1` is impossible.|
|F2 numerator eight|The paid ratio is `4G a²` at the level; 4 is a square, and no further even multiplier is required. No claim for 8/131, 8/241 or the C-even line.|
|F3 composite zeros|The sign supply and splitting use prime p. No restricted representation at 4545 follows.|
|F4 restricted primes|No positive integral triple is inferred, let alone ★, a López line or a fixed-gcd solution at 409, 2521 or 3361.|

## 1. What is actually paid

For odd prime G and `k≡3 mod 4`, `0<k<p`, take `x=(p+k)/4=Ga b` with a,b positive. The ratio

    W=p a/b ≡ 4G a² mod k

uses actual divisors: `(pa)b|px`. Its **remainder** is `D=k/gcd(k,4Ga²+1)`, so the paid projection has modulus `k/D`, with valuations counted. The sign of W agrees with −1 at each prime of k if `−G` is square at each. Only `D=1` pays ES by this ratio: then with `j=(pa+b)/k` take `x, j px/(pa), j px/b`. This is the Type I test of [z120 LIULIFT](../z120/LIULIFT.md) §1, without insisting the gcd be exact.

**Theorem.** Under §0 there are three k's with the same G and with all these signs, of the form

    k₀=d Q,    k₁=Q T,    k₂=T U,       M|d,
    D₀|Q,      D₁=T,      D₂=U,
    D₀=p^(.2+o(1)),   T≤D₀ exp(−.001J),   T=p^(.2+o(1)),   U=p^(.16+o(1)).      (1)

At each arrow the *full* previous remainder divides the next paid projection. Also `k₁=p^(.4+o(1))` and `k₂=p^(.36+o(1))` are in the ordinary range, not just formal projections above p. We can supply even the entire [z128 SMALL](../z128/SMALL.md) §8 level for M when ℓ grows: by §7 under the same GRH, `log k≪(log log p)^51=o(J)`. This does not preserve its ratio or x. The result changes level **and** budget, and uses the p-axis. It uses no average over p, forced factorization model, or occurrence claim for the last divisor. Neither staying in [z86 PAYMENT](../z86/PAYMENT.md) A's prefix nor completing an old rich x of [z128 SCARCITY](../z128/SCARCITY.md) §§1–2 is required.

**The tie that makes (1) possible.** Write `N(a)=4G a²+1`. Use successive paid projections `Q=N(A)` and `T=N(B)/R`, with R a prime, `Rp≡−1 mod 4G`. Put

    P=(Rp+1)/(4G).

The condition `4GA | p+Q T` is exactly `A | P+B²` if `(A,R)=1`. For the next row `4GB | p+T U` is exactly `U≡−Rp mod 4GB`. Thus taking U=1 in that row is **exactly** `B|P` (here `(R,B)=1` by `R|N(B)`). We can pass from A to a smaller B satisfying the first constraint and insist every prime of U passes the sign, but this is not the second divisibility.

## 2. Launch and short-root step

Write `E=exp(J/10⁶)`. Choose primes G,c,R in dyads starting at `E⁴,E¹²,E¹³` respectively, imposing

    G≡−1 mod M,    (G/p)=−1,     d=M c≡−p mod 4G,     Rp≡−1 mod 4G.

Use the GRH prime theorem in classes, including the independent character mod p for G: log-weighted main terms at scale Y are of order `Y/φ(modulus)`, errors `O(√Y log²(pY))`. For the character `χ(n)=(−G/n)` on odd units, reciprocity gives `χ(−p)=χ(−1)χ(p)=1`. Thus `χ(R)=χ(d)=1`, and at every prime of M the sign is positive by construction, so `χ(c)=1`. Consequently `N(a)≡0 mod d` has a unit root h by CRT and lifting.

Take a prime `a₀` at scale `E³⁵` in one of `±h mod d` with

    (−d(p+d)/(4G) / a₀)=1                                  (Legendre symbol).

The negative integer in the numerator defines an odd quadratic character, conductor `≤4d(p+d)/(4G)`. In the union of opposite classes the quadratic main contribution cancels (even if induced modulo d), and the same GRH error suffices. Avoid primes of `p+d` (at most `O(log p)`). Now `p+d Q≡0 mod 4G a₀` holds if A has a prescribed unit class mod `a₀`: solve `A²≡−(p+d)/(4Gd)` there. The quotient `(p+d)/(4G)` is integral. Write `F₀=N(a₀)/d≤E⁷⁶` for large p. Then the first remainder is `Q/gcd(Q,F₀)`.

We construct `A=p^(.1+o(1))` in this class, `(A,2GRP)=1`, and B with

    A | B²+P,   R | N(B),   B≡1 mod 2G,
    A exp(−.001J) < B < 2A exp(−.001J).                       (2)

Here are details to specify the dependence on the possibly composite P. Use `m=⌊J/10⌋` independent primes ρ from `[Y,2Y]`, `Y=(log p)^200`, with `(−P/ρ)=1`, excluding divisors of `2G R P a₀`, with log weights. Put `A=∏ρ`. The sign projector has positive main term since `−P<0`. For any nonprincipal character of odd modulus `L≤p^.03` coprime to `2P`, including products of selected primes with `a₀` when `a₀∤P`, the single-draw mean has size `O((log p)^−98)` by GRH: its twist by the quadratic character remains nonprincipal, and the excluded primes have negligible weight. In fact ensure `a₀∤P` by deleting those primes too when choosing it. For moduli containing some drawn primes, the principal mean is at most 1; for `L=a₀` it equals 1.

Condition on the prescribed product class mod `a₀`. Its probability is `(1+o(1))/φ(a₀)` by orthogonality since `(O((log p)^−98))^m=p^(−.049+o(1))`. The same estimate with `m−2` draws, after fixing a repeated pair, shows repeats cost `O(J² log Y/Y)=o(1)` conditionally. On distinct draws use all roots `z²≡−P mod A`, equally weighted, and choose a unit `b₀ mod H=2GR` giving the required R-root and the class 1 mod `2G`. The Fourier coefficient at j for the circle variable `[(z−b₀)/H]_A / A` (least nonnegative residue, modular division) has absolute value

    ∏_{ρ|A} |cos(2π j z_ρ (H A/ρ)⁻¹ /ρ)|,

with either local root `z_ρ`. Keep only the first `n=⌊m/8⌋` factors. Given the first n distinct primes of product V, the remaining product has probability at most `(1+o(1))/φ(Va₀)` at each unit class modulo `V a₀`, since `V a₀≤p^(.0126+o(1))` and the error is at most `p^(−.042+o(1))`. In bounding the conditional expectation set the coefficient to zero on any repeats; this allows restriction to unit classes. For the fixed `a₀` digit, therefore, the inverses in the n factors can be averaged over independent uniform units up to relative `1+o(1)` after division by the conditioning probability. At `1≤j≤exp(.015m)` only `o(m)` primes can divide j. On each other factor the mean absolute cosine is at most `1/√2` by the second moment. The conditional expectation is thus `≤exp(−.04m)`. By Markov at `exp(−.02m)`, a union bound and Erdős–Turán, distinct draws with discrepancy `O(exp(−.015m))` have conditional probability `1−o(1)`. The interval (2) for `B=b₀+H[(z−b₀)/H]_A` with `1≤b₀<H` has normalized length `exp(−.001J)/H`, more than enough since `H≤E¹⁸`, `m∼J/10`. This proves (2).

## 3. Last refit, still not an exit

We need `U≡−Rp mod 4GB`, coprime to R, with `−G` square at every prime factor. In particular we may not take a least positive representative without testing its factors. Use

    U=X²+4G y²,      X=1+2G x,      x,y∈[Y,2Y],  R|x,y,
    (X,y)=1,         Y=B^.8.

This ensures `U≡1 mod 4G`, `U≡1 mod R`; every prime divisor is odd and avoids `Gy`, so the sign holds. We only need the congruence mod B. Here `B=p^(.1+o(1))`, `GR=B^o(1)` and B is prime to `2GRp`.

For `n≤B^.04` the count with `n|X,y` before primitivity is zero unless `(n,2GR)=1`. Otherwise it is

    (Y/(nR))² · C_B/B² + O(B^(.5+o(1))),
    C_B = B ∏_{l|B prime} (1−(−G/l)/l).

Indeed `X²+4G y²≡−Rp mod B` has `C_B` solutions by the elementary prime-field count and nonsingular lifting. Both progression steps in the two coordinates are units modulo B. For precision, its complete Fourier sum at `(h,j)` is `≪B^(.5+o(1)) (h,j,B)^(.5)` away from zero. Expand the congruence by additive characters; frequencies of exact modulus `b|B` contribute only for `B/b|h,j`. After reducing to b, completing two quadratic Gauss sums leaves a Kloosterman sum with unit first coefficient and multiplier of magnitude `B/b` (the two Jacobi twists cancel). Weil–Estermann then gives the bound on summing over b. Completion of the progression intervals costs only `B^o(1)` by summing the weights `1/(1+|h|)` in centered residues and similarly for j: for `m|B` and both frequencies multiples of m outside the zero pair the total weight is `≪log²(2B)/m`.

Möbius inversion through `B^.04` leaves a positive main term `B^(.6+o(1))` by the convergent Euler product, with total error `≤B^(.54+o(1))`. For larger common divisors n, write `U=n² u`, so `(n,B)=1`. For each u there are `B^o(1)` representations of u by `X'²+4G y'²` by counting ideals of norm u in the full integers of `ℚ(√−G)` and the at most six units. For `B^.04<n≤B^.51`, there are `O(1+B^(.6+o(1))/n²)` choices for u per n by its class modulo B. For `n>B^.51` one has `u≤B^(.58+o(1))` and `n²≡−Rp/u mod B` gives `B^o(1)` choices per u since `n≤y<B`. Thus even counting all large common divisors costs at most `B^(.58+o(1))`. A primitive pair exists.

Use `a=a₀,A,B` respectively in §1. The congruences prove all three factorizations of x; d,Q,T,U have split support. At row 1 the paid polynomial is exactly Q. At row 2 it is RT with `(R,U)=1`. This gives the exact remainders (1), since `T/Q≤5 exp(−.002J)` and `F₀≤E⁷⁶`. The growth after launch is important: the new unpaid Q-part dwarfs the original M. The final U, although smaller than T by a power, has **no supplied small root** of `N(a)≡0 mod U`. Using a generic root of order U and repeating §3 would cost up to `U^(1.6+o(1))`, not a decrease. No iteration to 1 follows.

## 4. The cost of the auxiliary prime R

The temptation is to refit B, still using `R|N(B)`, until U=1 becomes available. But **even arbitrary refitting**, without (2), faces a prior obstruction. If `B|P` and `R|N(B)` then `P/B≡−B mod R`, since `4G P≡1 mod R`. These opposite divisors would pay at the inverse face of R, with budget `(pR+1)/4=G P`. In particular choosing R at the start has already selected a label of the prospective solution, even if the successful last level T would be huge compared with R.

**Quantitative test.** At all but `O(X/log⁴ X)` primes `p≡1 mod 8` in `(X,2X]`, **at most `log⁸ X` primes `R≡3 mod 4` below `X^.01`** have any ES solution at even one of the slots

    (p+R)/4,      p(R+1)/4,      p(pR+1)/4.                        (3)

Thus for those p, for every M and every G in §2 the obstruction covers all but a vanishing fraction of the eligible R: we have `≥E^(9+o(1))` choices by GRH. Each such R, including the obstructed ones, allows the partial chain (1). The bound on (3) is not new as a scale: it also follows from the count of solutions on average (see [STATUS](../../STATUS.md) §1A). Here is a direct proof adapted to these labels from [SCARCITY](../z128/SCARCITY.md) §§1,4.1.

After subtracting the indicated term the coprime remainder is `R/N` with N equal respectively to `p(p+R)/4, p(R+1)/4, (pR+1)/4`. Thus we need two divisors of N with sum zero mod R, by factoring `(Ry−N)(Rz−N)=N²` and reducing `(Ry−N)/N`. For the middle slot, writing `A=(R+1)/4`, a ratio using only A is impossible since `a b|A` implies `a+b≤A+1<R`. So each of `≤τ(A)²` pairs of divisors fixes a p-class mod R. The total is `≪X log⁴ X` by summing `τ(A)²/A` (bounded by the harmonic sum of the fourfold divisor function).

For the first slot write `abc=(p+R)/4`; after canceling and possibly reversing, either `R|a+b` or `R|pa+b`, the latter implying `R|4a²c+1`. For the third slot write `abc=(pR+1)/4`, `R|a+b`, so also `R|4a²c+1,4b²c+1`. Designate the largest variable w and the other two s,t. On the third slot one of the displayed divisibilities avoids w. Therefore for fixed s,t at most `O(log X)` primes R occur, by counting prime factors of that positive polynomial. For each of them `4stw≡1 mod R` gives one class, costing `O(X/(st))` possibilities since `w≪XR/(st)` and `XR/(st)≫(XR)^(1/3)≫R` in nonempty cases. On the first slot a divisibility avoiding w works the same way, without the progression condition since `w≪X/(st)`. Otherwise for each R the displayed polynomial determines at most two unit classes of w, costing `O(X/(Rst))` since `X/(st)≫X^(1/3)`. Summing the harmonic bounds gives `≪X log³ X` for these two slots. Markov proves the assertion. This obstruction also holds on soluble inputs: e.g. impose `p≡1 mod 840`, `p≡−3 mod 44`, so 11 pays at 3 and fixed-class PNT applies.

## 5. Even after varying the whole last level at fixed p

A switch avoiding the fixed-R obstruction need not choose a new R first. Given a split U from §3, choose a root `v` of `N(v)≡0 mod U`, write `H=N(v)/U`, and refit at `U V` by `V≡−pH mod 4Gv`. To pay, the exact condition is `V|H`, not just split support or small V. In particular a direct exit demands `p(H/V)≡−1 mod 4Gv` (since `V` is a unit modulo `4Gv`). This last factor is a new prospective label, not R. I do not have a way of forcing its occurrence. To repeat a power drop by the norm argument a root `v≤U^(.62)` with `(v,2GR)=1` would suffice. Indeed `v≥U^(.5−o(1))` by `U|N(v)`. Take `V=R W`; since `H≡1 mod 4G` and `Rp≡−1 mod 4G`, we want `W≡p² mod 4G` and the unit class `−pH/R mod v`. Apply §3 with B replaced by v, `X=p₀+2Gx` where `1≤p₀≤4G` represents p mod `2G` and is a unit at R (one of two lifts works). Keep `R|x,y`. The same count works with any unit target modulo v. This gives all signs and a new remainder at most `V=v^(1.6+o(1))≤U^(.992+o(1))`. The signed residue at each prime of U supplies no such short simultaneous root.

**A fixed-p sparsity test.** For *every* p and every choice through `a₀` as in the theorem, (2) supplies at least `p^(.0995−o(1))` distinct B. Indeed any squarefree product A in §2 has unconditioned mass at most

    m! (O(log Y/Y))^m ≤ p^(−.0995+o(1))

by Stirling, since `m∼log p/(2000 log log p)`. Conditioning multiplies this by `p^o(1)` only. Use the probability `1−o(1)` in §2, take one B per successful A, and bound the multiplicity at B by `τ(P+B²)=p^o(1)`. Every B gets §3's norm completion of the sign conditions.

In contrast at most `p^(.0992+o(1))` distinct B have **any**

    1≤U≤p^(.16+o(1)),    U≡−Rp mod 4GB,
    U | C+4g v²,    C∈{1,p},       g,v≥1,    g v≤U^.62,

where the upper bound on U may be any common bound of that order, in particular the uniform bound in §3. Choose `g v≤p^(.0992+o(1))`, split into g and v, then `U|C+4g v²`, then `B|U+Rp`, at subpower cost for all factorizations. This includes smaller U, imposes no signs and treats either type: at a new level `U V` with `x′=(p+U V)/4=g v b′`, payment at U by `p v/b′` or `v/b′` forces the displayed divisibility with `C=1` or p respectively. The count also rules out the preceding short-root step at the original G, since `G=p^o(1)` changes the bound `p^(.0992+o(1))` by a subpower only.

Thus almost all supplied B fail the price test at **every** allowed U, not just at a deterministic selection. This is a cost of the transition, not proof one cannot take it. The comparison loses force already at `g v≤U^.622` with these constants. The sharp untested step is to choose B jointly with this *second* small root, or use a larger price. A new small root would still not itself pay the last divisor.
