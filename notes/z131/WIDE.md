# WIDE — wider progressions in the marked sign estimate

## §0

Result: At a fixed sufficiently large prime p the profiled two-shift estimate works **relative to an arbitrary progression** of modulus up to `exp((log₂p)^{5/4})`, with multipliers also that large. The proof uses a growing number of marks. Its diagonal cost for sign exceptions is still the reciprocal of the expected marked count.

Label: PROVED relative to Hughes [arXiv:2612.15815v1](https://arxiv.org/abs/2612.15815), *Two-point Chowla and multiplicative functions at shifted primes*, §§4–9 (unrefereed), **as adapted below** from [CORREL](CORREL.md) §§2–4 `48288297a`, including Dirichlet GRH (external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed), Dirichlet polynomial mean value, Mertens, CRT and the elementary moment and Fourier inputs there. No formal check of the adaptation or effective onset. For review: local Hughes `h.pdf` and `h.txt` in `/home/pasky/projects/math/erdos-straus-claude/.pi/side-agents/campaign-z131/`, PDF SHA-256 `a30be129bd79ce346a8f570bc9ee379bd5770c707cb1b65cec4af2ccf64c5bda`.

Scope: Not polynomial moduli, unmarked two-shift cancellation, a third strict drop or ES. No estimate on an arbitrary subset of a progression beyond charging **all** the exceptional elements to that subset.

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
