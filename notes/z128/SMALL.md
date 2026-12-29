# SMALL — separate the new prime on one old product fibre

## §0

Result: §§8–9. For every integer `n>1` as `R=rad(n)→∞`, the least linked cap satisfies **`log(1+e*(n)) ≪ log U · log₂ U`** at `U=⌈log R⌉` without GRH, and at `U=⌈log₂ R⌉` relative to Dirichlet GRH. At primes `p≡1 (8)` the rate holds **without GRH** at `U=⌈log ℓ⌉` as the least quadratic nonresidue ℓ grows, with `log(4x−p) ≪ U^51` in the same packet. This puts ℓ exactly once in x and uses a **different** prime pivot `q>ℓ`, not necessarily a nonresidue at p.

Prime projections: For `k=4x−p=qS` in §8 a signed ratio of actual divisors of x pays −1 modulo **that q** and the nonsquare sign at every prime of S, not necessarily −1 modulo S. Separately §§1–7 obtain this projection and the capped packet at `U=⌈log q⌉` large with q the least `3 mod 4` prime nonresidue, or with `q=ℓ≡1 (4)` under Dirichlet GRH. In the latter case only **keeping the pivot ℓ itself** needs this extra input, not §8's cap or offset bound. No arbitrary prescribed pivot or prescribed root prime is guaranteed.

Label: PROVED rel. Dirichlet, reciprocity, PNT, Gallagher (G) including Landau–Page with the provenance and qualifications in [H4_NOT_POLYLOG §5 Lemma 7b](../../H4_NOT_POLYLOG.md) via the omission variant of [BANK §3 (2)](../z127/BANK.md), Linnik (including (8)), Bombieri–Vinogradov, the linear sieve, Mertens, and the classical zero-free-region PNT for nonreal Dirichlet characters. Also [CRTWIND Lemma 4](../z115/CRTWIND.md) for the least `3 mod 4` pivot, [CAP_ZERO Cor. P](../z81/CAP_ZERO.md) (Linnik) for fallbacks, and Mordell for the easy primes. No separate Siegel lower bound is invoked; no effectivity asserted for thresholds or absolute implied constants (in particular the standard BV input in §4 uses Siegel–Walfisz). The `log₂ R` version uses Dirichlet GRH only via LLS Cor. 1.1. Keeping `q=ℓ≡1 (4)` in §§1–7 uses it both for the switch (§3) and real twists (§4). **Lean-checked Dirichlet GRH**, as reported in [z84 LIT_SCOUT §2](../z84/LIT_SCOUT.md) (Alpöge–Claude, Sutherland checks Nov 27, unrefereed; no local replay, these deductions not formalized).

Scope: Pointwise, **unrestricted root support**. A packet means `4/n=1/x+1/y+1/z` with x,y positive integers, z positive rational, `den(z)=r²`, `(r,2n)=1`, `rad r | y`; its cap is the maximum prime valuation of r (zero for r=1). No ES proof or disproof, no bounded cap. For composite n we scale from a prime divisor, with no offset or strict-type assertion. The prime shift is not shown polynomial in ℓ or even below p unconditionally. The capped and funded words need not agree before powering.

Review: Independent cross-lab Opus A–G, all ACCEPT-WITH-FIXES. At `78d9b4014`, [A](../../data/z128/xreview/REVIEW_SMALL_OPUS.md) `439e1b4e1`, [B](../../data/z128/xreview/REVIEW_SMALL_OPUSB.md) `8a1dbbbf7`, [C](../../data/z128/xreview/REVIEW_SMALL_OPUSC.md) `26a8aa3ab`, [D](../../data/z128/xreview/REVIEW_SMALL_OPUSD.md) `8aebb6819` checked §§1–7 by hand, including the sequential fibre argument. Toy checks respectively included 389 sign configurations/62 packets, 645 signs/10 full and 6,394 fallback packets, 466 packets/192 switch chains, and 64 signs/11 full packets. Their `q≠ℓ` comparison caveat applies to the original fixed-pivot version only.

At `a6e9df6f2`, [E](../../data/z128/xreview/REVIEW_SMALL_OPUSE.md) `69cfc6565` checked §0 changes and §§8–9 line by line relying on the earlier audits (405 CRT sign instances, 295 generic scaled packets); [F](../../data/z128/xreview/REVIEW_SMALL_OPUSF.md) `c560434e3` checked §§1–9 including §§2–6 anew (1,586 pivot-change signs, 4,466 direct packets, z81 P below 20,000, 300 composite scalings); [G](../../data/z128/xreview/REVIEW_SMALL_OPUSG.md) `1ab9469e5` checked §§2–6,8–9 by hand and reported toy §6/§8 algebra (40 §6 successes; 25 §8 sign checks reported in prose, no §8 coverage success in the totals). The toys did not test the asymptotic prime pools or §8 square coverage. No independent proof of the upstream analytic inputs, Lean replay, onset or priority check. Scope and exposition fixes below not re-reviewed.

Triage: RECORD (proposed, internal comparison only; no priority claim)

STATUS delta: **Merge** into §1B's capped-relaxation row, replacing only the unrestricted cap rate by §§8–9 above (absolute constants, no effectivity). At large primes this gives `log(1+e*(p)) ≪ log₂p·log₃p`, or `≪log₃p·log₄p` rel. Lean-checked Dirichlet GRH (unrefereed). The latter gives `log k ≪ (log₂p)^51` at hard primes, **not** a polylogarithmic shift. Keep z85 A and the z82 Chowla clauses (including the quantitative endpoint) for root 1 or a prime power, z85 B for shorter shifts, z120 P for ≤3 root primes including the prescribed one and polynomial shift, and z127 LEAST for the Burgess shift. Update STATUS §0 and §2 item 6 accordingly; for FRONTIER's synchronized-subset barrier see §7.

|Screen|Application|
|---|---|
|F1 odd squares|§§1–7 use a negative q; §8 uses `ℓ∥x` with `(ℓ/k)=(p/ℓ)=−1`. For a square unit at a level `k≡3 (4)`, reciprocity forces every factor of `(p+k)/4` Jacobi-positive at k (also 2 if present); the funded target signs here have product −1. No exclusion of scaled solutions.|
|F2 numerator eight|`4x=p+k` gives `x≡p/4` and identical local signs. The large-parameter constructions require `k≡3 (8)`, so `(p+k)/8` is **not** integral. No 8/131, 8/241 or C-even claim.|
|F3 composite zeros|The input and least character are at a prime. No assertion about full Type II at 4545.|
|F4 restricted|Neither projection nor capped packet asserts an integral triple, much less ★ or the López lines at 409, 2521 or 3361.|

## 1. Target and comparison

For §§1–7 take `p≡1 (8)` prime and q its least prime nonresidue `3 mod 4` (`q+2≤√(p+8)` by [CRTWIND Lemma 4](../z115/CRTWIND.md)), or under Dirichlet GRH take `q=ℓ≡1 (4)`. Below q we need only that **every prime `3 mod 4` is positive at p**. All logarithms are natural, `log₂` is iterated log. Put `U=⌈log q⌉` and `Z=log U · log₂ U`. Assume q sufficiently large throughout the construction.

We will arrange odd `x=(p+k)/4`, `k=qS≡3 (8)`, with S squarefree supported on primes `3 mod 4` below q. In the actual signed divisor box on x we obtain **every** residue at q of sign `(−1/q)` simultaneously with nonsquare residues at every prime of S. In particular there is a positive rational W, numerator times denominator dividing x in lowest terms, such that

    W = −1 mod q,       (W/t) = −1 for every prime t|S.             (1)

We also obtain a positive integer `w≡−1 mod k` supported on x with controlled extra copies giving the claimed linked cap. A signed ratio paying −1 **modulo k** would suffice for ES by `(ky−px)(kz−px)=(px)²`; (1) is weaker.

This adapts [z85 CAP §§3–6](../z85/CAP.md), especially the idea of correcting the q coordinate before taking a common odd power. There the supply needs more than `X^(1/2)` synchronized primes at scale X, to handle all primitive characters of all possible products of the correction primes by a large sieve. Here an arbitrarily sparse supply of enough distinct primes suffices. **Before adjoining each correction prime v**, choose many distinct products in a single fibre modulo *all* old primes. Concentration of a character on the donors then forces concentration of its newest component alone on that fibre. Counting differences over v suffices for large orders. We sieve v−1 so that the only small order to treat separately is two. The Legendre cut on the donors is made **before choosing v**, not after counting collisions.

## 2. Sparse synchronized donors

There are `N=U^55` distinct primes `t≡3 (4)` below `X=exp(O(Z))` and one odd H with `log H ≪ Z`, such that `(t−1)/2 | H` for all of them.

Take `z₀=10000 Z`, `a₀=⌈200 log U⌉`, `Q₀=z₀^a₀`, `X₀=Q₀^B` with B sufficiently large and fixed. In (G) set the common conductor limit `U_G=4Q₀`. Before forming d, omit one odd prime divisor of the possible exceptional conductor from `(z₀/2,z₀]` if there is one in that interval. Let d run over products of `a₀` distinct remaining primes there. Thus the exceptional conductor cannot divide `4d`: any odd part would have to divide d, 8 does not divide `4d`, and a conductor dividing 4 is not exceptional for large `U_G`. PNT leaves more than `1000 log U` primes, so there are at least `U^200` products by the elementary binomial lower bound. On some dyad `(Q,2Q]` there are `≫ U^200/log Q₀` such d.

In the unit class `t≡1 (d), t≡3 (4)` there are `≫ X₀/(φ(d) log X₀)` primes in `(X₀,2X₀]`. To spell out the normalization of [BANK §3 (2)](../z127/BANK.md), take `B>6c` in the notation of (G). At either endpoint y the ratio `ρ=log y/log U_G=B+o(1)` meets the input range. After division by y the total primitive error is bounded by `C_G(exp(−ρ/κ_G)+ρ²/U_G)` in (G0), or by `C_G(ρ/κ_G)(exp(−ρ)+ρ/U_G)` in (G1), since `(1−β)log y≤ρ/κ_G`. The exceptional term does not occur at `4d`. Orthogonality divides the error as well as the main term by `φ(4d)` since the inducers are distinct and the error bound is summed over primitive characters. Taking B sufficiently large makes the error at each endpoint `<y/(8φ(4d))`, including the negligible imprimitive prime deletions (`O(log(4d))` per character; (G) uses prime sums). Subtract endpoints and remove log weights.

Pigeonhole `b₀=(t−1)/(2d)`, an odd integer `≪X₀/Q`. One value yields `≫ U^200/(log Q₀ log X₀)` distinct primes (d is recovered). Take `H=b₀∏_{z₀/2<l≤z₀}l` over primes, and `X=2X₀`. Then `log Q₀=O(Z)`, and PNT gives the asserted sizes. This is the divisor-pool construction of z85 §3 at a much sparser scale, without the dispersion estimate.

## 3. Fix a switch and make the cut

We can choose a product b of two different primes `3 mod 4` in `(X^5,2X^5]` so that

    (b/q)=−(−1/q),       (b/t)=−1 for at least N/4 donors t.

In particular `b≡1 (4)` and `(p/b)=1` by the choice of q and `2X^5<q`. To see this, write `B₁=X^5`. Almost all ordered prime pairs r,s in the indicated class have `|Σ_t (rs/t)|<N/2`. Indeed the second moment summed over *integers* r,s in the interval is `O(B₁² N+X⁴ N²)`: for two distinct t the product character has zero complete sum and modulus at most `X²`. The exceptional count is `O(B₁²/N+X⁴)=o((B₁/log B₁)²)`, since `log B₁=O(Z)`. At `q≡3 (4)` take two primes from the more common q sign. At `q≡1 (4)` take one of either sign: both have positive proportion by the Dirichlet-GRH prime-character estimate `O(√B₁ log²(q B₁))` for the log-weighted nonprincipal twists modulo `4q`, since `B₁` exceeds every fixed power of U. This is where GRH enters the switch.

Keep only donors with `(b/t)=−1`, taking `U^42` disjoint blocks of `U^8` each, and call their union T. Write `m₀=8 b²`. In particular `log m₀=O(Z)`. Everything in T is now fixed.

## 4. The correction primes

Put `V=exp(U³)`, `n=⌈20U⌉`. Use primes v in `(V,2V]`, `v≡3 (4)`, with no odd prime `l≤U^11` dividing `v−1`; exclude p. Denote the pool by P. We have

    |P| ≫ V/(U³ log U).                                             (2)

Indeed apply the ordinary dimension-one lower linear sieve on primes `3 mod 4` excluding `1 mod l`, local densities `1/(l−1)`, at level `V^.2`; Mertens gives product `≍1/log U`, and Bombieri–Vinogradov at moduli `4d` for odd squarefree d supplies the summed errors. Removal of one prime is harmless.

For every nonprincipal character χ of the group of squares mod q,

    |E_{v∈P} χ(v²)| = o(1)                                          (3)

uniformly. Here is a justification to avoid conditioning a character estimate on an arbitrary thin set. Use Bonferroni through the least even order `j−1` above `log U` for the exclusions. Each d encountered satisfies `d≤exp(O(log² U))` and is coprime to q since `q>U^11`. For the twisted sums on `v≡3 (4), v≡1 (d)`, expand the class in characters modulo `4d`. Every resulting character modulo `4dq` has nontrivial q part `v↦χ(v²)`; at `q≡3 (4)` the q part has odd order >1, so the character and its primitive inducer are nonreal. The classical PNT for nonreal Dirichlet characters with modulus `≤exp(c√log V)` (standard zero-free region with only a possible *real* exceptional character, and partial summation) bounds each such prime sum by `O(V exp(−c′√log V))` for absolute `c,c′>0`. Our moduli have log `O(U)=o(√log V)`. At `q≡1 (4)` the order-two character of the squares pulls back to the real Legendre symbol, so here we use the GRH estimate instead. The total is negligible even after summing over these d. For the absolute truncation error use the elementary symmetric polynomial of the next degree j in the exclusion indicators, by the pointwise Bonferroni inequality. Untwisted BV at `4d` and Mertens give an upper bound

    O((V/log V) (O(log₂ U))^j/j! + V/log³ V) = o(|P|).

The coefficients here have absolute value at most one per d. This proves (3).

Draw `v₁,…,v_n` independently uniformly from P. With probability `1−o(1)` they are distinct and the subset products of their squares cover **all squares mod q**. Indeed for any nonprincipal χ as in (3), the expected absolute Fourier coefficient on the uniform subset product, by Cauchy and independence, is at most `(.51)^(n/2)` since `E|(1+χ(v²))/2|²≤.51`. The sum over `<q` characters is `o(1)`, so with high probability it is less than 1; Fourier inversion proves coverage. The repetition probability is negligible by (2).

## 5. The fresh-coordinate estimate

Write `D_i=∏_{1≤a≤i}v_a`, `D₀=1`, `D=D_n`. We show that with probability `1−o(1)`, on the distinct event, **every** character ξ mod `m₀D` with nonprincipal D part has

    Σ_{t∈T} ‖ξ(t)‖² ≥ U^8/2,                                       (4)

where `‖e^{2πiθ}‖` means distance of θ to the nearest integer. In particular we are not asserting equidistribution of the individual donors.

### 5.1. High order, by collisions in one old fibre

Condition on any distinct first `i−1` choices. In each block take a largest single product class modulo `m₀D_{i−1}` among subsets of size `L=U^5`. Denote its family of integer products by F. They are distinct by unique factorization. The binomial lower bound gives

    |F| ≥ binom(U^8,L)/(m₀ D_{i−1}) > V²,

since `log(m₀D)=O(U⁴)`. They have log size `O(U^5 Z)`. For a prime v let `C_v` be the probability that two independent uniform elements of F agree modulo v. Each nonzero difference has `O(U² Z)` prime divisors above V, so

    Σ_{v∈P} C_v ≤ |P|/|F| + O(U² Z) ≪ U³.

Thus `C_v>U^9/V` has probability `O(U^(−3) log U)` by (2). Say the block is good for v otherwise. On a good block Cauchy gives at least `V/U^9` different images of F mod v. By Markov on the number of bad blocks and a union over i, with probability `1−o(1)` at every step **at least half the blocks** are good for the new prime. This uses the conditional estimate just obtained, not any independence between blocks.

Now suppose some component of ξ on D has order greater than two. Take the last such i. Squaring removes all later components. The order of `ξ_{v_i}²` exceeds `U^11`, by the roughness condition and `v_i≡3 (4)`. If on a good block all `‖ξ(t)‖≤U^(−17)`, then all `ξ²(F)` lie within `2L U^(−17)=2U^(−12)` of phase zero. The old component is constant on F. Thus the images of F modulo `v_i` are mapped by that high-order character into one arc of length `4U^(−12)`. The number of such unit residues is at most

    (v_i−1)(4U^(−12)+1/ord(ξ_{v_i}²)) < V/U^9,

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

The prescribed classes are reduced, and t′ is `3 mod 4` by the parity choice and `(b/q)=−(−1/q)`. Force size `>X` by a compatible lift of the 2-adic class to a power of two in `(4X,8X]` using a representative above X. Linnik gives `log t′=O(Z)` and hence `t′<q`. Moreover `t′≡−p/(qa) mod b`; inverse units have the same Jacobi sign, so `(t′/b)=(−1/b)(p/b)(q/b)(a/b)`. The first two factors equal 1 by `b≡1 (4)` and §3, the third equals `(b/q)` by reciprocity, and `(a/b)=(−1)^size=−(b/q)` by the signs of T. Thus `(b/t′)=(t′/b)=−1`. Choose the actual subset by (5) with `d=−p/(q t′) mod D`. Put

    S=A t′,      k=q S,        x=(p+k)/4,       h=H·(t′−1)/2.

Then `log k≪ U + U^50 Z ≪ U^51`; S and k are squarefree, x odd, `gcd(k,px)=1`, `D|x`, and every prime of b divides x **exactly once**. For the latter use `p+k≡b mod b²`. The odd h satisfies `log h≪ Z`, with `(t−1)/2 | h` for each prime t of S.

Take `G` to be the squarefree kernel of `x/b` (its odd-valuation primes). Then

    (G/q)=(−1/q),             (G/t)=−1 at every prime t|S.             (6)

Indeed x has the signs of p at primes of k since `4x≡p`. At q this sign is negative; at all t in S it is positive by the choice of q. Divide by the signs of b. Removing a square changes none of them.

**Funded statement.** In G replace the exponent at each `v_i` from 1 to −1 if present, leaving exponent 0 otherwise. From this rational starting value optionally add 2 to each such exponent independently. The possibilities `−1,1` at odd valuation and `0,2` at positive even valuation always lie inside `[-v_i(x),v_i(x)]`, writing `v_i(x)` here for the valuation. Thus the reduced numerator times denominator divides x. Signs (6) are unchanged; by §4 these optional squares give every residue of the desired sign at q. This proves (1), with **no** borrowed copies.

**Capped statement.** Instead start at G itself, optionally multiplying by the same squares, to get an integer `W₊≡−1 mod q`. Take `w=W₊^h`. By (6), Euler's criterion and the odd quotients `h/((t−1)/2)`, this is −1 at each t as well, hence `w≡−1 mod k`. Its positive exponents are at most `3h` and congruent modulo 2 to those of x wherever used (b was exact, hence is absent). Now

    y=px(1+w)/k,       z=y/w

satisfy `4/p=1/x+1/y+1/z`. At every prime of w, the valuation of y equals that of x because `gcd(k,p)=gcd(w,k)=gcd(w,p)=1`. Consequently `den(z)=r²` with `(r,2p)=1`, `rad r | y`, `cap=max_l ord_l(r)≤(3h−1)/2` (root 1 has cap zero). This is a genuine linked packet, not an assertion that the common power is funded.

## 7. Scales and remaining step

For bounded q in the first version take `k=q` and raise the squarefree kernel of the **odd part** of `(p+q)/4` to `(q−1)/2`. If the side is even then `q≡7 (8)` and 2 has positive sign, so this works with cap `≤(q−3)/4`. For bounded ℓ use [z81 CAP_ZERO Corollary P](../z81/CAP_ZERO.md) with bounded shift and cap depending only on ℓ. These are cap fallbacks, not the full projection theorem. Since `q<p`, for large primes `log(1+e*(p)) ≪ log₂p·log₃p` (the other prime classes have cap zero). Without GRH this is **not** an in-range additive window theorem. Relative to Dirichlet GRH, LLS Cor. 1.1 gives `ℓ≪log² p` and hence `log(1+e*(p)) ≪ log₃p·log₄p` with `log k ≪ (log₂p)^51` at hard primes. Thus `k=p^o(1)` and `x<p` eventually, but k is not shown polylogarithmic in p.

**Comparison (Assessment).** In §§1–7 the least `3 mod 4` prime nonresidue can be much larger than ℓ, so those sections alone do not replace the unconditional `U=log ℓ` rate for `ℓ≡1 (4)`. Section 8 removes this limitation by **changing** the pivot. It gives the same cap and offset estimates as the GRH fixed-ℓ version, not its projection at ℓ. Section 9 treats all integers. The comparison with earlier `(log U)^C` bounds concerns **unrestricted cap only**, not simultaneous support or height. In particular retain:

* [z85 CAP](../z85/CAP.md) A for root 1 or a prime power and `log k≪U` before scaling, and B at `U=log ℓ` for `log k≪U²/log U` (with Dirichlet GRH `≪U`), versus `≪U^51` here. [z82 CAP_CONST Q](../z82/CAP_CONST.md) under Chowla gives every `C>2`, and under its stronger quantitative hypothesis `O_J((log U·log₂ U)²)`, with root 1 or a prime power; that support is not obtained here.
* [z120 SYNTHETIC P](../z120/SYNTHETIC.md) for a prescribed sufficiently large prime nonresidue Q in the root, at most three root primes and shift polynomial in Q; [z127 LEAST §§5–8](../z127/LEAST.md) for the unconditional `k≤p^(1/(4√e)+ε)` shift with its own cap. Neither guarantee follows here.
* [CAP_INTERPOLATION Thm 4.2(b)](../../CAP_INTERPOLATION.md), conditional there on Dedekind GRH for the specified fields, gives `log(1+e*(p)) ≪ √(log₂p·log₃p)`. This is smaller than the **unconditional p-scale** bound above, but larger than the one using Dirichlet GRH here. No Dedekind input is used here.

**Synchronization cost (Assessment).** The binary slots covering the squares at q are the `v_i`, not the synchronized primes. They require `2^n≥(q−1)/2`. In turn (5) covers **every unit modulo D**, so the donor pool T (not just the primes selected for A) must have `2^|T|≥φ(D)≥2^n`. Each t in T has `(t−1)/2|h` and hence `|T|≤τ(h)`. Since `log q≍U` in the prime applications of §§1 and 8 (`M=1`), the classical maximal divisor bound forces `log h ≫ log U·log₂ U`. Thus §§2,6,8 attain the order of the [z80 BEYOND_34 §12](../z80/BEYOND_34.md) synchronized-subset barrier ([FRONTIER §6](../../FRONTIER.md)). This is **not** a lower bound on the actual cap or on methods steering just a single target.

For ordinary ES it remains to pay the odd components at the primes of S within the actual signed interval. The available G and correction primes need not do that: even the whole generating set can miss −1, as in [z81 CAP_ZERO §3](../z81/CAP_ZERO.md). Neither abundance of roots nor a small subgroup index has been substituted for divisor occurrence. [z116 REMDESC §22](../z116/REMDESC.md) controls much shorter forced lists; [z86 PAYMENT A](../z86/PAYMENT.md) is a warning against any deduction of cap zero (or bounded cap) at levels bounded solely this way in ℓ. The large-p separation ensures room for our offset in the GRH case, not an extraction of an integral solution from it.

## 8. Unconditional least-nonresidue scale: put ℓ in x instead

**Theorem.** For a prime `p≡1 (8)` let ℓ be its least nonresidue, of either odd class mod 4. For large `U=⌈log ℓ⌉`, unconditionally in the sense of §0, both conclusions of §1 hold at **a different prime pivot** `q>ℓ`, `q≡3 (4)`, `log q≪U`, with `log k≪U^51` and `log(1+cap) ≪ Z`. Here q is not promised to be a nonresidue, but ℓ divides x exactly once. The offset need not be below p without the small-ℓ hypothesis. The pivot trade is relevant because (3) at primes `3 mod 4` has no real-character problem.

We prove a uniform auxiliary form for §9. Take **any** integer U large and any squarefree M with all prime factors at least p, `M≤exp(U)` (allow `M=1`). Assume

    exp(C Z) < ℓ ≤ exp(U),       Z=log U · log₂ U,                   (7)

where C is sufficiently large, fixed after §2, independent of p and U. We can ensure `(x,M)=1`. For the theorem use `M=1`; then (7) holds eventually.

Use §2 with this U. Reserve at least half the donors on which `(ℓ/t)` is constant. Use the second moment in §3 on these donors (with their reduced population in that estimate) to choose `b=r s` for two distinct primes in `(X^5,2X^5]`, with `(b/t)=−1` on at least a quarter of them. No class modulo 4 is needed for r,s here, and there is **no** q sign to prescribe. By (7) all these primes and `r,s` lie below ℓ, hence have positive character at p. Take the same number and size of blocks as before out of the retained donors T, and put

    m₀=8 (bℓ)² M,      log m₀ ≤ 4U

for sufficiently large U. As in §6, use the product A of a uniform subset of T, and among classes arising from **even** subset sizes choose a value a modulo `m₀` of unconditional probability `≥1/(2φ(m₀))`. In particular `a≡1 (4)`, and this class forces even size since every donor is `3 mod 4`. This is the marginal distribution, **before** choosing the correction primes.

By CRT and Linnik choose a prime `q>ℓ`, `q≠p`, `log q≪U`, with

    q a ≡ 3 mod 8,          q a ≡ −p+bℓ mod (bℓ)²,
    q a ≠ −p mod l for every prime l|M.                              (8)

For each `l|M` fix one unit class for q other than `−p/a mod l`; if `l=p` the exclusion is automatic on units. These are compatible reduced classes: `(M,2bℓ)=1`, every l in M is odd, and the product digit at `bℓ` is a unit. For `2^j∈(8ℓ,16ℓ]` use two distinct lifts of the required class modulo 8, both with least representatives in `(ℓ,2^j)`. Take one Linnik prime in each resulting progression. Both exceed ℓ, at most one equals p, and `q≡3 (4)` since `a≡1 (4)`. The modulus is at most `16ℓ·(bℓ)²M`, giving `log q≪U`.

Now apply §§4–5 with this q and U. All the bounds persist: in (3) the conductor log is still `O(U)` and the q part nonreal. In the subset coverage argument take `n=⌈20(U+log q)⌉=O(U)` rather than `⌈20U⌉`, so the sum over `<q` characters is still negligible. The purely quadratic test in §5.2 should use `⌈100(n+U)⌉` primes per block; their log product remains `O(U Z)` and `φ(m₀) 2^n 2^(−100(n+U))` is exponentially small. The enlarged old modulus changes none of §5.1. Formula (5) now supplies a subset of T with this **same a** and `A≡−p/q mod D`. Set `S=A`, `k=qS`, `x=(p+k)/4`, `h=H`; no helper t′ is needed. By (8) x is odd, coprime to M, and divisible exactly once at each prime of `bℓ`. We also have `D|x`, `(k,px)=1`, and S is squarefree with **even** number of prime factors.

The signs needed for (6) can be adjusted independently. Indeed for any odd prime `l|x`, `(l/k)=(−k/l)=(p/l)` by `k≡3 (4)`. Thus `(ℓ/k)=−1` and `(b/k)=+1`. The signs of each of ℓ,b are constant on the t coordinates, hence multiply to +1 there. It follows that `(ℓ/q)=−1`, `(b/q)=+1`. Start with the squarefree kernel of x. If needed, remove ℓ to make its q sign negative; then if needed remove b to make its common sign on T's **selected** primes negative. This is possible since x itself has positive sign at all selected t, `(b/t)=−1` there, and both factors being removed were present to exponent one. If S is 1 there is no second requirement. This gives G with (6), and its used primes have the parity of their valuations in x. The two budgets in §6 apply literally.

## 9. Every integer, including the linkage at the scaling primes

**Theorem.** At `R=rad(n)→∞`, `n>1`, we have `log(1+e*(n)) ≪ log U · log₂ U` with `U=⌈log R⌉`, or with `U=⌈log₂ R⌉` relative to the Dirichlet GRH input of §0. For unrestricted root this replaces z85 A's unspecified absolute power `(log U)^C` by `log U·log₂ U` (a strict gain over any fixed `C>1`). The support and offset distinctions in §7 apply.

Let p be the smallest prime factor. If `p≢1 (8)` use the classical integral solution (Mordell) and scale. Otherwise it suffices to find a packet at p whose denominator root is coprime to R. Scaling the three denominators by `n/p` then preserves the reduced denominator of the third and the linkage to the second. Merely having a square denominator before scaling would not justify this.

First take `U=⌈log R⌉` and the least nonresidue ℓ at p. If (7) holds, apply §8 at `M=R`. The root is supported on x, coprime to R by construction. If `ℓ≤exp(C Z)`, z81 P at ℓ gives cap bounded by `exp(C₁ Z)` for some absolute `C₁` by Linnik. Its root is a power of `ℓ<p`, hence automatically coprime to R by minimality of p. The other inequality `ℓ≤exp U` is automatic.

For `U=⌈log₂ R⌉` use the prime packet of §8 directly at its own scale `⌈log ℓ⌉` for large ℓ. By LLS this scale is `O(log₂ p)` and thus `O(U)`, and its offset is `p^o(1)`. For bounded ℓ use the z81 P fallback, again with root supported on `ℓ<p`. This handles arbitrarily large R even when p stays bounded. All scalings are from a prime factor, not assertions about strict solutions at composite or square inputs.
