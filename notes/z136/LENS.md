# LENS — two disjoint fractions, but no independent third use

## §0

Result: With `L=log P`, for a proportion `1−o(1)` of [STEEP](../z135/STEEP.md)'s primes (§1, Theorem B), **both** X and Y have `L^(√5−2+o(1))` linked prime-power labels with funded pairs; already prime labels and `M=ℓ` give that exponent and full two-coordinate coverage.

* **Overdraft (B.2).** For the same proportion `1−o(1)` in that population, at every linked label and every pair (1) with `B(M)≤L^b`, any further relation (4) (`B(V)≤L^b`, `1≤j≤L^.001`) forces (5) at `≥10^−4 log L` distinct primes `q>exp(L^.1)`, `q≠p`.
* **Coverage under pins (A).** For every prescribed progression in §1, the slightly smaller supply (2) holds with relative exceptions `≤exp(−(log P)^β)`, `0<β<1−4/(e log 5)≈.08569`. This is not a power saving in P.

Label: PROVED (§§1–7) rel. GRH for Dirichlet L-functions (Alpöge–Claude Lean proof; Sutherland's statement and kernel checks of all five headline theorems reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed; our transfer is not formalized), its classical prime number theorem in progressions and character bound, Mertens, PNT, quadratic reciprocity, CRT, Fourier orthogonality, elementary divisor and probability estimates, Selberg upper-bound sieve and Shiu's theorem as in STEEP §3. The negative dependence of exclusive marks and Möbius truncation majorant are proved inline (§3). B.1 upper and B.2 additionally inherit STEEP §§1–6 including its all-height tail (internal [Opus review](../../data/z135/xreview/REVIEW_STEEP_OPUS.md) `7773a5805`, ACCEPT-WITH-FIXES; Shiu/Selberg at hypothesis level, scope and §6 fixes not separately reviewed). §8: Assessment.

Scope: Positive rationals; on the primes specified in B, the three-root veto and overdraft are at **all heights of r,s,t** on linked prime powers, with `B(M),B(V)≤L^b` for fixed `b≥2`, X including the p-letter. Not an exclusion of pairs. Neither the pin theorem nor the population result forces an exit at **one prescribed prime**. I do not know whether infinitely many soluble primes in the hard population of B (`1 mod 840` with the stated least nonresidue) miss all linked pairs. Purely asymptotic; no effective onset, comparison with the almost-all literature or priority claim.

Review: Three hostile cross-lab Opus reviews at `9718ff758`, all ACCEPT-WITH-FIXES. These clarifications have not been separately reviewed.

* [A](../../data/z136/xreview/REVIEW_LENS_OPUS.md) `1bf358ce7`: hand audit §§0–4,8, including the pin transfer; spot checks of §§5–7 geometry, table, weights, Hölder and consequences, not (9)–(11) line by line. Replayed character counts, constants and a small coverage simulation.
* [B](../../data/z136/xreview/REVIEW_LENS_OPUSB.md) `2108512f3`: hand audit §§0–8 focused on §§5–7 and the STEEP interface; exhaustive replay of both degeneracy tables, character counts and numerical exponents. §3 growing-order uniformity at term/class/weight count level.
* [C](../../data/z136/xreview/REVIEW_LENS_OPUSC.md) `fc1f87f34`: hand audit of A and both directions of B, §3 at proof-sketch level and the X p-letter inside (11) by analogy with STEEP. Replayed sample payments, character counts, constants and small coverage simulations.
* No independent re-audit of STEEP or Lean-GRH provenance, no census or priority check; standard analytic inputs taken at hypothesis and error-size level.

Triage: BARRIER-SCOPED (independent spare capacity; sharp two-root supply on a selected population).

STATUS delta: none.

|Screen|Check|
|---|---|
|F1 odd squares|The exit requires a negative symbol at ℓ. For an odd square it cannot be imposed.|
|F2 numerator eight|The receiving shifts and their integrality below use four; no extra factor two for 8/131 or 8/241.|
|F3 composite zeros|The population and pin statements count primes; no inference for 105 or 4545.|
|F4 restricted controls|No assertion of universal ★, López, single-field, or prescribed-prime success at 409, 2521 or 3361.|

## 1. Exit and statements

Use primes `P<p≤2P`, `p≡1 (840)`, `L=log P`, `w=log L`. Write `B(v)` for numerator times denominator of a reduced positive rational. For a prime power `R≡3 (4)` use

|face|N|budget Z|range|
|---|---|---|---|
|X|`(p+R)/4`|`pN`|`R<p`|
|Y|`(pR+1)/4`|`N`|all R|

Take a prime `10^−5 L≤ℓ≤2·10^−5 L`, with `(p/ℓ)=−1`. A label R is **linked** if `ℓ|N`. Then `−ℓ` is a unit square at R: `(ℓ/R)=(−R/ℓ)=−1` on both faces, and R is an odd power of a prime `3 mod 4`. Ask for a pair

    B(M) B(r) B(s) | Z,       r² ≡ s² ≡ −M  (R),                 (1)

with `M,r,s` positive rationals. A *single* pair suffices for ES at that same p. Indeed `r≡±s`; use `r/s` for minus and `rs/M` for plus. Each pays a positive ratio `a₁/a₂≡−1 (R)` in lowest terms with `a₁a₂|Z`. Remove the unit fraction of denominator N on X or pN on Y. The remaining `R/Z` splits at denominators `(a₁+a₂)Z/(a₁R),(a₁+a₂)Z/(a₂R)`. See [VEER §6](../z134/VEER.md). No root-height condition enters.

**Coverage.** A label covers if a set of distinct primes occurring exactly once in `N/ℓ` supplies **every** ordered pair in `((ℤ/R)^×)²` as residues of `r,s`, using each prime at most once in total, with **all four** numerators and denominators nontrivial. Thus (1) at `M=ℓ` follows on a linked label. All coverage claims below allow adversarial deletion of `c w` primes before specifying the targets, for some constant `c>0` depending on the fixed margins. We can use only primes `>exp(w²)` not dividing the prescribed modulus. In particular these primes are private among all the polylogarithmic labels under consideration, even across X and Y: a shared prime would divide a label difference or `R S−1`.

**Theorem A (every pin).** Fix `η>0`. Prescribe **any** reduced progression `p≡a₀ (W)` with

    840ℓ | W,     W≤P^(1/2−η),     a₀≡1 (840),     (a₀/ℓ)=−1.

This can include all the digits fixing ℓ as least nonresidue and auxiliary primes chosen before p. Since ℓ divides W, linkage is already fixed by the pin: `R≡−a₀ (ℓ)` on X or `R≡−1/a₀ (ℓ)` on Y. Put

    I_τ(x) = x log(x/τ) − x + τ,       h₀ = 4/log 5.

For fixed `0<β<1−h₀/e` and any fixed `ε>0`, for `P≥P₀(η,β,ε)` uniformly in `W,a₀,ℓ` satisfying these conditions, outside a proportion `≤exp(−(log P)^β)` of the primes **in this progression and dyad**, each face has at least

    L^[1−I_(1−β)(h₀)−ε]                                                (2)

linked **prime** labels in `(L² w⁸,2L² w⁸]` giving coverage. The four entries may each use `(h₀/5 ± ε)w` primes, all `≤exp(L^(1−β))`. Here `1−h₀/e> .085`, and `1−I_1(h₀)>.222`. Prescribing a pin is not prescribing p: this conclusion concerns a proportion, not every member.

**Theorem B (the STEEP window).** Fix `b≥2` and take the population of STEEP §2: the primes in our dyad and `1 mod 840` with least nonresidue exactly ℓ. As P grows, uniformly in the chosen ℓ, all the following hold simultaneously on a proportion `1−o(1)` of this population.

1. On **each** face the number of linked prime powers admitting (1) for **some** `B(M)≤L^b` is

       L^(√5−2+o(1)).                                                (3)

   For the lower bound it suffices to count linked primes giving coverage, with `Q<R≤2Q`, `Q=L^α`, `α=√5 log(5)/2`. As usual (3) means either bound with any fixed exponent slack ε; with this slack we can require the four entries to use `(√5/5 ± ε)w` primes each and the deletion guarantee above. By STEEP §1 all pairs in the upper count need two distinct genuine fractions. The lower bound thus proves solubility for a proportion `1−o(1)` of the population, not for every prime in it.
2. Consider **any** such pair on **any** linked prime power R. Even allowing an independently funded small reserve, take positive rationals `t,V` and an integer j with

       B(t) | Z,     B(V) | Z,     B(V)≤L^b,
       t^j ≡ ±V (R),     t^j ≠ ±V in ℚ (same sign),     1≤j≤L^.001.   (4)

   No requirement that V or t fit alongside (1), or even alongside each other. Then at least `10^−4 w` **distinct primes** `q>exp(L^.1)`, `q≠p`, have

       ν_q(B(r)B(s)B(t)) > ν_q(Z).                                  (5)

   These are actual overdrafts, not just common factors. In particular **two is the exact maximum** number of disjoint roots at one such reserve over the linked labels, on either face. A third would satisfy (4) with `j=2,V=M` and negative sign. Even a third root for another small reserve cannot fit. Each of r and s itself uses `≫w` large primes, by taking it for t. Every separately funded ratio `−1 mod R` must also overdraw the pair. The divisors of `Z/(B(r)B(s))` are injective modulo R **even up to sign**: two different such divisors with equal or opposite residues give (4) by taking their ratio, `j=1,V=1`.

The upper statements in B are not asserted in every pin of A. A pin might e.g. plant integral roots. The power `√5−2` comes from five choices per prime occurrence (unused, either sign on either root) with two simultaneous congruences. The upper argument for (5) instead has seven main choices with three congruences, and `7^(1/3)<2`.

## 2. Five choices suffice for full two-coordinate coverage

Let R be prime, `R=L^(a+o(1))` for fixed `a>0`, `G=(ℤ/R)^×`, `g=|G|`. Let

    n=⌈xw⌉,         x > x₀ = 2a/log 5.

Take n independent uniform draws in G. Each draw z may be unused, or multiply either coordinate by z or its inverse. We show that with probability `1−o(1)` every pair in `G²` occurs, even after deleting `c w` draws. For any prescribed small `ε>0`, we may require the four nonzero choices each to occur `(x₀/5 ± ε)w` times by taking `x−x₀` sufficiently small. The deletion constant may be small.

First use `n₀=⌈(x₀+(x−x₀)/2)w⌉` draws. For a fixed draw list let μ₀ be the distribution of the output under independent uniform choices from the five colors. At characters χ,ψ of G the single-step multiplier is

    (1+χ(z)+χ(z)⁻¹+ψ(z)+ψ(z)⁻¹)/5.

Over uniform z its mean square is the sum of squares of character multiplicities divided by 25. For the nonprincipal pairs this is `1/5` except on `O(g)` pairs, where it is at most `11/25` except on `O(1)` pairs where `17/25` suffices. Indeed an exception needs a trivial or order-two character, or `χ=ψ^±1`. If at least one character has order above two the largest possible sum of squares is `3²+1+1`; otherwise there are only the two characters of order dividing two to use. By Parseval

    𝔼[g² ∑_{u∈G²}(μ₀(u)−1/g²)²]
      ≪ g² 5^(−n₀) + g (11/25)^n₀ + (17/25)^n₀ ≪ L^(−d)             (6)

for some `d>0`, using `11/25 < 1/√5`. The colors with any of the four counts outside `n₀/5 ± εw/3` have total mass `≪L^(−d′)` by the binomial tail bound. By (6), Markov and Cauchy, off probability `O(L^(−d″))` for some `d″>0` the fraction of targets missed by the retained words is `≤L^(−d″)` (decrease the constant exponent as needed). Indeed the missed uniform mass is at most the deleted mass plus total variation.

Reserve a fixed number J₀ of disjoint additional pairs of draws. Each pair can translate the set just obtained by an independent uniform vector in `G²`, using the positive color once per coordinate and leaving the other reserved pairs unused. Conditional on the set, the probability of missing any target is at most `g² L^(−J₀d″)` on the good event. Fix `0<d₀≤d″` and take J₀ large enough for failure probability `O(L^(−d₀))` with the asserted color counts. Use the first `n₀+2J₀` surviving draws for each deletion pattern, discarding extras. Choose `0<c<(x−x₀)/2` with `c log(e(x+1)/c)<d₀`. Then `n−cw≥n₀+2J₀` eventually and the number of patterns deleting `≤cw` is `≤exp((c log(e(x+1)/c)+o(1))w)`, so the union bound works. This proves the assertion. It gives simultaneous choices for any requested *pair* of residues, not disjointness between requests.

## 3. Activations and transfer on a prescribed progression

We give the quantitative transfer to isolate the distinction between pinning and pointwise control. Work on one face at a time in a progression of A. Suppose we have `J=L^(a−1+o(1))` candidate linked primes R with `R=L^(a+o(1))`, `a>1`. Choose constants

    0<τ<1,      x>max(τ,2a/log 5),        γ=a−1−I_τ(x)>0,
    0<β′<min(1−τ,γ).

Use the band of trial primes

    exp(w²)<q≤exp(L^τ),      q∤W.

For each candidate R mark q if `q∥N`. The event at R is that **some** n marked primes satisfy the simultaneous coverage, color-count and deletion test of §2. This depends just on the marked set, and is increasing in it. For color counts assume `x−2a/log 5` small as in that section.

**Digit estimate.** First take p uniform on the units at each trial `q²`, independently. The probability of a mark at a given R is `1/q`. At each q the marks are mutually exclusive across the labels by their size. The sum of the probabilities at one R is `Λ=τ w+O(log w)` by Mertens (the primes of W removed cost `O(L exp(−w²))`). Exactly n marks has probability

    (1+o(1)) exp(−Λ) Λ^n/n! = L^(−I_τ(x)+o(1)).                    (7)

Indeed, conditionally, the list in random order is obtained by n independent prime draws weighted by `1/(q−1)` conditioned to be distinct. The repetition probability is `O(n² exp(−w²))`; the total weight differs from Λ by `O(exp(−w²))`, and the no-mark product is `(1+o(1))exp(−Λ)`. Use the exact Λ for the relative asymptotic in (7); replacing it by `τw` costs a factor `L^o(1)` in the log-exponent estimate by Stirling. These bounds also give the same log-exponent upper bound for at least n marks by summing the exponential-series tail, since `x>τ`.

Modulo R the independent draws are within `o(1/n)` of uniform in total variation per draw. Apply the GRH progression estimate and partial summation to `∑1/q` in the band: the error per unit class against its average is `O(w^A exp(−w²/2))` for an absolute A before removing W (integrate the `O(√u log²(uR))` counting error against `1/u²`); deleting W and replacing `1/q` by `1/(q−1)` are negligible as above. Summing over `R−1=L^{O(1)}` classes preserves the conclusion. Thus §2 and (7) put the single-label event probability at `L^(−I_τ(x)+o(1))` uniformly. Write T for the number of successful labels and `μ=𝔼T=L^(γ+o(1))` in this model.

**Many successes, including the prime transfer.** In the model the expectation of a product of nonnegative functions of the individual marked sets, all increasing or all decreasing, is at most that for independent labels of the same marginals. Replace the exclusive marks by independent ones at one q, with everything else fixed: relative to the product with no mark, the comparison reduces to `1+∑u_i≤∏(1+u_i)` for `u_i≥0`, or `1−∑u_i≤∏(1−u_i)` for `0≤u_i≤1`. Zero factors follow by continuity. Iterate. In particular for `ξ=L^β′/μ<1` the model gives

    𝔼(1−ξ)^T ≤ exp(−L^β′),        𝔼 binom(T,j) ≤ μ^j/j!.

Use the even Bonferroni upper truncation through `H_B=2⌈5L^β′⌉` in ξ. Indeed, conditionally on T, thin the successes independently with probability ξ. The chance none are retained is `(1−ξ)^T`; the ordinary even and next odd Bonferroni bounds differ by `ξ^(H_B+1) binom(T,H_B+1)`. Thus the model excess is at most `(ξμ)^(H_B+1)/(H_B+1)! ≤exp(−2L^β′)`. We transfer the truncated polynomial, not the assumption of independence, to primes in the prescribed progression.

Here are details uniform even at this growing order. For an intersection of `j≤H_B` tests take the set S of all marks `(R,q)` on those labels. The intersection indicator F is a Boolean function of S. Expand in subset indicators by Möbius inversion, keeping degrees `<m_B=⌈K w H_B⌉` for a large fixed K. The coefficient on a set of size i has absolute value at most `2^i`. On all S the absolute truncation error is bounded by

    (1+3^(m_B)) binom(|S|,m_B).

The error is zero for `|S|<m_B`. Otherwise the **retained** part has absolute value at most `∑_{i<m_B} 2^i binom(|S|,i) ≤ 3^(m_B) binom(|S|,m_B)` by `binom(|S|,i)≤binom(|S|,m_B) binom(m_B,i)`. Add `|F|≤1` for the asserted error. In the model the expectation of the majorant is at most `(1+3^(m_B))(e H_B Λ/m_B)^(m_B)` by exclusivity and independence across q. This is `≤exp(−K₁ w H_B)` for arbitrarily large fixed `K₁` by the choice of K. It absorbs even the `exp(O(w H_B))` choices of label sublists.

For both the truncated indicator and its positive error majorant, nonzero products require at most one label per q. Each is a union of classes modulo W times at most m_B trial-prime squares, with the original progression imposed. The number of terms, absolute coefficients and number of classes per term are all `P^o(1)`: their logarithms are `O(w H_B+m_B(w+L^τ))=o(L)` since `τ+β′<1`. By CRT the normalized main terms are exactly the digit probabilities. The GRH error `O(√P log²(PW∏q²))` per class, summed absolutely and divided by `(Li(2P)−Li(P))/φ(W)`, is `≤P^(−η+o(1))`; the same estimate normalizes the progression itself. This proves that the upper bound for the actual mean of `(1−ξ)^T` is `≤2 exp(−L^β′)` eventually. Consequently `T≥μ/4` except on a relative proportion `≤exp(−L^β′/3)` by Markov, since `ξ=o(1)`. No divisibility of the unobserved complementary factor was assumed.

## 4. Supplying the labels

For A take `Q=L²w⁸`. Each of X and Y specifies one reduced class modulo `4ℓ`: R is `3 mod 4` and `−a₀` or `−1/a₀ mod ℓ`. GRH gives `J≍Q/(ℓ w)=L^(1+o(1))` primes per class in `(Q,2Q]` since `√Q log² Q=o(Q/(ℓ w))`. Take `a=2` and choose `β′>β`, `τ<1−β′`, `x>h₀` arbitrarily close to their respective boundary values `β,1−β,h₀`. This is possible in §3 since

    1−I_(1−β)(h₀) > β   iff   h₀ < e(1−β).

The fixed slacks can therefore fit (2), its color bounds and the stated exception after a union bound over the two faces.

For B take `Q=L^α`. Here `α<2`, so we do **not** invoke pointwise GRH dominance at a given class. For all but `o(ℓ)` unit classes modulo `4ℓ` the required count is `≍Q/(ℓ w)`. Indeed the sum of squared deviations from the common main term is `O(Q log⁴Q)` by character orthogonality and the GRH prime character-sum error, costing `O(ℓ² log⁶Q/Q)=o(ℓ)` exceptions. This holds for the two required classes together off `o(ℓ)` values of `p mod ℓ`. In STEEP §2's population p is asymptotically uniform on the allowed classes: use `W=840∏_{7<q≤ℓ}q≤P^.00003` over primes and the same GRH estimate on each reduced progression. The allowed classes at ℓ are its `(ℓ−1)/2` nonsquares. Now apply §3 on each remaining progression with τ close to 1, x just above `√5` and `β′` sufficiently small. The limiting exponent is `α−1−I_1(√5)=√5−2`. This proves the lower half of (3).

## 5. Upper counts: marking only the overdrafts

Average now over the full population of B, with probabilities and expectations normalized by its size `≍PΔ/L`, `Δ=2^(−#{primes 7<q≤ℓ})` (STEEP §2). By STEEP §1, outside a negligible subset **any** linked (1) with `B(M)≤L^b` requires `L^1.03<R<L^2.7` on either face; this is where its all-height tail is needed. It thus suffices to estimate **in the original population**, without any conditioning on the STEEP exclusions, counts of labels with `L<R≤L³`. Use dyads `Q≤R<2Q`, `Q≥L/2`. We give the changes to the weighted slot count of STEEP §§3–5, including the treatment of the larger number of slots.

Use two configurations:

* **Pair**, (1) only, two coordinates `r,s`;
* **Overdraft test**, (1) and (4), three coordinates `r,s,t`, with fewer than `δw` primes in (5), `δ=10^−4`.

Give every prime occurrence of Z a column in the following list, where `e_i` are coordinate vectors:

    pure:   0, ±e_i ;     mixed (three coordinates only):  ±e_i ±e₃,  i=1,2.    (8)

Indeed the first two ratios use disjoint occurrences; t can be laid on top, using **free** occurrences first at each prime. Thus the large primes other than p used by mixed columns are exactly those in (5). Group occurrences by column, including the unused slot 0. In X keep the single p aside and record its column z, possibly 0; `p∤N` by `R<p`. Factor out of N

    D=lcm(ℓ,B(M),B(V)) ≤ L^(2b+1),

omitting V for the pair. This is possible since p cannot occur in either small reserve. Specify the distribution of D among the columns, M and V, all at cost `≤d_div(D)^A₀` possibilities with `d_div` the divisor function and A₀ absolute. Denote the residual slot integers by `U_i`; then `N=D∏U_i`. Call slots long when `U_i>L^16`, short otherwise. Let m be the number of long pure slots, h the number of long mixed ones, `m_*=m+h≥1`.

**Rank.** Before inserting p each column of (8) gives the exponents in the coordinates. In X translate the columns by z since `p≡4N (R)`. In Y append a final 1 to each column, imposing `4N≡1 (R)`. Put `ρ=0,1` respectively, and write `k+ρ` for the rank over ℚ of the resulting long columns. Thus k bounds the affine dimension of the original long columns; in X their affine span together with `−z` has dimension k. Fix R, D and its data, and all short slots. There are

    ≪ j R^(m_*−k−ρ)                                                   (9)

choices of long residue classes. Here take `j=1` for the pair. Indeed there are at most four residue choices for r,s and at most j for t by cyclicity at odd prime powers. For each, the coordinate equations and the Y product, when applicable, are monomial equations with bounded exponents. Fix all but independent pivot columns. A nonzero minor via its adjugate fixes a bounded nonzero power of each pivot; again use cyclicity. These are unit classes throughout.

We mark a **short relation** when a coordinate is zero on all original long columns and also on z in X. Its rational value is then known without p or R. Thus R divides a nonzero integer: clear denominators in the square equation of that coordinate or in (4), which excludes equality. Its absolute value is `≤L^(O_b(j))`, so there are at most `O_b(j)` choices of R in the dyad at these fixed short data. Here we use prime powers: each base contributes at most one power to the dyad, and the total log of those powers is `O_b(jw)`.

## 6. The weighted estimate

Set `Y₀=exp(L^.1)`, `λ=.01`, and put `ω_{>Y₀}(n)=#{q prime:q|n,q>Y₀}`. For `0<θ≤1` fixed, weight a slot factorization by

    θ^ω(N) ∏_{mixed slots i} λ^ω_{>Y₀}(U_i).

On an overdraft test witness the second factor is at least `λ^(8δw)=L^(−8δ log 100)` since there are eight mixed slots, and D contains no such prime. The coefficient controlling the first moment is

    C₀=m+(.1+.9λ)h ≤ m+.88.                                        (10)

For fixed data of D and fixed short slots with product S, the expected weighted count for **one** prescription of all long classes, specifying a largest slot, is

    ≪ R^(ρ−m_*) L^(θ C₀−1+o(1)) · d_div(DS)^A₀/(D S).                     (11)

Only classes satisfying `4N≡1 (R)` in Y are used. Estimates are uniform for the finitely many θ below; A₀ can change between uses.

**Derivation of (11).** Leave the largest slot H until last, `N=F H`. Its range lies in an interval of length `O(U₀)` with `U₀=P R^ρ/F ≫ P^.06` for a possible tuple: there are at most 15 slots and `D≤L^(2b+1)`. The input p is `4FH−R` or `(4FH−1)/R`. With the class at R imposed, require p to be a nonzero square at `7<q<ℓ` by exact CRT, omitting primes of FR. The cost in density is at most

    O(Δ · 2^ω_{≤ℓ}(F)),

since each retained proportion is `(q−1)/(2q)`, R has just one base prime, and the condition at ℓ has been dropped. The CRT step in H is at most `R P^.00003`, so enlarged intervals of progression indices of comparable length are at least `P^.05`.

At `ℓ<q≤P^.0001`, `q∤FR`, sieve out `p=0` and give `H=0` weight `θ λ_q`, with `λ_q=λ` when H is mixed and `q>Y₀`, otherwise 1. The two classes are distinct. As in STEEP §3 one can forbid the latter class independently with probability `1−θλ_q` and average the Selberg upper-bound sieve of dimension at most two. Level `P^.01` suffices: for each choice of exclusions the local density is at most `2/q`, and the CRT rounding contribution `≪∑_{d≤P^.01}6^ω(d)` is negligible on each enlarged interval. The resulting product `∏(1−(2−θ λ_q)/q)` is

    ≤ L^(−2+θ c_H+o(1)),        c_H=1 (pure),  .1+.9λ (mixed),

by Mertens since `log log Y₀=.1w`. The omitted primes of F cost only `L^o(1)` (`∑_{q|F}1/q=O(log w)` by Mertens, splitting at `L²`); small primes through ℓ likewise in this product. Discarding weights on H at other primes only enlarges the bound. Keep `θ^ω(F)` and the remaining mixed weights. After normalization by `≍PΔ/L`, this gives

    ≪ R^(ρ−1) L^(θ c_H−1+o(1)) · 2^ω_{≤ℓ}(F) θ^ω(F)/F
       · ∏_{mixed i other than H} λ^ω_{>Y₀}(U_i).

Each remaining long slot contributes at most `R^−1 L^(θ c_i+o(1))` in the required class, with `c_i` defined like `c_H`. Indeed, at the other product f fixed, the multiplicative weight from `2^ω_{≤ℓ} θ^ω` has local prime-power values 1 at primes of f and `2^[q≤ℓ] θ` elsewhere; for a mixed slot multiply additionally by `λ^[q>Y₀]`. These uniformly bounded prime-power weights satisfy Shiu's hypotheses as in STEEP §3. On dyads of size `T₁≥L^16/2`, `R≤T₁^.3`, the harmonic bound from Shiu is

    ≪ (R log T₁)^−1 exp(∑_{q≤2T₁} weight(q)/q).

Primes of f and primes through ℓ cost `L^o(1)` uniformly. Summing dyadically, write `y=log T₁`. For a pure slot the sum apart from `L^o(1)/R` is bounded by the integral of `y^(θ−1)` through `O(L)`. For a mixed slot use this up to `L^.1` and `L^(.1θ(1−λ)) y^(θλ−1)` beyond. This gives the stated costs, independent of the remaining slots. Removing the long slots successively leaves at most a divisor power on DS. This proves (11).

**Summation.** The short costs incl. choices of D and its data sum to `≤L^o(1)/ℓ`: by submultiplicativity each harmonic sum through a fixed log power costs at most a fixed power of w by the Euler product for divisor powers, and `ℓ|D` extracts `1/ℓ`. For either configuration, fix its slot pattern, z if applicable, and j and sign if applicable. Let E be 1 when using a short relation, 0 otherwise. Summing (11) over the dyad using (9) gives total first moment

    ≤ L^(θ C₀−1+o(1)) Q^(1−k−E) · O_b(j²)/ℓ.                         (12)

When `E=1`, sum over R **after** fixing the short data, using `O_b(j)` choices rather than `O(Q)`. The bound (11) was uniform in compatible residue prescriptions.

Also for fixed `1≤v≤3`, per R,

    𝔼[1_{ℓ|N} v^ω(N)] ≤ L^(v−1+o(1))/ℓ.                               (13)

Use (11) with D just ℓ, three pure slots, weight `θ=v/3` and no root condition. There are at least `3^ω(N/ℓ)` ordered factorizations by allocating entire prime powers; the missing factor at ℓ is bounded. When `m_*≤3` slots are long there are at most `R^(m_*−ρ)` long classes by the product in Y. Thus (11) gives (13).

## 7. Saddle and degeneracies

Take `C≥C₀`, `C≥1`. With `0<u<1`, put `θ=C^(u−1)`, `v=C^u≤3`. For each hit, the weighted count at that R is at least `θ^ω(N)` times the mixed lower bound. Apply Hölder over the **joint** sum over R and probability over p to (12) and (13), with powers u and `1−u`: `θ^u v^(1−u)=1`. Thus the expected number of hit labels for this pattern in the dyad is

    ≤ L^(C^u−2+loss+o(1)) Q^(1−u(k+E)).                            (14)

For `u=1` use (12) directly with `θ=1`, without a constraint on v. We used `ℓ≍L`. The loss is zero for pairs; for overdraft tests use `8δ log 100 + .003 < .0067`, allowing the mixed lower bound and also summing the `O_b(j²)` losses for `j≤L^.001`. There are boundedly many sign and slot patterns apart from j.

Here are the ranks and choices. For rank zero the long columns are all the same point of (8), hence just one slot. It omits a coordinate (a mixed point uses two of three); in X `−z` is that same point. Use `E=1`. For rank one all points lie on a line. No line has more than three pure points, and three force a coordinate axis. In three dimensions even **two** pure points force that line into a coordinate plane; all its points, including `−z` in X, omit the corresponding coordinate. Likewise in dimension three at rank two, four or more pure points force a coordinate plane: among four there is either 0 or an opposite pair, hence the plane passes through 0, and it then contains two coordinate axes. These assertions are for affine spans, so also apply on Y.

* **Pairs.** For `k=2` take `C=5,u=1/2,E=0`. For `k=1,m=3` take `C=3,u=1/2,E=1`. For `k=1,m≤2` take `C=2,u=1,E=0`, and for `k=0` take `C=1,u=1,E=1`. Thus (14) is at most `L^(√5−2+o(1))`. Markov with fixed exponent slack after summing `O(w)` dyads gives the upper half of (3).
* **Overdraft tests.** In each line `u(k+E)=1`:

  |case|C|u|E|
  |---|---:|---:|---:|
  |`k=3`|7.88|1/3|0|
  |`k=2,m≥4`|7.88|1/3|1|
  |`k=2,m≤3`|3.88|1/2|0|
  |`k=1,m≥2`|3.88|1/2|1|
  |`k=1,m≤1`|1.88|1|0|
  |`k=0`|1.88|1|1|

  The values dominate (10), and `C^u<1.990` throughout. After the loss this bounds the probability of a violation by `L^(−.0033+o(1))` per dyad in the counted range. Summing and adding STEEP's `o(1)` exception gives `o(1)` for **any** violation of (5), without claiming that rate outside the range. This proves B.

## 8. What would still have to be forced

**Assessment.** At one prime the coverage event of §2 on just one linked label suffices. The digit argument counts the actual primes realizing such events, even after a progression has been fixed. The marked primes are much larger than the label range; each concerns only one label, and their presence has not been forced at the given p. With η fixed, (2) gives no conclusion beyond `W≤P^(1/2−η)` or for single primes. Within its range no pin of A can force a simultaneous miss throughout the progression. The spare-slot obstruction coexists with full two-coordinate coverage, so it alone cannot certify a miss either.
