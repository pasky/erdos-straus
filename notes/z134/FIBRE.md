# FIBRE — a square target on the actual sparse arrivals

## §0

Result: On PINCH's rough union at `log Y=(log log p)²`, with **one sign-capable donor** and a separate (possibly the same) terminal bank, the diffuse arrivals take **two further strict whole moves**. The first uses a one-use `−y²` hit modulo the actual incoming debt, simultaneously at the donor modulus. The second uses a one-use `−1` hit modulo y. The sign assumption is **not** needed on the terminal bank.

Label: CONDITIONAL. §§1–3 given the donor use Dirichlet GRH (external Lean verification reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; deduction not formalized), the ordinary GRH prime-character estimate, reciprocity, CRT and [z133 PINCH](../z133/PINCH.md) §§1–2,4–5.1 (including its sieve and [z129 CHARGE](../z129/CHARGE.md) §3 inputs). §4 additionally uses [z133 BACKBANK](../z133/BACKBANK.md) §10 as adapted below, including Kummer theory, Dedekind ERH and the uniform Hecke explicit-formula input of [z132 KIT](../z132/KIT.md) §7.2, plus Kneser. §5 uses [z133 GRAFT](../z133/GRAFT.md) §2 and CHARGE §3; its optional terminal switch assumes GRAFT (4). See source notes for verification reports; unrefereed. No Hughes input given these banks. No claim to priority or effective onset.

Scope: Prescribed sufficiently large hard p, unrestricted minimum at each selected direct level; not minimum over levels. Not a fixed `−1` transfer at B, no occurrence claim for the banks or the sign. GRAFT already gets arbitrarily long polylog-debt paths given its good b and sign; the point here is attaching **these actual earlier minima**, not length. No general payment or ES conclusion.

Review: none.

Triage: NULL (conditional sparse join).

STATUS delta: none.

## 1. Exit and quantifiers

Let p be prime in `{1,121,169,289,361,529} mod 840`,

    L=log p,   t=log L,    X=L^1000,    λ=t²,    Y=exp λ.

Use PINCH §§1,5.1 at this λ with `D=1`, odd B, no extra avoidance, `J′=2⌊.00005λ/log λ⌋`, `Z=exp(.00001J′)`. Its g and P are here `g′,P′`. Thus

    Ω={Y<B≤2Y odd : P′|B²+4pg′, every prime of B exceeds Z},
    |Ω| ≍ Y 2^J′/(P′ log Z),   P′=Y^{.002+o(1)}.

In particular all prime factors of B exceed **every** fixed power of L eventually. In the diffuse case `I(B)≤114` on `Ω∖V` of PINCH §3.1, the actual ordinary first arrows `D₁→B` of PINCH §2 reach `≫|Ω|/log λ` distinct B, even after deleting `o(|Ω|/log λ)` of Ω. These are first arrows between unrestricted minima. The opposite case already gives PINCH §3.1's three moves, not a path through these B. We assert the next two moves for **all** B in Ω off such a deletion, irrespective of how many earlier observations they have.

Fix **before B**:

* A donor `v` even, `1≤v≤X³`, `F=p+v`, `A=4v`. At least `100λ` distinct primes `≤X³` divide F, and some squarefree product of primes `≤X³` dividing F has its negative a unit square modulo A. For example `v=b²/(4g)` in GRAFT §1 has these properties given (S) and `I_b≥t^100`. The sign requirement is literal; no terminal bank is inferred from it.
* A terminal bank as in BACKBANK §9: `X<b<2X`, `g=1` or 2, `4g|b`, `P=X^o(1)` odd positive, `n≥exp((log t)^1.15)` distinct primes in `(X^.9,64X)` with `Pq|b²+4pg`, `Pq≡−1 mod 4g`. One may take a subbank with `log n=o(t)`. This is independent data; it may reuse donor letters at this **different** level.

We seek a squarefree divisor m of F and a smooth squarefree y with

    Y^.79 < y < Y^.81,    m > Y³,    log m = O(t³),
    m ≡ −y² mod A B,      (y,AB)=1,                                         (1)

and a terminal odd subset S from the bank with

    M=P∏_{q∈S} q ≡ −1 mod y.                                                 (2)

At `0<k<p`, `k≡3 mod 4`, `x=(p+k)/4`, minimize over `T=1,p`, `G|x`, positive u with `k|T+4Gu²`, taking gcd `d=(u,x/G)`, credit `Gd` and debt `u/d`. From (1) take

    Δ=F/m,    G=(m+y²)/A,    k=v+Δy²,    x=G Δ v,    u=Δy,    T=p.

Then G credits B in full, the unrestricted minimum is y, and (2) appends a further minimum b with credit `(M+1)/4` divisible by y. Thus the desired chain is `D₁→B→y→b`. With the extra terminal congruence input of §5 one can instead end at `c|z₁` of GRAFT (3), which pays if c is one. The algebra and limitations are in §5.

**Screens.** F1: the PINCH ordinary launch needs a `3 mod 4` split prime for `−p`, unavailable at an odd unit square. F2: literal `4v` and `4H−1`, no extra even-factor target or conclusion for 8/131 or 8/241. F3: prime p in gcds, sign tests and launch; nothing inferred at 105 or 4545. F4: neither ★, López nor a single-field witness asserted at 409, 2521 or 3361. All auxiliary averages keep p fixed, also near squares. The last debt remains a tied-divisor question.

## 2. Cost of the full spectrum on Ω

First reserve a basis of the donor sign vectors on `(ℤ/8)^×` and the Legendre symbols at the odd primes of v. This takes `O(t)` primes. Indeed all are units, and the negative-square condition is exactly membership of the vector of −1 in their binary span by lifting. Take `⌈10λ⌉` other donor primes as fixed padding (their product exceeds `Y³`), and two disjoint further blocks of `h=⌈10λ⌉` primes each. In each block take a largest fibre W modulo A of **all subset products**. Then `N=|W|≥2^h/A>Y^5`, by unique factorization. The residue modulo A of the padding times the two block products is fixed. Append one fixed subset of the basis making the negative a square mod A. Write r for a fixed unit square root. Thus a draw m using the two independent uniform W's meets the size conditions of (1) and has `−m≡r² mod A`. This distribution does not use B.

Discard nonsquarefree B. Writing `R=2^J′`, a prime `z>Z` with `z²≤Y/P′` costs `O(RY/(P′z²))` integers by CRT, and larger squares cost `O(√(Y P′))` in total even ignoring the classes. This fits the deletion allowance.

Write `w_W(χ)=N⁻¹∑_{a∈W}χ(a)` for characters on the units mod B. We claim off `o(|Ω|/log λ)` further integers, for each block,

    ∑_χ |w_W(χ)|² ≤Y^.0025,              ∑_{χ²=1, χ≠1}|w_W(χ)|²=o(1).          (3)

**All orders.** By orthogonality the first sum is `φ(B)` times the collision probability of two draws modulo B. Any nonzero difference has log absolute value `O(t³)`. It has only `exp(O((log t)²))=Y^o(1)` possible such divisors B: at most `O(t³)` prime factors to choose from and `ω(B)≤log(2Y)/log Z=O(log t)`. Thus summing over Ω costs at most `O(Y²/N)+Y^{1+o(1)}`. Markov gives the first assertion. This does **not** pretend to save the class factor in a collision upper bound; it keeps its entire possible cost and will pay it on the target side.

**Order two.** For each nontrivial quadratic χ its conductor f is a nonempty squarefree divisor of B and `χ(a)=(a/f)` on W. For `f≤Y/P′`, count multiples of f in Ω by `O(RY/(P′f))`, requiring `(P′,f)=1` before this count. For larger f use `2Y/f`. We justify the following bound on the resulting harmonic weights for either range, with D the lower bound on f (`Z` or `Y/P′`):

    ∑_f |N⁻¹∑_{a∈W}(a/f)|² / f  ≤ D^{−.4}+Y^{1+o(1)}/N.                       (4)

Take ordered prime dyads starting at Z with product H of lower endpoints and `j=O(log t)` positions; only `D/2^j≤H≤2Y` is relevant. Enlarge `1/f` to `1/H` and drop distinctness, class and size restrictions before expanding the nonnegative square. Repeated primes use separate evaluations. The diagonal costs `≤2^j/N` per box. Off diagonal, `aa′` is a nonsquare with log `O(t³)` by the distinct subsets, so on each dyad `(U,2U]` the Legendre sum over primes is `O(√U t^C)` by reciprocity and Dirichlet GRH. There are no primes of the blocks in these dyads. The product after division by H costs `H^{−1/2} t^{Cj}`. Even the number of ordered boxes is only `exp(O((log t)²))=Z^o(1)`, proving (4) (with slack also in the diagonal). Multiplying by the respective prefactors and applying Markov proves (3).

By Cauchy, with expectation over the two independent blocks, we have on the survivors

    ∑_χ |E χ(m)| ≤Y^.0025,             ∑_{χ²=1, χ≠1}|E χ(m)|=o(1).             (5)

In particular the test at order two here need not hold on the donor **itself**; it is on the different, incoming modulus B. We used the donor sign assumption separately to obtain r.

## 3. Paying for the sparse classes with a variable square

Here and in §4 fix any surviving B. Put `U=t^10000`, `j=⌊.8 λ/log U⌋`, `d=⌈t^100⌉`. Draw j blocks of d independent uniform primes from `(U,2U]`. With probability `1−o(1)` all these primes are distinct and avoid `ABP` since `jd≤t^102`, `log(ABP)=O(t²)` and the prime count is `≫U/log U`. The product R₁ of **all** the primes then has log `≤t^103`. Consider uniform y formed by selecting one draw per block. All choices have the size in (1). We need (1) for one such y, not a hit on any predetermined class mod B.

For χ modulo B and ψ modulo A, the character `χ²ψ` is nonprincipal unless `χ²=1,ψ=1`, by coprimality. Extend characters by zero. In the nonprincipal case the mean on one prime draw has modulus `≪U^−.5 log U log²(ABU)=o(t^−100)` by Dirichlet GRH. Therefore the expected modulus of the empirical mean in a block is at most `2t^−50` by the variance bound. Independence gives

    E_pools |E_y χ²(y)ψ(y)| ≤ (2t^−50)^j ≤ Y^−.0039.

Sum the expected absolute errors with weights `|E χ(m)|` over all χ,ψ outside the principal case. By (5) and `A=Y^o(1)` the cost is `≤Y^{−.0014+o(1)}`. Thus with probability `1−o(1)` over the pools, on the unit and distinctness event, orthogonality gives

    φ(A)φ(B) Pr_{m,y}[y≡r mod A, m≡−y² mod B] = 1+o(1).

Indeed the nonconstant terms with `χ²=1,ψ=1` cost `o(1)` by (5); all conjugations and unit phases in the expansion do not affect the bounds. This gives an actual hit. A high-order character can still be large on m: the small product here is obtained by averaging over y **before** choosing the pair. Replacing the variable square by the fixed target −1 would lose the entire saving.

## 4. A single terminal subset for the entire pool

The pool in §3 is larger than in GRAFT §4. Here are the details of the adjustment, with the frozen residue retained to permit the terminal switch. Write `A₁=b²/g`; the q of the terminal bank are units there. Use only a subbank with `log n=o(t)` and set aside one q as fixed padding. For every position in the pool assign `⌈t^251⌉` blocks of `h₁=⌈t^110⌉` distinct unused q's each. These blocks use at most `t^464` primes in total, available for large t. Before drawing the pool, take one largest fibre of even subset products mod `A₁` in each block. Hence all products of one choice in each fibre times the padding are **odd-cardinality** q-products with a fixed residue mod `A₁`.

For one position s (also denoting its prime) and each block assigned to it, freeze the other draws and take a largest subfibre W₁ modulo `R₁/s` inside that block's fibre, without using s. This gives `M₁=|W₁|≥2^{h₁−1}/(A₁ R₁/s)>U³`. Except on conditional probability `O(t^−130)`, the image C of W₁ modulo s has size `≥U/t^245`: each nonzero difference has log absolute value `O(t^111)` and so the expected collision probability is `≤1/M₁+O(t^111 log U/U)`, whereas a smaller image costs `>t^245/U` by Cauchy.

Also except on probability `o(t^−130)` no nonprincipal character of order `≤t^250` mod s is constant on W₁. Average

    |M₁⁻¹∑_{a∈W₁} θ(a)|²

summed over these characters, with s uniform prime in `(U,2U]`. The diagonal costs `O(t^500/M₁)`. For distinct a,a′ their ratio is a product of q's to exponents `0,±1` with at least one nonzero entry. For each exact order `2≤e≤t^250` apply BACKBANK §10 (13)'s unsifted proof with this ratio. To check the changes: q exceeds all e and U by size, the nonzero valuation is ±1 at a prime unramified in `ℚ(ζ_e)`, and reduction of the exponents mod e gives a radicand with log `O(e t^111)`. Thus the Kummer symbol has exact order e, the relative binomial discriminant has absolute norm of log `O(e³ t^111)`, and the same uniform square-log Hecke input gives cost `O(√U e⁶ t^225)` before division by the prime count, including partial summation, higher degrees and powers. No ramified prime meets the dyad. This is the sum over s **and all exact-order characters**, since over split rational primes the degree-one ideals give these characters. Summing through `t^250` and normalizing costs `O(t^−3000)`, sufficient by positivity. No independence of s from a subfibre chosen using s is assumed.

By Markov, with probability `1−o(1)` over the pool, at every position at least half the assigned blocks pass both tests (union over `≤t^102` positions). At one position the product of those images C covers every unit mod s. Indeed if the stabilizer H has index `>t^250`, Kneser's lower bound `|H|+∑(|CH|−|H|)` exceeds the group size by the image lower bound and block count. If the index is between 2 and `t^250`, any nonprincipal character killing H has order in the tested range and is nonconstant on each good block; the same bound then counts more cosets than the index. This proves coverage. All subfibres have fixed values at every position except their assigned one, so arbitrary targets mod R₁ are attained simultaneously, using one even subset per block and including the padding. This works also after fixed multiplication by P. Demand `M≡−1 mod R₁`, giving (2) for **every** y in the pool. The event just proved and the §3 event intersect by the union bound. Distinctness and avoidance allow optional additional exclusions of primes dividing any one integer of log `O(t²)`.

## 5. Minima and terminal choices

In (1), `x=GΔv` gives `4x−p=v+Δy²` and `m k=p y²+4Gv²`. By `m>Y³`, `v≤X³`, `y<Y^.81`, and `log m=O(t³)`, we have `p^{1−o(1)}≤k<p`. The lift follows by multiplying `v+Δy²` by `4GΔ` and reducing mod k; gcd Δ follows from `(y,v)=1`. For the lock use GRAFT §2 (1): the needed inputs are `Δy²` odd, `k=p^{1−o(1)}`, `x/k,Gv²,y=p^o(1)` as upper bounds, and `ord_s(Gv²)≤1` at each prime s of y (from `4vG=m+y²`, m squarefree, `(y,4v)=1`). For clarity, for a competitor `x=E c V`, root `c u′`, debt `u′≤y`, the two congruences give `k|y²V−4Gv² c(u′)²` or `k|V+c(u′)²`. Equality to zero in the first would imply `Δy²=4vE c²(u′)²`, impossible. Hence V or c is `≥p^{1−o(1)}`. With V large the original test excludes I by size and forces `E c² (u′)² y²=Gv²` in II, impossible by valuations. With c large, multiplying the congruences by `EVy²` and using `xy²≡−Gv² mod k` excludes I by the small positive dividend `EV²y⁴+4(Gv²)²(u′)²`; II forces `EV² y²=Gv²(u′)²`, hence `y|u′`. Thus y minimizes over both types. It is not claimed that all minimizing lifts credit B.

In (2) put `H=(M+1)/4`. The q have a common unit class mod `4g` of square one, hence `g|H`; also `y|H` and `M|b²+4pg`. Use [z133 DIRECT](../z133/DIRECT.md) §1's Type II lift

    k₁=(p+4H²b²/g)/M,      G₁=g,       u₁=(H/g)b.

Here `4H≡1 mod M` gives integrality, and `x₁=H I` with `M I=p+(H/g)b²`, `(I,b)=1`. Thus credit H, debt b. Since `H≥y`, `log M≤O(n log X)=o(L)`, this is direct with `k₁=p^{1−o(1)}`, `x₁/k₁,G₁u₁²,b=p^o(1)` as upper bounds. The squarefree coefficient and `b>1` give the CHARGE §3 lock. All levels are `3 mod 4` and successive strict decreases distinguish them.

**Optional GRAFT endpoint.** Instead take a terminal b satisfying GRAFT §1's bank size `I_b≥t^100` **strengthened here to `I_b≥t^465`**, with its arithmetic data and (4) of §3. In particular write `b=4g B₀ z₁`, `A₀=16g B₀²|A₁`, `F₁=p+b²/(4g)`, and use just its paired q's and disjoint common tags dividing F₁. For every odd subset product Q an even tag subset T has `QT≡−1 mod A₀`. Only this property is used; GRAFT supplies it off its stated absolute incidence exception, not necessarily on a rare tier. In §4 enlarge the fixed padding to an odd count in `[t³,2t³]`; the size budget still works. Apply (4) to the fixed residue of the odd q-product by taking any one representative, and fix that T. Multiply by T **instead** of P in §4; it is a unit at R₁ by avoidance. Now M is a divisor of F₁ with `M≡−1 mod A₀` and `M≡−1 mod R₁` simultaneously. It has `t³<log M<t^100` for large t. GRAFT §2 (2)–(3) applies verbatim at this M and preceding odd y (it only needs `y|H`): take e the largest divisor of b with `e²|4gH`, obtaining

    k₁=b²/(4g)+F₁/M,      d=e²/(4g),     G₁=H/d,    u₁=d (b/e).

The credit H covers y and the debt `c=b/e` divides z₁ since `4g B₀|e`. Indeed `x₁=H F₁/M` and `d c²=b²/(4g)`, so the gcd is d. In checking the lock, writing `G₁=G₀ s₀²` with G₀ squarefree gives `(s₀,c)=1` by maximality of e; the squarefree lift `G₀,s₀u₁` therefore has the same debt and passes CHARGE §3 if `c>1`. If `c=1` the lift pays. This last case still needs `M≡−1 mod A₁`; already the weaker class modulo b would pay at another level as in [z133 FUSE](../z133/FUSE.md) §1. Neither is supplied. The donors and terminal labels always use factors of their own shifts only.
