# TENSOR — local order versus support in an adaptive bank test

## §0

Result §§1–6: In [KIT](../z132/KIT.md) §7's long-scale banks case, off `o(1)` of the actual earlier arrivals **uniformly for each bank**, every adaptive nonprincipal near-character (KIT (6)) has conductor `D_χ>X^89900` and order `>D_χ^.239`; more precisely (2) below bounds the local deficits even with arbitrary orders on the other components.

Result §§7–8: Fix even **one** such bank. At a different `Y=X²` earlier launch with incidence law μ₈ and `Z=exp(w^1.1)`, except on μ₈-mass `≤Z^{−1/15+o(1)}` among all draws, if the multiplicity `I(B)≤Z^.1` then every unit class mod B is hit by some odd subset product (3); the subset may depend on the class. Thus `μ₈{I(B)≤Z^.1}≥Z^{−1/15+ε}` for fixed `ε>0` suffices for a bridge to b. This and the alternative support and second-moment inputs of §8 are open. The key step is conditioning the subset products on a residue **before** choosing the last active prime.

Result §9: Outside `Y n^{−1+o(1)}` Z-rough candidate moduli, it suffices to cover one divisor `≤n^55` with a reserved subbank; all other prime components can be corrected one at a time with the remaining primes. Applies at multiplicity `≤n^.9` in §8, but the residual coverage is **not** known on that law.

Result §10: Even **many disjoint banks**, with near-maximal total mass in any positive-density prime pool, can simultaneously miss `−1` on `≫(Y/n) l/(log n log Z)` candidate moduli for the fixed-P rule (3) if one drops the common-b divisibility requirement. This exceeds `Y/n` but is on the scale `Y n^{−1+o(1)}`, consistent with §§7–9. It matters at multiplicity `I*≍n w^2.3/l³` in the abstract comparison using (8), not for a reduction leaving a small divisor, spending the tags separately, or actual banks.

Label: CONDITIONAL on the applicable KIT §§1–2,7.1 inputs (including Dirichlet GRH) and Dedekind ERH, classical Kummer and abelian class field theory, conductor-discriminant and the explicit formula for primitive finite-order Hecke characters (§3 derives the degree dependence). For the reports of external Lean checks of GRH see [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2 and [z99 LIT_UPDATE](../z99/LIT_UPDATE.md) §1; unrefereed; deductions not formalized. Also unique factorization, CRT, Hensel, finite Fourier analysis, Rankin and Markov bounds, Kneser's addition theorem (§9), [CHARGE](../z129/CHARGE.md) §3 for the locks, and the lower linear sieve, fixed-AP PNT, Mertens and Erdős–Turán as in KIT §2 for §§7–8. §10 is likewise CONDITIONAL: lower linear sieve, Mertens, Dirichlet GRH at moduli `z≍n` and `2r`, and §3's Kummer/Hecke bound applied to P. KIT §0 records unreviewed post-audit changes including §1's banks. The GLN discussion is a separate comparison, not an adopted input.

Scope: At a single sufficiently large hard prime in the **banks** outcome, except for §10's abstract model. No claim that this outcome occurs. The bridge via §8's extra supply input, or §9's alternative of enough mass at `I(B)≤n^.9` with reserve coverage modulo `d_*`, remains CONDITIONAL on Dirichlet GRH and Dedekind ERH even with that input. §§7–8 import §1's bank and transfer and §3's (4) only with ξ trivial, not §§2,4,5. §9 also uses (4) with ξ trivial, including its large-s extension, and the elementary moment calculation of §5. No Hughes input given the banks; the alternative diffuse branch in KIT uses adaptations of Hughes. No effective onset, priority claim or ES conclusion.

Review: Internal cross-lab Opus of Astra, all **ACCEPT-WITH-FIXES**. Note pins precede report pins below; links to sibling worktrees resolve on integration.

* [A](../../data/z133/xreview/REVIEW_TENSOR_OPUS.md): `cfc8d4267` → `727fff5d5`, §§1–6 line by line including (2), conductor, overlap, append and GLN specification lines. Toy Fourier, valuation, Kummer and 412 lift checks, not minimality.
* [B](../../data/z133/xreview/REVIEW_TENSOR_OPUSB.md): `2d8dfd6de` → `8c2af8d72`, §§7–8 line by line, §0/§6 edits, §1 transfer and (4) as used, KIT §2/§6 parameter interfaces. Constants replayed, no numerical test of (7).
* [C](../../data/z133/xreview/REVIEW_TENSOR_OPUSC.md): `4fa180a40` → `bf687b538`, §9 and §0 additions, spot checks of §§7–8 as inputs; toy Kneser, duality and valuation checks.
* [D](../../data/z133/xreview/REVIEW_TENSOR_OPUSD.md): `f0cc18dc8` → `229aaba05`, §10 and §0 additions and DIRECT interface after §9 against `68806a906`, not DIRECT's proof. Toy group and prime examples and scale checks.

No independent reproof of the inherited KIT, CUT, Hughes or lock machinery, external GRH/ERH or GLN verification, or separate review of the post-audit revisions here.

Triage: NULL (partial restriction and conditional bridge); §10 METHOD-CX for an abstract strengthening only.

STATUS delta: none.

## 1. Input, output and arithmetic transfer

Use [KIT](../z132/KIT.md) §§1–4,7 at `64dabdfcc`. Fix a prime `p mod 840 ∈ {1,121,169,289,361,529}`. Put `L=log p`, `X=L^1000`, `l=log X`, `w=log l`, `V=10⁸ l w`, `Y=exp(V)`, `Z=X^100`. In the banks outcome fix **any** one bank A at `X<b<2X`: `n=⌈exp(w^1.2)⌉` distinct primes `X^.9<q<64X`, with

    Pq | b²+4pg,       Pq ≡ −1 mod 4g,      g ∈ {1,2},      4g|b.

Here P is KIT's common odd product of small primes, `P=X^o(1)`. Sample an independent earlier arrow `H′→B`, `4B<H′≤17Y`, `Y<B≤2Y`, by **incidence**, law μ of KIT §2, not uniformly over distinct B. Then:

* Every prime of B exceeds Z; μ`{d|B} ≪ l(1/d+Z^−900)` for each `d>1`.
* `B mod P₀` is among `D₀` fixed unit classes, with `P₀=P′=Y^(.02+o(1))` a product of `O(l)` primes `>l²`. A set of `≤(D₀Y/P₀)X^−.005` such integers has mass `o(1)` by KIT §7.1 (the multiplicity loss includes `L=X^.001`). With this law we may discard nonsquarefree B and those having a prime `r>X^.01` dividing both `z₁−1,z₂−1` at distinct primes `z_j|B`, by the same section.

Call χ mod B near if for some sign ε

    Σ_{q∈A} (1−ε Re χ(q)) ≤ 4 log(4Y).                               (1)

Write `s_z` for its local orders, `D_χ=∏_{s_z>1} z` for its primitive conductor, `I_χ=B/D_χ` for its inactive part, and

    T_χ = ∏_{s_z>1} max(1, √z / s_z²).

**Claim.** With μ-probability `1−o(1)`, every nonprincipal near χ, allowed to depend on **both** A and B, satisfies

    D_χ > X^89900,     T_χ ≤ X^.02 max(1,P₀/√I_χ),    ord χ > D_χ^.239.   (2)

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

If (1) holds, every `χ^j`, `1≤j≤n^.3`, has `F̄(χ^j)≥1−2h j² log(4Y)/n>1/2` for sign `ε^j`, by telescoping the j-th power on the unit circle and summing factor deficits. If `ord χ≤n^.3`, this need not give many distinct powers. We exclude these small orders by §§3–4: if `s_z≤n^.3=X^o(1)` at all active z, then `T_χ≥D_χ^.49`, contradicting the second inequality of (2) for every `D_χ≥Z` (if `I_χ<P₀²`, then `D_χ≥Y/P₀²`). There is no circularity: §4 uses only the `j=1` first-moment bound just proved, not the distinct-powers argument or the conductor conclusion.

Thus for a near χ of conductor `D_χ≤X^89900` we may charge `⌊n^.3⌋` distinct powers in the group of all characters modulo `D_χ`, including imprimitive characters. Take the positive sum of `F̄` over both signs and **all** characters at every `1<d≤X^89900` composed of primes `>Z` and dividing B. Its μ-expectation is `≤exp(O(w))`: the `a=0` contribution is `≪ l X^89900 2^−h`, since `μ{d|B}≪l/d`; the other terms by orthogonality cost at most `O(l)` times the number of such d dividing `N_a−M_a`. There are `O(Vl)` prime factors with multiplicity available and at most 899 per d, so this is `exp(O(w))` uniformly. Since `n^.3/exp(O(w))→∞`, Markov proves the first inequality of (2). The key point here is that the incidence bound for **one integer d**, not the much more expensive bound for an arbitrary set of B's, is strong enough on this range.

## 3. Induced Kummer sums at degree-linear cost

Take a fixed smooth nonnegative weight `W` supported in `(1/2,4)` and `≥1` on `[1,2]`. For `Z≤U≤2Y`, `2≤s≤√U`, and ξ modulo P₀, put

    S_s(a,ξ;U) = ∑_{z prime, z≡1 mod s} W(z/U) log z · ξ(z) ∑_{ord θ=s mod z} θ(A_a).

If some `q_t∤s` with `a_t≠0` then

    |S_s(a,ξ;U)| ≪ √U s V^4.                                        (4)

As in KIT §7.2 the inner sum at z is the degree-one sum of the s-th power symbol over `K=ℚ(ζ_s)`. The Kummer extension `E=K(A_a^{1/s})` is cyclic of degree s: valuations at `q_t` are `±1` since `q_t∤s`. Its faithful symbol character remains nonprincipal on twisting by `ξ∘Norm` because inertia at `q_t` maps onto `Gal(E/K)` and `q_t∤P₀`. This proof does not assume independence of all the q's when some divide s.

**Conductor.** Put `d=[K:ℚ]=φ(s)`. Outside the primes over `s∏q_t` the Kummer symbol is unramified by the unit binomial and its derivative. At any finite prime ℘ it is trivial on units congruent to 1 modulo `℘^{1+2v_℘(s)}`: those units are s-th powers by Hensel, and the character has exponent s. The norm twist has conductor dividing `P₀𝒪_K`. Consequently the primitive twisted character ψ has

    log C := log(|disc K| N𝔣_ψ)
        ≤ d (log s + 3 log s + ∑_t log q_t + log P₀) ≪ d V².

Here `|disc K|≤s^d`; C is the finite conductor of the degree-d induced representation over ℚ by the induction formula. The archimedean factors are of finite-order type, with analytic cost `O(d)` in the log at bounded height.

**Degree in the error.** Under Dedekind ERH we have Hecke GRH by abelian factorization. We use the classical smooth explicit formula for primitive nonprincipal finite-order Hecke characters and the unit-interval zero bound (cf. Lagarias–Odlyzko, *Effective versions of the Chebotarev density theorem*, 1977, Hecke L-function explicit formula; see also [KIT §7.2](../z132/KIT.md) for the inputs, but not its looser squared-log estimate). Precisely, the sum over prime ideal powers weighted by `ψ(℘)^j log N℘ · W(N℘^j/U)` is the negative sum of `U^ρ Ŵ(ρ)` over nontrivial zeros with multiplicity, plus `O_W(d)` from the trivial zeros. Here Ŵ is the Mellin transform; each trivial-zero multiplicity is `≤d` and the terms on the nonpositive integers decay geometrically for `U>4` by support. The number of nontrivial zeros with `T≤Im ρ<T+1` is `≪log C+d log(2+|T|)` uniformly: take real parts in the completed logarithmic derivative at `2+iT`, where each such zero contributes `≫1` and the other zero terms are nonnegative. The real constant in the Hadamard product cancels by the functional equation; Stirling and absolute convergence of the Euler product there give the displayed bound. Rapid vertical decay of Ŵ and GRH now give `≪_W √U (log C+d)` for the weighted sum. Prime powers with `j≥2` or residue degree ≥2 cost `O(d√U log² U)` by counting underlying rational primes. The cap `s≤√U` is used to keep `z∤s` and the primes of s below `U/2`; here the primes of `P₀∏q_t` are also below `U/2`, so no omitted degree-one prime meets the support. This proves (4) without a fixed-field constant.

Two other local tests will be used. The sum over **just** the principal θ has size `O(U V)` or `O(√U V^4)` if ξ is nonprincipal by Dirichlet GRH. For the sum over **all** θ and `a≠0` use exact orthogonality, not a degree bound:

    Σ_θ θ(A_a) = (z−1) 1[z | N_a−M_a].

Hence this latter local sum costs `O(U V^4)` even after an arbitrary ξ twist. For `a=0` the loss of one extra U is harmless below.

## 4. Mixing free and restricted local orders

Here we prove the second inequality of (2), independently of §2's small-conductor conclusion. Partition the primes of B into three sets: inactive (`s_z=1`), tested (`1<s_z≤z^.25`), and free (the rest). For an upper bound enlarge the free set's **choices of character** to every local character. Fix the number of primes `κ≤2·10⁶ w`, the three-way pattern, and dyads `(U_j,2U_j]` starting at Z. Put

    𝒰=∏_j U_j,    I₀=∏_{inactive} U_j,    A₀=∏_{tested} U_j.

Only `Y/2^κ≤𝒰≤2Y` is relevant. For tested positions fix also dyads `[S_j,2S_j)` starting at 2 for `s_j`; put `S=∏_{tested} S_j`. All pattern and dyad counts together are `exp(O(w²))=X^o(1)`. A violation of the second bound of (2) requires, for large p,

    √A₀/S² ≥ X^.019 max(1,P₀/√I₀).                                  (5)

Indeed replacing z by U and actual orders by their dyadic starts costs at most `2^{O(κ)}=X^o(1)`. We only count patterns satisfying (5).

For fixed sample, sign and one class of B mod P₀, sum F over tuples of these primes and characters with the product class imposed. Before expanding, drop distinctness and the product size condition, and enlarge each dyad to smooth log weights as in §3; all weights majorize the old weights, and on repeated primes we test the product of the chosen characters. This is a nonnegative enlargement. Orthogonality in the product class gives an average over ξ mod P₀. For a fixed tuple of tested orders the summand factors, after Fourier expansion, into the product of §3's local sums. At most `O(w)` sampled primes divide the product of the tested orders, by their sizes and `𝒰≤2Y`. The terms a supported entirely on those primes have total absolute coefficient `≤2^{−h+O(w)}`. Even counting all z and characters trivially and summing all tested orders, these terms cost `≤2^{−h+O(w)} 𝒰² (C V)^κ` per class, negligible. For this trivial sum of course one counts each local character just once among the orders, using the bound on coefficient mass separately per order tuple.

On the remaining terms, every tested position satisfies (4); summing over its orders costs `O(√U_j S_j² V^4)`. Use §3's orthogonality bound at every free position. The inactive factors give a further `√I₀` saving at every nonprincipal ξ. Thus the total per class is at most

    X^o(1) 𝒰 · (S²/√A₀) · [1/φ(P₀) + 1/√I₀] + negligible
        ≪ (Y/P₀) X^−.018

by (5), since `P₀/φ(P₀)≤exp(O(w))`. Summing the dyads and patterns, both signs and all classes and averaging the sample preserves a bound `≤(D₀Y/P₀)X^−.01`. Each violating B with a near character contributes `≥1/2` by §2's first-moment bound for `j=1`. The ambient budget in §1 proves the result. In particular inactive coordinates matter to the twisted estimate even though they do not occur in the primitive conductor.

## 5. From local product to global order

We record the overlap detail because replacing `∏s_z` by `lcm s_z` for free would be invalid. Off μ-mass `o(1)` we have

    R = ∏_{z|B}(z−1) / lcm_{z|B}(z−1) < X^.05.                      (6)

Work off §1's exceptions. If `R≥X^.05`, choose `r_j|z_j−1` with

    X^.05 ≤ R_* := ∏ r_j / lcm r_j ≤ X^.06,       ∏ r_j ≤ X^.12.

Indeed for each repeated prime r use a coordinate of maximum valuation as anchor. Build the valuations on the other coordinates one unit at a time, keeping the anchor at the maximum so far of the others. Each increment multiplies `R_*` by `r≤X^.01` and the product by at most `r²`; stop at threshold. Other primes need not be used.

For fixed dyads as in §4 and one class mod P₀, enlarge to all prime tuples in the dyads satisfying `z_j≡1 mod r_j` and the product class. The ξ projection at P₀ has a locally exceptional twist at j only if its primitive conductor divides `r_j`, by CRT: otherwise expansion of the `1 mod r_j` condition and Dirichlet GRH give `≪√U_j V^4` for the prime sum. At most `∑ r_j≤κ X^.12` twists are exceptional somewhere. Those exceptional everywhere number at most `gcd(P₀,r₁,…,r_κ)` and we count `O(U_j/r_j)` integers in each progression. A twist exceptional somewhere but not everywhere saves at least `X^50` up to log powers on one component. The remaining twists give square-root cancellation on every component. Thus the cost per tuple of r's is at most

    X^o(1) [ Y gcd(P₀,r₁,…,r_κ)/(φ(P₀)∏ r_j) + (Y/P₀)X^−49 + √Y ].

There are `≤X^(.12+o(1))` tuples by the Rankin bound with exponent `1+1/w`, since `ζ(1+1/w)^κ=X^o(1)`.

For the first term use `1≤X^−.025 R_*^{1/2}` on these tuples. The sum of `R_*^{1/2} gcd(P₀,r₁,…,r_κ)/∏ r_j` over **all** tuples supported on primes `r≤X^.12` is `X^o(1)` for `κ≥2` (κ=1 cannot attain the threshold, and the unrestricted gcd weight then costs at least `2^{ω(P₀)}`). Indeed the Euler factor at r has weights

    r^{−(∑ a_j + max a_j)/2} · r^{1[r|P₀ and all a_j>0]}

for valuations `a_j≥0`. At `r≤(10κ)^4` use `(1−1/√r)^−κ` since these primes do not divide P₀. Above this cutoff, one nonzero entry costs `O(κ/r)` in sum; t nonzero entries, `t≥2`, cost at most `r^−1/2 (2κ/√r)^t`, with an extra r only for `t=κ,r|P₀`. Hence the log product costs `O(κ^5+κ log log X+κ²+κ²∑_{r|P₀} r^−1/2)=o(l)` by Mertens and the size and number of the P₀-primes. This completes the count for (6) by summing dyads, κ and classes and applying §1.

Now `(∏s_z)/ord χ` divides R by comparing valuations. Since `T_χ≥√D_χ/(∏s_z)²`, (2)'s first two inequalities and (6) imply

    ord χ ≥ X^−.06 D_χ^.25 min(1,I_χ^.25/√P₀).

This exceeds `D_χ^.239`: if `I_χ≥P₀²` use `D_χ>X^89900`; otherwise `D_χ=B/I_χ` gives `X^−.06 B^.25/√P₀ ≥ Y^(.24−o(1))`. ∎

## 6. What induction changes

In the [z132 GLN](../z132/GLN.md) pin `2e2c0bfdd88e`, `Challenge.lean` lines 37639–41 declare `Results.base_change_induction_strong_artin` with `:= sorry` in the **specification**; the proof status in `Results/` was not checked here. The declaration includes `MainClauses.ArithmeticGeometry.Transfers`, defined at 23021–22. In particular `Transfer.Induction` (22944–45) multiplies the rank by the relative degree, `InductivityOfLAndEpsilon` (22947–50) includes the common conductor and completed function for unitary induction, and `Existence` (22973–74) gives weak tensor products for unitary inputs. See 22941–42 for base change. These are formal clauses, **not** an audit of the arithmetic dictionary. Even granting the classical transfers here, the one-dimensional Hecke calculation in §3 is already available by abelian factorization. A product at *different* variable primes `z_j` is estimated by separation in §4, not as a trace of a tensor at one place. At a *common* prime the tensor of the Dirichlet characters is just their product, still rank one with conductor dividing the lcm, and does not specify which power was chosen.

There is a degree cost for a specific compression idea. In §3, put `N=Gal(E/K)`. Conjugation on this cyclic order-s group is through the full cyclotomic group `(ℤ/s)^×`: on `A_a^{1/s}` conjugation raises the multiplier by the cyclotomic power. Consequently any complex representation of `Gal(E/ℚ)` whose restriction to N contains one faithful frequency contains all `φ(s)` such frequencies. The induced representation has exactly this dimension. At any `q_t∤s` with `a_t≠0`, inertia is N and tame, hence the conductor exponent of such a representation is at least `φ(s)` there, also after the twist by ξ. Thus a bounded-rank representation of **this Kummer quotient** cannot keep a faithful frequency of growing order. This does not exclude other tests, nor does it cost `φ(s)` just to evaluate a Dirichlet character at q with B fixed.

In (4) the unnormalised error costs `√U s V^4` per order; a dyad of orders costs `√U S² V^4`. Comparing with U identifies the quarter-power transition in this particular absolute summation. A near character on one large prime at order comparable with that prime is not covered by this argument; neither (6) of this note nor full group generation in KIT supplies the missing simultaneous subset. No conclusion that all approaches via automorphic data fail.

## 7. A fibre chosen before the last prime

Here is a different test, allowing **all** orders with an absolute rather than relative error on the moduli. The same fibre idea was also found in [DIRECT](DIRECT.md) §2 (`fd1fde549`). It has no loss exponential in their number of prime factors. Keep the §1 bank A, but from here on reset

    Y=X²,    V=log Y,    Z=exp(w^1.1),    h=⌈10V⌉.

We use (1) with these new scales. We allow omission of bank primes dividing the modulus B, with at most four omitted and the sum in (1) taken on the rest. More precisely, for `1≤u≤2Y` and primes `Z<z≤2Y` with `(z,u)=1`, call z exceptional for u if there are characters ψ modulo u, and nonprincipal θ modulo z, with

    Σ_{q∈A∖E} (1−ε Re ψ(q)θ(q)) ≤ 4 log(4Y)

for some sign and some `E⊆A` of size at most four containing all bank primes dividing uz. Extra omissions let us use a conductor rather than the whole modulus. For any dyad `(U,2U]` with `Z≤U≤2Y`, the number of such exceptional primes is

    ≪ V^C U (n^−1/2 + U^−1/6)                                        (7)

for an absolute C. In particular at `U≥n³` the relative upper bound is `n^{−1/2+o(1)}`. This is a union over all adaptive ψ and θ, not a bound for one specified ψ.

**Proof.** Sample h distinct q's uniformly without replacement, independently of z. For each exceptional z fix one choice witnessing the definition. With probability at least `1/2` all sampled q avoid E and

    Σ_t |1−ε ψ(q_t)θ(q_t)| ≤ δ := 20h√(log(4Y)/n).

Indeed the omissions cost `4h/n` and the mean of the sum restricted to available q is at most `h√(8log(4Y)/n)` by Cauchy. It is enough to count such z for each fixed sample. A sample containing a nonunit mod u has no such z.

Take the products of **even** subsets of the sample. In one most populated class mod u take the whole fibre W. This choice uses u but **not z, ψ or θ**. There are `M≥2^{h−1}/u≥Y^5` distinct positive integers in W, with logs `O(V²)`; the lower bound is for sufficiently large p. For the z being counted, θ on W lies within δ of a single unit complex number: the sign disappears by parity and ψ is constant on W. This uses one-use products, including possibly the empty product, not multiplicative closure.

If `ord θ>U^(1/6)`, the image lies in `O(1+δ ord θ)` consecutive roots of unity of that order. By the equal kernel sizes W therefore hits `O(U(δ+U^−1/6))` residue classes mod z. Cauchy gives at least `c M²/(U(δ+U^−1/6))` ordered collisions per such z. Summing collisions over the dyad costs `O(UM+V² M²)`, since a nonzero difference has `O(V²)` prime factors. This proves (7) for these z.

For `2≤s=ord θ≤U^(1/6)`, sum the nonnegative weight

    |M⁻¹ Σ_{a∈W} θ(a)|²

over z with the smooth log majorant of §3 and over all θ of that order. A z with the required θ contributes at least `1/2`. Off the diagonal the products a and b give `a/b` with at least one exponent `±1` on a sampled prime. Moreover **every** sampled prime exceeds s (`s≤(2X²)^(1/6)`, `q>X^.9`). Thus (4) with ξ trivial bounds the off-diagonal by `O(√U s V^4)` for each s, after normalization. For clarity, in this application of (4) the field, conductor and prime-power bounds are unchanged, with the new V and `log(a b)≪V²`. Omit z equal to a sampled prime from the positive sum; these cannot be counted for this sample. In the Hecke estimate the deletion of degree-one terms over the h sample primes, even when some lie in the support of the weight, costs `O(s h l)`; primes dividing s are below its support. The diagonal over all s costs `O(U² V/M)` trivially. Summing to `U^(1/6)` gives `O(U^{5/6} V^4)` as required. Averaging the sample concludes the proof. ∎

**Absolute consequence.** Among squarefree Z-rough `B∈(Y,2Y]`, at most `Y Z^{−1/6+o(1)}` have any nonprincipal near character on the available primes `A∖{q:q|B}`. Indeed fix an active z, write `B=uz` and sum (7) by dyads over `u≤2Y/U`. In fact at most two bank primes divide B since `X^2.7>2X²`; allowing four omissions is slack. Since `log V=O(w)=o(log Z)` and `Z=n^o(1)`, this gives the bound even after summing the `O(V)` dyads. The selection of u before z avoids bounding the total number of divisors of one difference, the Δ-cost of [CUT](../z132/CUT.md) §5.

## 8. Transfer to actual earlier arrows, with a multiplicity cutoff

Construct fresh earlier pairs `(B,q′)` at the §7 scales. Use KIT §2's construction with

    J′=⌈10⁵ w^1.1⌉,   P₀=∏_{j=1}^{J′} r_j,     w^40<r_j≤2w^40,
    D₀=2^{J′},        Q′=32Y/P₀,    N′=# {primes in (Q′,2Q′]}.

The `r_j` are distinct primes split for `−pg′`, for one common `g′∈{1,2}` (use fixed-AP PNT and pigeonhole on primes with `(2/r)=−1`). Here `P₀=n^o(1)`, since `log P₀=O(w^1.1 log w)`. In particular this is **not** KIT §6's earlier law; it sacrifices the old roughness for a smaller progression cost.

For precision we count pairs with prime `Q′<q′≤2Q′`, `Y<B≤2Y`, `m′=P₀q′≡−1 mod 4g′`, `m′|B²+4pg′`, B free of primes `≤Z`, and some launch prime `L⁸<t≤L¹⁶`, `t≡3 mod 8`, `t|p+4H′²`, `(H′,(t+1)/4)=1` for `H′=(m′+1)/4`. Count each pair once, whatever the number of t. These pairs give exactly the exhibited minimizing arrow of §1 at the new Y; in particular `4B<H′≤17Y`. As in KIT we have

    # pairs ≫ N′D₀/l ≫ Y D₀/(P₀ l²).                                 (8)

Here are the changes in that proof. For the positive-proportion t test, `P₀< L⁸`, its factors are all smaller than t, and `(P₀+8L³²)L²/√Q′ ≤ exp(−.4V)` for large p. Thus KIT §2's split-prime equidistribution, separately mod P₀ and at the launch moduli, applies with the same errors. For the root discrepancy on all split q′, at frequencies through `Z^1000` only `O(w^1.1/log w)=o(J′)` primes of P₀ divide the frequency. For each `d≤Z^100` coprime to P₀, the mean absolute Fourier coefficient for normalized roots of `d²y²≡−4pg′ mod m′` is at most `(1+o(1))2^{−(J′−o(J′))/2}≤Z^−3000`, by dropping the q′ cosine and using independent units modulo P₀. Thus Erdős–Turán, Markov and a union over these d give discrepancy `≤Z^−500` simultaneously off `o(N′)` primes. At each retained q′ the B counts divisible by d are `2D₀(Y/(dm′)+O(Z^−500))`, taking `y=B/d`. Primes of P₀ cannot divide B. The same lower linear sieve at level `Z^100` leaves `≫D₀/log Z≫D₀/l` roots per q′, proving (8). No assertion of uniformity of q′ conditional on B is used.

Give the pairs equal mass, project to μ₈ on B, and let `I(B)` denote their multiplicity at B. For any fixed bank A of §1,

    μ₈{I(B)≤Z^.1 and (3) misses some unit mod B} ≤ Z^{−1/15+o(1)}.    (9)

Use only q coprime to B in (3). Outside the misses every unit class mod B is hit by some odd subset product, possibly a different subset for each class. One hit on `−1` realizes the bridge with `B/b>X/2`. No overlap hypothesis is needed.

**Proof.** All B lie in `D₀` fixed unit classes modulo P₀. We bound the number of distinct exceptional B by `(D₀Y/P₀)Z^{−1/6+o(1)}`. Non-squarefree B cost `O(D₀Y/(P₀ Z) + D₀√(Y/P₀) + √(Y P₀))` by counting divisibility by `z²` in each class for `Z<z≤√(Y/P₀)` (including the per-class rounding terms), and ignoring classes for larger z. At a squarefree B a miss forces (1) on the available primes by §1's Fourier calculation: P is a unit since all its primes are below Z, and removal costs at most four q. Let D be the conductor of the resulting character.

* For `D≤Y/P₀` choose an active `z∈(U,2U]`, `D=uz`. For each such u apply (7) and count `B/D` in its required class modulo P₀, costing `≤3Y/(uUP₀)` per class since `uU≤Y/P₀`. The extra omissions allowed in (7) cover even the bank primes dividing `B/D`. Summing the harmonic series over u and then over dyads gives `≤(D₀Y/P₀) Z^{−1/6+o(1)}`.
* For `D>Y/P₀` with some active `z>n^4`, use (7) at `u=B/z` without imposing any class condition: the other part of the character is allowed to be imprimitive. The cost `≤Y n^{−1/2+o(1)}` is sufficient since `P₀=n^o(1)`. The dyad crossing `n^4` also has `U≥n³`.
* Otherwise D is `n^4`-smooth and `D>Y/P₀`. Even ignoring the classes these B number at most

      2Y (Y/P₀)^−σ ∏_{r≤n^4 prime} (1−r^{−1+σ})^−1,
      σ=1/(4 log n).

  Indeed sum `2Y/D` over smooth D, inserting `(D P₀/Y)^σ`. The log product is `O(log log n)` by Mertens since `r^σ≤e`, whereas `σ log(Y/P₀)≫l/w^1.2`. This too fits the budget.

Multiplying the total by `Z^.1` and dividing by (8) proves (9) since `l²=Z^o(1)`. ∎

**Open sufficient inputs.** For any fixed `ε>0`, one support B outside the counted exceptions is guaranteed by any of

    #supp μ₈ > (D₀Y/P₀) Z^{−1/6+ε},
    μ₈{I(B)≤K} ≥ K Z^{−1/6+ε}    for some K≥1,
    ∑_B I(B)² / ∑_B I(B) ≤ Z^{1/6−ε}.

The second gives `μ₈{I(B)≤Z^.1}≥Z^{−1/15+ε}` as a sufficient test at `K=Z^.1`. It implies the support bound with slightly smaller ε by (8), as does the third by Cauchy: the effective support `(∑ I)²/∑ I²` is at most the actual support. These are alternative sufficient conditions, not claimed equivalent to each other. None is proved. The off-diagonal second moment asks for `P₀q₁′q₂′|B²+4pg′` at distinct primes, a modulus `≍Y²/P₀≫Y` for B in an interval of length Y, with a prescribed discriminant depending on p. The one-label discrepancy does not give this. Making high-multiplicity B into new destinations as in KIT §6 would change the target b; repeating the same budget with the guaranteed bank size of order `Z^.1=n^o(1)` shrinks rather than sustains that size, with no forced termination at a bridge.

The cutoff in (9) is far below the crude `I(B)≪L/l` bound from the size of `B²+4pg′`. If almost all incidence mass has larger multiplicity, the absolute estimate (7) cannot simply be transferred to that mass. Nor does (9) apply verbatim to KIT §6's fixed `P′=Y^{.02+o(1)}`: in the large-conductor case that progression cost is larger than the saving `n^{−1/2+o(1)}`. The tests still do not concern the tied payment modulus at b.

## 9. Paying almost a whole factor n: remove one free coordinate

Keep §§7–8's scales and any one A. Fix in advance a reserve of `⌊n/3⌋` primes in A. **Except at `≤Y n^{−1+o(1)}` integers B in `(Y,2Y]` free of primes `≤Z`**, the following holds: some `d_*|B`, `d_*≤n^55`, suffices. If odd subsets of the reserve cover all units modulo `d_*`, odd subsets of A cover all units modulo B. In fact one fixed unit translate of the reserve's image mod `d_*` has its entire inverse image covered modulo B. The translate is independent of the requested target. For `d_*=1` the hypothesis is automatic. In particular if all primes of B exceed `n^6` and B is squarefree, the proof can take `d_*=1`.

In §8, even ignoring the classes mod P₀ entirely, the μ₈-mass with `I(B)≤n^.9` for which this assertion fails is `≤n^{−.1+o(1)}` by (8). This does **not** replace the cutoff in (9) by `n^.9`: the small modulus remains. For instance μ₈-mass `≥n^{−.05}` at this cutoff **and** with reserve coverage at every eligible `d_*` would suffice for the same bridge. The tests below can lose their required saving at primes `≤n^6` (the `J≪U^(1/6)` comparison) and composite conductors `<n^20` (the `√F≥n^{10−o(1)}` comparison); §8's simultaneous divisor estimates through `Z^100` do not reach all `d_*≤n^55`.

**Setup.** Discard B sharing any prime with the bank (cost `O(Y n/X^.9)`) and those for which the product of the exact prime powers of exponent ≥2 exceeds `n^5`. The latter cost `O(Y n^{−5/3})` by summing `2Y/m` over squarefull `m>n^5`: `∑_{m squarefull}m^{−2/3}<∞` by the Euler product. The same repeated-power bound holds on every divisor of the remaining B. Take `⌈4V⌉` disjoint reservoirs off the reserve, each of `J=⌊n/(100V²)⌋` disjoint blocks of h primes as in §7. This fits for large p. The reserve, reservoirs and blocks are all fixed **before B**. Unused primes can be ignored.

Suppose we want to correct modulo `d|B`. If a prime `z>n^6` divides d, its exponent is one; set `v=z`. Otherwise, when `d>n^55`, the product of the primes occurring exactly once exceeds `n^50`, so choose a squarefree product v of them with `n^50<v≤n^56` by multiplying until crossing the threshold. In either case `d=uv`, `(u,v)=1`. We prove that off the exceptional B above, **for every such decomposition and reservoir**, even subsets of that reservoir can vary freely in at least one coordinate `z|v` while taking one fixed residue mod `d/z`.

**Block sizes.** Fix u and the reservoir. In each block take the largest fibre W of its even products modulo u as in §7, independently of v; `M=|W|≥Y^5`. Write `C_j` for its image mod v at block j. In a dyad `U<v≤2U` each nonzero difference of products has `n^o(1)` possible divisors v of the stated types. Indeed it has `O(V²)` prime factors and at most `56 log n/log Z=O(w^.1)` are used in a composite v, so the log cost is `O(w^1.1)=o(log n)`; the prime case is immediate. As in §7 the number of v with `|C_j|<8v/J` is `≤U n^{−1+o(1)}` by summing the `≫M²J/U` collisions per such v; the diagonal costs `O(UM)`, and `J=n^{1−o(1)}`. Summing over j and dividing by `J/2`, we have `|C_j|≥8v/J` on at least half the blocks except at `≤U n^{−1+o(1)}` possible v.

Let H be the stabilizer in the units mod v of `∏_j C_j`. If `|H|≤4v/J`, Kneser's lower bound `|H|+∑_j(|C_j H|−|H|)` exceeds v. Thus H has index `<J/4`. Any character trivial on H has order `≤J`. For use below, it need **not** be constant on every `C_j`: but if the stabilizer is H, Kneser implies the number of j with `|C_j H|≥2|H|` is `<J/4`, as the product lies in the group. So all characters killing H are constant on the fibres of at least `3J/4` blocks.

**Small-index tests.** For v prime, outside `≤U n^{−1+o(1)}` possibilities there is no nonprincipal character of order `≤J` constant on that many blocks. Indeed per block apply §7's positive mean-square test on its chosen W through `s=J`, with the same sample-prime omissions. Here `U≥n^6/2`, so `J≤2U^(1/6)` and the §3 estimate applies, giving `O(√U J² V^4+U² V/M)≤U n^{−1+o(1)}`. Counting blocks and dividing by `3J/4` gives the asserted exception bound. Thus H is the full group in this case.

For composite v we only need to exclude such characters of **conductor `f≥n^20`**. First discard v with `∏_{z|v}(z−1)/lcm_{z|v}(z−1)>n³`. This costs `≤U n^{−3/2+o(1)}`: in ordered prime dyads of lower endpoints `U_i`, `∏U_i≤2U`, bound the count by summing over all integers `1≤m_i≤2U_i` in place of `z_i−1`. The half moment of `∏m_i/lcm(m_i)` summed over those integers is `≤U n^o(1)` by §5's Euler product with the gcd factor omitted, now truncated at primes `≤4Y` (each specified valuation vector is bounded by counting its multiples). The log cost is `O(k^5+k log log Y+k²)=o(log n)` for `k=O(w^.1)` entries; even `(O(V))^k=n^o(1)` dyad choices suffice. This proves the deletion by Markov. Hence if `ord θ≤J` the product of its nontrivial local orders is at most `n⁴`.

For one block count all such θ with `f≥n^20` and θ constant on W. Use ordered dyads for the prime factors of f with product of lower endpoints F, so `n^{20−o(1)}≤F≤n^56`. Before expansion replace the number of possible multiples v of f in the dyad by `2U/F`, drop distinctness of the primes in f and enlarge their dyads with the smooth weights of §3. Apply the nonnegative weight `|M⁻¹ Σ_{a∈W} θ(a)|²`, equal to 1 under constancy. The number of ordered tuples of local orders `s_i≥2` with product `≤n⁴` is `≤n^{4+o(1)}` by the Rankin estimate with exponent `1+1/w`. For each such tuple:

* The diagonal costs `F² n^o(1)/M` before the factor `2U/F`.
* For distinct products `a,b∈W`, their ratio has exponent `±1` at a sample prime `>X^.9`, not dividing **any** of these orders. The §3 argument at each factor therefore gives `O(√U_i s_i V^4)`, and the product costs `√F n^{4+o(1)}`. Here (4)'s proof works also if `s_i>√U_i`: either `s_i≥4U_i` and there is no term, or omitted primes dividing `s_i` in the support cost `O(s_i (log(4U_i))²)` in degree-one terms. All sample primes exceed the entire smooth support of these smaller dyads.

After summing orders and dyads and including `2U/F`, the cost is `≤U n^{−2+o(1)}` since `√F≥n^{10−o(1)}`. Again sum over blocks and divide by `3J/4`. This excludes every character killing H of conductor at least `n^20`, outside the stated exceptional bound.

If a prime coordinate z of v is active in the annihilator of H (some character there is nontrivial at z), at least half its characters are nontrivial at z by the subgroup property. A uniform character there therefore has expected log conductor at least half the log of the product of the active primes. That product is `<n^40<v`, so at least one coordinate is inactive. By finite duality H contains the whole unit factor at that z. The product of the block images is invariant under H and nonempty. Every choice in it is realized with the **same residue mod u** by construction. Thus we can vary z alone as claimed.

**Summing and recursing.** For each u and dyad of v, at most `U n^{−1+o(1)}` exceptional v were found, each affecting `≤Y/(uv)+1≤3Y/(u U)` multiples B of uv when `uv≤2Y` (and none otherwise). The harmonic sum over u, dyads and reservoirs cost only `V^{O(1)}=n^o(1)`. Remove their union. Starting at d=B, apply the assertion with a fresh reservoir and replace d by `d/z`. This takes fewer than `4V` reservoirs. Stop once `d≤n^55` and there is no prime `>n^6` left. At each step the residue mod `d/z` used by this reservoir is fixed, so adjust the requested target there by its inverse. Upon returning from the smaller problem the choice at z can be made last. All reservoirs use even subsets, so starting with an odd subset of the reserve gives exactly the translated-image conclusion. ∎

[DIRECT](DIRECT.md) §6 (`68806a906`) uses precisely this translated-image form with separately chosen even subsets of the common tag primes. That is a **change from (3)**. DIRECT §6.1 supplies every unit by even tag products modulo the eligible `d≤n^55` avoiding its exceptional primes, including the small factors used below when eligible. Its §6 bound at multiplicity `≤n^{1−δ}` for fixed `δ>0` is also below the scale of the abstract obstruction. Sibling link resolves on integration.

## 10. Exact `1/n` and many disjoint banks: a model limitation

Even at a single large prime modulus `v≍Y`, §9's present counting budget is larger than `Y/n`. To have more than Y distinct even subset products per block needs `h≫log Y` primes, so even one reservoir would have `J≪n/log Y` disjoint blocks. The size-only bound on the number of such prime divisors per difference costs `O(h log X/log Y)`. This explains a loss in the estimate, **not** a lower bound for actual exceptions. **Assessment:** summing such charges over many disjoint banks does not itself help: different differences can have common prime divisors.

The next construction shows a genuine limitation for the **fixed P** form (3) on ambient moduli. Retain the §7 scales, and take any KIT §1 tag product P (in particular odd squarefree, prime factors `<Z`, `log P≪w^1.2(log w)²`). In the dyad `(Q,2Q]` of §1, `Q=32X/P`, start with **any** pool of primes of size at least a fixed positive fraction of the full prime count. One can partition all but a vanishing fraction of this pool into disjoint banks of n primes, for which **every bank** misses the target `−1 mod B` in (3) at **every** B in one common exceptional set of size

    ≫ (Y/n) · l/(log n log Z)                                        (10)

among Z-rough `B∈(Y,2Y]`. Even restricted to the `D₀` fixed unit classes modulo P₀ of §8 one gets (10) times `D₀/P₀`. Here `l/(log n log Z)→∞`. Thus uniform `O(Y/n)` for (3) does not follow from overlap or disjointness and prime-pool density, even if one asks only for **some bank** and only for this one target. No common b with `Pq|b²+4pg` throughout a bank is supplied; this condition is dropped. The partition satisfies KIT (1) with overlap `D=1` and total mass `≫N`. No claim concerns the empirical μ₈, §9's reduction to `d_*`, or the variable-tag labels of DIRECT §6.

**Scale of the obstruction.** The lower-bound scale (10) is `Y n^{−1+o(1)}`, smaller than §7's absolute bound and, after restriction to the classes, smaller than the distinct-modulus budget behind (9). It is consistent with §9: the primes z below lie within the residual range. Dividing the lower-bound scale `Y D₀/(P₀ l²)` in (8) by the restricted scale in (10) gives

    I* ≍ n log n log Z / l³ ≍ n w^2.3/l³ = n^{1−o(1)}.

At or above this order of multiplicity, multiplying the abstract exceptional count by the cutoff no longer gives little-oh of **that supply bound**. This compares two budgets only: it neither puts the actual incidence mass on these moduli nor contradicts any fixed `n^{1−δ}` transfer.

**Proof.** Put `t=⌊.05l/log n⌋` and take a power of two `t²≤r<2t²`. Choose t distinct primes

    2n<z<4n,        z≡1+r mod 2r,       P an r-th power modulo z.

For existence, use a smooth nonnegative fixed weight of positive integral supported in `(2,4)` on `z/n`, times `log z`. At the prescribed progression the power test is `r⁻¹∑_{s|r}∑_{ord θ=s mod z} θ(P)` by orthogonality. For `s=1` the progression contributes, after the division by r, a main term `≍n/(r φ(2r))` by Dirichlet GRH. For `s>1` apply §3 with `A_a` replaced by P and the rational twists from projecting the progression modulo `2r`. At an odd prime dividing P its valuation is one and both s and the twist conductor are powers of two, so the nontriviality argument is unchanged. This check for every twist modulo `2r` rules out an extra principal term from cyclotomic entanglement. The conductor bound has `∑log q_t` replaced by `log P` and `log P₀` by `log(2r)`, and no omitted prime lies in the support. Thus (4) applies with `U=n`, weight as above, and bound `O(√n s V^4)` (only the log-conductor and omitted-prime checks use any of the former scale assumptions). The absolute coefficients of the progression projection sum to 1. Since `r,V=n^o(1)`, even the sum of these errors is `n^{1/2+o(1)}`, sufficient after dividing by the maximum individual weight `O(log n)`. If `P=1`, simply omit the power test.

At each selected z the r-th powers have odd order because `(z−1)/r` is odd. Hence P has odd order and the 2-part of the order of `−1/P` is exactly 2. Since `v₂(z−1)=v₂(r)`, exactly `2/r` of the unit classes have order not divisible by 4. In the **whole** Q-dyad the prime proportion in these classes is `O(1/r)` by Dirichlet GRH per class: even the sum over `≤4n` classes costs `O(n√Q log²(Qn))` beyond the logarithmic-integral terms, negligible. Remove from the pool every q failing the order requirement at even one z. This loses `O(t/r)=o(1)` relatively. Partition what remains by unit class modulo the product M of the selected primes. Within each class make as many n-element banks as possible. The remainder costs `≤nM≤n(4n)^t≤X^.06`, negligible. At any selected z every odd subset of one bank has product equal to an odd power of the common class, hence of order divisible by 4. It cannot equal `−1/P`. This proves simultaneous failure on every B divisible by at least one selected z.

In one prescribed unit class mod P₀ the count of Z-rough multiples of z in the dyad is `≫Y/(P₀ z log Z)`. Indeed `z>Z`, `(z,P₀)=1`, and the dimension-one lower linear sieve on the resulting progression, omitting primes dividing P₀, has densities `1/a` at the other primes a, level `Y^.2`, and total rounding error `O(Y^.2)`; the lower product follows by Mertens. Pair intersections even without sieving cost in total `O(t²(Y/(P₀ n²)+1))`, negligible. Sum the first two inclusion-exclusion terms over the classes. The unrestricted case is identical with modulus 1. ∎
