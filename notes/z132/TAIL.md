# TAIL — shortening and charging the variable correction at the third landing

## §0

Result: At each sufficiently large hard prime, for any fixed `γ>4 log 2−2=.772588…`, a **modified** conditional three-drop construction admits `≥X exp(−L^γ)` **distinct** last minimum debts z with squarefree correcting coefficient `1<e<exp(L^γ)`. The label `n=4cj−1` has a prime factor `Q=X^{1−o(1)}`. With THREE's original first two moves the threshold here is `γ>4ℓ−2+.008=.780588…`; the smaller constant uses §2's smaller bank. In both cases §3 changes the third move to `S=L^{ℓ−δ}`, columns through `exp(L^t)`, `X L^{−δ/2}<z<2X L^{−δ/2}`, not THREE's displayed parameters. On a weighted family the cost of repeats of any **one** correction can be bounded independently of its magnitude (§§3–5). For a hypothetical cheaper two-drop supply this leaves just the **different**-correction collision test (10) for a fourth strict move (§6).

Label: CONDITIONAL on the [z131 THREE](../z131/THREE.md) §0 inputs, including [INTERSECT](../z131/INTERSECT.md) (1),(9) and [SIDESTEP](../z131/SIDESTEP.md) (4): proof internals of Hughes [arXiv:2612.15815v1](https://arxiv.org/abs/2612.15815v1) as adapted in the cited notes, Dirichlet GRH (external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed), Mertens, Stirling, prime and character estimates, CRT, elementary moments and the sieve and spacing inputs there. Use the corrected pins specified in THREE §2, including [MESH](../z131/MESH.md), [MANY](../z131/MANY.md), [REACH](../z131/REACH.md), [COVER](../z131/COVER.md) and [CHARGE](../z129/CHARGE.md) §3. Also [HARMONIC](../z131/HARMONIC.md) `282c544aa` §2 (elementary). These conclusions also assume the proof adaptations sketched here: §2 (MESH/MANY at smaller bank constant α), §3 (SIDESTEP §§1–3,7 and COVER §§1–2 at the new S, nonempty shortened-column subsets, all-m arc and pair bound instead of (SM)), and §6 (9) (a fresh application at scale Y). They are not direct citations at these parameters. Full independent review of the adaptations remains owed. Given those estimates, §§4–5 and the Cauchy–Schwarz step in §6 are deterministic. The fourth move is conditional **also** on the cheaper supply and collision hypotheses there, neither proved here. No effective onset; as in MESH even `w^.98=o(w/log w)` is a purely asymptotic comparison at these constants.

Result (§7): At fixed p one can discard **all** collisions (common z, `e≠f`) at parents linked by any relation as in §7 of height `≤X^{10^−12}`, at a power-saving cost. Label: PROVED for the simultaneous sparsity estimate, relative only to the classical van der Corput second-derivative test and differencing, Erdős–Turán, PNT, the divisor bound, CRT and elementary root counting. CONDITIONAL as in §3, each retained `(c,g)` separately has `≥L^{A(v)−δ−o(1)}` distinct z, with no second relation of (12) between them at height `≤X^{10^−11}`. This is a per-parent assertion, not a further global count.

Result (§8): For different corrections at shared z the power saving extends to **any one** relation `a n′−b n=h` with `1≤a,b≤X^{10^−24}` and arbitrary integer h, hence also any menu of `≤X^{10^−24+o(1)}` such relations. Label: PROVED unconditionally relative to the classical inputs of §7 (including van der Corput, Erdős–Turán and PNT), the Weil–Bombieri bound (Bombieri 1966, form in §8.2) and elementary prime-power Taylor expansion and Lagrange interpolation. Its application to the weighted family of §§4–5 and (10) is conditional as above. No §8 estimate for larger slope heights, mixed signs or generic pairs: even a Dirichlet menu taking all `a,b≤X^κ` and shifts through `O(X L/X^κ)` costs `X^{1+κ+o(1)}` relations against an `X^{β/2}` saving. Neither lemma changes the §1 counts, (3), or the §6 threshold; (10) stays open.

Scope: Minimize over both types, all lifts and all credits at each selected level. Each displayed transfer pays the preceding debt in full while decreasing the minimum. No descent of a minimum over levels, arbitrary-state transfer, debt one, or ES. No independence principle at a hidden giant prime. Even the improved distinct-debt guarantee is **not** an inverse log density.

Review: Independent internal cross-lab Opus reviews, all ACCEPT-WITH-FIXES. Links resolve on integration.

* At `65863a2cc`, [A](../../data/z132/xreview/REVIEW_TAIL_OPUS.md) `42b9dab27` and [B](../../data/z132/xreview/REVIEW_TAIL_OPUSB.md) `8571be369` checked §§1–6's weights, entropy, class counts, Cauchy step, numerics and upstream interfaces. A also replayed 400 lifts and 19,966 gcd cases, checked MANY's α-sensitive steps as a sketch and COVER in outline. B checked the common quotas and pair-bound interface but not the smaller-bank proof. Neither independently rederived the modified analytic and spacing arguments, (9), CHARGE, Hughes or the determinant inputs.
* At `a45b7ba70`, [C](../../data/z132/xreview/REVIEW_TAIL_OPUSC.md) `18f5118be` and [D](../../data/z132/xreview/REVIEW_TAIL_OPUSD.md) `79a369881` checked §7 and its application line by line, taking §§1–6 as inputs. C replayed 717 toy pairs; D checked 2,000 elimination identities and 415,308 resultant cases.
* At `130bcbeec`, [E](../../data/z132/xreview/REVIEW_TAIL_OPUSE.md) `c5e2f44fc` and [F](../../data/z132/xreview/REVIEW_TAIL_OPUSF.md) `73386fa2f` checked §8 including the shift, complete sums, discrepancy margins and square sieve, not a re-review of §§1–7 or the conditional supply. E replayed 1,441,555 toy pairs and 228 prime-power tests, F 1,438 toy pairs and 454 prime-power tests. Classical bounds taken as inputs.
* No independent re-audit of these fixes, asymptotic-scale test or priority check. For the separate conditional supply see [HUB](HUB.md) `74171cbb2` §§0,6.

Triage: NULL for STATUS (conditional pointwise partial transfer).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No split `3 mod 4` prime for `−p` at launch or negative bit on a unit label at a square. The signed comparison requires the nonprincipal twist. The inverse estimates alone are not this input.|
|F2 numerator eight|The label `4cj−1` and square coefficient 4 give the required product parity. No even-factor assertion or prediction at 131,241.|
|F3 composites|Primality in the twists, unit and lock arguments. No application at 4545.|
|F4 restricted|Not even an integral solution, let alone ★, López or II₁ at 409,2521,3361.|

All sampling, also near squares, fixes p. The large counts are of unpaid minima. An upper estimate for repeats of a divisor class is not a last hit in the tied class.

## 1. Statement and input population

Take p prime in `{1,121,169,289,361,529} mod 840`, `L=log p`, `w=log L`, `ℓ=log 2`, `X=p^.05`, `V=(X/4,X/2)`. At a direct `k≡3 mod 4`, `0<k<p`, `x=(p+k)/4`, use positive integers `G|x, u`, with `k|T+4Gu²` for `T=1` or p, `d′=(u,x/G)`; credit `Gd′`, debt `u/d′`.

**Input at cost θ.** Fix `0≤θ<1/2`. Assume that `≥X L^{−θ−o(1)}` distinct `X<b<2X` have the first three levels of THREE, with displayed (credit, minimum debt)

    (1,H) → (H,b) → (bs,c),    H>4b,    1≤s≤L,    c∈V,
    n₀=4bs−1 | c²+4pg,          g squarefree, g|bs.                  (1)

Here g lies in one fixed list of `L^{o(1)}` values `≤L`, known before c varies. The data `(H,s,c,g)` may be chosen adversarially, once per b. The input is a **two-drop** count, not a one-drop count. The first two levels could more generally be any two levels realizing a strict decrease to b. In the **profiled** variant require in addition that `n₀` has exactly `j₀=⌊hw⌋` primes in each block of §2 on `M_g`, no others in `M_g`. This counts distinct primes; repeated powers will be discarded. The unprofiled variant does not require these counts.

**Output.** Fix `2θ<t≤1` and a sufficiently small fixed `δ>0`, say

    δ<min(.001, t/2−θ),    S=L^{ℓ−δ},    Y=X L^{−δ/2}.

At `≥X L^{−θ−o(1)}` distinct b there is a further Type II minimum with

    (bs,c) → (cj,z),    S/2<j≤S,    Y<z<2Y,
    n=4cj−1=P Q | z²+4pe,    e|c,    e squarefree,    L^{10⁹}≤e≤exp(w L^t),   (2)

where Q is prime of size `X^{1−o(1)}`, `P=X^{o(1)}` squarefree, `ω(P)≤2w`. In fact at `t=1` the upper bound for e can be replaced by `exp(w L/exp(w^.98))`. The displayed credit is `cj` and the unrestricted minimum z is strictly smaller than c.

There is a family of such extensions carrying total weight `M≥X L^{−θ−o(1)}`, at most one unit per b, for which the weight at any one `(z,e)` is at most

    L^{B+o(1)},   B=δ+[θ+K_r−t(1−2^{1−r})]/(r−1),                    (3)

where one may use any of the following rows:

|variant|r|`K_r`|
|---|---:|---:|
|unprofiled|1.43|`2^1.43−1−1.43`|
|profiled|1.8|.43784|
|profiled|2|.58046|

In particular there are `≥X L^{−θ−B−o(1)}` distinct `(z,e)`. We use the class `P Q≡−1 mod e` to obtain (3) **without** a fixed log-power loss for the repeated P's at a fixed giant. Dividing by the number of possible e gives `≥X exp(−L^γ)` distinct z whenever `γ>t`. The division is crude; §6 isolates the remaining problem.

**At the actual THREE supply.** With the parameters of THREE the conditional profiled input has `θ=2ℓ−1+.004=.390294…≤.3904`. Thus the modified third step here permits any `γ>2θ=.780588722…`, by choosing `2θ<t<min(γ,1)` and then δ as above. For example, rounding θ up to `.3904`, `t=.7813`, `δ=.0001` and the last row give `≥X L^−.971` distinct `(z,e)`. At `t=1` this becomes `≥X L^−.862`. By taking a smaller fixed launch bank parameter one gets the profiled input at any fixed `θ>2ℓ−1` in range (§2). Choosing `2θ<t<min(γ,1)` gives the claim of §0. None of these uses the hypothetical cheaper supply of §6.

## 2. First two moves and the inverse bound at c

Use the growing partition of THREE §1: put `η=w^−.02`, `N=⌈w^.1⌉`, `h=(1−η)/N`. In `[L^{10⁹},exp(L/exp(w^.98))]` take primes outside the `K=⌈w^.3⌉` bands there, also omitting divisors of `1+64pg j²` for `1≤j≤L`. Call this set `M_g`; extra fixed deletions of reciprocal mass `o(1)` are allowed. Blocks have width h in `(log log r)/w`. For a given correction list one may omit the union over g beforehand: these integer products have `O(L^{2+o(1)})` prime factors, of negligible reciprocal sum above the cutoff. Thus the same set can serve at launch and at c in the profiled application.

For clarity, the supply assertion just made uses MESH and MANY, **not** the unweighted b count of a different launch. For any fixed `0<α≤.002` take `d=⌊αw/log w⌋` and D a product of d primes in `(w²,2w²]`. Apply MESH with `B=D, D|b, g₀=1`, and MANY with this D and the common prime set above. Then `D=L^{2α+o(1)}`. The sole change to their growing-parameter conclusions is a constant reduction of d. Here are the checks:

* MESH §§1–3's bounds on the progression use `B≤L^.01`; the weight and tail exponents, errors `O(w^.9)` and profile count do not depend on d. In §§4–5 `w^.98+w^.9+w^.4=o(d)`, so the deletion and profile argument still gives the fraction `L^{−(2ℓ−1)−o(1)}` after any weighted deletion of normalized cost `exp(−Ω(d))`.
* In MANY take `z=2^{w−d/3}` in its notation. The determinant lengths, progression and sieve hypotheses are unchanged (`z≤L`, `z^{1/50}>B`). Its §3 errors in log means are `o(d)`, and §2 (4) at `q≤.04 log w` still costs `exp(o(d))`. Hence `zm=2^{2d/3+o(d)}` in its §4, with the same negligible truncation and repeated-pair bounds. Its §5 has `Nj₀=w−o(d)`, `δ_mesh/ξ=100 w^.9/d=o(w^−.04)` and `log(w/d)=O(log log w)`. Thus the failure probability is still `exp(−Ω(d log w))`, beating the displayed union over pairs **with** split-list probabilities. Its §6 weighted deletion costs `exp(−Ω(d))` exactly as before. No variation of the signed estimates with an unbounded exponent is needed.

This gives (1) at `θ=2ℓ−1+2α`, including the quotas of MANY, with `g|D`. In particular the unweighted count in another first-launch profile at a smaller θ would **not** justify (1) unless it survived that profile's own second-exit deletion.

At c put `F_g(c)=c²+4pg`, `u_i=ω_i(F_g)/(hw)`,

    D₀(y)=1−y+y log y,      I=∑ h D₀(u_i),
    Δ=max_{0≤k≤N} ∑_{i≤k} h [H(u_i)−1].

Use `H(y)=yℓ` for the unprofiled case. In the profiled case put `a=j₀/(hw)`, `H(y)=y log y−a log a−(y−a) log(y−a)` for `y≥a`; no smaller value can occur. Use `0 log 0=0`. Both have `H(y)≤yℓ` by binary entropy. The inverse estimate is: after losing `O(X L^−8)` tuples and ignoring cells with `I>3` at additional cost `O(X L^−.9)`, the number `m(c,g)` of input b at each `(c,g)` is at most

    L^{Δ+o(1)},      Δ≤I,     2Δ≤I+1.                               (4)

All surviving cells have `∑hw u_i≤100w`. For the first variant these are precisely REACH §2 (5) and its multiplicity deletions: `n₀|F_g(c)`, at most `L^{o(1)}` choices of s per `n₀` after the small-divisor tail, squarefree `M_g`-part, at most `L^{o(1)}` divisors supported elsewhere after the moment deletion, and only `O(w)` dyads for the remaining part per such divisor. In the second variant use MESH §4 (7) for the maximum in one dyad, **keeping** the row constraint `binom(hw u_i,j₀)` rather than `2^{hw u_i}`. The interval V instead of `(X,2X)` changes no CRT errors or upper main terms. Apply this bound after the other REACH deletions, charging the `O(X L^−100)` further exceptions by the same truncated second moment as there. This yields the sharpened pointwise multiplicity. For either variant the `I>3` tail uses `(4)` and the profile count `≤X L^{−I+o(1)}`, since `I−Δ≥(I−1)/2`. All costs absorb the `L^{o(1)}` list of g.

## 3. Short columns in the signed estimate

Use SIDESTEP's Single convention. The following is its actual second moment, not a deduction from its **weaker sufficient** (SM) with the `.07` loss. At a fixed g take the columns from primes in `M_g` at most `exp(L^t)` dividing c, and write `vw` for their count. In one cell of `u_i,v` let π be the independent-digit mass, as in SIDESTEP. Restrict to `0≤v≤100`, and write

    D_t(v)=t−v+v log(v/t),     A(v)=min(v,.9)ℓ.

The cell has both model and actual normalized mass at most

    L^{−I−D_t(v)+o(1)}.                                             (5)

Indeed the column mass is `tw+o(w)` by Mertens, including `t=1`. At each prime the hits of `F_g` and c are disjoint. The same list factorials, no-other-hit product and Bonferroni transfer as in REACH (7) give (5), using the truncated mass for the c-list and the full masses for `F_g`. All omitted mass at the top when `t=1` is `o(w)`; we are computing only fixed powers of L. The `v>100` tail may be charged by the unordered-list bound for c as in REACH §3 (or (4) with `I≤3`). There are `L^{o(1)}` cells.

Use the first `d′′=min(vw,⌊.9 w⌋)` columns, all **nonempty** subsets, so `R=2^{d′′}−1=L^{A(v)+o(1)}` if `d′′≥1`. With exceptions in this cell of cardinality at most

    X L^{−I−D_t(v)−A(v)+δ+o(1)} + O(X L^−7),                         (6)

each c has at least `L^{A(v)−δ−o(1)}` different pairs `(j,e)` satisfying (2) with an available z. When `A(v)≤δ`, (6) may include the whole cell as exceptional by (5); any retained c still needs at least one pair, sufficient for §4. In particular include the whole zero-column cell as exceptions.

**Details of the adaptation.** We give the changes of parameters and masks, not a full rederivation of SIDESTEP or COVER. In SIDESTEP §§1–3 take `S=L^{ℓ−δ}` rather than `L^.68`, use its `m=⌊w⌋` exact medium primes (including the upper-subinterval requirement) and one in each band, with all other hits forbidden through `Z=X^{1/w²}`. Keep the **full** medium set for the label primes, not the shortened column set. In that notation put `a₀=L^{−ℓ}R`. The two bounds (3) there hold with right side `π S a₀ L^{o(1)}+O(L^−20)`. Indeed:

* Conditioned on the register, distinct subset products have nonsquare product; the one- and two-split means in its (2) on the labels are unchanged. Only the cell mass and number of columns change. The shortened list is a function of the full c register. The same subset inversion, independent-register replacement and `O(1/S)` relative no-hit comparison apply: `S<L`, the lower column cutoff exceeds `L^{10⁸}`, and distinct multipliers have difference `<S`. The same-label diagonal is bounded by `π L^{o(1)}(a₀+a₀²)+O(L^−30)`, hence no extra R. Its §3 lower bound `∑ I_j≫S/log S` off mass `O(L^−30)` applies as `S=L^{ℓ−δ}<L` and the full small-prime period is `X^{o(1)}`.
* For distinct multipliers the proof in SIDESTEP §§6–7 gives `|𝔼 1_Φ E_j E_{j′}|≪L^−100`, using INTERSECT (9) and SIDESTEP (4), **before** weakening to (SM). In particular there is no `.07` loss here. The register still observes c and `F_g` at at most three marks, and the shortened column rule and exclusion of the empty subset only change the bounded functions `α_m(C), ξ_a(C,W)`. Neither the allowed rough β nor the function of the second cofactor changes. In that proof `|j−j′|≤L`, `4jj′≤4L²`, `x≍Xjj′∈[p^.049,p^.051]`, and the short-variable dyads still obey the two bounds in SIDESTEP §5 by the same upper-subinterval test. `R²≤L²`, so the `L^{30}` allowance in its §7 still suffices.

Consequently both the centered unsigned sum and signed error sum have second moments `≤π S a₀ L^{o(1)}+O(L^−20)`. Chebyshev at a sufficiently small multiple of the lower bound `S a₀ L^{−o(1)}` for the conditional unsigned main term gives (6) by (5), since `S a₀=L^{A(v)−δ+o(1)}≥L^{−δ+o(1)}`. On success the positive sum `∑(A_j+E_j)` in SIDESTEP is at least this size. Each term at a given pair costs `O(w²)` by Mertens, so we obtain the stated pair count, not just one pair. Its giant prime Q splits by the negative bit and `(e/n)=1`, as in SIDESTEP §1.

For the z interval use COVER §§1–2 as in REACH §3 with **all m** exact medium primes: take the arc exponent `ℓ−δ/3<ℓ`. For each fixed δ this gives a failure set `O(X L^−30)` simultaneously over the pairs, by the same CRT proof with list costs `L^{2+o(1)}` and the independent punctured grids at the exact primes. Here `n L^{−ℓ+δ/3}≤2X L^{−2δ/3}<Y`, so `(Y,2Y)` is attained. The full-circle bound is uniform over all translations by the other orientations. The Type II lift at `k=(p+4eu²)/n`, `u=(cj/e)z`, now has `x=cj V′`, `n V′=p+(cj/e)z²`, `(V′,z)=1`. Thus credit and debt are exactly `cj,z`. The direct level and unrestricted lock follow as in REACH §3: `e u²≤p^{.2+o(1)}`, `x/k≤p^{.05+o(1)}`, `k≥p^{.95−o(1)}` and both left sides of CHARGE §3 (2) are `≤p^{.7+o(1)}`.

**Handoff.** Since `D_t(v)+A(v)≥t/2` (minimize at `t/2` below the cap; above it `.9ℓ>1/2`), (4)–(6) cost `≤X L^{−t/2+δ+o(1)}` input b, including all cells and g. The separate spacing failures cost `O(X L^−26)` by (4). These losses are negligible by the hypotheses. Also, by (4)–(5) one can retain only cells with

    I−Δ+D_t(v) ≤ θ+o(1).                                           (7)

For example choose the positive tolerance tending to zero slowly enough to absorb all uniform `o(1)` terms, the `o(1)` in the supply, and the cell and g counts. This argument uses no independence conditional on arrival.

## 4. Paying for the input multiplicity

At each retained `(c,g)` spread mass `m(c,g)` equally over the successful pairs of §3, choosing one z per pair. For each of the `m(c,g)` b this divides one unit over its extensions. By (4) and the pair count the mass on any one `(c,g,j,e)` is at most

    L^{Δ−A(v)+δ+o(1)}.

The key bound is `r Δ≤I+K_r+o(1)`. For the unprofiled choice maximize `r(yℓ−1)−D₀(y)` at `y=2^r`. For profiled rows maximize

    r(y log y−(y−1) log(y−1)−1)−D₀(y),     y≥1.

The derivative `r log(y/(y−1))−log y` is strictly decreasing. At `r=1.8` its zero lies in `(2.50363,2.50365)` and the value there is below `.43784` by the tangent at `2.50364`; at `r=2` the zero is `(3+√5)/2`, giving `<.58046`. The decimals can be checked by reducing logs to `[1,2]` and using `2∑_{i=0}^{39} u^{2i+1}/(2i+1)` for `u=(y−1)/(y+1)`, error `≤2|u|^81/(81(1−u²))`. Replacing a by 1 costs `o(1)` uniformly in this maximization: for `1/2≤a≤1` the derivative is negative beyond 10 and continuity on the remaining compact domain includes `y=a` (alternatively shift `y−a` to a common variable). Sum on the maximizing prefix of width at most one, since `K_r≥0`, and use nonnegative costs on the suffix.

Combining with (7) gives `(r−1)Δ≤K_r+θ−D_t(v)+o(1)`. But

    D_t(v)+(r−1) A(v) ≥ t(1−2^{1−r}),

by minimizing at `t 2^{1−r}` without the cap and using `.9ℓ(r−1)>1−2^{1−r}` on each displayed row. Thus the individual mass is at most `L^{B+o(1)}` with B in (3), a gain from keeping the **same v** in both estimates.

## 5. The prime and the unit class at fixed `(z,e)`

In (2), `e|c` gives `P Q≡−1 mod e` directly, hence `(z²+4pe)/n≡−z² mod e` without any assumption on `(z,e)`. In particular P is in **one unit class** modulo e for a given Q. This is stronger than knowing just that P divides `z²+4pe`.

First remove all n for which `n+1` has more than `⌊w/√(log w)⌋` distinct prime factors through L. The number through `8XL` is `O_A(X L^−A)` for every fixed A by the unordered-list bound in REACH §2. For each n charge at most L choices of j, `L^{o(1)}` of g, L of e (from at most `.9w` columns per `(c,g)`), and the previous maximum individual mass. On the remainder each n leaves at most `L^{o(1)}` choices of j by the exponent-vector count there, and j determines c.

For each e in (2), charge triples of distinct positive odd divisors `P_i≤X^.1` of `z²+4pe` with `ω(P_i)≤2w` in any one common unit class mod e. Summed over z in `(Y,2Y)`, they number

    ≪ X L^{12} e^{−4/3}.                                           (8)

This is HARMONIC §2 (3): the proof uses only `(P_i,2pe)=1`, `[P₁,P₂,P₃]≤X^.3<Y`, and the determinant and dyad estimates there, not its particular e endpoints. In detail the lcm weight splits into a common factor and three pairs `x_i,y_i` with `P_i=B₀ x_i y_j y_k`, `(x_i,y_i)=1`. The ratios `x_i/y_i` are distinct and equal mod e. In dyads of areas `Z_i` we have `Z_i Z_j≫e` and `∏ Z_i≫e²` by ordering the fractions and multiplying consecutive determinants. The smallest box can set the class at bounded harmonic cost; each other box costs `O(1/Z_i+1/e)` by spacing. Their combined cost is `O(e^{−4/3})`. The `O(L⁶)` dyads, common harmonic factor `O(L)` and `2^{6w}` root bound fit (8).

At fixed z,e at most 23 giant Q occur, since `Q≥X^{1−o(1)}` divides `z²+4pe≤X²²`. Delete each group at `(z,e,Q)` with three or more distinct P's, charging its size to the ordered triples. Summing (8) even over **all** `e≥L^{10⁹}` costs `O(X L^{12−10⁹/3})`, harmless with the 23, the `L^{o(1)}` g and j costs, and the mass bound of §4. On the remainder the multiplicity of **quadruples** `(c,g,j,e)` (not individual b's) at `(z,e)` is `≤46 L^{o(1)}` before weighting. This proves (3) and the stated counts, retaining mass `M≥X L^{−θ−o(1)}`. ∎

## 6. A fourth move: a weighted different-correction target

At z in `(Y,2Y)` one more strict transfer with credit `zj′` is available except on a set E of cardinality

    |E| ≤ Y L^{−1/2+δ′+o(1)}                                       (9)

for any fixed `0<δ′<.001`. This is a conditional analytic adaptation, not part of the deterministic estimate. Apply §3 afresh at `t=1`, `S′=L^{ℓ−δ′}`, target `(Y L^{−δ′/2},2Y L^{−δ′/2})`, without an incoming F-test. The same prime set with `g=1` suffices. Use `Z=X^{1/w²}` **unchanged** and the same bands and medium range: `x≍Y j′ j′′` still lies in the prescribed determinant box, and the CRT and period comparisons lose only fixed log powers against `Y=p^{.05−o(1)}`. The spacing comparison uses `8Y L^{−2δ′/3}<Y L^{−δ′/2}`. Sum (6) with `I=0` and `D_1(v)+A(v)≥.5`, including the two elementary tails. No c or e enters this application.

Thinning by a common scalar if necessary, take total mass `M=X L^{−θ+o(1)}` in §§4–5. Write `R_e(z)` for the weight there and `R(z)=∑_e R_e(z)`. Suppose `θ+B<.5`. **For some such extension and weighting at each p**, a sufficient remaining estimate, for some fixed `ε>0`, is

    ∑_z ∑_{e≠f} R_e(z) R_f(z) ≪ X L^{.5−2θ−ε}.                     (10)

Indeed `∑_{z,e} R_e(z)²≤M L^{B+o(1)}` by (3). Choose `δ′<min(.5−θ−B,ε)`. Then `(∑_{z∈E}R(z))²≤|E|∑_z R(z)²=o(M²)` by (9)–(10). This proves the fourth strict whole-debt move conditionally. For different e and f at common z, the corresponding labels have `gcd(n,n′)|e−f` by subtraction, hence disjoint giant primes. No diagonal or shared-giant hypothesis remains.

For example at `t=1`, `δ=.0001`, the condition `θ+B<.5` holds for `θ≤.145` unprofiled or `θ≤.215` profiled (row `r=1.8`), by substitution. The thresholds at vanishing δ from these rows exceed `.14564` and `.21544`, respectively. There is **no unconditional supply (1) at those costs**. The MESH/MANY guarantee used in §2 costs `θ=2ℓ−1+2α>.386`, even for arbitrarily small fixed α. Reducing the bank does not bring that guarantee below `.2155`; the displayed profiled diagonal test fails even before (10). [HUB](HUB.md) `74171cbb2` §6 would give the profiled input at `θ=.134` **conditional on its open (5)**, a growing-order distinct-shift signed moment, and its other inputs. HUB's §1 `.13` first-drop count alone does not give (1), and its §5 second drops do not supply this fixed-list, profiled handoff. Even using HUB §6 would still require our third-step inputs and (10). At the cheaper thresholds (10) allows nearly `L^.5` over `M²/X` in the exponent; this comparison does not account for the slight narrowing `Y/X=L^{−δ/2}`. There is no proof of (10) here. One label exceeds the terminal interval; two disjoint giant factors do not justify multiplying two interval probabilities, and the arbitrary CRT law of [COLLIDE](../z131/COLLIDE.md) §3 is not a law on the actual interval.

## 7. A power saving for different corrections at affinely related parents

This estimate uses the **integer** square, not merely the fact that both congruences have local roots. It does not need the giant primes, which is why we can apply it to a whole family of parent pairs at once. Keep `X=p^.05`, and fix any upper bound `E_*=X^{o(1)}`. All constants below are for sufficiently large p. Use

    β=10^−9,       κ=10^−11,       H=X^κ.

Consider all ordered pairs of positive integer triples `(n,e,z; n′,f,z′)` with

    X/L≤n,n′≤8XL,     e,f≤E_* squarefree,     z,z′≤2X,
    n|z²+4pe,         n′|z′²+4pf.                                      (11)

**Sparse-pairs lemma.** There are `O(X^{1−β/2})` ordered pairs (11) admitting simultaneous relations

    a n′−b n=h,        A z′−B z=c₀,                                 (12)

with `1≤a,b,A,B≤H` and `|h|,|c₀|≤H`, except that for `h=0` we exclude from the count the case `e=f, z=z′`. The coefficients and both corrections may vary with the pair. In particular, for **different** corrections and shared z, the lemma covers every label pair with the first low-height relation. It also covers equal corrections and distinct z under that relation when the second relation holds.

**Application.** Apply (11) to (2) with `E_*=exp(w L/exp(w^.98))`. The label n lies in range, as does n′. If two parents `c,c′∈V` satisfy `a₀ c′−b₀ c=h₀` with coefficients of height at most `X^{κ/10}` and `a₀,b₀>0`, then their labels admit the first relation of (12):

    a₀ j n′−b₀ j′ n = 4 j j′ h₀−a₀ j+b₀ j′.

The multipliers are `≤L`, so all three coefficients fit. Each n leaves at most L choices of c. Thus we may remove **every c incident to such a different-correction collision**, losing `O(X^{1−β/3})` parents, hence `O(X^{1−β/4})` input b after multiplying by `L^{3+o(1)}` using (4) and the g count. This includes any two parents in an interval of length `X^{κ/10}` or with a short rational ratio. The same removal can enforce the following stronger per-parent conclusion: *all distinct triples* `(j,e,z)` at any one remaining c, using the ranges and congruence of (2), have **distinct z with no second relation of (12)** between them. Indeed use `a₀=b₀=1,h₀=0`. If `j≠j′` then `h=j′−j≠0`; if `j=j′`, the case excluded for `h=0` is the identical triple.

Hence at each surviving `(c,g)` the number of distinct z from §3 is `≥L^{A(v)−δ−o(1)}`, not merely that many pairs. For example `t=1, θ=.3904, δ=.0001` gives at least `L^.173` such z, since (7) and `Δ≤I` force `v>.25` by `D₁(.25)>.40`. In general `v>.18t` since `D₁(.18)>.51`; one may choose δ small compared with t. The removal also preserves all the mass conclusions in §§4–5. It is not necessary to know which z will fail the next move to make this deletion.

### 7.1. Elimination

If `h=0`, put `d=(n,n′)`, so `n/d,n′/d≤H`. Modulo d the root equations imply

    2 B c₀ z + c₀²+4p(A² f−B² e) ≡ 0,
    d | (c₀²+4p(A² f−B² e))² + 16pe B² c₀².

The last integer is nonzero except when `c₀=0` and `A² f=B² e`, which by squarefreeness implies `e=f, A=B, z=z′`. Otherwise for fixed coefficients and e,f there are `X^{o(1)}` possible d by the divisor bound, then at most `H²` pairs of labels per d. For each n there are `X^{o(1)}` choices of z: at odd primes off pe at most two roots per prime power, at odd primes of pe at most one by squarefreeness and `p>E_*`, and at 2 a bounded number by dividing by 4 and lifting unit roots (when `2|e`, `−pe` has valuation one). The interval has length `≤2L n`. The same applies to z′. This case costs at most `X^{8κ+o(1)}` even counting all coefficients.

Now fix a tuple of coefficients with `h≠0` and fix e,f. Write `D=n n′` locally, and set

    W(x)=4p a [ B² e/x − A² f/(x+h/b) ].

Eliminating `z′` and subtracting the multiples `a B² n′(z²+4pe)` and `b n((Bz+c₀)²+4p A² f)` gives

    D T = h B² z² − 2b B n c₀ z − b n c₀² + D W(n)                 (13)

for some integer T. In particular `T=⌊W(n)⌋+u` with `|u|≤X^{4κ}`, since the terms outside `DW` are `O(H³ X² L)` and `D≥X²/L²`. For each such u the discriminant test is

    Δ_u(n) := a b D c₀² + h D [⌊W(n)⌋+u−W(n)] = (h B z−b n c₀)².   (14)

Here `DW(n)=4p(a B² e n′−b A² f n)` with `n′=(bn+h)/a`; hence the left side is integral when n′ is. For fixed u,n there are at most two z, and each fixes z′. Merely requiring the large product D to divide a given integer in (13) would be ineffective; we will test the square in (14) at many **small** primes.

### 7.2. Floor residues at fixed p

Split n into full dyads `(N,2N]` covering the stated range, so `N=X^{1+o(1)}`. Take any two different primes `r,s∈(X^β,2 X^β]`, `d=rs`, and **any** residue class `n=l mod d`. Within that class the fractions `W(n)/d mod 1` have discrepancy `O(X^{−10^−8})`, uniformly in all the fixed data above. No integrality or size restriction on `(bn+h)/a` need be imposed on the complete dyad.

To see this, take `k=20` when `B² e≠A² f`, and `k=19` otherwise. On the dyad,

    |W^{(k)}(x)| = 4p a k! |B² e/x^{k+1} − A² f/(x+h/b)^{k+1}|.

In the unequal case the difference of the integer coefficients has magnitude at least one, so the expression in absolute values is asymptotic in magnitude to `|B²e−A²f|/x^{21}`, uniformly (the relative shift is `O(H/N)`). In the equal case it is asymptotic in magnitude to `20 B² e |h|/(b x^{21})` by the mean value theorem. The derivative has fixed sign and its maximum and minimum magnitudes have bounded ratio. Because `p=X^{20}`, for any integer `1≤i≤X^{10^−8}`, the phase `i W(l+d m)/d` has kth derivative of magnitude between `X^−1.01` and `X^−.99` on the progression-index interval, retaining that ratio bound. Indeed the additional factor is `i d^{k−1}`, and the coefficient factors before it are between `H^−1` and `O(H⁴ E_*)` up to fixed constants and the dyad powers of L (in the equal case use `a B² e |h|/b≤H⁴ E_*`).

Here are explicit differencing margins. The progression length `M=N/d+O(1)` is at least `X^.99`. Difference `k−2≤18` times using positive shifts up to `J=⌊X^.02⌋`, keeping the common subinterval. By integration the resulting second derivatives have fixed sign, bounded ratio and magnitude between `X^−1.01` and `X^−.63`. The classical second-derivative bound `O(M√λ+1/√λ)` for magnitude comparable to λ is `O(M X^−.30)`. At each preceding stage the squared sum normalized by `M²` is `O(1/J)` plus O of the maximum normalized differenced sum, by van der Corput's inequality. All lengths are `M−O(18J)`. Thus the original normalized exponential sums are `O(X^{−.02/2^18})`, and Erdős–Turán with the indicated frequency cutoff proves the discrepancy assertion.

Consequently `⌊W(n)⌋ mod d` differs from uniform on those residues by `O(d X^{−10^−8})` in total variation, by using the d consecutive half-open arcs of length `1/d`. This also holds for negative W. For example the discrepancy estimate can be used with any choice of endpoint convention by taking limits of intervals.

### 7.3. Square sieve and total cost

For each prime r in the band above let `U_r(n)` be the indicator that (14)'s left side is a square modulo r, **including zero**, minus `(r+1)/(2r)`. This is defined for all n by using `(bn+h)/a` and the polynomial formula for `DW` modulo r; `r>H` so a is invertible. For different r,s the dyad mean satisfies

    |𝔼_n U_r U_s| ≪ X^−β + d X^{−10^−8} ≪ X^−β.

Indeed except where `r s` shares a factor with `n(bn+h)`, the floor coefficient `h D` is a unit at both primes. In each class `n mod d` the two centered tests then have product mean zero under a uniform floor residue, by CRT. The exceptional classes have total mass `O(1/r+1/s+1/N)`, because b is a unit at both. Thus the bound follows from §7.2.

The mean square of the average of `U_r` over this prime band is `O(X^{−β+o(1)})` by PNT, the diagonal being bounded by the reciprocal number of primes. Any success of (14) has this average at least `1/3`. Thus at fixed u, e,f and coefficients the count on a dyad is `≤X^{1−β+o(1)}`. The six integer coefficients cost `O(X^{6κ})`, u costs `O(X^{4κ})`, and e,f and dyad counts together cost `X^{o(1)}`. Since `10κ<β/2`, this proves the lemma. ∎

This controls a thin part of (10), not generic pairs: in particular the proof has paid by cardinality for the affine coefficients. At denominator height T a Dirichlet approximation only gives a relation with error `O(X L/T)`, so the short-height and small-error conditions here are not automatic.

## 8. Uniformity at arbitrary shifts

Here the two triples (11) have **the same z**, but `e≠f`. Keep the same size convention `E_*=X^{o(1)}`. In this section only put

    β=10^−22,   κ=10^−24,   ν=10^−20,   ρ=10^−12.

**Theorem.** For any positive integer coefficients `1≤a,b≤X^κ` and **any integer h**, the total number of ordered pairs in (11) with shared z, different corrections, and

    a n′−b n=h                                                        (15)

is `O(X^{1−β/2})`, uniformly, including the sum over all e,f. This does not treat `a n′+b n=h` with positive coefficients.

**Conditional application.** Expand (10) into pairs of weighted quadruples `(c,g,j,e)` and `(c′,g′,j′,f)` with the same z and `e≠f`. Keep only pairs whose labels satisfy some relation in a menu of `≤X^{κ+o(1)}` relations (15). This restricted sum is `O(X^{1−β/3})`: at each `(n,e,z)` there are `L^{o(1)}` quadruples after §5's j deletion and the g count, each of mass `≤L^{B+o(1)}` by §4, and `κ<β/2−β/3`. The menu can be chosen **after** seeing the population. For example any `X^κ` prescribed differences `c′−c` give at most `L² X^κ` such relations with `a,b≤L`, by the formula in §7. Removing their incident parents costs `O(X^{1−β/3})` parents since n leaves at most L choices of c, hence `O(X^{1−β/4})` input b by (4). This is a uniform large-shift estimate, not the sum over an entire Farey fan.

The extra work is to absorb the shift in the floor offset, and then to handle a modular inverse with potentially large denominator in the phase. The powers are deliberately very small to give an elementary prime-power argument without a squarefree restriction on h.

**Notation local to §8.** `d,u,v` are a gcd and its two quotients; `T,k` a cofactor combination and its offset; `D` the two-prime sieve modulus; `C` the integer in §8.1, not the implied constant `C_m` of (20); `m=21` the large-v difference order; M in §8.3 an upper length, not the §6 mass. The prime-power exponent j in §8.2 is unrelated to the progression index in §8.3 or to the multiplier of (2).

### 8.1. Absorbing the shift

By symmetry take `h≥0`. If `h=0`, `(n,n′)≥n/a` must divide `4p(e−f)`, impossible by size and primality. Otherwise `h≤8X^{1+κ}L<p`. Fix e,f. Put `d=(n,h)`, `u=n/d`, `v=h/d`, so `(u,v)=1` and `a n′=d(bu+v)`. Define

    q=(z²+4pe)/n,    q′=(z²+4pf)/n′,    T=a q−b q′.

Then `d(u T−v q′)=4p a(e−f)`. In particular `d|4a(e−f)` since `d<p`. Fix d, with `X^{o(1)}` choices by the divisor bound and `d≤X^{κ+o(1)}`. Write

    C=4p a(e−f)/d,        W(u)=(4p a/d) [e/u−b f/(bu+v)].

Thus `T≡C/u mod v` and

    T = W(u) + v a z²/[d u(bu+v)].                                  (16)

Let `t₀=C/u mod v` be a least residue (zero for `v=1`). Then

    T=t₀+v(⌊W(u)/v−t₀/v⌋+k),       1≤k≤4d L²+1≤X^{κ+o(1)},                 (17)

since the last summand of (16) divided by v is `d z²/(nn′)≤4d L²`. **There is no factor v in the number of offsets.** For fixed k,u the positive z is determined. It remains to sieve for the square in (16).

Let `r,s∈(X^β,2 X^β]` be distinct primes not dividing `a b h d`, and write `D=rs`. For each such D observe

    F_D(u)= W(u)/(v D) − C inv_v(D) inv_v(u)/v     mod 1.            (18)

The inverse term is interpreted as zero at `v=1`. For fixed k the residue of (17) is

    T≡v (⌊D F_D(u)⌋+k) mod D.                                      (19)

Indeed take `ϱ=t₀/v mod D` by modular division; then `(v ϱ−t₀)/D` is integral and congruent to `−C inv_v(D) inv_v(u)` modulo v. Insert the integer shift `ϱ` inside the floor in (17) to obtain (19).

### 8.2. A complete bound for a differenced inverse

Here is the bound used for the inverse in (18). Let `m=21`, `J_ℓ=⌊X^ρ⌋`, choose positive integer shifts `h_t≤J_ℓ` for `1≤t≤m`, and put `s_I=D∑_{t∈I}h_t` for each subset I, including `s_∅=0`. Let

    R(y)=∑_I (−1)^|I| /(y+s_I),     P₀=∏_{I≠∅} s_I²,    B₀=2^{m+1}.

All denominators must be units; repeats among the nonzero shifts are allowed. For any integers ξ and σ, with `e_v(t)=exp(2π i t/v)` on residues,

    |v⁻¹ ∑_{y mod v}^* e_v(ξ R(y)+σ y)|
        ≤ C_m^{ω(v)} v^{−1/(3B₀)} gcd(v,ξ P₀)^{1/B₀}.              (20)

**Proof.** By CRT take each prime power `λ^j` exactly dividing v, multiplying ξ,σ by the same local unit. For `j=1` and `λ∤ξP₀` the term at zero is a genuine simple pole distinct from all others. The rational function is not of Artin–Schreier form (a pole of `g^λ−g` has order divisible by λ). Use the Weil–Bombieri bound for a nontrivial additive character on the affine line over `𝔽_λ` (Bombieri, *On exponential sums in finite fields*, 1966): for this nonexceptional rational phase the complete sum off the poles is `O_m(√λ)` since there are at most `2^m` finite poles of order one and at most one pole of order one at infinity, even after collecting repeats. This gives `O_m(λ^−1/2)` after normalization, allowing the at most `2^m` extra excluded points. When `λ|ξP₀` the trivial bound suffices at `j=1`.

For `j≥2`, average by translations `λ^{⌈j/2⌉} t` with t running modulo `λ^{⌊j/2⌋}`. These preserve all unit restrictions; the first Taylor term is exact mod `λ^j` by expansion of the unit inverses. Thus only classes with

    (ξ R′(y)+σ) ∏_I (y+s_I)² ≡ 0 mod λ^{⌊j/2⌋}

can contribute. The left side is an integral polynomial of degree `≤B₀` with constant term `−ξP₀`. If the constant term has valuation `b₀<j₀=⌊j/2⌋`, the roots occupy at most `B₀` residue classes modulo `λ^r₀` where `r₀=⌈(j₀−b₀)/B₀⌉`. Otherwise choose `B₀+1` roots distinct at that precision, interpolate the polynomial at them and evaluate at 0. Every Lagrange denominator has valuation at most `B₀(r₀−1)<j₀−b₀`; each summand would have valuation greater than `b₀`. Thus the root fraction is at most `B₀ λ^{−(j₀−b₀)/B₀}`. For `b₀≥j₀` use the trivial bound. Since `⌊j/2⌋≥j/3` and the truncated valuation at j suffices, multiplying proves (20). ∎

### 8.3. The progression estimate

Restrict n to a dyad of §7.2 and to the size range for `n′=(bn+h)/a`, not its integrality; these give an interval for u. In any class `u=l mod D` restrict to `(u,v)=1`. We claim the **absolute** discrepancy (count minus expected length times the number of eligible points) of (18) on this set is `O(X^{1−ν})` for every arc. In particular this need not be a relative saving on short pieces. Use Erdős–Turán through integer frequencies `1≤i≤X^ν` (the trivial count is `O(X L)`; in fact `O(X L/D+1)=O(X)` in the class).

We use the following iterated van der Corput inequality for a 1-bounded sequence on an interval of length **at most** M and `1≤J≤M`. With S its sum and `S_{h₁,…,h_q}` the q-fold multiplicatively differenced sum on the common interval (complex conjugation on alternate vertices),

    (|S|/M)^{2^q} ≪_q 1/J + max_{1≤h₁,…,h_q≤J} |S_{h₁,…,h_q}|/M.

Pad by zeros. At a single step Cauchy applied to the J translates costs `O(1/J)` on the diagonal and the maximum normalized differenced sum off it. Iterate with the same upper length, using `J≥1`.

**Small v, `v≤X^.001`.** Split the progression further modulo v into at most `φ(v)` progressions of step `D v`, so the inverse phase is constant. On the n-dyad we have `u=X^{1+O(κ)+o(1)}`, `v/(bu)≤X^{−.998}`. As `e≠f`, the 20th derivative of `e/u−f/(u+v/b)` has fixed sign and magnitude asymptotic to `20! |e−f|/u^{21}` with bounded ratio of extreme magnitudes. In the progression index (step `D v`) the 20th derivative of `i W(u)/(v D)` therefore has magnitude between `X^−1.01` and `X^−.97`: use the factor `4p a i (Dv)^{19}/d` and `p=X^{20}`. Apply 18 differences at shifts through `J_s=⌊X^.02⌋` as in §7.2; the second derivative has magnitude between `X^−1.01` and `X^−.61`. The same normalized saving `O(X^{−.02/2^18})` holds with normalization `M=10 X L/(d D v)≥X^.99`, an upper bound on the number of terms even if the interval is shorter (use this M in all Cauchy and second derivative bounds). Summing over the v classes leaves `O(X^{1−6·10^−8})` for each frequency.

**Large v, `v>X^.001`.** Now difference the *whole* sum `m=21` times in the index of the progression `u=l+D j` with positive shifts up to `J_ℓ` of §8.2. Insert the coprimality test as zeros, so all `u+s_I` must be units for a differenced term to survive. On the common interval the m-fold difference of the real phase `i W(u)/(v D)` is `O(X^−1.9)` by integration: the mth derivative in u costs

    ≪ i p a ( e/u^{22} + b^{22} f/(bu+v)^{22} )/(d v D),

and the differencing factor is at most `(D J_ℓ)^{21}`. Here `u≥X/(d L)`, and `bu+v≥u`. Thus this phase may be omitted at negligible absolute cost. The remaining term is, up to conjugation, the inverse in (20) with `ξ=i C inv_v(D)`. Since `v<p` and `C=4p a(e−f)/d` with integer `C/p`,

    gcd(v,ξ)≤ X^{ν+κ+o(1)},     |P₀|≤(21 D J_ℓ)^{B₀}≤X^{.000005}.

It follows from (20) that **every** normalized complete Fourier coefficient is `O(X^{−7·10^−11})`: use `(.001/3−.000005)/2^22>7·10^−11`, `C_m^{ω(v)}=X^{o(1)}`. Replacing y by `l+D j` preserves this bound since `(v,D)=1`. By completion the sum on any common interval is therefore `≪(X L+v log(2v)) X^{−7·10^−11}≪X^{1−6·10^−11}` (whole periods and the harmonic bound for the incomplete Fourier coefficients). The displayed van der Corput inequality with `M=10X`, `J=J_ℓ`, `q=21`, gives `O(X^{1−ρ/2^21})` for the original sum. In particular `ρ/2^21>4·10^−19>ν`. This proves the claimed discrepancy in both ranges after the logarithmic frequency sum. The two uses of differencing are different: at large v, 21 tiny shifts **remove** the real term before completing the inverse; at small v one keeps a nontrivial second derivative instead.

### 8.4. Completing the count

Sieve for the square

    (v z)² = v d u(bu+v) [T−W(u)]/a                                  (21)

at primes from §8.1, including zero residues. These primes exclude only `O_β(1)` divisors of `a b h d`. In (21) the term with W simplifies to `4p v [e(bu+v)−b f u]`, so the expression on the right can be tested at each prime regardless of the integrality of n′. Repeat §7.3's centered square test on all u in the interval with `(u,v)=1`. For each pair r,s the classes with `gcd(u(bu+v),D)>1` contain at most `O(X L X^−β+1)` points. On the other classes the coefficient of T is invertible. Formula (19) and the discrepancy in §8.3 replace T by uniform residues mod D at total cost `O(D² X^{1−ν})` for the sum: D arcs for each of D progression classes. This is `O(X^{1−β})`. Hence the sum of the squared average of the centered tests is `≤X^{1−β+o(1)}`, including the diagonal by PNT. Each successful u contributes at least `1/9`. As in §7 the number of dyads, correction choices and d values is `X^{o(1)}`; the offsets k cost `X^{κ+o(1)}`. This proves the theorem. ∎

In contrast to §7 we can fix any large shift in advance without weakening to a bound growing with its magnitude. But the loss for the **number** of shifts tested is still linear. Even if `a=b=1`, summing over `O(X L)` shifts is worse than just bounding the number of labels at fixed z,e by the divisor bound. This uniform estimate alone does not give (10).
