# COLLIDE — a private prime at the second exit

## §0

Result: At fixed sufficiently large hard p, (1) holds off `o(X L^−β)` b and HARMONIC's `≥X L^{κ−.0003}` distinct (minimum debt, correction) pairs can require `q>√X L^100` prime in each second exit label and `g>exp(L^.515)`. On these labels, uniform marginals through `X L^200` on Ẑ do not imply a Haar-marginal analogue of HARMONIC §4 (6). Uniform sampling of integers in V fails those premises at every modulus above the number of such integers, including each label.

Label: §§1–2 PROVED relative to [COSINE](COSINE.md) §§1–3 and §5's κ and dyad supply `590036b7c`, [HARMONIC](HARMONIC.md) §§1–3,6 and §4's gcd rule `282c544aa` (neither conditional third drop is used), [WIDE](WIDE.md) §§1–3,7 `eab23f878` (not its §8 all-split theorem), [CORREL](CORREL.md) §§3–5 `5b03c1cca` and their inputs. These include [COVER](COVER.md) §§2–3 `34d59edc1`, [DUAL](DUAL.md) §§1–3 `dc66d2426` and [CHARGE](../z129/CHARGE.md) §3 `a0563abc2` via COSINE §3, Hughes arXiv:2612.15815v1 **as adapted in WIDE**, Dirichlet GRH (external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; both unrefereed), Mertens and CRT. WIDE §7's shortening in Hughes Lemma 35 to `x^{1/(2w²)}` is essential here (`.65` against `.5`); see WIDE §0 for Opus audits A–C of §§1–3 and F–I of §§7–9 (H at parameter level for §7). §3 PROVED relative to §2's representative properties, Mertens and the bipartite matching polytope theorem. Pins govern unmerged inputs and reviews.

Scope: Three selected direct levels, two strict whole-debt drops at unrestricted minima, not minimization across levels. No bound on different-g collisions for integer terminal debts, third drop or ES conclusion. No effective onset; the scales are astronomical. Even B lying above M needs `.0325 L^{10⁻⁷}>w²`, and the first gap range requires `.15 L^{5·10⁻⁸}>w²` (on the large-w branch, `w>10⁸`).

Review: Cross-lab Opus, all ACCEPT-WITH-FIXES. [A](../../data/z131/xreview/REVIEW_COLLIDE_OPUS.md) `9f2649543` and [B](../../data/z131/xreview/REVIEW_COLLIDE_OPUSB.md) `bce54daaa` checked §§0–2 at `3bea408ac`, sign moments, CRT budgets, gap and supply, at the interfaces to COSINE `daab2c924`, HARMONIC `e42962d7c`, WIDE `643c46606`, CORREL `48288297a`. Both caught the mesh cap fixed below and replayed the margin and tail exponents; A also checked onsets, B bilinear and sign identities and Hughes Lemma 35's length dependence. Neither rederived the WIDE determinant estimates or full input proofs. [C](../../data/z131/xreview/REVIEW_COLLIDE_OPUSC.md) `e819ebe01` checked §3 and the §0 edits at `2daf8c8ce` against HARMONIC's definitions, replaying the coupling by toy LP, taking §§1–2 as given. No asymptotic-scale or actual collision replay. Post-review edits not separately audited.

Triage: NULL (partial descent); §3 METHOD-CX / BARRIER-SCOPED (Ẑ comparison only; merge into HARMONIC's collision line). For marginal-law precedents see [BREADTH_Z45](../../BREADTH_Z45.md) §15, [BEYOND_34](../z80/BEYOND_34.md) §16 and [BEYOND34_MOMENTS](../z83/BEYOND34_MOMENTS.md) V/D.

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No negative unit bit or split prime 3 mod 4 at launch. On units `λ_p=χ₋₄` would be constant in each class mod `4su`, losing the cancellation in (2).|
|F2 numerator eight|4 is a square and `4bs−1` supplies the product parity; no even-factor condition or claim at 131,241.|
|F3 composites|Prime p used for the sign projections and locks; no prediction at 4545.|
|F4 restricted|Not even an integral solution, let alone ★, López or II₁ at 409,2521,3361.|

All sampling, also near squares, fixes p. Large counts are of unpaid minima. The final tied divisor is not inferred.

## 1. A prime above the square-root threshold

Take `p` prime in `{1,121,169,289,361,529} mod 840`, `L=log p`, `w=log L`, `X=p^.05`, `Y=X L^−.0002`, `V=(Y,2Y)`. Use COSINE §§2–3's selected profile, `τ=1−10^−7`, `M=[L²⁰,exp(L^τ)]` on primes, `.42<ρ<.77`, `σ=ρ log 2−.002`, `D=D_τ(ρ)=τ−ρ+ρ log(ρ/τ)`, `β≤.278`, `κ=σ−D−β>.005`. Put `S=(L^σ/2,L^σ]` on integers, `J=|S|`, `X<b<2X`, `n_s=4bs−1`, `χ=(·/p)`.

**Sign lemma.** Outside `o(X L^−β)` b there are at least `2J L^{−D−.00005}` s in S with

    χ(n_s)=−1,   ω_M(n_s)=⌊ρw⌋,   q|n_s for some prime q>Q:=√X L^100.        (1)

The same conclusion holds for +1. The q is necessarily unique and has exponent one. Merely marking such a q on each side of an unsigned second moment would exceed the CRT budget. Instead mark with log weight, using **opposite expansions** for the two moments.

### 1.1. Marks and signed moment

Use WIDE §1's `K=⌊√w⌋` bands, all in M eventually. Let T(n) indicate the exact M count in (1) with exactly one prime of each band present, to exponent one. Put

    B=(X^(.65/w²),X^(.8/w²)] on primes,    R=X^(.5−3/w²),
    H(n)=T(n) ω_B(n),      W(n)=H(n) ∑_{r|n prime, r>R} log r / log X.

Under uniform independent CRT digits (including higher digits), `a=E T=L^{−D+o(1)}`: the no-hit product contributes `L^{−τ+o(1)}`, each band costs a bounded factor, and the remaining `⌊ρw⌋−K` prime choices use mass `τw+o(w)` with the usual factorial denominator. As in CORREL §5 the collision error is negligible since all primes exceed `L¹⁹`. Thus `h=E H∼a log(.8/.65)` and `E H²≪a`. On the actual interval `H,W≪w²` by size.

For distinct `s,u∈S`, WIDE §7 gives

    ∑_b χ(n_s)W(n_s) χ(n_u)W(n_u) ≪ X L^−20.                              (2)

Indeed extract `k>R` prime from the s side, `mk=u n_s`, `mk+(u−s)=s n_u=A f` where A is the product of the K band primes on the u side. The first H test is on `m/u` alone since k exceeds all tested primes; in particular `m≥X^(.65/w²)` on its support. Split k by class mod `4su` as in CORREL §3. Its twist `χ(k)` is `λ_p(k)=(−p/k)` times the fixed character mod 4, constant in that class. The log weight is removed by partial summation on the prime interval, with bounded total variation. On the other side the band factor is `ξ(A)=χ(A)`, and `f/s` carries all remaining tests and the large-prime sum: require no band prime there and subtract K from the required M-count. Each factorization on this side is then unique. Restrict both cofactor coefficients to the possible ranges `1≤m/u,f/s≤8XL` (require `u|m,s|f`); they then cost `O(w⁴)` together by size. On dyads with `x≍Xsu`, the m,k lengths both exceed `x^{1/(2w²)}`. In WIDE §7 use lengths `M_bil,N_bil`, modulus `d_bil=4su≤U⁴` and Perron exponent `−1/log x+i v`, `|v|≤x⁴`, distinct from our profile notation. WIDE §3's Perron cut, dyad and progression costs fit §7's `U^−100` saving. The diagonal is `O(X a w⁴)` per s by the T count below.

### 1.2. Unsigned moment and a CRT rule

Here and below the following statistics transfer from the independent model with error `O(L^−10)` in first and second moments for uniform b, including mixed moments at two distinct shifts:

* Boolean tests on divisibility at primes in M, including the indicated band exponent tests;
* multiplied by the B count and by one prime sum with coefficients bounded by 1 supported above M through R, or by just one prime sum through `√X exp(−L^d)` above M **without B** when `d>τ`;
* without B one may instead test only through `exp(L^t)`, `0<t<d≤1`, **`t≤τ`**, and sum over primes above that test range through `√X exp(−L^d)`. Here t,d are fixed mesh exponents, unrelated to COSINE's column cutoff `.599`. No band test is needed in this case.

For the transfer use CORREL §4's subset inversion through size `<⌈w^{3/2}⌉` on the tested M-primes of both shifts. The error majorant there has expectation smaller than every inverse log power (`O(w)` total reciprocal mass). This remains so after expanding the other sums, of at most polynomial-in-w model moments by Mertens and independence outside the tested primes. Band squares can be ignored at negligible cost by their reciprocal square sum and the interval count; alternatively include the exact exponent tests by using the squared moduli at those primes. For clarity, after dropping band squares the actual interval error with any indicated sums is also negligible: both prime counts outside M in the first two cases are at most `O(L)` by size, and the band floor exceeds every fixed L-power. The CRT rounding error for the expanded polynomial and majorant is bounded by

    X^−1 exp(O(w^{3/2} L^t)) · (X^(.8/w²) R)²

in the B case (`t=τ`), with the squared factor replaced by `X exp(−2L^d)` otherwise. Both are negligible. For distinct s,u all primes used exceed `4su`; classes at the same prime are disjoint. Thus one may use independent copies at cost `O(L^−10)`: the two hit laws differ in total variation by `O(∑_{r≥L²⁰} r^−2)=O(L^−20)` (in fact `≪L^−20/w`), and the outside counts have polynomial-in-w moments of every fixed order. Use Hölder, for instance with fourth moments of their products. No independence at a large pair modulus is assumed.

Except for `O(X L^−10)` b simultaneously over S, the part of `n_s` supported on primes `≤exp(L^τ)` is `≤X^.01`, and no prime above that range divides `n_s` twice. For the former use HARMONIC §3's nonnegative divisor expansion with exponent `L^−τ` over the initial interval through `8XL`, saving `exp(−.01 L^−τ log X)` by Markov. For the latter sum reciprocal squares there. Consequently

    W(n_s) ≥ H(n_s) ( .99 − ∑_{exp(L^τ)<r≤R, r|n_s prime} log r / log X ).

The subtracted prime sum has model mean `.5+o(1)` by Mertens and second moment `O(1)`. It overlaps B; its B portion has mean `O(1/w²)` and changes the product mean with H by `O(a/w²)` (expand the shared-prime diagonal and use independence from T). Thus the right side has model mean `(.49+o(1))h` and second moment `O(a)` by independence from T and bounded prime-sum moments. The CRT rule and Chebyshev give `∑_s W(n_s)≥.4Jh` off `o(X L^−β)` b since `J a=L^{κ+β+o(1)}`. By (2) and the diagonal, `|∑_s χ(n_s)W(n_s)|≤.1Jh` with the same exception allowance. Each sign therefore has weight `≥.15Jh`.

### 1.3. Bridging the thin gap without losing the profile

We can discard the contribution of primes in `(R,Q]` at cost `o(Jh)` off another `o(X L^−β)` b. Here it matters that the exceptional fraction is smaller than the arrival density, not just o(1).

Set `d₀=(1+τ)/2`. On `(R,√X exp(−L^{d₀})]` drop the B count **only for testing the number of hits**. The reciprocal mass of this range is `O(1/w²)`, so the sum of `T(n_s)` times its prime count has model mean `O(a/w²)` per shift. To handle the actual B multiplicity, instead of paying the pointwise `O(w²)`, discard s with `ω_B(n_s)>w`. Their total H is `o(Jh)` off the allowed exceptions: use `H 1_{ω_B>w}≤T ω_B²/w`, whose first and second moments transfer by the same CRT proof (at most four B primes overall, no R sum), then Chebyshev at `Jh/√w`. For the first range the CRT rule, variance `O(Ja+J² L^−10)` and Chebyshev at `Ja/w^{3/2}` give residual weight `≤w·O(Ja/w^{3/2})=o(Jh)`.

For the remaining ranges between `√X exp(−L^{d₀})` and `√X exp(−L^.01)`, take a **fixed finite** mesh `.01≤d<e≤d₀`, with `e−d≤10⁻⁸`. For primes between `√X exp(−L^e)` and `√X exp(−L^d)`, use the test `ω_{[L²⁰,exp(L^t)]}(n_s)≤⌊ρw⌋`, with `t=τ` for `d>τ`, `t=d−10⁻⁸` otherwise. Thus `t<d` for CRT and `t≤τ` so T implies the test. Its probability is at most `L^{−I_t+o(1)}`, `I_t=D_t(ρ)=t−ρ+ρ log(ρ/t)` if `t>ρ`, zero exponent otherwise, by the list estimate of §1.1. The new prime range has mass `O(L^{e−1})`.

The margin `1−e+I_t−D` is at least `1−d₀=5·10⁻⁸` when `d>τ`. For `d≤τ`, `1−d+I_d−D` is decreasing, equal to `1−τ+ρ log(τ/d)` on `[ρ,τ]`, hence at least `1−τ`. Moving d to e and `I_d` to `I_t` costs at most `2·10⁻⁸` since I is 1-Lipschitz. Thus the product of the test with the new prime count has per-shift first and second moments `O(a L^−δ)` for some fixed `δ>0`. By the last CRT rule the mixed moments differ from independent products by `O(L^−10)`, so the sum over s has variance `O(Ja L^−δ+J² L^−10)`. Centred Chebyshev at `Ja/w⁴` costs `o(L^−β)` in proportion, and the mean is `o(Ja/w⁴)`; even `O(w²)` per B count is harmless.

Finally primes between `√X exp(−L^.01)` and Q hit at most `O(X J L^−.99)` pairs by summing the single progression count and Mertens (rounding negligible), which fits since `σ<.534`, `β≤.278`. This proves the gap deletion. As `W≪w²`, (1) follows. ∎

## 2. Application to the actual supply

At each selected direct level `0<k<p`, `k≡3 mod 4`, `x=(p+k)/4`, minimize the debt `u/d_lift` with `G|x`, `u>0`, `k|T_lift+4Gu²`, `T_lift=1` or p, `d_lift=(u,x/G)`; the exhibited credit is `G d_lift`. At the COSINE §3 profile and its multiplier dyad, (1) replaces the sign step there. The square, rank and COVER deletions are unchanged as they need only the M-count. Thus at least `X L^{κ−.0002}` pairs `(b,s)` admit a correction g and one may use any compatible correction from the allowed columns. HARMONIC §6 discards at most `O(X L^{κ−.003})` of these pairs to ensure `g>exp(L^.515)` by using all smaller integers for Γ. Select one compatible g per remaining pair, so `g|b`, `g≤G_*:=exp(w L^.599)`, and `n_s | c²+4pg` for a selected `c∈V` by COVER.

We do **not** impose HARMONIC §3's prohibition of `P₀` primes outside M: that would exclude the B mark. Its `L^.0004` correction count for selecting `g≥H₀` is unnecessary since the §6 deletion already forces `g>exp(L^.515)>H₀`. In the final thinning `ω(n_s)≤2w` suffices. To violate it requires at least `j=⌊w⌋` primes outside M. Their reciprocal mass through `8XL` is `m₀=10⁻⁷w+O(log w)` by Mertens. Count products of the `j−1` smallest such factors; their product `D′≤(8XL)^{1−1/j}` divides `n_s`. In this initial interval there are `⌊8XL/D′⌋≤8XL/D′` multiples, with no additive rounding cost. Even charging L possible s per integer gives at most `8XL² m₀^{j−1}/(j−1)!=O(X L^−2)` pairs. Thus HARMONIC §3 (4)–(5) and the multiplicity proof apply unchanged (its rough part is not our threshold Q). Keep one representative per `(c,g)`. This gives at least `X L^{κ−.0003}` **distinct (c,g)** with (1), each coming from three direct Type II lifts attaining the unrestricted minima with respective (credit, minimum debt)

    (1,H₁) → (H₁,b) → (bs,c),     H₁>4b,    Y<c<2Y.

For each n write `n=Pq` using (1), so `P≤8√X L^−99`. This is a genuine prime extraction; P need not be smooth. At a common c, labels with different g have disjoint large prime supports by HARMONIC §4. In particular their q's are distinct. No independence at a common integer c is proved.

## 3. A marginal-law comparison on Ẑ, not on the integer interval

Use the representatives of §2, retaining the chosen root `c_i∈V` for each label `n_i=P_i q_i` and its `g_i`; the subscript i indexes the representatives. A formal terminal point `C∈Ẑ` is a consistent residue system, one coordinate per prime with all higher digits. The uniform integer law on `V∩ℤ` **fails** the uniform marginals below at every modulus above `N_V=|V∩ℤ|`, including every `n_i`. Test the **specific** event

    C ≡ c_i mod n_i.                                                    (3)

Write `R_C` for the number of different g with some hit, counting at most once per correction. There is a law of C with the following properties:

* C is exactly uniform modulo every modulus through `X L^200`. In fact any joint tests using at most one prime above Q, with no bound on the other prime powers, have the independent CRT law. This includes every individual test (3).
* `E[R_C(R_C−1)] ≥ exp(.5 L^.51)`. Distinct g automatically give distinct q and the gcd and disjointness rules of HARMONIC §4 in **every** Ẑ-law, by subtraction at common factors. They are not extra constraints.

This formalizes HARMONIC §4's caution about disjointness: no purely local inference from these marginals gives even a fixed-log-power analogue of HARMONIC §4 (6) normalized by `N_V`. It is **not** an obstruction to an integer proof of (6). On V, (3) means `c=c_i` since `n_i>N_V`, so it has probability `1/N_V` rather than `1/n_i`, a ratio `≍L^{σ+.0002}`. The formal model can join hits with different `c_i`; over integers one must use their actual coincidence in the short interval.

**Proof.** First discard representatives with ordinary divisor count `τ₀(n_i)>L^10`. This costs `O(X L^−7)` by `∑_{n≤8XL} τ₀(n)≪XL²` and at most L s per n. Sample all coordinates through Q independently with the uniform laws. Call i active if `C≡c_i mod P_i`, and for each g let `D_g` count all integers `d≤Q` with `d|C²+4pg` (a local test).

Given that i is active, `E D_{g_i} ≪ τ₀(P_i) L^8`. Indeed for any d the conditional probability is at most

    8 · 2^{ω(d/(d,P_i))} / (d/(d,P_i)).

At odd primes outside pg use simple unit roots, at primes dividing pg use squarefreeness of pg and `(P_i,pg)=1`; at 2 use the bound eight on the number of roots (as in COSINE §4). Summing over `j=(d,P_i)|P_i` and over `d/j` gives the assertion by Mertens. Thus each active label is retained with conditional probability `1−O(L^−10)` if we ignore all g with `D_g>L^30`.

For fixed small coordinates make a bipartite graph on q and g, with one edge for each distinct `(q,g)` with at least one retained active representative. Pick one such i per edge **before** drawing the q coordinates. Give the edge mass `1/q` and require that its event be `C≡c_i mod q`. Distinct edges at q prescribe distinct residues, since `q|c_i²+4pg_i`, `g_i≤G_*<q<p` and `q∤4p`. The load at q is at most `G_*/Q`. At g there are at most `L^30` possible P since `P_i≤Q` and `P_i|C²+4pg_i`. For each such P,

    P q ≡ −1 mod g,     2X L^σ − 1 ≤ P q ≤ 8X L^σ.

The reciprocal sum of q in this class and size range is `O(1/g+1/Q)` by counting all integers in the progression. Thus every vertex load is below `δ=exp(−L^.51)` by §2. For each P at one edge, activity fixes `c_i` modulo P and there are at most two roots modulo q. Since `Pq>N_V`, each combined residue fixes at most one `c_i∈V`, hence one representative by distinctness of `(c_i,g_i)`. There are thus at most `2L^30≤L^31` active representatives per edge. The expected total mass F of all edges is therefore

    E F ≥ (1−o(1)) L^−31 ∑_i 1/(P_i q_i) ≥ L^−34.

Flip one independent Bernoulli event E of probability δ. On E draw a matching with edge probabilities `1/(δ q)` by the bipartite matching polytope theorem (the scaled loads are at most one); off E use the empty matching. At matched q set the prescribed residue. At every unmatched q draw uniformly outside the residues of all its incident edges. Conditional on the small coordinates, each individual q coordinate is exactly uniform since every incident event has probability `1/q`. Use fresh independent higher digits and all unused coordinates independently uniform. This proves the claimed marginal law, since two primes above Q have product exceeding `X L^200`.

The matching size Z is supported on E with `E Z=E F≥L^−34≫δ`, and the matched representatives meet (3), so `R_C≥Z`. By Cauchy–Schwarz `E[Z(Z−1)]≥(E Z)²/δ−E Z≥exp(.5 L^.51)` since `x²/δ−x` increases for `x≥δ/2`. ∎
