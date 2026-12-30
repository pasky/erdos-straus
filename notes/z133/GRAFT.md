# GRAFT — reuse a fixed residue fibre; change the terminal coefficient

## §0

Result: On FUSE's incidence law, one rich b in the good intermediate tier gives **at least `(log p)^N` consecutive strict whole moves at unrestricted minima, all debts polylogarithmic**, for any fixed N. Even without the sign hypothesis, including on the extreme tier, one whole move ends at a divisor of the part of b supported above `K^100`. The terminal lift can credit the entire smooth predecessor pool at once. The extreme-tier conclusion concerns the good b specified in §1 (an absolute exceptional μ-mass `o(1)`).

Label: CONDITIONAL. §§1–3 arithmetic is elementary relative to [CHARGE](../z129/CHARGE.md) §3; the source law and tier lengths use [FUSE](FUSE.md) §§1–5 `19796b5ad` at its original parameters. The small-factor terminal test alone needs only its §2 and the first deletion of §3. Given the bank and corresponding sign/tag properties, §§4–6 use [BACKBANK](BACKBANK.md) §10 (13) `66e4948df` (unsifted, including [KIT](../z132/KIT.md) §7.2's Dedekind ERH, Kummer and uniform Hecke explicit-formula input), Dirichlet GRH, the prime estimate and shifted log-derivative argument of [CORREL](../z131/CORREL.md) §2.2, PNT, Kneser, CRT, Hensel, Fourier inversion and elementary inequalities. External RH verification reports as in KIT, unrefereed; no independent check of the Hecke input or formalization. Only the optional diffuse outcome in §6 uses FUSE's internal Hughes adaptations. Sources at `64dabdfcc` unless pinned; sibling links resolve on integration.

Scope: Prescribed sufficiently large hard p, no effective onset or priority claim. No claim the intermediate tier occurs, or that its complement forces payment. The tiny terminal target is not controlled at all primes. Neither the absolute existence of this long chain nor ES follows.

Review: none.

Triage: NULL (conditional long reuse and partial payment).

STATUS delta: none.

## 1. Statement and comparison

Fix a prime `p mod 840 ∈ {1,121,169,289,361,529}`. At a direct `0<k<p`, `k≡3 mod 4`, write `x=(p+k)/4`. Minimize over all positive `G|x`, positive u and `T=1,p` with `k|T+4Gu²`. At `d=(u,x/G)` the debt is `u/d`, credit `Gd`. At different levels these unrestricted minima must strictly decrease and the new **exhibited minimizing** lift must credit a multiple of the entire preceding debt. Earlier credits and denominators can be released. We only exhibit Type II (`T=p`).

Use FUSE §§1–2, in particular

    L=log p,   t=log L,   X=L^1000,   w=log log X,   a=w^1.2,
    n=⌈exp(a)⌉,   K=⌊exp(a log log a)⌋,   J=2⌈10⁹ a log a / 2⌉,
    g=1 or 2,   R₀=4g D²E,     log R₀≤.00045J,
    X<b=R₀ z<2X,   z=z₀ Z,   z₀ supported through K^100,   Z above K^100,
    v=b²/(4g),     F=p+v,      A=4v.

Here D,E are FUSE's fixed prime products. The J common tag primes r are `3 mod 8`, with product P in FUSE's notation. Each paired prime `q∈(32X/P,64X/P]` is `7 mod 8`, and `Pq|F` since `4gF=b²+4pg`. We have `P=X^o(1)` and all q exceed `X^.9`. Write Q for the set at b, `I_b=|Q|`. The law μ on b weights it by `I_b`, before any tier restrictions, as in FUSE (5).

Fix any positive integer N and put `C=300000(N+10000)`. Off `o(1)` μ-mass the following implications hold:

1. If `I_b≥t^100`, there is a strict whole move from an unrestricted minimum between `L^3000` and `L^C` to an unrestricted minimum `c|Z`.
2. If also `I_b≤K`, one can instead make at least `L^N` consecutive strict whole moves, with all but the last debt between `L^3000` and `L^C`, and **the same terminal bound** `c|Z`. More generally for `I_b>K` this conclusion still holds given the single span test below. No assertion of high relative probability *conditional* on the intermediate tier.

All levels have `k=p^{1−o(1)}`. All paired and tag primes are `<X²`; any additional anchor primes are `≤X²`. Internal and terminal m have `log m≤t^100`, but internal levels may have very large credit and lift price (in (1), `D_m=p^{1−o(1)}`). This is a statement about debts. The last debt satisfies

    c ≤ Z < 2X/(4g D²E z₀).

In particular the divisor `D²E` lost from the upper bound exceeds every fixed power of n asymptotically. This is **not** a fixed-power saving on X. A value `c=1` pays.

**Span test (S).** Take the vectors of available prime factors of F through `X²` in

    (ℤ/8)^× × ∏_{r|v, r odd prime} {±1},

recording the residue mod 8 and all symbols `(·/r)`. Require the vector of `−1` to belong to their binary span. All are units since `v` is even, `p>v` and `F=p+v`. Only a basis is needed in addition to Q. We will not assume (S) on the extreme tier. This is the even-b adaptation of [SEED](SEED.md) §7 `81b574fcf`: **use `h=1,v=b²/(4g)`**, not `h=4g,v=b²`. In particular `16|A` and F is odd. A squareclass member means a unit square root of the negative modulo the **whole** A, including its 2-part.

SEED's nested divisors have stronger funding of earlier data. Here nonnested changes of divisor let the same fixed residue fibre pay many independently chosen previous debts. Distinct from [SPLICE](SPLICE.md) §§1–3 `b953b0e10`, the earlier and final products here can all be from the **same integer F**. A key arithmetic distinction in the last move is to take `k=v+F/m` instead of `F/m` and to maximize a square divisor jointly with the credit H in §2. No factor is borrowed from a different shift.

## 2. Transfer before any estimates

For middle moves use squarefree `m|F`, `exp(t³)≤m≤exp(t^100)`, and `1<y≤L^C` with `y²≡−m mod A`. Define

    D_m=F/m,    G=(m+y²)/A,    x=G D_m v,
    k=4x−p=v+D_m y²,          u=D_m y.                               (1)

Thus `p y²+4Gv²=m k`, `k=p^{1−o(1)}<p`, `k≡3 mod 4`, `x/k≤p^o(1)`. Since `(y,v)=1` this gives gcd `D_m`, credit `G D_m`, debt y. Multiplying `v+D_m y²` by `4G D_m` proves the lift congruence. An earlier debt `Y` coprime to A is fully funded if `m≡−y² mod Y`. We will require `(y,Y)=1` for the unit target.

For clarity the unrestricted lock of SEED §8 applies here with the following checks. Write `J₁=Gv²`. At each prime of y, `ord_r J₁≤1` by squarefreeness of `m=A G−y²`. Write a competitor `x=E₁ d V`, root `d u′`, debt `u′≤y`. Its congruence multiplied by V implies

    I: k | y² V−4J₁ d (u′)²,             II: k | V+d (u′)².

Equality to zero in I would imply `D_m y²=4v E₁ d²(u′)²` on multiplying by `E₁d` and cancelling `Gv`, impossible by oddness of the left side. Hence `V≥k/(2y²)` or `d≥k/(8J₁ y²)`. In the first range `E₁d²≤(x/V)²≤p^o(1)`, so the original I test is impossible by size and II after multiplying by `y²` gives `E₁d²(u′)² y²=J₁`, also impossible. In the other range `E₁V²≤(x/d)²≤p^o(1)`. Multiply the displayed congruences by `E₁ V y²` and use `x y²≡−J₁ mod k`; size excludes I (positive dividend `E₁V²y⁴+4J₁²(u′)²`), and II gives `E₁ V² y²=J₁(u′)²`, forcing `y|u′` by the valuation bound. This proves minimality.

**Terminal switch.** Set `B=D²E z₀`, so `b=4g B Z`. Suppose a divisor m of F in the same height range satisfies

    m≡−1 mod 16g B²,    m≡−1 mod Y                                  (2)

for the last preceding odd debt Y. Write `H=(m+1)/4`. Let e be the largest divisor of b with `e²|4gH`. The largest is also largest by divisibility (take prime valuations). Thus `4g B|e`, and

    c=b/e | Z,       d=e²/(4g),    G=H/d,    u=d c,
    k=v+D_m,         x=H D_m.                                        (3)

Indeed `4H D_m=p+v+D_m`, `d c²=v`, `m k=p+4H v`, `G u²=H v`. This gives the lift at a direct level, with gcd d by `(b,D_m)=1`, and **credit H divisible by Y**. To verify the minimum when `c>1`, write `G=G₀ j²` with `G₀` squarefree. Then `(c,j)=1` by maximality of e: a common prime r would allow `er` instead. For coefficient `G₀`, root `ju`, the gcd is `j d(c,jD_m)=j d`. Use CHARGE §3 (2) at `k=p^{1−o(1)}`, with `H v,x/k,c≤p^o(1)` to obtain the unrestricted minimum c. The original, possibly nonsquarefree coefficient G is the minimizing lift claiming credit H. If `c=1` minimality is automatic; `j₀=(D_m+d)/k` is then 1 and the denominators are `x,pH j₀,pG D_m j₀` by `x=Gd D_m` and `k j₀=D_m+d`.

**Opening.** Choose a prime `L⁸<r_*≤2L⁸`, `3 mod 4`, with `−p` square there and `r_*∤A`. There are `≫L⁸/t` choices by the ordinary Dirichlet GRH prime estimate on the dyad (the sign twist ramified at p survives projection mod 4, log-weight error `O(L⁶)`, and `O(t)` exclusions). Fix a unit root `4y²≡−p mod r_*`. For any `L^3000<y≤L^C` in this class and coprime to `(r_*+1)/4`, use `k₀=(p+4y²)/r_*`, coefficient 1 and root y. This is direct and `r_* x₀=p(r_*+1)/4+y²` gives gcd one. CHARGE §3 (2) again applies. Thus the first y may go directly to (3) or to a smaller y in (1). Different debts force different levels.

## 3. Affording both anchor residues

**Small part at all multiplicities.** Use FUSE §2's tag choice, including the condition `ψ(−q)=1` at the possible exceptional character, and the first deletion in its §3. Thus `z₀≤exp(.0001J)` off `o(1)` μ-mass **without a multiplicity cutoff**. Let `A₀=16g B²`; `A₀|A`, `log A₀≤.0012J`. For every fixed odd subset product Q₁ of the paired primes there is an even tag product T such that

    −Q₁ T≡1 mod A₀.                                                   (4)

In fact work on the kernel of reduction modulo 8 of the units mod `A₀`. All tag products of even length and all `−Q₁` belong. Extend each character to the full group. All tags are units since `A₀|A`, and the primitive conductor is `≤exp(.006J)`. Except for the principal restriction and the possible single exceptional restriction, FUSE §2 gives absolute real part of the mean on tags `≤.97`. By the even-subset projector the coefficient is the sum of the products of `(1±χ(r))/2`, so has modulus `≤2 exp(−.0075J)` by the geometric mean inequality on the squared moduli `(1±Re χ(r))/2`. The sum of these errors is `o(1)`. In the exceptional case the restriction evaluates to 1 at `−Q₁` by the launch condition (twists through 8 do not matter); the coefficient is nonnegative if the tag phases are real and `≤2·2^{−J/2}` in modulus otherwise since `ψ²` factors through 8. Orthogonality proves (4). This uses a small **conductor**, not an assertion that the FUSE quotient bound K exceeds `A₀`.

**Sign step at the intermediate tier.** For `n≤I_b≤K`, FUSE §1's first conclusion gives (S) off another `o(1)` of the unconditioned μ. Indeed fix a singleton q, map the kernel mod 8 in the units mod `4b` to the vectors of signs at odd primes of v (they all divide b), and take the subgroup of sign vectors obtained by even tag subsets. This is a linear subspace by symmetric difference. If the vector of `−q` were not in it, a binary functional separating the vector from this subspace would give a quotient of order two in which **no** even subset works, contradicting FUSE. Thus one even subset corrects all signs, and `−q T≡1 mod 8` as required. The same proof works for a fixed odd subset of any size. For `t^100≤I_b<n` the proof of FUSE §§3–5 through the low-order projection is unchanged: its deletions only require `I_b≤K`, and the projector argument with a singleton needs no lower bound on the number of q. We do not import the high-order or collision conclusion in this smaller range.

**Freezing residues.** Put aside a basis for (S) when available, at most `O(t)` primes. For a terminal-only construction omit the basis. Outside the basis take a fixed odd number between `t³` and `2t³` of Q as padding. Use disjoint blocks of other Q-primes for variable products: every block will always use an even subset, with its product fixed **modulo A**. Section 4 chooses the fibres before any target in the smooth pool. Multiplying by the padding thus gives a fixed odd-subset residue. For the middle family multiply further by a fixed subset of the basis correcting its squareclass to that of `−1`. This gives a fixed residue `ρ mod A` with `−ρ` a unit square, by Hensel at odd primes and the dyadic criterion `1 mod 8` at every precision `≥3`. For the terminal family instead multiply by the fixed T from (4). This fixes a second residue mod A satisfying (2)'s first test. These are separate families; the terminal multiplier does not use any basis prime **in addition** to the tags. No tag equals a paired q. All resulting divisors are squarefree, and `exp(t³)≤m≤exp(t^100)` by the block counts below.

## 4. A whole smooth pool with freedom inside one frozen fibre

Let `U=t^10000`. Take two colors of independent uniform prime draws in `(U,2U]`. In each color take

    j=⌈10(N+10000)t/log t⌉ blocks of d=⌈t^10⌉ draws.

Write R for the product of **all** draws. With probability `1−o(1)` they are distinct, coprime to `A r_*(r_*+1)`, the tags, and the basis. This follows by PNT and the union bound (`2jd≤t^12`, forbidden primes `O(t)`). They are smaller than any Q-prime. Also `log R=O_N(t^11)=o(t^12)`.

For every draw position assign `⌈t^63⌉` blocks of `h=⌈t^12⌉` fresh paired primes each. This uses `O(t^87)` prime slots altogether, affordable at `I_b≥t^100`. Choose **once** in each block a largest fibre W modulo A of its even subset products. This fixes the residues in §3, with no need to know R. We claim that with probability `1−o(1)` the variable products from these W cover every unit mod R, hence also after either fixed multiplication in §3.

Fix a draw position, write r for its prime and freeze all other draws. In each block assigned to it choose a largest subfibre V of W modulo `R/r`. Thus its size satisfies

    M=|V|≥2^{h−1}/(A(R/r))>U^3,

and V has been chosen **without r**. For uniform r its image has size `≥U/t^60` except with probability `O(t^−45)`: any nonzero difference has log absolute value `O(t^13)`, hence `O(t^13)` possible prime divisors. The expected collision count is `≤ M+O(M² t^13 log U/U)`, whereas a smaller image costs `> M² t^60/U` by Cauchy. Moreover except with probability `o(t^−45)` no nonprincipal character of order `≤t^62` is constant on V. Sum the nonnegative weight

    |M⁻¹ ∑_{a∈V} θ(a)|²

over those characters and average over r. The diagonal costs `O(t^124/M)`. For distinct a,b the ratio `a/b` has exponents `0,±1` on h large primes with at least one nonzero entry. Apply BACKBANK §10 (13) for this ratio with order cutoff `t^62` (its proof sums the bounds per order up to `t^100`); this gives `≤t^−4000` in absolute value for the off-diagonal average. The scale matches literally: all paired primes exceed every tested order, `log(ab)=O(t^13)`, dyad U, no progression twist. No summation over characters of `R/r` is needed.

By Markov and union over the `≤t^12` positions, at each r at least half the assigned blocks pass both tests, with probability `1−o(1)`. Take their product set modulo r. If its stabilizer has index `>t^62`, Kneser's bound with this stabilizer exceeds the group size, since each good block contributes at least `U/t^60−2U/t^62`. At any index `2≤i≤t^62`, a nonprincipal character killing the stabilizer is nonconstant on each good block, so Kneser gives at least one new coset per block, again too many. Thus the product covers all units at r. Other blocks may take an arbitrary member of their subfibre. Their residues away from the assigned coordinate are fixed, so the corrections at all coordinates can be chosen independently after accounting for those fixed factors. This proves the claim. It is an actual one-use product for each request; reusing letters at **different levels** is allowed.

## 5. Interleaving the two colors without loss of the residue

Using just one color, select one prime from each of its j draw-blocks and let y be their product. Always

    L^3000 < U^j ≤ y ≤ (2U)^j < L^C.

At `k_*=A r_*≤L^2020`, prescribe a unit class α by the opening condition and `y²≡−ρ mod A` (or `y≡1 mod A` for terminal-only use). We need many **strictly ordered, consecutively coprime** y in the class. Plain multiplicity in a progression would not show this. We prove that, with probability `1−o(1)` over the two pools, both colors occur in each of `≥L^N` separated log intervals. This is compatible with §4; the class is chosen before these draws.

Put `B₁=N+10`, `δ=L^−B₁`. Conditional on one color's draws, give the `d^j` choices equal mass. Restrict to `y≡α mod k_*`, multiply the measure by `φ(k_*)`, push forward to `log(y/U^j)` and convolve with `δ^−1 f(·/δ)`, f a fixed nonnegative smooth function supported in `[−1,1]` of integral one. Denote the resulting density by P₁. Let P₀ be the analogous convolution of the **j-fold sum of independent continuous logs** `log(s/U)` where s has probability density proportional to `1/log s` on `(U,2U]`. Then uniformly for the two colors, with probability `1−o(1)`,

    sup_x |P₁(x)−P₀(x)| ≤ 1/(100j).                                 (5)

Here are the frequency estimates. Use Fourier transform with phase `exp(iτ x)`. For any character χ mod `k_*`, let `μχ(τ)` be the expectation of `χ(r)(r/U)^{iτ}` at one uniform prime draw, and `ν(τ)` the analogous continuous transform without χ. For `|τ|≤L^{3B₁}`,

    μχ(τ)=1[χ principal] ν(τ)+O_N(t^−1000),      |ν(τ)|≪1/(1+|τ|).

The second bound is integration by parts. For the first estimate use CORREL §2.2's GRH argument at conductor `≤k_*`, `log(k_* U(2+|τ|))=O_N(t)`; only this log enters. For the principal term use the analytic logarithm of `(s−1)ζ(s)/(s+1)` instead of the log of a nonprincipal L-function, adding back `1/(s−1)−1/(s+1)` in `−ζ′/ζ`. For precision, Perron on `[U,2U]` with half-integral endpoints (also subintervals), line `1+1/log U`, height `U²(1+|τ|)`, costs `O(log² U)` on `Λ(n)χ(n)n^{iτ}` by absolute values. Moving to `3/4` gives the principal residue `∫s^{iτ} ds` over the interval in question, up to `O(1)` endpoint changes, and error `O_N(U^{3/4} t²)` by the log-derivative bound there and the Perron denominator. Indeed on the horizontals the shifted imaginary part stays away from the pole, and the polynomial growth on the log disk of CORREL costs `O_N(t)` after taking logs. Removing prime powers, the `O(t)` omitted prime bases and the logarithmic weight by partial summation, and normalizing by the prime count, suffices. No partial summation is done against the oscillatory twist itself.

Before smoothing, character inversion gives a sum over χ with unit coefficients `overline(χ(α))` of products of j empirical means, one per block. The expected modulus of one such mean is at most `|μχ|+d^−1/2` by the variance bound; the blocks are independent. For a nonprincipal χ or `|τ|≥t²`, the expected product modulus is at most `(C₁/t²)^j` for an absolute constant `C₁` at large p. The same bound applies to the continuous product at those high frequencies. Thus even summing over `≤L^2020` characters and integrating to `L^{3B₁}` costs `o(t^−5)` there, by the choice of j. For the remaining principal frequencies, telescoping products of factors of modulus at most one costs in expectation `O(j t^−5)` at each frequency, hence `O(j t^−3)=o(1/j)` after integration. Beyond `L^{3B₁}` bound the unsmoothed transforms trivially by `1+L^2020` and integrate `O_k((δ|τ|)^−k)` for fixed sufficiently large k. Fourier inversion and Markov prove (5).

P₀ has mass one, is bounded by an absolute constant (already true for the first continuous log), and has support in `[−δ,j log 2+δ]`. The set where `P₀≥1/(10j)` has measure bounded below. Greedy packing gives `≫1/δ` points of this set separated by `4δ`; each δ-neighborhood contains a log from **both** colors by (5) and the support of f. In decreasing order choose alternately from the two colors, obtaining at least `L^N` distinct y in the required class with adjacent gcd one, since the pools are disjoint. This archimedean step addresses ordering, not any distribution of p or of a solution count. ∎

## 6. Assembly, quantitative alternatives and the gap

On (S), use the first y at the opening. For each adjacent pair `Y>y`, §4 applied to the middle family gives `m≡−y² mod Y`: this is a unit target by §5 and `Y|R`; extend it arbitrarily to a unit modulo R. The frozen residue ensures `m≡−y² mod A`. Thus (1) realizes a strict link. Finally use **one** terminal m with `m≡−1 mod R`; (2)–(3) apply to the last y. In particular this same terminal receiver can accept any of the smooth y, and gives a strict decrease since `c≤b<2X`. Without (S), take just an opening y and this terminal receiver, making one strict move. All choices of blocks, powers and corrections are at the given p. This proves §1.

* At every sufficiently large hard p either FUSE §2's diffuse consequence occurs or μ-mass `1−o(1)` has `I_b≥n` (recall `n≫t^100` asymptotically). In the latter case the above one-move terminal result holds on `1−o(1)` of the law. This statement importing the diffuse alternative needs its Hughes inputs. Neither that dichotomy nor the two-tier theorem forces the existence of an intermediate-tier b. If the diffuse outcome fails **and** no long chain as above exists, then outside `o(1)` μ-mass one must have `I_b>K` **and failure of (S)**, even allowing every prime factor of F through `X²` in (S).
* The switch uses the complete square part affordable by H at b. In particular it pays exactly when `b²|4gH`, equivalently `m≡−1 mod 4v`. A weaker congruence `m≡−1 mod b` can already pay at **another** level (`k=F/m`, root `b/(4g)`, coefficient g; see FUSE §1). There is no proof of either at a general b. The value in (3) divides Z, not necessarily every divisor of Z. On the good b of FUSE §3, `z₀≤exp(.0001J)` and `z=b/R₀=X^{1−o(1)}` actually imply `Z=X^{1−o(1)}`. Thus the guaranteed divisor bound alone is **not** close to one.
* Why not take a tiny y in (1)? Even if we release the earlier credit, fixing one of our fibres freezes `−m mod A` to a single value; in `[1,b/(2√g))` it has at most one positive square root since these squares are below A. Sign span gives no location bound. A tiny root `y=1` here would again require the full class `−1 mod A`. Also, for `m|F` with `m` larger than `v h′+v′`, a proposed new positive shift `m|p h′+v′` necessarily has `v′=v h′` by subtraction. For (1) with a different coprime small shift one therefore cannot simply delete the vetoed factor while retaining that long divisor. In fact (S) is necessary for even one (1) using only primes through `X²`: take the sign vector of `m≡−y² mod A`. This necessity does not extend to an arbitrary different construction of a chain. No proof using a newly factored shift is given.

**Screens.** F1: the opening prime `3 mod 4` split for `−p` cannot exist at an odd unit square. F2: the literal 4 in `v`, `A` and `4H−1`, and the square budget in (3), give no additional evenness assertion or prediction at 8/131 or 8/241. F3: primality in GRH projections, units and locks; no use at 4545 or 105. F4: neither ★, López nor `II₁` is forced at 409, 2521 or 3361. Near-squares are included in the stated asymptotic range. Long reuse beats the multiplicative growth of a nested prefix on these hypotheses, not B2: interleaving arbitrary smooth receivers and paying their full class does not permit specifying the tied residue at the *large* factors of Z.
