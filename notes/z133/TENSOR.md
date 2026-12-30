# TENSOR — local order versus support in an adaptive bank test

## §0

Result: In [KIT](../z132/KIT.md) §7's long-scale banks case, off `o(1)` of the actual earlier arrivals **uniformly for each bank**, every adaptive nonprincipal near-character (KIT (6)) has conductor `D>X^89900` and order `>D^.239`; more precisely (2) below bounds the local deficits even with arbitrary orders on the other components.

Label: CONDITIONAL on the applicable KIT §§1–2,7.1 inputs (including Dirichlet GRH) and Dedekind ERH, classical Kummer and abelian class field theory, conductor-discriminant and the explicit formula for primitive finite-order Hecke characters (§3 derives the degree dependence). For the reports of external Lean checks of GRH see [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2 and [z99 LIT_UPDATE](../z99/LIT_UPDATE.md) §1; unrefereed; deductions not formalized. Also unique factorization, CRT, Hensel and finite Fourier analysis. The GLN discussion is a separate comparison, not an adopted input.

Scope: At a single sufficiently large hard prime in the **banks** outcome. No claim that this outcome occurs, no full-group hit or new unconditional chain; the missing high orders can still be as large as D. The alternative diffuse branch in KIT additionally uses adaptations of Hughes. No effective onset, priority claim or ES conclusion.

Review: none.

Triage: NULL (partial restriction on the remaining obstruction).

STATUS delta: none.

## 1. Input, output and arithmetic transfer

Use [KIT](../z132/KIT.md) §§1–4,7 at `64dabdfcc`. Fix a prime `p mod 840 ∈ {1,121,169,289,361,529}`. Put `L=log p`, `X=L^1000`, `l=log X`, `w=log l`, `V=10⁸ l w`, `Y=exp(V)`, `Z=X^100`. In the banks outcome fix **any** one bank A at `X<b<2X`: `n=⌈exp(w^1.2)⌉` distinct primes `X^.9<q<64X`, with

    Pq | b²+4pg,       Pq ≡ −1 mod 4g,      g ∈ {1,2},      4g|b.

Here P is KIT's common odd product of small primes, `P=X^o(1)`. Sample an independent earlier arrow `H′→B`, `4B<H′≤17Y`, `Y<B≤2Y`, by **incidence**, law μ of KIT §2, not uniformly over distinct B. Then:

* Every prime of B exceeds Z; μ`{d|B} ≪ l(1/d+Z^−900)` for each `d>1`.
* `B mod P₀` is among `D₀` fixed unit classes, with `P₀=P′=Y^(.02+o(1))` a product of `O(l)` primes `>l²`. A set of `≤(D₀Y/P₀)X^−.005` such integers has mass `o(1)` by KIT §7.1 (the multiplicity loss includes `L=X^.001`). With this law we may discard nonsquarefree B and those having a prime `r>X^.01` dividing both `z₁−1,z₂−1` at distinct primes `z_j|B`, by the same section.

Call χ mod B near if for some sign ε

    Σ_{q∈A} (1−ε Re χ(q)) ≤ 4 log(4Y).                               (1)

Write `s_z` for its local orders, `D=∏_{s_z>1} z` for its primitive conductor, `I=B/D`, and

    T = ∏_{s_z>1} max(1, √z / s_z²).

**Claim.** With μ-probability `1−o(1)`, every nonprincipal near χ, allowed to depend on **both** A and B, satisfies

    D > X^89900,       T ≤ X^.02 max(1,P₀/√I),       ord χ > D^.239.   (2)

Uniformity for a fixed bank gives `1−o(1)` under the joint law of KIT §4, not simultaneous success for every bank on the same B. The proof uses positive tests on the actual bank, with all possible local characters included before estimating. In particular no overlap or GRH estimate on a character selected in response to A is assumed.

**Transfer.** On any quotient of `(ℤ/B)^×` all of whose nonprincipal characters violate (1), the residues

    m=P∏_{q∈S}q,      S⊆A odd in cardinality,                          (3)

cover every class. For a uniform odd subset, the transform apart from `χ(P)` is `∏(1+χ(q))/2 − ∏(1−χ(q))/2` (a division by 2 per factor). Its modulus is `<2/(4Y)` at each such χ by `|(1±z)/2|≤exp(−(1∓Re z)/4)` on the unit circle. Fourier inversion proves coverage. Thus (2) gives e.g. every class modulo **any divisor of B at most `X^89900`**, separately, and coverage on every quotient of exponent `≤X^21000`. These are not assertions of a common subset. The former can be vacuous if B has no such nontrivial divisor.

If no (3) hits `−1 mod B` there must be a nonprincipal near χ. If there is a hit, `m≡−1 mod 4g`, `m|b²+4pg`, `log m=O(nl)=o(L)` and `H=(m+1)/4` is divisible by B. Append [CUT](../z132/CUT.md) §1's recipient alone:

    k=(p+4H²b²/g)/m,       x=(p+k)/4,       G=g,      u=(H/g)b.

Indeed `4H≡1 mod m`, and `k≡3 mod 4`, `0<k<p`, `x=H J`, `mJ=p+(H/g)b²`, `(J,b)=1`. Among lifts `G|x`, `k|T₀+4Gu²` (`T₀=1` or p), `d=(u,x/G)`, credit `Gd` and debt `u/d`, the exhibited Type II lift (`T₀=p`) has credit H, debt b. It realizes the unrestricted minimum at k by [CHARGE](../z129/CHARGE.md) §3: `g` squarefree, `b>1`, `Gu²,x/k,b=p^o(1)` versus `k=p^{1−o(1)}`. The earlier lifts have (credit, minimum debt) `(1,H′)→(H′,B)` by KIT. Only B is required in the next credit, no retained slot; no minimization over levels. Even a bridge to b would not pay it. The tied test at b itself in [MICRO](../z131/MICRO.md) §5 has not been averaged here.

**Screens.** F1: KIT's initial prime `t≡3 mod 4` split for `−p` is unavailable at an odd unit square. F2: the `4H−1` labels and square 4 are literal; no extra even factor or prediction for 8/131 or 8/241. F3: primality in the twists and gcds, no composite assertion at 4545. F4: neither ★, López nor II₁ is produced, no restricted prediction at 409, 2521 or 3361. The proof fixes p even near squares. It neither pools factors across shifts nor infers existence from generation. The gain over KIT §7 is in adaptive Fourier exclusion; it does not break B2.

## 2. A small-conductor test with **no** order cutoff

Write `h=⌈10V⌉`. For any h distinct bank primes `q_t` form the nonnegative weight

    F(χ)=∏_{t=1}^h [(1+ε Re χ(q_t))/2] = ∑_a c_a χ(A_a),
    A_a=∏_t q_t^{a_t},   a_t∈{−1,0,1},    ∑|c_a|=1,   |c_0|=2^−h.

The absolute coefficients are product probabilities `(1/4,1/2,1/4)`. For `a≠0`, write `A_a=N_a/M_a` in lowest terms; `0<|N_a−M_a|≤exp(O(Vl))` by distinctness. A bar on F averages over the h draws without replacement.

If (1) holds, every `χ^j`, `1≤j≤n^.3`, has `F̄(χ^j)≥1−2h j² log(4Y)/n>1/2` for sign `ε^j`, by telescoping the j-th power on the unit circle and summing factor deficits. If `ord χ≤n^.3`, this need not give many distinct powers. In this case first note that (1) implies exact equality `χ(q)=ε` except at `O(n^.6 V)` primes, by spacing of roots of unity and the sign. We exclude these small orders at each conductor in §§3–4 below **without using this section**: if `s_z≤n^.3=X^o(1)` at all active z, then `T≥D^.49`, contradicting the second inequality of (2) for every `D≥Z` (if `I<P₀²`, then `D≥Y/P₀²`).

Thus for a near χ of conductor `D≤X^89900` we may charge `⌊n^.3⌋` distinct powers in the group of all characters modulo D, including imprimitive characters. Take the positive sum of `F̄` over both signs and **all** characters at every `1<d≤X^89900` composed of primes `>Z` and dividing B. Its μ-expectation is `≤exp(O(w))`: the `a=0` contribution is `≪ l X^89900 2^−h`, since `μ{d|B}≪l/d`; the other terms by orthogonality cost at most `O(l)` times the number of such d dividing `N_a−M_a`. There are `O(Vl)` prime factors with multiplicity available and at most 899 per d, so this is `exp(O(w))` uniformly. Since `n^.3/exp(O(w))→∞`, Markov proves the first inequality of (2). The key point here is that the incidence bound for **one integer d**, not the much more expensive bound for an arbitrary set of B's, is strong enough on this range.

## 3. Induced Kummer sums at degree-linear cost

Take a fixed smooth nonnegative weight `W` supported in `(1/2,4)` and `≥1` on `[1,2]`. For `Z≤U≤2Y`, `2≤s≤2U^.25`, and ξ modulo P₀, put

    S_s(a,ξ;U) = ∑_{z prime, z≡1 mod s} W(z/U) log z · ξ(z) ∑_{ord θ=s mod z} θ(A_a).

If some `q_t∤s` with `a_t≠0` then

    |S_s(a,ξ;U)| ≪ √U s V^4.                                        (4)

As in KIT §7.2 the inner sum at z is the degree-one sum of the s-th power symbol over `K=ℚ(ζ_s)`. The Kummer extension `E=K(A_a^{1/s})` is cyclic of degree s: valuations at `q_t` are `±1` since `q_t∤s`. Its faithful symbol character remains nonprincipal on twisting by `ξ∘Norm` because inertia at `q_t` maps onto `Gal(E/K)` and `q_t∤P₀`. This proof does not assume independence of all the q's when some divide s.

**Conductor.** Put `d=[K:ℚ]=φ(s)`. Outside the primes over `s∏q_t` the Kummer symbol is unramified by the unit binomial and its derivative. At any finite prime ℘ it is trivial on units congruent to 1 modulo `℘^{1+2v_℘(s)}`: those units are s-th powers by Hensel, and the character has exponent s. The norm twist has conductor dividing `P₀𝒪_K`. Consequently the primitive twisted character ψ has

    log C := log(|disc K| N𝔣_ψ)
        ≤ d (log s + 3 log s + ∑_t log q_t + log P₀) ≪ d V².

Here `|disc K|≤s^d`; this is the finite conductor of the degree-d induced representation over ℚ by the induction formula. The archimedean factors are of finite-order type, with analytic cost `O(d)` in the log at bounded height.

**Degree in the error.** Under Dedekind ERH we have Hecke GRH by abelian factorization. For clarity the classical explicit-formula input here is the completed Hecke L-function with its functional equation, Hadamard product of order one and smoothed explicit formula. For primitive nonprincipal finite-order ψ the sum over prime ideal powers weighted by `log N℘ · W(N℘^j/U)` is `≪_W √U (log C+d)`. Indeed in the log derivative of the completed function at 2 the zero contribution has real part `∑_ρ Re(2−ρ)⁻¹ ≫∑_ρ(1+|Im ρ|²)⁻¹`: the real Hadamard constant cancels against the convergence terms by reflection in `1/2` (or evaluate first at `1/2`, removing the central zero). The conductor, gamma and Euler terms there are `O(log C+d)` by the fixed shifts and absolute convergence. The explicit formula weighs each zero by `U^ρ` times the rapidly decaying Mellin transform of W; gamma terms cost `O_W(d+log C)` by the usual vertical-line integral on `Re s=1/2`, and the dual prime-power sum is empty at this scale. Thus no square of the degree is needed. Prime powers with `j≥2` or residue degree ≥2 cost `O(d√U log² U)` by counting underlying rational primes; omitted degree-one factors above `sP₀∏q_t` are below the support since every prime there is `<U/2`. This proves (4). In particular increasing the allowed s does not proceed by treating the field as fixed.

Two other local tests will be used. The sum over **just** the principal θ has size `O(U V)` or `O(√U V^4)` if ξ is nonprincipal by Dirichlet GRH. For the sum over **all** θ and `a≠0` use exact orthogonality, not a degree bound:

    Σ_θ θ(A_a) = (z−1) 1[z | N_a−M_a].

Hence this latter local sum costs `O(U V^4)` even after an arbitrary ξ twist. For `a=0` the loss of one extra U is harmless below.

## 4. Mixing free and restricted local orders

Here we prove the second inequality of (2), independently of §2's small-conductor conclusion. Partition the primes of B into three sets: inactive (`s_z=1`), tested (`1<s_z≤z^.25`), and free (the rest). For an upper bound enlarge the free set's **choices of character** to every local character. Fix the number of primes `k≤2·10⁶ w`, the three-way pattern, and dyads `(U_j,2U_j]` starting at Z. Put

    H=∏_j U_j,    I₀=∏_{inactive} U_j,    A₀=∏_{tested} U_j.

Only `Y/2^k≤H≤2Y` is relevant. For tested positions fix also dyads `[S_j,2S_j)` starting at 2 for `s_j`; put `S=∏_{tested} S_j`. All pattern and dyad counts together are `exp(O(w²))=X^o(1)`. A violation of the second bound of (2) requires, for large p,

    √A₀/S² ≥ X^.019 max(1,P₀/√I₀).                                  (5)

Indeed replacing z by U and actual orders by their dyadic starts costs at most `2^{O(k)}=X^o(1)`. We only count patterns satisfying (5).

For fixed sample, sign and one class of B mod P₀, sum F over tuples of these primes and characters with the product class imposed. Before expanding, drop distinctness and the product size condition, and enlarge each dyad to smooth log weights as in §3; all weights majorize the old weights, and on repeated primes we test the product of the chosen characters. This is a nonnegative enlargement. Orthogonality in the product class gives an average over ξ mod P₀. For a fixed tuple of tested orders the summand factors, after Fourier expansion, into the product of §3's local sums. At most `O(w)` sampled primes divide the product of the tested orders, by their sizes and `H≤2Y`. The terms a supported entirely on those primes have total absolute coefficient `≤2^{−h+O(w)}`. Even counting all z and characters trivially and summing all tested orders, these terms cost `≤2^{−h+O(w)} H² (C V)^k` per class, negligible. For this trivial sum of course one counts each local character just once among the orders, using the bound on coefficient mass separately per order tuple.

On the remaining terms, every tested position satisfies (4); summing over its orders costs `O(√U_j S_j² V^4)`. Use §3's orthogonality bound at every free position. The inactive factors give a further `√I₀` saving at every nonprincipal ξ. Thus the total per class is at most

    X^o(1) H · (S²/√A₀) · [1/φ(P₀) + 1/√I₀] + negligible
        ≪ (Y/P₀) X^−.018

by (5), since `P₀/φ(P₀)≤exp(O(w))`. Summing the dyads and patterns, both signs and all classes and averaging the sample preserves a bound `≤(D₀Y/P₀)X^−.01`. Each violating B with a near character contributes `≥1/2` by §2's first-moment bound for `j=1`. The ambient budget in §1 proves the result. In particular inactive coordinates matter to the twisted estimate even though they do not occur in the primitive conductor.

## 5. From local product to global order

We record the overlap detail because replacing `∏s_z` by `lcm s_z` for free would be invalid. Off μ-mass `o(1)` we have

    R = ∏_{z|B}(z−1) / lcm_{z|B}(z−1) < X^.05.                      (6)

Work off §1's exceptions. If `R≥X^.05`, choose `r_j|z_j−1` with

    X^.05 ≤ R_* := ∏ r_j / lcm r_j ≤ X^.06,       ∏ r_j ≤ X^.12.

Indeed for each repeated prime r use a coordinate of maximum valuation as anchor. Build the valuations on the other coordinates one unit at a time, keeping the anchor at the maximum so far of the others. Each increment multiplies `R_*` by `r≤X^.01` and the product by at most `r²`; stop at threshold. Other primes need not be used.

For fixed dyads as in §4 and one class mod P₀, enlarge to all prime tuples in the dyads satisfying `z_j≡1 mod r_j` and the product class. The ξ projection at P₀ has a locally exceptional twist at j only if its primitive conductor divides `r_j`, by CRT: otherwise expansion of the `1 mod r_j` condition and Dirichlet GRH give `≪√U_j V^4` for the prime sum. At most `∑ r_j≤k X^.12` twists are exceptional somewhere. Those exceptional everywhere number at most `gcd(P₀,r₁,…,r_k)` and we count `O(U_j/r_j)` integers in each progression. A twist exceptional somewhere but not everywhere saves at least `X^50` up to log powers on one component. The remaining twists give square-root cancellation on every component. Thus the cost per tuple of r's is at most

    X^o(1) [ Y gcd(P₀,r₁,…,r_k)/(φ(P₀)∏ r_j) + (Y/P₀)X^−49 + √Y ].

There are `≤X^(.12+o(1))` tuples by the Rankin bound with exponent `1+1/w`, since `ζ(1+1/w)^k=X^o(1)`.

For the first term use `1≤X^−.025 R_*^{1/2}` on these tuples. The sum of `R_*^{1/2} gcd(P₀,r₁,…,r_k)/∏ r_j` over **all** tuples supported on primes `r≤X^.12` is `X^o(1)` for `k≥2` (k=1 is impossible). Indeed the Euler factor at r has weights

    r^{−(∑ a_j + max a_j)/2} · r^{1[r|P₀ and all a_j>0]}

for valuations `a_j≥0`. At `r≤(10k)^4` use `(1−1/√r)^−k` since these primes do not divide P₀. Above this cutoff, one nonzero entry costs `O(k/r)` in sum; t nonzero entries, `t≥2`, cost at most `r^−1/2 (2k/√r)^t`, with an extra r only for `t=k,r|P₀`. Hence the log product costs `O(k^5+k log log X+k²+k²∑_{r|P₀} r^−1/2)=o(l)` by Mertens and the size and number of the P₀-primes. This completes the count for (6) by summing dyads, k and classes and applying §1.

Now `(∏s_z)/ord χ` divides R by comparing valuations. Since `T≥√D/(∏s_z)²`, (2)'s first two inequalities and (6) imply

    ord χ ≥ X^−.06 D^.25 min(1,I^.25/√P₀).

This exceeds `D^.239`: if `I≥P₀²` use `D>X^89900`; otherwise `D=B/I` gives `X^−.06 B^.25/√P₀ ≥ Y^(.24−o(1))`. ∎

## 6. What induction changes

In the [z132 GLN](../z132/GLN.md) pin `2e2c0bfdd88e`, `Challenge.lean` lines 37639–41 include `MainClauses.ArithmeticGeometry.Transfers`, defined at 23021–22. In particular `Transfer.Induction` (22944–45) multiplies the rank by the relative degree, `InductivityOfLAndEpsilon` (22947–50) includes the common conductor and completed function for unitary induction, and `Existence` (22973–74) gives weak tensor products for unitary inputs. See 22941–42 for base change. These are formal clauses, **not** an audit of the arithmetic dictionary. Even granting the classical transfers here, the one-dimensional Hecke calculation in §3 is already available by abelian factorization. A product at *different* variable primes `z_j` is estimated by separation in §4, not as a trace of a tensor at one place. At a *common* prime the tensor of the Dirichlet characters is just their product, still rank one with conductor dividing the lcm, and does not specify which power was chosen.

There is a degree cost for a specific compression idea. In §3, put `N=Gal(E/K)`. Conjugation on this cyclic order-s group is through the full cyclotomic group `(ℤ/s)^×`: on `A_a^{1/s}` conjugation raises the multiplier by the cyclotomic power. Consequently any complex representation of `Gal(E/ℚ)` whose restriction to N contains one faithful frequency contains all `φ(s)` such frequencies. The induced representation has exactly this dimension. At any `q_t∤s` with `a_t≠0`, inertia is N and tame, hence the conductor exponent of such a representation is at least `φ(s)` there, also after the twist by ξ. Thus a bounded-rank representation of **this Kummer quotient** cannot keep a faithful frequency of growing order. This does not exclude other tests, nor does it cost `φ(s)` just to evaluate a Dirichlet character at q with B fixed.

In (4) the unnormalised error costs `√U s V^4` per order; a dyad of orders costs `√U S² V^4`. Comparing with U identifies the quarter-power transition in this particular absolute summation. A near character on one large prime at order comparable with that prime is not covered; neither (6) of this note nor full group generation in KIT supplies the missing simultaneous subset. No conclusion that all approaches via automorphic data fail.
