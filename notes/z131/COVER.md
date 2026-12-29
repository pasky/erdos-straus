# COVER — spacing near the entropy limit of the chosen CRT orientations

## §0

Result: For almost all b in §2 at **fixed p**, `L=log p`, simultaneously for every locally compatible correction from the medium primes of b, the roots have no gap larger than `n L^(−γ)` if at least `⌊ρ log L⌋` medium primes divide `n=4bs−1` to exponent one and `γ<ρ log 2`. The possibility of choosing the correction *after* observing the signs costs no exponent.

Label: PROVED by elementary probability, finite sums, Cauchy–Davenport (only the circle sumset consequence, derived below), Mertens, CRT and [CHARGE](../z129/CHARGE.md) §3 for the exact debt conclusion. No GRH used anywhere in this note. Applies to a favorable compatible sign, does not force the sign.

Scope: Arbitrary **log-power** savings for failure of the implication, not for failure of the hypothesis. The count of medium prime factors has typical scale `(1−η)w` (or `w` at the larger endpoint) by the first two moments using CRT and Mertens; this does not put every b above a fixed threshold, or guarantee compatibility for any fixed g. The entropy threshold concerns using just m binary orientations at a fixed translate (`2^m` points), not all `2^ω(n)` roots; no converse for those, no Poisson spacings, no count at one prescribed integer. Does not attain debt 1 or imply ES.

Review: Independent Opus [A](../../data/z131/xreview/REVIEW_COVER_OPUS.md) `2708dcfcf` and [B](../../data/z131/xreview/REVIEW_COVER_OPUSB.md) `f7b6a218c`, ACCEPT-WITH-FIXES at `d0f247406`. Both checked §§1–3 by hand; A checked 300 small root sets and 20,000 parity examples, B checked 422 CRT flips and 80 toy minima. Not an asymptotic replay or priority check; wording and explicit inverse-multiplier scope clarified after review.

Triage: NULL for STATUS (pointwise partial transfer input).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|If p were an odd square coprime to n, reciprocity gives `(g/n)=1` for `g` dividing b (also for 2 since then `n≡7 mod 8`); thus `(−4pg/n)=−1` rules out the required roots.|
|F2 numerator eight|The label 4bs−1 and the square 4 are used for lifting; no extra even-factor requirement or prediction at 131,241.|
|F3 composites|Primality in gcd and lock; no prediction at 4545.|
|F4 restricted|Not even an integral triple, no restricted prediction at 409,2521,3361.|

All sampling is auxiliary at a single p, including near squares. No estimate here forces a divisor tied to the last payment. A combination with sign supply requires controlling the exceptional set at the weight of the actual arrivals.

## 1. Random shifts

Let `L→∞, w=log L`, and fix `ρ>0, 0<γ<ρ log 2`. Write `m=⌊ρw⌋` and let independent circle variables `U_i` be uniform on the **nonzero** fractions of respective prime denominators `r_i>L^C`, where `C>2ρ log 2+γ+2`. For each fixed `A>0` and all large L, except with probability `O_A(L^(−A))`, the subset sums of these m variables, taken modulo 1, meet every open arc of length `L^(−γ)`. Constants may depend on fixed parameters. This conclusion needs no cancellation between the individual Fourier coefficients of the subset sums.

**Near-period bound.** For a finite union E of closed arcs of measure u in the circle put `d(y)=|(E+y)∖E|`. The function d is continuous, symmetric, subadditive (half a symmetric difference), and its mean is `u(1−u)`. If `δ≤u≤1−δ`, `0<δ<1/2`, the open set `{d<ε}` has measure `≤1/k` whenever `kε<δ(1−δ)`. Indeed the k-fold sumset cannot cover the circle by subadditivity. For completeness, if an open set has measure `>1/k`, take a finite union of open subintervals inside it of measure `>1/k`. On a sufficiently fine prime grid this union contains more than `(r−1)/k+1` grid points, r the prime order, even after contracting the subintervals slightly. Iterated Cauchy–Davenport covers that grid, and the spare margins fill the circle. Moreover if E has at most Q component intervals, d is piecewise linear with `O(1+Q²)` pieces (breakpoints are endpoint differences). Thus the same probability upper bound holds for a nonzero grid of prime order r with error `O((1+Q²)/r)`.

**Growth proof.** Begin with the closed interval `[0,L^(−γ)/4]` and at step i replace E by `E ∪ (E+U_i)`. Then `Q≤2^m`, including at intermediate steps. Thus the near-period grid error is o(1) by the choice of C. Fix `0<ξ<1` so small that `γ/log(2−ξ)<ρ`. While `u<δ`, call a step successful if the new measure is at least `(2−ξ)u`. By averaging the overlap over the grid and using Markov, the conditional failure probability is

    ≤ (u+O((1+Q)/r_i))/ξ.

Indeed for fixed z in E the proportion of shifts with `z−U_i∈E` is at most `u+O((1+Q)/r_i)`. For `δ≤u≤1−δ` call a step successful if the measure increases by at least ε. Its failure probability is `≤1/k+o(1)` by the near-period bound. Both conditional failure probabilities can be made smaller than any fixed `θ>0` by choosing δ small, then k large and ε small, before taking L sufficiently large. None of these constants grows with L.

Choose a fixed `κ>0` such that `γ/log(2−ξ)+3κ<ρ`. In the first `m−⌊κw⌋` steps at most `γw/log(2−ξ)+O(1+1/ε)` successes are needed to reach `u>1−δ`, by monotonicity. Thus missing this threshold costs `≤2^m θ^{⌊κw⌋}` by iterated conditioning (specify failing positions; after reaching threshold declare every subsequent step successful). With the remaining `⌊κw⌋` independent shifts, even just the separate translates of this one large E miss a given grid point with probability at most `(2δ)^{⌊κw⌋}` by the grid bound. Test a regular grid of mesh at most `L^(−γ)/4` with `O(L^γ)` points. If they are covered, each grid point x has a subset sum σ with `0≤x−σ≤L^(−γ)/4` modulo 1, implying the open-arc conclusion. Taking θ and δ sufficiently small in terms of A and the fixed slack proves the assertion. ∎

## 2. Transfer to actual complementary labels

Let p be a large odd prime, `L=log p, w=log L, X=p^.05`. For fixed `0<η<1`, write `M=[L²⁰,exp(L^{1−η})]`; `ω_M` counts distinct primes there. We use `0<ρ≤2`, `0<γ<ρ log 2`, so C=19 suffices in §1. Fix any positive constants `A,K`. For each integer `1≤s≤L^K`, let

    X<b<2X,   n=4bs−1.

**Theorem.** Outside `O_{A,K}(X L^(−A))` integers b, the following holds for all s above (simultaneously). Suppose at least `⌊ρw⌋` distinct primes of M divide n to exponent exactly one. For **every** squarefree g supported on the M-primes of b, if `−4pg` is a unit square modulo n, the solutions of

    c² ≡ −4pg mod n                                                     (1)

meet every open subinterval of `[0,n]` of length `n L^(−γ)`. The same is true on the circle after applying any map `c ↦ j c + v mod n` with v arbitrary and j any of `±D, ±D⁻¹ mod n` for integers `1≤D≤L^K` coprime to n. The upper endpoint of M can also be taken to be `exp(L/w²)` throughout.

**Proof.** It suffices to prove arbitrary log savings for fixed s, D and choice of sign and inversion, then take a union bound; the translation costs nothing. At each r dividing n the allowed j is fixed modulo r by those choices. If D is not a unit at n the corresponding assertion is not required. Discard b with `ω_M(b)>C_A w` for a sufficiently large fixed constant (depending also on K). Indeed summing over unordered products of `u=⌊C_A w⌋` primes in M costs at most `X(w+O(1))^u/u!+p^{o(1)}` by Mertens and the interval count. Here and below all choices of `O(w)` primes, their products and any fixed powers of these products number or have size `p^{o(1)}` even at the larger endpoint.

Specify g with at most `C_A w` prime factors, and a product F of exactly m distinct primes from M dividing n just once, coprime to gs. Count b by the classes

    b≡0 mod g,     n≡0 mod F,     n/r nonzero mod r for every prime r|F.

The cost is at most `X/(gF)` plus summable `p^{o(1)}` rounding errors. In the complete CRT model modulo `gF²`, conditional on these requirements, the residues of the **integer quotients** `n/r mod r` for `r|F` are independent uniform nonzero residues. If `−4pg` is not square at some such r the assertion is vacuous. Otherwise fix one of the two opposite roots `z_r mod r` at each r. If there are roots everywhere else, choose their orientations off F arbitrarily. Keeping these other local choices fixed and switching only at F gives, up to translation, precisely the subset sums of

    U_r = [2 j z_r · inverse(n/r mod r)]_r / r                         (2)

for the fractions `[j c]_n/n` of (1). Here brackets are least nonnegative residues. This uses CRT, and is true pointwise even though the translation can depend on all the residues and on n itself. For the theorem's conclusion to fail it is therefore necessary that the shifts (2) alone fail the full-circle assertion. That event is measurable in the listed CRT classes without testing any root outside F. Its conditional probability is `O_D(L^(−D))` for arbitrary D by §1.

Finally the sum of `1/(g F)` over all choices is at most `∏_{r∈M}(1+1/r)² ≪ L²`, so taking D sufficiently large proves the theorem. No independence of the *chosen* g or F from the other signs is assumed. ∎

## 3. Exact exit

Use §2 with `p≡1 mod 4`, b outside its exceptional set, n with the stated exponent-one prime count, and g as there for which `−4pg` is a unit square modulo n. Let `1≤s≤L^α`, `0<α<γ`, `α≤K`. Then for **any** interval of length `n L^(−γ)` inside `(1,b)`, one may choose c in it with a Type II direct lift at complementary label n, of credit exactly bs and **unrestricted minimum** debt c. In particular one may take `c≍b L^(α−γ)`. More generally, to prescribe `c≡v mod D` with `(D,n)=1`, `1≤D≤L^K`, it suffices to use interval length `Dn L^(−γ)` within `(1,b)`: apply §2 with `j=D⁻¹ mod n`. Indeed write `c=v+D z` for the requested class; the scaled interval for z has length `n L^(−γ)`. Fitting the original interval requires `D<(b−1)L^γ/n`, about `L^γ/(4s)`.

Indeed put `d=bs/g, u=dc, k=(p+4gu²)/n`. Then `4bs≡1 mod n` gives integrality from (1), and `k≡3 mod 4, 0<k<p`. Also `x=(p+k)/4=bs V` with `nV=p+d c²`, hence `(V,c)=1` and `(u,x/g)=d`. Use [CHARGE](../z129/CHARGE.md) §3: `gu²≤(bs c)²≤p^(.2+o(1))`, `x/k≤p^(.05+o(1))`, `k≥p^(.95−o(1))`; both left sides of its (2) are `≤p^(.7+o(1))`. This proves the claimed minimum over both types and all lifts and credits at the selected level, not over levels. The chosen interval for `c≍b L^(α−γ)` lies well above one and does not settle the last tied divisor problem. ∎
