# CUSP — position at the small direct level

## §0

Result (§§1–4): At every sufficiently large hard prime p, `L=log p, w=log L`, mass comparison transfers deletions of §4's c-local events of independent probability `≤L^−δ` (fixed `δ>0`, uniformly in g) to the linked [DILATE](../z131/DILATE.md) triples. No equidistribution on those triples, no k-dependent test or arbitrary sparse c-set. (3) counts distinct (level, gcd, debt) triples, not that many distinct debts. Only the opening lift is proved to minimize.

Label: PROVED internally. The position count (4) is unconditional, relative to Gauss reduction, Weil–Estermann and Erdős–Turán. For (5) use Littlewood's bound under Dirichlet GRH (external Lean verification reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed; deductions not formalized); GRH prime-character bounds enter §3's t supply as in [MESH §2](../z131/MESH.md), FLIP's profile/rank inputs and §4's example. Also Mertens, CRT, reciprocity, Hensel, [CHARGE](../z129/CHARGE.md) §3, DILATE §2's interface and transfer template, [COVER](../z131/COVER.md) §1 and [FLIP](../z131/FLIP.md) §§2–4. The variants of FLIP §§2.1,3.1,3.2 in §3 are adaptations here, not quoted results; only their accounting and interfaces were reviewed.

Result (§§5–7): At `≫X exp(−O_A(w²))` distinct levels `k≍X=p^.05`, a whole-debt drop from an unrestricted minimum reaches a **restricted** minimum of scale `X L^(−A±ε)` for fixed `0<ε<A`, over `x/G≤p^δ` only. This is **not** a drop between unrestricted minima. Outside the restriction the minimum could be much smaller, even 1, without covering b. Label: PROVED internally relative to (4), PNT, CRT, Mertens, Hensel, reciprocity, dimension-three lower and upper fundamental lemma, Bonferroni, GRH prime-character bounds (including sign projections of conductor dividing `4pQ`) and `L(1,χ_T)≪log log(4B)` under GRH in (15). Use CHARGE §3 with `b⁸≤p^{.4+16ρ}`, COVER §1 only at `ρ_COVER=A/log 2, γ=A−ε/2`, and a fresh twentieth-derivative calculation (11) via 18 van der Corput differences, second-derivative test and Erdős–Turán.

Extension (§8): With `a=.05, e_R≥L^−.005` on the growing-length path of [STABLE](STABLE.md) §§1–4,8–9 (`e18693398`), at `≥K^{1−o(1)}` selected terminal levels `K<k≤2K` a further whole-debt drop attains a minimum of scale `K·2^{−(1+o(1))L^.80}` over `x/G≤P=X_R p^(10^−12)`. The intervening full-credit lifts are not minima. A Type I companion has the same scale only with `G≤P` **and** `d≤p^ξ`; it cannot cover b. For `G≤P` alone we get only `2u>Z_−`. Smaller debts remain possible at `P<G<x/P` or `G≤P, d>p^ξ`. Label: PROVED internally relative to those STABLE inputs including its uniform mean-value argument and sieve, the §8.1 grouped-switch lemma (Parseval), (11) rederived in §8.3's new window, (14) and (4) for general positive determinants.

Separate unrestricted result (§9): At `K=p^.8`, `K^{1−o(1)}` distinct levels have unrestricted minimum `k·2^{−(1+o(1))L/w²}`, with that many distinct values, and credit an old prime debt within an absolute factor of the new minimum. The decrease is **only from an artificially long representative** at `t≍L¹²`, not from a STABLE arrival. Relative to the old minimum `≤t`, both level and minimum **rise by a power**. Label: PROVED internally relative to Dirichlet GRH for the polylogarithmic prime supplies and the r-prime progressions through sieve level `p^.1`, dimension-one and -three sieves, Mertens, PNT, CRT, Hensel, reciprocity and the internal §8.1 lemma.

§10: Assessment for the scale comparison. Its optional coarse count is CONDITIONAL on OAI26 truncated Vojta Thm A (`K=ℚ, r=1`) via Hu's unrefereed deduction `f₃(4,n)≪_ε n^ε` ([z108 HU](../z108/HU.md) §0; STATUS §1B), not used elsewhere.

Scope: Fixed p, not payment or ES. The progression is `k≡−p mod 4g` in (1), `k≡−p mod 4B` in §§5–9 (refined modulo `4Bt` in §9), **not** [SMOOTH](../z132/SMOOTH.md) (Q) or [QUADRATIC](../z132/QUADRATIC.md) (A)/(B). No GLN spectral claim used. No effective onset or priority claim. Assessment: numerically vacuous; already `p^ρ>10` for §6 needs `log p>2.3·10¹²`, and `δ<ρ`.

Review: Internal hostile cross-lab Opus, all **ACCEPT-WITH-FIXES**. Author pins precede links to the review reports and their commits.

* `7c57852c3`: [A](../../data/z133/xreview/REVIEW_CUSP_OPUS.md) `55c5f41a6`, §§1–4 including (4)–(7), §3 accounting at cited interfaces, screens and toy replays of the lock, form correspondence, roots and truncation. No reproof of FLIP, COVER, CHARGE or §3's adapted discrepancy.
* `656175cea`: [B](../../data/z133/xreview/REVIEW_CUSP_OPUSB.md) `14531ad27` and [C](../../data/z133/xreview/REVIEW_CUSP_OPUSC.md) `d49e3ed2f`, §§5–7, CHARGE/COVER hypotheses, exponent, sieve, rank and (14)–(15) checks; C also rechecked (4)'s error budget. Both replayed toy counts. B identified and replayed the missing Euler factors in (15); C read the induced character implicitly. Corrected below.
* `454ed1ff6`: [D](../../data/z133/xreview/REVIEW_CUSP_OPUSD.md) `e9619b7a4` and [E](../../data/z133/xreview/REVIEW_CUSP_OPUSE.md) `1a9c6f7a3`, §8 line by line, including grouped switches, exponents, deletions and STABLE interfaces at `6a5185798`/`dab8415db`; arithmetic and exponent replays, E also even/nonsquarefree form examples. For STABLE (16)–(17) themselves see [its E](../../data/z133/xreview/REVIEW_STABLE_OPUSE.md) `7b49926e9` and [F](../../data/z133/xreview/REVIEW_STABLE_OPUSF.md) `6834976fb` at `88a5d4474`, and STABLE §0 for the repaired recurrence.
* `fd68eedff`: [F](../../data/z133/xreview/REVIEW_CUSP_OPUSF.md) `669765666`, §9 and the §8.1 dependency, including the three cases, prime supply, fixed-reserve rank, sieve constants' dependence, position and multiplicity; toy enumeration on 335 levels.
* `ebe148705`: [G](../../data/z133/xreview/REVIEW_CUSP_OPUSG.md) `5c3bc2010`, §10 and its §0 edits, arithmetic, budget and cited interfaces, with exact identity and height checks. Not Young or Hu/OAI26 themselves.

No independent proof of the external inputs, asymptotic-scale computation, formalization or priority audit. Subsequent edits including these fixes not separately re-audited. Sibling notes and reviews checked for presence at `d9b39f12d`.

Triage: NULL (partial transfers and constructed-level minima, including the unrestricted count in §9).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No split launch t of class 3 mod 4 at an odd unit square; (1) requires `(p/g)=−1`. The negative p-signs at `q_*` and the reserve primes in §§5–8 are also unavailable.|
|F2 numerator eight|The square coefficient 4 and `4x=p+k` are used; no extra even factor or prediction at 131,241.|
|F3 composites|Primality in gcd and sign arguments. No prediction at 4545.|
|F4 restricted|Not an integral solution, let alone ★, López or II₁ at 409,2521,3361.|

All sampling, also near squares, fixes p. The large population does not count integral completions. The moving class is retained but its modulus is subpower and the remaining debt is power-sized.

## 1. Interface and switch

Fix a prime p in the six Mordell classes. At `0<k<p, k≡3 mod 4`, set `x=(p+k)/4`. Take positive integers `G|x, u`, with `k|T+4Gu²` for `T=1` (I) or `T=p` (II), and put `d=(u,x/G)`; credit is `Gd`, debt `u/d`. Write

    L=log p,   w=log L,   X=p^.05,   Y=X L^(−γ),   0<γ<log 2 fixed,
    𝓜=[L²⁰,exp(L/exp(w^.98))] on primes,
    𝒢={squarefree g supported on 𝓜, ω(g)≤100w}.

Use the following ambient family, counting each triple just once:

    X<k≤2X,  g∈𝒢,  Y<c≤2Y,   k≡−p mod 4g,    k|1+g c².            (1)

Every triple in (1) requires the Jacobi symbol `(p/g)=−1`. Indeed `−g` is a unit square modulo k, and `k≡3 mod 4` gives `1=(−g/k)=−(g/k)=−(−k/g)=−(p/g)` by reciprocity.

**Before any averaging**, take a positive b with `b|x`. Set `G=x/g`, `u=g c`. Then `p+4Gu²≡p(1+g c²) mod k`. The gcd is exactly g. This is the DILATE row with `α=1`: Type II, credit x covering b, debt **exactly c**. The enormous coefficient is essential here. We keep no old denominator and require no nested credits beyond the numerically trivial initial credit 1.

Call a triple *linked* if there are `X<b<2X` and a prime `t∈(L⁸,L¹⁶]`, `t≡3 mod 8`, with

    k=4b⌈p/(4b)⌉−p,   t|p+4b²,    (b,(t+1)/4)=1.                    (2)

Then b is the unrestricted minimum at `k₀=(p+4b²)/t`, attained only in II by `G=1,u=b`, credit 1. Indeed `t x₀=p(t+1)/4+b²` gives the gcd and [CHARGE §3](../z129/CHARGE.md) (2) applies with `R=b², W=b, x₀/k₀=L^{O(1)}`, both left sides `≤p^{.4+o(1)}`. Both levels are direct; `c<b` eventually. All triples in this note are **unpaid lifts**, meaning debt >1, not assertions about solubility of the denominator by other lifts.

**Theorem.** For all sufficiently large such p,

    Y L^{1−o(1)}  ≤  #linked  ≤  #(1)  ≤  Y L^{1+o(1)}.              (3)

The `o(1)` in a lower bound means any fixed positive loss in the exponent, with threshold depending on it. For fixed g the position test in §2 allows simultaneous progressions in k and c of subpower modulus. In particular one may delete a local event of cost `L^{−δ}` for any fixed `δ>0`, in the precise senses below, and retain the lower bound. No claim that every sparse **arbitrary** c-set can be deleted. At each c there are only `p^{o(1)}` possible pairs k,g by (1) and the elementary divisor bound, so one gets `X^{1−o(1)}` distinct c but this last argument alone does not save log powers.

## 2. A position count at discriminant −4g

We use Hooley's method for the equidistribution of roots of quadratic congruences (binary reduction and incomplete Kloosterman sums). The progression and error bookkeeping is given here; no novelty is claimed for (4).

Fix odd squarefree `g=X^{o(1)}`. Take any interval of k in `(X,2X]`, any k-class modulo `K=X^{o(1)}`, imposing also `(k,gM)=1`, and any `a mod M`, `M=X^{o(1)}`. Write `ρ_g(k)=#{c mod k:1+gc²≡0 mod k}`. In this section ρ is not SMOOTH's large-discriminant root count. For any interval I of length `|I|` inside `[0,2X]`, uniformly over these choices,

    ∑_k #{c∈I : c≡a mod M, k|1+g c²}
       = |I|/M · ∑_k ρ_g(k)/k + O(X^.995).                            (4)

There is no primality requirement or sieve for k. In fact (4) has the following extension when **only** `(k,g)=1` is imposed. Put `m=(k,M)`. Replace `ρ_g(k)` on the right by `m · #{c mod k: k|1+g c², c≡a mod m}`. This factor is important for shared digits.

**Proof.** Each term on the left corresponds to a positive integral Gram matrix

    [ k    gc ]
    [ gc   g h],       k h=1+g c².

Take one reduced matrix F per proper class of integral positive symmetric matrices of determinant g. There are `g^{O(1)}` choices with entries `O(g)` by ordinary binary reduction. The off-diagonal entry represents **half** the middle coefficient. Write the matrix as `(W,Z)ᵀ F (W,Z)` for integral columns with `det(W,Z)=1`, dividing by the finite proper automorphism count of F. Conversely if `k=Wᵀ F W` is a unit at g, prescribing `B=Wᵀ F Z≡ga mod D`, `D=gM`, ensures the lower right entry is divisible by g, and `c=B/g` has exactly the required class. For each primitive W, Z varies by `Z→Z+jW`, so B varies by `B→B+jk`. In a fundamental period `B mod k` the classes with their automorphism weights count each root `c mod k` exactly once: multiplication by g permutes residues modulo k and any representative `B=gc` gives the indicated matrix. Thus there are m classes of Z modulo D for a W with compatible c-digit modulo m and none otherwise. For each allowed class the continuous interval count is `g|I|/(Dk)`, giving the main term including the stated extension. We verify the error rather than summing endpoint errors.

Write `W=(r,s), Z=(u′,v)`. We have `|r|,|s|≤X^{1/2+o(1)}` by the eigenvalue bounds on F. Use `r>0` and double by simultaneous sign, dropping `|r|<X^.48` at cost `O(X^{.98+o(1)})` in both counts (per W the cost is `X^{o(1)}`). Put `n=lcm(K,D)` and factor `r=r₀ r₁` with `r₀` supported on primes of n and `(r₁,n)=1`. Drop `r₀>X^.02` at cost `O(X^{.99+o(1)})`: indeed

    ∑_{j>X^.02, rad j|n} 1/j ≤ X^−.01 ∏_{l|n prime}(1−l^−.5)⁻¹
                                 ≤ X^{−.01+o(1)}.

For fixed retained r take a class of s modulo `n r₀`. Retain only classes primitive together with r at primes of n; all restrictions modulo n on W are fixed. Fix a class `(u₀′,v₀)` modulo D satisfying `r v₀−s u₀′≡1 mod D` and the B prescription. For `(s,r₁)=1` there is exactly one u′ modulo `Dr` giving this Z-class: solve

    u′≡u₀′ mod D,     su′≡rv₀−1 mod Dr,

using `v=(1+su′)/r`. In the first congruence write `u′=u₀′+D j`; the second determines j modulo r since `(s,r)=1`. Modulo `D r₀` the answer u′ is fixed by the s-class. Modulo `r₁` it is `−s⁻¹`.

On these s, the circle coordinate `u′/(Dr)` is equidistributed with a power error. More precisely per r, s-class and Z-class and any subinterval of s, the exponential sum at `1≤j≤X^.04` is

    ≪ X^{o(1)} (1+X^.5/(n r₀ r₁)) r₁^.5 (j,r₁)^.5
    ≤ X^{.29+o(1)}.

Indeed CRT gives a fixed phase times `e(−j (D r₀)⁻¹ s⁻¹/r₁)` (inverses modulo `r₁`); complete the invertible-step progression in s, using the ordinary Weil–Estermann Kloosterman bound and the log cost of interval completion. Erdős–Turán therefore gives absolute error `O(X^{.29+o(1)}+X^−.04 · #s)` for intervals on the circle. Signed s and endpoint choices cause no change. Here `#s` counts just the eligible s in that subinterval.

The coordinate actually needed is

    B/(Dk)=u′/(Dr)+(F W)₂/(Dkr).

The last term is `O(X^{−.98+o(1)})`. Split k into `O(X^.02)` intervals of relative width `≤X^−.02`, costing at most two s-intervals each. Replace the endpoints `gI/(Dk)` on each by fixed endpoints with error `O(X^−.02)` and sandwich the count, including the last term above. The integer translates correspond exactly to all lifts `Z+jDW`. The interval can wrap; complete turns give their exact length, leaving only endpoint arcs. The aggregate length error and the `#s` part of the discrepancy contribute `O(X^{.98+o(1)})`. The other errors sum to at most `X^{.5+.02+.02+.29+o(1)}` over r, classes (`r₀≤X^.02`), k intervals and forms. This proves (4). ∎

**General determinant.** Both versions of (4) hold for every positive `g=X^{o(1)}`, including even and nonsquarefree g, with `(k,g)=1`. We reduced integral symmetric matrices of determinant g without a primitivity restriction on the associated quadratic form. The congruence and the bijection need only that k is a unit at g. This is the extension used in §8.4; it does not assert (5) for arbitrary g.

**Main-term cost for (1).** Uniformly in g from `𝒢`, and positive `d=X^{o(1)}` coprime to `4g`,

    ∑_{X<k≤2X, k≡−p mod 4g, d|k} ρ_g(k) ≪ X L^{o(1)} 2^{ω(d)}/(gd).   (5)

Indeed `ρ_g(dj)≤2^{ω(d)} ρ_g(j)` for odd j prime to g by lifting. Write `χ=(−4g/·)` (Kronecker character modulo `4g`); on odd j coprime to g we have `ρ_g(j)≤∑_{l|j}χ(l)` by Euler factors. Count j in the resulting unit class modulo `4g` by the Dirichlet hyperbola: each half has a harmonic sum of χ through `√Z` and error `O(√Z)` for an endpoint `Z≍X/d`. For the half with the smaller cofactor use `χ(j/l)=χ(j)χ(l)` and χ(j) fixed on the class; the square overlap on the hyperbola can simply be bounded by `O(Z/(4g)+√Z)`. Only units l enter, automatic in the character sum. The harmonic sum is `L^{o(1)}`: periodicity gives the value at 1 up to `O(g/√Z)`; use the classical GRH upper bound `≪log log(3g)` for primitive characters, with imprimitive factors at 2 bounded. This proves (5), using differences at the two endpoints.

Since `∑_{g∈𝒢} 1/g ≤ ∏_{r∈𝓜}(1+1/r)≤L^{1+o(1)}`, (4),(5) give the ambient upper bound (3). There are `p^{o(1)}` possible g, so summing the errors is harmless. For a fixed progression `c≡a mod M` with `M=X^{o(1)}` the same proof, grouping by `m=(k,M)` and using (5) with `d=m`, gives an upper bound

    Y L^{1+o(1)} / M · ∑_{m|M} 2^{ω(m)}.                              (6)

For example the extra factor is `L^{o(1)}` for products of `o(w)` distinct primes. No averaging of a or of the large prime p has been used.

## 3. Paying for the switch with actual locked starts

Fix `ε>0` sufficiently small in terms of γ. The lower bound below loses `O(ε)` in the log exponent; ε can be arbitrarily small. Let `b∈(X,2X)`, `V=⌈p/(4b)⌉` and `k=4bV−p` throughout this section.

**Initial levels.** A proportion `≫w^−2` of b gives (2) with `X<k≤2X`. Indeed take `X<b<1.5X` and `1−{p/(4b)}∈(.25,.27)`; these suffice for the k interval. Use primes t as in (2) split for `−p`. By the GRH log-weighted prime-character estimate as in [MESH §2](../z131/MESH.md), their reciprocal sum is bounded above and below by positive constants (project the class modulo 8 and the independent sign ramified at p). At each t choose one root class for b. Among the integers in the b interval, adding the coprimality in (2) and the fractional-part restriction gives density `≫1/(tw)` since `φ((t+1)/4)/((t+1)/4)≫1/w` by Mertens. This uses precisely the progression discrepancy proof of [FLIP §2.1](../z131/FLIP.md): on one class modulo `t(t+1)/4≤L³²` take frequency on `p/(4b)` itself, i.e. omit its additional division by the modulus. Both the interval length and derivative-size exponents there are unchanged and the power saving absorbs all classes and t. Two distinct t cost `O(1/(tt′))` by retaining just their orientation classes. Cauchy–Schwarz proves the proportion.

**Good b and cost of repetitions.** Use the smaller fixed-width band `𝓜₀=[L²⁰,exp(L^{1−η})]` contained in 𝓜 eventually. Take `η>0` sufficiently small in terms of ε and FLIP, then sufficiently many fixed equal blocks as in FLIP. Outside `O(X L^−δ)` b for some `δ>0`, we have:

* For each block of width h, the counts of distinct prime factors of x and k are respectively `(2+O(ε))hw` and `(1+O(ε))hw` (one can take error `εhw`); no such prime divides x or k twice.
* The binary sign columns of these primes of x span all rows at the **distinct prime factors of k**, including those outside the band.
* `#{b′∈(X,2X): b′|x} ≤ L^{2 log 2−1+O(ε)}`.

Here are details on the use and precision of FLIP. Take its `B=1`; our Y always denotes the debt scale in §1, not a local variable from that reference. For the first assertion use the arc law for `(b,V)` in §§2.1–2.2, or its profile bound (3) and tail estimate; square costs are `O(∑_{r≥L²⁰}r^−2)` plus power-small errors. For the second, apply (8),(9) there on these typical profiles, with the original fixed slacks of those inequalities. The suffix loss Ψ is zero since `(2−ε)log 2>1` in every block. The exponent E is `≥(1−η)(1−2ε) log 2`, so we have room even after summing the profiles. The exceptional b removed in §§2–3 there cost a fixed log power; no arrival weight is needed here.

For the last assertion the fixed slack `.003` of FLIP (5) is **not** enough for (3). Use instead §3.1 (6) at fixed integer moment order `q>1000/ε` and `h<ε`, with the full binary subsets of the x-hits. The maximum number of those products in a dyad is `≤L^{Δ_x+2ε}` except at mass `O(L^−50)` by Markov on that moment (`200/q<ε/2` and there are `L^{o(1)}` profiles). Here `Δ_x≤2 log 2−1+ε` by the first assertion. For the part U of x outside `𝓜₀`, use the block argument of FLIP §3.2 at fixed moment order `q′>100/ε`. In detail, pack the prime factors with multiplicity up to `p^{σ/8}` greedily into blocks of product `≤p^{σ/3}`; all finished blocks before the last exceed `p^{σ/8}`. The boundedly many larger primes cost a constant. Thus

    τ(U)^{q′} ≪ ∑_{d|U, d≤p^{σ/3}} τ(d)^{C q′},

with `σ=10^−14, C=⌈100/σ⌉`. By the same reciprocal arc estimate the probability for a d supported outside the band is `≤τ(d)/d+O(d²p^{−10^−10})`, counting `d|bV` via divisors of d. The errors sum to a power saving; the Euler product for the main bound is `≤L^{2^{Cq′+1}η+o(1)}` by Mertens. Choose η small enough that the exponent is below one. Markov gives `τ(U)≤L^ε` off mass `O(L^−50)`. Each such divisor only translates the dyad for the inside divisors. This proves the assertions with arbitrarily small slack in the **unweighted** count.

**Mass at one k.** Write `a₁=ω_{𝓜₀}(x)`. For each remaining k there are exactly `2^{a₁−ω(k)}` squarefree products g of the indicated factors of x such that `−g` is a unit square at k, by full rank and prime-power lifting. Each has `2^{ω(k)}` root classes c modulo k. Each g belongs to 𝒢.

Choose fixed ρ₁ with `γ<ρ₁ log 2<γ+ε`, and `γ′∈(γ,ρ₁ log 2)`. For small enough η and ε there are at least `m₁=⌊ρ₁w⌋` primes in `𝓜₀` dividing k exactly once. Outside a further `O(XL^−2)` b we can vary the orientations at just m₁ of these primes to meet every arc of length `L^{−γ′}` in the c/k circle, **whatever** the other orientations. Indeed this is [DILATE §2](../z131/DILATE.md)'s transfer: specify the product J of the m₁ primes and write `g=g₁g₂` with `g₁|b,g₂|V`. Under the uniform `(b,V)` law modulo `gJ²` the cost of the prescribed divisibilities and exact first powers on k is `≤1/(gJ)`. Given them, `k/r mod r` for `r|J` are independent uniform units by the bijection `V↦4bV−p` at `r²` for fixed unit b. The CRT switches are the shifts `[2z_r (k/r)⁻¹]_r/r` for local roots `1+g z_r²≡0 mod r`; if any are absent g is irrelevant. Apply [COVER §1](../z131/COVER.md) on the nonzero grids with `C=19`, allowed since `ρ₁<1`. It gives failure `O(L^−10)` uniformly in the translate. Sum over g and J using `∏_{r∈𝓜₀}(1+1/r)^3≤L^{3+o(1)}`; the arc law errors are power-small even after all `p^{o(1)}` choices and classes. Only the m₁ orientations are used in each cover. The `.60` in the cited application came from a different arrival supply, not the grid lemma.

Since `Y/k≥L^−γ/2` and `2Y<k`, at each g this leaves `≥2^{ω(k)−m₁}` different c, by fixing the other orientations arbitrarily. Thus each good k contributes `≥2^{a₁−m₁}≥L^{2 log 2−γ−O(ε)}` triples. The initial supply and b-per-k bound give `≥X L^{1−2 log 2−O(ε)−o(1)}` distinct such k. Multiplying proves (3). The repeated states have thereby been charged in the same counting measure used for the upper bound.

## 4. Local profiles on the new debt

Here is a concrete deletion rule. For each g separately, mark at most three classes of c at each `r∈𝓜`, recording the class on a hit. Suppose the primes at which a marked class also satisfies `1+gc²≡0 mod r` number `O(L²)` uniformly in g. Let `E_g` be **any** Boolean event on the record. It may depend on p and g. Write `π_g` for its probability on independent uniform c-digits. Among (1) its count is

    ∑_{g∈𝒢} π_g  Y ∑_{k} ρ_g(k)/k + O(Y L^−10),                      (7)

where the inner k sum is just over the interval and class in (1). In particular if all `π_g≤L^−δ` for a fixed δ>0, the event is negligible **even on the linked triples** by (3). This does not claim an asymptotic there.

**Proof.** First use the following model of mass `Yρ_g(k)/k` per k: sample a uniform root mod k, use its digits at `r|k` and independent uniform digits elsewhere. For any specified list of hits, (4) with its shared-digit extension gives exactly the model main term by CRT, at error `O(X^.995)`. This includes the empty list.

At a given g discard k sharing any of the exceptional primes in the hypothesis with the marks. Their model mass is `≪ Y L^{o(1)}/g · O(L²/L²⁰)` by (5), and the actual count satisfies the same upper bound plus power-small total error by (4) with that k restriction. On the remainder, marks at `r|k` cannot occur. Above we can equally work on **all** k by first suppressing the exceptional cases as follows: replace the marks at an exceptional r by the same marks with the additional condition `r∤k`, in both actual and model counts. Apply (4) with the resulting k conditions by congruence splitting on just the primes of the tested list. Each list of `O(w)` hits costs `X^{o(1)}` classes and all choices of lists up to any fixed multiple of w cost `X^{o(1)}` as well. This modification avoids expanding all the exceptional k exclusions together.

Expand a bounded Boolean event by subset inversion through degrees `<T=⌈1000w⌉`. With H the number of hits, the coefficients at size i have modulus `≤2^i`; truncation is exact below H=T and otherwise the error is at most `(1+3^T) binom(H,T)`, by counting sublists of each T-subset. The model T-subset expectation per k is at most `(4w)^T/T!` by Mertens since the modified model is independent with some marks suppressed. The actual T-subset sum transfers to it by the same list estimate. Even after multiplying by `1+3^T` both errors fit (7), using (3)'s ambient upper bound or (5) for the model. Finally in this model suppression changes the independent probability at any k by `≤3∑_{r|k,r∈𝓜}1/r≪L^−19`. Restoring the exceptional cases proves (7). ∎

For example mark `c≡0` and `c²+4pf≡0` for one `1≤f≤L` chosen per g; exceptions divide `1−4pfg`, nonzero and of log size `O(L)`. In any fixed finite partition in `(log log r)/w` the count of distinct hits for each polynomial separately is within `εw` of its block width times w on all but a negligible share of linked triples, for every fixed ε>0. Indeed the means have this normalization up to `o(w)` by Mertens and the GRH weighted prime bound for the nonprincipal twist ramified at p (partial summation from `L²⁰`); ordinary exponential moments of independent indicators give `L^−δ` tails for some `δ(ε)>0`. The same conclusion holds simultaneously for `L^{o(1)}` such keys by union. This uses the small direct level in (1), not the `Pq=4bs−1` condition of [QUADRATIC §1](../z132/QUADRATIC.md).

## 5. A log-scale minimum, allowing **all** large coefficients

The next application uses the actual position estimate to control competitors, not just the multiplicity or a profile. Its family differs from §1's and from the long representatives in [STABLE](STABLE.md). Use the same `p,L,w,X` and direct conventions but not (1)–(2). The marker idea comes from [SEAM](../z132/SEAM.md) §§2–4. Here we retain **both** the markers and the complementary roughness in the position count. A loss of even one fixed log power there would spoil arbitrary precision in the exponent.

**Theorem.** There are absolute `ρ,δ>0` such that, for every fixed `A>0, 0<ε<A` and sufficiently large hard prime p, there are `≫X exp(−O_A(w²))` distinct direct levels `X<k≤2X` with these properties:

* For some `X p^ρ<b≤X p^{2ρ}`, b is the unrestricted minimum debt at `k₀=(p+4b²)/t` for a prime `t∈(L⁸,L¹⁶]`, attained only by `G=1,u=b` in Type II with credit 1. We have `k=4b⌈p/(4b)⌉−p`, `x=b V`.
* At k minimize over **both types, all credits and all lifts**, subject only to `x/G≤p^δ`. The minimum h satisfies

      X L^(−A−ε) < h ≤ X L^(−A+ε).                                    (8)

  Every lift in this range of coefficients is Type II and covers b in its credit; in particular this is a strict whole-debt transfer **at every such minimizer**. The upper endpoint can even be attained as an upper bound by a full-credit lift. Thus (8) holds separately for that further restricted minimum too.

* The lower bound remains true for **every** direct Type I lift with `G≤p^δ` and `(u,x/G)=1`, after replacing the lower endpoint in (8) by half that endpoint. Indeed `G|x` and `G≤p^δ` imply `G|B` by (10)'s roughness. Such a lift of debt z gives the full-credit II test `k|1+G (2z)²`, among the rivals of §7 with `(d,e)=(G,1)`. No claim for unrestricted debts in I or II.

In particular the price of moving to this small discriminant is a real coefficient restriction: the theorem does **not** minimize even over all full-credit lifts with arbitrary gcd. The second level is far below the initial level. The quantity compared with h in (8) is the new level size, not b. The free exponent A is fixed before p; it cannot be chosen to make the right side bounded.

**Arithmetic.** Write `x=G d e, u=d z, (z,e)=1`. Multiplying by e as in DILATE §1 shows that the direct lift condition is exactly

    II: k|e+d z²,          I: k|e+p d z².                               (9)

All divisors of x are units at k. We construct fixed odd squarefree products Q and B and use

    Q|k,       x=B b v,       V=Bv,        b,v,k/Q rough through p^δ.   (10)

Rough means no prime divisor at most the cutoff. Roughness of b and v alone forces every `de=x/G≤p^δ` to divide B, so `Gd=x/e` covers b. Conversely `B≤p^δ` below ensures **all** `de|B` are in range for the comparison; dropping `(z,e)=1` only increases the count of rivals.

Put `C=100+10A`, `J=2C`. Choose `m=⌊A w/log 2⌋` primes q in `(L^C,2L^C]`, `q≡3 mod 4, (p/q)=1`, and one further prime `q_*` there, `q_*≡1 mod 4, (p/q_*)=−1`. Let Q be their product. The extra `(p/q)=1` is harmless here and keeps the sign prescriptions common to §8. Choose distinct primes for B in `(L^J,2L^J]` as follows:

* one prime `r₀` negative in Legendre sign at every q and positive at `q_*`;
* `n=⌈√w⌉` reserve primes r positive at every prime of Q and with `(p/r)=−1`.

These choices exist by the GRH log-weighted prime bound and PNT. For B expand the projectors, with log main term `≫L^J/2^{m+2}` versus error `O(L^{J/2+2})` since the conductor divides `4pQ` and every nonempty twist is nonprincipal by the separate ramified primes. Here `log(BQ)=O_A(w²)`. At `q_*` every `de|B` is a square, excluding I in (9). At Q the candidate `d=g,e=1` passes the II sign test for every g consisting of `r₀` times a product of the reserve primes. For `k/Q` we arrange full reserve rank below.

## 6. Supplying the marked level

Take `ρ=10^−12`. Take δ sufficiently small in terms of ρ that the dimension-three lower fundamental lemma at level `p^ρ` and cutoff `p^δ` gives at least half the sieve main term. All constants in this section may also depend on these absolute choices.

**Reciprocal count.** Use disjoint dyads `D<b≤2D` wholly in `(X p^ρ,X p^{2ρ}]`; there are `≍L` such dyads in a doubling sequence. For each `a,j≤p^{3ρ}` and one pair of classes of b modulo a and v modulo j, the count

    X<k=4B b v−p≤2X

in the dyad is

    X log 2/(4B a j) + O((D/a)p^(−100ρ) + X/(B D)).                   (11)

Indeed difference the two floors for v. The harmonic sum over b gives the displayed main term and second error term. In either endpoint fractional part the phase before a constant translation is `(p+iX)/(4B j b)` for `i=1,2`. For frequencies `1≤u≤p^{200ρ}`, the size `F=u(p+iX)/(4B j D)` has `18.99<log F/log N<19.01` for `N=D/a`. As in FLIP §2.1 the twentieth derivative in the progression index has constant sign and magnitude comparable to `F N^−20`. After 18 positive-shift differences through `N^.01`, the second derivative has size comparable to this times the product of the shifts, between `N^−1.02` and `N^−.80` for large p. The second-derivative test and 18 iterations of the normalized van der Corput inequality save at least `N^{.01/2^{18}}` up to constants, greater than `p^{1000ρ}`. Erdős–Turán then gives discrepancy `O(p^{−100ρ})`, as needed. In particular v is unique if present, and `Bv=⌈p/(4b)⌉` since `2X<4b`.

**Launch and sieve.** Take primes t as in (2) split for `−p`, with reciprocal sum `≍1` as in §3. For each choose one root class for b and impose `t∤v k` to handle the roughness test at t separately. These conditions are disjoint in prime support from B and Q. In addition require `Q|k`, with exponent one at each prime of Q, and the roughness in (10). For each t the count in this dyad is

    ≫ X/(B Q t L³).                                                  (12)

Indeed, modulo Q take b a unit and solve for v, costing `φ(Q)/Q²≍1/Q`. The restriction at t costs `≍1/t`, since at most two v-classes are forbidden. For each other prime `l≤p^δ`, the excluded density for `l|b v (k/Q)` under the Q conditions is

    3/l−2/l²  for l∤2BQ,    2/l−1/l² for l|2B,    1/l for l|Q.

The last entry imposes exponent one by excluding the unique bad second digit of v for each lift of the b digit. CRT multiplies the local densities. For a squarefree sieve divisor `s≤p^ρ` all tests are on two variables modulo `t Q² s≤p^{ρ+o(1)}`; even using all such pairs of classes and summing over s, (11)'s errors total at most

    p^{3ρ+o(1)}(D p^(−100ρ)+X/(BD)),

negligible against (12). The excluded densities are less than one including at 2 and 3. Mertens and the dimension-three lower sieve give (12). With two distinct t the same count is `≪X/(B Q t t′ L³)` by the upper sieve with both local conditions and the same error argument; the local product is `≍L^−3` since the changing primes dividing `t t′ B Q` have bounded total reciprocal mass. Cauchy, using also the one-t upper bound, gives `≫X/(B Q L³)` distinct b per dyad with at least one t. For these b the roughness supplies `(b,(t+1)/4)=1`. Thus the launch level is direct and the same CHARGE §3 lock as in §1 applies, since `b⁸≤p^{.4+16ρ}` and `x₀/k₀=L^{O(1)}`.

Summing the dyads recovers a factor L. At any one k, b divides `x/B=b v`, with at most `2^{1/δ}` choices by roughness. Hence we have at least

    ≫ X/(B Q L²)                                                      (13)

**distinct k**. Keeping the same dyad for b and k in this construction would not recover the extra L.

**Rank.** Write `N=k/Q`. Full rank of the reserve columns `(r/l)` at the distinct prime divisors l of N fails at `o(X/(B Q L²))` of these levels. Indeed by reciprocity `(r/k)=(p/r)=−1` for the reserves, and `(r/Q)=1`; thus a nonempty squarefree divisor H annihilating all the columns cannot be N. Put `f=min(H,N/H)`. Then `p^δ<f≤√(2X/Q)`, and `(r/f)` is either +1 for all n reserves, or −1 for all of them. No coprimality of H and its complement is needed.

On one dyad `U<f≤2U`, enlarge the range for `z=N/f` to `1≤z≤2X/(QU)`. We require `Q f z≡−p mod 4B`; of the pairs of classes modulo `4B`, at most `O(B 2^−n)` are possible by reciprocity on f at the reserve primes, with z then determined. Both interval lengths exceed `p^{δ/2}`. Besides these classes, f,z and `(p+Qfz)/(4B)` must be rough. Impose this only up to `Z=exp(L/w²)`, skipping primes of `2B Q`. At each other prime the excluded density is `3/l−2/l²`. Upper Bonferroni through an even order just above `100w` costs at most `O(w⁶/L³)` of the class-pair volume: the first omission in the independent model is at most `(4w)^j/j!` at that order j, and Mertens gives the displayed product bound. All moduli, terms and residue-pair counts are `p^{o(1)}` against the two power lengths, so rounding adds a power-small relative error. Thus even after `O(L)` dyads the count is

    ≪ X w⁶ 2^−n/(B Q L²) = o(X/(B Q L²)).

This explains why we can keep the number of reserve letters **sublinear** in w. Dropping roughness in this deletion could require enough extra letters to affect the later position count.

**Attaining the upper endpoint of (8).** For surviving k choose g as above by full rank on N to make `−g` a square at all prime divisors of k, then lift. At fixed g and fixed choices of orientations away from the m primes q, the CRT switches on those m primes have the form in §3 with `z_q` a root of `1+g z_q²≡0 mod q`. On the digits of b,v modulo `Q²`, conditional just on the exact first powers in k, these shifts are independent uniform nonzero grids: `k/q mod q` is an invertible affine function of v's second digit given b. Apply COVER §1 with `m=⌊(A/log 2)w⌋` and arc exponent `A−ε/2`. Its grid-size hypothesis holds since `C>2A+(A−ε/2)+2`. The failure probability is `O(L^−10)` uniformly in the translate. Charge the failure by (11) in the pairs of classes modulo `Q²`, imposing the exact first powers but no roughness or t. This costs `O(X L^−10/(BQ))` per dyad per g plus power-small errors. There are `2^n=L^{o(1)}` g choices and `O(L)` dyads, negligible against (13). Thus one can take a positive z below `X L^{−A+ε}` since its normalized interval length is at least `L^{−A+ε}/2`. This is a DILATE lift: `G=x/g, u=g z`, full credit, debt z. Here and below the upper bound is attained in the sense `z≤X L^{−A+ε}`, not equality with a real endpoint.

## 7. Suppressing all smaller rivals in the coefficient range

Fix `de|B`. In (9) II use the Gram matrix

    [ k    d z ]
    [ d z  d H ],       k H=e+d z²,

of determinant `D₀=d e`. The proof of (4) applies unchanged to the z interval with no z-class condition, substituting `B′=d z` for the off-diagonal entry and imposing `B′≡0 mod d`. Indeed `k` is a unit at `D₀`, so this condition forces divisibility of the last entry by d and `z mod k` runs through exactly the roots of (9) II. Their number is `ρ_{D₀}(k)` by multiplication by `e⁻¹` modulo k. The length in the off-diagonal is multiplied by d, the period by the same d. In the proof of (4) use `D=d` and no additional z modulus; since `(k,d)=1` there is one compatible column class per primitive W. For any one k-class modulo `p^{o(1)}` contained in `k≡−p mod 4B`, the count with `0<z≤Z₀=X L^(−A−ε)` is therefore

    Z₀ ∑_k ρ_{D₀}(k)/k + O(X^.995).                                   (14)

We must keep the `L^−2` in (13) on this upper bound. Sieve k in (14) with `k=Q N`, imposing roughness of N and `U=(p+Q N)/(4B)` only through `Z=exp(L/w²)`, skipping primes of `2B Q`. The desired count is bounded by the corresponding nonnegative even Bonferroni majorant of order just above `100w`, transferable by (14) at total error `X^{.995+o(1)}`. Indeed a term specifying divisibility by each chosen prime in N or U is one class modulo a divisor of `4B Q` times the product of the chosen primes, all `p^{o(1)}`. It remains to estimate the main term **after recombining** the majorant. We may now bound `1/k≤1/X` and

    ρ_{D₀}(Q N) ≤ 2^{m+1} ρ_{D₀}(N) ≤ 2^{m+1} τ_χ(N),
    χ=(−4D₀/·),     τ_χ(N)=∑_{l|N} χ(l).

These weights are nonnegative on the odd N here. The sieve skips primes of Q, so N may share them. The first inequality still holds: `ρ_{D₀}(q^{j+1})=ρ_{D₀}(q^j)` for `q|Q, j≥1` by unit-root lifting. Put `T=4B`; N is in the unit class `a=−p/Q mod T`. Let `χ_T` be χ induced to modulus T. All divisors of N are units modulo T, so `τ_χ(N)=τ_{χ_T}(N)` and the relevant L-value is

    L(1,χ_T) = L(1,χ) ∏_{r|B prime, r∤D₀} (1−χ(r)/r).

The extra factor is `1+O(√w L^−J)`; it was missing in (15) at the reviewed pin. At a sieve prime r the exclusion `r|N U` is `N≡0 or −p/Q mod r`, the second being one unit. For a squarefree product s of tested primes, the weighted sum on `X/Q<N≤2X/Q` with all these exclusions met (at least one of the two residues per prime) is

    (X/(Q T)) (1+χ(a)) L(1,χ_T) ∏_{r|s} β(r) + O(X^{.5+o(1)}),
    β(r)=1−(1−2/r)(1−χ(r)/r).                                        (15)

To see this, first require the complementary condition at each prime of any subproduct u of s. This gives `∏_{r|u}(r−2)` unit classes modulo Tu. For each unit class the hyperbola proof of (5), now subtracting the overlap exactly, gives the displayed main coefficient with `Tu` in place of T and `L(1,χ_{Tu})=L(1,χ_T)∏_{r|u}(1−χ(r)/r)`. In detail at an endpoint W, the two halves through `√W` give the harmonic sum of the induced character times `W(1+χ(a))/(Tu)`, with total progression rounding `O(√W)`. Replacing the sum by the L-value costs `O(√W)` by periodicity modulo Tu. The overlap contributes `O(√W)` since counting the other factor gives a constant term times a partial sum of the nonprincipal induced character of length `√W` (bounded by Tu), plus `O(√W)` rounding. Inclusion-exclusion over u gives (15).

Here `0≤β(r)≤3/r`. The product `∏_{r≤Z, r∤2BQ}(1−β(r))` is `≤L^{−2+o(1)}`: Mertens treats `1−2/r`; for `1−χ(r)/r` use the GRH prime bound and partial summation above `L²⁰`, and the trivial `O(log w)` harmonic cost below. Removing the primes dividing `B Q` costs `o(1)` in log. The L-value in (15) is `L^{o(1)}` as in (5), since χ is nonprincipal and has conductor `≤4B`. The Bonferroni truncation error for the model product is negligible by the same factorial bound as in §6, and the summed errors in (15) are `X^{.5+o(1)}`. Thus the number of rivals for this d,e is at most

    O((Z₀/X) 2^{m+1} X L^{−2+o(1)}/(B Q)) + O(X^{.995+o(1)}).

Since `2^m≤L^A` and `3^{ω(B)}=L^{o(1)}`, the sum over all `de|B` is `o(X/(B Q L²))`. Delete the corresponding levels from (13). This proves (8) and the theorem. ∎

## 8. An actual join with finer position arcs

This version uses [STABLE](STABLE.md) §§1–4,8–9 at `e18693398` for a prefix, **not** its separate final shift in §§10–12. The inputs (3), (6), (15), inverse counts and branching thresholds used here agree with the reviewed `6a5185798`/`dab8415db` interfaces. The two terminal constructions should not be combined on the same arrival. Here the last direct level is smaller than the arriving debt b, and the lower bound against competitors in the stated ranges comes from (4). In return there is no prescribed active shift. We give first the scales; powers depending on p in this section use the whole indicated subscript as in STABLE.

Take the STABLE recurrence (1),(15) with `a=.05`, `R≥1`, requiring (15) **through index R**, i.e. `e_R≥L^−.005`:

    a₀=e₀=.05,   η_i=e_i^6/10⁶,   δ_i=η_i²,   e_{i+1}=δ_i/2,
    a_{i+1}=a_i−δ_i/2,       X_i=p^{a_i},    K_i=X_i p^(−δ_i).

This works for any fixed R eventually and e.g. for `R=⌊log w/(2 log 12)⌋` eventually by taking logs in the recursion. Use the prefix of R strict steps starting at the unrestricted minimum in STABLE §9. At the final step of that prefix we choose the representative `b=b_R∈(X_R,2X_R]` ourselves. Retain only the root class modulo the preceding level, not STABLE §4's optional last bank-divisibility condition. Our rough b is not a multiple of STABLE's least nonresidue Q, so its §1 nonpayment argument using that prime does not apply to this representative. We use only the exact debt, not any assertion about integrality of that last prefix triple. Set, locally,

    X=X_R,    K=K_R,     m=⌊L^.80⌋,     n=⌈L^.14⌉,
    P=X p^ρ,   ρ=10^−12,    ξ=η_R/(10s),
    Z_± = K 2^(−m) exp(±30m/√w),                                    (16)

with the sufficiently large fixed sieve parameter s of STABLE. In particular `η_R≥L^−.031`, `ξ≥L^−.032`, `K≥p^.049` eventually.

**Theorem.** For all sufficiently large hard p, uniformly as above, and any fixed sequence of the two allowed types in the R steps, at least `K^{1−o(1)}` distinct terminal levels `K<k≤2K` are attainable with

    x=b V=(p+k)/4,       Z_− < h_min ≤ Z_+.                          (17)

Here the last move from b to `h_min` minimizes over **all lifts of either type with `x/G≤P`** at k. Every lift in that range is Type II and covers b. The same bounds hold separately with full credit additionally imposed. Thus the last credit transfer is strict even though b is already a debt reached by R strict decreases. The earlier moves after launch are exhibited full-credit lifts, **not** minima. The position arcs have scale `2^{−(1+o(1))m}`. The exponent in the saving relative to K is resolved to relative `O(1/√w)`; the endpoint ratio `Z_+/Z_−=exp(60m/√w)` is much wider than §5's `L^{2ε}`. In contrast with (8), the coefficient range reaches **past both k and b**.

At these same k, in the opposite range `G≤P` every lift is Type I. Restrict also to `d≤p^ξ` there. The minimum over this latter class exists and lies between `Z_−` and `Z_+`; this small-credit companion **cannot** cover b. Without the d restriction, `2u>Z_−` in the range `G≤P`. This is a raw-root lower bound only.

In particular a rival with smaller debt than `Z_−` needs either `P<G<x/P` or `G≤P, d>p^ξ`. We have no exclusion in these remaining ranges. There is no payment conclusion; `log Z_−≥.048L` eventually. The number of drops and the root-size saving do not approach an iteration to one by this proof.

### 8.1. Reserve whole blocks, not single switches

We need a variant of the spacing argument in [DENSE §4](../z131/DENSE.md), since the individual grids here are much coarser than the arc. On `m₀=m−⌈10w⌉` distinct prime orders `q∈(L³⁰,2L³⁰]`, choose independent uniform nonzero shifts of the respective grids. Except at probability `O(exp(−6m/√w))`, their subset sums meet **every** open arc of length

    λ=2^(−m) exp(20m/√w).

Indeed reserve `t=⌈√w⌉` disjoint blocks of `⌈m/w⌉` shifts each, leaving `m′≥m−2m/√w` shifts. Write μ for the uniform subset-sum measure on the latter. At frequency j, `1≤|j|≤exp(5m)`,

    𝔼 |μ̂(j)|² ≤ 2^(−m′+m/(6w)),

since at most `5m/(30w)` orders divide j and each other independent squared cosine has mean at most 1/2. For the set E of t₀ for which the open arc `(t₀,t₀+λ/4)` is missed, Parseval and the Fourier coefficient bound `min(λ/4,1/|j|)` for the interval give

    𝔼 |E| ≪ λ^−1 2^(−m′+m/(6w)) + λ^−2 exp(−5m) ≤ exp(−16m/√w).

Off probability `≤exp(−8m/√w)` this measure is `≤exp(−8m/√w)`. E is a union of `O(2^{m′})` intervals or points. Each separate block sum of the reserved shifts is uniform on the **unit** grid modulo the product D of its orders by CRT; `D≥exp(30m)`, `D/φ(D)=1+o(1)`. By counting even all grid points in each interval, any translate of E has probability at most `exp(−7m/√w)` for this block sum (also for its negative). The blocks are independent. Thus the chance that all t separate translates miss a given test arc is at most `exp(−7m)`. A mesh of `O(1/λ)` points at gaps `≤λ/4` suffices to cover every open arc of length λ, proving the bound. There was no conditioning on a translating root.

### 8.2. Markers and supply from the previous levels

Use the signs of §5, now with the m primes q and `q_*` in `(L³⁰,2L³⁰]`, and `r₀` and the n reserve primes of B in `(exp(10m),2exp(10m)]`. The GRH projections still apply: the number of specified signs on a bank prime is at most `m+2`, and `exp(10m)2^{−m−2}` dominates `O(exp(5m)L²)`. In particular

    log Q=O(w L^.80),       log B=O(L^.94)=o(η_R L),     B,Q<p^ξ.

These are subpower in K as well. Use (10) with roughness cutoff `p^ξ`. In (9) every `de|B` still excludes I. Conversely `G|B` excludes II since `−pG` is a nonsquare at `q_*`.

Here are the precise prefix costs. Take STABLE §§1–4,8–9's viable sets at `e18693398`, with its `n₀=⌈L^.1⌉` and increasing banks (unrelated to B; these banks and Q in that note are **not** the terminal Q above). Keep one history for each reached state at each stage. The number of reached states at `i=R−1` is at least

    K_{R−1} exp(−L^.13).                                              (18)

In fact the initial count is `≥(K₀/B₀) exp(−L^.05)`. Fix the step type and any one allowed product and root class per state at each i. Through `i<R−1` the proof there retains at least `K_{i+1}/(B_{i+1}K_i L⁴)` children per state, not just its rounded power bound. Each child has at most `exp(L^.04)` preimages, by STABLE §§3,9. Multiply these bounds; `R=O(log w)` and `log B_i≤L^.12` give (18). This argument does not count all histories as distinct states.

At the last prefix state write `q₀=k_{R−1}` for its level. Thus `q₀≍K_{R−1}`, rough through `p^{η_{R−1}/s}`. Choose any one of the allowed root classes `z₀ mod q₀` for the specified type there. Every b in this unit class and in `(X,2X]` gives **the exact exhibited debt b** of that step by STABLE (3) and its full-credit formula. At the new k we want

    b≡z₀ mod q₀,      K<4B b v−p=k≤2K,      Q|k,      b,v,k/Q rough through p^ξ.

The count per state is `≫K/(B Q q₀ L³)`. Apply the stage-R instance of STABLE (6), valid because we impose its (15) through R, with its b-bank parameter equal to **1**, old modulus `q=q₀`, b in a further class modulo a and its V in a class modulo j. Require here `V=Bv`, so a v-class modulo u uses `j=Bu`. With squarefree sieve divisor `l≤p^{η_R/10}`, take `a=u=Q² l` (enlarge to this modulus), coprime to `q₀` by its roughness. Then `a,j≤p^{.11η_R}` eventually, and the main terms of (6) count the Q prescription and local exclusions of (10) with exactly §6's densities, including at the primes of B. The total error even summing all class pairs and l is at most

    p^{.34η_R} (X/q₀) p^(−18η_R) = o(K/(B Q q₀ L³)).

There is no t this time. The same lower sieve as in §6 applies. This use of STABLE §8 stays inside its ranges; in particular a bank B bigger than its bound on a b-bank was put into a **V congruence**, not into the length of the reciprocal sum.

At a fixed k the possible b divide the rough `x/B` and hence number `≤2^{1/ξ}`. For any one b the previous states cost at most `exp(L^.04)` by the same inverse count in STABLE §9: the old `q₀` divides `1+α g b²` with the old small menu and `α=1` or p, and it is rough. This needs no divisibility of b by the last prefix bank. By (18) there are therefore at least

    (K/(B Q)) exp(−L^.135)                                           (19)

**distinct** terminal k before further deletions. The log losses include the `L³`, `O(1/ξ)` and constant factors. All subsequent deletions are on k.

### 8.3. Extending the coefficient range

For any lift with coefficient G, take `F∈{G,x/G}`. Except on a negligible number of levels in (19), `F≤P` forces `F|B`. For `F=G` the necessary unit-square tests modulo k are `−F` in I and `−pF` in II. For `F=x/G` they are `−pF` in I and `−F` in II, since `4x≡p mod k` and x is a unit.

Indeed write `F=T U`, `T|B`, `U|x/B`. If `U>1` then `U>p^ξ` and, for fixed T and type, the signs of U at the m primes q are prescribed. In a dyad `(D,2D]` the number of such U is `O(D 2^−m)` by periods modulo the product of those primes, since `D≫p^ξ≫Q`. For `2D≤K/(BQ)` each U allows `O(K/(B Q U))` choices of k by `Q|k`, `4BU|p+k`, with `(U,Q)=1`. This gives `O(K 2^−m/(B Q))` per dyad.

For larger dyads through P count `k=4B U Z−p` in `(K,2K]` by (11) in the allowed U-classes modulo Q and the one Z-class modulo Q fixed by divisibility. In (11) replace the endpoint offsets X by K and the variable b by U. For clarity on uniformity, here `K/(2BQ)<D≤P`, `a_R∈(.0495,.05]`, `δ_R≤10^−36`. Thus `18.9<log F_*/log N_*<19.3` with `N_*=D/Q`, `F_*=u(p+iK)/(4B Q D)` for `1≤u≤p^{200ρ}`, `i=1,2`. The same 18 differences and shifts through `N_*^.01` leave second derivative between `N_*^(−1.11)` and `N_*^(−.50)`. The second-derivative test saves a fixed `.2` exponent. The final saving before Erdős–Turán still beats `p^{1000ρ}`: `N_*≥p^.049` eventually, and `.049·.01/2^{18}≈1.87·10^−9>10^−9`. The error per pair in (11) is therefore `O((D/Q)p^(−100ρ)+K/(B D))`. Even over Q classes this is negligible versus `K 2^−m/(B Q)` by `D≤K p^{ρ+δ_R}` and `B Q 2^m=p^{o(1)}`. The main terms have the same dyad bound as in the smaller range. Summing `O(L)` dyads, two types and `2^{n+1}` choices of T proves the deletion.

It follows that the first guard of (17) is exactly `de|B` in (9). Every such lift is II and its credit `x/e` covers b since `x=B b v`. In the small-coefficient guard `G|B`, and `d≤p^ξ` forces `d|B` as well. These lifts are all Type I, and have credit dividing B, which is smaller than b. No independence of the large prime factors of x was assumed.

### 8.4. Upper and lower endpoints

The rank deletion of §6 is even simpler here. A bad f satisfying the indicated signs lies between `p^ξ` and `√(2K/Q)`, so the fraction `O(2^−n)` by periods modulo `4B` applies. Each f coprime to `4B` allows `O(K/(B Q f))` values of N since `N≡−p/Q mod 4B` and `f|N`. Thus at most `O(K L 2^−n/(B Q))` k are lost, negligible in (19). At a survivor choose g with `r₀|g|B` as in §6. The test `k|1+4g z²` has unit roots at every prime power of k. Apply §8.1 to `m₀` of the m switches on this polynomial; omit the others only for spacing. The same second-digit computation holds now just counting `k≡−p mod 4B`, `Q|k`, `q²∤k` for the indicated primes. One full period modulo `4B Q²` plus rounding gives independent uniform nonzero `k/q mod q` there. Summing over `2^n` possible g, the total deletion is

    ≪ (K/(BQ)) 2^n exp(−6m/√w) + p^{o(1)},

negligible in (19). The other orientations can be fixed arbitrarily. Consequently there are at least `2^{m−m₀}` distinct positive z below `Z_+/2` for this g. For each prime dividing `x/B`, at most one is divisible by it: with the orientations off the m primes fixed, differences are multiples of `k/∏q` by nonzero multipliers of magnitude `<∏q≤Q<p^ξ`, and `(k,x)=1`. Since `2^{m−m₀}>1/ξ`, choose z avoiding all these primes. This gives a full-credit II lift of exact debt `2z` (coefficient `x/g`, raw root `2gz`) and an I lift of raw root z and coefficient g with gcd `d=(z,x/g)|B`. Thus both upper bounds hold; the latter does not require `d=1`.

For the lower bounds, count all II rivals with `de|B` by (14) with `Z₀=Z_−`. For I with `G≤P, d≤p^ξ` count instead `k|1+4Gd² h²` for `Gd|B, 0<h≤Z_−`. This is (4) with `g=4Gd²`, possibly even or nonsquarefree. Apply the general-determinant remark in §2: `4Gd²=K^{o(1)}` and k is odd and coprime to B, hence coprime to this determinant. Throughout take just `Q|k`, `k≡−p mod 4B`, a single class. Whichever root count applies, it is at most `2^{m+1}τ(k/Q)` by lifting at the odd primes and CRT. On `K/Q<N≤2K/Q` in one unit class modulo `4B`,

    ∑ τ(N) ≪ (K/(BQ)) L

by counting the smaller factor through `√(2K/Q)`; the rounding `O(√(K/Q))` fits. Thus over at most `2·3^{n+1}` allocations the count is

    ≪ 3^{n+1} [(K/(B Q)) L (Z_−/K) 2^{m+1} + K^.995],

negligible in (19). Finally any I lift with `G≤P` and raw root u gives the II full-credit test `k|1+G (2u)²` already counted, proving the remaining raw-root assertion. This proves the theorem. ∎

## 9. A different scale: **unrestricted** minima and a constant-factor transfer

Here the input debt is no longer a minimum. This is separate from §8. The level is long enough to make one cofactor prime; this is what lets us count **all** rivals including the other orientation. Only the grouped-switch lemma of §8.1 is needed from the preceding join. In this application the scalar root-position observation is made first at a fixed divisor of the level, and the remaining number of positions per debt is bounded. This avoids applying any large-discriminant estimate.

**Theorem.** Take `K=p^.8`, `m=⌊L/w²⌋`, and `Z_±=K 2^−m exp(±30m/√w)`. For all sufficiently large hard p there are `K^{1−o(1)}` distinct direct levels `K<k≤2K` with

    Z_− < H(k) ≤ H_r(k) ≤ min(Z_+, C₀ H(k)),                          (20)

where `H(k)` is the **unrestricted minimum**, `H_r(k)` is the minimum over both types subject only to credit divisible by the specified prime r, and `C₀` is absolute. Here `x=B r`, with B fixed across the levels, `B=L^{8+o(1)}`, `r≍p/B`. At one common starting level t these r are exact debts of exhibited Type II lifts of credit 1. The decrease by a power is only from the deliberately **long** representative r at `t≍L¹²`. Reducing r modulo t gives a positive root at most t and therefore old minimum at most t. Compared with that old minimum, the new minimum **rises by a power**, from at most `L^{O(1)}` to `p^{.8−o(1)}`; the direct level also rises by a power. We do not show `H_r(k)=H(k)`. Both `H(k)` and `H_r(k)` take `K^{1−o(1)}` distinct values. In particular these are power-many genuine unrestricted minimum debts, individually very far above one even on levels supporting a strict credit step.

### 9.1. Choice and arithmetic

Let D be the product of the first n odd primes, for a sufficiently large **absolute constant** n chosen below. Choose a prime `ℓ∈(L⁸,2L⁸]` with `(p/ℓ)=−1`; set `B=ℓ D`. Choose a prime `t∈(L¹²,2L¹²]`, `t≡3 mod 4`, split for `−p`. Choose a root class `r≡a mod t` for `p+4r²≡0 mod t` with `4Ba−p` nonzero modulo t, possible by the opposite roots. Choose m primes q and a prime `q_*` in `(L³⁰,2L³⁰]`, with

    q≡3 mod 4,       (p/q)=1,      (ℓ/q)=−1,      (s/q)=1   (s|D prime),
    q_*≡1 mod 4,     (p/q_*)=−1,   (ℓ/q_*)=1,     (s/q_*)=1 (s|D prime).

Let Q be their product. The condition `(p/q)=1` is an optional additional restriction, kept for the same marker convention as §8. These supplies use the same Dirichlet GRH estimates as before, now choosing Q **after** B. Each nonempty product of the projected characters is nonprincipal by its separate ramified primes, including the character modulo 4. In the last dyad the fixed loss `2^{n+3}` is harmless against the power saving in L even with `log(pB)≪L`. We have `log Q=O(L/w)=o(L)`.

Take r prime as above with

    K<k=4Br−p≤2K,      Q|k,        N=k/Q rough through p^ζ,            (21)

for a sufficiently small absolute `ζ>0`. Then the launch `G=1,u=r` at t has debt r and credit 1 except possibly when `r|(p+t)/4`, which removes at most one r by size. At k use (9), now writing the debt z. Since x is squarefree, exactly one of `G,d,e` contains r. At `q_*`, where B's letters are all square, the following are the only possibilities:

* `r|G`: II, `k|e+d z²`, `de|B`, credit a multiple of r.
* `r|d`: I, `k|4G e²+p² z²`, `Ge|B`, credit a multiple of r.
* `r|e`: I, `k|1+4G d² z²`, `Gd|B`, credit a divisor of B.

Indeed if `de|B` then I fails in (9); if `G|B` then II fails in the direct test. In the middle row use `4Gde≡p mod k` in `1+4G d² z²` and multiply by `4Ge²`. All three dividends are independent of r once the indicated small factors are specified. In the last row necessarily `ℓ|G` by the test at any q, hence `d|D`. Such a lift has a full-credit II companion with gcd G and debt `2d z` by the first row's equation (set its e to 1). Consequently **any** minimizing lift either credits r already or gives `H_r(k)≤2D H(k)`. Take `C₀=2D`, absolute but not computed: n is chosen using sieve constants in §9.2, and the onset is ineffective.

### 9.2. Supply and rank; constants when n is fixed

The number in (21) is

    ≫ K/(B Q t L²),                                                  (22)

with an absolute constant for our fixed sufficiently small ζ, **independent of n** (the onset may depend on n). Indeed the prime r is in a unit class modulo `Q t` in an interval of length `K/(4B)` at height `≍p/B`. At a prime j not dividing `2B Q t` and `j≤p^ζ`, divisibility of N excludes one further unit class on r modulo j, of density `1/(j−1)`. At a prime j of Q it excludes one lift to `j²`, of density `1/j`; at `j|2B t` it is impossible. These exclusions multiply. For each squarefree sieve divisor `j′≤p^.1`, use the GRH log-weighted prime count on the resulting unit progression modulo `Q t j′` (including the second digit at any prime common to Q and j′), in particular at most `Q² t p^.1`, with error `O(√p L²)` at each endpoint (prime powers absorbed). The total error is negligible compared with the sieved main term. Use the dimension-one lower fundamental lemma with `.1/ζ` sufficiently large, and `∏_{3≤j≤p^ζ}(1−1/(j−1))≫1/L` over primes, then divide by the upper log weight. This gives (22).

Now seek `g|B` of the form ℓ times a product of D-primes, with `−g` square at every prime of N; it already works at Q. At primes of N take the sign columns of the D-primes. Let ν be the vector of valuations of N modulo 2. If any `(p/s)=−1` for `s|D` prime, require full span. Otherwise require span `ν^⊥`. The latter requirement suffices since

    (−ℓ/N)=(−ℓ/k)/(−ℓ/Q)=−(p/ℓ)=1.

Here as before `(s/k)=(p/s)` for every odd prime s dividing x and `(−ℓ/Q)=1`; the same identity gives orthogonality of all the columns to ν in the second case. Thus on success a product as required exists by binary linear algebra.

Failure gives a squarefree divisor `H>1` of N annihilating the columns, chosen different from the divisor corresponding to ν in the second case. In either case `H<N`: in the first case some `(s/N)=−1`. Thus `f=min(H,N/H)` lies in `(p^ζ,√(2K/Q)]`, with the signs `(s/f)` either all positive or prescribed by `(p/s)`. Split f into dyads and write `N=f z`. As in §6, after fixing f modulo 4, admissible classes of f modulo `4Bt` occupy a fraction `O(2^−n)` by reciprocity and CRT. The imposed progression

    Q f z ≡ 4B a−p mod 4B t

fixes z modulo `4Bt` since the right side is a unit. In the dyad `U<f≤2U`, enlarge the z interval to `1≤z≤2K/(QU)`. Here `U≥p^ζ/2`, and the two lengths have product `O(K/Q)`. Impose roughness of f,z and `(p+Qfz)/(4B)` through `p^{ζ/1000}`, skipping primes dividing `2B Q t`. This is necessary since the last integer is r. The dimension-three upper sieve costs at most

    ≪_ζ L^−3 ∏_{s|D prime}(1−1/s)^−3 ≪_ζ L^−3 (log(2n))³.

Indeed at the other primes the local density is `3/j−2/j²` as in §6. Use level `p^{ζ/10}`. For combined modulus `M≤4Bt p^{ζ/10}`, counting in each pair of classes gives relative error `O(M/U+MQU/K)=O(M/U)` on the rectangle. Summed even over all sieve divisors this costs `O(p^{−4ζ/5+o(1)})` of the initial volume, since `Bt=p^{o(1)}`. Mertens and the prime number theorem give the stated bound with constants independent of n; the extra product losses at `ℓ,t,Q` tend to one. The dimension bound is uniform by omitting local factors only where specified. Summing `O(L)` dyads, failure costs at most

    O_ζ(2^−n (log(2n))³ K/(B Q t L²)).

Choose n large enough once and for all to leave at least half the lower bound (22). The change from a full-rank requirement to a parity hyperplane when needed is why D can be **fixed** even as the least nonresidue grows.

### 9.3. Position and multiplicity

With `m=⌊L/w²⌋` the proof of §8.1 applies verbatim (`m≫w²`, `m L^−30=o(1)`, and `2^{O(m)}=p^{o(1)}`). For each g under consideration apply the switches to `1+g z²≡0 mod k`. Count failures in all `k≡−p mod 4B`, `Q|k`, with exact first powers at Q, by periods modulo `4B Q²` as in §8.4. The number over the at most `2^n` choices is `O(2^n K exp(−6m/√w)/(B Q))+p^{o(1)}`, negligible in (22) even before imposing the t class or primality. Hence we have a full-credit II lift of exact debt `≤Z_+` by the first row with `d=g,e=1`.

For the lower bound use all three rows. There are `O_D(1)` small-factor choices. Each corresponding dividend has at most `2^{m+1}` root classes modulo Q by CRT. For `z≤Z_−` this gives at most `2^{m+1}(Z_−/Q+1)` integers z. Each fixes one positive dividend `≤p^5` and hence at most `2^{5/ζ}` rough divisors N, so at most that many k. Thus the deletion is negligible compared with (22), since `m/√w≫log(B t L²)` and `Q=p^{o(1)}`. The same bounded multiplicity per z proves the distinct-value assertions. This proves (20). ∎

This last argument does **not** substitute for (14) at the small receiver of §8: there `log B` can exceed m and x/B is not forced prime. Nor does it start with the actual path of §8: there the preceding b is far smaller than r. A genuine tie between `H_r(k)` and `H(k)` is not proved in the last case.

## 10. Scale audit and remaining gap

**Assessment; no spectral claim.** Notation is local: `q,Q,M,X` revert to [SMOOTH §8](../z132/SMOOTH.md) and [GLN §3](../z132/GLN.md); W is a horizontal width and V a derivative scale. In the payment-shell comparison `c,d,D` are the partner, parameter and absolute discriminant of POINTWISE_TYPEII_SPECTRAL. The conditional comparison returns to (9)'s lift notation.

At SMOOTH's prime `q≍Q=p^{.05+o(1)}`, the root for `F_g(c)=c²+4pg` gives the matrix with first row `q,c`, determinant `4pg`, and point

    z=(−c+2i√(pg))/q,      Im z=Y₀=Q^{9+o(1)}.

This is already in the level-one cusp after translation. For an integral unimodular substitution with bottom-left entry nonzero, the new imaginary part is at most `1/Y₀`; reduction returns to the same point modulo the group. For an integral matrix of positive determinant R, left reduction of its first column gives an upper triangular matrix with diagonal `a,d>0`, `ad=R`. Its height in that chart is `aY₀/d≥Y₀/R`; thus even to *allow* polylog height one needs `R≥Y₀/(log p)^{O(1)}`. On a branch the horizontal scale changes by **the same** `a/d`. Transporting a fixed nonconstant interval test on the branch by inverse substitution does not improve the hyperbolic derivative scale: it is an isometry. This is branchwise, not a no-go for cancellation between branches.

Concretely, the real coordinate moves by 1 when c changes by q. If one keeps a c-digit modulo M, the lifts in that digit from one q-root are spaced by M in this coordinate, not by 1. In a width-M period the required root-position arc has fraction `2X/(Mq)`, with `X=p^.05`; on the hard ranges `Mq/X→∞` there is at most one c per class. In the unscaled coordinate its width is `W=2X/q=Q^{o(1)}`. On that cusp strip a smooth bump of horizontal width W and vertical dyadic extent has unnormalized hyperbolic mass `≍W/Y₀`, norm `≍(W/Y₀)^.5` in `L²`, and derivative scale `V≍Y₀/W` since a horizontal generator is `y∂ₓ`. More precisely a fixed rescaled bump has j-th horizontal derivative norm comparable to `V^j` times the zeroth norm for each fixed j. A horizontal test constant over a period, which avoids this cost, cannot read the arc. Ignoring even the prime restriction, level factors and extension to noncompact support, the optimistic Young/Lindelöf **budget** of [POINTWISE_TYPEII_SPECTRAL §4.4](../../POINTWISE_TYPEII_SPECTRAL.md) would charge

    (16pg)^.25 · (W/Y₀)^.5 V = Q^{9.5+o(1)}

against total main scale `(16pg)^.5 W/Y₀=Q^{1+o(1)}`. This compares expressions, not actual errors or an application of a theorem on a growing cover. Conjugating to a cusp of width one by dividing by M changes W and `Y₀` together. In particular no positive result here uses a GLN or Ramanujan assertion to infer (Q).

For **payment** on the fixed Type II shell the same source's §2.5 gives an independent discreteness constraint. With absolute discriminant `D=4dp` and partner c, a transverse width `w_c=1/(c√D)` and length `l≪log D` would give a single smooth shell main of order `D^.5 w_c l`, norm `≍(w_c l)^.5`, and derivative scale `1/w_c` for a fixed-profile cutoff. The same optimistic error budget divided by that main is `D^−.25 w_c^(−3/2)/√l = c^(3/2) D^.5/√l`. Even `c=1` is far out of range (it has the **widest** shell). This does not bar trading real resolution against finite-level complexity as in [PERIOD](PERIOD.md) §§1–3, or using a signed sum with cross-period cancellation. No such cancellation is established here.

In contrast in (4), the matrix has determinant g, so the lattice parametrization is on **small-discriminant forms**, with first-column length `X^{1/2+o(1)}` and many such columns per class. The desired digit remains in the exact congruence on the second column, and the p-digit remains in the first coefficient; no large-prime factor of k is fixed in (4). In §9 the q-markers are only part of k and all three residual integers for a fixed z have a bounded number of rough complementary divisors. These mechanisms require different arithmetic lifts from the one-prime label. They do not prove any discrepancy for `Pq=4bs−1` at `F_g(c)` or apply to a new solution in a given old denominator.

**A conditional comparison only.** If `f₃(4,n)≪_ε n^ε` for every ε>0 as in Hu's unrefereed deduction from truncated Vojta ([z108 HU](../z108/HU.md) §§0–2; STATUS §1B), then at fixed p, uniformly for `1≤H≤p`, the number of direct levels whose unrestricted minimum is `≤H` is `≪_ε H p^ε` for every fixed ε>0. Indeed a lift with debt z has, by (9) with `α=1` in II and p in I, `k j=e+α d z²`, and

    4/p = 1/x + 1/(p G d j) + z²/((p/α) G e j).

Divide by `z²` to get an integral triple at denominator `p z²`. For a given z the designated first denominator `z²x` recovers k, costing at most a constant ordering factor. Sum Hu's all-denominator bound with exponent `ε/3` over z, since `p z²≤p³` and usually is not prime. Consequently all but a negligible share of the distinct terminal levels in (19) have unrestricted minimum `>K p^−ε` for every **fixed** ε>0 separately. This does not settle the `2^−m` scale or force the minimizer to credit b. It is not used in (20).

**Open.** At the linked levels of §8 it would suffice for the guarded comparison to become unrestricted to remove the two remaining classes of rivals stated after (17); no argument here does so. At the long levels of §9 one has an unrestricted count but needs an old minimum (or a real arriving debt) rather than the chosen long lift at t. Both steps would still be far from debt one. The tied divisor for an actual payment in (9) II is a pair `de|x` with `k|e+d` (in I, `k|e+p d`); all of these are excluded in §9, not supplied somewhere else by the exclusion. No inference from squarefree or near-square averages, a sign projection or a relaxed height bound gives that last move.
