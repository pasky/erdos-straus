# SMALL — separate the new prime on one old product fibre

## §0

Result: At a prime `p≡1 (8)`, let q be the least prime `3 mod 4` nonresidue; alternatively, relative to Dirichlet GRH, take q to be the least nonresidue ℓ. For `U=⌈log q⌉` large, one offset `k=qS`, `log k ≪ U^51`, admits a linked square-denominator packet of `log(1+cap) ≪ log U · log₂ U`. At that same offset a **funded** signed divisor ratio pays −1 modulo q and the nonsquare sign at every prime of S. It need not pay −1 modulo S.

Label: PROVED rel. Dirichlet, reciprocity, PNT, Gallagher (G) including Landau–Page with the provenance and qualifications in [H4_NOT_POLYLOG §5 Lemma 7b](../../H4_NOT_POLYLOG.md), Linnik, Bombieri–Vinogradov, the linear sieve, Mertens, and the classical zero-free-region PNT for nonreal Dirichlet characters. The alternative with `q=ℓ≡1 (4)` also uses **Lean-checked Dirichlet GRH** as reported in [z84 LIT_SCOUT §2](../z84/LIT_SCOUT.md) (Alpöge–Claude, Sutherland checks Nov 27, unrefereed; no local replay, these deductions not formalized). The translation to p-scales in that alternative uses LLS Cor. 1.1. No effective onset, no priority claim.

Scope: A prescribed p, not an average over inputs. No ES proof or disproof, no bounded cap. The offset is not proved polynomial in q and in the unconditional version need not be below p. Root support unrestricted. The capped and funded words need not be equal before powering.

Extension (§§8–9): The **cap rate** holds without GRH at `U=⌈log ℓ⌉` for any large least nonresidue ℓ, with `log k ≪ U^51`, by changing the prime pivot; and at `U=⌈log rad(n)⌉` for every integer `n>1` as its radical grows. At `U=⌈log₂ rad(n)⌉` the all-integer assertion is relative to Lean-checked Dirichlet GRH. Label: PROVED rel. the §0 inputs as applicable and z81 P (Linnik) for a bounded-carrier fallback. These are **not** single-prime-root bounds. For composite n we scale a packet from a prime divisor, not a strict-type or offset assertion on n.

Review: none

Triage: RECORD (proposed, internal comparison only)

STATUS delta: §1B add `log(1+e*) ≪ log U · log₂ U` at `U=log rad(n)` for all integers n as the radical grows, also `U=log ℓ` for prime `p≡1 (8)` as its least nonresidue ℓ grows (same prime packet `log(4x−p) ≪ U^51`). At `U=log₂ rad(n)` for all integers rel. Lean-checked Dirichlet GRH (unrefereed). Retain z85 A for prime-power roots, z120 P and the other simultaneous bounds. Inputs and distinctions §§1–9.

|Screen|Application|
|---|---|
|F1 odd squares|The negative q is essential. For a square unit at a level `k≡3 (4)`, reciprocity forces every factor of `(p+k)/4` Jacobi-positive at k (also 2 if present); the funded target signs here have product −1.|
|F2 numerator eight|`4x=p+k` gives `x≡p/4` and identical local signs. We require `k≡3 (8)`, so `(p+k)/8` is **not** integral. No 8/131, 8/241 or C-even claim.|
|F3 composite zeros|The input and least character are at a prime. No assertion about full Type II at 4545.|
|F4 restricted|Neither projection nor capped packet asserts an integral triple, much less ★ or the López lines at 409, 2521 or 3361.|

## 1. Target and comparison

Take p and q as in §0; `q<p` by [CRTWIND Lemma 4](../z115/CRTWIND.md) for the first choice. Below q we need only that **every prime `3 mod 4` is positive at p**. All logarithms are natural, `log₂` is iterated log. Put `U=⌈log q⌉` and `Z=log U · log₂ U`. Assume q sufficiently large throughout the construction.

We will arrange odd `x=(p+k)/4`, `k=qS≡3 (8)`, with S squarefree supported on primes `3 mod 4` below q. In the actual signed divisor box on x we obtain **every** residue at q of sign `(−1/q)` simultaneously with nonsquare residues at every prime of S. In particular there is a positive rational W, numerator times denominator dividing x in lowest terms, such that

    W = −1 mod q,       (W/t) = −1 for every prime t|S.             (1)

We also obtain a positive integer `w≡−1 mod k` supported on x with controlled extra copies giving the claimed linked cap. A signed ratio paying −1 **modulo k** would suffice for ES by `(ky−px)(kz−px)=(px)²`; (1) is weaker.

This adapts [z85 CAP §§3–6](../z85/CAP.md), especially the idea of correcting the q coordinate before taking a common odd power. There the supply needs more than `X^(1/2)` synchronized primes at scale X, to handle all primitive characters of all possible products of the correction primes by a large sieve. Here an arbitrarily sparse supply of enough distinct primes suffices. **Before adjoining each correction prime v**, choose many distinct products in a single fibre modulo *all* old primes. Concentration of a character on the donors then forces concentration of its newest component alone on that fibre. Counting differences over v suffices for large orders. We sieve v−1 so that the only small order to treat separately is two. The Legendre cut on the donors is made **before choosing v**, not after counting collisions.

## 2. Sparse synchronized donors

There are `N=U^55` distinct primes `t≡3 (4)` below `X=exp(O(Z))` and one odd H with `log H ≪ Z`, such that `(t−1)/2 | H` for all of them.

Indeed take `z=10000 Z`, `a=⌈200 log U⌉`, `D₀=z^a`, `X₀=D₀^B` for a sufficiently large absolute constant B. Form d as products of a distinct primes in `(z/2,z]`, omitting at most one specified prime. PNT gives more than `1000 log U` choices of prime even with that omission, so at least `U^200` products by the elementary binomial lower bound. On a dyad `(D,2D]` there are `≫ U^200/log D₀` such d. Use the lower bound of [BANK §3](../z127/BANK.md) at `X₀` with common conductor limit `4D₀`: in the unit class `t≡1 (d), t≡3 (4)` there are `≫ X₀/(φ(d) log X₀)` primes in `(X₀,2X₀]`. Here the possible exceptional conductor was handled **before** choosing d by omitting one of its odd prime factors (a conductor dividing 4 alone cannot be exceptional for large U). To specify the rescaling, in (G) the ratio `log X₀/log(4D₀)∼B`; after extracting the exceptional term the total primitive error at each endpoint y is at most `O(y (exp(−cB)+(B+1)exp(−B)+o(1)))`, as there. Take B large, use character orthogonality at `4d` with distinct inducers and the ordinary negligible imprimitive and prime-power errors. This is the same input as BANK, not an assertion of uniform prime density for arbitrary moduli of comparable size to the primes.

Pigeonhole `b₀=(t−1)/(2d)`, an odd integer `≪X₀/D`. One value yields `≫ U^200/(log D₀ log X₀)` distinct primes (d is recovered). Take `H=b₀∏_{z/2<l≤z}l` over primes, and `X=2X₀`. Then `log D₀=O(Z)`, and PNT gives the asserted sizes. This is the divisor-pool construction of z85 §3 at a much sparser scale, without the dispersion estimate.

## 3. Fix a switch and make the cut

We can choose a product b of two different primes `3 mod 4` in `(X^5,2X^5]` so that

    (b/q)=−(−1/q),       (b/t)=−1 for at least N/4 donors t.

In particular `b≡1 (4)` and `(p/b)=1` by the choice of q and `2X^5<q`. To see this, write `B₁=X^5`. Almost all ordered prime pairs r,s in the indicated class have `|Σ_t (rs/t)|<N/2`. Indeed the second moment summed over *integers* r,s in the interval is `O(B₁² N+X⁴ N²)`: for two distinct t the product character has zero complete sum and modulus at most `X²`. The exceptional count is `o((B₁/log B₁)²)`, since `log B₁=O(Z)`. At `q≡3 (4)` take two primes from the more common q sign. At `q≡1 (4)` take one of either sign: both have positive proportion by the Dirichlet-GRH prime-character estimate `O(√B₁ log²(q B₁))` for the log-weighted nonprincipal twists modulo `4q`, since `B₁` exceeds every fixed power of U. This is where GRH enters the switch.

Keep only donors with `(b/t)=−1`, taking `U^42` disjoint blocks of `U^8` each, and call their union T. Write `m₀=8 b²`. In particular `log m₀=O(Z)`. Everything in T is now fixed.

## 4. The correction primes

Put `V=exp(U³)`, `n=⌈20U⌉`. Use primes v in `(V,2V]`, `v≡3 (4)`, with no odd prime `l≤U^11` dividing `v−1`; exclude p. Denote the pool by P. We have

    |P| ≫ V/(U³ log U).                                             (2)

Indeed apply the ordinary dimension-one lower linear sieve on primes `3 mod 4` excluding `1 mod l`, local densities `1/(l−1)`, at level `V^.2`; Mertens gives product `≍1/log U`, and Bombieri–Vinogradov at moduli `4d` for odd squarefree d supplies the summed errors. Removal of one prime is harmless.

For every nonprincipal character χ of the group of squares mod q,

    |E_{v∈P} χ(v²)| = o(1)                                          (3)

uniformly. Here is a justification to avoid conditioning a character estimate on an arbitrary thin set. Use Bonferroni through the even order nearest above `log U` for the exclusions. For each d encountered we have `d≤exp(O(log² U))`. For the twisted sums on `v≡3 (4), v≡1 (d)`, expand the class in characters modulo `4d`. Every resulting character modulo `4dq` has nontrivial q part `v↦χ(v²)`; at `q≡3 (4)` it has odd order >1 there, hence is nonreal. The classical PNT for nonreal Dirichlet characters with modulus `≤exp(c√log V)` (standard zero-free region with only a possible *real* exceptional character, and partial summation) bounds each such prime sum by `O(V exp(−c′√log V))` for absolute `c,c′>0`. Our moduli have log `O(U)=o(√log V)`. At `q≡1 (4)` use the GRH estimate instead. The total is negligible even after summing over these d. For the absolute truncation error use the elementary symmetric polynomial of the next degree j in the exclusion indicators, by the pointwise Bonferroni inequality. Untwisted BV at `4d` and Mertens give an upper bound

    O((V/log V) (O(log₂ U))^j/j! + V/log³ V) = o(|P|).

The coefficients here have absolute value at most one per d. This proves (3).

Draw `v₁,…,v_n` independently uniformly from P. With probability `1−o(1)` they are distinct and the subset products of their squares cover **all squares mod q**. Indeed for any nonprincipal χ as in (3), the expected absolute Fourier coefficient on the uniform subset product, by Cauchy and independence, is at most `(.51)^(n/2)` since `E|(1+χ(v²))/2|²≤.51`. The sum over `<q` characters is `o(1)`, so with high probability it is less than 1; Fourier inversion proves coverage. The repetition probability is negligible by (2).

## 5. The fresh-coordinate estimate

Write `D_i=∏_{a≤i}v_a`, `D=D_n`, `D₀′=1` for the empty product (in this section use `D_{i−1}=1` when `i=1`). We show that with probability `1−o(1)`, on the distinct event, **every** character ξ mod `m₀D` with nonprincipal D part has

    Σ_{t∈T} ‖ξ(t)‖² ≥ U^8/2,                                       (4)

where `‖e^{2πiθ}‖` means distance of θ to the nearest integer. In particular we are not asserting equidistribution of the individual donors.

### 5.1. High order, by collisions in one old fibre

Condition on any distinct first `i−1` choices. In each block take a largest single product class modulo `m₀D_{i−1}` among subsets of size `L=U^5`. Denote its family of integer products by F. They are distinct by unique factorization. The binomial lower bound gives

    |F| ≥ binom(U^8,L)/(m₀ D_{i−1}) > V²,

since `log(m₀D)=O(U⁴)`. They have log size `O(U^5 Z)`. For a prime v let `C_v` be the probability that two independent uniform elements of F agree modulo v. Each nonzero difference has `O(U² Z)` prime divisors above V, so

    Σ_{v∈P} C_v ≤ |P|/|F| + O(U² Z) ≪ U³.

Thus `C_v>U^9/V` has probability `O(U^(−3) log U)` by (2). Say the block is good for v otherwise. On a good block Cauchy gives at least `V/U^9` different images of F mod v. By Markov on the number of bad blocks and a union over i, with probability `1−o(1)` at every step **at least half the blocks** are good for the new prime. This uses the conditional estimate just obtained, not any independence between blocks.

Now suppose some component of ξ on D has order greater than two. Take the last such i. Squaring removes all later components. The order of `ξ_{v_i}²` exceeds `U^11`, by the roughness condition and `v_i≡3 (4)`. If on a good block all `‖ξ(t)‖≤U^(−17)`, then all `ξ²(F)` lie within `2L U^(−17)=2U^(−12)` of phase zero. The old component is constant on F. Thus the images of F modulo `v_i` are mapped by that high-order character into one arc of length `4U^(−12)`. The number of such unit residues is at most

    (v_i−1)(4U^(−12)+2/U^11) < V/U^9,

by equal sizes of character fibres, impossible. Each good block contributes more than `U^(−34)`, proving (4) in this case.

### 5.2. Purely quadratic new components

For each block use its first `100U` primes t. A character with all D components quadratic or trivial, and last nontrivial one at `v_i`, cannot have `‖ξ(t)‖≤U^(−17)` on this entire list unless it specifies **one** required sign `(t/v_i)` at each t after the old components are fixed (possibly there is no sign). For `v_i≡3 (4)` these signs each specify half the units modulo t by reciprocity. The product of the test primes is `exp(O(U Z))=o(V)`, so by counting integers in whole periods plus one, at most `O(V·2^(−100U))` candidates can meet a particular prescription. There are at most `φ(m₀) 2^{i−1}` old choices. Divide by (2) and sum over steps and blocks: this is `o(1)`. Hence each block contributes more than `U^(−34)` here too. This proves (4), including the possible twist by an arbitrary character modulo `m₀`.

## 6. One offset, two budgets

Fix a successful draw from §§4–5. Take a uniform subset of T and let A be its product. For any ξ as in (4),

    |E ξ(A)| = ∏_{t∈T} |(1+ξ(t))/2| ≤ exp(−2 Σ ‖ξ(t)‖²) ≤ exp(−U^8),

using `|cos πθ|≤exp(−2‖θ‖²)` in ordinary real phase notation. Choose a most frequent value a for A modulo `m₀` **of parity of the subset size prescribed by** `(-1)^size=−(b/q)`. Parity is determined by the product modulo 4, and each occurs with probability 1/2, so the mass of a is at least `1/(2φ(m₀))`. For every unit d modulo D, Fourier inversion keeping the pure `m₀` terms exactly yields

    Pr(A=a mod m₀, A=d mod D) ≥ 1/(2φ(m₀)φ(D)) − exp(−U^8)>0.      (5)

We translate this one fibre, rather than needing mixing at the switch b. Choose a prime t′, larger than X and less than q, with

    q a t′ ≡ 3 mod 8,          q a t′ ≡ −p+b mod b².

The prescribed classes are reduced, and t′ is `3 mod 4` by the parity choice and `(b/q)=−(−1/q)`. Force size `>X` by a compatible lift of the 2-adic class to a power of two in `(4X,8X]` using a representative above X. Linnik gives `log t′=O(Z)` and hence `t′<q`. Moreover `(t′/b)=(p/b)(q/b)(a/b)=−1`, using `b≡1 (4)` and the signs of T. Thus `(b/t′)=−1` as well. Choose the actual subset by (5) with `d=−p/(q t′) mod D`. Put

    S=A t′,      k=q S,        x=(p+k)/4,       h=H·(t′−1)/2.

Then `log k≪ U + U^50 Z ≪ U^51`; S and k are squarefree, x odd, `gcd(k,px)=1`, `D|x`, and every prime of b divides x **exactly once**. For the latter use `p+k≡b mod b²`. The odd h satisfies `log h≪ Z`, with `(t−1)/2 | h` for each prime t of S.

Take `G` to be the squarefree kernel of `x/b` (its odd-valuation primes). Then

    (G/q)=(−1/q),             (G/t)=−1 at every prime t|S.             (6)

Indeed x has the signs of p at primes of k since `4x≡p`. At q this sign is negative; at all t in S it is positive by the choice of q. Divide by the signs of b. Removing a square changes none of them.

**Funded statement.** In G replace the exponent at each `v_i` from 1 to −1 if present, leaving exponent 0 otherwise. From this rational starting value optionally add 2 to each such exponent independently. The possibilities `−1,1` at odd valuation and `0,2` at positive even valuation always lie inside `[-v_i(x),v_i(x)]`, writing `v_i(x)` here for the valuation. Thus the reduced numerator times denominator divides x. Signs (6) are unchanged; by §4 these optional squares give every residue of the desired sign at q. This proves (1), with **no** borrowed copies.

**Capped statement.** Instead start at G itself, optionally multiplying by the same squares, to get an integer `W₊≡−1 mod q`. Take `w=W₊^h`. By (6), Euler's criterion and the odd quotients `h/((t−1)/2)`, this is −1 at each t as well, hence `w≡−1 mod k`. Its positive exponents are at most `3h` and congruent modulo 2 to those of x wherever used (b was exact, hence is absent). Now

    y=px(1+w)/k,       z=y/w

satisfy `4/p=1/x+1/y+1/z`. At every prime of w, the valuation of y equals that of x because `gcd(k,p)=gcd(w,k)=gcd(w,p)=1`. Consequently `den(z)=r²` with `(r,2p)=1`, `rad r | y`, `cap=max_l ord_l(r)≤3h/2` (root 1 has cap zero). This is a genuine linked packet, not an assertion that the common power is funded.

## 7. Scales and remaining step

For bounded q in the first version take `k=q` and raise the squarefree kernel of the **odd part** of `(p+q)/4` to `(q−1)/2`. If the side is even then `q≡7 (8)` and 2 has positive sign, so this still works. For bounded least nonresidue in the GRH version use [z81 CAP_ZERO Corollary P](../z81/CAP_ZERO.md) with its bounded shift and cap depending only on ℓ. Thus the large-q estimate gives the p-scale consequences of §0, via `q<p` in the first version and `ℓ≪log² p` by LLS Cor. 1.1 in the second. In the latter the offset is `p^o(1)` and in particular x is below p eventually. In the former, the bound is on the packet, **not** an in-range additive window theorem.

The comparison is on cap alone. It replaces the unspecified large power C of `log U` in z85 B and [z120 SYNTHETIC P](../z120/SYNTHETIC.md) by the order `log U · log₂ U` at the indicated scales. This is even below the `C>2` log-cap comparison under Chowla in [z82 CAP_CONST](../z82/CAP_CONST.md), but **not** with the same support or offset guarantees. SYNTHETIC P keeps a prescribed prime nonresidue in at most three root primes at a polynomial shift, and z85 A keeps a single prime in the root. None of that follows from the present argument. Here `q=ℓ` without GRH only when `ℓ≡3 (4)`. The order `log U · log₂ U` for the common exponent's logarithm is natural for full-support synchronized subset methods: covering a group of size ≥q requires at least `log q/log 2` independent binary slots, whereas there are at most `τ(h)` different primes with `(t−1)/2|h`; apply the classical maximal divisor bound as in [z80 BEYOND_34 §12](../z80/BEYOND_34.md). This is **not** a lower bound for the actual cap or for sparse single-target methods.

For ordinary ES it remains to pay the odd components at the primes of S within the actual signed interval. The available G and correction primes need not do that: even the whole generating set can miss −1, as in [z81 CAP_ZERO §3](../z81/CAP_ZERO.md). Neither abundance of roots nor a small subgroup index has been substituted for divisor occurrence. [z116 REMDESC §22](../z116/REMDESC.md) controls much shorter forced lists; [z86 PAYMENT A](../z86/PAYMENT.md) is a warning against any deduction of cap zero (or bounded cap) at levels bounded solely this way in ℓ. The large-p separation ensures room for our offset in the GRH case, not an extraction of an integral solution from it.

## 8. Unconditional least-nonresidue scale: put ℓ in x instead

**Theorem.** For a prime `p≡1 (8)` let ℓ be its least nonresidue, of either odd class mod 4. For large `U=⌈log ℓ⌉`, unconditionally in the sense of §0, both conclusions of §1 hold at **a different prime pivot** `q>ℓ`, `q≡3 (4)`, `log q≪U`, with `log k≪U^51` and `log(1+cap) ≪ Z`. Here q is not promised to be a nonresidue, but ℓ divides x exactly once. The offset need not be below p without the small-ℓ hypothesis. The pivot trade is relevant because (3) at primes `3 mod 4` has no real-character problem.

We prove a uniform auxiliary form for §9. Take **any** integer U large and any squarefree M with all prime factors at least p, `M≤exp(U)` (allow `M=1`). Assume

    exp(C Z) < ℓ ≤ exp(U),       Z=log U · log₂ U,                   (7)

where C is sufficiently large, fixed after §2, independent of p and U. We can ensure `(x,M)=1`. For the theorem use `M=1`; then (7) holds eventually.

Use §2 with this U. Reserve at least half the donors on which `(ℓ/t)` is constant. Use the second moment in §3 on these donors (with their reduced population in that estimate) to choose `b=r s` of the same size, with `(b/t)=−1` on at least a quarter of them. There is **no** q sign to prescribe. By (7) all these primes and `r,s` lie below ℓ, hence have positive character at p. Take the same number and size of blocks as before out of the retained donors T, and put

    m₀=8 (bℓ)² M,      log m₀ ≤ 4U

for sufficiently large U. As in §6 choose one value a modulo `m₀` of probability `≥1/(2φ(m₀))` for the product A of a uniform subset of T, now always taking **even** subset size. In particular `a≡1 (4)`. This is the marginal distribution, **before** choosing the correction primes.

By CRT and Linnik choose a prime `q>ℓ`, `q≠p`, `log q≪U`, with

    q a ≡ 3 mod 8,          q a ≡ −p+bℓ mod (bℓ)²,
    q a ≠ −p mod l for every prime l|M.                              (8)

These are compatible reduced classes: `(M,2bℓ)=1`, every l in M is odd, and the product digit at `bℓ` is a unit. At 2 take a lift to a power of two in `(8ℓ,16ℓ]`, using two different representatives greater than ℓ so at most one resulting prime can be p. This gives `q≡3 (4)` as required.

Now apply §§4–5 with this q and U. All the bounds persist: in (3) the conductor log is still `O(U)` and the q part nonreal. In the subset coverage argument take `n=⌈20(U+log q)⌉=O(U)` rather than `⌈20U⌉`, so the sum over `<q` characters is still negligible. The purely quadratic test in §5.2 should use `⌈100(n+U)⌉` primes per block; their log product remains `O(U Z)` and `φ(m₀) 2^n 2^(−100(n+U))` is exponentially small. The enlarged old modulus changes none of §5.1. Formula (5) now supplies a subset of T with this **same a** and `A≡−p/q mod D`. Set `S=A`, `k=qS`, `x=(p+k)/4`, `h=H`; no helper t′ is needed. By (8) x is odd, coprime to M, and divisible exactly once at each prime of `bℓ`. We also have `D|x`, `(k,px)=1`, and S is squarefree with **even** number of prime factors.

The signs needed for (6) can be adjusted independently. Indeed for any odd prime `l|x`, `(l/k)=(−k/l)=(p/l)` by `k≡3 (4)`. Thus `(ℓ/k)=−1` and `(b/k)=+1`. The signs of each of ℓ,b are constant on the t coordinates, hence multiply to +1 there. It follows that `(ℓ/q)=−1`, `(b/q)=+1`. Start with the squarefree kernel of x. If needed, remove ℓ to make its q sign negative; then if needed remove b to make its common sign on T's **selected** primes negative. This is possible since x itself has positive sign at all selected t, `(b/t)=−1` there, and both factors being removed were present to exponent one. If S is 1 there is no second requirement. This gives G with (6), and its used primes have the parity of their valuations in x. The two budgets in §6 apply literally.

## 9. Every integer, including the linkage at the scaling primes

**Theorem.** At `R=rad(n)→∞`, `n>1`, we have `log(1+e*(n)) ≪ log U · log₂ U` with `U=⌈log R⌉`, or with `U=⌈log₂ R⌉` relative to the Dirichlet GRH input of §0. This improves the *rate* of z85 A and the comparison with Chowla's hypothesis in z82 Q, not their single-prime support. No bound of three on the support as in SYNTHETIC P, nor preservation of that theorem's polynomial-in-ℓ height, is asserted.

Let p be the smallest prime factor. If `p≢1 (8)` use the classical integral solution (Mordell) and scale. Otherwise it suffices to find a packet at p whose denominator root is coprime to R. Scaling the three denominators by `n/p` then preserves the reduced denominator of the third and the linkage to the second. Merely having a square denominator before scaling would not justify this.

First take `U=⌈log R⌉` and the least nonresidue ℓ at p. If (7) holds, apply §8 at `M=R`. The root is supported on x, coprime to R by construction. If `ℓ≤exp(C Z)`, z81 P at ℓ gives both cap and offset bounded by `exp(C₁ Z)` for some absolute `C₁` (the first prime costs `O(ℓ^L)` by Linnik, the optional lift a factor `≤ℓ^13+1`). If `p>2 exp(C₁ Z)` this gives `x<p` and coprimality since the root is supported there. Otherwise take the direct packet at the least prime `3 mod 4` nonresidue `q₀<p` from §7, which has `x<p` and cap `O(q₀)`, as required. The other inequality `ℓ≤exp U` is automatic.

For `U=⌈log₂ R⌉` use the prime packet of §8 directly at its own scale `⌈log ℓ⌉` for large ℓ. By LLS this scale is `O(log₂ p)` and thus `O(U)`, and its offset is `p^o(1)`. For bounded ℓ use the z81 P fallback, which again has `x<p` at sufficiently large p. For the remaining bounded p use the direct `q₀` packet. This handles arbitrarily large R even when p stays bounded. All scalings are from a prime factor, not assertions about strict solutions at composite or square inputs.
