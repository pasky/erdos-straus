# REACH — the cost of landing on a prescribed exceptional set after two drops

## §0

Result: An inverse profile transfer, (5), bounds repeated landings at c from a bank of `L^{o(1)}` corrections **without prescribing the incoming label profile**. With MESH and MANY, two drops land on at least `X L^−1.80` distinct c. Three strict whole-debt decreases follow at each sufficiently large hard prime conditionally on one more profile-conditional splitting estimate (B).

Label: (5) PROVED relative to [MESH](MESH.md) §§3–4 `dd56f954c`, the packing in [COSINE](COSINE.md) §4 (7) at `7af65bd99` and their applicable inputs (Dirichlet GRH for the profile counts, Mertens, Stirling, CRT, Bonferroni, Chebyshev's prime upper bound, Hensel lifting, Cauchy–Schwarz, Markov and elementary moments). No Hughes input to (5).

The two-drop count is PROVED relative also to (A) from [MANY](MANY.md) §§1–6 `889501821`, [INTERSECT](INTERSECT.md) §1 `92b2e8b0c` (local correction to §3; §1 (1) unchanged from MANY's `23d29bcd8`), MESH §§1–5 and their inputs. **This already requires** the sibling adaptations of Hughes [arXiv:2612.15815v1](https://arxiv.org/abs/2612.15815) §§4–9 proof internals (unrefereed, not audited here; [WIDE](WIDE.md) `eab23f878`, [CORREL](CORREL.md) `5b03c1cca`), Dirichlet GRH (external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed), PNT, the lower fundamental lemma, bounded differences, Erdős–Turán, Cauchy–Davenport and reciprocity. The third drop is **CONDITIONAL on (B)** below, using also [COUNT](COUNT.md) §2 for (7), [COVER](COVER.md) §§1–3 and [CHARGE](../z129/CHARGE.md) §3 at `7af65bd99` with their inputs. No effective onset: even `1−η>.995` needs `w^.02>200`.

Provenance: MESH, MANY, INTERSECT and SIDESTEP were unreviewed at their cited input pins. Sibling links resolve on integration; before then use `git show PIN:notes/z131/NAME.md` (branches `side-agent/z131-mesh`, `-many`, `-intersect`, `-sidestep`, `-wide`).

Separate result (§4): PROVED, elementary. For a centered masked operator a one-coordinate row and column bound suffices at register degree `≤B`, with B allowed to grow as `L^{o(1)}` in the application of (8). This gives no arithmetic row estimate or determinant comparison by itself.

Scope: At fixed p; a minimum is over both types and all lifts and credits **at a chosen direct level**, never over levels. Exhibited minimizers pay the preceding minimum debt, not all previous credits or their product. Noncompact method; no descent from an arbitrary state, no debt one, no ES conclusion.

Review: Cross-lab Opus, all ACCEPT-WITH-FIXES. [A](../../data/z131/xreview/REVIEW_REACH_OPUS.md) `1e28786b0` and [B](../../data/z131/xreview/REVIEW_REACH_OPUSB.md) `f224a945e` checked §§0–3 at `454061169`, including the inverse moment, multiplicity tails, margins, MESH/MANY handoff, COVER conditions and lift arithmetic; 1,145 and 5,260 toy lifts respectively, B also 60,000 signs. [C](../../data/z131/xreview/REVIEW_REACH_OPUSC.md) `e2c513292` checked §4 at `8db1013c0` line by line and replayed 160 small Schur instances; earlier sections only numerically. No independent audit here of upstream determinant estimates, MANY's analytic steps, GRH, asymptotic ranges, (B) or an arithmetic application of (8). Pin updates and fixes below not separately re-reviewed.

Triage: NULL (conditional partial transfer).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No split auxiliary t of class 3 mod 4 at launch for a unit square. At a paid label `4F−1`, every letter of F has positive Jacobi sign, requiring the negative bit at p.|
|F2 numerator eight|The coefficient 4 is square; the displayed labels use 4, with no even-factor condition or claim at 131,241.|
|F3 composites|Primality in the character projections and gcds. No prediction at 4545.|
|F4 restricted|Not even an integral triple, much less ★, López or II₁ at 409,2521,3361.|

All sampling, even at near squares, is auxiliary with p fixed. Inverting the second transfer here only requires an **upper** bound for divisors, not a way to force an individual tied divisor for the last payment.

## 1. Handoff and conclusion

Take p prime in `{1,121,169,289,361,529} mod 840`, and set

    L=log p,   w=log L,   X=p^.05,   V=(X/4,X/2),   ℓ=log 2,
    d=⌊.002 w/log w⌋,     D a product of d distinct primes in (w²,2w²].

Thus `D=L^{.004+o(1)}` and `2^d=L^{o(1)}`. The same D must serve in (A) and (B), but these conditions need only hold for **one** choice of D at each p. Use MESH §1 at `B=D, b≡0 mod D, g₀=1` with the prime set 𝓜* of MANY §1 (`C=10⁹` there), profiled weight W, arrivals A and normalized W-mass ν. Thus `X<b<2X` and `ν(E)=(D/X)∑_{b∈E} W(b)` on these multiples. Denote MESH's per-block quota by `j₀` here, reserving j for the final multiplier. All estimates are asymptotic.

**(A) Second transfer.** Outside a set of `ν`-mass `≤exp(−κd)` for some fixed `κ>0`, there are integers

    1≤s≤L,   g|D,   c∈V,    n=4bs−1,    n|c²+4pg.                   (1)

It is enough to have this statement at arrivals. By MESH (2)–(4) a sufficient form is that in each retained F-profile t of `F=b²+4p`, the normalized **unweighted** exception count is `≤exp(−w I(t)−κd)`, with I defined just below. MANY §§1,5,6 at the above parameters supplies precisely (A): the profile comparison there uses its (1) at `I≤10`, charging the remaining cells by MESH's second moment, and gives total failure weight `≤2^{−2d/3+o(d)}+O(L^{−2+o(1)})`. Its `s≤2^{w−d/3}` is below L. No forced sign is inferred from the definition of A.

**Terminal profiles.** For each `g|D` fix, separately if desired, a set `M_g` of primes in `[L^C, exp(L^{1−η})]`, `η=w^−.02`, obtained by deleting primes of reciprocal sum `≤w^.4`, with any fixed `C≥20`. In particular `C=10⁹` and the INTERSECT band and overlap omissions fit: `O(w^.3)` bands of bounded reciprocal mass and at most `O(L²)` factors of `1+64pg j²`, `1≤j≤L`. Split `[0,1−η]` into `N=⌈w^.1⌉` equal blocks of width `h=(1−η)/N` in `(log log r)/w`. Endpoints and exclusions are fixed before c varies. Write

    F_g(c)=c²+4pg,    t_i=ω_i(F_g(c))/(hw),    I(t)=∑ h 𝒟(t_i),
    v=ω_{M_g}(c)/w,    𝒟(z)=1−z+z log z,    𝒟(0)=1.

Here ω counts distinct prime factors and i denotes the ith block of `M_g`. For the terminal condition one can also use any **fixed number** `N≥10000` of equal blocks on `[0,1−η]` (`h=(1−η)/N`); below we use the growing partition unless stated otherwise.

**(B) Final compatible labels.** For each `g|D`, in each profile `(t,v)` with `I≤1.80`, `∑hw t_i≤100w`, `.2≤v≤100`, except for at most

    X L^{−I(t)−.405}                                                  (2)

integers `c∈V` of this profile, there is some `1≤j≤L^.68` such that `N′=4cj−1` has at least `⌊.995 w⌋` primes in `M_g` to exponent one and, for **some** squarefree product e of `M_g`-primes of c, `−pe` is a unit square at every prime divisor of `N′`. No prescribed particular e and no signs outside this one multiplier are required. The role of g in this assumption is to control the profile of **the other polynomial** `F_g(c)`, not to assert `g|c`.

A sufficient exception estimate for (B), allowing a fixed `.07` loss in the exponent, is

    X L^{−I(t)−𝒟(v)−min(.9,v)ℓ + (ℓ−.68) + .07 + o(1)} + O(X L^−3). (3)

Indeed `𝒟(v)+vℓ≥1/2` by minimization at `v=1/2`, and `.9ℓ>.62`. [SIDESTEP](SIDESTEP.md) `4a6e06976` (1) gives this **conditionally on its (H)**, with `O(X L^−7)` instead. Even the displayed remainder fits (2) since `I≤1.80`. (3) is **not** a consequence here of a single-bit sign estimate. For `v` well below 1 there are many more rows of prime tests than available columns; requiring all primes split for some e is material.

**Theorem.** Using (A), each sufficiently large such p admits the first three levels below (two arrows); assuming additionally (B), all four levels (three arrows). At each level a Type II lift attains the unrestricted direct minimum, with (exhibited credit, minimum debt)

    (1,H) → (H,b) → (bs,c) → (cj,z),
    H>4b,     X<b<2X,     X/4<c<X/2,     X L^−.005<z<2X L^−.005.    (4)

In particular the debt decreases strictly at every arrow. This holds for at least `X L^{−(2ℓ−1)−.004−o(1)}` distinct b, and at least `X L^−1.80` distinct c, not a product of the counts. The first two coefficients are 1, the last two are g and e as in (A),(B).

As usual the data at `0<k<p`, `k≡3 mod 4`, `x=(p+k)/4` are positive integers `G|x, u, k|T+4Gu²` with `T=1` or p; `d′=gcd(u,x/G)` gives credit `Gd′` and debt `u/d′`. The minimum includes **all** such lifts at k. Even in (4) the smallest debt is `p^{.05+o(1)}`.

## 2. Inverting the second landing at c

Here the choice of a particular tuple (1) per b can be entirely adversarial. In fact count all tuples satisfying (1) with `X<b<2X`, even without the launch or `D|b` requirement. For a set E of integers in V, let `T_g(E)` count these tuples with fixed `g|D` and `c∈E`. Put

    Δ= max_{0≤k≤N} ∑_{i≤k} h(t_i ℓ−1).

The following inverse estimate is uniform for all `g|D`:

    T_g(E) ≤ O(X L^−10) + L^{o(1)} ∑_{t: ∑hw t_i≤100w} L^{Δ(t)} |E_t|,
    |V_t| ≤ X L^{−I(t)+o(1)},      Δ≤I,      2Δ≤I+1.                 (5)

Here `E_t` denotes the indicated profile, with v free. For the fixed fine partition the extra factor `L^{o(1)}` in the first line can instead be `L^{.0001+o(1)}`. In particular any `E=E_g` with `|E_t|≤X L^{−I(t)−.405+o(1)}` for `I≤1.80` costs `O(X L^−.399)` tuples, even after summing over g. For `I>1.80` the last inequality in (5) alone gives `I−Δ>.40`. These estimates lose **no fixed exponent for the number of multipliers s**.

**Proof.** The profile bound is MESH §3, applied on V by the identical CRT calculation (a residue class modulo m has count `|V|/m+O(1)`); the logarithm of the number of profiles with at most `100w` hits is `O(N log w)=o(w)`. The count where there are more hits is `≪X L^−100` by the same unordered-list bound. On a profile with at most `100w` hits, let `R_max` be the maximum in one dyad `(y,2y]` of the number of **all** squarefree divisors of `F_g(c)` supported on `M_g`. No fixed order in any block is imposed. Then, apart from `O(X L^−100)` c,

    R_max ≤ L^{Δ+o(1)}.                                                   (6)

To check the use of MESH §4: take moment order `q=⌈w^.1⌉`, hit counts `m_i=hw t_i`. Use the same projected column spaces. Replace the row bound `binom(m_i,j₀)` there by `2^{m_i}`, so `e_i=h t_i ℓ`, `∑ e_i≤100ℓ`, with no restriction `m_i≥j`. The nonpivot prime estimates, space count `≤(1+2^q)^{qN}`, and log-interval cost `O((1+q!)L^{−(i−1)h})` for each pivot are unchanged; the comparison of q log-products requires only membership in one dyad. The normalized q-th moment on that profile is `≤exp(100w+qw(Δ+h))`. Markov at exponent `Δ+h+300/q` and summation over the profiles proves (6) (add h to the exponent for the fixed partition). Finally `tℓ−1≤𝒟(t)` for all `t≥0` by minimizing at 2; `2(tℓ−1)≤𝒟(t)+1` by minimizing at 4. Sum on any prefix to obtain the two inequalities of (5).

For clarity, none of the next three multiplicity discards uses a heuristic about typical values on the arriving subset.

* For fixed n a multiplier `s≤L` divides `n+1` and determines b. Except on `O(X L^−30)` integers `n≤8XL`, there are at most `L^{o(1)}` such s. In fact with `a=⌊w/√(log w)⌋`, the proportion having at least a distinct primes through L in `n+1` is `≪(O(log w))^a/a!` by Mertens and counting multiples in the full initial interval. Otherwise the exponents of s occupy at most a positions with sum `≤w/ℓ`, so there are at most `binom(a+⌊w/ℓ⌋,a)=exp(o(w))` choices. To charge the exceptional n in the tuple count, any n has at most `2^{ω(n)}` roots for c: it is odd, and `n|F_g(c)` with `g|D` for an actual tuple in (1) with `D|b` gives `(n,pg)=1`; even without `D|b`, a prime of g has only the zero root modulo itself and none modulo its square. The interval V is shorter than n. Cauchy with `∑_{n≤8XL}4^{ω(n)}≪X L^4` (dominate by the ordered four-divisor function), and even L choices of s, gives `O(X L^−11)` discarded tuples.
* Discard tuples where some prime r of `M_g` occurs twice or more in n. This costs `O(X L^−11)` if `C≥40`: the count of such n through `8XL` is `≪ X L^{1−C}` by summing `1/r²`, then use the preceding Cauchy bound. For `20≤C<40` the same bound follows by using the elementary multiplicative estimate `∑_{r²|n,n≤8XL}2^{ω(n)}≤2∑_{m≤8XL/r²}τ(m)≪ XL²/r²` and summing over r, with the factor L for s. In either case all retained n have squarefree `M_g`-part.
* Let Y be the part of `F_g(c)` on primes outside `M_g`. For **each fixed integer** `a≥1`, `∑_{c∈V} τ(Y)^a ≤ X L^{o(1)}`. Indeed `F_g(c)≤X²²`. Remove all primes above `X^{1/4}`, of bounded total multiplicity, then pack the remaining primes of Y with repetitions into at most 100 blocks of product `≤X^{1/2}` as in COSINE (7). Submultiplicativity gives `τ(Y)^a ≪_a ∑_{m|Y,m≤X^{1/2}} τ(m)^{100a}`. There are `≤8·2^{ω(m)}` possible root classes per m: Hensel at odd primes off pg, simple count at primes of pg by squarefreeness, and the 2-adic bound by first dividing by 4. Each class contributes `O(X/m)` c. The Euler product is bounded by `exp(O_a(1+∑_{r≤X^{1/2},r∉M_g}1/r))=L^{o(1)}` since the sum over primes is `O(w^.98+w^.4+log w)=o(w)` by Mertens. On using all primes in this proof one gets `∑_{c∈V}τ(F_g(c))²≪X L^{C_*}` with fixed absolute `C_*`, as in COSINE (7). To avoid any uncontrolled full-divisor loss on the large-hit tail, truncate `τ(Y)` at `L^ε` for arbitrary fixed `ε>0`; its exceptional mass saves an arbitrarily high fixed log power by the bound just proved, hence costs `O(X L^−11)` tuples by Cauchy with `L τ(F_g(c))`. For the large-hit tail itself use the same second-moment proof restricted to the squarefree `M_g`-divisors: an elementary high-moment bound is given in the next paragraph.

In fact if a retained n has more than `100w` primes of `M_g`, discard n directly as in the first bullet using the unordered-list bound `≪ X L (2w)^{⌊100w⌋}/⌊100w⌋!`, with Cauchy. Remaining n use at most `100w` primes. Over **all** c the second moment of the number of squarefree `M_g`-divisors of `F_g(c)` with at most `100w` primes is at most `X L^{6+o(1)}`: expand two subsets and use `∏_{r∈M_g}(1+6/r)` with summably small CRT errors (`≤200w` primes; MESH §3). Thus after the `τ(Y)` truncation, Cauchy bounds the cost of the large-hit and (6) exceptions by `O(X L^−11)` for `ε<1`. Finally, for each fixed divisor of Y, the allowed `M_g`-parts of n lie in `O(w)` dyads since `4X−1<n≤8XL`. This gives the first line of (5) using (6), the first bullet, `O(w)=L^{o(1)}` and the arbitrariness of ε. For instance, take successive fixed `ε=1/k`, `k≥2`, and for each k choose a fixed moment `a>k(C_*+100)`. Start its range only when `a≤log w` and the fixed-a moment bound is at most `XL`; increase the starting points to infinity. This diagonal choice preserves the required saving without a uniform estimate in a. ∎

## 3. Paying for the endpoint

We apply (5) after choosing one tuple per b. The profiles excluded in (B) cost negligibly. For `v>100`, discard c by the unordered-list bound `O(X L^−100)` for c itself and the same truncated second moment in the proof of (5). For `0≤v<.2`, at fixed t we have

    |{c∈V_t : ω_{M_g}(c)=vw}| ≤ X L^{−I(t)−𝒟(v)+o(1)}.                (7)

Indeed at each `r∈M_g` the class `c≡0` is disjoint from the two or zero roots of `F_g`; repeat MESH §3 with one extra list of mass `(1−η)w+o(w)` and use Stirling as in COUNT §2. Explicitly the no-other-hit bound now has exponent `−2(1−η)w+o(w)` by upper Bonferroni through an even order above `10⁴w`; at most `O(w)` primes occur per term. The new list contributes `((1−η)w+o(w))^{vw}/(vw)!`, giving (7) uniformly, also at zero. Since `𝒟(.2)>.47`, summing over the `O(w)` values of v fits (2). The same proof gives (7) throughout `v≤100`.

If (B) holds we still need **short** roots. Except on `O(X L^−30)` c, at every admitted `j,e` the roots of `z²≡−4pe mod N′` meet every interval of length `N′ L^−.686` in `[0,N′]`. This is COVER §§1–2: `.995ℓ>.686`, and `C≥20`. To check the transfer at the new parameters, restrict to `v≤100`, list e and `⌊.995w⌋` exact primes of `N′` in `M_g`. The cost of the lists in CRT is at most the reciprocal of their product plus summable rounding errors, and the total reciprocals are `≤∏_{r∈M_g}(1+2/r)≤L^{2+o(1)}`. Conditional on the listed congruences, the nonzero residues `N′/r mod r` are independent uniform for the exact primes. Thus the CRT orientation switches give the independent punctured grids of COVER (2) there. Full-circle coverage from §1 there is uniform in any translation by the other orientations. The lists, terms and moduli are all `p^{o(1)}`; no conditioning on signs away from those primes is used. Use failure probability `O(L^−40)` before summing lists and j. This exception is negligible by (5) at `I≤1.80`. Now

    N′ L^−.686 ≤ 2X L^−.006 < X L^−.005,

so the interval for z in (4) is attained. By (5), (B) and the tail bounds, at most `O(X L^−.399)` tuples are lost.

At launch use MESH (4) with (A). The number of distinct b still available is at least

    (X/D) L^{−𝒟(2)−o(1)} = X L^{−.390294…−o(1)},

which dominates the loss above. Retention is per `(c,g)`: a tuple with `I>1.80` is discarded even if the same c survives with another g. At `I≤1.80`, `Δ≤1.40`, so each retained c costs at most `L^{1.40+o(1)}` selected tuples after summing over g (add `.0001` to the exponent for the fixed fine partition). Hence `≥X L^−1.80` distinct c remain.

This distinct-c argument applies also without (B): simply omit all final tests, discarding `I>1.80` by (5) and the same multiplicity exceptions.

For the last two levels write `(F,a,y)=(bs,g,c)` or `(cj,e,z)`, respectively, and take

    R=4F−1,     G=a,     u=(F/a)y,     k=(p+4Gu²)/R.

In both rows `a|F` is squarefree; `R|y²+4pa` gives integrality by `4F≡1 mod R`. Then `k≡3 mod 4`, `0<k<p`, `x=F V′` with `R V′=p+(F/a)y²`, and `(V′,y)=1` since `y<p`. Thus the displayed credit and debt are exactly F and y. With `Gu²≤p^{.2+o(1)}`, `x/k≤p^{.05+o(1)}`, `k≥p^{.95−o(1)}`, `y≤p^{.05+o(1)}`, both left sides of [CHARGE](../z129/CHARGE.md) §3 (2) are `≤p^{.7+o(1)}`. This proves unrestricted minimality. MESH gives the first two locks. This completes the conditional implication. ∎

**Limits.** With this proof the relevant exponent in a profile-conditional deletion of landing points is `2ℓ−1+log D/w`, asymptotically `.390294…`. One can replace `.405` in (2) by any fixed larger exponent than that threshold on using the growing mesh (and the same `I≤1.80` cutoff). No such saving is supplied by (5) itself. The test only asks for one compatible label at c; even success would not put a divisor in the final tied residue class.

## 4. A single-coordinate Schur test for centered masks

This standalone inequality concerns a possible proof of the analytic input in [SIDESTEP](SIDESTEP.md) `4a6e06976` (H), not the deduction of (5). In particular it avoids summing over **sets** of active primes in the local norm bound. It does not dispose of degree truncation or estimate uncentered means.

Let `K(y,x)` be a finite matrix and let positive Schur weights `a_x,b_y` give row and column bounds H for its absolute values:

    ∑_x |K(y,x)| a_x/b_y ≤ H,        ∑_y |K(y,x)| b_y/a_x ≤ H.

Parallel edges are allowed by summing individually. Let Ω be a finite product of independent probability spaces indexed by r. For each edge set a local observation at each r depending only on `ω_r`, blank outside a hit of probability `≤p_r`. Require for every r and **each fixed value of** `ω_r` the same two Schur bounds with right hand side δ on the edges with a hit there. Write `p_*=max p_r`, `P=∑ p_r`. On each edge take any complex function `U_{yx}` of all its observations with `|U_{yx}|≤1`; it need not factor. The operator with blocks multiplication by

    K(y,x) (U_{yx}−𝔼 U_{yx})

between the corresponding direct sums of `L²(Ω)`, compressed on both sides to product degree at most B, has norm at most

    8 √((δ+H p_*) B · H(P+B)).                                      (8)

Degree is the number of nonconstant factors in the orthogonal tensor decomposition, using constants and their orthogonal complements. Thus a deterministic old-line graph with `H=L^{o(1)}, B=L^{o(1)}, P=O(w), δ+p_*≤L^{-A}` gives saving `L^{-A/2+o(1)}`. The bound assumes the **actual** fixed-coordinate estimates, not their means over arithmetic graphs. In particular a hit determined by a vertex may have `δ` as large as H (e.g. a zero mark in INTERSECT (3)); a mark at `−ν` can instead force simultaneous hits and break the separate mean comparison. The model's input and output freedom does not license arithmetic coefficients depending on the observations.

**Proof.** Expose the coordinates in any order. On each edge telescope the centered coefficient into Doob differences `D_r=𝔼(U | ω_{≤r})−𝔼(U | ω_{<r})`. Let `P_r` average over r only, `Q_r=1−P_r`. Then `P_r D_r=0` and

    |D_r| ≤ 2 W_r,     W_r=1_{hit at r}+p_r,

because for the first conditional expectation the dependence on the newly revealed coordinate is constant off the hit. In pairing against input f and output g, write `f_x overline(g_y)` as the sum of `Q_r f_x · overline(g_y)`, `P_r f_x · overline(Q_r g_y)` and `P_r f_x · overline(P_r g_y)`. The last term integrates to zero against `D_r`.

For the first pairing, apply Cauchy over edges, coordinates and ω with weight `|K| W_r` and reciprocal Schur ratios. On the input side the resulting squared sum is

    ∑_{r,x,y} |K(y,x)| (b_y/a_x) 𝔼[W_r |Q_r f_x|²]
      ≤ (δ+H p_*) ∑_{r,x} ‖Q_r f_x‖² ≤ (δ+H p_*) B ‖f‖².

On the output side, for each edge `𝔼[1_hit |g_y|²]≤2p_r ‖P_r g_y‖²+2‖Q_r g_y‖²`, since `P_r g_y` is independent of the hit at r. Thus the corresponding squared sum with ratio `a_x/b_y` and `g_y` is at most `H(3P+2B)‖g‖²`. The second pairing uses the active estimate on the output instead; on the input side with `P_r f_x` the squared sum is at most `2H P ‖f‖²`. Taking square roots, adding and including the factor 2 proves (8). ∎
