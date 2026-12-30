# GRAFT — reuse a fixed residue fibre; change the terminal coefficient

## §0

Result: Outside an **absolute** `o(1)` of FUSE's incidence law μ, a b with `I_b≥ℓ^100` gives one whole move to a divisor of its part supported above `K^100` (even on the extreme tier), and if `I_b≤K` also, at least `(log p)^N` consecutive strict whole moves at unrestricted minima, all debts polylogarithmic, for each fixed N. The exceptional set can contain the entire intermediate tier.

Label: CONDITIONAL. §2's algebra and locks are elementary relative to [CHARGE](../z129/CHARGE.md) §3; the opening-prime supply uses Dirichlet GRH. The incidence law, tag selection and **only the small-factor congruence (4)** use [FUSE](FUSE.md) §2 and the first deletion of §3 (`d5bb28957`, including its Dirichlet GRH inputs). The sign test imports FUSE §§3–5 including [KIT](../z132/KIT.md) §7.2's Hecke input, with our own extension to `I_b<n` in §3. **Both** the single whole move and the long chain need §§4–5: [BACKBANK](BACKBANK.md) §10 (13) `66e4948df` (unsifted, including KIT §7.2's Dedekind ERH, Kummer and uniform Hecke explicit-formula input), Dirichlet GRH including the standard twisted prime estimate, PNT, Kneser, CRT, Hensel, Fourier inversion and elementary inequalities. External RH verification reports as in KIT, unrefereed; no independent check of the Hecke input or formalization. Only the optional diffuse outcome in §6 uses FUSE's internal Hughes adaptations. Sources at `64dabdfcc` unless pinned; sibling links resolve on integration.

Scope: Prescribed sufficiently large hard p, no effective onset or priority claim. The chain length is method-internal, not progress toward paying the last debt. The gain of the switch is crediting the entire smooth predecessor pool at once. For payment, (3) needs `m≡−1 mod 4V₀=b²/g`, **stronger** than `m≡−1 mod b`, which already pays at FUSE's other level. No unconditioned long chain or ES conclusion.

Review: Independent hostile cross-lab Opus reviews of `2bbeb2119`, both ACCEPT-WITH-FIXES. [A](../../data/z133/xreview/REVIEW_GRAFT_OPUS.md) `bdae67bad`: §§1–3 by hand, §§4–6 at fibre, parameter and assembly level; replayed unrestricted minima at 8 middle, 13 terminal and 12 opening levels including 6 payments. [B](../../data/z133/xreview/REVIEW_GRAFT_OPUSB.md) `becfbf74f`: §§2–6 by hand, spot-check of the smaller-tier adaptation; replayed 9,173 middle and 11,845 terminal identities including 537 exact triples, not brute-force minima. Neither independently reproved BACKBANK's Hecke input, FUSE's tag selection or the GRH twist estimate; no numerical test of §§4–5 or priority check. These fixes not separately re-audited.

Source review: Contrary to A's snapshot caveat, FUSE `4b83e9792` received [hostile Opus review](../../data/z133/xreview/REVIEW_FUSE_OPUS.md) `9ac7243f5` (ACCEPT-WITH-FIXES). Compared `19796b5ad` used by A/B to final `d5bb28957`: §§1–5 clarify the weaker payment class, union of tiers, exceptional character, numerical inequality and CRT decomposition without changing the imported bounds. We do not use FUSE §6.

Triage: NULL (conditional long reuse and partial payment).

STATUS delta: none.

## 1. Statement and comparison

Fix a prime `p mod 840 ∈ {1,121,169,289,361,529}`. At a direct `0<k<p`, `k≡3 mod 4`, write `x=(p+k)/4`. Minimize over all positive `G|x`, positive u and `T=1,p` with `k|T+4Gu²`. At `d=(u,x/G)` the debt is `u/d`, credit `Gd`. At different levels these unrestricted minima must strictly decrease and the new **exhibited minimizing** lift must credit a multiple of the entire preceding debt. Earlier credits and denominators can be released. We only exhibit Type II (`T=p`).

Use FUSE §§1–2, in particular

    L=log p,   ℓ=log L,   X=L^1000,   w=log log X,   a=w^1.2,
    n=⌈exp(a)⌉,   K=⌊exp(a log log a)⌋,   J=2⌈10⁹ a log a / 2⌉,
    g=1 or 2,   R₀=4g D²E,     log R₀≤.00045J,
    X<b=R₀ z<2X,   z=z₀ z₁,   z₀ supported through K^100,   z₁ above K^100,
    V₀=b²/(4g),     F=p+V₀,      A=4V₀.

Here D,E are FUSE's fixed prime products. The J common tag primes r are `3 mod 8`, with product P in FUSE's notation. Each paired prime `q∈(32X/P,64X/P]` is `7 mod 8`, and `Pq|F` since `4gF=b²+4pg`. We have `P=X^o(1)` and all q exceed `X^.9`. Write Q for the set at b, `I_b=|Q|`. The law μ on b weights it by `I_b`, before any tier restrictions, as in FUSE (5).

Fix any positive integer N and put `C=300000(N+10000)`. Off `o(1)` μ-mass the following implications hold. This absolute loss is `O(log(K^100)/J)=O(log log a/log a)` by §3. A tier must outweigh the deletion to ensure any good b there; positive mass bounded below suffices. The cutoff `I_b≥ℓ^100` is automatic at `I_b≥n`, including the extreme tier, for sufficiently large p.

1. If `I_b≥ℓ^100`, there is a strict whole move from an unrestricted minimum between `L^3000` and `L^C` to an unrestricted minimum `c|z₁`.
2. If also `I_b≤K`, one can instead make at least `L^N` consecutive strict whole moves, with all but the last debt between `L^3000` and `L^C`, and **the same terminal bound** `c|z₁`. More generally for `I_b>K` this conclusion still holds given the single span test below. No assertion of high relative probability *conditional* on the intermediate tier.

All levels have `k=p^{1−o(1)}`. All paired and tag primes are `<X²`; any additional anchor primes are `≤X²`. Internal and terminal m have `log m≤ℓ^100`, but internal levels may have very large credit and lift price (in (1), `D_m=p^{1−o(1)}`). This is a statement about debts. The last debt satisfies

    c ≤ z₁ < 2X/(4g D²E z₀).

In particular the divisor `D²E` lost from the upper bound exceeds every fixed power of n asymptotically. This is **not** a fixed-power saving on X. A value `c=1` pays.

**Span test (S).** Take the vectors of available prime factors of F through `X²` in

    (ℤ/8)^× × ∏_{r|V₀, r odd prime} {±1},

recording the residue mod 8 and all symbols `(·/r)`. Require the vector of `−1` to belong to their binary span. All are units since `V₀` is even, `p>V₀` and `F=p+V₀`. Only a basis is needed in addition to Q. We will not assume (S) on the extreme tier. This is the even-b adaptation of [SEED](SEED.md) §7 `81b574fcf`: **use `h=1,V₀=b²/(4g)`**, not the odd-source choice `h=4g,V₀=b²` (our V₀ is SEED’s v). In particular `16|A` and F is odd. A squareclass member means a unit square root of the negative modulo the **whole** A, including its 2-part.

SEED's nested divisors have stronger funding of earlier data. Here nonnested changes of divisor let the same fixed residue fibre pay many independently chosen previous debts. Distinct from [SPLICE](SPLICE.md) §§1–3 `b953b0e10`, the earlier and final products here can all be from the **same integer F**. A key arithmetic distinction in the last move is to take `k=V₀+F/m` instead of `F/m` and to maximize a square divisor jointly with the credit H in §2. No factor is borrowed from a different shift.

## 2. Transfer before any estimates

For middle moves use squarefree `m|F`, `exp(ℓ³)≤m≤exp(ℓ^100)`, and `1<y≤L^C` with `y²≡−m mod A`. Define

    D_m=F/m,    G=(m+y²)/A,    x=G D_m V₀,
    k=4x−p=V₀+D_m y²,          u=D_m y.                               (1)

Thus `p y²+4GV₀²=m k`, `k=p^{1−o(1)}<p`, `k≡3 mod 4`, `x/k≤p^o(1)`. Since `(y,V₀)=1` this gives gcd `D_m`, credit `G D_m`, debt y. Multiplying `V₀+D_m y²` by `4G D_m` proves the lift congruence. An earlier debt `Y` coprime to A is fully funded if `m≡−y² mod Y`. We will require `(y,Y)=1` for the unit target.

For clarity the unrestricted lock of SEED §8 applies here with the following checks. Write `J₁=GV₀²`. At each prime of y, `ord_r J₁≤1` by squarefreeness of `m=A G−y²`. Write a competitor `x=G′ d V`, root `d u′`, debt `u′≤y`. For I multiply `1+4G′d²(u′)²≡0 mod k` by `V y²`, using `x y²≡−J₁ mod k`. For II replace p by `4x` in `p+4G′d²(u′)²≡0 mod k` and cancel `4G′d` (a unit as `(k,x)=1`). Thus

    I: k | y² V−4J₁ d (u′)²,             II: k | V+d (u′)².

Equality to zero in I would imply `D_m y²=4V₀ G′ d²(u′)²` on multiplying by `G′d` and cancelling `GV₀`, impossible by oddness of the left side. In II the dividend `V+d(u′)²` is positive. In either case the absolute value is at least k, so `V≥k/(2y²)` or `d≥k/(8J₁ y²)`. In the first range `G′d²≤(x/V)²≤p^o(1)`, so the original I test is impossible by size and II after multiplying by `y²` gives `G′d²(u′)² y²=J₁`, also impossible. In the other range `G′V²≤(x/d)²≤p^o(1)`. Multiply the displayed congruences by `G′ V y²` and use `x y²≡−J₁ mod k`; size excludes I (positive dividend `G′V²y⁴+4J₁²(u′)²`), and II gives `G′ V² y²=J₁(u′)²`, forcing `y|u′` by the valuation bound. This proves minimality.

**Terminal switch.** Set `B=D²E z₀`, so `b=4g B z₁`. Suppose a divisor m of F in the same height range satisfies

    m≡−1 mod 16g B²,    m≡−1 mod Y                                  (2)

for the last preceding odd debt Y. Write `H=(m+1)/4`. Let e be the largest divisor of b with `e²|4gH`. The largest is also largest by divisibility (take prime valuations). Thus `4g B|e`, and

    c=b/e | z₁,       d=e²/(4g),    G=H/d,    u=d c,
    k=V₀+D_m,         x=H D_m.                                        (3)

Indeed `4H D_m=p+V₀+D_m`, `d c²=V₀`, `m k=p+4H V₀`, `G u²=H V₀`. This gives the lift at a direct level, with gcd d by `(b,D_m)=1`, and **credit H divisible by Y**. To verify the minimum when `c>1`, write `G=G₀ s₀²` with `G₀` squarefree. Then `(c,s₀)=1` by maximality of e: a common prime r would allow `er` instead. For coefficient `G₀`, root `s₀u`, the gcd is `s₀ d(c,s₀D_m)=s₀ d`. Use CHARGE §3 (2) at `k=p^{1−o(1)}`, with `H V₀,x/k,c≤p^o(1)` to obtain the unrestricted minimum c. The original, possibly nonsquarefree coefficient G is the minimizing lift claiming credit H. If `c=1` minimality is automatic; `k=D_m+d` and the denominators are `x,pH,pG D_m` by `x=Gd D_m`.

**Opening.** Choose a prime `L⁸<r_*≤2L⁸`, `3 mod 4`, with `−p` square there and `r_*∤A`. There are `≫L⁸/ℓ` choices by the ordinary Dirichlet GRH prime estimate on the dyad (the sign twist ramified at p survives projection mod 4, log-weight error `O(L⁶)`, and `O(ℓ)` exclusions). Fix a unit root `4y²≡−p mod r_*`. For any `L^3000<y≤L^C` in this class and coprime to `(r_*+1)/4`, use `k₀=(p+4y²)/r_*`, coefficient 1 and root y. This is direct and `r_* x₀=p(r_*+1)/4+y²` gives gcd one. CHARGE §3 (2) again applies. Thus the first y may go directly to (3) or to a smaller y in (1). Different debts force different levels.

## 3. Affording both anchor residues

**Small part at all multiplicities.** Use FUSE §2's tag choice, including the condition `ψ(−q)=1` at the possible exceptional character, and the first deletion in its §3. Thus `z₀≤exp(.0001J)` off `O(log W/J)` μ-mass **without a multiplicity cutoff**, `W=K^100`. Indeed the truncated log expectation is `O(log W)` by FUSE (5); the higher powers cost `O(W^−1/2+W² exp(−.009J))` by summing reciprocals of prime powers in `(W,W²]` of bases `≤W`, split at `√W`, plus the discrepancy errors. Let `A₀=16g B²`; `A₀|A`, `log A₀≤.0012J`. For every fixed odd subset product Q₁ of the paired primes there is an even tag product T such that

    −Q₁ T≡1 mod A₀.                                                   (4)

In fact work on the kernel of reduction modulo 8 of the units mod `A₀`. All tag products of even length and all `−Q₁` belong. Extend each character to the full group. All tags are units since `A₀|A`, and the primitive conductor is `≤exp(.006J)`. Except for the principal restriction and the possible single exceptional restriction, FUSE §2 gives absolute real part of the mean on tags `≤.97`. The unrestricted subset average weighted by the even indicator has coefficient `½[∏((1+χ(r))/2) + ∏((1−χ(r))/2)]`, where each product uses the factors `(1±χ(r))/2`. Conditioning on even length divides by `½`, as in FUSE §5. Thus the normalized coefficient has modulus `≤2 exp(−.0075J)` by the geometric mean inequality on the squared moduli `(1±Re χ(r))/2`. The sum of these errors is `o(1)`. The exceptional restriction can occur only if the conductor of ψ divides `lcm(8,A₀)=A₀`. Then the restriction evaluates to 1 at `−Q₁` by the launch condition (twists through 8 do not matter); the coefficient is nonnegative if the tag phases are real and `≤2·2^{−J/2}` in modulus otherwise since `ψ²` factors through 8. Orthogonality proves (4). This uses a small **conductor**, not an assertion that the FUSE quotient bound K exceeds `A₀`.

**Sign step at the intermediate tier.** For `n≤I_b≤K`, FUSE §1's first conclusion gives (S) off another `o(1)` of the unconditioned μ. Indeed fix a singleton q, map the kernel mod 8 in the units mod `4b` to the vectors of signs at odd primes of V₀ (they all divide b), and take the subgroup of sign vectors obtained by even tag subsets. This is a linear subspace by symmetric difference. If the vector of `−q` were not in it, a binary functional separating the vector from this subspace would give a quotient of order two in which **no** even subset works, contradicting FUSE. Thus one even subset corrects all signs, and `−q T≡1 mod 8` as required. The same proof works for a fixed odd subset of any size.

**Our adaptation for `ℓ^100≤I_b<n`.** In FUSE notation `l_X=log X`, `M₀=2^J X/(R₀P)`. Beyond the first deletion above, the ambient counts of FUSE §3 and §5's Markov step are `O(M₀ K^−5)` and `≤M₀ exp(−.0002J)` respectively. Multiplying by the cutoff K and dividing by `∑ I_b≫M₀/l_X` from FUSE (5) gives `O(l_X K^−4+l_X K exp(−.0002J))=o(log W/J)`. On the survivors the §5 low-order inversion for fixed singleton S uses only the tag estimates and the exceptional sign of that q; it never uses the subbank size. This gives the same order-two test, not the high-order or collision conclusion.

**Freezing residues.** Put aside a basis for (S) when available, at most `O(ℓ)` primes. For a terminal-only construction omit the basis. Outside the basis take a fixed odd number between `ℓ³` and `2ℓ³` of Q as padding. Use disjoint blocks of other Q-primes for variable products: every block will always use an even subset, with its product fixed **modulo A**. Section 4 chooses the fibres before any target in the smooth pool. Define Q₁ as the padding times one fixed representative from each such fibre. This is the odd subset product in (4); replacing any representatives within their fibres keeps Q₁ fixed modulo A, hence also modulo `A₀`. For the middle family multiply further by a fixed subset of the basis correcting its squareclass to that of `−1`. This gives a fixed residue `ρ mod A` with `−ρ` a unit square, by Hensel at odd primes and the dyadic criterion `1 mod 8` at every precision `≥3`. For the terminal family instead multiply by the fixed T from (4). This fixes a second residue mod A satisfying (2)'s first test. These are separate families; the terminal multiplier does not use any basis prime **in addition** to the tags. No tag equals a paired q. All resulting divisors are squarefree, and `exp(ℓ³)≤m≤exp(ℓ^100)` by the block counts below.

## 4. A whole smooth pool with freedom inside one frozen fibre

Let `U=ℓ^10000`. Take two colors of independent uniform prime draws in `(U,2U]`. In each color take

    j=⌈10(N+10000)ℓ/log ℓ⌉ blocks of d₁=⌈ℓ^10⌉ draws.

Write R₁ for the product of **all** draws. With probability `1−o(1)` they are distinct, coprime to `A r_*(r_*+1)`, the tags, and the basis. This follows by PNT and the union bound (`2j d₁≤ℓ^12`, forbidden primes `O(ℓ)`). They are smaller than any Q-prime. Also `log R₁=O_N(ℓ^11)=o(ℓ^12)`.

For every draw position assign `⌈ℓ^63⌉` blocks of `h₁=⌈ℓ^12⌉` fresh paired primes each. This uses `O(ℓ^87)` prime slots altogether, affordable at `I_b≥ℓ^100`. Choose **once** in each block a largest fibre 𝒲 modulo A of its even subset products. This fixes the residues in §3, with no need to know R₁. We claim that with probability `1−o(1)` the variable products from these 𝒲 cover every unit mod R₁, hence also after either fixed multiplication in §3.

Fix a draw position, write s for its prime and freeze all other draws. In each block assigned to it choose a largest subfibre 𝒱 of 𝒲 modulo `R₁/s`. Thus its size satisfies

    M₁=|𝒱|≥2^{h₁−1}/(φ(A) φ(R₁/s))>U^3,

and 𝒱 has been chosen **without s**. For uniform s its image has size `≥U/ℓ^60` except with probability `O(ℓ^−45)`: any nonzero difference has log absolute value `O(ℓ^13)`, hence `O(ℓ^13)` possible prime divisors. The expected collision count is `≤ M₁+O(M₁² ℓ^13 log U/U)`, whereas a smaller image costs `> M₁² ℓ^60/U` by Cauchy. Moreover except with probability `o(ℓ^−45)` no nonprincipal character of order `≤ℓ^62` is constant on 𝒱. Sum the nonnegative weight

    |M₁⁻¹ ∑_{a∈𝒱} θ(a)|²

over those characters and average over s. The diagonal costs `O(ℓ^124/M₁)`. For distinct u₁,u₂ in 𝒱 the ratio `u₁/u₂` has exponents `0,±1` on h₁ large primes with at least one nonzero entry. Apply BACKBANK §10 (13) for this ratio with order cutoff `ℓ^62` (its proof sums the bounds per order up to `ℓ^100`); this gives `≤ℓ^−4000` in absolute value for the off-diagonal average. The scale matches literally: all paired primes exceed every tested order, `log(u₁u₂)=O(ℓ^13)`, dyad U, no progression twist. No summation over characters of `R₁/s` is needed.

By Markov and union over the `≤ℓ^12` positions, at each s at least half the assigned blocks pass both tests, with probability `1−o(1)`. Take their product set modulo s. If its stabilizer has index `>ℓ^62`, Kneser's bound with this stabilizer exceeds the group size, since each good block contributes at least `U/ℓ^60−2U/ℓ^62`. At any index `2≤i≤ℓ^62`, a nonprincipal character killing the stabilizer is nonconstant on each good block, so Kneser gives at least one new coset per block, again too many. Thus the product covers all units at s. Other blocks may take an arbitrary member of their subfibre. Their residues away from the assigned coordinate are fixed, so the corrections at all coordinates can be chosen independently after accounting for those fixed factors. This proves the claim. It is an actual one-use product for each request; reusing letters at **different levels** is allowed.

## 5. Interleaving the two colors without loss of the residue

Using just one color, select one prime from each of its j draw-blocks and let y be their product. Always

    L^3000 < U^j ≤ y ≤ (2U)^j < L^C.

At `k_*=A r_*≤L^2020`, prescribe a unit class α by the opening condition and `y²≡−ρ mod A` (or `y≡1 mod A` for terminal-only use). We need many **strictly ordered, consecutively coprime** y in the class. Plain multiplicity in a progression would not show this. We prove that, with probability `1−o(1)` over the two pools, both colors occur in each of `≥L^N` separated log intervals. This is compatible with §4; the class is chosen before these draws.

Put `σ=N+10`, `δ=L^−σ`. Conditional on one color's draws, give the `d₁^j` choices equal mass. Restrict to `y≡α mod k_*`, multiply the measure by `φ(k_*)`, push forward to `log(y/U^j)` and convolve with `δ^−1 f(·/δ)`, f a fixed nonnegative smooth function supported in `[−1,1]` of integral one. Denote the resulting density by P₁. Let P₀ be the analogous convolution of the **j-fold sum of independent continuous logs** `log(s/U)` where s has probability density proportional to `1/log s` on `(U,2U]`. Then uniformly for the two colors, with probability `1−o(1)`,

    sup_x |P₁(x)−P₀(x)| ≤ 1/(100j).                                 (5)

Here are the frequency estimates. Use Fourier transform with phase `exp(iτ x)`. For any character χ mod `k_*`, let `μχ(τ)` be the expectation of `χ(s)(s/U)^{iτ}` at one uniform prime draw, and `ν(τ)` the analogous continuous transform without χ. For `|τ|≤L^{3σ}`,

    μχ(τ)=1[χ principal] ν(τ)+O_N(ℓ^−1000),      |ν(τ)|≪1/(1+|τ|).

The second bound is integration by parts. For the first use the standard Dirichlet GRH explicit-formula estimate, uniformly on `U≤u≤2U`,

    ∑_{U<n≤u} Λ(n) χ(n) n^{iτ}
       = 1[χ principal] ∫_U^u s^{iτ} ds + O(√U log²(k_* U(2+|τ|))).

Here `log(k_* U(2+|τ|))=O_N(ℓ)`. Removing prime powers and the logarithmic weight by partial summation and normalizing by the prime count suffices. The twist remains inside the sums during partial summation.

Before smoothing, character inversion gives a sum over χ with unit coefficients `overline(χ(α))` of products of j empirical means, one per block. The expected modulus of one such mean is at most `|μχ|+d₁^−1/2` by the variance bound; the blocks are independent. For a nonprincipal χ or `|τ|≥ℓ²`, the expected product modulus is at most `(C₁/ℓ²)^j` for an absolute constant `C₁` at large p. The same bound applies to the continuous product at those high frequencies. Thus even summing over `≤L^2020` characters and integrating to `L^{3σ}` costs `o(ℓ^−5)` there, by the choice of j. For the remaining principal frequencies, telescoping products of factors of modulus at most one costs in expectation `O(j ℓ^−5)` at each frequency, hence `O(j ℓ^−3)=o(1/j)` after integration. Beyond `L^{3σ}` bound the unsmoothed transforms trivially by `1+L^2020` and integrate `O_k((δ|τ|)^−k)` for fixed sufficiently large k. Fourier inversion and Markov prove (5).

P₀ has mass one, is bounded by an absolute constant (already true for the first continuous log), and has support in `[−δ,j log 2+δ]`. The set where `P₀≥1/(10j)` has measure bounded below. Greedy packing gives `≫1/δ` points of this set separated by `4δ`; each δ-neighborhood contains a log from **both** colors by (5) and the support of f. In decreasing order choose alternately from the two colors, obtaining at least `L^N` distinct y in the required class with adjacent gcd one, since the pools are disjoint. This archimedean step addresses ordering, not any distribution of p or of a solution count. ∎

## 6. Assembly, quantitative alternatives and the gap

On (S), use the first y at the opening. For each adjacent pair `Y>y`, §4 applied to the middle family gives `m≡−y² mod Y`: this is a unit target by §5 and `Y|R₁`; extend it arbitrarily to a unit modulo R₁. The frozen residue ensures `m≡−y² mod A`. Thus (1) realizes a strict link. Finally use **one** terminal m with `m≡−1 mod R₁`; (2)–(3) apply to the last y. In particular this same terminal receiver can accept any of the smooth y, and gives a strict decrease since `c≤b<2X`. Without (S), take just an opening y and this terminal receiver, making one strict move. All choices of blocks, powers and corrections are at the given p. This proves §1.

* At every sufficiently large hard p either FUSE §2's diffuse consequence occurs or μ-mass `1−o(1)` has `I_b≥n` (recall `n≫ℓ^100` asymptotically). In the latter case the above one-move terminal result holds on `1−o(1)` of the law. This statement importing the diffuse alternative needs its Hughes inputs. Neither that dichotomy nor the two-tier theorem forces the existence of an intermediate-tier b. If the diffuse outcome fails **and** no long chain as above exists, then outside `o(1)` μ-mass one must have `I_b>K` **and failure of (S)**, even allowing every prime factor of F through `X²` in (S).
* The `L^N` preterminal debts need not exhaust the interval `(L^3000,L^C]`, since `C>N`. No pigeonhole contradiction follows; earlier credits are released and the same terminal level accepts one opening directly.
* The switch uses the complete square part affordable by H at b. In particular it pays exactly when `b²|4gH`, equivalently `m≡−1 mod 4V₀`. A weaker congruence `m≡−1 mod b` can already pay at **another** level (`k=F/m`, root `b/(4g)`, coefficient g; see FUSE §1). The modulus `4V₀=b²/g` is quadratic in b. At the weaker hit alone the guarantee for e in (3) from `b|m+1` is just the divisor with prime exponents `⌊ord_r(gb)/2⌋` capped by those of b, not necessarily even a square-root factor when b has a large squarefree part. There is no proof of either hit at a general b. The value in (3) divides z₁, not necessarily every divisor of z₁. On the good b of FUSE §3, `z₀≤exp(.0001J)` and `z=b/R₀=X^{1−o(1)}` actually imply `z₁=X^{1−o(1)}`. Thus the guaranteed divisor bound alone is **not** close to one.
* Why not take a tiny y in (1)? Even if we release the earlier credit, fixing one of our fibres freezes `−m mod A` to a single value; in `[1,b/(2√g))` it has at most one positive square root since these squares are below A. Sign span gives no location bound. A tiny root `y=1` here would again require the full class `−1 mod A`. Also, for `m|F` with `m` larger than `V₀ h′+v′`, a proposed new positive shift `m|p h′+v′` necessarily has `v′=V₀ h′` by subtraction. For (1) with a different coprime small shift one therefore cannot simply delete the vetoed factor while retaining that long divisor. In fact (S) is necessary for even one (1) using only primes through `X²`: take the sign vector of `m≡−y² mod A`. This necessity does not extend to an arbitrary different construction of a chain. No proof using a newly factored shift is given.

**PINCH diffuse join gap (Assessment).** In [PINCH](PINCH.md) `edb1d2c5c` §§1,5.1 take `λ=10¹² ℓ log ℓ`, `Y=exp λ`, `D=1`, roughness `λ^10000` and no extra avoidance. Write `J′,P′` for its tag count and product. The cap 42 off its exception leaves `≫|Ω′|/log λ` distinct arrivals in the diffuse case, but `|Ω′|≍Y 2^{J′}/(P′ log λ)`. Dropping the root classes would require an absolute exception `o(Y 2^{J′}/(P′ log² λ))`. The factor `P′/2^{J′}=Y^{.002+o(1)}` alone exceeds every fixed power of n. Freezing the cofactor u in an arrival `us` leaves the prime s in just `2^{J′}` classes modulo P′; §4's uniform-prime estimate cannot be conditioned on these for free. Removing smaller prime coordinates first does not remove this cost if a character can be active on every component. Thus even a hypothetical ambient saving by a fixed power of n would not justify appending (3) there.

**Screens.** F1: the opening prime `3 mod 4` split for `−p` cannot exist at an odd unit square. F2: the literal 4 in `V₀`, `A` and `4H−1`, and the square budget in (3), give no additional evenness assertion or prediction at 8/131 or 8/241. F3: primality in GRH projections, units and locks; no use at 4545 or 105. F4: neither ★, López nor `II₁` is forced at 409, 2521 or 3361. Near-squares are included in the stated asymptotic range. Long reuse beats the multiplicative growth of a nested prefix on these hypotheses, not B2: interleaving arbitrary smooth receivers and paying their full class does not permit specifying the tied residue at the *large* factors of z₁.
