# OVERFLOW — keep every large letter inside its valuation budget

## §0

Result: At every sufficiently large prime `p≡1 (8)`, uniformly for `N≥N₀`, a linked packet (1) with `k≤p^(θ+ε)` overdraws at most N primes, all `≤(log p)^C`, with `log(1+cap) ≤ (2θ+ε) log p/N + O((log log p)^C)`, `θ=1/(4√e)` (Euler's e). The overdrawn primes are those of the root r of the reduced denominator of z; cap is their maximum valuation in r, zero for `r=1`.

Label: PROVED rel. [z85 CAP](../z85/CAP.md) Prop. D, §3 low-conductor estimate and §4 pool-character bounds (including Heath-Brown identity, rational-function Weil, primitive multiplicative large sieve, Gallagher (G) as qualified in [H4](../../H4_NOT_POLYLOG.md) §5 and PNT); also Burgess and Mertens as in [z127 LEAST](../z127/LEAST.md) §2, Brun–Titchmarsh, quadratic reciprocity and [z81 CAP_ZERO](../z81/CAP_ZERO.md) Cor. P (effective Linnik). No GRH; no effective onset or external priority claimed.

Scope: Prescribed p, varying the window. `C,N₀` and the implied constant are absolute; the onset depends only on ε and is treated as ineffective because of the (G) input. In this shift and prime-size range we obtain subpower cap for N tending to infinity arbitrarily slowly, with no such claim for fixed N. Not a bound on the least successful ES shift or an ES proof or disproof.

Result (§8): Separately, at every sufficiently large prime `p≡1 (8)` one can take `r=q^e` for an odd prime nonresidue `q≤p^(θ(1+γ/8))`, `k≤p^((4−γ)θ)` and `log(1+cap) ≪ (log log p)^C`. The absolute `0<γ≤10^(−6)` gives an exponent just below `4θ=exp(−1/2)≈0.607`; q need not be polylogarithmic.

Label and scope (§8): PROVED rel. z85 CAP Lemma S (including z85 §§1–2 dispersion, Gallagher (G) as qualified in H4 §5, and PNT), primitive multiplicative large sieve, Burgess, Mertens, quadratic reciprocity and z81 P (effective Linnik). No GRH; onset treated as ineffective via Lemma S. Not `θ+ε` for one prime and not cap zero.

Review: Cross-lab Claude Opus, all ACCEPT-WITH-FIXES. At `b5f76135a` [A](../../data/z128/xreview/REVIEW_OVERFLOW_OPUS.md) `17bdf117b` checked §§1–6 line by line by hand, the dependency interfaces, scope, screens and §7 counting floor. A replayed 2521 and 16,265 coprime odd-square windows. **No completed packet replay by A**: the first search found no S, the second timed out at 600 s and was not rerun. A checked packet algebra and signs by hand only; B–D completed independent toy packet checks.

At the same `b5f76135a` [B](../../data/z128/xreview/REVIEW_OVERFLOW_OPUSB.md) `9e596594c` checked §§1–6 line by line including z85 §4's subset bound, z81 P, the comparisons and F1 (664 sign configurations, 510 exact toy packets, 67,427 square-screen checks and the 2521 residues); [C](../../data/z128/xreview/REVIEW_OVERFLOW_OPUSC.md) `ffd48cf35` and [D](../../data/z128/xreview/REVIEW_OVERFLOW_OPUSD.md) `755a85ba3` checked §§0–7 line by line, including conditioning, generation and the kernel bounds (C: 3,615 sign cases, 236 exact packets with diameter and kernel tests; D: 377 sign cases, 31 exact packets, 15 even x). C and D used the cited comparisons at statement/interface level; D took the z85 subset bound as stated.

Review (§8 only and its §0 delta): At `5d1c22c8a` [E](../../data/z128/xreview/REVIEW_OVERFLOW_OPUSE.md) `e64270e1b` and [F](../../data/z128/xreview/REVIEW_OVERFLOW_OPUSF.md) `6daa8ee04` checked the proof line by line, including the moment, sign cut, valuation lift and fallback; F also compared the old trades. Both checked exponent margins numerically; E tested 5,857 sign instances and 71 exact toy packets, F 60 exact toy packets. These are checks of deductions and examples, not of asymptotics by computation, the internal z85 dispersion or Gallagher inputs, Burgess, the z116 obstruction proof, onsets or external priority. Statement clarification at `915fb5550` and subsequent review edits not independently re-audited here.

Triage: RECORD (simultaneous qualifiers only; repository comparison).

STATUS delta: In §0 replace “Without that support constraint” by “With polylog-sized root primes (no three-prime bound here)”. In §1B replace the LEAST clause's support caveat, not a new row: “Uniformly in `N≥N₀` one such shift admits ≤N root primes, all `≤(log p)^C`, at `log(1+cap) ≤ (2θ+ε)log p/N + O((log log p)^C)` (subpower for `N→∞`, not asserted for fixed N; recovers BANK's packet scale and keeps polylog log-cap at `N≍log p/(log log p)³`); separately `r=q^e`, q prime nonresidue `≤p^(θ(1+γ/8))`, at `k≤p^((4−γ)θ)`, `0<γ≤10^(−6)`, polylog log-cap (`notes/z128/OVERFLOW.md` §§1–6,8 rel. respective §0 inputs; ineffective, no cap-only gain; gain without GRH, since z85 A rel. Dirichlet GRH has polylog shift).”

|Screen|Test|
|---|---|
|F1 odd squares|The negative-prime supply fails. Indeed for any coprime window at an odd square, primes of x all have positive Jacobi symbol at k by reciprocity (also 2 when present), so even arbitrarily many copies cannot make −1. No exclusion of scaled solutions.|
|F2 numerator eight|The sign of x at each component uses `4x≡p`, with 4 a square. No guarantee that x is even. No inference for `8/131,8/241`, nor for the C-even zeros.|
|F3 composite zeros|The supply is at prime p; there is no assertion of a Type II solution at 4545 or of U₇ coverage.|
|F4 restricted primes|Even at a ★ zero like 409 or a restricted zero like 3361 no integral prediction is made. The fixed-slot failure at 2521 is addressed in §7.|

## 1. The transfer to small primes

Fix `0<ε<.01`. For every prime `p≡1 (8)` above a threshold depending only on ε, uniformly for all integers `N≥N₀`, we get

    4/p = 1/x + 1/y + 1/z,   x,y positive integers, z positive rational,
    k=4x−p ∈ (0,p^(θ+ε)],    den(z)=r²,    (r,2p)=1,    rad r | y,
    ω(r)≤N,   each prime of r ≤ (log p)^C,
    log(1+max_l v_l(r)) ≤ (2θ+ε) log p/N + O((log log p)^C).        (1)

Logs are natural. The exponent C in (1) can be taken as one absolute upper bound for both exponents, enlarging it at the end. The choice of N can depend on p. For instance one can retain LEAST's polylogarithmic log-cap with only `O(log p/(log log p)^β)` primes for any fixed `β>0` (increase the exponent in the log-cap if needed). Or one may have at most `⌊log log log p⌋` primes overdrawn and `log rad r = O(log log p · log log log p)` with cap `p^o(1)`. These are trades, not improvements to the cap alone.

**Repository comparison.** [z120 SYNTHETIC P](../z120/SYNTHETIC.md) already uses at most three primes at polylogarithmic log-cap with shift polynomial in a prescribed prime nonresidue Q, but may use Q itself and need not keep the shift below `2p`. At `N≍√(log p/log log p)`, (1) recovers [z127 BANK](../z127/BANK.md)'s packet bounds up to constants, with no gain in order: log-cap `O(√(log p log log p))`, small root primes, Burgess shift. BANK retains its stronger every-unit conclusion with an actual divisor of x as prefactor. Its method may also give other points for `N≫log log p` (Assessment, not proved there). Here the gain is the uniform trade, including fixed N and the polylogarithmic log-cap regime, with the explicit coefficient `2θ+ε`. In particular `N=⌊log p⌋` (or any larger allowance) gives [z127 LEAST](../z127/LEAST.md) §5 (3) **and** BANK's polylogarithmic bound on the size of each root prime in a single packet; LEAST §8 may overdraw even large primes in the squarefree kernel. This comparison at large N concerns prime size, not BANK's simultaneous count and radical bounds, which we recover up to constants at the square-root choice of N above.

Write ℓ for the least quadratic nonresidue at p. The large-ℓ branch will give a negative prime q and

    k=qS≡3 mod 4,    x=(p+k)/4,    b∏v_i | x,    W=x/b,
    w=W ∏v_i^(2d_i)≡−1 mod k,      d_i≥0,                            (2)

with distinct small odd primes `b,v_i`. The **entire** W is spent just once. The unknown large primes in x never enter the excess. This removes the use of the common power on W in LEAST. The problem is that many required local groups can share an order factor, and that k must simultaneously enforce divisibility by the very generators we want to use. We split the synchronized supply into blocks with disjoint odd orders. All rank tests then involve at most **one** block besides q. Conditioning S on (5) increases the probability of any event on a single block by at most a factor two (§4). In §6 we correct the S-coordinates by products of `v_i²` that are 1 modulo q, without raising W to any power.

## 2. Disjoint order blocks

Notation through §6 is local, independent of LEAST's and z85's. Fix `δ>0` sufficiently small for z85 Prop. D, z85 §3 and the losses below. It determines all of `γ,ρ,B,E,J,M,A`; choose `N₀` after these and before p:

    γ=δ,   ρ=γ/100,   B=⌈500/γ⌉,   E=⌈1000 B/γ⌉,
    J=⌈10^7 E/ρ⌉,   M=⌈δ^(−40)⌉,   A=⌈10^6/γ⌉.

For every sufficiently large X there are J pools `𝒯_j` of at least `X^(.5+γ)` primes in `(X,2X]`, all `3 mod 4`, such that the odd integers `(t−1)/2` from different pools are coprime and have a common multiple H satisfying `log H ≪ (log X)^C₁` with `C₁=100/δ` absolute. In particular the pools are disjoint.

**Proof.** Modify [z85 CAP §3](../z85/CAP.md). Write `C₁=100/δ`, `Z=(log X)^C₁`, and partition the primes in `(Z/2,Z]` evenly into J alphabets, deleting at most one prime as specified below. In pool j form d as a product of `⌈(.5+1.5δ)log X/log Z⌉` distinct letters of its own alphabet. As there, `d=X^(.5+1.5δ+o(1))`, and the number of choices is at least `X^((.5+1.5δ)(1−1/C₁)+o(1))`, since J is fixed. Count pairs `(d,t)` with t prime `3 mod 4`, `1 mod d`, avoiding 1 modulo every odd prime through M. Their number is

    ≫ (X/log X) V Σ_d 1/φ(d),     V=∏_{3≤s≤M prime}(1−1/(s−1)) ≍ 1/log M.       (3)

The implied lower constant is absolute. Here are details for the extra sieve. Include and exclude `t≡1 mod e` for all squarefree odd e composed of primes through M. Each `de` is still in the family of Prop. D. Apply D at `de` for both twists mod 4; summed over e the error in log weights is `O_M(X^(1−δ/2))`. The low part has main term `X/(2φ(de))` with error `O((exp(−c/δ)+o(1))X/φ(de))` for an absolute `c>0`, by the Gallagher calculation of z85 §3 at cutoff `4X^δ` (absorbing powers of `1/δ` by decreasing c). The primitive-error sum there is uniform in d,e: it runs over all primitive characters through this same cutoff. As there we omit one prime above M of the possible exceptional conductor if needed: the finitely many primitive characters with conductor dividing `4∏_{3≤s≤M}s` (prime product) are nonexceptional for sufficiently large X. If the exceptional conductor cannot divide any `4de` no omission is needed. Since `Σ_e 1/φ(e)=∏_{3≤s≤M prime}(1+1/(s−1))≍log M`, the total relative error on inclusion-exclusion compared with V is `O(exp(−c/δ) log² M)+o(1)`, small by the choice of δ. The lower bound for the d count gives `X Σ1/φ(d) ≥ X^(1−(.5+1.5δ)/C₁+o(1))`, absorbing the error from D, and prime powers cost only `X^(.5+o(1))` with divisor multiplicities. This proves (3).

Write `a=(t−1)/(2d)`. Insist also that no prime from **any** of the alphabets divides a, and that `Σ_{s|a prime} 1/(s−1) ≤ M^(−1/3)`. For `s≤X^.1` the count per d with `s|a` is `≪X/(φ(d)(s−1)log X)` by Brun–Titchmarsh at `ds`, including when `s|d`. Thus the first deletion costs `o(1)` in units of `(X/log X)Σ1/φ(d)` by Mertens; the second costs `O(M^(−2/3))+o(1)` by summing `1/(s−1)²` for `s>M` and Markov (larger `s>X^.1` contribute `o(1)` to each harmonic weight). Select pools in order. With the earlier a's fixed, avoid their prime factors too: by the same estimate the cost for `s≤X^.1` is `O(J M^(−1/3))`, and the `O(J)` larger primes each cost only `O(X/(ds)+1)` per d. This is the purpose of the M-sieve and the harmonic-weight cut: they keep the cost of the sequential coprimality test small. Relative to (3), the combined loss is `O((M^(−2/3)+J M^(−1/3)) log M)+o(1)`, less than half for sufficiently small δ (`J≍δ^(−3)`, `M≍δ^(−40)`) and then large X.

Choose one common a per pool by pigeonhole. There are at most `X^(.5−1.5δ+o(1))` choices, and distinct d then give distinct t, yielding the desired number of primes. The selected a's are pairwise coprime and avoid all d letters. Take H equal to the product of the J selected a's times the product of the letters. It has `log H≪J log X+Z≪(log X)^C₁` by PNT. ∎

## 3. The unrestricted prime q and the list

Use dyads `Q<q≤2Q` on a fixed grid of powers of two. Put

    U=log Q,  λ=log U,    X=⌊U^A⌋,    V₀=X^E,
    n=min(N,⌊U/λ³⌋),      m=⌈n/1000⌉.

We take `N₀` a sufficiently large absolute constant below, so `n≥N₀` on all dyads used. Choose the §2 pools for X. The list consists of n independent draws `v_i` from the primes of `(V₀/2,V₀]`. It is drawn **once** for each experiment at a fixed q; we will insist on distinctness. We use two exceptional-character estimates.

* For either this list's prime population or the analogous one with `X^B` in place of `V₀`, call a nonprincipal primitive character thin-bad if its absolute relative mean exceeds `X^(−.01)`. For `X/2≤L≤exp(U²)` at most `O(L^.1)` are thin-bad with conductor in `[L,2L]`. Indeed for population scale `P₀∈{X^B,V₀}` use the primitive multiplicative large sieve on ordered `i=⌈2 log(2L)/log P₀⌉`-fold products. Length `P₀^i≥(2L)²`, squared coefficient sum at most `i!` times the population size to power i, by unique factorization. The resulting bound is `≪ (C₂ i X^.02 log P₀)^i` by PNT. Since `i≤U³` and C₂ is absolute, the parenthesis is `≤X^.04` eventually. At `i=1` use `L≥X/2`; at `i≥2` use `2L≥P₀^((i−1)/2)` and `P₀≥X^B` to obtain `≪L^.1` in both cases.
* For each §2 pool apply z85 §4 before cuts: at conductors `[L,2L]`, `X^(100/γ)≤L≤exp(U³)`, at most `O(L^(1−γ))` nonprincipal primitive characters have absolute relative mean exceeding `X^(−ρ)` on that pool. Call them pool-bad.

Delete q for which a thin-bad character (either population) has conductor divisible by q and at most `Q²`. This costs `O(Q^.2)` primes, by dyadic summation and at most one such large prime divisor per conductor. We may choose a prime `b∈(X^B/2,X^B]`, `b≡1 mod 4`, with

    (b/q)=−(−1/q),     no pool-bad character of conductor b in any pool.        (4)

Indeed the first sign with the class mod 4 has asymptotic proportion 1/4 by the first estimate (quadratic character at q and its mod-4 twist) and fixed-AP PNT. The second estimate deletes a negligible fraction. With probability `1−o(1)` the v's are distinct and no pool-bad conductor involving any v divides `F=b∏v_i` in any pool. Repeats cost `O(n² log V₀/V₀)`. For a bad conductor using h list primes there are `O((b V₀^h)^(1−γ))` possibilities per pool by dyadic summation; each costs at most `(C₂ n log V₀/V₀)^h` by assigning slots. Sum over `1≤h≤n` and use `b≤V₀^(γ/100)`, `n log V₀≤V₀^(γ/4)` eventually. All conductors here are below `exp(U³)`.

One more q-discard gives a short q-diameter, as in LEAST §7. For any fixed distinct list, take `R=⌈Q^(1/n)⌉`, `I=R^n`, and use the I products with digits `0≤d_i<R` on `v_i²`. Each off-diagonal difference has log absolute value `O(Rn log V₀)=o(RU)` and at most `O(R)` prime factors above Q. The sum over q of the ordered collision counts is `O(QI+RI²)=O(RI²)`. Thus except at `O(Q/U³)` primes the collision count is at most `R U³ I²/Q`. Averaging this exceptional-set bound over lists, delete `O(Q/U³)` primes so that for each retained q, failure with a distinct list costs at most 1/10 in probability. By Cauchy, on success the image has size at least `Q/(R U³)`. This argument precedes all conditioning on divisibility; n is fixed throughout a dyad.

For the application take `ℓ>(log p)^(AE+2)`. Use the Burgess–Mertens proof of LEAST §2 **without** its fixed lower power cutoff: the negative primes `ℓ≤q≤p^(θ+ε/2)` have reciprocal sum `≫_ε1`. Indeed at `p^(1/4+ξ)` the negative integers have proportion `1/2+o(1)`, whereas the multiples of primes above the q cutoff cost at most `log((1/4+ξ)/(θ+ε/2))+o(1)<1/2` for small fixed ξ. Our dyadic discards have total reciprocal mass `o(1)` by summability starting at `Q≥ℓ/2`. Fix any surviving negative q. All b, list and pool primes are below ℓ and hence squares at p.

## 4. Funding the list while keeping one free block

In each block restrict to the primes t with `η(t)=(t/b)=−1`; their fraction is `1/2+o(1)` by (4). Independently sample a uniform `m_j`-subset of each restricted block, with `m_j=m` except possibly `m_1=m+1`, choosing the parity of the total so that their product S satisfies `qS≡3 mod 4`. We want

    S≡−p/q mod F.                                                            (5)

Since all t are `3 mod 4`, the parity rule for `qS≡3 mod 4` gives `η(S)=(−1)^(Σm_j)=−(−1/q)=(b/q)=η(−p/q)` by (4), reciprocity, `b≡1 mod 4` and `b<ℓ`. Thus the same choice enforces both signs.

For every admissible list (distinct and passing the pool-bad test), the law of S has relative error `o(1)` from uniform on its η coset. This holds **even for the product omitting any one block**, on the corresponding coset. Indeed for ψ mod F with `ψ∉{1,η}`, both ψ and ψη are nonprincipal. Their primitive inducers have conductor b (covered by (4)), or involve some `v_i` and divide F (covered by admissibility). In either case the absolute means before restriction are bounded by `X^(−ρ)` in each pool, so the restricted absolute means are `≤4X^(−ρ)`. By the without-replacement estimate of z85 §4 the coefficient of a block is at most `X^(−ρ m_j/2)` (`m_j≤U³`). Even after dropping one block the product of these bounds is at most `F^(−3)` by `ρ(J−1)m/2≥3(B+nE)` and `log F≤(B+nE)log X`. Fourier inversion proves the claim.

For each admissible list, the probability of (5) is therefore `(1+o(1))·2/φ(F)`, both before and after fixing **any one** block to any of its possible values. By taking the ratio, conditioning the blocks on (5) multiplies the marginal probability of each such value by `1+o(1)`, at most two uniformly in the list.

## 5. Correcting all squares jointly

Let `G_l` be the group of nonzero squares mod the prime l. With positive probability, together with all previous tests, the `v_i²` generate

    G_q × ∏_{t|S} G_t.                                                         (6)

A failure is detected by a character of prime order r, via a maximal proper subgroup. By §2 its nontrivial t-components are all in **one block**, since each requires `r|(t−1)/2`. Let `E_j` denote failure via such a character involving block j, and `E₀` failure via q alone. Draw the list L with its original independent law; charge inadmissibility as a failure. Only for admissible lists sample S conditional on (5). For `j≥1`, `E_j` depends just on L and block j, so §4 gives

    Pr(adm and E_j) = E_L [1_adm Pr(E_j | L,(5))]
                     ≤ 2 E_L [1_adm Pr_j(E_j | L)] ≤ 2 Pr_ind(E_j),

where `Pr_j` uses the original unconditioned block law and `Pr_ind` draws L and that block independently. Similarly `Pr(adm and E₀)≤Pr_ind(E₀)` as `E₀` depends only on L. These are **joint** probabilities, not conditional on admissibility; if normalized given admissibility the bounds acquire the factor `1/Pr(adm)=1+o(1)`. We add the §3 exclusions separately.

For an unconditioned block the probability that a divisor `d>1` of its product supports a thin-bad primitive character for the list population is `o(1)`. Indeed for h factors count at most `O((2X)^(.1h))` such conductors by §3; the chance a particular set of h occurs is at most `(3(m+1)/X^(.5+γ))^h`. Sum geometrically. All block products are `≤(2X)^(m+1)=Q^o(1)`, so every conductor also involving q is free of thin-bad characters by the q-discard (eventually `2Q(2X)^(m+1)≤Q²`).

Now fix a good block. For a character χ of order r on (6) supported there and possibly at q, the unit character `v↦χ(v²)` has order r by surjectivity of squaring onto (6). Every nontrivial power has the same support and primitive conductor equal to the product of its active primes. None of the population primes divides that product. The probability of annihilating the list is at most

    (1/r + X^(−.01))^n,

by orthogonality and independence. For `r≤X^.005` this is at most `r^(−.9n)` eventually. Per block there are at most `r^(m+2)` characters of order r, by cyclicity in each coordinate. Thus the small-r cost per block is at most `Σ_{r≥2} r^(m+2−.9n)` (summing even over integers). For larger r involving the block, `r≤2X`; the cost is at most `2X(2X)^(m+2)(2X^(−.005))^n=o(1)` for sufficiently large `N₀`. For q alone it suffices to test one character per prime dividing `(q−1)/2`, since the index-r subgroup is unique. The small-r sum above suffices again and the large-r cost is `O(U)(2X^(−.005))^n=o(1)`. Take `N₀` so large that even `2J+1` times the displayed small-r sum is below 1/10 uniformly for `n≥N₀`. Thus the union bound for `adm` and any generation failure is at most `1/10+o(1)`. Adding inadmissibility and diameter failure in §3 costs at most another `1/10+o(1)`, proving joint success.

## 6. The digit bound and packet

Write the exponent map from `ℤ^n` into (6) additively in the source. Its projection to `G_q` admits representatives `c(g)` of sup norm at most `B₀=⌈6R² U³⌉`, with `c(1)=0`. Indeed the symmetric radius-R cube has image size at least `Q/(R U³)` by §3 and generates by §5. In the Cayley graph with this image as step set, balls of radius one every three vertices on a shortest path are disjoint, giving diameter at most `6R U³`.

The kernel of the q-projection is generated by

    c(g)+e_i−c(g v_i²),

where `e_i` are standard basis vectors. Telescope signed paths from 1 back to 1, using the negative of a generator on reversed edges. By (6) their images generate the entire S-part. Keep at most `log S/log 2` of them by successive enlargements of the generated subgroup, each at least doubling its size. To adjust the S-part of a representative `c(g)`, take a linear combination of these kernel generators. Reduce each **multiplier of a whole generator** to `[0,H)` because H from §2 kills the S-part; do not reduce the coordinates of the generator itself. The correction stays in the kernel and each generator has sup norm at most `2B₀+1`. Thus the full group has representatives in the symmetric box of radius

    B₁=⌈B₀+(2B₀+1)H log S/log 2⌉.

Translating by `B₁` in every coordinate preserves coverage. In particular digits `0≤d_i≤2B₁` suffice with

    log(1+2B₁) ≤ 2U/n + O(λ^C₁),

by `log R≤U/n+log 2`, `log S≪n log X=o(U)` and §2. In particular `log H≪(log X)^C₁≪(log log Q)^C₁`; Q can be polynomial in p, so we use `O((log log p)^C₁)`, not a third iterated logarithm.

By (5), `F|x=(p+qS)/4`. In (2), `(W/q)=(−1/q)` by (4) and `(p/q)=−1`, while `(W/t)=−1` at each `t|S` by the η cut and `t<ℓ`. This equals `(−1/t)` since `t≡3 mod 4`. Thus `−1/W` belongs to (6), and the digits just proved give (2). Take

    y=px(1+w)/k,      z=y/w.

This is the desired positive identity. At each prime of w, y has exactly the valuation of x, since such primes divide x and not pk. Consequently `den z=(∏v_i^d_i)²` exactly, including if x is even; `rad r|y`. Since `k=q exp(o(U))`, `q≤p^(θ+ε/2)` and `U/n ≤ U/N+O(λ³)`, (1) follows in the large-ℓ case.

For `ℓ≤(log p)^(AE+2)` use z81 CAP_ZERO Cor. P at ℓ. That construction has root a power of ℓ (possibly 1), cap `O(ℓ^L)` and shift `O(ℓ^(L+12))` for an effective Linnik exponent L. Indeed the Linnik prime is optionally multiplied by `(ℓ^a+1)/(ℓ+1)` for `a∈{5,13}`: Cor. P uses this degree-at-most-12 factor rather than Lemma I's quadratic, to cover both residues of ℓ mod 4. These meet (1) on increasing C. This ends the proof.

## 7. The unpaid step

For (2), a sufficient way to remove *all* excess is to replace the square product by a **reciprocal divisor** `1/a`, `a|x/b`, with `a≡−W mod k`: then `W/a|x` is an actual paid hit. More generally one may use the signed valuation box of `px`. The proof gets no such divisor. At `p=2521,k=11,x=633`, even the full signed box misses: the divisors of `px` give only `1,2,3,4,6 mod 11`, disjoint from their negatives ([z81 CAP_ZERO §3](../z81/CAP_ZERO.md)). [z116 REMDESC §22.4](../z116/REMDESC.md) even programs cap-one packets, full generation and compact launches with no integral payment on any face throughout its forced list. Neither is contradicted: (1) moves the window and still permits excess.

All sampling and averaging for (1) is auxiliary at fixed p. Neither local parity, full coverage with the enlarged digits, nor deleting most of the excess axes is treated as a paid hit. No aggregation of private primes across shifts, induction, signed reflection, near-square assumption, or lower bound on solution counts is used. Even the full-coverage step for q needs `(1+max d_i)^n ≥ (q−1)/2` if all q-squares are demanded from one box. The coefficient 2 in `2U/n` comes from `R²` (step radius times diameter), a factor two against the counting floor `log((q−1)/2)/n` at that q. An escape at fixed n and subpower cap for polynomial-sized q would have to be targeted or change the support with the target. ES remains open.

## 8. Instead spend one large letter, still inside a sublinear window

**Theorem.** For absolute constants `0<γ≤10^(−6), C>0`, at every sufficiently large prime `p≡1 (8)` there are positive integers x,y and a positive rational z with `4/p=1/x+1/y+1/z`, `den z=r²`, `(r,2p)=1`, `rad r | y`, and

    0<k=4x−p≤p^((4−γ)θ),      r=q^e,      log(1+e) ≪ (log log p)^C,        (7)

where `e≥0` is an integer and q is an odd prime nonresidue at p, `q≤p^(θ(1+γ/8))`. We do not require `q≤(log p)^C` here. This is separate from §§2–6. Compare [z85 CAP A](../z85/CAP.md), which at prime input already has prime-power root and polylogarithmic log-cap with shift `p^O(1)`. Compare also [z120 SYNTHETIC P](../z120/SYNTHETIC.md), which works for a *prescribed* sufficiently large prime nonresidue Q, using at most three root primes with shift `Q^O(1)`. Neither exponent is quantified to give a sublinear shift in p in general. Relative to Dirichlet GRH, z85 A already gives a prime-power root with `log(4x−p)≪log log p` on its prime-power construction, so the gain is without GRH.

Here q plays the **opposite** role: it divides x rather than k. A synchronized product now has to realize just one class modulo q. The point of varying q is that a large-sieve **moment at the product length itself** suffices. We do not first restrict all nontrivial character means to a tiny cutoff and then pay the full cost of amplification. The same product length also leaves enough room to arrange `q∥x` without an extra cyclotomic factor.

**Proof.** Notation resets in this section. Take `0<γ≤10^(−6)` at most the constant in z85 Lemma S. On a large dyad `Q<q≤2Q` set `U=log Q`, `X=⌊U^A⌋` for fixed `A>10⁴/γ`. Use Lemma S at X to get a pool of `P≥X^(.5+γ)` primes t in `(X,2X]`, `t≡3 mod 4`, and **one** odd H divisible by 3 with `(t−1)/2 | H` for all of them and `log H ≪ (log X)^C`. Set

    j=⌊(2−γ) U/log(2X)⌋,      h=j−2,       μ(χ)=P^−1 Σ_t χ(t).

Over primes q on this dyad, by the primitive multiplicative large sieve,

    Σ_q Σ_{χ mod q, χ≠1} |μ(χ)|^(2h)
        ≪ Q² h! / P^h ≪ Q^(1−γ).                                     (8)

Indeed every such character is primitive, the ordered h-products have length `(2X)^h<Q²` and squared coefficient sum at most `h! P^h` by unique factorization. The exponent in the power saving uses

    log(P^h/h!) ≥ ((2−γ)(.5+γ−1/A)+o(1)) U > (1+γ) U.

Discard q with inner sum exceeding `Q^(−γ/2)`, at most `O(Q^(1−γ/2))` primes. Write `η(t)=(t/q)` and `σ=−(−1/q)`. On any remaining q, `|μ(η)|=o(1)` since `U/h→∞`. Restrict the pool to `η(t)=σ`, precisely `(q/t)=−1` by reciprocity. Its size `P′=(1/2+o(1))P` and its normalized character means satisfy

    μ′(χ) = (μ(χ)+σ μ(χη))/(1+σ μ(η)),
    Σ_{χ≠1,η} |μ′(χ)|^(2h) ≤ exp(O(h)) Q^(−γ/2) = o(1).

Thus for every `l≥2h`, a product of l independent uniform draws from this restricted pool hits each unit class a mod q with `η(a)=σ^l` with probability `(2+o(1))/(q−1)`, and every class with probability `O(1/q)`. This is direct character inversion; the omitted terms `1,η` contribute exactly two on the compatible coset. The sign filter depends on q but the large-sieved pool in (8) does not.

Now take `l=2j−1`, and let k be the product. For any p with `(q/p)=−1`, `p≡1 mod 8`, one has `η(−p)=σ`, so the hit `k≡−p mod q` has probability `≫1/Q`. Two exclusions still leave a hit:

* A specified pair of equal draws costs `1/P′`, and conditionally on equality and their value the remaining `2j−3≥2h` draws hit the needed class with probability `O(1/q)`. The total loss is `O(j²/(P′ q))=o(1/Q)`.
* Even without excluding repeats, `k≡−p mod q²` costs `o(1/Q)`. Fix the first j draws. The product of the remaining `j−1` is at most `(2X)^(j−1)<Q²<q²` and must lie in one specified class modulo `q²`, so at most one integer works. Its probability is at most `(j−1)!/(P′)^(j−1) ≤ Q^(−1−γ+o(1))=o(1/Q)` by the strict margin in (8), since `j−1=h+1` and `(P/P′)^j=exp(O(j))=Q^o(1)`.

This gives squarefree `k≡3 mod 4` and `q∥x=(p+k)/4`. At every `t|k`, `q^H≡−1 mod t` by Euler's criterion since H is an odd multiple of `(t−1)/2`. With `w=q^H` take `y=px(1+w)/k`, `z=y/w`, so `v_q(y)=1` and `e=(H−1)/2` exactly. This is a linked **prime-power** packet. The shift satisfies `k≤Q^(4−2γ)`.

Finally use the Burgess–Mertens mass argument of §3 with cutoff `p^(θ(1+γ/8))` and `0<4ξ<γ/8`, giving a lower bound `log((1+γ/8)/(1+4ξ))−o(1)>0`. The reciprocal mass of discarded primes summed over dyads starting at a sufficiently large **fixed** threshold `Q₀` is `O(Q₀^(−γ/2))`, smaller than half this lower bound. The discards and threshold are independent of p. If ℓ exceeds `2Q₀`, take a remaining negative prime q on these dyads. Then `(4−2γ)(1+γ/8)<4−γ`, giving (7). Otherwise use z81 P at `q=ℓ`, with `r=ℓ^e`, `e≥0`, bounded cap and bounded shift. This proves the theorem. ∎

The §0 screens still apply: the carrier must have negative sign at p, the choice of odd length supplies a class mod 4, not a prescribed mod-8 lift, and neither a composite nor an integral restricted-line target is asserted. For a direct payment using just the one copy of q one would need `k|q+1`, not `k|q^H+1`. In fact here `k=Q^(4−2γ+o(1))` in the dyadic construction, so this direct replacement is impossible. A true cap-zero argument would have to change the ratio or refit the window.
