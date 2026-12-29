# RIVER — two consecutive net contractions

## §0

Result: At each sufficiently large hard prime the four whole-debt transfers `H → b → c → d → z` between unrestricted direct minima contract **over each pair** (`H/c>4 L^.13`, `c/z>L^.0003/2`, `L=log p`); §5 gives `H>d>c>z>b`, `H/c>4 L^.235`, `c/z>L^.007/2` with b in any prescribed class modulo `B₀≤L^.0001`; §6 limits only the fixed-coefficient numerical iteration rule.

Label: §§1–4 **CONDITIONAL** on [z131 SIDESTEP](../z131/SIDESTEP.md) (4), [INTERSECT](../z131/INTERSECT.md) (9), their applicable inputs and the adaptations here. These include Dirichlet GRH (external Lean verification reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed) and Hughes [arXiv:2612.15815v1](https://arxiv.org/abs/2612.15815v1) proof internals as adapted there, not the paper's stated theorem. We use the unmasked argument of INTERSECT §2 via SIDESTEP §5, **not** masked INTERSECT (1) or REACH (A). New here, not audited in those sources: §3 Fixed/Free with block quotas including `a<1`, variable scales and σ, F-only cells through `I=3`, Free down to `v=0`, the pair estimate without the `.07` loss, and (5) with binomial rows on the growing mesh. All z131 references are at `471e59584`.

* §2 alone PROVED relative to DENSE §4, WIDE §10.1's argument below `.5`, MESH §§3–4, FLIP §3.1, [CHARGE](../z129/CHARGE.md) §3 and their applicable inputs incl. GRH, no Hughes. The extension to `.15175`, unequal widths with band-dependent counts, fixed moment order `10^14` and `max h` pivot loss are argued here, not inherited results.
* §5 CONDITIONAL also on [HUB](HUB.md) §§1–4 and their inputs, integrated at `74171cbb2`; §6 PROVED (elementary, only the stated numerical rules).

Scope: **Only b is a new record low after H.** Both `b→c` and `c→d` are rises, and `b<z<c<d`; d can exceed H in §4. The two-step test at c tolerates arbitrary concentration within one F-profile cell at the rate in (6). Not four strict drops (compare the three in [THREE](../z131/THREE.md)), not contraction from arbitrary c or re-entry at z. Not a minimum over levels, cumulative credit, compactness, payment to one or ES. No effective onset: `L^.0003/2>1` alone requires `L>2^{10000/3}`, and `w^.02>3` at `w=log L` would need `w>3^50`.

Review: Independent cross-lab Opus, all ACCEPT-WITH-FIXES. All five audited and replayed the rational checker at their pins.

* At `bdde0f460`, [A](../../data/z132/xreview/REVIEW_RIVER_OPUS.md) `e04d1936b`, [B](../../data/z132/xreview/REVIEW_RIVER_OPUSB.md) `2f290203e` and [C](../../data/z132/xreview/REVIEW_RIVER_OPUSC.md) `6502cd606` checked the §2 conversion including unequal-width pivots, §3 cost and parameter interfaces, §4 exponents, locks and linkage. A and B checked register placement; C took it as an input. Independent numerical checks included A's 40-digit and B's 50-digit prefix calculations, B's profile tests and C's float replay. A and C replayed 457 and 1,005 lift identities respectively, not asymptotic minimality.
* At `c895ce792`, [D](../../data/z132/xreview/REVIEW_RIVER_OPUSD.md) `715819a81` and [E](../../data/z132/xreview/REVIEW_RIVER_OPUSE.md) `1cb0cc4f4` checked (4), the §§4–5 ledgers including the HUB interface at `bdb26ccb5`, and §6 recurrences and scope. D replayed the prefix margins and §6 grid; E checked HUB's §1/§4 numerical margins, swept the §5 profiles and tested the §6 game numerically. Both took §3 transfer estimates as inputs.
* No full reproof of the upstream analytic stack, §3 moment and inverse adaptations, or HUB's proof in these reviews. No effective-onset or priority audit, and the post-review changes here were not separately re-audited.

Triage: §§1–5 NULL for STATUS (conditional pointwise partial transfer); §6 BARRIER-SCOPED (fixed-coefficient profile ledger only).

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
    8X L^.38 < H < 17X L^.38,          X<b<2X,       Y<c<2Y,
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

including the empty prefix. With weight positive, apart from negligible total weight, we have at most `100w` hits, profile mass `≤L^{−I+o(1)}` in the full interval and `W≤L^{Δ+10^−10+o(1)}`. This is [MESH](../z131/MESH.md) §§3–4 or [FLIP](../z131/FLIP.md) §3.1 with the following parameters. Use the fixed partition here and moment order `n₀=10^14`; the space count has bounded log as w tends to infinity. In each block the possible binary rows number `binom(hw t_h,⌊a_i h w⌋)`, with entropy as in (3) up to `o(w)` uniformly on the retained counts. In MESH's descending basis argument with dimensions `d_h`, a pivot in that block saves the sum of **preceding** widths, so the total saving is at least `∑ h d_h−n₀ max h` in units of w. Thus MESH (7) holds with `max h` in place of h. The nonpivot mass and matrix-independent factor in that proof cost at most `exp(100w)` eventually; `max h+300/n₀<10^−10`. The CRT, second moment and unordered-list tail bounds use only `O(w)` primes at the same upper cutoff; `w L^{1−η}=o(L)`. In the profile upper bound use `∑ h D(t_h)` via Bonferroni as in MESH §3; fixed lower cutoff losses are `o(w)` in the log. All statements concern **unconditional counts on the integer interval**, not a model law at actual arrivals.

For `0<q<1` put

    c_q(a)=min_{y≥0} [ D(a)+D(y)−q D(a+y) ].

For every j the checker verifies

    q_j β + ∑_{i<j} l_i c_{q_j}(a_i) + l_j min(0,c_{q_j}(a_j)) > E+10^−7.    (4)

Indeed the expression minimized is strictly convex, with derivative `log y−q log(a+y)`; use bisection and a tangent as in the script. Its logarithms use the first 32 terms of the expansion in `(x−1)/(x+1)` after reduction to `[1,2]`, with outward rounding and a tail bound. All comparisons are rational. The smallest gap above E is about `1.1234·10^−7` at `j=20` (independent numerical replays A–B). Replay: `uv run --offline --no-project python -B scripts/z132_river.py`.

On an arbitrary subset of mass `≤L^−β` the normalized weight from a profile is at most `L^{−max(β,I)+Δ+10^−10+o(1)}`. If a maximizing prefix ends in band j (use 1 also for the empty prefix), use `max(β,I)≥q_j β+(1−q_j)I` and `H_a(t)−1=D(t)−D(a)−D(t−a)`. For a clipped block `t<a_i` the contribution per unit width is `1+(1−q_j)D(t)≥c_{q_j}(a_i)` by testing `y=0` and using that D decreases up to 1. This gives the saving (4) before `10^−10+o(1)`. Summing `L^{o(1)}` profiles contradicts (2) if arrivals have that small a mass. This proves the claimed first drop.

## 3. Two transfer rules

All ingredients in the rest of the proof are relative to the analytic inputs in §0, including the underlying inputs in [SIDESTEP](../z131/SIDESTEP.md), [INTERSECT](../z131/INTERSECT.md), [REACH](../z131/REACH.md), [MESH](../z131/MESH.md), [COVER](../z131/COVER.md) and [z129 CHARGE](../z129/CHARGE.md) §3. We detail the parameters and changes; the `.07` error allowance of SIDESTEP's (SM) **would not suffice**. We use its §7 pair bound instead.

For the remaining steps use the growing mesh of THREE §1 and REACH: `η=w^−.02, N=⌈w^.1⌉, h=(1−η)/N`. Use the same medium set throughout, the primes in `[L^{10⁹},exp(L^{1−η})]` omitting the K bands of SIDESTEP §1 (`K=⌈w^.3⌉`) and prime divisors of `1+64p s²` for all `s≤L`. The omissions cost `O(w^.3)` reciprocal mass. Take input scale B and output scale B′ with `X≤B,B′≤X L`, using the corresponding open dyads. Write r for the input, `F(r)=r²+4p`. At r use the count profile t of F with `I=I(t)` as above. Write

    a=.56754, .58 or 1,      R(a)=D(a)+aℓ,       .4≤σ≤.96,     S=L^σ.

All forward and inverse estimates below, including their `o(1)` terms, are uniform in `σ∈[.4,.96]`, `B,B′∈[X,XL]` and the indicated profiles, for fixed γ and a fixed positive lower bound on `σ−R(a)` where required. Thus μ may be selected from a profile before applying them. Indeed `log S≍w`, `exp(O(S))=X^{o(1)}` uniformly; the lists and Stirling errors depend only on w and the fixed quotas. The determinant windows below use only `B≤XL`, `s,u≤L` and the same uniform bounds on the short factor. CRT rounding uses `B,B′≥X`, with the inverse discards counting through `8XL²`. This is not a simultaneous good-set assertion over all choices of scale.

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

The ordinary marks on `mk` are the at most three classes for `r=0` or `F(r)=0`, excluding `0,−(u−s)` by the omissions above. Shared marks record the medium support of `n_u`. The prescribed block counts, split tests and product indices therefore have exactly the allowed separation into `α_m(C), ξ_{a′}(C,W), γ(h′)` of that section; in particular γ need not read the register. Use β there, on unit classes mod `4su≤L^10`, either prime-minus-rough or the p-twisted prime. The raw comparison INTERSECT (9) gives (FR) by its corollary. Together with the unmasked SIDESTEP (4) this gives the pair bound by the Cauchy and Perron calculation of SIDESTEP §7. The external losses there still fit `L^30` (`s,u≤L`, `J²≤L²`, `x/B≪L²`); no extra family of cells occurs inside the estimate.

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

    μ=.24958+Δ−I ≥ .00002−o(1),    μ≤.24958,    I≤.49913,    2Δ≤I.  (6)

Indeed (5) gives `I−Δ≤.24956+o(1)`. For a nonempty prefix `c_{1/2}(a)>.000007` absorbs the uniform `o(1)` clipping error **per unit width** as `hw→∞`; the empty prefix needs none. Thus `2Δ≤I` and `I≤.49912+o(1)`. Only the displayed concentration guarantee is used below. No independence of the selected c is assumed.

From these c apply Fixed again at `a=1`, input profile t, `σ=ℓ+μ+.00005`, `γ=ℓ−.00001`, output scale `B′=Y L^(μ+.00010)`. The exception exponent is now `I+μ+.00005=.24963+Δ` on this cell, strictly sufficient. The output interval fits with a factor tending to infinity, so one may avoid `d=H` on the chosen history. Keeping one d per pair gives at least

    Y L^{−.24956−Δ+μ+.00005−o(1)} ≥ B′ L^{−.24962−Δ}

pairs. Here `Δ≤.24957` by (6). Inverting at d with (5), discard `I′=I(t′)>3` since `I′−Δ_1(t′)≥(I′−1)/2+o(1)`. The Free test on every remaining d-cell uses

    σ=ℓ−μ−.00058,      γ=ℓ−.00001,      output scale Y L^−.00030.

Even charging all repeated d, the exception costs at most `B′ L^{−.49942+μ+o(1)}` pairs by `Δ_1≤I′+o(1)` and `Δ_1≤2+o(1)` there. This is negligible:

    .49942−μ−(.24962+Δ) = .00022+I−2Δ ≥ .00022−o(1).

In particular the bound `Δ_1≤2+o(1)` absorbs both the additive `O(B′ L^−7)` errors and the COVER spacing exceptions of size `O(B′ L^−30)` in (5). The label n has no prime divisor through `L^σ`, so every allowed M is a unit. The final output scale divided by `Mn L^−γ` is `≫L^.00007` even at the largest M. Thus the same successful multiplier works for every requested class, proving (1). ∎

**Independent use of the last block.** The argument starting at (6) only needs `≥Y L^{−.24956−Δ}` members of one profile of c, with `≤100w` hits and enough primes in each block for (3) at `.56754`. Equivalently for the application, a set of c permitting no such two-step contraction (ignoring the earlier history) has size below this bound on every such profile. No near-uniformity of arrival inside that profile is requested.

**Limit.** The factor two in `2Δ≤I` is used because a repeat at c both costs a pair and raises the required overshoot to d unless the cell itself is rare. The last correction e, by contrast, varies with d; (5) gives no corresponding bound at z. Even if that projection were manageable, restarting from an arbitrary z would need a new supply theorem. Neither moving to the smaller z nor prescribing its small-modulus class lowers b.

## 5. All later minima below H, using HUB

Use [HUB](HUB.md) §§1–4 with `Z=L^.47` and **any** input class `v mod B₀`, `B₀≤L^.0001`. The RIVER reviews used `bdb26ccb5`, where these sections were unchanged from `907df058f` (HUB reviews [A](../../data/z132/xreview/REVIEW_HUB_OPUS.md) `9522ec61b` and [B](../../data/z132/xreview/REVIEW_HUB_OPUSB.md) `135921fe8`). The integrated text at `74171cbb2` includes their fixes and specifies uniformity in `(B₀,Z,v)`. Then `B₀ Z≤L^.472` and there are at least `X L^−.1301` distinct b in this class with `8X L^.47<H<17X L^.47`. We again obtain the five credit and debt pairs in (1), now with

    X<b<2X,   b≡v mod B₀,   Y′=X L^.235,    Y′<c<2Y′,   0≤μ≤.2345,
    Y′ L^(μ+.00020)<d<2Y′ L^(μ+.00020),    Y′ L^−.007<z<2Y′ L^−.007.

Here the **second** lift (arriving at b) uses HUB's prime coefficient `g|H`, rather than 1. No relation between g and the last correction is assumed. Downstream we use the count of distinct b, not the residue constraint itself. Thus the b-class fixed at launch is retained while the last residue can independently be requested after fixing the preceding levels and multiplier, now through `M≤L^.0003`. In particular `d<2X L^.46970<H`. This version does not use §2 or require the separate signed test in HUB §6.

For the proof use §3 with `a=.58` in the first Fixed transfer. The checker gives

    D(a)<.10406,   c_{1/2}(a)>−.01118,   hence 2Δ−I≤.02236+o(1).

Use `σ=aℓ+.23495`, `γ=aℓ−.00001`, output scale Y′. The exceptional saving exceeds `.13088` eventually. The number of pairs divided by Y′ is at least `L^{−.1301−.10406−.00005−o(1)}`. By (5) some c-profile has at least `Y′ L^{−.2343−Δ}` actual c. Thus `μ=.2345+Δ−I≥0`, `I≤.49097` and `Δ≤.25667` eventually. The upper bound on μ follows from `Δ≤I`: use `H_a(t)−1=D(t)−D(a)−D(t−a)` with the fixed positive margin `D(a)` to absorb clipping.

Use the second Fixed transfer at `a=1`, `σ=ℓ+μ+.00010`, `γ=ℓ−.00001`. Its conditional exceptional saving `I+μ+.00010` exceeds `.2343+Δ`. The pair count divided by the new scale is at least `L^{−.2344−Δ−o(1)}`. Invert as in §4 and use Free at `σ=ℓ−μ−.0076`, `γ=ℓ−.00001`. Its saving after inversion is `≥.4924−μ−o(1)`; the margin over `.2344+Δ` is at least `.0235−.02236−o(1)`. The three output intervals exceed their respective spacing costs by factors `≫L^.00004, L^.00009, L^.00009`, the last even including M. This proves the extension. ∎

## 6. How far could one iterate just the fixed-coefficient bounds?

Here is a limit of the **numerical bookkeeping**, with all `o(1)` and positive slack dropped. Use arbitrary partitions with total width 1 and block parameters `0<a≤1`, even varying at each transfer in response to the previously selected profiles. Write `⟨·⟩` for the width average, `A=⟨D(a)⟩`, `I=⟨D(t)⟩` and Δ as in (3). Consider just these rules:

* A §2-style launch with coefficient 1 gives initial log gain `≤ℓ⟨a₀⟩` (base L) down to b. Its normalized weight costs `A₀`. For an arrived set of normalized weight cost W and fixed profile, record an ordinary cost `β=W+Δ`, and a deficit within that profile `μ=β−I`. Allow any profile with `μ≥0` and `t≥a`. Costs are exponents of reciprocal proportions.
* At a Fixed transfer i, a rise of exponent `δ_i≥μ_{i−1}+A_i` is needed in this rule: the choice count costs `R= A_i+ℓ⟨a_i⟩`, the input exception needs `σ−R≥μ_{i−1}`, and the spacing needs `δ_i≥σ−ℓ⟨a_i⟩`. Counting one output per multiplier at this threshold gives next normalized weight cost `W_i=β_{i−1}+A_i`. Use this same favorable cost even for a larger rise. Then set `β_i=W_i+Δ_i`, `μ_i=β_i−I_i`.
* After m Fixed transfers use one Free transfer, allowing relative size exponent `δ_F≥μ_m−.5` on the selected final profile (using the profile bound in §3). Negative exponents mean a drop.

A guarantee from these rules must work for **all** allowed profile replies. With `m=2` (four transfers including launch) one cannot so guarantee a new low below b; with `m≥3` one cannot even guarantee a net drop from H. **No obstruction is claimed for `m=0,1`** (respectively a Free second transfer, or one Fixed then Free after launch). Ending on Fixed alone cannot lower b since each `δ_i≥0`. Free is terminal in this model because (5) gives no inverse for its variable correction. We exclude intermediate Free or pooled-coefficient transfers, Free with `a<1`, different launches such as HUB, other preimage estimates and arithmetic restrictions on the profile replies.

The rules give the prover the advantage of knowing the selected profile. Under the replies below the entire guaranteed mass may lie in that cell. Ignoring the input profile as at b in §4 would then cost `β≥μ`, and charging all profiles as at d in §4 costs `W≥μ` since `Δ≤I`. Neither option propagates multiplicity: the next output count is per **distinct** input. Thus those options do not evade the numerical bounds.

Indeed take the reply `t=1+a` block by block. Since `Δ≥I−A` by taking the full prefix, at launch this gives `β₀≥f(u₀)`, and subsequently

    β_i≥β_{i−1}+f(u_i),      μ_i≥β_{i−1},
    u_i=⟨a_i⟩,        f(u)=max(D(u),D(1+u)).

These inequalities follow by convexity, including the empty prefix. These replies are admissible, even if an indicator for the number of medium factors of the input integer were added at its typical value. In the last Free bound the minimizing count `v=.5` in §3 is not ruled out merely by size when `μ_m≥D(.5)`, as here. The checks below use `D(u)+D(1+u)>.24` (minimum where `u(1+u)=1`), hence `f(u)>.12` and `D(u)+2f(u)>.36`.

For `m=2` modify only the launch reply if `A₀>.09`: use `t=1` everywhere, so `I₀=Δ₀=0` since `H_a(1)≤ℓ`. Then `μ₀+2β₀>.27`; otherwise `u₀>.60` and the original reply gives `2β₀≥2D(1.60)>.30`. In either case `μ₂≥β₁>.21>D(.5)`. The total exponent after b is at least

    μ₀+2β₀ + D(u₁)+f(u₁) −.5 > .01.

For `m≥3` use the original reply throughout. The sum of the first three rise bounds costs at least `D(u₁)+D(u₂)+β₀+β₁`; the last bound costs at least `β₂−.5`. After subtracting the launch gain the result is at least

    3f(u₀)−ℓu₀ + D(u₁)+2f(u₁) + D(u₂)+f(u₂) −.5 > .05.

In fact `3f(u)−ℓu>−.05` by `f>.12` up to `.58` and by monotonicity of `3D(1+u)−ℓu` thereafter. ∎

The replies are numerical adversaries, **not** constructed integer examples or a claim that the ledger is sharp for actual primes.
