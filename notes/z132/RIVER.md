# RIVER — two consecutive net contractions

## §0

Result: At each sufficiently large hard prime there are four whole-debt transfers between unrestricted direct minima, with a net contraction **in each pair**: `H → b → c → d → z`, `H/c>4 L^.13`, `c/z>L^.0003/2` for `L=log p`. The two-step test at c tolerates arbitrary concentration within a prescribed divisor-weight budget (§4).

Label: **CONDITIONAL** on [z131 SIDESTEP](../z131/SIDESTEP.md) (4) and [INTERSECT](../z131/INTERSECT.md) (9) in their stated ranges and the inputs below, in particular Dirichlet GRH (external Lean verification reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed) and Hughes [arXiv:2612.15815v1](https://arxiv.org/abs/2612.15815v1) proof internals as adapted there, not the paper's stated theorem. We use proposed estimates, not an independently verified analytic stack. The first arrow and its unweighted count (§2) alone are PROVED relative to DENSE, MESH and their §0 inputs incl. GRH, no Hughes. All z131 references here are as at `471e59584`.

Scope: The order includes `b<z<c<d`. **Only b is a new record low after H.** Not four strict drops (compare the three in [THREE](../z131/THREE.md)), not a contraction from arbitrary c, not a way to re-enter the same hypothesis at z. Not a minimum over levels, cumulative credit, compactness, payment to one or ES. No effective onset. Even `w^.02>3` at `w=log L` would need `w>3^50`, and the numerical slacks here require much more.

Review: none.

Triage: NULL for STATUS (conditional pointwise partial transfer).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No split auxiliary prime `3 mod 4` for `−p` at an odd unit square. Nor is the negative product bit available.|
|F2 numerator eight|`4` is square, `4bs−1` gives positive Jacobi signs on divisors of b; no additional even factor or prediction at 131,241.|
|F3 composites|Prime p used in twists and exact gcds. No prediction at 4545.|
|F4 restricted|Not even an integral solution. No claim about ★, López or II₁ at 409,2521,3361.|

All sampling, including at near squares, fixes p. We count unfinished states, using actual divisibility for their locks but no inference of a final tied divisor from rank or a multiplicity estimate.

## 1. Statement

Let p be prime in `{1,121,169,289,361,529} mod 840`. At each direct level `0<k<p`, `k≡3 mod 4`, `x=(p+k)/4`, minimize over both types, all credits and all lifts in positive integers:

    T=1 or p,   G|x,   k | T+4Gu²,   D=(u,x/G),   credit=GD,   debt=u/D.

Take natural logs, `L=log p, w=log L, ℓ=log 2, X=p^.05, Y=X L^.25`. For sufficiently large p there are five levels with Type II (`T=p`) lifts attaining the unrestricted minima with respective (exhibited credit, minimum debt)

    (1,H) → (H,b) → (bs,c) → (cj,d) → (di,z),                      (1)
    8X L^.38 < H ≤ 16X L^.38,          X<b<2X,       Y<c<2Y,
    Y L^(μ+.00010) < d < 2Y L^(μ+.00010),          0≤μ≤.24958,
    Y L^−.00030 < z < 2Y L^−.00030,                  s,j,i≤L.

We can fix everything up to d, then for **every** `1≤M≤L^.0001` and residue class mod M obtain z in that class, even with i fixed. As usual the credit promise is for the exhibited minimizer at the indicated level. The first four use `G=1`. The last level may use a product of the actual primes of d. No distinctness between H and d is needed; if desired their levels can be kept distinct by avoiding `d=H` (see §4).

The first contraction `H→b→c` includes a rise by a factor `≍L^.25`; the second `c→d→z` starts with another rise. In contrast [WIDE](../z131/WIDE.md) §§10–12 contracts over three transfers after one drop and two rises. The new ingredient here is to retain a **conditional cost at c** all the way through the next two transfers. High incoming multiplicity means the occupied c-profile can itself be rare, making the next sign test cheaper on that profile. We need the first unweighted cost below `.13902`; WIDE's `.144` would miss this budget.

## 2. Initial strict drop

Write `D(t)=1−t+t log t` (`0 log 0=0`; D in the rest of the proof is not the lift gcd), `H_a(t)=t log t−a log a−(t−a)log(t−a)` for `t≥a`. At the first two levels of (1) at least `X L^−.13850` distinct b occur.

Use [DENSE](../z131/DENSE.md) §4 with `B=1, Z=L^.38`, `η=10^−12`. On the scale `(log log r)/w ∈[0,1−η]` take twenty consecutive bands of lengths `l_i`, subdivided each into fixed fine blocks of widths h at most `10^−12`. Use `a_i=.15175+.0435(i−1)` throughout band i. The lengths, normalized to sum to `1−η`, are the second column of `ROWS` in [the exact checker](../../scripts/z132_river.py); the first column gives `q_i`. Set

    C=∑ l_i a_i,    E=η+∑ l_i D(a_i),    β=.13850.

The checker verifies `Cℓ>.384`. The extension from `a_i≥.5` to these positive constants is the one in WIDE §10.1: on the prime set `[L²⁰,exp(L^{1−η})]` use `⌊a_i h w⌋` primes in each block. The split-prime harmonic sums with weight 2 have log contribution `h w a_i(1−log a_i)+o(w)` per block after division by the factorial, since all counts grow and the largest atom is `O(L^−20)`. DENSE §4's arc argument uses only the total number `Cw+O(1)` of primes, with `Z≤L^{Cℓ−.003}`. The choices of launch prime t and giant q there are unchanged. Thus for arrivals b, with W the maximum number of these profiled squarefree divisors of `F(b)=b²+4p` in a dyad,

    X^−1 ∑_{arrivals b} W(b) ≥ L^{−E+o(1)}.                          (2)

Here as in DENSE `4H−1=Pq|F(b)`, `p+4H²≡0 mod t`, `(H,(t+1)/4)=1`. The two locks are those of DENSE §2 with the enlarged Z.

For clarity we record the profile rules also used below. Write `t_h` for the number of hits in F per block divided by `hw`, `I=∑ h D(t_h)` and

    Δ = max over prefixes of ∑ h (H_{a_i}(max(t_h,a_i))−1),          (3)

including the empty prefix. With weight positive, apart from negligible total weight, we have at most `100w` hits, profile mass `≤L^{−I+o(1)}` in the full interval and `W≤L^{Δ+10^−10+o(1)}`. This is [MESH](../z131/MESH.md) §§3–4 or [FLIP](../z131/FLIP.md) §3.1 with the following parameters. Use the fixed partition here and moment order `n=⌈10^14⌉`; the space count has bounded log as w tends to infinity. In each block the possible binary rows number `binom(hw t_h,⌊a_i h w⌋)`, with entropy as in (3) up to `o(w)` uniformly on the retained counts. In MESH's descending basis argument with dimensions `d_h`, a pivot in that block saves the sum of **preceding** widths, so the total saving is at least `∑ h d_h−n max h` in units of w. Thus MESH (7) holds with `max h` in place of h. The nonpivot mass and matrix-independent factor in that proof cost at most `exp(100w)` eventually; `max h+300/n<10^−10`. The CRT, second moment and unordered-list tail bounds use only `O(w)` primes at the same upper cutoff; `w L^{1−η}=o(L)`. In the profile upper bound use `∑ h D(t_h)` via Bonferroni as in MESH §3; fixed lower cutoff losses are `o(w)` in the log. All statements concern **unconditional counts on the integer interval**, not a model law at actual arrivals.

For `0<q<1` put

    c_q(a)=min_{y≥0} [ D(a)+D(y)−q D(a+y) ].

For every j the checker verifies

    q_j β + ∑_{i<j} l_i c_{q_j}(a_i) + l_j min(0,c_{q_j}(a_j)) > E+10^−7.    (4)

Indeed the expression minimized is strictly convex, with derivative `log y−q log(a+y)`; use bisection and a tangent as in the script. Its logarithms use the first 32 terms of the expansion in `(x−1)/(x+1)` after reduction to `[1,2]`, with outward rounding and a tail bound. All comparisons are rational. Replay: `uv run --offline --no-project python -B scripts/z132_river.py`.

On an arbitrary subset of mass `≤L^−β` the normalized weight from a profile is at most `L^{−max(β,I)+Δ+10^−10+o(1)}`. If a maximizing prefix ends in band j (use 1 also for the empty prefix), use `max(β,I)≥q_j β+(1−q_j)I` and `H_a(t)−1=D(t)−D(a)−D(t−a)`. This gives the saving (4) before `10^−10+o(1)`; rounding from the clipped t costs `o(1)` since the profile has positive weight. Summing `L^{o(1)}` profiles contradicts (2) if arrivals have that small a mass. This proves the claimed first drop.

## 3. Two transfer rules

All ingredients in the rest of the proof are relative to the analytic inputs in §0, including the underlying inputs in [SIDESTEP](../z131/SIDESTEP.md), [INTERSECT](../z131/INTERSECT.md), [REACH](../z131/REACH.md), [MESH](../z131/MESH.md), [COVER](../z131/COVER.md) and [z129 CHARGE](../z129/CHARGE.md) §3. We detail the parameters and changes; the `.07` error allowance of SIDESTEP's (SM) **would not suffice**. We use its §7 pair bound instead.

For the remaining steps use the growing mesh of THREE §1 and REACH: `η=w^−.02, N=⌈w^.1⌉, h=(1−η)/N`. Use the same medium set throughout, the primes in `[L^{10⁹},exp(L^{1−η})]` omitting the K bands of SIDESTEP §1 (`K=⌈w^.3⌉`) and prime divisors of `1+64p s²` for all `s≤L`. The omissions cost `O(w^.3)` reciprocal mass. Take input scale B and output scale B′ with `X≤B,B′≤X L`, using the corresponding open dyads. Write r for the input, `F(r)=r²+4p`. At r use the count profile t of F with `I=I(t)` as above. Write

    a=.56754 or 1,      R(a)=D(a)+aℓ,       .4≤σ≤.96,     S=L^σ.

### Forward

A successful label `n=4rs−1`, `S/2<s≤S`, has exactly `⌊a h w⌋` prime divisors in each medium block, all to exponent one. There is a squarefree `e|r` on the medium primes with `−pe` a unit square at every prime of n. The following counts are uniform, for profiles with at most `100w` F-hits and `I≤3`:

* **Fixed:** take `e=1`. Except for `≤B L^{−I−σ+R(a)+o(1)}+O(B L^−7)` inputs in this profile there are `≥L^{σ−R(a)−o(1)}` distinct successful s, when `σ−R(a)` is bounded below by a positive constant. Without the profile use `I=0` and no F restriction.
* **Free:** at `a=1`, allow the actual prime factors of r. Except for `≤B L^{−I−σ+ℓ−.5+o(1)}+O(B L^−7)` inputs in this profile there is at least one successful s.

Here is the derivation. Use SIDESTEP §§1–3,7, Single convention. In the Fixed case use just the empty correction and omit the r-count test. In the Free case further sort by `v w` medium-prime divisors of r and take all products of the first `min(vw,⌊.9w⌋)` primes. Include `0≤v≤100`, not only `v≥.2`; the empty set of primes still gives one product. The tail costs `O(B L^−100)` by the unordered-list bound. On a given cell Φ let J be the number of products and `A=J L^{−R(a)}`. Thus `A≤1`. Keep `Z=X^{1/w²}` independent of B. Require no primes through S, exactly the indicated medium lists and one prime in each band, all split for `−pe` to exponent one, and no other factors through Z. The required upper-subinterval hit `>exp(L/exp(2w^.98))` is automatic in the last medium block for large w since `h=o(w^−.02)`. Use SIDESTEP's `A_s,E_s,I_s` with these tests: the giant-prime term has weight `(log k)1_{k prime}(1−χ(n))/c_Z`, where k is n divided by its medium and band part. A positive term implies splitting at k by reciprocity `(e/n)=1` and `χ(n)=−1`.

The one-list model mean at fixed e is `L^{−R(a)+o(1)}`; the two-product same-label upper bound for different e has exponent `−D(a)−2aℓ+o(1)`. Indeed the no-hit factor above S through Z has log `−w+o(w)`; in each block the allowed masses are `(1/2+o(1))hw` and `(1/4+o(1))hw` by the GRH estimates in SIDESTEP §2. The errors from `O(K+log w)` deletions per block and rounding and factorials sum to `o(w)` in the logs. The corresponding band factors are bounded above and below by constants. This proves the replacement of SIDESTEP (2); cell probability π is `≤L^{−I+o(1)}` or `≤L^{−I−D(v)+o(1)}` respectively. Its (3) now holds with A in place of its a:

    𝔼 1_Φ [∑_s(A_s−I_s A(r))]²,    ∑_s 𝔼 1_Φ E_s²    ≤ π S A L^{o(1)} + O(L^−20),

where `A(r)=A L^{o(1)}` sums the actual one-list means. Indeed for the diagonal the extra term on the Free side is `J² L^{−2ℓ+o(1)}≤A L^{o(1)}`. Off the diagonal the relative no-hit error is `O(1/S)`; the same disjointness and register exclusions hold since `s,u≤L` for the two multipliers. Subset inversion at `⌈w^{3/2}⌉` and the absolute errors of SIDESTEP §2 apply unchanged (`Z^{O(w^{3/2})}=X^{o(1)}`, length `B≥X`).

For distinct s,u the **signed** bound `|𝔼 1_Φ E_s E_u|≪L^−100` uses SIDESTEP §7. Explicitly, in its factorization `mk=u n_s`, `m=uP` with P the medium and band list product, `mk+u−s=a′h′=s n_u` with a′ the band product. Thus `x≍Bsu∈[p^.049,p^.051]` and the m-dyads lie in the stated short window since

    exp(L/exp(2w^.98))≤m≤L exp(O(w L/exp(w^.98))).

The ordinary marks on `mk` are the at most three classes for `r=0` or `F(r)=0`, excluding `0,−(u−s)` by the omissions above. Shared marks record the medium support of `n_u`. The prescribed block counts, split tests and product indices therefore have exactly the allowed separation into `α_m(C), ξ_{a′}(C,W), γ(h′)` of that section; in particular γ need not read the register. Use β there, on unit classes mod `4su≤L^10`, either prime-minus-rough or the p-twisted prime. The raw comparison INTERSECT (9) and the unmasked SIDESTEP (4) give (FR) by the corollary to (9), hence the pair bound by the Cauchy and Perron calculation of SIDESTEP §7. The external losses there still fit `L^30` (`s,u≤L`, `J²≤L²`, `x/B≪L²`); no extra family of cells occurs inside the estimate.

The small-sieve count `∑ I_s≫S/log S` fails on mass `O(L^−30)` by SIDESTEP §3 (`exp(O(S))=X^{o(1)}`). Chebyshev at a small multiple of `S A(r)/log S` now costs `π L^{o(1)}/(S A)+O(L^−8)` without the `.07` loss. At a success in the Fixed case each nonzero weight is `O(w²)`, giving the multiplicity asserted. On the Free side use `D(v)+min(v,.9)ℓ≥.5` and sum the `O(w)` v-values. This proves the forward estimates.

For any fixed `0<γ<aℓ`, outside `O(B L^−30)` further inputs, all these successful labels supply a root y of `y²≡−4pe mod n` in any open interval of length `n L^−γ` on the circle, also after transforming by the inverse of any `M≤L` coprime to n. This is COVER §§1–2: take a fixed orientation count parameter between `γ/ℓ` and a, available by the block counts. All CRT costs at B are bounded by the same list sums as in REACH §3 (`p^{o(1)}` classes, `B≥X`); no conditioning on success is used. It suffices that `B′>Mn L^−γ` to obtain y in the output dyad, in any prescribed residue mod M. Put `F₀=rs`, `G=e, u=(F₀/e)y`, `k=(p+4Gu²)/n`. Then `4F₀≡1 mod n` gives integrality, `k≡3 mod 4`, `x=F₀ V`, `nV=p+(F₀/e)y²`, so `(V,y)=1`. These give credit `F₀`, debt y. With `Gu²≤p^(.2+o(1))`, `x/k≤p^(.05+o(1))`, `p^(.95−o(1))≤k<p`, both left sides of CHARGE §3 (2) are `≤p^(.7+o(1))`. We get the unrestricted lock.

### Inverse (Fixed only)

Select at most one y per `(r,s)` from a Fixed transfer. For any set E in the output dyad the number of selected pairs arriving in E is bounded by

    O(B′ L^−7) + L^{o(1)} ∑_t L^{Δ_a(t)} |E_t|,       |E_t|≤ B′ L^{−I(t)+o(1)},      (5)

where the sum uses at most `100w` medium hits, `E_t` is the part in that output F-profile, and `Δ_a` is (3) with constant a. Only profiles with enough hits per block need enter. For `a=.56754` we have `2Δ_a≤I+o(1)`; for `a=1` use `Δ_1≤I+o(1), 2Δ_1≤I+1+o(1)`.

Indeed `n|F(y)`. Use REACH §2 (5) with `g=1`, retaining the exact block counts of the squarefree medium part of n. Its first discard for n with many multipliers costs `O(B′ L^−7)` or less: `n≤8XL²`, at most L multipliers per n, and we select only one y per pair. Its nonmedium-factor truncation applies at B′ (use `F(y)≤(B′)²²`); for each chosen nonmedium part only `O(w)` dyads are needed. In the medium part restore the binomial row bound of MESH §4 at `⌊a h w⌋` instead of `2^{hw t_h}`. The growing pivot proof is unchanged, with (3) in place of the unrestricted entropy and error `o(1)` in the exponent. The same second moments and high-hit deletion apply, since only fewer subsets are counted. The number of profiles is `L^{o(1)}`. Finally `c_{1/2}(.56754)>.000007` by the checker, giving `H_a(t)−1≤D(t)/2` in this case; for `a=1` use `H_a(t)≤tℓ` and REACH's bounds. Clipping again costs `o(1)`.

## 4. Paying twice after the rise

From §2 use `≥X L^−.13850` actual b. Apply Fixed with `a=.56754`, no input profile, `σ=aℓ+.24996`, `γ=aℓ−.00001`, output scale Y. The unweighted exception exponent `.24996−D(a)>.138979` suffices. Since `Y/n≫L^{−aℓ+.00004}`, we obtain one c for each of at least

    X L^{−.13850+.24996−D(a)−o(1)} ≥ Y L^−.24954

pairs, using `D(a)<.110981`. Select one pair of earlier levels per b first. Apply (5), keeping actual outputs. Some profile t at c carries at least `Y L^{−.24956−Δ}` distinct such c, with `Δ=Δ_a(t), I=I(t)`. Thus

    μ=.24958+Δ−I ≥ 0,     μ≤.24958,     I≤.49913,     2Δ≤I+o(1).     (6)

For the upper bound on μ one can use `Δ≤I` exactly: if a prefix is nonempty, `c_{1/2}(a)>.000007` absorbs the uniform `o(1)` clipping error **per unit width** as `hw→∞`; the empty prefix needs none. Only the displayed concentration guarantee is used below. No independence of the selected c is assumed.

From these c apply Fixed again at `a=1`, input profile t, `σ=ℓ+μ+.00005`, `γ=ℓ−.00001`, output scale `B′=Y L^(μ+.00010)`. The exception exponent is now `I+μ+.00005=.24963+Δ` on this cell, strictly sufficient. The output interval fits with a factor tending to infinity, so one may avoid `d=H` on the chosen history. Keeping one d per pair gives at least

    Y L^{−.24956−Δ+μ+.00005−o(1)} ≥ B′ L^{−.24962−Δ}

pairs. Here `Δ≤.24957` by (6). Inverting at d with (5), discard `I′=I(t′)>3` since `I′−Δ_1(t′)≥(I′−1)/2+o(1)`. The Free test on every remaining d-cell uses

    σ=ℓ−μ−.00058,      γ=ℓ−.00001,      output scale Y L^−.00030.

Even charging all repeated d, the exception costs at most `B′ L^{−.49942+μ+o(1)}` pairs by `Δ_1≤I′+o(1)` and `Δ_1≤2+o(1)` there. This is negligible:

    .49942−μ−(.24962+Δ) = .00022+I−2Δ ≥ .00022−o(1).

Spacing exceptions are also negligible by (5). The label n has no prime divisor through `L^σ`, so every allowed M is a unit. The final output scale divided by `Mn L^−γ` is `≫L^.00007` even at the largest M. Thus the same successful multiplier works for every requested class, proving (1). ∎

**Independent use of the last block.** The argument starting at (6) only needs `≥Y L^{−.24956−Δ}` members of one profile of c, with `≤100w` hits and enough primes in each block for (3) at `.56754`. Equivalently for the application, a set of c permitting no such two-step contraction (ignoring the earlier history) has size below this bound on every such profile. No near-uniformity of arrival inside that profile is requested.

**Limit.** The factor two in `2Δ≤I` is used because a repeat at c both costs a pair and raises the required overshoot to d unless the cell itself is rare. The last correction e, by contrast, varies with d; (5) gives no corresponding bound at z. Even if that projection were manageable, restarting from an arbitrary z would need a new supply theorem. Neither moving to the smaller z nor prescribing its small-modulus class lowers b.
