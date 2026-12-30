# RESONANCE — mixed orders at the earlier debt

## §0

Result (§§1–3): In [KIT](../z132/KIT.md) §7's banks case at each sufficiently large hard prime, for **each** bank off `o(1)` of the earlier incidence law, the joint log budget `E<.01 l` for adaptive near-characters reaches the window `Y/P₀²<d≤Y/P₀`, even with arbitrary orders on the other components. The concurrent [TENSOR](TENSOR.md) §§1–5 `cfc8d4267` supersedes our `ord χ>d^.13` by `d>X^89900`, `ord χ>d^.239`; its (2) alone does not give this window sharpening. Also retained: the `X^.01` overlap bound (3) for `d≤Y/P₀`, the power statement (§3) and the twist-free argument.

Result (§§4–5): A different supply, via rational shifts `ph+v`, has controlled multiplicities. For **each** bank and `U≤Y^.1/2` at `Y=X²`, except at `≤U n^{−1+o(1)}` distinct prices `a=hv∈[U,2U)`, every input (4) below gives a genuine strict bridge `G→B→b`. This includes **one** admissible price `a≤n^{1−η}` for any fixed `η>0`. The subcase `r²≡1 mod 4a` already pays ES outright by §4, independently of any bank or exception count.

Label: CONDITIONAL on KIT §1's bank input (including [CUT](../z132/CUT.md) §2), [z129 CHARGE](../z129/CHARGE.md) §3, Dirichlet GRH (unrefereed external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md)), Dedekind ERH, class-field/Kummer theory, the primitive Hecke explicit formula, CRT and elementary Fourier analysis. §§1–3 also use KIT §§2,4,7.1 and §7.2's uniform log-squared estimate, here for cyclotomic degrees up to `O(Y^{1/6})` rather than `X^.01` (tested indices have positive E-summands), and the classical discriminant bound from the local different bound. §§4–5 use TENSOR §9 `4fa180a40` and its inputs including Kneser and the degree-linear Hecke estimate, the upper and lower linear sieves, Mertens and the divisor moment bound. The immediate payment in §4 is elementary.

Scope: Uniform per bank, not the same good arrivals for all banks. No claim that KIT's banks outcome occurs; the diffuse branch uses Hughes adaptations, not needed given the bank and arrival supply. No full-group hit on KIT's actual earlier law, no bound on its q′ multiplicities, no supply of (4) and no general ES conclusion. No verification of external formalizations, effective onset or priority assertion.

Review: Internal cross-lab Opus, ACCEPT-WITH-FIXES. [A](../../data/z133/xreview/REVIEW_RESONANCE_OPUS.md) `280d5edf5` on `e49c13491` §§0–3 checked the displayed deductions, margins, TENSOR statement comparison and toy append, moment and valuation checks, not the inherited supply, lock, TENSOR proofs or external analytic inputs. [B](../../data/z133/xreview/REVIEW_RESONANCE_OPUSB.md) `6fcb5d453` on `49e340ed9` §§4–5 and §0 edits checked the identities, competing lifts, sieves, Cauchy and price count, with 30 unrestricted lock, 95 supply and 63 payment replays; interfaces only for KIT/CUT, CHARGE and TENSOR, not §§1–3. TENSOR §9 at `4fa180a40` was separately [Opus-reviewed](../../data/z133/xreview/REVIEW_TENSOR_OPUSC.md) `bf687b538`, ACCEPT-WITH-FIXES. Fixes here not separately re-audited.

Triage: NULL (partial restriction on the remaining obstruction).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No launch prime `3 mod 4` split for `−p` at a unit square; (4) itself forces `(m/p)=−1` (§4). Character comparison alone is not a square detector.|
|F2 numerator eight|The label `4H−1`, square coefficient 4 and corresponding lifts below do not impose an extra even factor. No prediction for 8/131 or 8/241.|
|F3 composites|Prime p in the sign supply and gcds. No prediction for 4545.|
|F4 restricted|No restricted prediction at 409, 2521 or 3361. The bridge is unpaid; §4 separates already soluble cases.|

All sampling, also near squares, fixes p. No pooling of different banks or inference of payment from generation. The frequency test concerns an earlier debt, **not** the final class at the prescribed b.

## 1. Interface before averaging

Take p in the Mordell classes and the **banks** outcome of KIT §1. Use

    L=log p,   X=L^1000,   l=log X,   w=log l,   n=⌈exp(w^1.2)⌉,
    V=10⁸ l w,   Y=exp(V).

At `0<k<p`, `k≡3 mod 4`, `x=(p+k)/4`, minimize debt over `T=1,p`, all `G|x`, all positive `u` with `k|T+4Gu²`: for `a=(u,x/G)` the credit is `Ga` and the debt `u/a`. Fix one bank A of n distinct primes `X^.9<q<64X`, with `X<b<2X`, `g=1` or 2, odd `P=X^o(1)` such that `Pq|b²+4pg` and `Pq≡−1 mod 4g` throughout. Independently take a KIT §2 earlier pair `(B,q′)` at Y (`B=B′` there), giving a strict arrow `(1,H′) → (H′,B)` of Type II (`T=p`) unrestricted minimizers at selected direct levels, `4B<H′≤17Y`, `Y<B≤2Y`.

A hit `m=P∏_{q∈S}q≡−1 mod B` for one **odd** subset `S⊆A` would append `(H,b)` where `H=(m+1)/4`. Indeed all q are in the same class mod `4g`, whose square is 1. Thus `g|H`, and `B|H` as B is odd; `H≥B>b`. Also `m|b²+4pg`, `log m=O(nl)=o(L)`. Take

    k=(p+4H²b²/g)/m,       G=g,      u=Hb/g,       T=p.

This is integral by `4H≡1 mod m`, direct and `3 mod 4` since `g|H`, `p≡1 mod 8` and `m≡−1 mod 4`; KIT's extra `4g|b` is unused. We have `x=H I`, `m I=p+(H/g)b²`, so `(I,b)=1`. This gives the stated credit and debt, and CHARGE §3 locks the minimum since `Gu²,x/k,b=p^o(1)`, `k=p^{1−o(1)}`. The earlier credit can be released. The gap is a real one-use divisor, not a simultaneous lift of one exponent pattern in small quotients. In the absence of a hit, KIT §4's Fourier product implies that some nonprincipal character on `(ℤ/B)^×` satisfies

    ∑_{q∈A} (1−ε Re χ(q)) ≤ 4 log(4Y),        ε=±1.                   (1)

In fact if (1) fails for both signs each nonprincipal odd-subset coefficient has modulus `<2/(4Y)` by the two products of `(1±χ(q))/2`; their total is less than 1. A hit would still leave debt b unpaid.

## 2. A budget allowing arbitrary characters on the remaining components

Give the earlier pairs equal weight and write μ for the projection onto B. By KIT §§2,7.1, B has only prime factors `z>X^100`, is squarefree off μ-mass `o(1)`, and lies in one of `D₀` fixed unit classes modulo `P₀=Y^{.02+o(1)}` (`D₀=D′`, `P₀=P′` there). Any set of `≤(D₀Y/P₀) X^−.005` such integers has μ-mass `O(L l X^−.005)=o(1)`. This last conversion pays for q′ multiplicities; we will not assume uniformity on the distinct B's.

Notation in §§2–3 is local: k counts support primes, T is an index set, m in the discriminant estimate is a field degree, and D is the dyad product, not the class count D₀.

For squarefree B denote by d the product of those z with **nonprincipal** component of χ, and by `s_z` the local order there. Define

    E(χ)=∑_{z|d} max(0, ½ log z − 3 log s_z),
    W(d)=.01 l    if d≤Y/P₀,      .025 V    otherwise.

**Claim.** Except at μ-mass `o(1)` every nonprincipal χ satisfying (1) has `E(χ)<W(d)`. The exception estimate is uniform for each bank, so this also holds with probability `1−o(1)` under the KIT §4 product law. In particular at `d≤Y/P₀` a single component of order `≤z^.166` rules out (1), regardless of the other local orders. For the larger d the test charges the loss of the progression explicitly.

**Proof.** Fix `h=⌈100V⌉` distinct sampled q's in A. As in KIT §7.3 expand the nonnegative weight

    F(χ)=∏_{j=1}^h [(1+ε Re χ(q_j))/2] = ∑_a c_a χ(A_a),
    A_a=∏_{j=1}^h q_j^{a_j},    a_j∈{−1,0,1},    ∑|c_a|=1.

With respect to `|c_a|` the support size is binomial `(h,1/2)`. Terms with support `<h/4` together cost at most `exp(−h/8)` in this norm by Hoeffding. For (1), averaging F over uniform ordered distinct samples gives at least `1−2h log(4Y)/n>1/2` by the sum of the factor deficits.

Use ordered dyads `z_i∈(U_i,2U_i]`, `U_i≥X^100`, starting at `X^100`, for the support of χ, `1≤i≤k≤2·10⁶ w`, `D=∏U_i≤2Y`. Select a nonempty index set T to have specified order dyads `(S_i,2S_i]` with `S_i≥1` for `i∈T`; **all** nonprincipal characters are allowed at every other index. We can bound the number of failures by summing such tests: take T to be the positive summands in E and use just boxes with

    ∑_{i∈T} (½ log U_i − 3 log S_i) ≥ W(d) − O(k).                  (2)

Use a separate test for each of the two d ranges, replacing `W(d)` in (2) by that range's constant. There are `exp(O(w²))=X^o(1)` boxes, also counting k,T and signs. The dyads for orders need only extend to `2Y`.

In summing the nonnegative weights over support tuples we can drop distinctness of the z's and the product cutoff before expansion; with repetitions interpret χ as the product of the selected local characters. For a fixed a with at least `h/4` nonzero entries, the resulting sum factors, with the following bounds.

* **Unrestricted index.** At each z, summing over all nonprincipal characters gives `(z−1)1[A_a≡1 mod z]−1`. The numerator of `A_a−1` is nonzero by unique factorization, with log absolute value `O(hl)`. At most `O(hl)` primes divide it. Thus the sum on this dyad costs `O(U_i hl)`, **not** `O(U_i²)`. This is the step that allows even very large orders elsewhere in a small-component test.
* **Specified index.** For a fixed order `s∈(S_i,2S_i]`, sum over primes z of the dyad and characters of exact order s. The absolute value is `≪√U_i s² l^C` for an absolute C. Indeed use KIT §7.2 with principal twist, `K=ℚ(ζ_s)`. Some q occurring in `A_a` does not divide s since the product of those q exceeds `2Y`. Its valuation `±1` is unramified in K, so `M=K(A_a^{1/s})` has degree s over K, and the symbol is a faithful nonprincipal Hecke character. This argument only needs **one** such q, not that all bank primes exceed s. Primes z in the count are `1 mod s`, and cannot divide any bank prime. The degree-one prime ideals above them give exactly the values for the `φ(s)` order-s characters as in KIT.

  For the uniform bound, M is Galois over the rationals, degree `m=sφ(s)`, ramified only at primes dividing `s∏q_j` (by reducing exponents modulo s and using the binomial discriminant). The classical local different bound `v_𝔓(𝔇)≤e−1+e v_r(e)` at residue characteristic r and ramification index e gives

      log |disc M| ≤ m (log m + log s + ∑ log q_j),

  since `e|m`. By conductor-discriminant the `φ(s)` faithful characters, all with the same conductor by equality of kernels, give `log Norm 𝔣 ≪ s (hl+log(2s))`. Also `log |disc K|≤s log s`. Apply KIT §7.2's uniform primitive GRH estimate to partial dyads. Degree ≥2 and higher-power errors are `O(s√U_i log²(2U_i))` by counting underlying rational primes; if `s≥2U_i` there are no terms, and for smaller s the prime divisors of s are `≤U_i` except possibly s itself when s is prime. Omitted ramified primes of degree one therefore cost at most `O(s log(2U_i))`. Partial summation proves the bound since `h,V≪l²`. Summing the order dyad costs `≪√U_i S_i³ l^C`.

Thus the total high-support part per box is bounded by `D exp(−W(d)) X^o(1)` using (2). For the sparse part use trivial `O(U_i²)` at **every** factor, costing `D² exp(−h/8+O(k))≪D Y^−10`. These bounds do not project by the earlier progression; it is applied only as follows. In `d≤Y/P₀`, for each support tuple the complementary factor `e=B/d` costs `≤3Y/(DP₀)` per progression by CRT. In `d>Y/P₀` ignore all progressions and charge `≤2Y/D` choices. The two counts summed over boxes are then

    ≪ (D₀Y/P₀) X^{−.01+o(1)}   and   ≪ Y^{1−.025+o(1)}.

Both fit the exceptional budget even after uniform sample averaging and multiplication by 2. This proves the claim. ∎

## 3. From local orders to order

On the same population, off another μ-mass `o(1)`, for **every** divisor `d>1` of B,

    log [(∏_{z|d}(z−1))/lcm_{z|d}(z−1)] < W(d).                      (3)

Here large repeated prime indices alone would not suffice; the accumulation of small ones must be charged too.

**Proof.** Use the support dyads of §2. For any positive integers `m_i≤2U_i` put `J=∏m_i/lcm(m_i)`. The `9/10` moment summed over these integers is `≤D X^o(1)` uniformly. Indeed for each prime r take the vector `a_i=v_r(m_i)`; requiring divisibility by just those powers costs at most `2^k D/∏r^{∑a_i}` over the integers for any specified family of vectors. Thus after expanding by the exact valuations the upper bound divided by `2^kD` is the product over r of

    ∑_{a_i≥0} r^{−.1∑a_i−.9 max a_i}.

For `r≤(10k)^20` bound each factor by `(1−r^−.1)^−k`, with total log `O((1+k)^21)=o(l)`. For larger primes use `max a_i≥1` off the zero vector: the excess over 1 is at most `r^−.9 ((1−r^−.1)^−k−1)`. The single-coordinate, exponent-one terms here cost `k/r`; truncate the product at `2 max U_i≤4Y`, so this contributes `O(k log log(4Y))=o(l)` by Mertens. The remaining terms are `O(k²/r^1.1)` by the binomial series and sum to `o(l)`. This proves the moment bound. Apply it to `m_i=z_i−1` (dropping primality), and charge e as in §2. Markov gives relative losses `X^{−.009+o(1)}` in the first range and `Y^{−.0225+o(1)} P₀` or better in the second, both sufficient. ∎

As `s_z|z−1`, the ratio of their product to their lcm is bounded by that in (3) prime by prime. Consequently (1) implies

    log ord χ ≥ ∑ log s_z − W(d) > (log d)/6 − (4/3) W(d) > .13 log d,

using `d>X^100` or `d>Y/P₀` in the respective ranges. In fact §2's claim holds with `4 log(4Y)` in (1) increased to `n/(4h)`; the sole change is that the lower bound for the sample mean becomes `1−1/8`. For any χ satisfying the original (1), every nonprincipal `χ^j`, `1≤j≤√(n/(16h log(4Y)))`, therefore has the bounds for **its own** conductor: use `|1−(εχ(q))^j|≤j|1−εχ(q)|` and sign `ε^j`. The proof took unions over all candidates so also applies to powers satisfying the enlarged deficit test even if chosen arbitrarily after seeing both inputs. A near-resonance does not pass to arbitrary powers without loss.

The case of a single local component of order comparable to its prime modulus is still open here. The unrestricted-index calculation gives no saving when *all* indices are unrestricted; even the `X^o(1)` loss then matters against the actual earlier law.

## 4. Alternative earlier law — both coefficients of the shift free

Reset `Y=X²` and keep any one bank A of §1. The input is positive integers h,v,m satisfying

    a=hv≤Y^.1,     a≡1 mod 4,      (h,v)=1,      m | ph+v,
    1024Y² ≤ m ≤ p^.12,    m≡−r² mod 4a for a unit r mod 4a.        (4)

**Immediate payment and residual screen.** If `r²≡1 mod 4a`, take `B=1`, `G=(m+1)/(4a)`, `d=(ph+v)/m`. Then `k=4Gdv−p=(v+d)/h` is direct and `3 mod 4` by (4), with debt one at `(G,u=d)`. Explicitly

    4/p = 1/(Gdv) + 1/(pGdh) + 1/(pGvh).

Even when `r²≢1`, [z127 WILD](../z127/WILD.md) §2.1 (5) pays if **any** divisor of `ph+v` is `−1` or `−p mod 4a`, the latter including m when `r²≡p mod 4a`. At `h=5,v=1` the residual `r²≡9 mod 20` is exactly [PUSH](../z132/PUSH.md) §4's `m≡11 mod 20`: it pays at `p≡4 mod 5`, and at `p≡1 mod 5` WILD §2 pays unless every prime factor of `(5p+1)/6` is `1 mod 5`. No insolubility is inferred in the remaining cases. Moreover (4) forces a negative divisor: by Jacobi reciprocity `1=(−m/a)=(m/a)=(a/m)=(h/m)(v/m)=−(p/m)=−(m/p)` since `v≡−ph mod m` and `m≡3 mod 4`.

For **each** such tuple and each such r we give `≫Y/(a l^C)` distinct `Y<B≤2Y`, `B≡r mod 4a`, free of primes `≤n^6`, with locked arrows

    (1,G) → (Gd,B),      G=(m+B²)/(4a),     d=(ph+v)/m.

This generalizes the `v=1` construction of [PUSH](../z132/PUSH.md) §§1–2. We use **a** for the shift price here, not the gcd of §1. There is no claim of a multiplicity bound on the number of m for a given a. We will count prices admitting even one bad tuple, selecting one such tuple per price before charging repetitions.

**Locks.** Require `(B,m)=1` and a launch prime `L⁸<t≤2L⁸`, `t≡3 mod 8`, `t|p+4G²`, `(G,(t+1)/4)=1`. Then `G>B` by the sizes and `G≤p^.12`. At `k₀=(p+4G²)/t` take coefficient 1 and lift root G of Type II, of credit 1 since `t x₀=p(t+1)/4+G²`. This direct level has unrestricted minimum G by CHARGE §3: `x₀/k₀=p^o(1)` and its larger cost is at most `p^{.96+o(1)}` against `k₀=p^{1−o(1)}`.

Put

    k=4Gdv−p=(v+dB²)/h=(pB²+4Gv²)/m,       x=Gdv.

This is direct by (4), `k≡3 mod 4`, `k≥p^.88`, `x/k≤p^.12`. Since `(B,v)=1`, the Type II lift with coefficient G and root `dB` has credit Gd and debt B (multiply `v+dB²≡0 mod k` by `4Gd` and use `4x≡p`). We have `d≡2 mod 4` by `h≡v mod 4`, and `(B,Gv)=1` by construction. The arrow uses KIT §1's **exhibited credit** only. If `s²|G` with `s>1`, coefficient `G/s²` and root `dsB` give the same debt with gcd `ds` and credit `Gd/s`, which need not be divisible by G.

For any competing debt `z≤B`, write `x=F c V₁`, coefficient F, root `cz`, gcd c. Set `J=Gv²≤p^{.12+o(1)}`. Since `pB²≡−4J mod k`, the two congruences after multiplying by `V₁` give

    I: k | B²V₁−4J c z²,          II: k | V₁+c z².

Equality to zero in I would imply `dB²=4v F c²z²` by multiplication by `Fc` and cancellation of `Gv`, impossible modulo 4. Otherwise `V₁≥k/(2B²)` or `c≥k/(8JB²)` (for II a fortiori, since `V₁+c z²≥k`). In the first case `F c² z² ≤ 4(x/k)² B⁶`; I is excluded by size, and II gives `F c² z² B²=J` by size, impossible since `(J,B)=1`. In the second case `F V₁²≤64 (x/k)² J² B⁴`. Multiply the two congruences by `F V₁ B²`, using `xB²≡−J mod k`, to get

    I: k | F V₁² B⁴ + 4J² z²,      II: k | F V₁² B² − J z².

Their sizes `≤p^{.48+o(1)}` exclude I and force equality in II, hence `B|z`. This proves the unrestricted lock at k. Thus for any such B covered by the bank in §1 we can append `(H,b)` as there, releasing all previous credit except for the required funding of B. At these smaller Y the bank argument uses B coprime to A and P; we will count the former failures and the latter is automatic by the primes of P in CUT §2 with KIT §1's parameters.

**Supply.** Write `D=m²+4a²p`. The integer D is 5 mod 8, coprime to p, and its squarefree part is neither 1 nor 3. Take primes t in the stated dyad with

    t≡3 mod 8,     t≡1 mod 3,     (−p/t)=1,     (D/t)=−1,
    (t+1)/4 free of primes ≤n^6,      t∤am.

There are `≫L⁸/l²` such t. Here are details accounting for possible interactions in the sieve. Choose one prime `r₀≥5` dividing the squarefree part of D, and exclude `r₀` from the sieving primes. For every odd squarefree j coprime to `6r₀`, `j≤L`, the conditions before roughness with `j|t+1` have count

    (Li(2L⁸)−Li(L⁸))/(4 φ(24) φ(j)) + O(L⁶)

before deleting `t|am`. Indeed the product of either or both sign projections with any character mod `24j` stays nonprincipal by ramification at p or `r₀`; use the Dirichlet GRH prime estimate with log conductor `O(L)`, and `O(L)` prime factors for exclusions. When `r₀≤n^6`, impose additionally `t≢−1 mod r₀`. For the excluded class alone the D projection may align; its count is at most the count using only the sign at p, with relative main factor `2/(r₀−1)≤1/2`. More precisely, for a lower sieve one may subtract the **upper** linear sieve for this single excluded class with just the p sign from the lower sieve before exclusion. Its level is again `j≤L`; errors `O(L⁷)` after summation are negligible. The common densities `1/(r−1)` for primes `5≤r≤n^6`, `r≠r₀`, have dimension one and product `≫1/log(n^6)` by Mertens. Since `log L/log(n^6)→∞`, the two sieve factors both tend to 1. Factors 2,3 do not divide `(t+1)/4`. This proves the supply of t after deleting `O(L)` prime factors of am.

At each t choose one residue B mod t: for `z₀²≡−p mod t` the two values `−m±2a z₀` have product D, hence exactly one is a nonzero square, giving `t|p+4G²`. Impose also `B≡r mod 4a`. In this unit progression sieve B free of primes `≤L²` (hence `≤n^6`). With densities `1/s` at primes not dividing `4at`, level `L^100` and errors at most 1 per divisor, the lower linear sieve at ratio 50 gives `≫ Y/(at l)` survivors by Mertens. The length here is `≫L^{1791}`. Remove factors `s>L²` of m at cost `O(L(Y/(atL²)+1))`, using `ω(m)=O(L)`. Finally for each `s|(t+1)/4` prime, exclude `G≡0 mod s`. At most two classes of the progression index are forbidden: if `s∤a` use the quadratic; if `s|a` expand `G` after writing B in the progression, with linear coefficient `2B t` nonzero mod s and quadratic coefficient zero. Thus deletion costs `O(l(Y/(at n^6)+1))`, negligible.

Summing gives `≫ Y/(a l³)` incidences. Distinct t and t′ count together at most `O(Y/(att′)+1)` per pair by CRT, and the same-prime terms sum to `O(Y/a)` by the trivial progression bound. Since `a≤Y^.1`, the total second moment is `O(Y/a)`. Cauchy gives the asserted distinct count with `C=6`.

## 5. Charging arbitrary repeated debts in this law

For the fixed A, take the bad set E of squarefree B as above where the odd subsets do not cover the full group, with `B` free of primes `≤n^6` and coprime to A. By [TENSOR](TENSOR.md) §9 at `4fa180a40`, `|E|≤Y n^{−1+o(1)}`. Include also nonsquarefree rough B (`O(Y/n^6)` by counting square divisors), and B sharing a bank prime (`O(Y n/X^.9)`). These do not change the estimate.

Fix `1≤U≤Y^.1/2`. Take all prices `U≤a<2U` admitting a choice of (4),r where **none** of §4's arrivals succeeds. For each such price fix one offending tuple, with no restriction on dependence on A. Then E contains `≫Y/(U l⁶)` elements in each of the selected classes mod `4a`. We claim there are at most `U n^{−1+o(1)}` such prices, uniformly in U.

Indeed for fixed `ε>0` delete prices of divisor count `τ(a)>n^ε`. This costs `O_ε(U n^{-2+o(1)})` by any fixed integer moment order `j>2/ε`: `τ(a)^j≤τ_{2^j}(a)` by assigning prime-power layers among j divisors according to the subset of divisors present, and the usual harmonic sum gives mean `O_j((1+log(2U))^{2^j−1})=n^o(1)`. Let N be the number remaining and f the sum of their progression indicators on `(Y,2Y]`. CRT gives

    ∑ f² ≪ (Y/U²) ∑_{a selected} ∑_{a′<2U} gcd(a,a′) ≪ (Y/U) N n^ε,

because the rounding cost 1 per pair is absorbed by `U²≪Y` and the inner sum is `≤2U τ(a)`. Since `∑_E f ≫ N Y/(U l⁶)`, Cauchy gives `N≪U n^{−1+ε+o(1)}`. Take ε arbitrarily small. For a single `a≤n^{1−η}` the claimed success follows even by comparing §4's count directly to E.

This is control of repetitions on **a new input law**. It does not show that (4) occurs, or exclude late occurrences only in the exceptional prices. For `h=5,v=1` compare PUSH §4 for earlier payments and the already treated branch. For the original incidences `q′|B²+4pg′`, `P′q′≍Y`, the roots occupy fixed classes mod P′, not the price-dependent classes here. A single B can still cost `O(L/log Y)` different q′ by size, far above n. The exceptional set count alone does not control those weights. No improvement past `n^−1` at large components is established.
