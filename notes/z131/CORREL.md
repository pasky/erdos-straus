# CORREL — forcing the second sign on dense sets of first drops

## §0

Result: At fixed sufficiently large prime p, for any polylogarithmic multiplier set of size M and any `B≤(log p)^O(1)`, a proportion `1−O(1/M)` of `X<b<2X, B|b` have ≫M negative bits `(4bs−1|p)`, `X=p^.05`; one may also prescribe a profile of the medium prime factors with the inverse profile probability charged to the exceptional fraction.

Extension (§6): Down to `X=(log p)^100`, **every** L-dependent quantity is rescaled to `L=log X`: `B≤L^A`, `S⊂[1,L^A]`, (1) with its fixed δ,ρ,ε, `w=log L`, `P₀` and all profiles and savings, including `𝓜=[L²⁰,exp(L^{1−η})]`, `S=[1,L^.36]∩ℕ` and exceptional fraction `O(L^{−.233})` in (4a),(4b).

Label: PROVED relative to Scott D. Hughes, [arXiv:2612.15815v1](https://arxiv.org/pdf/2612.15815v1), *Two-point Chowla and multiplicative functions at shifted primes* (unrefereed), **including the proof internals**, and to Lean-checked Dirichlet GRH ([z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed; deduction not formalized), Mertens, CRT, elementary moments, truncated Perron, Borel–Carathéodory and the Dirichlet polynomial mean value theorem. In conventional terms conditional on Dirichlet GRH and correctness of the cited Hughes machinery. No effective onset or priority claim.

The marked two-point Legendre correlation (3) at length `p^{1/20}`, far below the Burgess range, depends indispensably on Hughes §§4–8: Thm 24, Lemmas 25,31,35, (4.2), (5.4) and the proof of Thm 28, pp. 30–37, including (8.1)–(8.12) and the proof of Lemma 32, not just theorem statements. We adapt the shift dependence and substitute GRH major arcs here (§§2,6); Hughes's Lean deposit is **not** invoked for that proof route or this adaptation. Application to an arrival population requires an **unweighted** supply of adequate size or control of the weight on the exceptional set.

Scope: A marked two-shift estimate, not the estimate on the sparse original Ω of [BIT](../z129/BIT.md) §3. Only a **necessary sign** in general. This does not imply the remaining sign rank, a short lift, two consecutive minimum drops or ES.

Review: Seven independent cross-lab Opus audits, all ACCEPT-WITH-FIXES. At `7cd06b59e`, [A](../../data/z131/xreview/REVIEW_CORREL_OPUS.md) `01e36f510`, [B](../../data/z131/xreview/REVIEW_CORREL_OPUSB.md) `0d09c415b`, [C](../../data/z131/xreview/REVIEW_CORREL_OPUSC.md) `8c8cd8cba`, [D](../../data/z131/xreview/REVIEW_CORREL_OPUSD.md) `9008f6ff9` and [E](../../data/z131/xreview/REVIEW_CORREL_OPUSE.md) `99bf8f981` checked §§1–5, including the ν and α dependencies against Hughes §8, GRH substitution, CRT, moments and (4a) arithmetic. A checked the final Thm 24 parameter step; B replayed cube-count exponents (Fourier derivative check heuristic); C checked the transform and replayed the two-way identity and subset truncation; D checked z84's GRH scope; E replayed the §3 identities and compared (4a) with COVER at `d0f247406`.

At `48288297a`, [F](../../data/z131/xreview/REVIEW_CORREL_OPUSF.md) `0d4bcec86` and [G](../../data/z131/xreview/REVIEW_CORREL_OPUSG.md) `822fa6df2` checked the diff from `7cd06b59e` (§5 collision fix and (4b) at `032665d07`, §6 including (5) and the large-prime GRH saving), taking §2.1 as input. F checked the earlier sections for hidden scale assumptions and replayed exponents; G re-derived §3's frequencies, checked §§4–5 at `L=log X` and replayed toy product multiplicities. Not independent proofs of Hughes Thm 24 or Lemma 35, Lean checks, asymptotic simulations or audits of the downstream combination. Clarifications after these pins not separately re-audited.

Triage: NULL for STATUS (pointwise sign input).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|The twist on a band prime in §2.2, or a Q-prime k in §6, must remain nonprincipal with conductor divisible by p. At a square all unit bits are positive.|
|F2 numerator eight|The sign is for `4bs−1`, used with the square coefficient 4 in [SIGN](../z129/SIGN.md) §4. The analytic method alone does not distinguish numerators. No conclusion at 131,241.|
|F3 composites|Primality ensures the large conductor survives the small twists and the tested values are units. This is not a primality discriminator, nor a verbatim extension to all nonsquares: e.g. a Jacobi symbol modulo `5r²` (r a large prime) can be cancelled on units by a twist modulo 5. No prediction at 4545.|
|F4 restricted|Not an integral triple, much less ★, López or II₁. No restricted prediction at 409,2521,3361.|

No average over p, even for near squares. The power-size sets here concern a partial test only, not payment at a tied modulus. Densities over b are used pessimistically, permitting arbitrary selection bias by the first drop.

## 1. Pointwise sign selection

Fix a large prime p, `χ=(·/p), L=log p, w=log L, X=p^.05`. Let `A≥1` be fixed, `1≤B≤L^A` an integer, and `S⊂[1,L^A]` any set of `M≥1` integer multipliers. Put

    U = {X<b<2X : B|b},     n_s = 4bs−1.

**Sign theorem.** Except for `O_A(|U|/M)` b in U, both signs occur `≫_A M` times in `χ(n_s), s∈S`. For any prescribed signs `ε_s=±1` the same bound holds for `ε_s χ(n_s)`.

**Profile version.** There is a fixed `K=K(A)`; take the following K disjoint bands of primes:

    w₁=(log X)^(.05)/2,     w_{i+1}=16 w_i,     P_i=(exp(w_i),exp(2w_i)].

Use any Boolean function F of the set of distinct prime divisors of n lying in

    P₀ = (L^{10A+9}, X^{1/w²}]  outside the K bands.

Let μ be its probability for independent divisibility with probability `1/q` at each prime q in `P₀`. For `μ≥L^{-A}`, all but `O_A(|U|/(Mμ))` b have `≫_A Mμ` occurrences of **each** sign among s subject to the following extra conditions:

* `F(n_s)=1` (notation for the function of its prime set);
* exactly one prime of each `P_i`, `1≤i≤K`, divides `n_s`, to exponent exactly one;
* `n_s` has a prime divisor in `Q=(X^.18,X^.19]`.

The same `ε_s` option holds. Fix B, S, all `ε_s` and F before varying b. They may depend on p; the exceptional set may depend on all of them. There is no simultaneous assertion over b-dependent choices. The enormous fixed loss from insisting on K marked bands does not affect the logarithmic exponents. The sign theorem uses `F=1`.

**Use.** For any unweighted set of arrivals of size `≥|U|L^{-δ}`, any `M≥L^{δ+ε}` with ε fixed positive suffices to force a negative sign at almost all these arrivals. With `0<ρ≤1` fixed one can require `ω(n_s)=(ρ+o(1))w` on taking

    M ≥ L^{δ+1−ρ+ρ log ρ+ε}.                                       (1)

See §5. For instance `δ=.23, ρ=.5` permit `M=⌊L^.39⌋`. The arrivals may depend arbitrarily on p and the s-list; the sign pattern and profile are fixed throughout the count. For an application to [DENSE](DENSE.md) §1 (`265005188`) one needs to account for the maximum-divisor weight there, **not** substitute its weighted lower bound directly. Nor does `B≤L^A` allow the lcm bank of BIT for these multipliers.

**Method.** Single-shift estimates cannot rule out joint bias on a small subpopulation. Instead of bounding all pairs on the original Ω, move to U and **mark both translated integers**. On the first side keep a large prime divisor; on the second side extract one prime from each of K bands. Cauchy in the cofactor now gives Hughes's determinant form, not a prime sum with a large progression modulus. A crucial simplification is to take the major-arc saving from the **extracted primes** themselves, so the first coefficient need not be of Möbius type. The unsigned availability of the marks requires only CRT over much smaller products than X.

## 2. A bilinear estimate at polylogarithmic shifts

Here use notation local to this section as in Hughes (PDF SHA-256 `a30be129bd79ce346a8f570bc9ee379bd5770c707cb1b65cec4af2ccf64c5bda`). His **Theorem 28 as stated does not apply**: it fixes the shift and imposes an admissibility condition on α. See also his Remark 44 on uniformity. We give the changes, keeping his shift-independent moment theorem as an input. Similarly a general binary Elliott limit for fixed forms and a fixed nonpretentious function does not give the needed uniformity.

**Lemma (relative to Dirichlet GRH and Hughes as in §0).** Let p be prime and `χ=(·/p)`. Put `x=MN′`, `log x ≍ log p`, with fixed comparison constants, `l=log x`, `M,N′≥x^{1/6}`. Fix `C,D≥1`. With `κ=.05, ϑ=.2, c=2`, take K bands as in §1 but with **any** start `l^κ/4≤w₁≤l^κ` and let 𝒜 consist of products of one prime from each. For sufficiently large fixed `K=K(C,D)` and all sufficiently large x, `2w_K≤l^ϑ`. Let `1≤|ν|≤l^C` be integral. For arbitrary 1-bounded coefficients α,β supported on `(M,2M]`, `(N′,2N′]` respectively, β supported on integers with all prime factors `>Z=exp(l^{1−κ})`, and any 1-bounded γ,

    ∑_{a∈𝒜,h≥1} χ(a) γ(h)  ∑_{mk+ν=ah} α_m β_k ≪ x l^{−D}.        (2)

The bound is uniform in p (hence χ), ν and the weights for fixed parameters. This is a restriction on β, not on α. Here GRH enters only in §2.2, for `χψ` modulo `pq` with `q≤l^{C+A₀}<p` (the arc parameter A₀ is fixed below).

**Local notation.** In §2 and the restricted lemma of §6, M is the α-length, not `|S|`; C is the shift exponent (also bounding d in §6), not Hughes's coefficient exponent. His `L^{2C}` factors in (8.1), (8.4), (8.11), (8.12), (8.14) become 1 for these 1-bounded coefficients, while his Thm 24 uses its own `C=1`. D is the saving exponent, distinct from the sum `D(a,b)`, list product D₀ and §5's function `D(t)`. `Q_Y` is a second moment, not §1's prime interval Q. References to formulas (8.*) are to Hughes.

### 2.1. Determinant reduction and shift ledger

We detail the use of §8, pp. 30–36 ('Cauchy's inequality' through 'Removing restrictions'). Use `J=⌊l^κ⌋, R=⌈l^{ϑ+2κ}⌉`, `f=exp(w₁)` (the band floor), and his fixed smooth dyadic cutoff `ψ₀(a/Y)` supported on `[1,4]` in the scaled variable. There are `O_K(l)` possible Y and `f≪Y≤exp(O_K(l^ϑ))`. By Cauchy the square of a block in (2) is `≪_K (x/Y) Q_Y`, where, up to the factor `∏_i V_i^{-2}≍_K 1`, `V_i=∑_{q∈P_i}1/q`,

    Q_Y = ∑_{h≥1} |∑_{a∈𝒜, mk+ν=ah} χ(a)ψ₀(a/Y) α_m β_k|².

We show `Q_Y≪xY l^{−2D−6}`. For the minor-arc part we use Hughes's proof of Theorem 28 up to (8.12) and the ensuing summation over `d₀`, **not** the major-arc estimates for his special α. Write `A₀` for the fixed arc parameter, taken large below. Here are the details ensuring uniformity:

1. In the expansion, pairs a,b with a shared prime cost `≪_K xY l³/f`: all their prime factors exceed `|ν|`, so the divisor-second-moment argument on p. 30 applies literally (`|ah−ν|≪x`, and `d|ah−ν` forces `(d,a)=1`). For coprime a,b the determinant equation is `t=bmk−ars=ν(a−b)` with variables `m,k,r,s` from the two copies. Define `𝔐₁` as on p. 23 (rational arcs through denominator `l^{A₀}`, radius `2l^{A₀}/Y`), `𝔐_ν={θ:−νθ∈𝔐₁}` on the circle. The comparison term is

       H_ν(t;a,b)=ψ₁(−t/(νY)) ∫_{𝔐_ν} e(θ(t−ν(a−b))) dθ,

   with the same smooth compactly supported `ψ₁=1` on `[-4,4]`. Let `Q_maj` be its weighted sum over **all** a,b. The absolute-value estimates on p. 31 use `O(1+|ν|)` choices of `rs` per `mk` and vice versa, so allow a factor `O(l^C)` there. In particular with `D(a,b)` the weighted raw-minus-comparison sum over `m,k,r,s` (including `ψ₀` but not χ or the V's), `∑_{(a,b)=1}|D(a,b)|≪ xY l^{3+3A₀+C}`, and restoring noncoprime pairs to the comparison costs at most this bound divided by f up to constants. These `1/f` errors save any fixed log power.

2. In the arithmetic operator of pp. 31–33, the endpoint function (8.3) takes `σ(q)=χ(q)` on band primes, which is unimodular; no convexity reduction is necessary. For the auxiliary list product `D₀` (Hughes's D in `[d₀,2d₀)`), positions are `(D₀ b m,s)` and `(D₀ a r,k)`, and `det/D₀=t`. All contributing positions with `t≠0` are primitive: a common prime exceeds Z by roughness of k,s and would divide `0<|t|≪|ν|Y=o(Z)`. The `t=0` comparison terms are bounded exactly as on p. 32 (`mk=a j, rs=b j`, absolute cost `≪x l^{3+3A₀}`). Thus the only conditions on α,β used here are size, support and the indicated one-sided roughness. Formula (8.4) gives squared norm `≪d₀Y x` and the sup norm is at most 1.

3. The trace and bad-state estimates (8.6)–(8.7) of Lemma 32 hold uniformly here. To spell out the dependence in their proof: Lemma 31 is exact for every nonzero ν with all list primes coprime to ν, as here since they exceed `f>|ν|`. In the change from primitive positions to the model vectors z it uses `diag(1,−ν)`, retains only `(z₁,ν)=1`, and takes `ϱ=νr` in the linear form `τ(z)=z₁−ϱz₂`, `0≤r<1`. By (8.2) the kernel in these coordinates is independent of ν, **including** the comparison term, and Thm 24 is uniform in the finite set of vectors and in ϱ. The list-line correspondence at each prime remains uniform by Lemma 31(iv). The model bad-set bound (8.5) is averaged at the root by `r↦−νr mod 1`, preserving Haar measure, not with a loss per step. In the path cutoff take `C_pos=O(1+|ν|)` sufficiently large: `|z₂|≪Rd₀Y`, `|z₁|≪(1+|ν|)Rd₀Y` as on p. 33. Counting all candidate vectors in this larger box adds at most `exp(O_C(R log l))` to the crude absolute mass in (U3), still `exp(o(l))` since `2ϑ+3κ<1`. In particular this loss is **only on the power-saving transfer error**, not on the model moment.

   For clarity, in (8.8)–(8.9) the union of path primes has squarefree product `S₀=exp(o(l))` by (U3). Lemma 35 on the root box with sides `d₀YM,N′≥x^{1/6}` gives absolute error `O(d₀YMN′ S₀⁴ x^{-1/600})` per subbox (scaled by the **full** root-box volume, not the subbox volume) after summing the allowed residue matrices, as on p. 34. Position boundaries have derivatives `O((1+|ν|)(1+|z|))=exp(o(l))`, with transverse derivatives bounded away from zero where relevant (`1/16≤τ≤16`). The goodness tests on each such r interval use a monotone ratio `τ(w_z)/τ(z)` of derivative `−ν/τ(z)²`; one can choose `det(z,w_z)=1` with `|w_z|≪1+|z|`. Hence this ratio and the number and sizes of all integer test multipliers are `exp(o(l))`, so the tests have only `exp(o(l))` boundary values as before. Cubes of side `x^{-1/3600}` give the boundary error `x^{-1/3600+o(1)}` and the total arithmetic error `x^{-1/600+1/1200+o(1)}`. This retains `x^{-1/4000}` even after the absolute path costs. The same proof for single edges gives (8.7), since the normalized model has `O(1)` positions per determinant by (4.2). No hypothesis about the equidistribution of a growing shift is used.

4. Choose `E>2D+2C+20`, `A₀>E+2`, `K≥(2E+4)/κ`. Theorem 24 with its `C=1` gives the required moment: the three terms of (4.5) are `l^{ϑ−A₀}`, `√(R(J+1)^{-K})`, `l^{K+3A₀+1}f^{-1/20}`, each `o(l^{-E})`. As on p. 35 this applies also to the sum of moments started at individual lists, by (5.4) and the sum of squared starting norms `≤1`. Thus (8.10) follows since `R log l=o(l)`. In 'Moments to pairings', each slope interval interacts with `O(1+|ν|)` intervals by the determinant bound, so `∑_j ‖h_j‖²≪(1+|ν|)‖f_σ‖²`. All counts per interval and the trace Hölder step are unchanged. Allowing even `l^C` loss in (8.11) gives `≪d₀Y x l^{C−E}`. Now (8.12), division by `d₀` and the harmonic averaging over the `O_K(l)` dyads `d₀` yield

       Q_Y − Q_maj ≪ xY l^{1+C−E} + O_{H}(xY l^{−H})

   for every fixed H: the difference of the distinct, avoiding auxiliary draw probability from 1 is `O_K((J+1)²/f)`, absorbed using the absolute bound in step 1. This proves the claimed minor-arc saving. All appearances of a shifted modulus in these steps are accounted for before taking `l→∞`.

### 2.2. Major arcs: use χ on the band primes

We use the separation on pp. 36–37, with an easier estimate than (8.15). There are `O(|ν|l^{2A₀})` arcs of denominator `q≤|ν|l^{A₀}` and width `O(l^{A₀}/(|ν|Y))`; disjoint since Y exceeds every log power. Write `θ=h/q+λ/Y`, so `|λ|≪l^{A₀}/|ν|`. Expand the rational phase on the six residue groups as on p. 36: first split `m=s₀ m₁`, `r=s′₀ r₁` into their parts supported on primes dividing q and their unit parts. Since `q≤|ν|l^{A₀}<f<Z`, the other four variables a,b,k,s are units mod q; also `q<p`, so `p∤q`. Each fixed `s₀,s′₀` costs at most `q⁶` in total character mass.

In the notation of (8.13), the factor coming from b is

    B_λ(t) = (∏ V_i^{-1}) Y^{-1} ∑_{b∈𝒜} χ(b)ψ₀(b/Y)e(νλb/Y) ψ(b)b^{it},

where ψ is a character mod q. Uniformly for `|t|≤x²` it saves **every** fixed log power. Indeed hold all but the first prime of b fixed, with product d. On `Y/d≤r≤4Y/d` intersected with `P₁`, the summand in the remaining prime r has twist `χψ(r) r^{it}` and a smooth weight of total variation `≪1+|νλ|`. The character `χψ` is nonprincipal by ramification at p. The prime sum on any subinterval is `≪(Y/d)^{3/4} l^{O(1)}` by GRH, which saves every log power relative to `Y/d≥f/4`. Sum `1/d` using the V's. The same proof holds on the a side.

For this GRH use, at conductor modulus `Q′=pq` and polynomial height, `L′/L(σ+iτ,χψ)≪log(Q′(2+|τ|))` for `3/4≤σ≤2`: use an analytic log on the disk of radius 1.49 centered at `2+iτ`, the Euler-product branch at the center, the polynomial bound by period summation, Borel–Carathéodory and Cauchy. Truncated Perron for `Λ(n)χψ(n)n^{it}` at a half-integral endpoint y, height y and line `1+1/log y` has `O(log²(2y))` error by `Λ(n)≤log n`; shift to `3/4` and then remove prime powers and the log weight. This gives the stated bound on the comparable endpoints, without a factor `1+|t|` from partial summation.

For the remaining archimedean separation, (8.13) comes from Fourier inversion in `z=log w′, ζ=x log(w/w′)` for `w=bmk/(Yx), w′=ars/(Yx)`. For growing ν the kernel there has `|z|≪1, |ζ|≪1+|ν|`, **not** necessarily fixed compact support. Its derivatives of total order j are `≪_j l^{(A₀+2C+2)j}` by the chain rule on that support (including the factor `e(λ x(w−w′))`). Thus, allowing `O(l^C)` for the area of the support, its transform `F(v,s)` satisfies

    |F(v,s)| ≪_j l^C (1+|v|l^{−H₀})^{-j}(1+|s|l^{−H₀})^{-j},
    H₀=A₀+2C+3.

In (8.13), `v=t/x`. The two products `M_α N_β` have the unchanged mean-square bound (8.14) on every interval of length `T≥1`, namely `≪ l³ s₀^{-1}(1+T/x)` and the corresponding bound with `s′₀`, by the divisor second moment and the Dirichlet polynomial mean value theorem on coefficients supported at multiples of `s₀` or `s′₀`. Hence by Cauchy and dyadic tails in the transform bound, `|t|>x l^{H₀+1}` or `|s|>l^{H₀+1}` costs `≪_H l^{-H}(s₀s′₀)^{-1/2}` for every H, using the trivial `B_λ≪1`. Inside, `|t|,|s−t|≤x²`; the same bound follows from the band saving, paying only log powers for the lengths in `t/x,s`. Finally `∑_{s₀|q^∞} s₀^{-1/2}≤τ(q)²`. All sums over arcs, characters and λ cost only fixed log powers. Restoring the factor `xY` of (8.13) gives the desired major-arc estimate and proves (2). ∎

## 3. Weighted pair cancellation

Write `W(n)` for the indicator of the first two profile conditions times `∑_{k∈Q}1_{k|n}` over primes. On our range `0≤W≤6`. For every fixed `D₁>0` and `s≠u` in S, choosing K sufficiently large in terms of `A,D₁`,

    ∑_{b∈U} χ(n_s)W(n_s) χ(n_u)W(n_u) ≪ |U| L^{−D₁}.               (3)

Use a prime `k∈Q` dividing `n_s` and put `mk=u n_s`. Then `mk+ν=s n_u` for `ν=u−s`, and `B|b` means `mk≡−u mod 4suB`, with the appropriate interval cut. Split k into unit classes mod `4suB`, costing at most `4suB` pieces; each fixes a class of m and forces `u|m`. Since the primes tested in `P₀,P_i` divide neither u nor k, both profile tests at `n_s` live on m alone. Thus take α to be those tests and the class restriction times `χ(m/u)`, and β the class restriction on primes k in Q times `χ(k)`.

For `mk+ν=ah`, `a∈𝒜`, require `s|h`; take γ equal to `χ(h/s)` times the Q-count and F at `h/s`, with the further condition that **no** band prime divides `h/s`. Extend by zero off the relevant size range and divide by 6 if necessary. Since s is coprime to a and all tested primes exceed the multipliers, `χ(a)γ(h)` summed over a,h gives exactly the desired weight at `n_u` up to that normalization: if every band has a unique prime occurring exactly once there is exactly one a, otherwise none. No distribution or cancellation is required of γ.

Take dyadic boxes on m,k of lengths `M_α,N′` meeting the interval condition (`M_α` plays the role of M in §2). Here `x=M_α N′≍Xsu`, both lengths exceed `x^{1/6}`, primes k exceed Z, and §1's first band is in the allowed start range since `log x∼log X`. Remove the sharp cut on `mk` by truncated Perron at half-integer endpoints, height `x^4`, line `1/log x`. This costs `O(log x)` in coefficient mass (the powers of m,k separate and are bounded), with error `O(x^{-2})` per box since the distance to an endpoint is at least 1/2, there are `O(x)` pairs, and the a,h sum is bounded. Apply (2), say with `C=A+2, D=D₁+10A+20`, covering all box, progression and Perron losses and the conversion to `|U|∼X/B`. This proves (3).

## 4. Availability of the marks; the two moments

Take `D₁=6A+10`. For unsigned counts on U use the model of independent prime divisibility, with the exact prime-square law on the K bands. Let `m₀` be the expectation of W in this model. Then `m₀≍_A μ`: the expected Q-count tends to `log(.19/.18)` and each band has success probability

    ∏_{q∈P_i}(1−1/q) ∑_{q∈P_i} 1/q  →  (log 2)/2.

For uniform b in U and distinct s,u,

    E W(n_s) = m₀ + O_A(L^{−D₁}),
    E W(n_s)W(n_u) = m₀² + O_A(L^{−D₁}).                             (4)

Here are details allowing **arbitrary** F. First use the exact joint model with independent uniform digits at each prime for `b/B`. For a given prime all tested classes are primitive linear congruences, since the prime exceeds `4BL^A` eventually. The classes for the two different multipliers are disjoint mod q as `q>|s−u|`. The joint law of their divisibility indicators at q (including exact exponent one at band primes) differs from independent copies by `O(1/q²)` in total variation. For primes in Q expand the counts separately: distinct primes cost `1/(k₁k₂)`, a repeated prime is impossible for two labels and contributes `O(∑_{k∈Q}1/k²)` to the model difference. This proves the model comparison since `∑_{q>L^{10A+9}} q^{-2}≪L^{-10A-9}`.

Transfer to U first ignoring repeated factors in the bands; their probability over b by CRT is `≪_K 1/f + X^{-1+o(1)}` (here `f=exp(w₁)`), negligible as the Q-count is bounded on U and has bounded first and mixed moments independently of the bands in the model. For the Boolean tests on the remaining divisibility indicators let H denote their value as a function of the subset of successful positions (position = label, prime), `0≤H≤1`. Expand by subset inversion, with coefficients on size j bounded by `2^j`, truncating below `r=⌈C_A w⌉`. If T positions are present this is exact for `T<r`, and otherwise the absolute error is `≤(1+3^r) binom(T,r)`, by `binom(T,j)≤binom(T,r)binom(r,j)` for `j≤r≤T`. In the joint model `E binom(T,r)≤(3w)^r/r!` for large p, by disjointness and Mertens. This absorbs the loss and gives `O_A(L^{-D₁})` for sufficiently large `C_A`, even with the independent expanded Q-counts. Both the truncated polynomial and the error majorant transfer termwise: at most `X^{.38+o(1)}` terms counting the two Q-primes and `≤r` positions through `X^{1/w²}`, coefficients `X^{o(1)}`, CRT error `O(1/|U|)` per term. This gives (4).

For `T₀=∑_{s∈S} W(n_s)` and `T₁=∑_{s∈S} ε_s χ(n_s)W(n_s)`, (3)–(4) and `W²≤6W` give

    E (T₀−Mm₀)² + E T₁² ≪_A Mμ + M² L^{-D₁} ≪_A Mμ.

Outside the asserted exceptional fraction both deviations are below `Mm₀/4`. Since `0<n_s<8XL^A<p` for large p, the signed masses are `(T₀±T₁)/2`. Thus the mass of either sign is `≥Mm₀/4`, and boundedness of W yields §1. ∎

## 5. Tilt and limits

Take F to require exactly `j=⌊ρw⌋` primes in `P₀`. Then `μ=L^{-1+ρ−ρ log ρ+o(1)}`: the reciprocal mass is `(1+o(1))w`, and the probability is `∏(1−1/q)` times the degree-j elementary symmetric function of `1/(q−1)`. The latter is `(∑ 1/(q−1))^j/j!` up to relative `o(1)` by bounding collisions of j independent draws using `q>L^{10A+9}`. Apply Stirling.

Outside a further `O_A(|U|L^{-2A})` b, simultaneously for all s, the distinct factors below or above the tested range contribute `o(w)` to `ω(n_s)`. Indeed let `r=⌊w/√(log w)⌋`. If there are ≥r small primes `≤L^{10A+9}`, take r of them. If there are ≥4r primes above `X^{1/w²}`, take the r smallest; the product is at most `n_s^{1/4}<X^.3`. In either case all candidate products are at most `X^.3`. Use the two prime ranges **separately**: `q≤L^{10A+9}` has reciprocal mass `log w+O_A(1)` and `X^{1/w²}<q≤X^.3` has mass `2 log w+O(1)`. Thus CRT over products costs `≪ (O_A(log w))^r/r!+O(X^.3/|U|)` per s (primes dividing `4sB` are impossible). This saves any fixed log power. On marked labels the K bands add just K. This proves (1), enlarging A at the outset if necessary.

**Interface to [COVER](COVER.md) §2 (`34d59edc1`), only `A=B=1` for (4a),(4b).** Fix `0<η≤.000005`, write `𝓜=[L²⁰,exp(L^{1−η})]` for the medium prime range, `D(t)=1−t+t log t`. Take `A=B=1`, `S=[1,L^.36]∩ℕ`. Outside `O(X L^{−.233})` b, there are at least `|S| L^{−D(.55)}` s with

    χ(n_s)=−1,     ω_𝓜(n_s)=⌊.5505w⌋,     ω(n_s)=(.5505+o(1))w,
    every prime of 𝓜 dividing n_s has exponent one.                      (4a)

Indeed the K bands all lie in 𝓜 eventually. Require F to insist on exactly `⌊.5505w⌋−K` prime divisors in `P₀∩𝓜` and none in `P₀∖𝓜`. The new symmetric function has reciprocal mass `(1−η+o(1))w` while the product over all `P₀` stays `L^{-1+o(1)}`. Thus

    μ=L^{−D(.5505)+.5505 log(1−η)+o(1)}.

The cost exponent `D(.5505)−.5505 log(1−η)<.121` is strictly below `D(.55)=.12118…`, and `.36−.121>.233`. Only asymptotically does the exponent margin (over `.00029`) absorb the `exp(−O(K))` fixed loss. Hence the profile theorem, the tail estimate above and a union bound over `s∈S, q∈𝓜` for `q²|n_s` (cost `≪X L^{.36−20}+X^{o(1)}`) prove (4a). For large w this supplies at least `.55w` and at most `.551w` medium primes. This is a count at **each** nonexceptional b irrespective of how a later choice is made among the s. With compatibility supplied separately, COVER §3 allows `.36<γ<.55 log 2` at these multipliers.

**Exact .55 variant (4b).** Under the same conditions, one can instead demand `ω_𝓜(n_s)=⌊.55w⌋` and exponent one on 𝓜, dropping the condition on total ω. Take `⌊.55w⌋−K` prime divisors in `P₀∩𝓜` and impose **no** condition outside 𝓜. Here `μ=L^{−(1−η)D(.55/(1−η))+o(1)}`. The cost is strictly below `D(.55)` for fixed η>0 in this range, since `t D(.55/t)` has derivative `1−.55/t>0` on `[1−η,1]`. This is again asymptotic only: the margin is about `2.25·10⁻⁶` at `η=.000005` and is not uniform as η approaches zero. Thus one again has at least `|S| L^{−D(.55)}` such negative bits outside `O(X L^{−.233})` b.

The result changes the population and the statistic in BIT §3; it does not prove a two-shift estimate at the original polynomial-size AP modulus. The inverse-density cost in the multiplier count is genuine in the displayed second-moment argument, even with arbitrarily good off-diagonal cancellation. For the remaining step one needs actual divisors of `bs` to supply all the local signs and a short root at the chosen `4bs−1` (or a different payment). A low number of factors there, or even the negative bit at many multipliers, is not that assertion.

## 6. Small scales: take the conductor saving on the large prime instead

**Extension (relative to Dirichlet GRH and Hughes as in §0).** Uniformly in

    (log p)^100 ≤ X ≤ p^.05,       L=log X,      w=log L,

all the sign and profile conclusions of §1 and §5, including (4a),(4b), hold with these parameters, and no change of exponents in L. Thus **both** the profiles and the exceptional-set bounds in (4a),(4b) are rescaled as in §0. The definition of the bands in §1 uses `log X` as before. COVER §2 at `34d59edc1` is stated only for `X=p^.05, L=log p`; using COVER or a combined descent at smaller X requires a separate check with `L=log X`. This section concerns the bit, not the supply of arrivals or the sign rank.

The §2.2 band-prime saving under `log x≍log p` is **replaced**, not applied outside that range. At polylogarithmic X the band primes may be far below `log p`; even if χ is +1 on every such prime, the argument below still works. The Q-prime factor in the mark W is essential here: `k>X^.18≥(log p)^18`.

**Proof.** We only need a restricted version of (2), again with prime p, `χ=(·/p)`, uniform in p, ν and the weights for fixed parameters. Here GRH is used only on the k-primes for χ twisted by the class and arc characters modulo d and q (combined modulus `pdq`). Keep §2's `x=MN′`, `l=log x`, band conditions, shifts and coefficients except for the following replacements:

* Instead of `log x≍log p`, assume `x^{10}≤p`, `log p≤x^{.011}`.
* Require that β on a subinterval of `(N′,2N′]` be supported on primes k in one residue class modulo `d≤l^C`, and equal there to `χ(k) k^{−σ+iτ}`, `0≤σ≤1, |τ|≤x^5`; zero elsewhere.

These β are 1-bounded and Z-sifted. The entire argument of §2.1 holds unchanged: on band primes χ is unimodular as `p≥x^{10}`; no conductor bound is used. **No change to the hypotheses of Hughes Thm 24 is needed**, in particular neither to κ nor to the band floor f.

For §2.2 use the same major arcs, character expansion and archimedean separation, but **replace** the band-prime cancellation there. First, for each fixed H, uniformly in the parameters of `B_λ`,

    meas{t∈[−x²,x²] : |B_λ(t)| > l^{−H}} ≤ x^{o(1)}.                (5)

This adapts the high moment of Hughes Lemma 34, using the whole product at once. In fact `B_λ(t)=Y^{-1}∑_{b∈𝒜∩[Y,4Y]} c_b b^{it}` with `|c_b|≪_K 1` and at most `4Y` terms. Put `j=⌊log(x²)/log(4Y)⌋≥1` since `2w_K≤l^ϑ` implies `log(4Y)≪_K l^ϑ<2l` for large x. Every product of j such b has at most `(j!)^K` ordered representations, by matching the primes separately in each of the disjoint bands. Thus the sum of squared coefficients of `B_λ^j` is at most `(j!)^K (O_K(1)/Y)^j`. Its length is at most `x²`; the mean value theorem for Dirichlet polynomials and Chebyshev bound (5)'s left side by

    ≪ x² l^{2Hj} (j!)^K (O_K(1)/Y)^j = x^{o(1)}.

Indeed `log Y≫l^κ`, `log Y≪_K l^ϑ`, so `j log l=o(l)` and `2l−j log Y≤log(4Y)+j log 4=o(l)`. Thus (5) is at most `x^ε` for each fixed `ε>0` and sufficiently large x; we use `ε<.03` against the squared prime-sum saving below.

Next in (8.13), for both copies and `|t|≤x²`, the normalized `N_β(t)` (respectively the copy with conjugated β) is `≪x^{−.015}`. To see this, expand the residue class modulo d on units (nonunits contribute nothing since `N′` exceeds d), and twist also by the rational-arc character of modulus q. Each resulting character keeps conductor divisible by p and has modulus at most `p d q` because `d q<p`. Apply the GRH argument of §2.2 to these prime sums, now with `|t±τ|≤2x^5`. Explicitly the bound before normalization is

    ≪ (N′)^{3/4} (log p+l) l^{O(1)}.

The dependence on `log p` is linear here: in truncated Perron at height comparable to `N′` the bound for the logarithmic derivative is `O(log p+l)` on the shifted contour and the integral with kernel `1/s` costs `O(l)`. Truncation error, prime powers and partial summation for `k^{−σ}/log k` add at most powers of l to this estimate. Even a square in `log p+l` would suffice since `N′≥x^{1/6}` and `1/24−2·.011>.015`.

The tail treatment of (8.13) in §2.2 uses only trivial bounds for `B_λ` and (8.14), so is unchanged. For the central t-range, on the complement of (5)'s exceptional set, (8.14) gives

    ∫_{|t|≤2x l^{H₀+1}, |B_λ(t)|≤l^{−H}} |B_λ(t) M_α^{(s₀)}(t) N_β(t)|² dt
      ≪ s₀^{-1} l^{H₀+4−2H}.

On the exceptional set use `|M_α^{(s₀)}|≪1/s₀` by counting multiples of `s₀`, `B_λ≪1`, and the prime estimate to obtain `≪s₀^{-2} x^{−.03+o(1)}`. This saves arbitrary log powers in (8.15) by choosing H large. Use (5) for each copy separately (at t and `s−t`); apply Cauchy in t and finish (8.13) exactly as in §2.2. This proves the restricted (2).

Finally in §3 take `C=4A+4` so the modulus `4suB` fits. Since `x≍Xsu`, `X≥(log p)^100` gives `x^.011≫(log p)^1.1≥log p` (in particular `log p≤x^.011` eventually), while `X≤p^.05` gives `x^{10}≤p^{.5+o(1)}<p`. The Perron separation multiplies β by `k^{-1/log x+iτ}` with `|τ|≤x⁴`; the other factors are unchanged or absorbed in α or a bounded scalar. Thus (3) follows from the restricted lemma. The CRT and tilt arguments in §§4–5 use only the sizes of X and `log X`, and hence work without further change. ∎
