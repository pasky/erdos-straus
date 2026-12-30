# BEND — two whole transfers with superlogarithmic ratios

## §0

Result: At every sufficiently large hard prime, two consecutive **whole-debt** drops by exhibited unrestricted minimizers both exceed `exp(10^(−25) (log₂ p / log₃ p)²)` at `X=p^.04`. The whole opening **price** is absorbed, and a prescribed divisor A through a smaller superlogarithmic scale can persist in all three exhibited credits and debts. The last debt can enter a further adaptive Jacobi-test chain.

Label: §§1–4 PROVED relative to [z131 PRIMITIVE](../z131/PRIMITIVE.md) §§1,3–6 **and correctness of the adaptations here**, not Dirichlet GRH alone. §2 changes PRIMITIVE §4's launch to the A,t,h classes and V-shifted dyad. §3 reruns PRIMITIVE §3's adaptation of [WIDE](../z131/WIDE.md) §§1–3, [CORREL](../z131/CORREL.md) §§2–4 and Hughes [arXiv:2612.15815v1](https://arxiv.org/abs/2612.15815v1) proof internals (unrefereed) at the **new** multiplier range `S=⌊exp(2Z)⌋`, `B≤U`, decoupled from `L=log p`. WIDE §1 allows lists in `[1,U]` in its own scale range; this is not a quotation of that theorem, and the PRIMITIVE reviews covered `S=L²`, not this change. Other inputs: Dirichlet GRH (external Lean verification reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed; deductions not formalized), the classical GRH prime-character estimate, fixed-AP PNT, Mertens, reciprocity, CRT, Hensel, Erdős–Turán, elementary moments and the [CHARGE](../z129/CHARGE.md) §3 lock. §5's **further** moves CONDITIONAL on the indicated tests, relative also to [HEIR](../z130/HEIR.md) §§2–3 at bank scale `L→Z, w→v`. Earlier waves at `64dabdfcc`. No effective onset, priority claim or independent audit of inherited estimates.

Scope: Per-level minimum over both types and all lifts and credits. Every minimizer at the second level credits a multiple of AH; at the third, coverage of b is asserted for the **displayed** minimizer, not every minimizer. Jointly chosen levels, not a way of forcing a drop at a given debt. These are **not fixed power ratios in p**, and the terminal debt is still `X^(1+o(1))`. The §4 distinct-c population bound is only for `X=p^.04`. Neither credit nesting at the last move, a third strict decrease nor ES is proved.

Review: Internal cross-lab Opus, both ACCEPT-WITH-FIXES at `ef7026559` (links resolve on integration).

* [A](../../data/z133/xreview/REVIEW_BEND_OPUS.md) `5d2824f86`: §§1–4 by hand, including the §3 parameter interface and deletions; §5 HEIR interface. Replayed the 266/266/138 independent rows, exhaustively checked 30 toy locked minima, and tested 108 toy chains (39 locked rows checked exhaustively, including one fully locked chain).
* [B](../../data/z133/xreview/REVIEW_BEND_OPUSB.md) `0684223cf`: §§1,2,4 by hand, §3 against PRIMITIVE and WIDE's range/cost, §5 at parameter level. Replayed numerical margins, the Fourier identity on 30 moduli and 40 linked toy chains (28 passing all three lock tests; no competitor enumeration).
* Neither re-proved the upstream inputs, audited Hughes/CORREL/WIDE proof internals, tested the asymptotic construction or checked priority. These fixes have not been independently re-reviewed.

Triage: NULL (partial descent). Proposed FRONTIER §7 comparison: at `X=p^.04` the two displayed whole-debt ratios both exceed every fixed power of log p (PROVED rel. §0 inputs), with `≥X exp(−O((log₂p)²))` distinct middle debts b and, separately at this X, that many distinct terminal debts c. Compare [DUAL](../z131/DUAL.md) §5's `4L^.58, L^.35/2` and [HUB](../z132/HUB.md) §5's denser population at `p^.05`. CHARGE §4 already has one larger drop `exp(cL/log L)`; the comparison is for **two consecutive** drops.

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No split launch prime `3 mod 4` for `−p` at an odd unit square. The negative bit in §3 is impossible there as well.|
|F2 numerator eight|The coefficient 4 is a square; `4bs−1`, `4AH−1` and the lock are literal. No even-factor assertion or conclusion for 8/131 or 8/241.|
|F3 composites|Primality in the twists, unit checks and gcds. No prediction at 4545.|
|F4 restricted|Not even an integral triple, much less ★, López or II₁ at 409,2521,3361.|

All sampling, also at near squares, fixes p. [HOP](HOP.md) §7 (sibling pin `2e0e6fdf4`; link resolves on integration) obtains power drops down to a polylogarithmic scale but carries only a divisor at each step. Here we exchange that inverse-product arc for two **short** positions at two labels, choose the coefficient of the second only after the actual first arrival, and carry the entire debt both times. The loss is the scale: the progression budget `exp(c w²)` in PRIMITIVE §3 can buy a logarithmic compression of order `w²/(log w)²`, not order `log X`. This does not resolve FRONTIER B2: the counts are of unpaid minima and do not supply a divisor completing the final denominator.

## 1. Statement and transfer before averaging

Let p be prime in `{1,121,169,289,361,529} mod 840`. All logs are natural, with subscripts denoting iteration. Put

    L=log p,      W=log L,    exp(exp(10²⁰ √W log W)) ≤ X ≤ p^.04,
    l=log X,      w=log l,    Z=10^(−24) (w/log w)²,
    T=exp Z,      U=exp(10^(−10) w²),      V=exp(Z log Z),    Y=X/T.

In particular `Z≥10¹⁵ W` eventually throughout this range; `U=X^o(1)` and `T^C=o(U)` for every fixed C. The lower endpoint is numerically vacuous: already `√W>10²⁰ log W` is needed for nonemptiness. The constants are for slack, not optimization.

At direct `0<k<p`, `k≡3 mod 4`, set `x=(p+k)/4`. Minimize the debt over

    T₀=1 (I) or p (II),     G|x,   u>0,   k | T₀+4Gu²,
    d=(u,x/G),   credit Gd,   debt u/d,   price Gu.

**Theorem.** For every integer `1≤A≤T^.01`, at all sufficiently large p uniformly over X and A, there are three Type II lifts attaining unrestricted minima, with (credit, minimum debt)

    (A,H) → (AH,b) → (bs,c),    4V b<H≤17V X,   X<b<2X,   Y<c<2Y.    (1)

Here `A|H`, `A|b`; one may require `A|c` as well. There are `≥X exp(−O(w²))` distinct b. For each such b fix the first two levels; there are at least `T^1.9` choices `1≤s≤T²`. At any one of these s, write `n=4bs−1`. **After seeing n** one may take any class for c modulo any `M≤T`, `(M,n)=1`, and any open subinterval of `(Y,2Y)` of length `Y/T`. The `A|c` option uses this last class freedom (or compatible prescriptions with combined modulus `≤T`). For `X=p^.04`, even with `A|c` and one subinterval fixed, there are `≥X exp(−O(w²))` distinct c, not necessarily at the same b. Thus the guaranteed second drop factor `>T/2` as well as the first `>4V` exceeds `exp(10^(−25) (W/log W)²)` in that case.

The first complementary label t can be given in advance subject to

    t=4Ah−1,   h odd,   (h,A)=1,    t≤2T^.10,    −p a unit square mod t.   (2)

A supplied t need not be prime; alternatively such a prime t always exists. At this label the incoming H is constructed, **not** preassigned. In particular with `A=1` one can use credit 1 as in [HUB](../z132/HUB.md). The displayed credit at the first arrow equals the old price AH, a stricter condition than carrying H alone when `A>1`. Only A and b, not necessarily AH or the new price AHb, need persist in the next credit. No slot retention is required.

**Arithmetic.** Our data will satisfy

    t | p+4A² H²,
    m=4AH−1 | b²+4pg₀,     g₀∈{1,2},    g₀|AH,
    n=4bs−1 | c²+4pG,       G=g a²|bs,    g squarefree,   (a,c)=1.    (3)

Take the three `(label, coefficient, raw root)` rows

    (t, 1, AH),       (m, g₀, (AH/g₀)b),       (n, G, (bs/G)c).

For row `(j,F,u)` put `k=(p+4Fu²)/j`. This is integral by (3), using `4AH≡1 (m), 4bs≡1 (n)`. All j are `3 mod 4`, at least 3. Uniformly `j≤p^(.04+o(1))`, `Fu²≤p^(.16+o(1))`, so `k` is direct and `k≥p^(.96−o(1))`. On the first row `x=A I`, `t I=p h+A H²`. Thus `(H,I)=1` by `(H,p)=1` and `(H,h)=1`, the latter imposed in §2. On each other row write `B=AH,bs` respectively and `y=b,c`. Then `x=B I`, `j I=p+(B/F)y²`, `(I,y)=1`. All asserted credits and debts are exact.

For the last row reduce to coefficient g and root `a u`. The gcd is `a (bs/G)` since `(c,a I)=1`. Thus the debt remains c; use the **unreduced** lift to give the displayed credit. On all three squarefree rows CHARGE §3 (2) applies with `R=Fu²`, `x/k≤p^(.04+o(1))`, debts `≤p^(.04+o(1))` above one: its two left sides are at most `p^(.16+o(1))` and `p^(.56+o(1))`. Hence all three minima are unrestricted. By the same lock's equality case, **every** second-level minimizer credits a multiple of `g₀·(AH/g₀)=AH`. At the third level the guaranteed multiple is only `g·a(bs/G)=bs/a`, attained by the reduced minimizer. This credit contains b iff `a|s`, not required here. We assert credit bs for the exhibited unreduced minimizer, not for all minimizers. The different minimum values force different levels. In particular none of the three x has an integral completion by CHARGE §3. This says nothing against a solution at another level at this p.

**Illustration only (EVIDENCE, not a computational certificate).** At `p=61160948997075243844593554620623245978519108195450881` of [FAN](../z130/FAN.md) §4, the following loop ranges describe a scratch calculation, with no archived script or data. The three rows were tested **independently**, not as a chain or an asymptotic test. Keep inputs passing the respective divisibility in (3). For `A=1,…,12`, use odd `1≤h<20`, `(A,h)=1`, `H=2A,3A,…<1000`, `(H,h)=1` for the first row; `H=2A,3A,…<800`, `g₀∈{1,2}` dividing AH, `b=2A,3A,…<H` for the second. For the third use `2≤bs<1200`, once per integer product, `G=g a²|bs`, `g∈{1,2,3,5}`, `2≤a≤5`, `2≤c<bs`, `(c,a)=1`. This gave 266, 266 and 138 instances respectively, checking direct level, credit, exact gcd before and after square reduction, and the two lock inequalities, not enumerating competitors.

## 2. Spending the first interval on both a ratio and a new bank

If (2) is not supplied choose a prime `T^.10<t≤2T^.10`, split for `−p`, with `t≡4A−1 mod 8A²`. Then `h≡1 mod 2A`. The progression is reduced, the sign twist remains nonprincipal by ramification at p, and the log-weighted main term `≫T^.10/A²` dominates the Dirichlet GRH prime-character error `O(T^.05 L²)`.

Use the following fixed products as in PRIMITIVE §§1,4, now at Z above:

* D is a product of `⌈10⁴ Z⌉` distinct primes in `(Z²⁰,2Z²⁰]`.
* E is a product of `⌈100Z⌉` distinct primes in `(Z⁴⁰,2Z⁴⁰]` such that

      ∑ 1/f ≤ T^−10,                                                    (4)

  summed over odd nonsquares `1<f≤√(8XT²)` with `(r/f)=1` for every prime `r|E` (Jacobi symbols). Indeed through `exp(5000 Z log Z)` each such nonsquare test costs probability at most `.51` per independent prime by the GRH prime-character estimate at modulus `≤4f`, as in [WIDE](../z131/WIDE.md) §4.1. The expected harmonic cost there is `O(Z log Z) .51^⌈100Z⌉`, and the repeat probability is `o(1)`. For distinct primes the rest costs `O((l+Z) 2^−⌈100Z⌉)` by reciprocity and counting full periods and one more modulo `4E` on each dyad. This proves existence.
* Put `J=⌈10⁹ Z log Z⌉`. Take one `g₀∈{1,2}` and a product P of J distinct primes in `(Z³⁰,2Z³⁰]`, split for `−pg₀` and not dividing `A h t`. Indeed on primes `3 mod 8` exactly one of `−p,−2p` is a square, and deleting `O(Z)` primes leaves enough by fixed-AP PNT.

Let

    R=4g₀ A D² E,     B=RP,     Ω={X<b<2X : R|b, b²≡−4pg₀ mod P}.

Then `|Ω|∼X 2^J/B` by CRT. The budget is

    log R ≤ 450000 Z log Z,      log B ≤ 4·10¹⁰ Z (log Z)² < log U.    (5)

The last inequality uses `log Z≤2 log w` eventually. The important asymmetry is that the **opening ratio V** costs only `log V=Z log Z` against the root entropy J, whereas the bank P itself costs order `J log Z` in the subsequent progression modulus. The second bank uses a large number of square multipliers, not another list of J prescribed prime factors of n.

Take `m=P q` with q a prime split for `−pg₀`,

    32 A V X < Pq ≤ 64 A V X,      H=(Pq+1)/(4A).

Impose `Pq≡−1 mod 4g₀ A²`, giving `A|H`, `g₀|AH`. Prescribe H modulo t by the first congruence in (3), choosing a sign at each prime power so that `4AH−1` is a unit (at most one sign fails at each prime). At each prime of h prescribe a unit H also avoiding `4AH≡1` there; this is possible since h is odd. Together these give one reduced class for q of modulus `N=4g₀ A² t rad(h)≤T^.23`; the three factors are pairwise coprime by (2). All are coprime to P. This uses `(H,h)=1` rather than presupposing an earlier minimal lift.

There are `≫A V X/(P N l)` such q, relatively equidistributed on the units modulo P. Indeed even with the extra class the log-weighted main term `≫(A V X/P)/(NP)` dominates the GRH error `O((A V X/P)^.5 L²)` by `P N=X^o(1)`, `L=X^o(1)`. The split projection retains its ramification at p. All constants are uniform.

At each q use the `2^(J+1)` roots of `R²z²≡−4pg₀ mod m` with uniform signs. For all but an `o(1)` fraction of these q the discrepancy of their representatives z divided by m is `O(exp(−.02J))`. Indeed up to frequency `exp(.03J)` the absolute Fourier coefficient is bounded by the product over `r|P` of

    |cos(2π i z_r (q P/r)⁻¹/r)|

at integer frequency i with any local unit root `z_r`; the inverse is taken mod r. Only `o(J)` primes of P divide i. Relative equidistribution of q makes the mean of this nonnegative bound at most `exp(−.33J)`, by independent uniform inverses in the reference law and mean squared cosine at most `1/2` at each other prime. Use Markov at `exp(−.1J)`, a union bound, and Erdős–Turán. The arc for `X<Rz<2X` has length `X/(Rm)≥1/(64R A V)≫exp(−.001J)`, inside the representative range. Thus each remaining q yields `≫2^J/(R A V)` different b in Ω, giving (3)'s first two rows and the first ratio. This uses the actual translation by the q-root, not its distribution.

In total this gives `≫|Ω|/(N l)` incidences. Each b gets at most `O(L/l)` since `q>X^.9` divides `b²+4pg₀≤9p`. Thus we have at least `|Ω| T^−.24` distinct b before deletion. The cost of the old label has been charged in this same measure.

## 3. A second whole move on the actual arrivals

Here is the precise use of PRIMITIVE §3. Its global logarithm `log p` remains L in the conductor estimates. Use instead **S=`⌊T²⌋` multipliers**, leaving its value `U=exp(10^−10 w²)`, `K=⌊.001w⌋`, `w₁=l^.05/2`, `w_{i+1}=16 w_i`, bands `(exp(w_i),exp(2w_i)]` and large prime interval `(X^.18,X^.19]` unchanged. For each class `v mod B` of Ω use the fixed list `1≤s≤S` with `(4vs−1,P)=1`. The excluded fraction is `O(J/Z³⁰+J/S)=o(1)`. In particular `n=4bs−1` is a unit modulo B.

The conclusion needed from that proof is: except on relative mass `O(T^−1.98)` in the class, `≥T^1.9` multipliers of the list have

    (n/p)=−1,     exactly one prime of each band in n, to exponent one.    (6)

For clarity, this change is inside the ranges in the **argument**, not the literal statement of PRIMITIVE (5). The distinct-s cross bound `≪U^−20` normalized on a class uses `s,u,|s−u|≤U`, `4suB≤4U³`, and the conductor estimate `log(pq(2+|t′|))=O(L+l)` at `q≤U^1001`, `|t′|≤x²`, `x≍Xsu`; none increases beyond the bounds checked there. In particular `log x∼l`, both bilinear lengths still exceed `x^{1/6}`, and `log f≫ l^.05` at the band floor f dominates `log L+log U`. All moment, transfer, major-arc and summation costs in that argument were expressed in U or the actual L and l. Likewise the unsigned one- and two-label estimates use truncation `⌈w³⌉`, `X^{.38+o(1)}` terms and error `O(U^−20)`; band and large primes exceed `4BU`. The weight there counts the large primes when the band test holds, and is ≤6. Its model mean `m₀≫exp(−2K)≥T^−.002` since `w≤Z` eventually throughout this range (`w≥10²⁴(log w)²`). The centered unsigned and uncentered signed second moments of the sum over the list are `O(S m₀+S² U^−20)`. Chebyshev at a quarter of the unsigned expectation gives (6) exactly as there. This is the only use of Hughes's machinery.

The other deletions are those of PRIMITIVE §5, recorded to specify the costs at the new Z.

1. The columns of the primes of E on the prime factors of n span the hyperplane orthogonal to valuation parity, simultaneously for our list outside relative mass `O(T^−8)`. Their total Jacobi signs are positive by reciprocity as `r|b`, `n≡−1 mod 4r`. An extra annihilator gives a squarefree divisor other than 1 and the squarefree part; the smaller of it and its complement is an odd nonsquare `f≤√n` with all signs positive. Its cost in the class is `≤2/f` by `(f,B)=1`, `B√n=o(X)` and `f|4bs−1`. Now (4) and the union over s suffice. Thus for each (6) some squarefree `g|E` gives `−4pg` square at every prime of n, using `(−p/n)=−(n/p)=1` and Hensel.
2. At every such n we need the primitive arcs of PRIMITIVE §1. Here `K≥10⁵ log Z` and `w₁≥Z(log Z)³` eventually. For fixed `s,g,M` and each list of band primes `r_i` in (6), let `P′=∏r_i`. Conditional on exact exponent one at those primes, the values `n/r_i mod r_i` in the CRT model are independent uniform units since `(4sB,P′)=1`. For any possible g fix a local root orientation at each `r_i`; if no local root exists skip that g. The changes from switching one sign of the root of `−4pg`, in coordinates divided by M modulo n, are independent punctured grids by that note's (2). Its lemma (1) with arbitrary translation and intervals costs at most `T^−300/P′` in unconditional model mass per auxiliary residue `0≤e<M`. Total relative rounding over lists is `O(B∑ P′²/X)=X^(−1+o(1))`, by `log P′=O(l^.07)` and at most `X^o(1)` lists. The summed `1/P′` is at most 1 eventually by Mertens. Sum also over s, `g|E` (≤`T^70` choices), `M≤T` and e. The deletion is `O(T^−100)` in the class. No test on the unlisted factor or on the first arrival was used to define this model.

All losses combined are `o(|Ω| T^−.24)` over Ω, so the first two levels of many actual arrivals survive. For each retained (6) one has `g D²|bs` and

    M n T^−8 ≤ 8X T^−5 < Y/T.

The deterministic use of PRIMITIVE §1 now gives `a|D` and c in the requested class and interval, `c²≡−4pg a² mod n`, `(a,c)=1`. This gives the last row of (3) and completes the transfer. There are also at least `⌊T/2⌋` different c for each retained s and class, by disjoint subintervals. ∎

## 4. Counting different c at power scale

For `X=p^.04` select any one s and c per surviving b. The following streamlined form of PRIMITIVE §6 suffices since `L/l=25`. Put `V₀=⌈10¹⁴ Z(log Z)²⌉`, `H₀=X^{1/V₀}`. Write `n=B₀ Q` where `B₀` contains all powers of primes `≤H₀`. Over integers through `8XT²`, the mean of `B₀^(1/log H₀)` is bounded: expand in nonnegative divisibility weights, giving upper product `∏_{r≤H₀}(1−1/r)/(1−r^(1/log H₀−1))≪1` by Mertens (or partial summation). Thus the number of b with `B₀>X^.1` is `≪X T⁴ exp(−V₀/10)` even charging S choices per n. By (5) this is `o(|Ω| T^−.24)`.

For fixed `c,G`, n divides `F_G(c)=c²+4pG`. There are `O(V₀)` prime factors with multiplicity above `H₀` in this integer by size. Thus Q has `exp(O(w²))` choices. The same bound absorbs s and G since `G=g a²`, `g|E`, `a|D`. If `N_G(c)` counts odd divisors `≤X^.1` of `F_G(c)` coprime to `pG`, then `∑_{c≤X} N_G(c)²≪X l^{O(1)}`: expand in pairs; their lcm `d≤X^.2` has at most `2^ω(d)` roots, hence costs `O(X 2^ω(d)/d)`, and each `r^j∥d` admits `2j+1` exponent pairs. The Euler product is bounded by a fixed power of l. Since `B₀,Q,s` determine b and `(n,pG)=1`, Cauchy over the selected distinct c and summation over the G now give their count `≥X exp(−O(w²))`. There was no hypothesis of equidistribution on a sparse set of c.

## 5. Iteration interface and limitation

One may use the last prescription for a further Jacobi-test chain instead of `A|c`. Here are explicit scales. Take `v=log Z`, `S′=⌊v²⌋`, `R′=⌊.04 v/log v⌋`, `J_i=⌊Z^.8/v^{6(i−1)}⌋`, `N_i=⌈J_i v³⌉` for `1≤i≤R′`. Apply HEIR §§2–3 with its bank scale L replaced by Z. The HEIR proof uses small auxiliary GRH conductors for the mixing, not p. An exclusion of all factors of **this** n merely by counting `O(L)` primes could fail at Z; instead arrange coprimality before the construction.

**Coprime choice.** Before choosing b, take HEIR's internally disjoint banks and progression moduli at those parameters. Their `P_{i,j}` use primes in `(Z³⁰,2Z³⁰]`, and `D_i` use `N_i` primes in `(Z⁴⁰,2Z⁴⁰]`. These ranges coincide with those of P and E respectively. Their first modulus `M₁` has `log M₁=O(Z^.8 v⁴)=o(Z)`, hence `M₁≤T`. Replace R by `R M₁` in §2 and choose P avoiding `M₁` as well as `A h t`; this excludes only `O(Z)` primes. Overlap of `D_i` with E or of the HEIR banks with `A h t` is harmless: the only added requirement on b is the stronger divisibility `R M₁|b`, and the only required separation in that CRT is `(P,R M₁)=1`. No new class is imposed on q or H. This costs `o(Z)` in log R and leaves every inequality in (5) and the first discrepancy argument unchanged. Then every selected n is coprime to `M₁`. Request c in HEIR's first class modulo `M₁`.

At the i-th additional step from a debt d in its required class, choose any `1≤j≤S′`. Put `m′=4dj−1`. The remaining test is

    (−p/f)=1 for every squarefree f|m′ such that (r/f)=1 for all primes r|dj.  (7)

Whenever it holds, the whole old debt can enter credit dj at an unrestricted minimum in the next class at scale `X′_{i+1}=X′_i exp(−.001 J_i)`, starting at `X′₁=Y`. Indeed the argument of HEIR §§2–3 needs `J_i≥Z^.55`, `log M_{i+1}=o(J_i)` and `S′` negligible on those scales; the estimates hold by its same geometric summation. The root and gcd calculations are the last row of (3) with the HEIR banks, with all sizes bounded by the same powers of p. Thus the original two strict moves are available **without** (7); each additional one needs its own arithmetic test. At `X=p^.04`, `log M₁≥3 log D₁≫Z^.8 v⁴≫W=log L` with the last ratio tending to infinity. Thus this entrance modulus exceeds `L^ε` for every fixed ε, but `J₁∼Z^.8=o(L^.8)` is much smaller than HEIR's native first-round parameter. No sign hypothesis is improved.

Even the first additional bit `(m′/p)=−1` is not furnished by the class prescription. The new population may be far sparser than the exception sets permitted at the needed small multipliers. Nor does `log V+log T+O(∑ J_i)=O(Z log Z)` approach `log X`. In HOP §7 notation, forcing the uncredited factor to equal 1 by the product-inverse discrepancy estimate alone would require an arc of length `1/m_i` rather than `m_i^{−.11+o(1)}`. Here it is the **full** absorber that has been engineered, by passing to much smaller log gains. I have no power-ratio analogue, no iteration to FALL-scale or one, and no last divisor test on these unpaid minima.
