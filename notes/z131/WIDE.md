# WIDE — net fall over three locked transfers, allowing two rises

## §0

Result (§§10–12): At every sufficiently large hard prime, three consecutive whole-debt transfers between **four different unrestricted level minima** can still leave a net fall by a factor `>(log p)^.005`, even with two rises. The exhibited path drops, rises and rises. It is not three strict drops; it does not lower a minimum over levels.

Label: PROVED relative to §§1–3,7–8(i) below and the DENSE, COUNT, FLIP, COVER, COSINE and CHARGE inputs of §§4–6 (not the fixed bank conclusion), also [DUAL](DUAL.md) §§1–3 `08b2b42d6` and the small multiplier divisor count in [THIRD](THIRD.md) §3 `d98bdb82f`. This direction of the transfers differs from THIRD's rise followed by two drops. See §10 for exact scales. No global descent or ES result.

Result (§§1–3): At a fixed sufficiently large prime p the profiled two-shift estimate works **relative to an arbitrary progression** of modulus up to `exp((log₂p)^{5/4})`, with multipliers also that large. The proof uses a growing number of marks. Its diagonal cost for sign exceptions is still the reciprocal of the expected marked count.

Label: PROVED relative to Hughes [arXiv:2612.15815v1](https://arxiv.org/abs/2612.15815), *Two-point Chowla and multiplicative functions at shifted primes*, §§4–9 (unrefereed), **as adapted below** from [CORREL](CORREL.md) §§2–4 `48288297a`, including Dirichlet GRH (external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed), Dirichlet polynomial mean value, Mertens, CRT and the elementary moment and Fourier inputs there. No formal check of the adaptation or effective onset. For review: local Hughes `h.pdf` and `h.txt` in `/home/pasky/projects/math/erdos-straus-claude/.pi/side-agents/campaign-z131/`, PDF SHA-256 `a30be129bd79ce346a8f570bc9ee379bd5770c707cb1b65cec4af2ccf64c5bda`.

Result (§§4–6): At least `p^.05 exp(−10⁶ w(log w)²)` **distinct** final debts after two locked whole-debt decreases, `w=log₂p`. The second exit has its correcting coefficient among divisors of one `exp(O(w log w))` bank; the first coefficient can be 2 instead of 1.

Label: PROVED relative also to [DENSE](DENSE.md) §§1–3 `265005188`, [COUNT](COUNT.md) §§1–3 `1aff9c7d1`, [FLIP](FLIP.md) §3.1 `5adf09fca`, [COVER](COVER.md) §§1–3 `34d59edc1`, [COSINE](COSINE.md) §4 `51ae2e9cb`, [CHARGE](../z129/CHARGE.md) §3 `a0563abc2` including their applicable inputs (in particular PNT, GRH prime-character bounds, reciprocity, Erdős–Turán, Cauchy–Davenport and Hensel lifting). The adaptations to the new progressions and tiny split primes are here.

Result (§§7–9): A second marked estimate forces **all** prime factors of a label to split, at the appropriate profile cost. In particular at almost every distinct c supplied in (4), a further exact Type II credit transfer is possible with a negative label and overshoot `exp(O(w(log w)²))`.

Label: PROVED relative also to the same Hughes and CORREL inputs (including CORREL §6's high moment device), the lower fundamental lemma of sieve theory in dimension one and the bounded differences inequality. The new marked all-split criterion is not quoted from Hughes.

Scope: Not polynomial moduli, unmarked two-shift cancellation, a third strict drop or ES. No estimate on an arbitrary subset of a progression beyond charging **all** the exceptional elements to that subset. Unrestricted minimum at each selected level, not over levels.

Review: none.

Triage: NULL (partial sign input).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|The twist on a band prime has to stay nonprincipal at p; all unit bits would be positive at a square.|
|F2 numerator eight|The analytic estimate itself is not 4-specific; `4bs−1` is for the square coefficient 4 and its product parity, not an even-multiplier claim at 131,241.|
|F3 composites|Primality in the character projection; no prediction at 4545.|
|F4 restricted|Not a result about an integral triple, much less ★, López or II₁ at 409,2521,3361.|

All sampling, even near squares, is auxiliary with p fixed. Large counts are of partial tests, not paid lifts. No conclusion at the last tied divisor.

## 1. Statement

Put `L=log p, w=log L, U=exp(w^{5/4}), χ=(·/p)`. For any real `X` in `[p^.049,p^.051]`, take

    ℬ = {X<b<2X : b≡v mod B},        1≤B≤U,
    𝒮 ⊆ [1,U]∩ℕ,                      m=|𝒮|≥1,      n_s=4bs−1.

Take `K=⌊√w⌋` bands `P_i=(exp(w_i),exp(2w_i)]` of primes with `w₁=(log X)^.05/2, w_{i+1}=16w_i`. Define

    P₀ = (U^50, X^{1/w²}] outside all K bands,    Q = (X^.18,X^.19],

also on primes. Fix any Boolean function F on the subsets of P₀ whose probability μ in the independent model (include each r with probability `1/r`) satisfies `μ≥1/U`. Let W(n) be zero unless F is true for the primes of P₀ dividing n and exactly one prime of each band divides n, that prime to exponent one. Otherwise W(n) counts the distinct Q-primes dividing n. Thus `0≤W(n_s)≤6`.

**Wide sign theorem.** Except for

    ≪ |ℬ| exp(O(K))/(m μ)                                            (1)

integers b in ℬ, each sign occurs at least `m μ exp(−O(K))` times among `χ(n_s)` with `W(n_s)>0`, `s∈𝒮`. One may first multiply by prescribed signs depending on s. In particular for `F=1` one can lose a superlogarithmic factor in passage to a subset if one has a sufficiently large multiplier range. The estimate does **not** make the diagonal term small for sparse sets and small multipliers simultaneously.

## 2. Determinant estimate with growing K

Use the notation of CORREL §2 and the cited Hughes proof (equation numbers (4.1)–(8.15) below are Hughes's). **Neither Hughes Thm 24 nor Thm 28 as stated has the uniformity we need.** Here is the parameter check in the proofs. For `x=MN′`, `log x=l≍L` with absolute comparison constants, `M,N′≥x^{1/6}`, put

    J=⌊l^.05⌋,    R=⌈l^.30⌉,    Z=exp(l^.95),
    f=exp(w₁),    l^.05/4 ≤ w₁ ≤ l^.05,       T=U^1000.

As above take `K=⌊√w⌋` bands at spacing factor 16, and let 𝒜 consist of products of one prime from each of them. Uniformly for `1≤|ν|≤U`, arbitrary 1-bounded α, β on `(M,2M]`, `(N′,2N′]` respectively, β supported on integers with no prime factor `≤Z`, and arbitrary 1-bounded γ,

    ∑_{a∈𝒜,h≥1} χ(a) γ(h) ∑_{mk+ν=ah} α_m β_k ≪ x U^{−100}.          (2)

All bands are above every fixed power of U. We give details of the extra uniformity, using the proofs of CORREL §2 and Hughes §§4–9 for the unchanged arguments.

### 2.1. Model moment

Use (4.1) with major arcs `𝔐₁` through denominator T and radius `2T/Y` (`L^{A₀}` in Hughes replaced throughout by T), dyadic `Y` on which the weight `ψ₀(a/Y)` can be nonzero. We have `Y≥f/4`, `log Y≤l^.07` since `16^K=l^{o(1)}`. For the auxiliary product scale `d₀` one has `log d₀≤l^.13`. The sums `V_i=∑_{q∈P_i}1/q` are in `[1/2,1]`, by Mertens. Thus products of fixed constants per band cost at most `exp(O(K))=U^{o(1)}`. We show the operator norm bound in (5.4) is `≤U^{−950}`.

* The register identities, sector truncation at `B_* = KR` and line-basis compression (5.1)–(5.6) are exact, with `4^K` summands in (5.4). The same norm bounds apply with just one list at the start, keeping the squared norm of that starting vector as in the paragraph before (8.10).
* For Lemma 26 (clean part), passing to ordered lists is an isometry with the stated factorial normalization, and fixing the shared entries is a direct sum. The lattice step (6.1) uses the fixed goodness cutoff `Y^{−.7}` through `Y^.2`, so its constants are absolute. The two diagonal multipliers after (6.1) cost `exp(O(K))` since `Y m(a)≤2^K` on the support. The normalized Fourier-matrix bound is `O(T^{−1} log(2Y)+Y^{−.1} log(2Y))`: truncate the fixed cutoff transform at `T/2` (its integrated tail is `O(T^{−2})` against the normalized trivial matrix bound), and use the same Dirichlet approximation, so the denominator lies between T and `⌈Y/T⌉`. The `a_i=b_i` removal in the Schur test costs `O(K(1+T³)/f)` since the mass of one forced prime is `≤2/f` and all other harmonic sums are at most one. Bounded overlaps of the position blocks in (6.1) have absolute constants. This gives `U^{−1000+o(1)}`.
* For Lemma 27 (dirty parts), in (7.2) the deletion average has mass one and each free harmonic sum mass at most one. When `I=∅` the raw bound is absolute by (4.2). When `I≠∅`, at fixed largest excited prime `p_*` and nonexceptional complementary free product, (4.3) fixes at most one integer `DZ` in the notation of that lemma, hence one deletion and the other excited primes. The factor `∏_{i∈I}1/V_i` costs at most `2^K`. The exceptional free mass costs `≤f^{−1/4}` with at most `B_*^K` excited choices. Thus the raw forward bound then is

      ≪ 2^K (B_* (J+1)^{−K} + B_*^K f^{−1/4}).

  The comparison bound is `O(T³)` if `I=∅`, and otherwise `≪2^K B_*^K T³(f^{−1}+Y^{−.1})` by the single line condition in the same box (6.1). The reversed bounds use S for I. These assertions use only the factors in (7.2), the fixed smooth cutoffs and the absolute box and determinant counts, not a constant from a fixed-K estimate. At least one direction is small. The Schur norm is `o(U^{−1100})` since `log(B_*^K)=O(w^{3/2})=o(log f)` and `K log(J+1)∼.05 w^{3/2} ≫ log U` with ratio tending to infinity.

Summing gives the asserted bound. In particular, summing the model moments started at individual lists as in (8.8) gives at most `U^{−1900R}`: the sum of squared starting norms is at most 1 by Lemma 25. This check is for the actual `R,J,K` here, not a diagonal choice of an onset in Thm 24.

### 2.2. Arithmetic transfer

Apply Cauchy in h on each dyad as in CORREL §2.1. We need the square sum `Q_Y` there `≪xY U^{−210}`. Expand it with the harmless factor `∏ V_i^{−2}=exp(O(K))`, splitting into the raw-minus-major term and major term of (8.1), with shift ν. The raw determinant is `t=bmk−ars=ν(a−b)` (local b is a second copy of a). The comparison uses `𝔐_ν={θ:−νθ∈𝔐₁}`. Shared-prime errors and `t=0` errors in the comparison are `≪xY U^{O(1)}/f` by pp. 30–32: pairs sharing a prime have count `≪Y²/f` by summing `1/q²`, the raw divisor bound uses `q>|ν|` for band primes, and on comparison support each `mk` allows `O(1+|ν|)` values of `rs` or conversely. In the zero-determinant estimate `τ(a)τ(b)=4^K`. The absolute sum of `D(a,b)` in (8.1) is `≪ xY U^{O(1)}`. At nonzero determinant the positions `(Dbm,s),(Dar,k)` are primitive since `|t|≪ UY=o(Z)` and the one rough side suffices. Use `σ(q)=χ(q)` on the band primes in (8.3); the endpoint sup bound is 1 and (8.4) is `≪d₀Y x`, by the exact factorial cancellation there.

For clarity we record the uniformity in Lemma 32:

1. In (8.5) the first test has `(J+1)^K` omissions, costing `exp(O(w^{3/2}))=f^{o(1)}`. For the second test, the number of possible `DZ` is at most `exp(w_{i_*}/6)` since `K log(J+1)=o(log f)` and `2/15<1/6` by the spacing. The same calculation gives failure measure `≪2^K f^{−1/3}`. The substitution `−νr mod 1` is measure preserving.
2. The exact coordinate map of Lemma 31 uses `diag(1,−ν)`; in (8.2) the kernel, comparison included, loses the shift, and the model bound is uniform in `ϱ=νr`. The cutoff box for z may take `C_pos=O(1+|ν|)` as in CORREL §2.1. Every path uses at most `K(J+1+2R)` primes of log size `≤l^.07`, so the joint modulus in (8.9) is `exp(o(l))`. The **total** absolute path mass including `C_*²` is also `exp(o(l))`: even independent lists and positions per step cost log

       O(R K(J+1)(l^.07+log(J+1)) + R log(U R d₀Y)) = o(l),

   using `V_i≥1/2` and bounded kernels for large l. There are `exp(o(l))` boundary tests too, even listing all omissions, subsets of bands and choices of all the primes occurring in (4.3), by the same count. Integer test multipliers, z coordinates and the companion vectors of determinant one have size `exp(o(l))`.
3. Consequently the cube argument after (8.9) has the same power saving. Explicitly, on `1/16≤τ(z)≤16` the derivative in r of the ratio for goodness is `−ν/τ(z)²`; it is monotone as a function in the sense that the ratio is strictly monotone there. Thus the tests have `exp(o(l))` boundary values. The position boundaries have derivatives `exp(o(l))` with transverse derivative bounded below as on p. 34. With side `x^{−1/3600}` the boundary error is `x^{−1/3600+o(1)}` relative to the root box; Lemma 35 for the residue matrices costs `x^{−1/600+1/1200+o(1)}` overall. This gives (8.6) with `x^{−1/4000}` error; it is negligible since `R log U=o(l)`. For (8.7) the same single-edge proof charges the root failure measure above, times `O(1+T³)` by (4.2); the omission and free-product masses are at most 1. Thus the bad-state cost is negligible to any fixed power of U.

It follows that the trace in (8.10) is `≪d₀Y x U^{−1900R}`. In the passage to (8.11), each slope interval interacts with `O(U)` others, and contains at most `O(d₀Y)(O(l))^{K(J+1)}` states. The latter count raised to `1/(2R)` is bounded. The trace Hölder argument therefore bounds (8.11) by `≪d₀Y x U^{1−950}` even allowing full U loss. As in (8.12) the harmonic auxiliary draws remove `d₀` exactly; their collision and avoidance error `O(K(J+1)²/f)` times the absolute sum bound is negligible. Summing over `O(l)` dyads `d₀` gives `Q_Y−Q_maj ≪ xY U^{−940}`.

### 2.3. Major arcs

Use CORREL §2.2. There are `O(U T²)` arcs, denominators `q≤UT`, width `O(T/Y)` (disjoint), the character expansion costs at most `q⁶` per pair of q-parts `s₀,s′₀`, and `∑_{s₀|q^∞} s₀^{−1/2}≤τ(q)²`. All these and the λ-integration length cost fixed powers of U. For the normalized `B_λ(t)` before (8.13), fix all but the first prime of b. The GRH bound on the remaining prime sum in CORREL §2.2 gives, for `|t|≤x²`, a saving `≪ f^{−1/4} l^{O(1)}(1+U T)` relative to `Y/d` for fixed product d of the other primes, since `Y/d≥f/4` when nonempty. The twist stays nonprincipal at p as `q<p`. Summing the `1/d` factors costs at most `∏_{i>1}V_i`, absorbed by the normalization up to a constant. Thus `B_λ` saves arbitrary powers of U, as does its counterpart for a. Trivially `B_λ≪1` by harmonic summation.

The transform in (8.13) now has `|z|≪1, |ζ|≪U` before transformation. The mixed derivative of orders j,k is `≪_{j,k}(T U²)^{j+k}` by the chain rule, since `x|w−w′|≪U` in Hughes's local variables. Its transform at `(t/x,s)` is bounded by

    ≪_j U (1+|t|/(x T U²))^{−j} (1+|s|/(T U²))^{−j}.

On the complement of `|t|≤x T U³, |s|≤T U³`, this and (8.14) give arbitrary fixed U-power saving times `(s₀s′₀)^{−1/2}` by dyadic summation and Cauchy, taking j sufficiently large but **fixed**. Inside, both frequencies are `≤x²`, so use the band saving with (8.14). This gives `Q_maj≪_A xY U^{−A}` for any fixed A and finishes (2) by summing `O(l)` dyads after Cauchy. ∎

## 3. Application to progressions and the diagonal

For distinct `s,u∈𝒮` the signed cross moment satisfies

    ∑_{b∈ℬ} χ(n_s)W(n_s) χ(n_u)W(n_u) ≪ |ℬ| U^{−20}.               (3)

Indeed choose `k∈Q` dividing `n_s`, put `mk=u n_s`, `mk+(u−s)=s n_u=ah`, `a∈𝒜` from the bands in `n_u`. The congruence is now `mk≡u(4sv−1) mod 4suB`; split k into classes modulo `4suB≤4U³`, which k exceeds, fixing a class of m and forcing `u|m`. No unit hypothesis on `4sv−1` is needed. The first F and band tests are tests of m alone, the second F and Q-count of `h/s` alone, and we require `s|h` and no band prime in `h/s`. Thus the band factorization of `n_u` is unique when admitted. Use α equal to the first restrictions times `χ(m/u)`, β on the selected primes times `χ(k)`, γ equal to the second restrictions and Q-count times `χ(h/s)` (divide by 6). The remaining factor is `χ(a)`. Dyadic subdivision gives `x≍Xsu`, both lengths exceed `x^{1/6}`, `k>Z`, and the chosen `w₁` lies in the range of §2. As in CORREL §3, truncated Perron at half-integer endpoints and height `x⁴` separates the interval on `mk` with `O(l)` mass and `O(x^{−2})` error per box. The dyads, classes, Perron and `x/|ℬ|` cost `≪U^{10}` in total, so (2) suffices.

For unsigned counts, let `m₀` be the model expectation of W using independent uniform digits at each prime (including squares). Then

    m₀ = μ (∑_{q∈Q}1/q) ∏_{i=1}^K [(∑_{q∈P_i}1/q) ∏_{q∈P_i}(1−1/q)] = μ exp(−O(K)).

For a uniform b in ℬ the averages of W and of the product at distinct s,u are `m₀+O(U^{−20})` and `m₀²+O(U^{−20})`. Here are the changes to CORREL §4: all tested primes exceed `4BU`, hence the individual digits are uniform in the CRT model and different labels use disjoint classes modulo any tested prime. The total comparison error with independent copies is `O(∑_{q>U^50}1/q²)` including the expanded Q-counts; band square hits cost `O(1/f+X^{−1+o(1)})` on removing the square tests for transfer. Use subset inversion through size `<r=⌈w^{3/2}⌉` for the Boolean function on P₀ and all bands together. With H successes among those positions the truncation error is at most `(1+3^r) binom(H,r)` as there, of expectation `≤(1+3^r)(3w)^r/r!=o(U^{−20})`, also with the independent expanded Q-counts. Both the truncation and its majorant have `X^{.38+o(1)}` terms since `r=o(w²)`, with `X^{o(1)}` coefficients and per-term rounding `O(1/|ℬ|)`. This proves the claimed averages.

The unsigned centered second moment of the sum over s, and the signed second moment with any prescribed orientations, are therefore `≪m m₀+m²U^{−20}≪m m₀`, using `W²≤6W`. Off the exceptional count (1), the unsigned sum is at least `3m m₀/4` and the signed sum in absolute value at most `m m₀/4`, which proves §1. ∎

## 4. A fixed bank at the second drop

For the remaining sections on debt transfers take p prime in `{1,121,169,289,361,529} mod 840`, `X=p^.05`, `Y=X L^{−.10}`, `Z₁=exp(w log w)`. At a direct `k≡3 mod 4, 0<k<p`, set `x=(p+k)/4`. Minimize the debt over

    T=1 (I) or p (II),     G|x,   u>0,     k|T+4Gu²,
    d=(u,x/G),     credit Gd,     debt u/d,

with all variables positive integers, no squarefreeness or credit ceiling. A payment at debt one would suffice for ES.

**Theorem.** At each sufficiently large p, for any integer `D₀≤L^.01`, `D₀≥1`, and residue modulo `D₀`, at least

    X exp(−10⁶ w (log w)²)                                             (4)

distinct integers c in `(Y,2Y)` in that class occur in three Type II lifts attaining the unrestricted minima at their respective levels with (exhibited credit, minimum debt)

    (1,H) → (H,b) → (bs,c),    H>4Z₁ b,    X<b<2X,    D₀|s,    s≤L^.45.

The first two levels and last complementary label are

    k₀=(p+4H²)/t,      k₁=(p+4H² b²/g₀)/m,       m=4H−1,
    n=4bs−1,          c²≡−4pg mod n,              k₂=(p+4(bs)² c²/g)/n.

Here t is a split prime in the range of DENSE, `g₀∈{1,2}` divides H, and g is a divisor of **one** squarefree `D|b` of log `≤210w log w` with `⌈10w⌉` prime factors. Both `g₀,D` can be fixed before `D₀`. Only `2^{⌈10w⌉}` different g are now charged in counting backwards. The price is the sparseness of the b classes, **not** a loss of one inverse-log power in (4).

### 4.1. Choosing D by a harmonic test

Choose `⌈10w⌉` distinct primes in `(w²⁰,2w²⁰]`, product D, such that

    ∑ 1/f  ≤ L^{−4},                                                  (5)

summed over odd nonsquares `1<f≤√(8X L^.45)` with `(r/f)=1` for every prime `r|D`. Indeed, for `f≤exp(300 w log w)` the GRH log-weighted prime-character bound `O(√y log²(yf))` and partial summation give probability `≤.51` for each independent uniform draw: the Jacobi character is nonprincipal. Thus this part of the sum has expectation `≤O(w log w) .51^{⌈10w⌉}`. Collision probability is `o(1)`. For any distinct draws, on the larger range use reciprocity at fixed f mod 4. At most `2^{−⌈10w⌉}` of residues mod `4D` qualify, so in each dyad the harmonic cost is `O(2^{−⌈10w⌉})` since `log D≤210w log w`. Summing the `O(L)` dyads and applying Markov to the smaller range proves (5).

### 4.2. The auxiliary product that pays for D

We need `J₀=⌈5000 w log w⌉` tiny split primes to obtain enough root orientations for the prescription `D|b`. There is no GRH assertion that `−p` splits on this scale. Instead, of primes `r∈(w³⁰,2w³⁰]` with `(2/r)=−1`, at least half satisfy `(−p g₀/r)=1` for **one** choice of `g₀=1,2`, by taking the larger half. There are enough by fixed-AP PNT. Fix `J₀` such distinct primes, product Q₀. Thus

    log Q₀ ≤ 160000 w (log w)²,       B=D Q₀≤U.

Use the union Ω of `2^{J₀}` progressions given by

    X<b<2X,         D|b,         b²≡−4p g₀ mod Q₀.

Write `F₀(b)=b²+4p g₀`. Since `B=p^{o(1)}`, `|Ω|∼X 2^{J₀}/B`. The cost of this **fixed** Q₀ is included in (4). It is important that `log Q₀=o(w^{5/4})`; a bank of `J₀` split primes at size `L²⁰` would not have this property.

## 5. The launch, relative to Ω

Use the .60 profile of COUNT §1 with `η=10^{−6}, N=10⁶`, equal block widths `h=(1−η)/N` in `(log log r)/w` on `𝓜=[L²⁰, exp(L^{1−η})]`. Let W₀(b) be the maximum in any `(y,2y]` of the number of squarefree divisors P of `F₀(b)` supported there in the sense of the profile: all primes of P in 𝓜, exactly `⌊.60 h w⌋` primes in each block. Let A consist of b in Ω with the first two levels and lifts of §4, `32Z₁ X<m=Q₀ P q≤64Z₁ X` with P profiled and q prime. Then

    ∑_{b∈A} W₀(b) ≥ |Ω| L^{−.094},      |A| ≥ |Ω| L^{−.233}.         (6)

**Supply.** For each P split for `−p g₀` use primes q split for `−p g₀` on the dyad prescribed by m. As in DENSE §2 these are equidistributed on units mod Q₀ and separately at the old-lock moduli below, with relative error `p^{−.025+o(1)}`: all moduli are `p^{o(1)}` and the extra twist is ramified at p. The old-lock primes t remain split for **`−p`**, `t≡3 mod 8`, `L⁸<t≤L¹⁶`, with bounded `∑_{r|t+1, r odd prime}1/(r−1)`. Their reciprocal sum is `≫1` by DENSE §2. Require `m≡−1 mod 4g₀`, one unit orientation mod t for `p+4H²≡0 mod t`, and `m≠−1 mod r` for all `r|(t+1)/4`. These last r are odd. Any r dividing `Q₀P` is automatic and t divides neither `Q₀` nor P. Thus the marginal probability is `≫1/t` and the pair probability for distinct t is `O(1/(tt′))` by retaining just the orientations. The same second moment as in DENSE gives a positive proportion of q, with `(H,(t+1)/4)=1`.

At these m take all roots of `D²z²≡−4p g₀ mod m`. The normalized fractions `z/m` have discrepancy `≤exp(−300 w log w)` for all but an `o(1)` fraction of **all** the split q in that dyad. Indeed at frequencies `1≤j≤exp(500 w log w)`, bound the absolute Fourier coefficient by the product of the Q₀ cosines as in DENSE §2. Only `O(w)=o(J₀)` of those primes divide j. On averaging over q mod Q₀, the other inverse units are independent in the uniform model and the mean of each absolute cosine is `≤1/√2` by the cosine second moment. Hence the mean bound `≪2^{−(J₀−o(J₀))/2}`. Averaged Erdős–Turán and Markov give the assertion. This permits `b=Dz` in `(X,2X)` since `X/(Dm)≥1/(64D Z₁)`. The count per successful q is `≫2^{J₀+ω(P)}/(D Z₁)`.

For the first lift use `G=1,u=H`; then `t x₀=p(t+1)/4+H²`, giving credit 1. For the second use `G=g₀,u=(H/g₀)b`: integrality follows from `4H≡1 mod m` and `m|F₀(b)`. Both levels are `3 mod 4` and in `(0,p)`. At the second, `x₁=H V`, `mV=p+(H/g₀)b²`, so `(V,b)=1`. Throughout §4's three levels the squarefree `G` has `G u²≤p^{.2+o(1)}`, `x/k≤p^{.05+o(1)}`, `k≥p^{.95−o(1)}`, debt `≤p^{.05+o(1)}`. Thus the two left sides of CHARGE §3 (2) are `≤p^{.7+o(1)}`, giving unrestricted minimality.

For each b only `O(1)` primes `q=p^{.05+o(1)}` divide `F₀(b)`, and for each q the P lie in a single dyad. Summing over P as in DENSE §3, the Z₁ factors cancel and the lower bound is

    ≫ |Ω| L^{−1} ∑_{P profiled, split} 2^{ω(P)}/P
       = |Ω| L^{−η−(1−η)(1−.60+.60 log .60)+o(1)}.

Indeed the harmonic mass of split primes with weight 2 in each block remains `hw+o(w)` by GRH, now for the twist by `−p g₀`, of modulus at most `8p`. This proves the first assertion in (6).

**Weight conversion.** The proof of COUNT §§2–3, (1) applies to Ω with this W₀. To specify the adaptation: all primes of 𝓜 exceed every prime dividing B, so the two-or-zero roots at each prime for `F₀` have the stated split masses and are still disjoint from the b-hit. Any list in COUNT's CRT and Bonferroni estimates or the FLIP §3.1 F-only pivot bound has `O(w)` primes at most `exp(L^{1−η})` (constants fixed). In each progression of Ω the normalized rounding errors per residue are `O(B/X)=p^{−.05+o(1)}` against `p^{o(1)}` terms. The root count bound `≤2/r` in the pivot estimate is unchanged; the log-interval argument there only uses the sizes of these primes. Thus the same profile counts and moment bounds hold uniformly, hence after averaging the classes, **before** the small-set inequality. In particular with `I=∑ h(1−t_i+t_i log t_i)` for `t_i=ω_i(F₀)/(hw)`, the normalized profile mass is `≤L^{−I+o(1)}`; outside negligible W₀-mass, `W₀≤L^{.00002+.579 I+o(1)}` by COUNT (5)–(6). The smaller of the profile mass and `L^{−.233}` gives weighted cost `≪L^{−.0980}` for any subset of Ω of relative size `≤L^{−.233}`, since `.421·.233=.098093`. This proves (6).

## 6. The actual exit and distinct debts

For each residue class v mod B in Ω use the multipliers `s≤L^.45` divisible by `D₀` with `(4vs−1,Q₀)=1`. There are `≫L^.44`: dropping hits at Q₀ costs relative `O(J₀/w³⁰+J₀ L^{−.44})=o(1)`. Apply §1 in this class, with F requiring exactly `⌊.9 w⌋−K` prime divisors from `P₀∩𝓜` (no restriction on the other primes). The reciprocal mass is `(1−η+o(1))w`, and the independent probability is `≥L^{−.006}` by the elementary symmetric function and Stirling calculation of CORREL §5, using `1−.9+.9 log .9<.0052`. Hence except for relative `O(L^{−.42})` in Ω there is some such s with negative bit and at least `⌊.9 w⌋` 𝓜-primes of n. The marked bands are contained in 𝓜 for large p. Squares of 𝓜-primes at any s cost `≪ L^{.45−20}+p^{−.05+o(1)}` by CRT in each class.

The sign columns from D span the valuation-parity hyperplane at the distinct prime divisors of n simultaneously for every indicated s except on relative mass `O(L^{.45−4})`. Indeed by [SIGN](../z129/SIGN.md) §3 or [DUAL](DUAL.md) §3 `08b2b42d6`, failure gives a nonsquare divisor f of n with `1<f≤√n` and `(r/f)=1` for every prime r of D: take an extra annihilator and pass to the smaller complementary divisor, using reciprocity `(r/n)=1`. At fixed s our exclusions ensure `(f,B)=1`, and `(f,4s)=1` is necessary. Counting this single class modulo f within each v progression costs `≤2/f` in relative mass, even at the upper endpoint. Now use (5). Thus for a surviving b and favorable s we may choose a squarefree `g|D` with `−4pg` a unit square at every prime of n, hence modulo n. The sole remaining parity is correct since `(−p/n)=−χ(n)=1`.

COVER §§1–2 applies with `ρ=.9, γ=.60` to these g, including the inverse multiplier `D₀^{−1}`. More explicitly, on each progression for b take any list of `⌊.9w⌋` exact 𝓜-primes of n. The CRT classes used for the shifts in COVER (2) are modulo their product squared, a unit at B. Thus the independent uniform nonzero grid law for the shifts holds in the complete model at cost at most the reciprocal of the product; total rounding is `p^{−.05+o(1)}` as above. Summing the failure bound `O(L^{−30})` of COVER §1 over the lists (reciprocal sum `≤L^{1+o(1)}`), the `2^{⌈10w⌉}` choices of g and the s gives negligible relative mass. No dependence of g on the actual signs is excluded here. Since `(D₀,n)=1` and

    D₀ n L^{−.60} ≤ 8X L^{−.14}<Y,

the desired c exists by COVER §3. Take `G=g, u=(bs/g)c`, giving `x₂=bs V′`, `nV′=p+(bs/g)c²`, `(V′,c)=1`; the lock is checked in §5. By (6), at least `|Ω| L^{−.24}` distinct b still work.

Choose one pair `(s,c)` for each such b. For a fixed c and g, n divides `c²+4pg`; each n leaves at most `L^.45` choices of s, then b is fixed. COSINE §4 (7) gives

    ∑_{c≤2X} τ(c²+4pg)² ≪ X L^{C_*}

for some absolute constant, uniformly here. Only squarefreeness, `g=p^{o(1)}` and the root bounds there are used, not the lower cutoff on primes of g. Thus any set E of c supports at most `L^{O(1)} (|E| X)^{1/2}` of the chosen b by Cauchy, summing over `2^{⌈10w⌉}` coefficients. Since `|Ω|≥ X exp(−170000 w(log w)²)`, the bound (4) follows. ∎

## 7. A second determinant variant: a distinguished large signed prime

Write `λ(r)=(−p/r)` on odd primes r. At the parameters of §2 the following variant of (2) holds:

* `M,N′≥x^{1/(2w²)}` instead of `x^{1/6}`;
* replace `χ(a)` by `ξ(a)=∏_{r|a} ξ(r)` with arbitrary `|ξ(r)|≤1`;
* β is supported on primes in an interval and one class modulo `d≤U⁴`, and there equals `λ(k)k^{−σ+iτ}`, `0≤σ≤1, |τ|≤x⁵`.

In particular the small bands may be restricted to split primes, with the **cancellation** coming from a different prime.

**Proof.** In §§2.1–2.2, `k>Z` automatically since `log x/(2w²)>l^.95`. As in Hughes p. 31 use random independent unimodular coefficients of mean `ξ(r)` to reduce the coprime part of (8.1) to the same bounds on the endpoints (8.3). The root box error in Lemma 35 now has power saving `x^{−1/(200w²)}`. The logarithm of the total absolute path mass is `o(l/w²)` by the explicit bound in §2.2, and the same is true of the number of boundary pieces in log, log of derivative bounds and log joint modulus. Use cube side `x^{−1/(2000w²)}`; the new error `≪x^{−1/(3000w²)}` after summation is still negligible against `U^{−1900R}`. The slope-interval count and all other minor-arc estimates persist.

In §2.3 use the following changes to (8.13), adapting CORREL §6. For fixed H and the normalized band sum there,

    meas{t∈[−x²,x²]: |B_λ(t)|>U^{−H}} ≤ exp(o(l/w²)),                 (7)

where the subscript here denotes arc frequency as in Hughes. Indeed take `j=⌊log(x²)/log(4Y)⌋` with Y the band product scale. The mean-value bound for its j-th power and Markov give

    ≪ x² U^{2Hj} (j!)^K (exp(O(K))/Y)^j.

Each ordered product has at most `(j!)^K` representations (match primes in each band); individual coefficients before raising to j are `≪exp(O(K))/Y`. Since `log Y≫l^.05`, `log Y≤l^.07`, `j≪l^.95`, the displayed bound is as claimed. But for the large prime sum, in `|t|≤x²` the normalized `N_β(t)` of (8.13) now satisfies

    |N_β(t)| ≤ (N′)^{−1/4} l^{O(1)} ≤ exp(−l/(10w²)).

Project the residue condition by characters mod d on units; the projected λ twist, including the rational-arc character mod q, stays nonprincipal at p since `4dq<p`. Use CORREL §2.2's GRH prime estimate up to height `2x⁵` and partial summation for the real power. This also applies to the conjugate copy. In the central frequency box of §2.3, the integral of `|Q₁(t)|²` over t from (8.13) is `≪_A U^{−A}/s₀` for any fixed A: on the set (7) use the large-prime saving, `B_λ≪1` and `|M_α^{(s₀)}|≪1/s₀`, and outside it use (8.14) with `U^{−2H}` for H sufficiently large. The other copy has the same bound on the corresponding translated interval. Cauchy in t and the unchanged tail treatment give the claim. ∎

## 8. Labels splitting at every prime

Here use again `p^.049≤X≤p^.051`, `n_s=4bs−1` on `X<b<2X`, with Y reserved for an output scale below. Use **all** integer `1≤s≤J′`. There are two ranges:

* (i) `J′=L^σ`, `0<σ<1` fixed. Use the fixed partition and prime range 𝓜 of §5, now allowing any fixed positive block widths `h_i` summing to `1−η`, with `0<η≤.001`. Prescribe exactly `⌊ρ_i h_i w⌋` distinct factors of n in each block, with fixed `.5≤ρ_i≤1`. Put

      a = η+∑ h_i (1−ρ_i+ρ_i log ρ_i+ρ_i log 2).

* (ii) `J′=exp(A w(log w)²)` for any fixed `A>0`. No profile prescribed.

**All-split theorem.** In (i) the exceptional proportion is at most `L^{−σ+a+o(1)}`; in (ii) it is `≪(J′)^{−δ/2}` for an absolute `δ>0` fixed below. Except on this set, b has at least `J′ L^{−a−o(1)}` distinct multipliers in (i) and `(J′)^{1/2}` in (ii) with **every prime of `n_s` split for `−p`**, and satisfying the profile in (i). In particular `χ(n_s)=−1`. This is a fixed-p assertion, not a simultaneous limit over σ. The `ρ_i log 2` really is charged.

### 8.1. The weights

Use K and the bands of §1 at X, and put `Z₀=X^{1/w²}`. Let `z=J′` in (i) and `z=(J′)^δ` in (ii), with δ small enough for the positive dimension-one lower fundamental lemma at level `(J′)^{1/2}` and cutoff `(J′)^δ`. Require n to have no primes through z; call this factor `I(n)`. Impose the following tests above z:

1. In each band exactly one prime occurs, to exponent one, split for `−p`.
2. In (i), outside the bands in 𝓜 impose the counts of (i) **less the number of bands assigned to each block**, all hits split. If a band crosses a block boundary, require its one prime in the subinterval of larger reciprocal mass and assign it to that block. For large p no band crosses two boundaries, and all are in 𝓜. Require no other prime `≤Z₀` above z. In (ii) require no prime in `(z,Z₀]` outside the bands.
3. Multiply the indicator by the number of unordered pairs of **distinct** prime divisors in `Q=(X^.18,X^.19]`. This number is bounded by an absolute constant.

Call the product of these three tests M(n) (zero on failure). Put

    W₀(n)=I(n) M(n),      R₀(n)=∏_{r|n prime, r>Z₀}(1+λ(r)),
    W₁(n)=W₀(n) R₀(n),    E(n)=W₁(n)−W₀(n).

Then `W₁≥0`, and `W₁>0` gives all desired conclusions. We first prove the **signed** estimate for distinct s,u:

    ∑_{X<b<2X} E(n_s) E(n_u) ≪ X U^{−20}.                             (8)

It is crucial that `R₀` has constant term 1 on **every** rough cofactor; using only its support indicator would not have this property.

### 8.2. Extracting one prime and leaving the other cofactor free

Uniformly for `s≤J′` and any fixed integer `j≥1`, `∑_b τ(n_s)^j≪_j X L^{C_j}` for some fixed `C_j`. Indeed `τ^j≤τ_{2^j}` by the divisor convolution inequality on prime powers (a tuple of j exponents from `[0,e]` determines a nested chain of e binary patterns by thresholds, hence a weak composition of e into `2^j` parts). In the ordered factorizations omit a largest factor; the remaining product d is `≤(8XJ′)^{1−1/2^j}<X`. Multiples require one class modulo d or are impossible. Sum `O(X/d)` over the remaining factors by the harmonic series. The same bounds hold with one more fixed τ power as needed.

On integers n with no squared prime above `Z₀` we have

    R₀(n)−1 = ∑_{k|n prime, k>Z₀} λ(k) C(n/k),
    C(t) = ∑_{d|t squarefree, P⁻(d)>Z₀} λ(d)/(1+ω(d)),

where 1 is included and λ is extended multiplicatively. Each nonempty subset of the large primes gets one share per possible distinguished prime k. Using this expansion on the s side costs negligible error in (8) even if kept on the rare squares: their count for fixed s is `≪ XJ′/Z₀` by counting all numbers through `8XJ′`; both sides of the expansion are bounded by `O(τ(n)^2)`. Use Cauchy and the preceding moments. We may also truncate `C(t)` and the factor `R₀(n_u)−1` at absolute value `U^5` (zero above it). Indeed either truncation requires `τ(n_s)` or `τ(n_u)` above `U⁵/2`; the same moment bounds with e.g. 40 extra powers give `O(X U^{−30})` error by Cauchy. These truncations depend only on the indicated cofactors once the band primes at `n_u` have been removed.

Now set `mk=u n_s`, `mk+(u−s)=s n_u=ah` as in §3. Choose the distinguished prime k, of size `>Z₀`, and split k into one class modulo `4su` at a time and inside or outside Q. The α coefficient on m contains `C(m/u)` and all `I M` tests for `n_s`: for the Q-pair count add the number of Q-primes of `m/u` if k is in Q, to count the pairs containing k. Repetition of k would be one of the already treated large squares. In particular some Q-prime divides `m/u` whenever this coefficient is used. The large-prime coefficient is `λ(k)` with those interval and progression restrictions, up to the Perron factor of §3. On the other side take the product ξ of the split and allowed-subinterval indicators on band primes of a. Require `s|h`, no band prime in `h/s`, and put all other `I M` tests and the truncated `R₀−1` on `h/s`. Every tested prime of a exceeds the multipliers, and the bands are below `Z₀`; so this factorization is exact. The two coefficients on m and h cost `O(U^{10})` together. The dyads satisfy `x≍Xsu`, one side at least `X^.18/2` and the other at least `Z₀/2`, giving §7's length hypotheses. Use §3's Perron separation (the sharp-cut error may now be multiplied by `O(U^{10})`) and §7. This proves (8).

### 8.3. Unsigned availability, keeping the small sieve

Let `m₀` be the model expectation of M for one integer under independent divisibility with the prime-square law on the bands. In (i) it is `L^{−a+o(1)}`. Indeed the no-hit product through `Z₀` above z gives `L^{−1+o(1)}`; the selected split primes in each block have reciprocal mass `(h_i/2+o(1))w` by GRH and Mertens since the lower endpoint is `L²⁰` and `K=o(w)`. Use the elementary symmetric sums for `⌊ρ_i h_i w⌋−O(K)` distinct choices, with negligible collision cost by the lower cutoff. Stirling gives the stated exponent. Each separate band contributes a factor bounded above and below by positive constants after the no-hit product by the same prime estimate (including the larger half at a boundary). The Q-pair mean is asymptotic to `log(.19/.18)²/2`. In (ii), the corresponding mean is `L^{−1+o(1)}` since `log z=L^{o(1)}` and only the bands and Q are selected.

For uniform b put `I_s=I(n_s)`, `M_s=M(n_s)`. We have

    𝔼(∑_{s≤J′} I_s(M_s−m₀))²
        ≪ J′ m₀ + (J′)² m₀² (1+log J′)/z + (J′)² U^{−20}.            (9)

Here are details on the relative error, useful when `m₀` tends to zero. First transfer each expanded moment, including the I factors, to the joint uniform-digit model as in §3. Divisibility is impossible if a tested prime divides its multiplier. Otherwise in the joint model the two classes may coincide for a prime dividing `s−u`. The subset-inversion tail bound still applies: take the union of **hit primes** in the two lists, of expected size `≤3w` and independent across primes, counting a shared hit only once. If using positions (label, prime) for inversion, the number H of successful positions is at most twice that union size T. For example `binom(H,r)≤2^r binom(T+r,r)` alone is not useful for small T; instead bound the inversion error by `O(3^H)1_{H≥r}≤O(9^T)1_{T≥r/2}`. A summable majorant on both the integer interval and the model is obtained directly from the truncated error bound `O((1+3^r)binom(H,r))` by

    binom(H,r) ≤ ∑_{j=⌈r/2⌉}^r 3^j binom(T,j).

Indeed each selected prime can appear in three nonempty patterns. The expectations of the latter binomials are `≤(3w)^j/j!` in the model and transfer termwise, since the union condition at a prime is at most two classes. This saves `U^{−20}` for `r=⌈w^{3/2}⌉`. Squares in the bands are negligible as in §3. The four possible Q-primes now cost at most `X^.76` terms instead of `X^.38`; the Q-counts are bounded on the interval and the expanded pair products have bounded model expectation independently of the smaller primes. All rounding errors are still power-small.

In this model the I factors are independent of all the M factors. Compare the latter first away from the exceptional primes `r>z` dividing `su(s−u)`. At each ordinary prime the joint hit classes are disjoint. Relative to the independent copies, the no-hit ratio is `1+O(1/r²)` and a single-hit ratio `1+O(1/r)`. Deleted double hits have independent probability `1/r²`. To see that the aggregate error is **relative to `m₀²`**, conditional on the specified counts in a block the probability of selecting any prime r is `O(1/r)`: its weight is at most `1/(r−1)` and the chosen order is O(w) against mass `≫w`, by the same symmetric-sum and collision estimate used to evaluate the mean. This holds also on a band (order one, mass `≫1`), with zero probability on forbidden primes. Thus deleted double hits cost relatively `O(∑_{r>z}r^{−2})`; the ratios for at most `O(w)` selected primes change by `O(w/z)` uniformly, or `O(1/z)` in mean by the marginal estimate. At exceptional primes there are `O(log J′)` locations; they lie below the bands, and for (i) below 𝓜, for (ii) below the bands and all forbidden. Thus only no-hit probabilities occur there, costing relative `O((1+log J′)/z)` in the one- and two-label means. The Q factors have bounded nonvanishing means and comparison error `O(∑_{r∈Q}r^{−2})` by expanding the pair counts, since all Q-primes exceed `J′`. This proves the off-diagonal bound. For the diagonal use bounded M and the one-label estimate. This proves (9).

For the remaining quantity `∑ I_s` we need a lower bound. In (ii) it is `≫J′/log J′` for **each** b: sift `s≤J′` to exclude one class at each odd prime through z not dividing b. Counts at squarefree moduli have error at most 1; the dimension-one lower fundamental lemma at the chosen level and Mertens give the claim. The same argument applies in (i) through `(J′)^δ`. In (i) fix the digits of b there. Under independent uniform digits at the remaining primes up to `z=J′`, each surviving s has probability `≫_δ 1` to persist by Mertens. Changing one digit at r changes the count by at most `2(J′/r+1)`. The sum of their squares is `O((J′)^{2−δ})`, so the bounded differences inequality proves `∑ I_s ≫ J′/log J′` except with probability `≪exp(−c(J′)^δ/(log J′)²)`. This transfers with power-small error by the entire period, `exp(O(J′))=X^{o(1)}` since `σ<1`.

### 8.4. Combining the estimates

For the diagonal in (8), `𝔼 E(n_s)²≤m₀ L^{o(1)}`. In fact, off mass saving every fixed log power, `ω_{>Z₀}(n_s)=o(w)` uniformly in the per-s bound: use the `⌊w/√(log w)⌋` smallest of at least four times that many distinct large factors. Their product is below `X^.3`, so the union bound of CORREL §5 applies, with `O(log w)` reciprocal mass on `(Z₀,X^.3]`. On the exceptional set use Cauchy and §8.2's divisor moments. Elsewhere `R₀≤L^{o(1)}`, and the first moment of `W₀` is `O(m₀)` by §8.3.

Now (8) and this diagonal bound majorize `𝔼(∑ E(n_s))²` by `J′ m₀ L^{o(1)}+(J′)² U^{−20}`. Apply Chebyshev here and in (9) at a small fixed multiple of `J′ m₀/log J′`. Outside the stated exceptional proportion, `∑ W₁(n_s)≫J′ m₀/log J′`. To pass to a count of **distinct** multipliers one must control large `R₀`, especially in (ii). In (i) remove the preceding large-factor exception for all s, still negligible, so each weight is `≤L^{o(1)}`. In (ii) the number of large factors need not be `o(w)` on the sparse set under consideration. There discard all b with some `τ(n_s)>(J′)^{1/4}` at cost `O((J′)^{−2})` by §8.2's 16th moment and a union bound. The remaining weights are `≪(J′)^{1/4}`, proving the weaker stated count in (ii). ∎

## 9. Paying the second output into a further lift

At each sufficiently large p, all but an `o(1)` fraction of the **distinct** c given by §4 in the chosen class admit at least `exp(w(log w)²)` distinct multipliers j, `1≤j≤exp(A w(log w)²)`, with `(4cj−1|p)=−1` and such that a Type II lift at the complementary label `N=4cj−1` gives exact credit `cj` and unrestricted minimum debt `d<2cj` at its direct level. Here A is absolute. The guarantee `d/c<2j` **need not be a decrease**.

Indeed take `A>4·10⁶/δ` fixed and apply §8(ii) with input scale Y of §4. The number of exceptions is negligible by (4). Since every prime of N splits, lift the roots to N and take `0<d<N/2` satisfying `d²≡−4p mod N`. Use `G=1, u=cj d, k=(p+4u²)/N`; the same identity and lock as in §§5–6 apply since `j=p^{o(1)}`. If `d=1` minimality is automatic. This forces a compatible bit **after** the two strict drops despite the concentration; controlling the root relative to c rather than N is a separate issue. ∎

## 10. A net fall over three whole transfers

We now use §8(i) and **not** the bank or overshoot of §§4–6,9. Use the hard primes, direct lifts and minima of §4 with

    X=p^.05,     Y=X L^.218,     Z=X L^.385,     ℓ=log 2.

**Net theorem.** For sufficiently large p there are four different direct levels with Type II lifts attaining the unrestricted minima with respective (credit, debt)

    (1,H) → (H,b) → (bs,c) → (cj,d),                                (10)
    8 X L^.390 < H < 17 X L^.390,     X<b<2X,   Y<c<2Y,   Z<d<2Z,
    s≤L^.6632,    j≤L^.86.

Every transfer credits the entire preceding debt. The **debt** ratios satisfy `H/b>4 L^.390`, `c/b>L^.218/2`, `d/c>L^.167/2`, yet `H/d>4 L^.005`. The **prices** (coefficient times root) are `H, Hb, bs c, cj d`; in particular the last two are above b, not successive reductions of the price. All debts after the fall stay above b. No claim is made about starting with an arbitrary H, retaining old credit cumulatively, compactness or iteration of this block. In particular the ability to prepare the small b from a much larger H is crucial; it is **not** a mechanism for lowering the smallest encountered debt again.

### 10.1. The first fall with little unweighted loss

Write `D(z)=1−z+z log z`, continuous at zero, `η=10^{−7}, τ=1−η`, `𝓜=[L²⁰,exp(L^τ)]`. Partition `[0,τ]` on the scale `(log log r)/w` into six consecutive bands of widths `τ l_i`, then each into any fixed positive fine widths `h_i′≤10^{−7}`. The six relative widths and launch parameters are

    l = (.161217, .252100, .277382, .191365, .089890, .028046),
    α = (.360,    .468,    .576,    .684,    .792,    .900).

With these profiles there are at least `X L^{−.144}` distinct b in `(X,2X)` with the first two locks of (10), `G=1` at both, `t` as in DENSE, `m=4H−1=Pq` dividing `F(b)=b²+4p`, `32X L^.390 < m ≤64X L^.390`. Here q is prime and P squarefree supported on 𝓜 with `⌊α_i h′ w⌋` primes in each fine block of width `h′` in band i.

**Extension and constants.** Apply DENSE §4 at `B=1` with growth factor `L^.390` and its matching profiled maximum-dyad weight. Its proof works for these α below .5: all widths and α remain fixed positive, the distinct-prime harmonic sums are evaluated by the same Stirling formula, and the interval argument uses only the total number of orientations, with `ℓ τ∑ l_i α_i>.39032`. The incoming normalized weight is at least `L^{−A+o(1)}`, `A=η+τ∑ l_i D(α_i)<.130890`. The two levels are `(p+4H²)/t` and `(p+4H² b²)/m`.

For the weight conversion use COUNT §4 with the following replacement constants. FLIP §3.1 applies with tolerance `10^{−6}` and exceptional unweighted mass `O(L^{−100})` also when α is .36 or .468: as in COUNT §4, the number of row choices at a block of n hits is `binom(n,⌊α_i h′ w⌋)`, with no lower bound on α needed for the projection or pivot arguments. On profiles of the distinct factors of F outside negligible weighted cost write `t_i′` for the hit count divided by `h_i′w` in a fine block and `I=∑ h_i′ D(t_i′)`. The unweighted mass is `≤L^{−I+o(1)}` (COUNT §2), and the weight exponent is at most `10^{−6}+Δ+o(1)`, with

    Δ = max over prefixes of ∑ h′ [H_α(max(t′,α))−1],
    H_α(t)=t log t−α log α−(t−α)log(t−α).

Here α is taken separately for each summand. Rounding costs `o(1)` in exponents, as everywhere below on bounded retained profiles. The discarded mass and `L^{o(1)}` number of profiles are justified by the same `100w` cutoff and second moment as in COUNT §2.

For a maximizing prefix ending within band k (use 1 also for the empty prefix), take the row k in the following table. It gives lower bounds `c_{ki}` for `D(α_i)+D(t−α_i)−q_k D(t)` on `t≥α_i` for `i≤k`, in order:

    k    q_k       lower bounds
    1   .91528      0
    2   .73674      .158371, 0
    3   .47918      .226004, .102851, 0
    4   .24044      .254789, .148375, .064977, 0
    5   .08662      .266783, .167781, .093212, .038352, 0
    6   .01603      .271260, .175102, .103965, .053079, .019205, 0

For reproducibility, the functions are strictly convex with derivative `log(t−α_i)−q_k log t`. Tangent points in the same order are

    3.542661
    2.067908  2.336961
    1.620115  1.789673  1.954748
    1.454214  1.585130  1.714385  1.842244
    1.388862  1.503983  1.618595  1.732769  1.846563
    1.365000  1.474241  1.583394  1.692470  1.801480  1.910431

The derivatives are below `10^{−6}` in absolute value there, bracketing zero at distances `.0001` on either side. Values exceed the listed bounds by `>10^{−8}`. All numerical inequalities here and below can be checked by `log y=2∑ z^{2i+1}/(2i+1)`, `z=(y−1)/(y+1)`, using 60 terms and the geometric tail after reducing by powers of two to `[1,2]`.

Since `H_α(t)−1=D(t)−D(α)−D(t−α)`, this gives `Δ≤(1−q_k)I−τ∑_{i<k} l_i c_{ki}+o(1)`. A set of mass `≤L^{−.144}` therefore costs in weight at most `L^{−A−.00001}` for large p: interpolate the mass with the profile bound using weight `q_k` on `.144`; in all six rows `.144 q_k+τ∑_{i<k} l_i c_{ki}>A+.000014`. This proves the claimed supply.

## 11. Paying b on a controlled rise

Set `ρ=.643`, `S=L^.6632`. Use §8(i) with this constant profile in every fine block of §10.1. The cost there is

    a=η+τ(D(ρ)+ρℓ)<.518739.

So outside an exceptional proportion `≤L^{−.14446+o(1)}`, each b has at least `L^{.14446−o(1)}` all-split choices of `n=4bs−1` with the profile. We use only those choices counted with positive weight in §8: all primes dividing n up to `Z₀=X^{1/w²}` are in 𝓜. Discard b with a square of any prime `≥L²⁰` dividing some such label by counting all integers through `8XS`, costing `O(XS/L²⁰)` for the union of possible n, even charging a further S per n for choices of s. Also discard COVER §2's exceptional set with `A=30,K=2` there, using any fixed orientation-count parameter just below `τρ`, say `.64299`, and exponent `.44545<.64299ℓ`. We have enough exact 𝓜-primes since the partition is fixed. COVER permits a root

    n | c²+4p,       Y<c<2Y

since `n L^{−.44545}≤8X L^.21775<Y`. If the interval exceeds the period or crosses its boundary, use the full-circle statement and lift periodically. By §10.1 we get at least `X L^.00043` pairs `(b,s)` of this kind. Fix just one c for each.

**Preimages.** Normalize c counts by Y; write W(c) for FLIP's profiled maximum dyad count on `F(c)=c²+4p` at profile ρ in every fine block. The following comparison is the reason for insisting on *every* prime splitting. After discards costing `o(X)` pairs, every set E of c receives at most

    L^{o(1)} ∑_{c∈E} W(c)                                               (11)

pairs. First, as in THIRD §3, each n has only `L^{o(1)}` possible s outside a negligible set. Indeed with `r=⌊w/√(log w)⌋`, the n through `8XS` with `n+1` divisible by r distinct primes `≤L` cost less than `X L^{−10}` by summing reciprocal products, as the primes have total reciprocal mass `O(log w)` and `L^r=X^{o(1)}`. Even charging S each is harmless. Otherwise the exponents of s have sum `≤w/ℓ` on fewer than r positions, giving at most `binom(r+⌊w/ℓ⌋,r)=L^{o(1)}` choices.

Next, except on a set of c saving every log power, `F(c)` has at most `O(r)` distinct factors above `Z₀`. If there are `100r` of them, the smallest r have product `≤F(c)^{1/100}<X^.3` since `F(c)≤X²²`. Each such squarefree product costs at most `O(2^r/product)` in normalized mass by the quadratic root bound, so the total is `≪(O(log w))^r/r!` by Mertens. This negligible set can be discarded even counting all its `S τ(F(c))` preimages, by Cauchy and COSINE §4 (7) (the same proof through `2Y`, since `F(c)≤Y²²`). The squarefree part of n outside 𝓜 thus has `L^{o(1)}` choices, and n is squarefree already. For each such choice the profiled part divides F and lies in `O(log L)` dyads since `X<n≤8XS`; each n,s fixes b. This proves (11).

Discard also the ordinary profile and weight exceptions of COUNT §§2–3 at c, now using the F-only FLIP moment with `.643` and tolerance `10^{−6}`; cost in normalized W-mass `O(L^{−1})`, negligible by (11). The replacement of X by Y in CRT counts changes only the power-small rounding, and the reciprocal masses and all profiles still use L. Record `v=ω_𝓜(c)/w` and the fine-block profile of F, with I and Δ as in §10.1 but using `.643`. For each such profile we have

    unweighted mass ≤ L^{−D(v)−I+η+o(1)},      W≤L^{Δ+.000001+o(1)},
    Δ ≤ (2.1/3.1) I+o(1).                                             (12)

The first assertion is COUNT §2 using `D_τ(v)≥D(v)−η`. For the last, `D(ρ)+D(t−ρ)−D(t)/3.1>.00011` for `t≥ρ` by convexity as in §10.1 (tangent at `1.865873`, derivative of absolute value `<.000001`, zero bracketed within `.0001`).

By (11) and the pair count, some single retained profile holds normalized W-mass `≥L^{−.2176}` on actual c. Thus its **unweighted** mass on actual c is at least `L^{−.2177−Δ}`, and (12) gives

    μ=.218−I+Δ,             D(v)≤μ,         0≤μ≤.218.                   (13)

For the upper endpoint, if there is an `o(1)` excess in (12), it can be dropped here: with the definition via `max(t′,ρ)` we have either `Δ=0` or a prefix of positive fixed width and the strict `.00011` margin there absorbs the `o(1)` rounding loss. This proves (13).

## 12. A second controlled rise leaves a net fall

The final coefficient can now vary: there is no further density transfer through it. Choose the next orientation parameter by the following rule. For `0≤μ≤D(.5)`, let `r₀∈[.5,1]` solve `D(r₀)=μ`. For `D(.5)≤μ≤.218` let `r₀=(.5−μ)/ℓ`. Then

    r₀ ≤ v+(D(v)−μ)/ℓ,       D(r₀)−r₀ℓ ≤ 2.1μ−.512.                 (14)

Indeed `vℓ+D(v)` is minimized at .5, or at the smaller root of `D(v)=μ` when constrained above .5 by (13). On the first interval the second inequality reduces to `1.1 D(r₀)+r₀ℓ≥.512`; its minimum is `1.1(1−2^{−1/1.1})>.514`. On the second interval `D(r₀)−r₀ℓ−2.1μ` is convex, and at the upper endpoint is `<−.5125`; the shared endpoint was covered by the first interval. Take `r` by rounding `r₀−.0002` down to the nearest `.0001`. Thus `.406<r≤.9998` and

    D(v)+I+(v−r)ℓ ≥ .218+Δ+.00013,
    .218+Δ+D(r)−rℓ < .1645.                                         (15)

For the latter use (14) with rounding loss `<.0005` by `|log(r/2)|<1.6`, then `3.1Δ−2.1I≤0` as in (13). This is the numerical margin for the third transfer; charging W by a global worst-case exponent without retaining I would lose it.

Take `J′=L^{.166+rℓ}`. Apply CORREL §§1,5 with the exact-profile variant (4b) at this r: among the integer multipliers `1≤j≤J′`, except at relative mass `≤L^{−.166−rℓ+D(r)+o(1)}` of all c, there are `≥J′ L^{−D(r)−.00001}` with

    N=4cj−1,     χ(N)=−1,      ω_𝓜(N)=⌊rw⌋.

Use CORREL's `A=B=1` so its `P₀` starts at `L¹⁹`, **not** the higher cutoff of §1 here. Require exactly `⌊rw⌋−K` prime divisors from its `P₀∩𝓜` (fixed K bands in 𝓜), without restricting other primes of its `P₀`. The independent cost exponent is `D_τ(r)≤D(r)+.000001` by Stirling. Use the proof of its profile theorem with `(log Y)^.05/2` as band start. Its CRT and deterministic estimates are unchanged at Y: `Y=p^{.05+o(1)}`, `log Y∼.05L`, all lengths and conductor inequalities have the same fixed slack. This argument uses only finitely many r. By (15) the exceptions are negligible at the unweighted mass of the selected profile. Remove the exceptions of COVER §2 (`A=30,K=2` there, `γ=rℓ−.0002`), and c with some j producing a square of a 𝓜-prime in N or a common 𝓜-prime of F and N. The latter two cost `O(L^{−17})` by CRT, since a common prime divides `1+64p j²` as in COSINE §3. These removals are harmless: (12)–(13) imply `I≤.676` and `Δ≤.458`.

On the retained profile, for each fixed j the unweighted mass with the prescribed count but insufficient sign rank from the 𝓜-primes of c is at most

    L^{−D(v)−I−D(r)−(v−r)ℓ+3η+o(1)}.                                (16)

This is the unweighted calculation of COSINE §3 (6), with **all** of 𝓜 used for columns. Explicitly, a nonsquare obstruction `1<f≤√N`, `f|N` forces `(l/f)=1` on every column prime l. The full F profile is retained; the simultaneous hit lists for c, F and N off f have total union mass `3τ w+o(w)` and the c-list must use the positive half of its `τ w+o(w)` mass, by GRH for `(·/f)`. As in DUAL §3, summing `1/f` for these classes and convolving the `ω_𝓜(f)` hits with the remaining N-list costs `L^{η+o(1)}2^{⌊rw⌋}`. With exact c and F profiles this gives (16) using `D_τ(v),D_τ(r)≥D(v)−η,D(r)−η` respectively. The Bonferroni and rounding estimates are unchanged since the extra modulus is at most `p^{.025+o(1)}`. No columns are deleted. Summing (16) over j and dividing by the available count costs `o(L^{−.2177−Δ})` by (15). Thus an actual c has a compatible j.

Choose a squarefree `g|c` from these columns with `−4pg` square modulo N by DUAL §1. COVER now gives `d∈(Z,2Z)` with `N|d²+4pg` since `N L^{−γ}≤8Y L^.1662<Z`, again lifting the circle periodically as needed. For the last two locks of (10) the levels are

    (p+4b²s²c²)/n,        (p+4(cj)²d²/g)/N.

Take respectively `(G,u)=(1,bs c),(g,(cj/g)d)`. These are exactly the elementary credit and debt identities of §6. All four levels satisfy the bounds checked in §5, since all multiplier and scale changes are log powers. Thus the four debts really are the unrestricted minima; their distinct sizes force distinct levels. This completes (10). ∎
