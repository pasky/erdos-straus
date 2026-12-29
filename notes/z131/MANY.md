# MANY — split labels across a planted family of corrections

## §0

Result: At fixed p, `L=log p, w=log L, d∼.002w/log w`, on a progression with a bank `D|b` of d primes, the all-split test gives credit `bs` with `s=L^{log 2+o(1)}` and minimum debt `X/4<c<X/2<b/2`. Failure on a prescribed incoming prime-factor cell of model mass π costs at most `π 2^{−2d/3+o(d)}+O(L^{−20})`; the relative factor is `exp(−Θ(w/log w))`, not a fixed log-power saving. §1 alone need not start at an incoming minimum b.

Result (§6): For p in the six Mordell classes, `D|v,D|B`, squarefree `g₀` with `log g₀=o(d)` and MANY's 𝓜* used as MESH's M, at least an `L^{−(2 log 2−1)−o(1)}` fraction of the progression are actual arrivals b giving **two** strict decreases `(1,H) → (H,b) → (bs,c)`.

Label: PROVED relative to [INTERSECT](INTERSECT.md) §1 (1) `23d29bcd8` (same statement after local repair `92b2e8b0c`), §6 also relative to [MESH](MESH.md) §§1–5 `dd56f954c`, and their inputs. Both notes record `Review: none` at these pins. In particular the signed estimate is **conditional on the correctness of (H)**, via the adaptation of Hughes [arXiv:2612.15815v1](https://arxiv.org/abs/2612.15815) §§4–9 **proof internals**, not his theorems as stated. Relative also to Dirichlet GRH (external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2, unrefereed), Mertens, CRT, Hensel, reciprocity, Stirling, Chebyshev, Markov, the dimension-one lower linear sieve, bounded differences, [CORREL](CORREL.md) §§2–3 `5b03c1cca` (prime-character and Perron estimates), [COVER](COVER.md) §§1–2 (Cauchy–Davenport and shift formula (2)) and [CHARGE](../z129/CHARGE.md) §3. All references to [WIDE](WIDE.md) are to the method in §§3,7,8.2–8.3 `643c46606` (updated note `eab23f878`); we repeat the separation, inversion and sieve arguments here and do **not** infer (H) from WIDE. Sibling links resolve upon integration.

Scope: No third drop, count of distinct c, payment or ES. No independence of the selected output from the input cell or from the incoming root selection. The full relative saving needs π large enough to absorb the absolute remainder (e.g. `π≥L^{−20}2^{2d/3}`); §6 separately handles rare profiles. Ineffective and numerically vacuous: even the comparison `w^.98≤.075d` behind §5 needs `log w` of order 800 on the large-w branch (`500 log w · w^{−.02}≤.075` is necessary). This is not a sufficient onset.

Review: Cross-lab Opus, all ACCEPT-WITH-FIXES. [A](../../data/z131/xreview/REVIEW_MANY_OPUS.md) `46baf2d92`, [B](../../data/z131/xreview/REVIEW_MANY_OPUSB.md) `8ece270e2` and [C](../../data/z131/xreview/REVIEW_MANY_OPUSC.md) `da2ffca04` checked §§1–5 at `24920c116` conditional on (H), including the INTERSECT statement match, separation, CRT, moments, growing spacing parameters and lift; A and C also checked the near-period argument. [D](../../data/z131/xreview/REVIEW_MANY_OPUSD.md) `2e4db1e41` checked §§1–6 at `889501821`, including the widened D range, cutoff and mask fixes and §6 weight conversion against MESH's stated interface. Toy checks included share expansions and lift identities (A,B each 300 instances; C 2,219 roots; D 5,810 roots), inversion (A–C), spacing (A,C) and mask exclusions (D). No independent proof of INTERSECT, Hughes, MESH, the inherited analytic estimates or asymptotic-scale test. The reviews used INTERSECT `23d29bcd8` and WIDE `643c46606`; no independent re-review of their subsequent repairs or the edits below.

Triage: NULL (partial transfer input).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|The signed prime twist needs ramification at p. At a unit square the product sign is impossible by `(g/n_s)=1` and `n_s≡3 mod 4`.|
|F2 numerator eight|The label `4bs−1` and square coefficient 4 in the root congruence are used; no even-factor conclusion at 131,241.|
|F3 composites|Primality in the twists and gcd; no conclusion at 4545.|
|F4 restricted|Not an integral solution, let alone ★, López or II₁ at 409,2521,3361.|

All sampling holds p fixed, including near squares. The large counts are of unpaid minima. The final divisor problem stays tied to the level.

## 1. Parameters and result

For a sufficiently large prime `p≡1 (4)` use natural logs and put

    L=log p,   w=log L,   X=p^.05,   d=⌊.002 w/log w⌋,   z=2^{w−d/3},
    Z₀=X^{1/w²},    Q=(X^.18,X^.19] on primes,    n_s=4bs−1.

Let D be the product of **any** d distinct primes in `[w²,2w³]`; `D≤L^.007`. Use any progression `b≡v mod B` with `D|v, D|B, B≤L^.01`, and let `ℙ,𝔼` use uniform b on this progression in `(X,2X)`. Take `s∈𝒮=(z/2,z]∩ℕ`, `g|D`, `λ_g(r)=(−pg/r)` on odd primes r.

Take `K=⌈w^.3⌉` prime bands `P_i=(exp(w_i),exp(2w_i)]`, `w₁=exp(w^.7)`, `w_{i+1}=16w_i`. Set

    η=w^{−.02},   N=⌈w^.1⌉,   h=(1−η)/N,   j=⌊h w⌋,
    𝓜*=[L^C, exp(L^{1−η})] on primes, outside the K bands.

Here `C≥10⁹` is fixed; one can further delete any primes of total reciprocal mass ≤ a fixed constant. Partition by `(log log r)/w` in `((i−1)h,ih]`, `1≤i≤N`. For a **fixed** integer `1≤g₀≤L` let Φ be any Boolean test of the two sets of primes in 𝓜* dividing `F=b²+4pg₀` and b respectively. Let π be its probability with independent uniform b-digits at the primes (use the **same** digit for both tests at each prime). In particular one may take `g₀=1` and prescribe just the block counts for F.

**Theorem.** By INTERSECT (1) in the form (H), with exceptions of mass

    ℙ(Φ and failure) ≤ π 2^{−2d/3+o(d)} + O(L^{−20}),                 (1)

there are `≥2^{2d/3−o(d)}` **distinct s** with some `g|D` such that:

* Every prime factor r of `n_s` has `λ_g(r)=1`. In particular `(n_s/p)=−1`.
* The primes of `n_s` through `Z₀` are exactly j distinct primes in each 𝓜* block and one in each band, all to exponent one. There are also two or more distinct prime divisors in Q. In particular there are `Nj=w−o(d)` exact 𝓜* primes.
* The roots of `c²≡−4pg mod n_s` meet every open arc of normalized length `2^{−w+d/6}`. In particular one may take `X/4<c<X/2` and a Type II lift at the complementary label `n_s`, with **credit bs, unrestricted minimum debt c**.

There are no other prime factors through `Z₀`, including at any further deletions from 𝓜*. More explicitly, for a sufficiently large fixed constant `C₁` put

    T_* = 2^{2d/3} exp(−(1−log 2)w^.98 − C₁(w^.3+d/log w)).

Failure means fewer than `T_*` distinct s satisfying all three bullets. The first term on the right of (1) can be taken as `π/T_*`. The errors are uniform in the indicated choices, not a simultaneous assertion for adaptively chosen tests. If the cells are the count profiles of F with counts `t_i h w` and total ≤`100w`, then

    π ≤ exp(−w∑ h(1−t_i+t_i log t_i)+o(d)).                         (2)

Indeed the hit masses are `hw+O(log w+K)` per block by Mertens and GRH as in §3 below. Take the no-hit product and use ordered hits with weights at most `(1+(−p g₀/r))/(r−2)` divided by the factorials. The total log loss in replacing the block masses by `hw` is `O((N+100/h)(log w+K))=o(d)`, even for this uneven profile. We use `0 log 0=0`. There are `exp(O(N log w))` profiles. For charging an arbitrary large weight it is necessary to control the absolute remainder in (1) too.

## 2. Analytic input and signed off-diagonal

Notation is local: `m,k,x,ξ` in the determinant are not the total mean of §§3–4, the level and denominator variable of the final lift, or the spacing tolerance in §5. In (4) and (7) q denotes a moment order. The bank size d is never a gcd here. Use WIDE's notation for `𝒜` (products of one prime per band). For distinct s,u let `Φ_{su}` be Φ evaluated with the digits at primes dividing `(1+64p g₀ s²)(1+64p g₀ u²)` declaring no hits. The input from INTERSECT §1 is the following restricted form.

**(H).** For distinct `s,u∈𝒮`, `x=MN′≍Xsu`, `M,N′≥x^{1/(2w²)}`,

    ∑_{a∈𝒜,h′≥1} ξ(a) γ(h′) ∑_{mk+u−s=a h′} α_m β_k Φ_{su}((mk+u)/(4su))
        ≪ x L^{−200}.

Here α is 1-bounded on `(M,2M]`, γ arbitrary 1-bounded, ξ a product of 1-bounded weights on band primes; β is supported on primes in an interval in `(N′,2N′]` and one class modulo `4suB`, there equal to `λ_g(k) k^{−σ+iτ}`, `0≤σ≤1, |τ|≤x⁵`. Read the rational argument at the primes of 𝓜*. Indeed `x=p^{.05+o(1)}`, `ν=u−s` is nonzero of size `≤L`, `4suB,g≤L^{10}`; `L^{1−η}=L/exp(w^.98)`. At a retained prime the marks in `mk=4su b−u` are the at most three classes from `b=0` or `b²=−4p g₀`; these avoid 0 and `−ν` precisely by the indicated exclusions. This fits INTERSECT (1), including the λ twist. In the target averages replacing Φ by `Φ_{su}` changes the test on mass `O(L^{1−C})`, by CRT since there are `O(L)` excluded primes. The truncations below make this harmless.

For weight definitions initially allow higher powers of 𝓜* primes. Write `I_s` for avoidance in `n_s` of all primes through z. On `(z,Z₀]` require just the stated lists (including exact exponent one on bands) and splitting at all hits for g. Let `M_{sg}` be this indicator times the number of unordered pairs of distinct Q-prime factors, bounded by an absolute constant. Put

    W_{sg}=I_s M_{sg},    R_{sg}=∏_{r|n_s, r>Z₀ prime}(1+λ_g(r)),
    E_{sg}=W_{sg}(R_{sg}−1),    T_{sg}=W_{sg} R_{sg}.

Then for distinct s,u and **any** `g,g′|D`,

    |𝔼 1_Φ E_{sg} E_{ug′}| ≪ L^{−40}.                              (3)

Here and below the key cofactor bound, writing `a_s=ω_{>Z₀}(n_s)`, is

    2^{q a_s} ≤ 2^{20q} ∑_{e|n_s, e≤X^.06, e squarefree, P⁻(e)>Z₀} 2^{20qω(e)}.      (4)

Take the smallest `⌊a_s/20⌋` primes, of product at most `n_s^{1/20}`. Include `e=1`. For fixed q the expectation is `w^{O_q(1)}`: divisibility by e costs at most `2/e`, and `∑_{Z₀<r≤X^.06}1/r=O(log w)` on primes. For `1≤q≤.04 log w` the same bound in log is `O(q+2^{20q}log w)=o(d)`.

For (3) expand the first `R−1`, as in WIDE §8.2, into

    ∑_{k|n_s prime, k>Z₀} λ_g(k) C_g(n_s/k),
    C_g(t)=∑_{e|t squarefree, P⁻(e)>Z₀} λ_g(e)/(1+ω(e)),

with multiplicative extension. This gives each nonempty subset unit total share off the squares above `Z₀`. For either formula, including absolute values inside the sum, the bound is `≤2^{1+a_s}` even on squares: for the latter use `a_s∑_j binom(a_s,j)/(1+j)≤2^{1+a_s}`. Large squares occur on mass `O(Bz/Z₀)` by counting all integers up to `8Xz`; they are negligible by (4) and Cauchy. Truncate `C_g` and the second `R−1` at absolute value `L⁵` (zero above it); either truncation requires `max(2^{a_s},2^{a_u})≥L⁵`. Indeed with `Z=max(2^{a_s},2^{a_u})`, the absolute cost is `≪𝔼 Z² 1_{Z≥L⁵}≤L^{−50}𝔼 Z¹²≪L^{−45}` by (4) at q=12. This uses the maximum to avoid a mixed Hölder loss. The truncation on the second side depends only on the cofactor after removing the bands.

Set `mk=u n_s`, `mk+u−s=s n_u=a h′`, splitting k by its class modulo `4suB` and inside/outside Q. The class `mk≡u(4sv−1) mod 4suB` now fixes a class of m and forces `u|m`. On m put the truncated `C_g(m/u)`, `I_s` and the first small tests, including the first bands. The Q-pair count is that of `m/u` plus, if `k∈Q`, its Q-prime count, off the large squares. This formula extends to squares with bounded count and the same negligible error. In particular `m/u` has a Q-prime when used. On a put the band splitting indicator for `g′`. Require `s|h′`, no band prime dividing `h′/s`; all other tests on the u side, including Q-count and truncated `R−1`, apply to `h′/s`. Thus the band factorization there is unique and no small prime of either label has been lost, since k exceeds `Z₀`.

The small tests in α and γ can involve residues at the marked primes. They are fixed functions of m and h′ alone, **not** functions chosen using the observed marks of `mk`: at those primes label divisibilities correspond to `mk≡0,−ν`, which are not marks. Thus we use precisely the uniformity in arbitrary fixed endpoint coefficients in INTERSECT (1), respecting its closing restriction. This is the separation in WIDE §§3,8.2 with the two g's allowed to differ. For dyadic m,k we have `x≍Xsu` and lengths `≥X^.18/2, Z₀/2` respectively. The interval condition on mk separates by CORREL §3's truncated Perron at half-integer endpoints and height `x⁴` (mass `O(log x)`, box error `O(x^{−2} L^{10})`); Φ stays on the product. The coefficients cost `O(L^{10})` after restricting to the stated size ranges. Allow `O(suB)` classes, `O(L²)` dyad pairs, `O(L)` Perron mass and `O(suB)` for conversion from x to progression length. Since `suB≤L^{1.41}`, even including coefficients this costs `O(L^{16})`. Thus (H) suffices for (3).

## 3. Unsigned moments under the incoming test

Let `m_g` denote the expectation of `M_{sg}` in the independent model for the divisibility of one integer (digits uniform, including the band-square law). For `g≠g′` let `m_{gg′}` denote the analogous mean with both splitting requirements, counting Q-pairs only once. Uniformly

    log m_g     = −w log 2 − (1−log 2)w^.98 + O(w^.3+w^.1 log w),
    log m_{gg′} = −2w log 2 − (1−2log 2)w^.98 + O(w^.3+w^.1 log w).     (5)

Indeed the no-hit product over `(z,Z₀]` gives log `−w+O(log w)`. In each 𝓜* block take j distinct choices with weight `1/(r−1)` on allowed primes. The masses are `hw/2` or `hw/4` with errors summing in absolute value to `O(K+log w+N)`: remove the bands and lower cutoff and use Mertens and GRH partial summation on the remaining intervals before any extra deletions. The log-weighted prime error `O(√y log²(p²y))` suffices since `y≥L^C`. The two individual characters are nonprincipal at p and their product is nonprincipal because `gg′` is nonsquare. Repetitions in the ordered sums before dividing by `j!` have negligible relative cost by the tiny maximal atom and `j≍hw`. Stirling now gives per block `hw(1−log 2)` or `hw(1−2log 2)` up to these mass errors and `O(log w)` rounding. Bands after the no-hit product each give a factor bounded above and below by positive constants (`∑1/r` over the allowed primes, with exponent one). The Q-pair mean tends to `log(.19/.18)²/2`. This proves (5).

The following transfer details explain the precision of the variance. In any one- or two-label unsigned moment of `1_Φ`, `I_s`, small-prime indicators and up to two Q-pair counts, replace the actual progression by independent prime digits of b, at absolute error `O(L^{−100})` for the whole expectation. At divisors of B use the fixed digit where tested (these primes lie below z). Ignore band squares for transfer, costing `O(∑_{r∈bands}r^{−2}+X^{−1+o(1)})` on each side. Indeed on the interval Q-counts are bounded; in the model their expanded moments are bounded independently of the bands. For the other tests use subset inversion on successful positions (test, prime), as in WIDE §8.3. There are at most four positions per prime: the F and b tests and the two labels. Truncate below `t=⌈w^{3/2}⌉`. If H′ is the number of hits and V the number of hit primes, the error is bounded by

    (1+3^t) binom(H′,t) ≤ (1+3^t) ∑_{i=⌈t/4⌉}^t 15^i binom(V,i).

This follows from the inversion coefficient bound `2^j` at size j and grouping t selected positions by prime. At primes dividing B actual label hits mod r are deterministic, so substitute them before inversion. Elsewhere `𝔼 binom(V,i)≤(6w)^i/i!` in the model, by the root counts and Mertens. Thus the tail saves all log powers. Transfer the polynomials and the majorant by CRT, at most `X^{.76+o(1)}` terms including four Q-primes, with `X^{o(1)}` coefficients and per-class error `O(B/X)`; union conditions use at most five classes per prime. This proves transfer, including for arbitrary Boolean Φ. The Q factors have bounded model moments by expansion and bounded reciprocal mass.

In the model replace Φ by an independent copy at absolute cost `O(L^{1−C})`. Except at primes dividing `1+64p g₀ s²` or its u counterpart, the incoming classes and label hit classes are disjoint, giving variation `O(1/r²)` per prime in 𝓜*; the exceptional `O(L)` primes cost `O(1/r)` each. Q is independent. For distinct s,u, the classes on `(z,Z₀]` are disjoint since `r>z`. On the portion below `L^C` only no-hit events are allowed, for large p; the joint no-hit ratio relative to independent copies is `1+O(1/z)` by the product of `1+O(1/r²)`. Above `L^C` absolute variation `O(L^{1−C})` suffices. Q-pair moments for the two labels differ from their independent versions by `O(∑_{r∈Q}r^{−2})` by expansion, since shared primes are impossible. The I factors are independent of these tests and of Φ. Consequently, writing `m=∑_{g|D}m_g`,

    𝔼 1_Φ [∑_{s,g} I_s(M_{sg}−m_g)]²
          ≪ π (z m + z² m²/z) + O(L^{−80}).                        (6)

Indeed on the diagonal s=u, apart from the absolute replacement errors, the same-g term costs `O(π m_g)` by boundedness, the different-g term `O(π(m_{gg′}+m_g m_{g′}))`; their sum is `O(π m)` by (5) since `d=o(w)`. Off the diagonal the relative no-hit calculation supplies the second term. The replacement errors remain negligible after the `≤z²4^d` pairs.

For the signed diagonal use the stronger one-label estimate, for `q≤.04 log w`,

    𝔼 1_Φ W_{sg} 2^{q a_s} ≤ π m_g exp(o(d)) + O(L^{−80}),          (7)

and analogously for two g's at the same s with `W_{sg}W_{sg′},m_{gg′}`. For fixed q the factor is `w^{O_q(1)}`. Drop the bounded Q-counts and I, losing at most constant factors in the **upper bound relative to the indicated means**. Apply (4); each e is disjoint from remaining tests and divisibility gives one class mod e. In that class the CRT transfer just proved, now without Q, holds with error `O(L^{−100})` relative to the class size (the length is `≥X^{.93−o(1)}`). Sum with weights `2^{20qω(e)}` and probability `≤2/e`. The log cost in (4) is `o(d)`, proving (7). Thus by (3), (5) and (7) at q=2,

    𝔼 1_Φ (∑_{s,g} E_{sg})² ≪ π z m w^{O(1)} + O(L^{−35}).         (8)

In particular the diagonal does not cost the full cardinality `2^d` again.

## 4. Distinct multipliers

One has `∑_s I_s ≫ z/log z` outside mass `O(L^{−100})` even without Φ. Here is WIDE §8.3's sieve argument on the dyad. For each b exclude the one class of s at odd primes through `z^δ` not dividing b, with `δ=1/50`; then `z^δ=L^{(log 2)/50+o(1)}>B`. With interval remainders `O(1)` per modulus the dimension-one lower linear sieve at level `z^{1/2}` (sieve parameter 25, above 2) gives `≫z/log z` survivors by Mertens. Equivalently, for the concentration argument fix just the digits of b through `z^δ`. In the independent model at the remaining primes through z (all exceed B), each survivor persists with probability `≫_δ 1`. Changing a digit at r changes the count by `≤2(z/r+1)`; the sum of squares is `O(z^{2−δ})`. Bounded differences gives failure probability `≪exp(−c z^δ/(log z)²)`, transferable over the full period `≤exp(O(z))=X^{o(1)}` in the progression.

By (5), `z m=2^{2d/3+o(d)}`: specifically the log correction includes `−(1−log 2)w^.98`, which is `o(d)`, not discarded merely as `o(w)`. Chebyshev in (6),(8) gives

    ∑_{s,g} T_{sg} ≫ z m/log z

except at cost `≪π w^{O(1)}/(zm)+O(L^{−30})` by the displayed moments. Discard b with a successful s at two different g's: (5) and the model transfer bound the Φ-mass by `≪π z 4^d 2^{−2w+o(d)}+O(L^{−80})`. Also discard a 𝓜* square in any label at cost `O(z L^{1−C}+X^{−1+o(1)})`. Finally take `q=⌊.04 log w⌋` in (7). If some `W_{sg}>0` has `a_s>3d/q`, the Φ-mass is `≤2^{−3d}(π z m exp(o(d))+O(L^{−75}))`. Else each nonzero T is `≤O(2^{3d/q})=2^{o(d)}`. In particular the count is `≫zm/(2^{3d/q} log z)`, giving `T_*` by (5) since `3d/q=O(d/log w)`; the same choice of large `C₁` absorbs the polynomial factors of w in the exception bound. This proves the claimed distinct count before the spacing test. The negative bit follows by reciprocity as `g|b` gives `(g/n_s)=1` and `1=(−pg/n_s)=−(n_s/p)`.

## 5. Spacing with vanishing slack

We need a variant of COVER §1 for `m′=Nj=w−o(d)` independent shifts on nonzero prime grids of orders `r_i≥L^C`. Here λ denotes the arc length `2^{−w+d/6}`, unrelated to the characters `λ_g`; the spacing parameters `δ,ξ,k` are local to this argument. Except with probability `exp(−Ω(d log w))` the subset sums meet every open arc of length λ.

Start with the closed arc `[0,λ/4]`, repeatedly taking the union E with its translate by the next shift. Its component count is `≤2^{m′}`. Use `δ=w^{−.1}`, `ξ=d/(100w)`, `k=⌈w^.1⌉`. While its measure u is `<δ`, call growth by a factor `≥2−ξ` a success; the overlap calculation of COVER §1 gives conditional failure probability `≤(u+O(2^{m′}/r_i))/ξ`. In particular `δ/ξ=100w^.9/d∼50000 w^{−.1} log w=o(w^{−.04})`. For `δ≤u≤1−δ`, call growth by `ε=δ/(4k)` a success. The near-period bound there gives conditional failure probability `≤1/k+O((1+4^{m′})/r_i)` since `kε<δ(1−δ)`. This estimate uses at most quadratically many endpoint differences and has absolute grid constants.

For `u>1−δ`, write `v=1−u`. Until `v<λ/4`, the mean new uncovered measure is at most `v(v+O(2^{m′}/r_i))` by integrating the grid bound over the old uncovered set. Call a reduction to `≤v^{3/2}` a success. Its failure probability is `≤2√δ` by Markov. This step avoids a union bound over `2^{w+O(1)}` target points. Once `v<λ/4` declare all steps successful: an empty open arc of length λ for the subset sums would leave uncovered length at least `3λ/4`.

At most `log(4/λ)/log(2−ξ)+O(1)≤w−d/8` initial successes are needed, `O(k/δ)=o(d)` middle successes and `O(log w)=o(d)` final successes. Thus failure requires at least `l=⌊d/20⌋` failed steps. Each conditional failure has probability `≤w^{−.04}` eventually, so the cost is at most `binom(m′,l)w^{−.04l}=exp(−Ω(d log w))` since `log(m′/l)=O(log log w)`. This proves the spacing lemma.

**Transfer without losing the rare split mass.** For fixed s,g require just the exact split 𝓜* lists, without Q, I, bands or other small tests. In the independent digit model these lists cost `2^{−w+o(d)}` by the same calculation as (5) with no-hit factor only in 𝓜*. Together with Φ the cost is at most `π 2^{−w+o(d)}+O(L^{1−C})` by the independent-copy comparison. For each listed r, conditional on the digits mod r, the second digit makes `n_s/r mod r` uniform. Requiring exact exponent one leaves independent uniform nonzero digits. With a fixed local root `z_r` of `−4pg`, the changes of orientation are precisely the shifts

    [2z_r (n_s/r)^{−1}]_r / r

of COVER §2; all remaining choices contribute just a translation. Thus failure for any translation in the presence of the lists and Φ costs at most the preceding mass times `exp(−Ω(d log w))` in the model. The same upper bound plus `O(L^{−90})` transfers by §3: augment the hit positions for `r|n_s` in 𝓜* by their second-digit value, using one mutually exclusive position per value. This does not increase the number of actual hits, the tail estimate or number of nonempty patterns per hit prime; the count of potential positions and moduli increases only to `X^{o(1)}` even after taking t of them (`t=⌈w^{3/2}⌉`), by squaring the prime cutoff. Apply the Boolean test for failure of the shifts alone, not a root test on the unobserved cofactor. Summing over `z 2^d` pairs costs less than (1), since `z 2^d 2^{−w+o(d)}=2^{2d/3+o(d)}`. A union bound forgetting the split-list probability would not suffice.

All-split gives roots by Hensel and CRT. Since `n_s λ≤8X 2^{−d/6}<X/4`, we may take `X/4<c<X/2`. Switch now to CHARGE's lift notation (U is the root, not INTERSECT's cutoff): `A=bs`, `G=g`, `U=(A/g)c`, `k=(p+4gU²)/n_s`. As `4A≡1 mod n_s` integrality follows from the root equation, `k≡3 (4)` and `0<k<p`. With `x=(p+k)/4=A V` one has `n_s V=p+(A/g)c²`, `(V,c)=1`. Hence `(U,x/g)=A/g`, giving credit A and debt c. In CHARGE §3 (2), `gU²≤p^{.2+o(1)}`, `x/k≤p^{.05+o(1)}`, `k≥p^{.95−o(1)}`, `c≤p^.05`; both left sides are `≤p^{.7+o(1)}`. This locks the unrestricted minimum and completes (1). ∎

## 6. Matching the incoming weight

For p in the six Mordell classes use MANY's 𝓜* as MESH's M and MANY's class v mod B as MESH's ℬ, with the same `C≥10⁹` and squarefree `g₀≤L` with `log g₀=o(d)` (in particular 1). The bands and allowed extra removals have total reciprocal mass `O(w^.3)<w^.4`. Then at least

    (X/B) L^{−(2 log 2−1)−o(1)}

distinct b are actual MESH arrivals satisfying the conclusions of §1, so that one can use the two strict decreases `(1,H) → (H,b) → (bs,c)` with any successful pair. Indeed failure is the same event for **all** Φ. Apply (1) with Φ successively each F count profile of MESH (3). On the retained set use `W≤exp(w I+O(w^.9))` in MESH notation. For `I≤10`, (2) and the number of profiles give total normalized failure weight `≤2^{−2d/3+o(d)}+O(L^{−9})`. For `I>10` even the total unweighted size is `≤L^{−10+o(1)}` in the same normalization by MESH (2); Cauchy with its §3 second moment `≤L^{6+o(1)}` makes the weight cost `≤L^{−2+o(1)}`. The discarded MESH weight is `O(L^{−30})`. Now MESH (4) gives the result. No corresponding unweighted count at **c** follows without a backward multiplicity estimate.
