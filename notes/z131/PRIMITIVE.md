# PRIMITIVE — many square multipliers, without losing the credit

## §0

Result: Two strict whole-debt drops through unrestricted minima at every sufficiently large hard prime, uniformly for `exp(exp(10²⁰√Z log Z))≤X≤p^.05`, `Z=log₂ p=log log p`. Primitive arcs give a second drop by a factor `≫log p` even with multipliers through `(log p)²`.

Label: §1 random-shift lemma PROVED (elementary); the deterministic implication for good digit vectors is PROVED relative to [CHARGE](../z129/CHARGE.md) §3. Actual digit counting for our supply is in §5, not a result at an arbitrary prescribed n. §§2–6 PROVED relative to the pins in §2 and their inputs, including Dirichlet GRH (external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed), Hughes arXiv:2612.15815v1 (unrefereed) **as adapted in WIDE and §3**, GRH prime-character bounds, PNT, Mertens, reciprocity, CRT, Hensel, Erdős–Turán, Cauchy–Schwarz and elementary moments. §3 is a parameter check over WIDE §§1–3, CORREL §§2–4 and Hughes §§4–9 **proof internals**, not a quotation or rewritten proof: it extends WIDE's range `p^.049≤X≤p^.051` to allow `l=log X=o(log p)`, including `l=(log p)^{o(1)}`. In conventional terms conditional on Dirichlet GRH and correctness of the cited Hughes machinery. No formalization invoked for the latter or these deductions; no effective onset.

Scope: Jointly selected levels, not a transition from a prescribed minimum, compactness or cumulative credit. The scale bound beats `exp((log p)^ε)` for every fixed ε>0 but is **not polylogarithmic**. The elementary loss in counting large primes is absorbed, not improved; MICRO's (M) remains open at `X=(log p)^1000`. Even nonemptiness requires `√Z>10²⁰ log Z` (thus `Z>10⁴⁴` in this regime). The spacing in §1 is at relative precision `M T^−8` of n, i.e. absolute length `n^{1−o(1)}`, not power-short. No third strict drop or ES conclusion.

Review: Cross-lab Opus, all ACCEPT-WITH-FIXES. At `a6531d9fb` [A](../../data/z131/xreview/REVIEW_PRIMITIVE_OPUS.md) `7d09e082b` and [B](../../data/z131/xreview/REVIEW_PRIMITIVE_OPUSB.md) `664cfe866` checked §1 line by line, including the lock interface, covariance and toy minima (12 and 31 primitive; 6 and 9 controls). Their digit-supply concern is addressed by §5, absent at that pin. At `02f332b17` [C](../../data/z131/xreview/REVIEW_PRIMITIVE_OPUSC.md) `fe610524b` checked §§0–6, especially §3 against WIDE and Hughes pp. 23–28 and (U1)–(U5), not the full §8 transfer; [D](../../data/z131/xreview/REVIEW_PRIMITIVE_OPUSD.md) `ad6c70c06` checked §§2–6, locks and 7 toy chains, and [E](../../data/z131/xreview/REVIEW_PRIMITIVE_OPUSE.md) `cb9f56389` checked §§0–6 and 13 toy chains, both taking WIDE's internals as input and checking §3 at parameter level. Only C–E reviewed this scale extension. Not an independent reproof of the external inputs or an audit of onset, priority or the post-review changes below.

Triage: NULL (partial descent input).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|The spacing lemma itself does not distinguish squares. The negative unit bit and a split t of class 3 mod 4 at launch would be impossible at a square.|
|F2 numerator eight|The lift uses the square 4 and `4bs−1`; no even-factor condition or claim at 131,241.|
|F3 composites|Primality in the gcds and locks; no prediction at 4545.|
|F4 restricted|Not a result on an integral triple, much less ★, López or II₁ at 409,2521,3361.|

All sampling holds p fixed, including near squares. Debt one would suffice for ES; the counted lifts still have larger debts.

## 1. Primitive arcs

Let `T=exp(Z)` with Z sufficiently large, and D the product of `⌈10000 Z⌉` distinct primes in `(Z²⁰,2Z²⁰]`. Write `𝕋=ℝ/ℤ`. Take

    K ≥ 10⁵ log Z,       r_i ≥ exp(Z(log Z)³),     1≤i≤K,

and independent shifts `Δ_i` uniform on the nonzero fractions of respective denominators `r_i` (primes). Fix any integer `1≤M≤T` and integer `0≤e<M`.

**Lemma.** Except with probability `≤T^(−300)`, for **every** `x∈ℝ` and every open interval I of length `≥T^(−8)` contained in `[0,2]`, there are i, `a|D`, `(a,M)=1`, and integer j such that

    a(x+Δ_i)−j ∈ I,           (Mj+e,a)=1.                           (1)

Representatives of shifts or translations may be changed freely since the resulting change in j is a multiple of a. Only the K single switches are needed, not their subset sums.

**Proof.** Discard primes dividing M (`≤Z/(20 log Z)` of them). Put `m=⌈4000 Z⌉`, take m disjoint pairs of remaining primes, and form a by choosing one prime of each pair. Restrict to a family 𝒜 of at least `T^500` choices differing pairwise in at least `m/4` positions. Indeed greedy deletion of Hamming balls costs at most `(4/3)^m 3^(m/4)` per choice by weighting the binomial sum with `3^(−j)`. Here `4000(log 2−log(4/3)−(log 3)/4)>500`.

Fix any interval J of length `λ=T^(−10)`. For uniform `t∈𝕋`, the event `E_a` that `at−j∈J` with `(Mj+e,a)=1` has measure `λφ(a)/a≥λ/2`, since `m/Z²⁰=o(1)`. To bound covariance for two different a and b, expand by Möbius on `d|a, f|b`. At d the test on j fixes one residue `j_d mod d`; the resulting condition is

    (a/d)t ∈ (J+j_d)/d   mod 1.

Likewise at f. For integers `A=a/d, B=b/f`, the overlap of these two circle tests differs from the product of their measures by at most

    2 (λ/f) (A,B)/B ≤ 2λ (a,b)/b.

In fact condition on `Bt mod 1` in its arc; `At mod 1` then runs on a translated uniform grid of order `B/(A,B)`. Summing the error gives covariance in absolute value at most `2λ 4^m Z^(−20m/4)` by the code distance. Thus the complement of `⋃ E_a` has measure at most `T^(−400)` by the second moment (divide the variance by `(|𝒜|λ/2)²`). A crude `O(m/Z²⁰)` loss from discarding nonprimitive j would not give this precision.

The union has at most `2^m D≤D²` components. Hence for any fixed x the miss probability with `t=x+Δ_i` is `≤T^(−200)` by the grid count since `log D≤220000 Z log Z` and `r_i≥exp(Z(log Z)³)` (the crude comparison `D²/r_i≪T^−200` at this floor uses `(log Z)²>440000+O(1)` eventually; §3 has much larger primes). Use a circle grid for x of mesh at most `λ/(10D)` with `O(D/λ)` points, and test the intervals `(hλ,(h+1)λ)⊂[0,2]` for integral h. Every I in the statement contains one such interval with margin `≥λ`. Perturbing x from the nearest grid point changes the left side in (1) by at most `λ/10`, after changing j by a multiple of a if necessary. Independence and the union bound give total failure probability `O(D λ^(−2) T^(−200K))≤T^(−300)`. ∎

**Use (only on good digits).** Keep the lemma's D, `T=exp(Z)` for large Z, `1≤M≤T`, `K≥10⁵ log Z`, `r_i≥exp(Z(log Z)³)`. Use §2's lift conventions. Let p be prime in the six Mordell classes, `F=bs`, `n=4F−1`, `(M,n)=1`, `g D²|F` with g squarefree. Suppose `−4pg` is a unit square modulo n and `r_i` distinct primes dividing n just once. Choose one root z with fixed local orientations, and switch its sign separately at each `r_i`. For `x=[M⁻¹z]_n/n`, these switches add

    Δ_i = [−2z_i M⁻¹ (n/r_i)⁻¹]_{r_i}/r_i                            (2)

on the circle, where brackets denote least residues and `z_i=z mod r_i`. For fixed `p,g,M,(r_i),(z_i)` the complete digit space is `∏(ℤ/r_i)^×` with uniform measure on the vectors `(n/r_i mod r_i)_i`. In (2) each coordinate map is a permutation on units. Hence the vectors for which (1) fails for some x, I or e have proportion `≤M T^−300≤T^−299`. This includes arbitrary dependence of x on the digits. Assume the actual n avoids this bad set. §5 bounds the cost of bad digits **before** requiring roots at unlisted primes, so it needs no joint equidistribution conditional on splitting. Fix a desired class v mod M and take `−e n≡v mod M`, `0≤e<M`. For an open interval `I₀⊂(1,b)` of length `≥Mn T^(−8)`, apply (1) to `I=e/M+I₀/(Mn)` using the actual e; `I⊂[0,2]` since `b<n`. Taking representatives with `n(x+Δ_i)` integral gives

    c=Ma n(x+Δ_i)−(Mj+e)n ∈ I₀,      c≡v mod M,
    c²≡−4pg a² mod n,                (c,a)=1.

The last gcd uses `(n,a)=1`. Take `G=g a²`, `d=F/G`, `u=d c`, `k=(p+4Gu²)/n`. Then `4F≡1 mod n` gives integrality, and `x_k=(p+k)/4=F V` with `nV=p+d c²`. If `F≤p^(.05+o(1))` (so also `c<b≤F`), then `0<k<p`, `k≡3 mod 4`, `(c,V)=1`. The displayed Type II lift has exact credit F and debt c. In its squarefree reduction `(g,a u)`, the gcd `(a u,x_k/g)=a d(c,aV)=a d`, so the debt is unchanged. This is the reason for requiring primitive arcs. [CHARGE](../z129/CHARGE.md) §3 (2) applies with `R=Gu²≤p^(.2+o(1))`, `x_k/k≤p^(.05+o(1))`, `k≥p^(.95−o(1))`, debt `≤p^(.05+o(1))`; both left sides are `≤p^(.7+o(1))`. In that notation `U_CH=adc, D_CH=ad`; neither is our bank D. Thus c is the unrestricted minimum and the **displayed** lift pays b, meaning that its credit is divisible by b. Every minimizer has credit divisible by `gad=F/a`, attained exactly by the reduced minimizer; this need not contain b.

The marks force `n≥∏r_i≥T^{10⁵(log Z)⁴}`. A nonempty target requires `sM≤T⁸`, so varying s alone at a prescribed b need not sample the digit space: even `T⁸` vectors could all lie in a set of proportion below `T^−300`. Also, at most `.4 Z/log Z` primes of D divide s, so essentially the whole square bank must be planted in b. §4 does so; no similar inheritance at c is asserted.

## 2. Two drops below every fixed stretched exponential

Take p prime in `{1,121,169,289,361,529} mod 840` and write

    T=log p,   Z=log T,   exp(exp(10²⁰√Z log Z)) ≤ X ≤ p^.05,
    l=log X,   w=log l,   S=⌊T²⌋,   Y=X/T.

All claims are asymptotic; the gigantic constant is for slack, not an onset. At each direct `0<k<p`, `k≡3 mod 4`, `x_k=(p+k)/4`, minimize over positive integers

    G|x_k,    u>0,    k|T₀+4Gu²,    T₀=1 (I) or p (II),
    d=(u,x_k/G),      credit Gd,     debt u/d.

**Theorem.** For sufficiently large p, uniformly for all X in the range, at least `X exp(−O(Z(log Z)²))` distinct `X<b<2X` occur in three Type II lifts attaining the unrestricted minima with respective (exhibited credit, minimum debt)

    (1,H) → (H,b) → (bs,c),     H>4b,    Y<c<2Y.                     (3)

After fixing the first two levels, for each b there are `≥T^1.9` distinct choices of `1≤s≤S` with `(4bs−1|p)=−1`. At each such s one may prescribe c modulo any `M≤T` coprime to `4bs−1` and inside any open subinterval of `(Y,2Y)` of length `Y/T`. Even in a single such subinterval (without a modulus prescription), over all these choices at least

    X exp(−O(Z log Z [log Z+log(T/l)]))                               (4)

**distinct c** occur. Both distinct counts are `X^(1−o(1))` uniformly.

In the notation of [MICRO](MICRO.md) `3a11f0c74` §2, here it suffices to retain only a proportion `≫1/T` of a prepared union Ω of progressions. A single initial product `Q₀` replaces the profiled P. The cost `1/l` of taking one dyad and `l/T` from the large-prime multiplicity can both be allowed. The new input absorbing the loss is (1): the price to be in the tiny target interval is paid by many **different coefficients**, not an atypically high number of prime factors of `4bs−1`. This differs from mixing the coefficients modulo a large product as in [HEIR](../z130/HEIR.md) §§2–3.

Inputs: [WIDE](WIDE.md) `eab23f878` §§1–3,4.1–6, [CORREL](CORREL.md) `5b03c1cca` §§2–4 (the Hughes argument, with WIDE's notation), [DENSE](DENSE.md) `265005188` §2 including [BIT](../z129/BIT.md) §2 and [CHARGE](../z129/CHARGE.md) §3 at `a0563abc2`. The PRIMITIVE review pins used WIDE `643c46606` and CORREL `48288297a`, before clarifications. The earlier WIDE §§1–3 reviews at `2e93b544e` ([A](../../data/z131/xreview/REVIEW_WIDE_OPUS.md), [B](../../data/z131/xreview/REVIEW_WIDE_OPUSB.md), [C](../../data/z131/xreview/REVIEW_WIDE_OPUSC.md); those sections unchanged at `643c46606`) do not cover §3 here. We do not use WIDE's all-split theorem or INTERSECT's extra mask. The thinning in §6 adapts [HARMONIC](HARMONIC.md) `e42962d7c` §3.

## 3. WIDE's signs at these scales

Use

    U=exp(10^(−10) w²),      K=⌊.001w⌋,
    w₁=l^.05/2,       w_{i+1}=16w_i,       P_i=(exp(w_i),exp(2w_i)].

Thus `U` exceeds every fixed power of T, `K≥10⁵ log Z`, and `w₁≥Z(log Z)³` eventually. Fix `B≤U`, a residue v and a subset 𝒮 of `[1,S]∩ℕ` of size at least `S/2` **before** varying b. Write `ℬ={X<b<2X:b≡v mod B}`. The exceptional set can depend on all these choices; 𝒮 may depend on v, not on b within the class. Outside `O(|ℬ| T^(−1.98))` elements b of ℬ there are at least `T^1.9` multipliers `s∈𝒮` with

    n=4bs−1,    (n|p)=−1,    exactly one prime of each P_i dividing n,
                              each occurring to exponent one.       (5)

Here is the scale check in WIDE §§1–3 (use `F=1` there). For the dyadic sizes `x≍Xsu`, `log x=(1+o(1))l`. Here WIDE's `L,log L` correspond to `T,Z`, not to `l,w`; its local `l` (Hughes's L) is `log x`, band scale Y is `Y′`, roughness Z is `exp((log x)^.95)` and arc cutoff T is `U^1000`. Use `J=⌊(log x)^.05⌋, R=⌈(log x)^.30⌉`. We write `(n|p)=(n/p)` for the Legendre symbol, using slash also for Jacobi symbols at odd composite denominators. The changes from `K=⌊√w⌋` and `log U=w^(5/4)` are as follows.

* `16^K≤l^.00278`. Thus the band product scale `Y′` and auxiliary product `d₀` in WIDE §2.1 still satisfy `log Y′≤(log x)^.07`, `log d₀≤(log x)^.13`. The per-band costs `exp(O(K))=U^o(1)` and `B_*^K=exp(O(w²))=f^o(1)` for `B_*=KR, f=exp(w₁)`. In WIDE §2.1's growing-K replacement for (4.5), the dirty Schur term after the square root needs `½K log(J+1)−O(w)>1100 log U`; the left side is asymptotic to `.000025w²`, a fixed ratio over 220 to the right, sufficient for this fixed saving. The terms involving `B_*^{K/2} U^3000` are multiplied by `f^−.5` or `(Y′)^−.05` and likewise `o(U^−1100)`. The clean bound `U^(−1000+o(1))` is unchanged. In WIDE §2.2 the omission counts are now `exp(O(w²))`, still `f^o(1)`; the path-prime and mass logs `O(R K(J+1)((log x)^.07+log(J+1))+R log(U R d₀Y′))` are `o(log x)`. So the same cube and trace errors apply, with `R log U=o(log x)`, and `(log x)^{O(K(J+1)/R)}=O(1)` in the slope count.
* WIDE's `log x≍log p` is unnecessary here. In the Hughes §§4–8 moment and transfer steps above the character enters only as unimodular band values and bounded coefficients, not via a modulus. In WIDE §3 the tested `n_s≤8XT²<p` are units, and the Q-prime factor exceeds the roughness cutoff and `4suB`; both dyadic lengths exceed `x^{1/6}` since `.18l−(log x)/6≫l`. The only conductor-dependent loss is WIDE §2.3's GRH band-prime bound, now `T^{O(1)}`, not necessarily `l^{O(1)}`: for `q≤U^1001<p`, `|t|≤x²`, the logarithm `log(pq(2+|t|))≤T+O(l)` in CORREL §2.2. This is harmless since `log f ≫ l^.05 ≫ Z+w²` with the last ratio tending to infinity. The twists are still nonprincipal at p. All other major-arc losses are fixed powers of U there. WIDE (2) and hence its signed cross bound (3) follow with unchanged exponents. This uses no cancellation assumption on a sparse subset of ℬ.
* For unsigned transfer there are **only the bands** and the `Q=(X^.18,X^.19]` count of WIDE. Use truncation order `⌈w³⌉` in its §3 instead of `⌈w^{3/2}⌉`. The tail `(1+3^r)(3w)^r/r!` then saves `U^−20`, and size/term-count logs beyond the Q factors are `O(w³ l^.07)=o(l)`. The disjoint-class errors and square costs are negligible since the tested primes exceed every fixed power of U. Thus for WIDE's weight `0≤W≤6`, the unsigned first and distinct-pair moments are `m₀+O(U^−20)` and `m₀²+O(U^−20)` respectively. Here `m₀≫exp(−2K)≥T^−.002` by the displayed product in WIDE §3, as each band factor tends uniformly to `(log 2)/2` and `w≤Z` (the implied constant absorbs the Q factor). We do not quote WIDE (1) with its unspecified `exp(O(K))`. Both second moments, centered unsigned and uncentered signed, are `O(|𝒮|m₀)` with absolute constants by `W²≤6W` and the cross bounds. Chebyshev at `|𝒮|m₀/4` costs proportion `O(1/(|𝒮|m₀))=O(T^−1.998)`. The unsigned sum is then at least `3|𝒮|m₀/4`, the signed sum in absolute value at most `|𝒮|m₀/4`, giving at least `|𝒮|m₀/24≥T^1.9` negative multipliers since `W≤6`.

## 4. A single initial product

Fix D as in §1. Separately take a product E of `⌈100Z⌉` distinct primes in `(Z⁴⁰,2Z⁴⁰]` satisfying

    ∑ 1/f ≤ T^(−10),                                                 (6)

summed over odd nonsquares `1<f≤√(8XT²)` with `(r/f)=1` for every prime `r|E` (Jacobi symbol). This is WIDE §4.1 at changed parameters: up to `exp(5000 Z log Z)` each such nonsquare test costs probability at most `.51` per independent uniform draw by the GRH prime-character error `O(√y log²(yf))` at `y=Z⁴⁰` and partial summation; the expected harmonic mass there is `O(Z log Z) .51^⌈100Z⌉`. Collisions cost `o(1)`. Above that threshold, `log E≤4200 Z log Z`, so for distinct draws, fixing f modulo 4 and applying reciprocity costs `O(2^−⌈100Z⌉)` per dyad by counting periods. There are `O(l+Z)=O(T)` dyads. Markov gives (6).

Put `R₀=D²E`, `J₀=⌈10⁹ Z log Z⌉`. Take `g₀∈{1,2}` and a product `Q₀` of `J₀` distinct primes in `(Z³⁰,2Z³⁰]` split for `−pg₀`. This uses **no** GRH at that conductor: among primes there with `(2/r)=−1` one of the two choices works for at least half, as in WIDE §4.2, and fixed-AP PNT suffices. We have

    log R₀ ≤ 450000 Z log Z,    B=R₀Q₀,    log B ≤ 4·10¹⁰ Z(log Z)² < log U.

Let `Ω={X<b<2X : R₀|b, b²≡−4pg₀ mod Q₀}`. It has `2^J₀` classes modulo B, so `|Ω|∼X 2^J₀/B`. We claim `≫|Ω|/T` distinct b admit the first two lifts in (3) with

    32X<m=Q₀ q=4H−1≤64X,       g₀|H,      m|b²+4pg₀,
    k₀=(p+4H²)/t,     G₀=1,   u₀=H,
    k₁=(p+4H² b²/g₀)/m,       G₁=g₀,   u₁=(H/g₀)b.                 (7)

Indeed use all primes q in the displayed dyad split for `−pg₀`. There are `≫X/(Q₀ l)` such primes and they are relatively equidistributed on units modulo `Q₀`, and separately at each old-lock modulus `≤8T³²`: the GRH log-weighted error `O(√(64X/Q₀) T²)` per class gives relative error `X^(−1/2+o(1))`. As in WIDE §5 take split primes `T⁸<t≤T¹⁶` for `−p`, `t≡3 mod 8`, with bounded `∑_{r|(t+1)/4, r prime} 1/(r−1)`. By DENSE §2 the t have reciprocal sum `≫1`. Impose `m≡−1 mod 4g₀`, one orientation of `p+4H²≡0 mod t` for which m is a unit, and exclude `m≡−1 mod r` for primes `r|(t+1)/4`. These last exclusions are automatic at factors of `Q₀`; all other such r are odd. Thus the marginal probability is `≫1/t`, and the pair probability for two distinct t is `O(1/(tt′))` retaining only the orientations. The same second moment gives a positive proportion of the q.

Over all split q the roots of `R₀²z²≡−4pg₀ mod m` have normalized discrepancy `≤exp(−10⁷ Z log Z)` except at an `o(1)` fraction of q. Explicitly at frequencies through `exp(2·10⁷ Z log Z)` only `O(Z)=o(J₀)` primes of `Q₀` divide the frequency; averaging the CRT absolute cosine product over q modulo `Q₀` as in DENSE §2 gives mean `≤(1+o(1))2^(−(J₀−o(J₀))/2)`. Erdős–Turán then Markov gives the assertion. Subtract these failures over **all** split q from the positive t-proportion, without joint equidistribution. Consequently each retained q has `≫2^J₀/R₀` distinct roots `b=R₀ z` in range. By (7), `t x₀=p(t+1)/4+H²`, `x₁=H V`, `mV=p+(H/g₀)b²`, hence `(H,x₀)=1`, `(b,V)=1`. Integrality at `k₁` uses `4H≡1 mod m`; both levels are direct and the same bounds as in §1 give the unrestricted locks since `g₀` is squarefree. There are `≫|Ω|/l` incidences, but at most `O(T/l)` per b since each q divides `b²+4pg₀≪p` and `log q∼l`. This proves the claim without any gain on that multiplicity.

## 5. The second strict drop

In each class `b≡v mod B` of Ω use `1≤s≤S` with `(4vs−1,Q₀)=1`; the relative exclusion `O(J₀/Z³⁰+J₀/S)` is `o(1)`. Then `(n,B)=1`. Apply (5). For every such s the Legendre columns from E on the prime divisors of n span the hyperplane orthogonal to the valuation parity vector, except on a set of relative mass `O(T^−8)` in Ω **simultaneously**. Indeed each column has product sign `(r/n)=1` by reciprocity and `r|b`. Any extra annihilator gives a squarefree divisor h of n other than 1 and the squarefree part; `f=min(h,n/h)` is odd nonsquare `≤√n` with `(r/f)=1` for every prime of E. The class `f|n` has relative mass `≤2/f` in the progression since `(f,B)=1` and `B√n=o(X)`. Now use (6) and sum over s. For the remaining b each (5) permits squarefree `g|E` making `−4pg` a unit square modulo n: the required parity is `(−p/n)=−(n|p)=1`, and Hensel handles prime powers.

Except on further relative mass `O(T^−100)` we can apply §1 to every (5) and every such g. Fix `s,g,M,e` first. For a list of one prime `r_i` in each `P_i`, put `P=∏r_i`; these primes exceed every fixed power of U. Condition on exact exponent one at the listed primes. In the complete CRT model in our progression, `n/r_i mod r_i` are then independent uniform units by invertibility of `4sB` at each prime. If a local square fails, that g is irrelevant; otherwise fix either local root there. Thus (2) supplies precisely §1's independent shifts. For fixed e the bad mass for this list is at most `T^−300/P` plus rounding. The error is `O(1)` per class mod `BP²`; total relative rounding is `≪(∑_lists P²)B/X=X^(−1+o(1))` since each list has log product `O(l^.07)` and there are `X^o(1)` lists. The summed `1/P` is at most 1 eventually by Mertens in each band. Union over `s≤S`, `g|E` (at most `T^70` choices), `M≤T`, `0≤e<M` gives the asserted deletion. This does not assume the translate, g or the orientations are independent of b.

The deletions including (5) are `o(|Ω|/T)`, so `≫|Ω|/T` arrivals (7) remain. For each of their indicated multipliers put `F=bs, G=g a²` as in §1. We have `g D²|F`, and `Mn T^−8≤8X T^−5<Y/T`. The prescribed c and final unrestricted minimum therefore follow from (1)–(2). This proves (3).

## 6. Distinct terminal debts

Keep one s and one c per surviving b inside the requested subinterval. Write `V₆=⌈10¹⁴ Z(log Z)²⌉`, `t₆=⌈10¹⁴ Z log Z⌉`, `H₀=X^{1/V₆}`. Split `n=A Q₆` with A containing all powers of primes `≤H₀`. Except for `o(|Ω|/T)` chosen b,

    A≤X^.1,      ω(Q₆)≤t₆.

Indeed over all integers `n≤8XT²`, the mean of `A^(1/log H₀)` is bounded as in HARMONIC §3: expand in nonnegative divisibility weights, obtaining the Euler product `∏_{r≤H₀}(1−1/r)/(1−r^(1/log H₀−1))≪1` by Mertens. Thus the first exception costs proportion `O(exp(−V₆/10))`. The second costs `O((C log V₆)^t₆/t₆!)` by the reciprocal prime sum from `H₀` through `8XT²` and counting multiples of products of t₆ distinct primes. Both costs suffice even charging `T²` choices of s per n (at fixed s the map `b↦4bs−1` is injective), by the explicit B bound in §4.

At fixed `c,G`, n divides `F_G(c)=c²+4pG`. There are at most `O(V₆ T/l)` available prime factors above `H₀`, with multiplicity, since `log F_G(c)=O(T)`. Each exponent in Q₆ is `≤2V₆` by size. Thus the number of Q₆ is bounded by

    exp(O(Z log Z [log Z+log(T/l)])).

The same bound absorbs all possible s and G, since `G=g a²`, `g|E`, `a|D`. For fixed G let `N_G(c)` count odd divisors `A≤X^.1` of `F_G(c)` coprime to `pG`, as required since `(n,pG)=1`. Then

    ∑_{c≤X} N_G(c)² ≪ X l^{O(1)}.

Expand in pairs; their lcm d is `≤X^.2` with at most `2^ω(d)` roots, hence costs `O(X 2^ω(d)/d)`. At a prime power `r^j` exactly dividing d there are `2j+1` exponent pairs, so the upper Euler product costs only a log power. Since `A,Q₆,s` determine b, Cauchy over the distinct c in the chosen set gives (4) from (3), absorbing the initial loss in the exponent. ∎

**Limit.** At `X=T^1000`, `w=log(1000Z)`, so `w²=o(Z)`. The progression and the required multiplier range then both exceed §3's U. This is not a solution of (M), nor even a proof of (3) at that scale. The terminal debt is still `X^(1+o(1))`.
