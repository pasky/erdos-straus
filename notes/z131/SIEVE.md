# SIEVE — split semiprimes in a prescribed fan, and the short-root cost

## §0

Result: At each sufficiently large hard prime, for all b in §1 outside `O(X L^−A)` exceptions (any fixed `A≥1`), a polylogarithmic enlargement H of b supports a strict whole-debt drop between unrestricted minima at a label `4H−1` with **two large split prime factors only**. Compared with [SIGN](../z129/SIGN.md) §1 the point is the restriction on the label, not a better drop: four roots per square coefficient `G=l²` in (1) and only boundedly many labels per fixed such coefficient and short root. The supplied labels exclude much shorter exits even allowing changes of level and coefficient in the ranges (2).

Label: PROVED relative to Hughes [arXiv:2612.15815v1](https://arxiv.org/abs/2612.15815) (unrefereed), **adapting the proof**, not invoking the statement, of Theorem 28 with a non-admissible α. Estimate (3) is not a stated Hughes result or claimed to be covered by his Lean deposit. Inputs: §§4–7 (Theorem 24), §8 from Cauchy through the minor-arc estimate after (8.12), including Lemmas 31, 32, 35, then (8.13)–(8.15) replacing Lemma 30 by (4); Lemmas 22, 33, 34 and their inputs. Also Dirichlet GRH (external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed), including the analytic-log and Lindelöf bounds as in [CORREL](CORREL.md) §2.2 (`48288297a`) and [BIT](../z129/BIT.md) §3, Mertens, PNT, dimension-one linear sieve, Perron, divisor moments, CRT, Dirichlet approximation, z129 SIGN §1 and [CHARGE](../z129/CHARGE.md) §3. Deductions not formalized. No effective onset or priority assertion.

Scope: Not a decrease from b. The new lower bound on the debt of the supplied exits is **above** b. The enlarging factor is deliberately very large. An exceptional set, a coefficient outside (2), a different label or Type I can escape the short-root exclusion. No third drop, descent over levels, or ES conclusion.

Review: Independent cross-lab Opus [A](../../data/z131/xreview/REVIEW_SIEVE_OPUS.md) `00cfabd44` and [B](../../data/z131/xreview/REVIEW_SIEVE_OPUSB.md) `42393f69f`, both ACCEPT-WITH-FIXES at `999a12538`. A checked §§1, 2.2, 3–4 by hand, §2.1 against Hughes's coefficient handoffs, and both SIGN/CHARGE interfaces; toy replays: 3,607 second and 810 first levels, 2,443 lift identities and 22 Euler ratios. B checked §§3–4 line by line and §2 against Hughes §§2–3, 8–10 (adaptation at sketch level); 7,996 lift identities, 200 second and 300 first levels (initial smaller-scale first-level test violated `k₀<p`). Neither replay established minimality or tested the asymptotics. Neither independently verified the determinant method, linear-sieve or GRH inputs, or COUNT linkage. `4e557c060` subsequently added ε to the required margin for δ in §§1,3 only. That change and the present review edits were not re-audited.

Triage: NULL for STATUS (pointwise partial forcing and scoped range gap).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No split prime 3 mod 4 for a unit square. The twisting character in §2 must retain ramification at p.|
|F2 numerator eight|The coefficient 4 is square; `n=4H−1` uses exactly this numerator. No prediction for 131,241.|
|F3 composites|Primality in the conductor and gcd arguments; no prediction for 4545.|
|F4 restricted|Not an integral triple, much less ★, López or II₁. No restricted prediction at 409,2521,3361.|

All sampling holds p fixed, also near squares. The marks are put **on the multiplier**, not on the input. This permits arbitrary bias on b but does not estimate an arbitrary coefficient on the pair `(b,s)`.

## 1. Statement

Let p be prime in a Mordell class, `X=p^.05`, `L=log X`, `w=log L`, `J=⌊w/log w⌋`, `B=lcm(1,…,J)²`. At direct `0<k<p`, `k≡3 mod 4`, write `x=(p+k)/4`. Minimize the debt over

    T=1 (I) or p (II),     G|x,   u>0,    k|T+4Gu²,
    d=(u,x/G),   credit C=Gd,    debt c=u/d.

All parameters are positive integers and no bound is imposed on the competing credit or lift. At Type II call `n=(p+4Gu²)/k` the complementary label. By SIGN §1, `4C|n+1`.

**Theorem.** Fix `A,R≥1` and `ε>0`. For some fixed `δ=δ(A,R,ε)>A+R+ε+10`, let `Y=L^δ`, `Z₀=8BXY`. The implied constants and onset may depend on these parameters, including the resulting fixed Hughes parameters. Here R is only a debt-bound exponent, not Hughes's moment index or CHARGE's root energy. For sufficiently large p, outside `O(X L^−A)` integers `X<b≤2X`, there are `≥Y/L^{1+o(1)}` distinct multipliers `s=B a`, `Y<a<5Y`, with these simultaneous properties:

* `H=bs`, `n=4H−1∈(Z₀,2Z₀]`, `n=q r` with primes `Z₀^.23<q≤Z₀^.27`, r prime, and `−p` square at **both**. The mark a is a product of one prime from each of a fixed number of disjoint bands. Every mark prime exceeds `L^{4(A+R+10)}`.
* There are Type II lifts attaining the unrestricted minima with (credit, debt)

      (1,H) → (H,c),         Z₀/L^{1+A+ε} < c ≤ n/(J+1).           (1)

  Thus a strict drop for large p. The label at the second level is n, its coefficient is a square `G=l²`, `1≤l≤J`, and `c²≡−4p l² mod n`. The lower bound in (1) holds for **all** positive solutions of this congruence, simultaneously for these l. The exhibited c's across all the b and a can be taken to include `≥ Z₀/L^{1+o(1)}` distinct integers.
* At this n, **every** Type II lift, even at another direct k and with arbitrary positive G, of debt `h′≤b L^R` satisfies

      j min(G,d) > Y/L^{A+R+3},       j=H/(Gd).                    (2)

  In particular, if its credit is divisible by `b v` for **any one** prime `v|a`, then `min(G,d)>L^R`. This includes the case of credit H. We do not exclude every credit divisible just by b.

Here and below the notation `≥Y/L^{1+o(1)}` allows losses by fixed powers of w. The statement can be applied to b selected from an arbitrary inverse-log population, e.g. actual [COUNT](COUNT.md) §1 arrivals (`1aff9c7d1`), choosing A larger than the loss. It can therefore also be used to send **b itself** to a new minimum c, crediting b and without summing over a large bank of possible g in `n|c²+4pg`. But that arrow is a rise. The descending arrow in (1) starts at H instead. We use no input about the distribution of the earlier arrival *within* the good b.

## 2. A marked split-semiprime estimate

Use local notation `z` for the large analytic scale, `log z ≍ log p`, `p>z²`, `l₀=log z`, `κ=.05`, `ϑ=.2`, `Z=exp(l₀^{1−κ})`. All uses of powers of `l₀` are with fixed exponents. Put

    Λ_ω(m)=c_ω 1[P⁻(m)>ω],    c_ω=∏_{v≤ω prime}(1−1/v)⁻¹,
    P(m)=(log m) 1[m prime] (1+χ(m)),    χ(m)=(−4p/m),
    W(n)=∑_{q m=n, z^.23<q≤z^.27} P(q)P(m).

The symbol is Kronecker. On `z<n≤2z`, W is supported on exactly the desired split products, with weight `≍l₀²`. For a given fixed `D>1`, take `K,C₀,E₀` sufficiently large as below, `ω=l₀^{E₀}`. Use the first K Hughes bands with `w_i=16^{i−1} C₀ log l₀`, prime intervals `(exp(w_i),exp(2w_i)]`. Let 𝒜 consist of products of one prime from each, with any multiplicative 1-bounded weights ξ there, and take arbitrary 1-bounded γ. Put

    F(N)=∑_{a h=N, a∈𝒜} ξ(a) γ(h).

**Claim.** With `M₀=∑_{z^.23<q≤z^.27} P(q)/(q−1)` over primes, uniformly in the weights,

    ∑_{z<n≤2z} F(n+1) [W(n)−M₀ Λ_ω(n)] ≪ z l₀^{−D},             (3)
    M₀∼.04 l₀.

We can increase `C₀` by any fixed amount after choosing the other constants. This is not a twist of Hughes's prime theorem on the output primes: twisting its Type I sums by χ would create a new problem. Keep **one large prime** as the rough short variable, and model only the other. The shift in the determinant is exactly 1.

### 2.1. Replace the longer prime

Replace `P(m)` by `Λ_Z(m)` at cost `O(z l₀^{−D})`. Here are details of the §8 modification (equation numbers of Hughes). Use dyadic boxes `m∼M`, `q∼N′`, `MN′≍z`, both at least `z^{1/6}`. A truncated Perron cut on `mq` at half-integer endpoints, line `1/l₀`, height `z⁴`, costs `O(l₀)` in coefficient mass and negligible error: the cost per pair is `O(z^{−3})` times divisor and log factors. Absorb the negative real powers of m,q by partial summation on the intervals. We need arbitrary fixed log savings with

    α_m=(P(m)−Λ_Z(m)) m^{iv},    β_q=P(q) q^{iv},   |v|≤z⁴,

on any subintervals of the boxes, also cutting q to the stated band. In Hughes's Theorem 28, α is **not** admissible. Use his proof on pp. 30–36 only through the estimate for `Q_Y^ξ−Q_Y^{ξ,maj}` immediately following (8.12). This needs just the support, log bounds on the two coefficients and Z-roughness of β. In detail the shared-prime and zero-determinant costs use absolute divisor moments, the primitive-position test uses the rough variable (our q), (8.3)–(8.4) use the endpoint values and sup bounds, and the trace and bad-state bounds involve no coefficients. Here `‖α‖∞≪l₀`, not necessarily ≤1. Dividing α by a constant times `l₀` first shows that the extra `O(l₀²)` in (8.1), (8.4), (8.11) and (8.12) is absorbed by increasing Hughes's saving exponent `E*` before fixing K. These steps hold at the indicated lower band start in §10, with the same shift 1, and give any needed log saving by taking the moment parameters, then K, then `C₀` large. Compare [CORREL](CORREL.md) §2.1 (`48288297a`), which instead extends the shifts.

For the remaining major arcs we use (8.13)–(8.15) directly; both coefficients are supported on Z-rough numbers, so the small-prime parts `s₀,s′₀` at the arc denominator equal 1. For any fixed `H₁,H₂>0`, any character ψ of modulus `≤l₀^{H₁}` and `|t₁|≤2z⁴`, we have

    ∑_{m∈I} (P(m)−Λ_Z(m)) ψ(m) m^{it₁} ≪ M l₀^{−H₂}             (4)

uniformly on the m-subinterval I. To check this, the prime sum has main term `1[ψ principal] ∫_I y^{it₁}dy` and error `≪ M^{3/4} l₀^{O(1)}` by Dirichlet GRH. The twist χψ is nonprincipal by ramification at p. Use Perron on the logarithmic derivatives at half-integer endpoints with height `z⁶`, moving to `3/4` and retaining the pole of the principal character. At distance at least `1/8` from its possible pole the logarithmic derivative on this contour is `O(log(p z^{11}))` by the analytic-log argument of CORREL §2.2 (remove the pole first, e.g. by `(s−1)/(s+1)`); prime powers and adjusting endpoints are negligible.

For the rough sum expand `1[P⁻(m)>Z]` with Möbius weights on divisors e supported through Z. Truncate at `e≤z^.01`: the absolute sum of omitted incidences is `≪ M l₀^{O(1)} exp(−.01 l₀^κ)` by Rankin with exponent `1/log Z`, using the Euler product `∏_{v≤Z prime}(1+v^{−1+1/log Z})≪l₀^{O(1)}`. For the multiples of e, use Perron on `L(s−it₁,ψ)` with the same height and shift on the variable `m/e`. The error per e is `≪ (M/e)^{3/4} z^{o(1)}` by the GRH Lindelöf bound on `σ≥3/4` away from the pole (also follows by the three-circle argument of [BIT](../z129/BIT.md) §3 after pole removal). Endpoints can again be moved to half-integers in the **integration limits** at cost `O(1)` in the main integral. Truncation errors on the initial line in both Perron uses are `O(l₀^{O(1)})` or smaller, by distance `≥1/2` and absolute coefficients `O(log(2m))`. The errors are negligible on summing since `M≫z^.72`. Only principal ψ gives a main term, with factor

    c_Z (φ(d)/d) ∑_{(e,d)=1, P⁺(e)≤Z} μ(e)/e = 1,

where d is the modulus of ψ and the same Rankin estimate allows untruncation. This proves (4).

In Hughes's major-arc proof, (4) gives the needed `M_α(t₁)≪l₀^{−H₂}` throughout `|t₁|≤z²` after the shift by v. Specifically (8.14) first handles the tails of (8.13). Extract the first band in `B_λ` as on p. 37 (smooth Mellin transform of norm `≪l₀^{2A₀}`, with `A₀` the arc parameter). For the resulting dyadic `P_s(t₁+u′)` bounded by `l₀^{−A_s}`, (8.14) again applies. On its large-value intervals Lemma 34 bounds the sum of the suprema of `|N_β|²` by a fixed log power, uniformly in `u′`. Thus (4) replaces the use of Lemma 30 in (8.15); taking `A_s,H₂` sufficiently large covers every log loss including arc and character counts. The same proof applies to the conjugate copy. This proves the claimed replacement.

### 2.2. The remaining Type I sum

Expand `Λ_Z(n/q)` on `e≤z^.01` as above. The tail still saves all log powers: `|F(n+1)|≤τ(n+1)`, and its second moment is `O(z l₀³)`. The unweighted omitted incidence mass summed over q is `≪ z l₀^{O(1)} exp(−.01 l₀^κ)` by counting multiples of `qe`; each n has at most `τ(n)^2` incidences. Cauchy with ordinary fixed divisor moments (or Hölder) absorbs F and the multiplicities. Apply Hughes Lemma 22 at shift 1 to `N=n+1` with weights at `y=qe` equal to `P(q)c_Z μ(e)`, zero elsewhere. Here `y≤z^.28`, q is uniquely identified, and the weights have a fixed log bound. Also apply it to `Λ_ω(n)` with `y=e` and the same truncation (`ω≤Z`).

Use conductor cutoff `R₀=l₀^{B₁}` for `B₁` sufficiently large for the errors of Lemma 22, then `E₀>4B₁+2D+20`, finally `C₀>10B₁+E₀` and large enough for §2.1. For `r≤R₀`, the low-conductor coefficient `V_r(N)` of the first sum is

    (∑_{q∤N} P(q)/(q−1)) c_Z ∑_{r|e, (e,N)=1, P⁺(e)≤Z} μ(e)/φ(e),

with the indicated q range; the second coefficient is the same e-expression with ω instead of Z and no q-factor. Restoring the tails here costs `O(l₀^{O(1)} exp(−.01 l₀^κ))` by Rankin, since `1/φ(e)` on squarefree e just replaces `1/v` by `1/(v−1)`. The q-factor is `M₀+O(z^{−.23}l₀²)` uniformly since N has boundedly many such prime divisors; GRH and partial summation give `M₀∼.04 l₀`.

For odd N, `n=N−1` is even and `W(n)=Λ_ω(n)=0` in our range. Both restored main-term coefficients vanish for each primitive character: the factor at 2 is zero unless `2|r` but `4∤r`, and there is no primitive character of such conductor. For even N both e-expressions vanish unless r is squarefree and `(r,N)=1`. For squarefree r with `(r,N)=1` and even N their ratio (Z version over ω version) is

    ∏_{ω<v≤Z prime, v∤N} (1−1/(v−1)²) · ∏_{ω<v≤Z prime, v|N} v/(v−1)
      = 1+O(l₀/ω).

Indeed extract the primes dividing r first; the absolute sizes are `≪ l₀²` by Mertens. Thus summing all errors over `≤R₀²` primitive characters and `∑|F|≪z` proves (3).

## 3. Multipliers with a preceding lock

Take `z=Z₀`, `h=4B b`. The choice of constants is non-circular: choose the auxiliary prime range exponent T₀ first, then `D>A+5T₀+20`, then the constants of (3), enlarging `C₀` as necessary. Set

    δ=(3/2) C₀ ∑_{i=1}^K 16^{i−1},    Y=L^δ.

Thus `l₀∼L` and `exp((3/2)∑w_i)∼Y`. For all h here the range `z<ah−1≤2z` forces `Y<a<5Y` (allowing `b=2X`). As in Hughes Corollary 37, for every product a′ of one prime from each of the first `K−1` bands, the permitted last primes lie in the interval `((z+1)/(a′h),(2z+1)/(a′h)]` of endpoint ratio `≥3/2` wholly in `(exp(1.4w_K),exp(2w_K)]`: the earlier log floors sum to at most `w_K/15`. Ensure `δ>A+R+ε+10` and band primes exceeding `L^{4(A+R+10)}` and `L^{3T₀}` by enlarging `C₀`.

Use primes t in `(L^T₀,L^{2T₀}]`, `t≡3 mod 8`, split for `−p`, with `(t+1)/4` free of primes `≤L^3`. Their reciprocal mass is `≫1/w` for a large fixed T₀. Indeed on every full dyad at V in this range, sieve the primes t of that class and sign against `−1 mod v` at odd primes `v≤L³`. The projected GRH error in log weights at each squarefree modulus d is `O(√V L²)` (twist at p independent of the mod-8 condition and d). The relative density is `1/φ(d)` with dimension one by Mertens. Use the lower linear sieve at level `L^{30}`; the summed error is negligible for e.g. `T₀=100`, giving `≫V/(w log V)` primes per dyad. Sum the reciprocal lower bounds. For each b remove t sharing a factor with b or with `(t+1)/4` sharing one with b, i.e. require `(b,t(t+1)/4)=1`. This loses `O(L^{1−T₀}+L^{-2}w)`: b has `O(L)` prime factors and those dividing `(t+1)/4` must exceed `L³`, so count integers on each dyad in their progressions. Thus the same lower reciprocal bound holds uniformly.

For each remaining t prescribe a unit class `a≡j_t(b) mod t` for which `p+4H²≡0 mod t`, `4H≢1 mod t`: use either root for `H=Bba`, avoiding at most one. Let `U_b(a)` count successes t in these classes. Then with the a range and marks above,

    ∑_a Λ_ω(ah−1) U_b(a) ≫ Y/w²,       ∑_a Λ_ω(ah−1) U_b(a)² ≪ Y w.        (5)

For the first inequality fix t,a′. The last prime variable at scale `P≍Y/a′` must lie in one reduced class modulo t. Sieve it against `v|ah−1` for primes `v≤ω`: the forbidden classes are absent for v dividing h, at t by the orientation, and otherwise one unit class, with density `1/(v−1)`. Here 2 divides h, a′ has no prime factor `≤ω`, and `t≤L^{2T₀}<ω` by `E₀>2T₀`, so `4H≢1 mod t` is needed to survive the sieve. Use the dimension-one lower sieve at level `ω^{10}`; GRH errors from the progression theorem for primes are `O(ω^{10} √P (log P)^2)` in log weights, negligible against `P/(t log ω)` by increasing `C₀` after `E₀,T₀`. The sieve product is `≫1/log ω` by Mertens. Thus after multiplying by `c_ω` the contribution is `≫P/(t w)`. Sum over a′ by Mertens and then over t. For the second inequality bound `Λ_ω≪w` and use `O(Y/[t,t′])` integers by CRT for pairs, including equal primes, since `Y>L^{4T₀}`. Their reciprocal lcm sum is bounded by Mertens.

We can transfer both estimates to W multiplied on the model side by `M₀`. For either power i of `U_b`, the sum over b of absolute errors is `≪ L^{4T₀} z l₀^{-D}`: expand the at most `L^{4T₀}` tuples, detecting each class on a by character orthogonality at their lcm. Its character value on the target, eligibility in b and the phase of the total error all go into γ at `h=4Bb`; the character on a supplies ξ. The averaged character mass for each tuple is 1. Hence outside `O(X L^−A)` b both errors are `≤Y` since `B≤L^.03` by PNT. Cauchy on (5) now gives

    ∑_{a: U_b(a)>0} W(ah−1) ≫ Y L/w⁵.

Each label has weight `O(L²)` and so there are `≫ Y/(L w⁵)` qualifying a at each such b. The factor at p was used on the primes themselves, not deduced on the selected set from the sign of their product.

## 4. Root size, reverse count, and actual minima

For each surviving pair take a qualifying t. Since no prime of B or a divides `(t+1)/4`, we have `(H,(t+1)/4)=1`. Thus `k₀=(p+4H²)/t` gives `x₀=(p+k₀)/4` with `(H,x₀)=1` by `t x₀=p(t+1)/4+H²`. Indeed `p≡1 mod 8`, `t≡3 mod 8` and `4|H` give `k₀≡3 mod 8`, and `4H²=o(p)` with `t≥3` gives `0<k₀<p`. Thus it is direct, and CHARGE §3 gives minimum H at `G=1,u=H`.

At n both prime factors split. Pick **any** unit root `ρ²≡−4p mod n`. By Dirichlet approximation choose `1≤l≤J` and `0<c=|l ρ−i n|≤n/(J+1)`, reducing by `(l,i)` first if needed. Since `l|H`, `(l,n)=1`, so `(c,l)=1`. Put

    G=l²,    d=H/l²,    u=d c,    k=(p+4Gu²)/n.

The congruence `4H≡1 mod n` gives integrality. Then `x=H V`, `n V=p+d c²`, hence `(c,V)=1` and the exhibited gcd is d. Extracting the square gives `G′=1,u′=lu=Hc/l`, `(u′,x)=H/l`, so the debt is unchanged. For both displayed levels `k≥p^{.95−o(1)}`, `x/k≤p^{.05+o(1)}`, the root energy `Gu²≤p^{.2+o(1)}` and the debt `≤p^{.05+o(1)}`. They are `3 mod 4` and strictly between 0 and p. The two left sides of CHARGE §3 (2) are at most `p^{.7+o(1)}`. Thus the second debt, too, is the unrestricted minimum (automatic for 1, which we exclude next).

**Counting reversals.** We may discard `O(X L^−A)` b so that each b has at most `O_A(w)` distinct prime factors from the K bands. Indeed the reciprocal mass is bounded, and for `m=⌈w⌉` distinct such primes the sum of the divisibility bounds is at most `O(X) (O_K(1))^m/m!` since every product is `exp(O(w²))=X^{o(1)}`. For remaining pairs each n determines `H/B=ba`, hence has `O_{K,A}(w^K)` representations by `(b,a)` since each band contributes at most `O_A(w)+K` factors.

For fixed `c≤2Z₀` and `l≤J` the possible n divide `c²+4p l²` and consist of two primes `≥Z₀^.23`. There are **O(1)** choices by size, uniformly: at most `binom(87,2)` for large p, since `Z₀^.23≥p^.0115`, `88·.0115>1` and the dividend is `≤p^{1+o(1)}`. Thus pairs admitting even one root below or at the lower threshold of (1) number `≪ Z₀ L^{−1−A−ε} w^{K+1}`. Since `B=L^{o(1)}` by PNT, deleting b losing half their supply to these pairs costs `O(X L^−A)`. Likewise even a constant fraction of the remaining pairs yields at least `X Y/(L w^{O_K(1)})=Z₀/L^{1+o(1)}` distinct debts.

For completeness the same counting test works without specifying the particular lifts. With credit C, debt h′ and complementary label n, necessarily

    n | h′² + 4p G j²,        n | d h′² + p j,        j=H/C.

The first follows from `n|p+4Gd²h′²` and `4Gdj≡1`; multiply by d for the second. For fixed `h′≤2X L^R` and any `j,G` or `j,d` with product at most `Z₂=Y/L^{A+R+3}`, either dividend again has O(1) possible n by its size. There are `O(Z₂ log(2Z₂))` choices of the pair. Thus `O(X L^R Z₂ w^{K+1})` pairs `(b,a)` could fail (2), and deleting b losing another quarter of the supply costs `O(X L^−A)`. If `b v|C`, then `j≤B a/v≤5BY/v`, yielding the assertion about the marked credit. This proves the simultaneous conclusions with `J=⌊w/log w⌋`. ∎

The loss at one prime is explicit: though the two split signs are forced, locating a root of size `≤b` in the family `G=l²,j=1` requires exceptional placements on at most `O(X w^{K+1})` pairs against the guaranteed `≫XY/(Lw⁵)`. The resulting upper bound does not rule out isolated hits. In particular (2) leaves both the genuinely mixed allocations and the last credit slot `C=b` open. No result here forces payment at debt one.

**Assessment (before deleting short roots).** Model the four roots per l as uniform modulo n. At `Y/L^{1+o(1)}` labels per b the expected number of incidences with `c≤b` in this square family is then of order `J/(B L^{1+o(1)})→0`, since `4b/n≍1/(BY)`. This model suggests *absence* for most b, not a route to force a hit per b. Conversely, if one had `Y′` effective mixed trials per label with comparable short-root probability, the analogous expectation per b would be `Y′/(B L^{1+o(1)})`, reaching one at `Y′=B L^{1+o(1)}`. This is far below the cutoff in (2): a per-label deletion can throw out the rare useful labels for each b. Treating a budget `j min(G,d)≤Y′` as that many trials is only an optimistic comparison, not a count: `Gdj=H` restricts the available pairs, and neither their number nor their root statistics are supplied by (2).
