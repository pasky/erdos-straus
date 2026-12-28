# z120 SYNTHETIC — exact localization and the price of positive support

## §0

Result: For each fixed polylog enlargement, at every sufficiently large prescribed prime p≡1 (24), polynomially many selected forced prime offsets q (even in a sublinear band) share all but boundedly many letters as primitive roots and miss throughout the enlargement; one signed lift attains all selected targets with legal marginals through just under half the shared letters, at sharp first-order variation cost for small tests.
Second result: For the honest Boolean-label selector of §7 the least number of homogeneous digit ambiguities one must allow before charging the box, at a prime offset `q≡3 (4)`, is exactly half the minimum digit-group order of an actual hit. It can be `(q−1)/2` at a successful window.
Label: PROVED (finite results, elementary apart from ordinary Kummer theory, finite-dimensional duality and Markov's polynomial inequality; §§5–6 and §8 family relative also to Dirichlet GRH as in `notes/z84/LIT_SCOUT.md` §2, the usual prime number theorem for characters thereunder, Mertens and quadratic reciprocity; formal deductions §7 from the stated label and entropy axioms); CONDITIONAL for application inside the unverified manuscripts; CERTIFIED (controls §§4,8,13,15, author exact engine; see reviews for independent coverage); Assessment (transfer).
Scope: Selected late windows, **not all windows**, and a specified localization and support test, not a no-go for synthetic arithmetic cohomology. Neither a proof nor a disproof of ordinary ES. No priority claim.
R2 result (§§10–14): For primes p≡1 (8) and **any prescribed** sufficiently large nonresidue prime Q, a linked square-denominator packet with shift and root radical polynomial in Q, ≤3 root primes including Q, and `log(1+cap) ≪ (log log Q)^C` simultaneously. Full projected gain on this capped budget despite a power-size ambiguity cost before projection. On the literal budget the same construction retains a large exact prime component but only pays the other components up to odd torsion.
R2 label/scope: PROVED rel. `notes/z85/CAP.md` Lemma S and its inputs, Gallagher (G) as in `H4_NOT_POLYLOG.md`, Linnik, primitive multiplicative large sieve, PNT and quadratic reciprocity. No GRH or manuscript input for the packet. Not bounded cap, not ES; the shift need not be ≤2p. Repository comparison only.
R2 literal test (§§15–16): Failure of a fourth-root lift on positive kernel relations of length ≤3 forces an actual signed hit by binary circuit rounding (PROVED, elementary); on a family of selected prime windows this works while the minimum support of a hit is `≍√log p` distinct prime axes (PROVED rel. (G), Linnik, PNT and divisor bound). No uniform supply of these circuits claimed.
Review: cross-model (Opus 5.5, scoped to the sections audited at `4e3cc6b04`: [SYNTHETIC](../../data/z120/xreview/REVIEW_SYNTHETIC_OPUS.md), [SYNTHETICB](../../data/z120/xreview/REVIEW_SYNTHETICB_OPUS.md)).

> **Erratum (z120, Dec 28):**
>
> * §2 uses the classical approximate inclusion–exclusion / polynomial approximation of OR method (compare Linial–Nisan, *Approximate inclusion–exclusion*); no priority claim for the inequalities. In the repetitions bound require legal **joint** tables on the union of one ≤d-set per copy, for **every** such choice.
> * §3 uses the signed rectangle index (I:833–845), not clipped length. In §5 n₀−|J|≤(s−1)/δ, giving at most 2+(s−1)/δ+1/δ further prime factors.
> * §7's manuscript interpretation is formal relative to the indicated axioms of I, distinct from its elementary finite calculation and from the GRH-relative arithmetic in §§5–6,8.
> * R2 denotes §§10–16. In §11 take γ no larger than one third of Lemma S's saving exponent; the classes 3,7 mod 8 give 3 mod 4. The period error before normalizing is O(M₀(2X)^(2j)/V), still O(V^(−1/2)) after the 2^(2j) loss.
> * The tag ℓ in §12 gives ℓ−1 distinct reduced classes mod 4Qℓ, one Linnik prime each, ≪(8Q⁵)^{L_Lin}, so even discarding primes ≤Q³ leaves enough; similarly with the tag in §16.
> * The excluded character estimate in §10 refers to characters nonprincipal only at Q, not conductors divisible by Q in (17). In §14 H=Q^{o(1)}, hence Q>4H eventually, and use §7.3 after projecting to t.
> * In §16 the probability for a nonzero coefficient c modulo h is at most gcd(c,h)/h≤|c|/h; in the dependent case use the parametrized labels. The polynomial-shift refinement of z85 B in this setting needs no GRH; this does not remove GRH from A's log₂R clause.

Triage: RECORD (proposed, R2 capped relaxation); BARRIER-SCOPED (R1)
STATUS delta: In §1B z85 B replace the unconditional `log(4x−p) ≪ U²/log U` by `≪ U` at `U=log Q`, now for **any** sufficiently large prescribed prime nonresidue Q, with `rad r=Qb` or `Qbc` polynomial in Q; same polylog log-cap scale (absolute C); z120 SYNTHETIC §§10–14, rel. z85 S, (G), Linnik, primitive large sieve. Keep z85 A and its GRH refinement separate.

## 1. Localization at full order, not a genus or quotient test

Take an odd prime p, numerator h=4 (or 8 as a control), an integer `p/h<x≤3p/h`, and for now assume `q=hx−p` is an odd prime different from p. Put `L=px`; then `(q,L)=1`. As in `notes/z112/GAIN2.md` §1, completion at this x is equivalent to opposite divisors of L modulo q: factor

    (qy−L)(qz−L)=L².

For a positive solution both factors are positive and congruent to `−L`. A positive divisor of `L²` divided by L gives a ratio `a/b` with `ab|L` after cancellation. Conversely if `a/b=−1 mod q` and `ab|L`, the two factors `La/b,Lb/a` give positive integers y,z. There is no ordering requirement on y,z. Taking only `L=x` in the **ratio** search is sufficient, giving `y,z` both multiples of p (keep px in the displayed equation). The latter implication also works at composite inputs when the stated coprimalities hold.

Write `L=∏ r_i^{v_i}` for the budget used, i=1,…,N; `M=q−1`, `G=𝔽_q^×`, `C=ℤ/M`. The question is whether

    F={e∈C^N : Φ(e)=∏ r_i^{e_i}=−1 in G}
    meets A=∏ A_i,   A_i=image of [−v_i,v_i]∩ℤ in C.                 (1)

This is the actual full-order class with the actual factor list. For clarity about the comparison in paper II, include in S the places `2,∞,q`, the primes of L and those of M. In `H¹(G_{ℚ,S},μ_M)` kill the sign at infinity and require valuations zero mod M at all finite places in S outside L. This gives exactly `C^N`. Indeed, Kummer theory over ℚ gives the power classes; outside S the unramified condition is exactly valuation zero mod M (roots of units lift over the maximal unramified extension since the residue characteristic is prime to M). Unique factorization and M even give the claim. At q the resulting localization is Φ in the unit component: Mth powers of units have residue 1 and every principal unit is an Mth power by Hensel. Thus the index of the Φ-kernel in the preimage of `{1,−1}` is 2 iff F is nonempty. This avoids treating a constant as a nonzero class of labels. It does **not** impose A. For example any nonsquare letter at `q≡3 (4)` powers to `−1`, whether or not its allowed interval goes that far.

We keep the **entire parity vector**, not just the sign of Φ. Call a word compatible if `∏ (r_i/q)^{e_i}=(−1/q)` (Legendre symbols). Let J be any n indices on which `r_i²` generates `H=G²` of order `M/2>1`. Fix all digits off J, and fix parities on J, giving a compatible product cell Y. On Y the equation of F is an affine equation in H with every variable individually onto: write `e_i=b_i+2z_i`, `z_i∈ℤ/(M/2)`; the coefficients `r_i²` are generators. Nonprimitive letters off J are not discarded from the equation. Even when `q≡1 (4)`, sign compatibility puts the residual in H.

## 2. A sharp lift/selection alternative (PROVED)

A signed lift is a **real signed measure of total mass 1 on F**. Its variation `‖ν‖` means the sum of absolute masses, not half that number. Local data of order d are the joint marginal tables on every subset of at most d digits. Their real linear span as tests consists of sums of functions each reading ≤d digits, denoted `V_d`. The number of tests is unrestricted.

**A. Selection.** Suppose `N≥2`, `1≤d≤N`. If the order-d marginals of ν are supported on the corresponding legal boxes, and

    ‖ν‖ < C(N,d) := T_d(1+2/(N−1)),                              (2)

then `F∩A≠∅`. Here `T_d(cos t)=cos(dt)`. Indeed let B count the coordinates outside their allowed sets. The polynomial

    P(B)=T_d(1−2(B−1)/(N−1))

belongs to `V_d` by expansion in the bad indicators. Every nonconstant monomial in these indicators integrates to zero, so the integral is `P(0)=C(N,d)`. On a miss `1≤B≤N` everywhere on F, hence `|P|≤1`, a contradiction. This even needs only vanishing of the joint all-bad moments, not positivity of any marginal. If the integral of P is known only to absolute error η from C, replace C by `C−η`. With only n unfixed digits and legal frozen digits, one may replace N by n.

Independently, **at `2d≥N` no variation bound is needed**. Split into complementary sets of ≤d digits. Push the first marginal by its partial product and the other by `−1` divided by its partial product. They give the same mass-one signed measure since the full equation is exact. A nonzero atom belongs to both legal images; concatenate the two representatives. This is a support statement, not a sub-half enumeration algorithm.

**B. Extension.** Fix any compatible cell Y of §1. For `2d<n`, *any* probability law λ on Y, in particular any legal one there, has a signed lift on `F∩Y` with **identical order-d marginals**. For `3d²<n` we can moreover arrange

    ‖ν‖ ≤ (n−d²)/(n−3d²).                                      (3)

These conclusions apply cell by cell to any law on compatible words. In the mixture one can read the entire cell label (all frozen digits and the full parity vector) in addition to the d digits. Thus one may start with a diffuse box law, e.g. uniform legal digits conditioned only on the correct sign of Φ, not necessarily a degenerate point mass.

*Proof of existence.* In the `z_i` coordinates, the characters supported on at most d coordinates form a basis for the complexification of `V_d` on Y. Their restrictions to `F∩Y` are independent: a difference of their frequencies has support ≤2d, whereas any nonzero character frequency trivial on the kernel of the output map has support n. In fact it is the pullback of a nontrivial character of H and is nontrivial at **each** generator. On a translate the characters acquire phases but remain orthogonal. Hence expectation under λ is a well-defined real functional on the restricted space. Extend linearly to all functions on `F∩Y`; evaluation on singleton indicators gives ν. The constant test gives its mass. This does not equate group characters before and after conditioning on parities.

*Proof of (3).* For a real f in that space before restriction, let `U=max_Y |f|` and `V=max_{F∩Y}|f|`. Attain U at z, negating f if needed. For each of the n coordinates choose a replacement which **alone** corrects z to the target, preserving its parity. For `j=0,…,n` let `g(j)` be the mean value of f after doing a uniform j-subset of the replacements. The other j's need not solve anything. This is a polynomial of degree ≤d in j: on the replacement cube expand each summand in multilinear monomials; the mean of a degree-a monomial in distinct replacement bits is `binom(j,a)/binom(n,a)`. Thus

    g(0)=U,   |g(1)|≤V,   max_{j integer, 0≤j≤n}|g(j)|≤U.

By Markov's inequality `max|g′|≤(2d²/n) max|g|` on `[0,n]`. Taking a nearest integer gives `max|g|≤U/(1−d²/n)`, so `U−V≤2d²U/(n−d²)`. This gives the asserted bound on the norm of the restricted expectation functional. Extend it without increasing norm (finite-dimensional Hahn–Banach) and use `ℓ∞`–`ℓ¹` duality. ∎

**Quantitative consequence.** At any miss with `n=N−O(1)→∞`, uniformly for `1≤d=o(√N)`, the minimum variation matching **any given compatible legal law** through order d, even with those cell labels attached, is

    1 + (2+o(1)) d²/N.                                         (4)

The lower bound follows from (2) by `T_d(cosh u)=cosh(du)`, the upper from (3). Equivalently the necessary negative mass is `(1+o(1))d²/N`, even though the law is on the *right* target and every tested marginal is exactly positive and legal. This is not a statement that a true probability law on F with legal singleton marginals can fail. The latter already gives a point.

**Quadratic tests.** Taking `d=2s` in B matches the whole Gram matrix of s-local sums under λ, including all cross terms. Thus even requiring that matrix positive semidefinite permits misses when `4s<n`. Conversely if it is PSD and the singleton marginals are legal, all marginals through `2s` are supported on legal digits (s≥1): the indicator of a tuple on ≤s digits containing a bad one has zero squared norm by positivity on atoms in that marginal and the zero bad singleton. Its pairing with every other ≤s indicator vanishes. Split any offending ≤2s tuple this way. So `4s≥N` suffices by A. This is a statement about the **specified** Gram tests only.

**Repetitions.** On j copies one could instead supply a signed lift on `F^j` matching products of arbitrary order-d tests, one test per copy, under `λ^{⊗j}`. If the minimum single-copy variation is R, the minimum is exactly `R^j`: tensor a minimizing measure for the upper bound, and for the lower take the product of a norming restricted test in the proof of B (finite-dimensional duality, including whenever the extension exists). Even without fixing λ, on a miss legal joint tables for one set of ≤d digits in each copy force variation at least `C(N,d)^j` by multiplying P. Merely requiring the one-copy marginals separately would allow diagonal repetition at constant cost. No interchange of a large-p limit with the repetition limit at fixed p is justified.

## 3. What paper I's scalar forest calculation can test

**Sources and status.** I and II below are `paper2.tex` and `paper3.tex` in the supplied read-only cache, `openai/math` at `0364b3e06d1c3b91010358658966a9ae79491f15`, Dec 25 manuscripts *Synthetic arithmetic cohomology I. Construction and Riemann–Roch* and *II. Comparison to Galois cohomology*. Line numbers refer to the TeX. Source assertions are **unverified manuscript claims**; neither the scope list in `lean/docs/387.md` nor checks of family 386 establish these internal claims here (`notes/z119/SWEEP.md` §3). No Lean build or external code execution. No theorem in §§1–2 depends on them.

I:357–389,596–735,9799–9852,35381–35463 uses real lengths: on one axis a pole of width w gives length `max(w,0)`. Already over ℚ with an archimedean bound A and a drop s at a finite prime, the normalized log count at scale K tends to `(A−s)₊`; this is not a count at K=1. Joint homogeneous equations can be enforced on representatives in I:9799ff, but the list classes are modulo negligible range. On two axes the seam is tested by intersections of **sums** of subobjects. I:736–917,8823–8886,9178–9234 claims for a forest of nonnull seams

    χ = ∑_{matchings T} ∏_{ij∈T}(−𝓔(P_ij)) ∏_{k unmatched} w_k,

with adjusted widths linear in poles and seam masses and energy a quadratic form in the seam via squared Artin Fourier matrices. The double-slot mixed difference can really measure contacts; a positive Euler characteristic is not generally a positive length in degree zero. The forest formula does not cover the general cycle term, even a triangle.

**Concrete transfer (algebra of this formula, PROVED).** Index the input data by exponent words e at a fixed p. Allow each pole and each seam to be an arbitrary **sum** of terms, each reading ≤b digits (and the cell label), with common finite Galois level after refinement. This includes separate profiles for all the prime factors, including large ones and the marked output value as a fixed parameter. Require forest validity for every word. Every scalar χ on `a` axes lies in `V_{ab}` on the cell. Indeed adjusted widths cost b, energy costs 2b by polarization on the finite span of the input profiles, and a matching pays two vertices per edge. Sum over the complete list of matchings, with zero weights killing absent edges. Products just add the costs. This statement concerns evaluating the **formula** even if conjectural; it assumes no Artin theorem for the primes below.

Conversely even rectangles realize the test in (2) up to a scalar at `a=d, b=1`: factor the Chebyshev polynomial into real linear factors and use each affine factor in B as a width. Equivalently, the span of d-axis rectangle indices with unary additive inputs is exactly `V_d`, using products of indicators. Thus the price in (4) is not caused by leaving out pair energies from an additive scalar test. It concerns **linear comparison of expectations** (also Gram matrices with the stated doubling), not arbitrary postprocessing. Even on one axis a nonlinear read of `(1−B)₊` on each word would give the exact indicator; the obstruction is then to lower-bounding its mass **over the target**. No assertion about general cohomology lengths, seam placement depending jointly on all letters, or a method keeping the actual words is intended.

## 4. Falsifiers and replay

In each of the 18 numerical stress rows of the script, take `q=hx−p` and the full `L=px` unless noted. Each such q is prime with `(p/q)=−1`. At each of these rows **the box misses**, but at least three coordinates have `r_i²` generating H, so even after freezing the other coordinates and keeping all parity digits the singleton extension in §2B works. This tests the attempted extraction, not any source theorem.

| Screen | Outcome |
|---|---|
| F1 odd `p=m²` | At a unit window `q=4x−m²` the primes of x have positive Jacobi sign at q by reciprocity (for 2 use `q≡7 (8)` if x even), as does `m²` as a whole; `−1` is negative. No compatible word on that restricted budget. This is **not** the test using proper factors of m or a denial of scaled ES. |
| F2 `8/131,8/241` | `x=38,33`, `q=173,23`, respectively. At 173 the target is itself a square; the cell test uses the correct sign. Full numerator-eight failure also replayed. A scalar/local support inference alone has no numerator-four specificity. |
| F3 `4545` | `x=1358`, `q=887`, use only x (Type II ratio). No conclusion on mixed solutions. For global Type II absence see `Z58_STRUCT2.md` and `FRONTIER.md` §4. |
| F4 14 ★ zeros and `3361` | One such miss at each of the 14 in `data/z58/screens/star_prime_zeros.txt`, e.g. `p=102001,x=25545,q=179` with five active coordinates. At 3361 use `x=843,q=11`. These misses are at one window, not at every x. In fact 3361 has `x=850,q=39`, divisors 5 and 34 opposite. |

**CERTIFIED, finite controls only** (one exact Python engine, no independent replay): `scripts/z120_synthetic.py` checks primality and squarefreeness by trial division, orders by enumeration, misses by divisor supports and all x in the smallest-denominator interval at F2. It also checks a signed lift explicitly on three active coordinates at each row. Starting at a compatible legal word, let `L_j` choose j of those three uniformly and add uniform even shifts there subject to the target. For j=2,3 any changed singleton is uniform on its parity coset; `3L₂−2L₃` restores the original singleton marginals. The script streams the shifts with common denominator `|H|²`, `|H|≤450`.

```sh
(ulimit -v 900000; timeout 12 uv run --offline --no-project python -B scripts/z120_synthetic.py)
```

## 5. Whole prime windows with almost all letters primitive, for each p

**Theorem (PROVED relative to the §0 arithmetic inputs).** For every fixed `A>0` there are constants `c,γ,η>0` such that at **every sufficiently large prescribed prime** `p≡1 (24)` and **every** `p^{1−η}≤Q≤p/2` one can select at least `p^γ` distinct primes `Q<q<2Q` with the following simultaneous properties. A forced offset here means `(p/q)=−1`. The selection may depend on Q. Even a subinterval of length `Q/2` may be specified.

1. `q≡3 (8)` is forced, `x_q=(p+q)/4` is squarefree, and `p/4<x_q<p/2`. For `E=⌊(log p)^A⌋`, the signed box on **all** primes of `p x_q` with exponents in `[−E,E]` maps injectively to `𝔽_q^×` and misses `−1`. Thus no such x completes, including via the p digit, even though the generated group is full.
2. There is a **common list J** of `n=(c+o(1))log p/log log p` distinct primes in `[(log p)^6,2(log p)^6]` dividing every `x_q`. Each is a **primitive root of order q−1 at every selected q**, not merely of large order. Each `p x_q` has only `O_A(1)` further prime factors. The odd integers `(q−1)/2` are pairwise coprime and every prime dividing them exceeds `p^γ`. The list, rows and constants may depend on the fixed enlargement exponent A.

Compare `notes/z108/POWER.md` §7: there the large factor of x is prime, the modulus rough, the enlarged injective box can have size `>k^{1−ε}` and the result controls neighborhoods as well. We do not obtain those conclusions; we instead need the **modulus itself prime**, almost all letters primitive and synchronized, and the odd orders disjoint. The first fixed J forced levels at varying inputs in `notes/z117/CAT4.md` §9 test proper quotient hits; here the prime input stays fixed, q is large and selected, and we will use **full target equalities** rather than proper quotient hits. The construction does not say these q are the first forced offsets. The sublinear option `Q=p^{1−η}` matters: at `q>x_q` the ratio test using only `x_q` would miss for the trivial size reason `a+b≤ab+1≤x_q+1` (equality `q=x_q+1` is impossible since `x_q` is odd). In the sublinear band `q=o(x_q)`; the theorem still excludes the **full** box including p.

### 5.1. Supply at one input

All logarithms are natural. Fix sufficiently small absolute `δ>0` as specified by the sieve below, and choose `0<α<min(.01,δ/10)` so small that `α A/6<δ/4`. Take `η=α/2`. Put

    Y=(log p)^6,   z=p^δ,   n₀=⌊(α/6)log p/log log p⌋.

Choose any `n₀` distinct primes `r∈[Y,2Y]`, `r∤p+1`, with `(r/p)=−1`, and let D be their product. Indeed the log-weighted count of negative primes there before the deletion is `Y/2+O(√Y log²(pY))`, deleting divisors of `p+1` costs `O(log p)`, and `D=p^{α+o(1)}`. We use throughout only the prime number theorem with Dirichlet characters under **Dirichlet** GRH (`notes/z84/LIT_SCOUT.md` §2: Lean checks reported, unrefereed; deductions here not formalized), in log weight up to X with error `O(√X log²(2Xf))` at modulus f including the prime-power removal. No Dedekind or Artin hypothesis, nor a uniform primitive-root conjecture.

Take `W=72D`. Count primes q in the chosen interval of length `B∈[Q/2,Q]`, weighted by `log q`, with

    q≡12D−p mod W,   (q/p)=−1,   m=(p+q)/(12D).

The class is a unit, `q≡3 (8)`, `q≡−1 (3)`, `m≡1 (6)`. In particular `x_q=3Dm` and `(p/q)=−1`. We sieve `m(q−1)` against primes `5≤l≤z`. For `l∤W` the forbidden unit residues are 1 and `−p`, possibly coincident: let `g_l` be their number divided by `l−1`. For `l|D`, `q≡−p` is not 1 by the deletion, and `l|m` excludes one lift of the class to `Wl`, so `g_l=1/l`.

For every squarefree d composed of these l, `d≤p^{1/4}`, the weighted count with `d|m(q−1)` is

    X ∏_{l|d}g_l + O(2^{ω(d)}√p log² p),    X=B/(2φ(W)).           (5)

Indeed the conditions select at most `2^{ω(d)}` reduced classes modulo Wd, the fractions multiplying by CRT including at lifts. Orthogonality in each class and the projector `(1−(q/p))/2` give (5): all characters twisted by the p component are nonprincipal since `p∤Wd`. The factor 2 in X is from the sign. Endpoint rounding is harmless.

Here are details that a fixed positive δ suffices. Use blocks `(z^{2^{−i−1}},z^{2^{−i}}]` intersected with `[5,z]`, `i≥0`, omitting empties. Each block has bounded total local mass by Mertens since `g_l≤2/(l−1)≤1/2`; its independent survival product is bounded below absolutely. Use the even Bonferroni upper truncation `U_i` through `2h_i` with `h_i=⌈C(1+i)⌉`; its difference `R_i` from the next odd lower truncation is the elementary symmetric polynomial of degree `2h_i+1` in the forbidden indicators. In the independent model its mean is at most `(∑g_l)^{2h_i+1}/(2h_i+1)!`, less than `2^{−i−3}` times the survival product for large absolute C. A pointwise minorant for joint survival is

    ∏ U_i − ∑ R_i ∏_{j≠i} U_j,

by telescoping the upper errors. Its independent mean is at least half the survival product, `≫1/log² p` by Mertens. Every term has `d≤z^K`, `K=∑_{i≥0}(2h_i+1)2^{−i}`; choose `δK<1/4`. Coefficients have modulus at most one since a difference block is distinguished by its odd degree. The sum of errors in (5) is `O(p^{3/4}log³ p)` by `2^{ω(d)}≤τ(d)`. Thus there are `≫Q/(φ(W)log³ p)` surviving primes q since `1−η−α>3/4`.

Now `(q−1)/2` and m have all their prime factors `>z`, including the checks at 2 and 3. Remove nonsquarefree m: counting integers `m≤p/D` divisible by some square above `z²` costs `O(p/(Dz))`, negligible since `η<δ`. Note also `m≤p/D<Q` for large p. Thus `p x_q` is squarefree and has `n₀+O_δ(1)` prime factors. Each r of D is a nonsquare at q since

    (r/q)=(−q/r)=(p/r)=(r/p)=−1.

### 5.2. From large order to full generators

Fix `s>4/δ` integral. For all but `o(Q/(φ(W)log³ p))` survivors, **every** s-subset of the primes of D generates the full group. Fix one such subset. Write `θ=1−δ/2`, `K₀=⌊p^{θ/s}⌋`. Its products with each exponent in `[0,K₀)` are `T=K₀^s` distinct positive integers. If the generated group has size at most `p^{1−δ}`, Cauchy gives at least

    T²/p^{1−δ}−T ≫ T²/p^{1−δ}

ordered collisions of distinct products modulo q. Each nonzero difference has absolute value at most `(2Y)^{sK₀}`, so has at most `p^{θ/s+o(1)}` prime divisors above Q. The number of q excluded, even on summing over the `p^{o(1)}` subsets, is at most `p^{1−δ+θ/s+o(1)}`, negligible since `α+η<3δ/4`. This averaged variable is the auxiliary q at the **fixed** p.

Since each letter is negative, any proper subgroup containing even one of them has odd index (an even index would put it inside the squares). A nontrivial odd index exceeds z by the sieve, and would contradict the order bound just proved. This proves full generation for each s-subset. Moreover every nonprimitive letter must belong to a maximal subgroup of odd prime index. There are at most `1/δ` such subgroups because the group is cyclic and its odd part is z-rough. Each contains at most `s−1` of these letters. Consequently **at most `(s−1)/δ` letters of D are nonprimitive** at each retained q. This does not claim that any one prescribed letter must be primitive.

### 5.3. Deleting all enlarged payments and coincidences

It suffices to exclude any **nonzero** word with digits in `[−2E,2E]` whose value is `±1`; the zero word is not `−1`. Write `m=u l_*` with `l_*` its largest prime (m tends to infinity). Let b, c′, j denote the digits at p, 3 and `l_*`, respectively. Substitute `l_*≡p/(12Du) mod q`. The entire word becomes the reduction of

    V = p^{b+j} 3^{c′−j} 4^{−j}
        ∏_{r|D} r^{e_r−j} ∏_{l|u} l^{e_l−j}.

Products here are over prime divisors. This positive rational is independent of `l_*` for fixed u and digits. It is not 1 for a nonzero word: only 4 contributes at 2, forcing `j=0`, then use unique factorization. The reduced numerator of `V−1` or `V+1` is therefore nonzero and of log magnitude `O(E log p)`. Each trial excludes `O(E)` possible q in the interval. There are at most `p/(Dz)` possibilities for u since `l_*>z`, and at most

    (4E+1)^{n₀+O_δ(1)}=p^{α A/6+o(1)}

words per u. This costs `≤p^{1−α−δ+α A/6+o(1)}`, again negligible since `η+α A/6<δ`. There was no independence assumption on the unknown large primes in the budget.

### 5.4. Synchronization

There are `p^{o(1)}` possibilities for the exceptional subset of nonprimitive letters in D, of bounded cardinality. Retain a common choice on `≥Q p^{−α−o(1)}` rows. The remaining letters give J with `c=α/6`. Each odd prime dividing `(q−1)/2` exceeds z and divides such a half-order on at most `O(Q/z)` rows by progression counting. Thus choosing a row and deleting all rows sharing an odd order factor costs `O_δ(Q/z)` per choice. Greedy selection gives `≥p^{δ−α−o(1)}` rows with pairwise coprime odd parts; take `γ=δ/2`. This proves the theorem. ∎

## 6. One lift on all the selected rows (PROVED)

Even if the synthetic calculation keeps **the same unknown** on the shared primes, it need not get a budget. Take the rows in §5 and choose any legal side digits on the primes outside J, fixed consistently if shared. For each q let `t_q` be `−1` divided by its side product modulo q. Choose only signs for which the simultaneous parity requirement on the shared digits is consistent: equivalently all `(t_q/q)` agree, since every shared letter is negative everywhere. This is nonvacuous with *all side digits zero*, when the required parity is odd. Start with **any** probability law on legal sign-compatible shared words `w∈{−1,0,1}^n`.

Write `K=∏_q ((q−1)/2)`, the product of the half-orders. Take **any positive even T prime to K**, e.g. the lcm of all integers through `⌊p^γ⌋`. We can require the lift to keep `e_i≡w_i mod T` on every digit and impose the simultaneous exact equations

    ∏_{i∈J} r_i^{e_i} ≡ t_q mod q   for all the selected q.          (6)

Indeed on each w put `e_i=w_i+Tz_i`, with `z_i∈{0,…,K−1}`. The residual belongs to `∏_q G_q²` by the sign condition. Each coefficient tuple `(r_i^T)_q` has order K and generates this entire product by coprimality of the odd parts. The Fourier and Markov proofs of §2B therefore apply verbatim **to the z coordinates**, with all t's imposed at once, extending the point mass at zero. Map back to actual integer exponents and mix over w. The resulting signed measure on pairs `(w,e)` has its e product a positive rational S-unit satisfying (6). Whenever `2d<n`, it has exactly the original marginals on any d whole integer digits, **even jointly with w and the entire table modulo T**; each such coordinate equals its legal value in the marginal. This last assertion is about signed pushforwards, not pointwise on the support. One could also mix over compatible choices of the frozen side digits. The joint solution itself is neither a sign ambiguity nor a change of origin. For each coefficient order dividing T the Kummer class of the shared product agrees pointwise with that of w. This last property alone does not need signed measures; even a single correction suffices.

Nevertheless there is **no** common legal solution, since not even one of the selected rows admits any payment with any legal side digits. Thus for `d=o(√n)` the minimum variation is exactly `1+(2+o(1))d²/n` to first order, by (2)–(3) applied to these n digits. For `2d≥n` the concatenation test on the joint product rules out even signed lifts with these marginals. A common solution meeting the budget would of course be far stronger than needed for ES. Here the number of selected windows is large but the number of exact lifts is not a count of **any** ES witnesses. Taking T ever larger gives a different lift, not a single small integer in a tower.

## 7. A stronger positivity that survives: nonquiet bounded labels

### 7.1. Which statements and which direction?

**Source reading (unverified claims).** Merely invoking signed weights would understate what these papers attempt.

* I:33634–33697 allows nonlinear predictions with recovery on the **support** of independent finite inputs; I:34389–34546,35184ff,35646ff upgrades exchangeable cuts to tensor powers using independence *in length* on disjoint axes. The projected systems there are positive primitive in the model-theoretic sense: homogeneous linear equations with cut membership and projection. Their length identities are not bounds on ℓ¹ norms of signed disintegrations as in §2. In particular switching to tensor powers does not by itself give the subexponential cost in that test.
* I:30472–30582,30700–30782,36161–36242,36431–36505,36550–36608,36992–37018 constructs a site with Boolean algebras. For a common positive sensor write `W(A)` for finite abelian A-valued labels **modulo quiet labels**. A finite label is a partition of unity; joint refinement implements arbitrary functions on the labels, not necessarily on their classes. The functor W is exact with entropy `δ W(A)=v log |A|` for sensor volume `v>0`. The box `B(L)` is classes locally represented on `0,…,L−1`; its entropy uses `log min(L,m)` in modulus m. The saturation quotient bound retains a fraction of the entropy of an **existing** set. II:15191–15384 even recovers Boolean cuts from stable subgroups; it does not assert that a specified nonzero class belongs to a given box.
* II:119–164,317–472,498–526,13940–13965,29933–30007,30320–30402 uses finite coefficient extensions, not simply tensoring the rational section category with a finite group. On r active axes compact comparison is claimed isomorphic below r and monic at r, not surjective there in general. With auxiliary coefficients the manuscript claims recovery of the derived localization diagram on two axes. For prescribed subgroups in local `H¹`, the columns of cocycles defining an extension give those subgroups as the kernel of change of coefficients. Injectivity at compact degree two suffices to compare the joint Selmer kernel on two axes with `W` of the ordinary kernel. Thus one really can ask for the §1 subgroup preimage of `{±1}` and distinguish its kernel at 1. This is stronger than an Euler-product average. II:29933ff's certificates use **given exact lengths** or sufficiently good enclosures. There is no estimate there for obtaining these lengths. The local valuation interval is not a subgroup in general.

The following use of W works already on a single label algebra, regardless of how the arithmetic comparison is implemented. Its **application within the constructions** is conditional on the cited properties, not inferred from any Lean scope list. In particular no passage of arbitrary nonlinear predicates through a noncanonical derived isomorphism is assumed.

### 7.2. Exact selector (formal deduction; finite content elementary)

Return to one window. We can now allow **any odd modulus** `q=hx−p>1` coprime to px. Let `G=(ℤ/q)^×`. Unlike §1, here normally **reduce each digit separately**:

    o_i=ord_q r_i,    R=∏ ℤ/o_i,    Φ:R→G,    Φ(e)=∏ r_i^{e_i}.
    D=∏ image of {0,…,v_i} in ℤ/o_i,   Z={1,−1}≤G.

These reductions are legitimate for the finite selection problem, since Φ factors through them. They are a choice of quotient of the Kummer digits, not information promised by a derived isomorphism alone. Call `w∈D−D` with `Φ(w)=−1` a hit; the **unsigned** box D is used on labels so the difference pays precisely the signed budget once. Write `[D]` for classes locally represented by D-valued labels in `W(R)`. Consider the image in `W(Z)` under `W(Φ)` of

    [D] ∩ W(Φ⁻¹Z).                                                (7)

It is zero on a miss and **all** of `W(Z)` on a hit. For if projective output in `G/Z` is quiet, on a miss the full output is a function of its projective output on D, hence quiet. Conversely choose two words in D with quotient of outputs `−1`. Switching between the two with an arbitrary bit makes the projective output constant and realizes the bit in `W(Z)`; the constant part of the full output is quiet. These arguments use actual finite functions before taking classes and work on each local representative. In particular the choice of a nonzero bit forces genuine support without treating a constant as nonzero. Taking a bounded representative for a **signed** interval instead would double the budget in this proof.

### 7.3. Can the cost of imposing the boxes be charged to the sign?

Here is the obstruction even allowing auxiliary linear calculations, projection, and a prescribed amount of hidden witness data. Use the following axioms of I:30472–30582,30700–30782,36161ff: the label description and exactness above, additivity of δ on short exact sequences of reduced abelian sheaves, monotonicity on subsets, and

    δE ≤ δY + δ(E×_Y 0),     δA ≤ e(A:E)+δE                    (8)

for maps `E→Y` of reduced sheaves and `E⊂A`, respectively. The second follows by imposing E and then zero; e is the supremum of the cost over pullbacks, **not** negative log probability. We need only the lower bound for e. In fact for a group A and a reduced subset E these axioms with I's `e(A:E)+δE≤δ(A−E)` give equality since `A−E=A`.

Choose any hidden subgroup `L₀≤ker Φ`, quotient `π:R→R/L₀`, induced `Φ₀`. Let A be **any** reduced abelian sheaf of finite entropy with homomorphisms

    f:A→W(R/L₀),    g:A→W(Z),    W(Φ₀)f = inclusion ∘ g.

To be legal require `f(a)∈[πD]`, i.e. admit an unsigned bounded representative *after* hiding `L₀`. Take E to be this reduced subset of A, or any smaller reduced subset. The proposed sufficient estimate is

    e(A:E) < δ(gA),    equivalently here    δE > δA−δ(gA).        (9)

It forces a nonzero bounded output by (8), hence a hit by the reasoning of (7). It is important that the cost here is imposed on **A**. Imposing existence of *some* lift directly on the sign output may be cheaper.

**Hidden-subgroup lemma (PROVED from the axioms).** Suppose the exponent of `R/L₀` divides `2m` with m odd; in particular this holds for every prime `q≡3 (4)`. Then some such additive test satisfies (9) **iff**

    there exists w∈D−D with Φ(w)=−1 and 2w∈L₀.                    (10)

*Proof.* Let `K=ker(2f)`. Since `mA⊂K` and m acts identically on the bit output, `gK=gA`. In the absence of (10), `g(E∩K)=0`. Indeed take a representative valued in πD. Its double is quiet and so is its projective output. Any two letters with the same two readings lift to `d,d′∈D` with `2(d−d′)∈L₀` and `Φ(d−d′)∈Z`, hence have identical output by absence of (10). Thus the output is a function of two quiet labels and is quiet. Now (8) applied to `2f` gives

    δE ≤ δ(im 2f)+δ(E∩K) ≤ δA−δK+δ(K∩ker g) = δA−δ(gA).

Conversely for (10) take `A=W(Z)` and `g=id`, with f induced by sending `−1` to `πw`. This is a homomorphism since `2πw=0`. With `w=d−d′`, add the quiet constant `πd′` to get representatives in πD for every input; take `E=A`. ∎

There is a finite version with no manuscript hypotheses: for homomorphisms of ordinary finite groups `f:A→R/L₀`, `g:A→Z` with `Φ₀ f=g`, use `E={a:f(a)∈π(D−d′)}` with any `d′∈D`. If (10) fails then g is constant on every `2f`-fibre in E. Each fibre thus contains at most `|K|/|gA|` elements of E, so `|E|≤|A|/|gA|`. The converse, choosing d′ as well as the maps, uses the same two words. More generally the sheaf proof gives a necessary condition `2^a w∈L₀` if the group exponent divides `2^a m` with m odd, by replacing `2f` by `2^a f`.

Consequently for a prime `q≡3 (4)` the minimum possible `|L₀|` in (9) is exactly

    min_{hits w} ord_R(w)/2,                                      (11)

with empty minimum infinite. Each hit has even order; (10) forces inclusion of `⟨2w⟩`, and taking precisely that subgroup suffices. This quantity is about **which kernel directions are forgotten before charging**, not the number of auxiliary variables or computation time.

**No hidden directions (`L₀=0`), arbitrary odd q.** Necessarily `−1` is generated by the *paid* axes `2v_i+1≥o_i` (`notes/z84/BUDGET_MULTI.md` §2). Suppose not. Project f to the other axes, calling the result `f′` with image B. Then `ker f′⊂ker g`, by exactness since the paid image subgroup intersects Z trivially; hence g factors through B. On `E∩ker(2f′)` all the unpaid classes are zero: doubling is injective on each unsigned alphabet `0,…,v_i` when `2v_i+1<o_i`, so a quiet double implies a quiet letter. Thus

    δE ≤ δ(2B)+δ(ker f′) ≤ δB−δ(gA)+δ(ker f′)=δA−δ(gA).

The second inequality uses that the induced bit map kills 2B. For **prime q** this necessary condition is also sufficient: the subgroup generated by the paid letters has even order if it contains `−1`, so at least one of its generating letters has even order. Its digit `o_i/2≤v_i` pays `−1` all by itself. Its order in R is two, so the bit construction works. Thus for prime q the test with no hidden directions on **reduced** digits is equivalent to one individual prime-power axis paying, i.e. `r_i^j≡−1 mod q` for some `1≤j≤v_i`. With unreduced `ℤ/(q−1)` digits the order in (10)–(11) must be taken there instead; e.g. at `q=7`, `r_i≡−1`, budget one, digit one hits but has order six, not two. This normalization matters.

This calculation allows arbitrary further equations, masks or sensors in constructing A and the additive maps, provided the indicated outputs live in the common label algebra. It does **not** exclude a direct bound after projection, a nonadditive choice of representatives, or a method comparing genuinely different equations on several windows.

## 8. Positive and negative tests of the cost threshold

**Finite (CERTIFIED as in §4).** The `paid_scan` in `scripts/z120_synthetic.py` includes composite q and the p digit. Across every `p/4<x≤3p/4` at `p=193,2521,66529` the paid subgroup in §7.3 never contains `−1` (respectively 96, 1260, 33264 windows), though the full signed test succeeds at 3, 8, 26 values of x. The scan requires only powers through `2v_i+1` and exact multiplication of the paid subgroups. These inputs are the known b=1 exceptions (`B1_LINE.md`), not new zeros of ES. At 2521, `x=638,q=31`, the two letters 2 and 29 are already opposite. This explains how the honest selector (7) survives when the no-hiding cost does not.

**The gap can have power size on successful windows (PROVED relative to the §0 arithmetic inputs).** For arbitrarily large prime `p≡1 (840)` there is a forced prime window `q≍p^{1/30}`, `q≡3 (8)`, with `px` squarefree and exactly two opposite signed words (inverse to one another). Both hit, but (11) costs `(q−1)/2`. Here **p varies**; this is a stress test of the method on successes, not a source of a hit at a prescribed p.

Take a large prime `q≡3 (8)`, `q≡1 (105)` (fixed-AP PNT). Choose a generator g modulo q. Plant distinct primes `r,s∈[q³,2q³]` with residues `g,−g`, respectively, available by the Dirichlet GRH estimate of §5.1. We will have `x=rsT` with T squarefree and coprime to rs. A word with digits `a,b,c` at r,s,p and `j_l` on the primes of T, all in `{0,±1}`, has residue

    4^c (−1)^{b+c} g^{a+b+2c} ∏_{l|T} l^{j_l+c}               (12)

because `p≡4rsT`. If all `j_l=−c`, the only hits can be made `c=0,a=−b=±1`. In fact any nonzero exponent of g in (12) between −4 and 4 excludes at most four possible generators per digit triple when avoiding `−1`. Choose g avoiding these finitely many values *before* planting r,s; `φ(q−1)→∞`. At zero exponent, `c≠0` would give `a=b=−c` and `4^c≠−1`; `c=0` gives the stated pair or the trivial word.

Put `P=q^{30}`. Take primes `P<p<2P` with `p≡1 (840)`, `p≡−q mod 4rs`, `(p/q)=−1`. The first two congruences agree modulo 4 and specify one reduced class modulo `840rs`. In `T=(p+q)/(4rs)` the primes 2,3,5,7 are absent by the digits above. Sieve T free of primes `≤P^ε` for sufficiently small absolute ε. In detail the base log mass is `P/(2φ(840rs))` from the class and sign, with the same error per class as in (5) with P replacing p. At primes `7<l≤P^ε` take `ε<1/30`, so `l<q,r,s` and one unit class `p≡−q mod l` is forbidden. The very same block argument as in §5.1 through level `P^{1/4}` with `εK<1/4` (K the sieve constant there) gives `≫P/(rs log² P)` primes: the total log-weight error `O(P^{3/4}log³ P)` is negligible since `rs≍P^{1/5}` and the q twist stays nonprincipal. Counting possible integers `T≤X=P/(rs)` removes repeated factors or occurrences of r,s at cost `O(X(P^{−ε}+1/r+1/s))`.

If some `j_l+c≠0`, write `T=l u`. For each u and digit choice, (12) forces l into at most two classes modulo q since `1≤|j_l+c|≤2`. The other factors have at most `1/ε` occurrences, so there are only `O_ε(1)` digit choices. Even counting integers l costs in total

    ≪_ε ∑_{u≤X/P^ε} (X/(uq)+1) ≪_ε X(log X/q+P^{−ε}),

negligible. Each T determines p. Thus only the intended pair remains. Its order in the **digit group R** of §7 is `q−1` because the r coordinate has order `q−1`. This proves the claimed price. ∎

## 9. Return to the manuscripts and next lead (Assessment)

`notes/z117/MACH386.md` §§5,7–9 isolated loss of a constant on positive bands, lack of alignment across auxiliary primes, and invariance of some measurements under relabeling or high-order jet lifting. Neither signed extension above moves the marked output or needs a different answer at each auxiliary prime: (6) is imposed **on every atom, simultaneously**. The fault is negative mass. In contrast (7) uses the sign as a *varying* label; a nonzero output there really selects a positive integral point. Its zero/full dichotomy does not need the manuscript's much deeper rigidity machinery.

The closest box estimates I found are I:36550–36608 and II:17531–17659,18165–18254. The latter uses, for specific projectors at width budget B and `H≥S`, a cost `O(B((S/H)log(2+H/S))^{1/3})` to expand from input side S to output side H. Uniform decay at large side ratio, with compatibility at every modulus and support hypotheses, can yield an integral projective arrow. This is substantial positivity about **representatives**, not just a rank over a field. But for (7) a simple prime gives side **two**, not a side tending to infinity. Already in the elementary bin argument with a binary input, a side-two bin has to drop its last digit to prevent crossing bins for both input values, losing half the available digits on an even modulus larger than two. Splitting to ever larger sides with vanishing cost would change the problem. More fundamentally, even perfect estimates giving (9) *before forgetting any directions* could never certify the three actual successes tested in §8 (one or more good windows at each of the three inputs). After unrestricted projection the sign cost is zero or the whole bit by (7); estimating it then is an arithmetic question and not a consequence of the additive comparison.

**Most concrete remaining lead.** Seek an estimate on **projected** cost that exploits a common family of kernel translations without paying separately for each chosen lift. For instance, for a proposed relation `g:A→W(Z)` and bounded subset E the desired gain is `e(gA:g(E)) < δ(gA)`. A bound obtained just by imposing E on A first is limited by §7.3. To separate the tasks, require a proof effective on windows of §8 with no paid singleton and with the option of quotienting out order `≍q` in the kernel, using only factor data rather than a prechosen opposite pair. A further step would still have to force such gain at **some** window for each p, distinguishing the actual 4-windows from the failures for 8. No such arithmetic lower bound or standard-conjectural ES transfer was found. All costs, projected or not, refer to one and the same finite valuation budget; none of the many misses above is evidence of an ES counterexample.

## 10. R2: a short lift at a prescribed prime, with at most three active letters

**Theorem P (PROVED relative to the R2 inputs in §0).** There are absolute constants C and M with the following property. Let `p≡1 (8)` be prime, and let Q be **any** sufficiently large odd prime with `(Q/p)=−1`. There are odd positive integers s, m, H with

    s = Qb or Qbc,    b,c distinct primes different from p,Q,
    s,m ≤ Q^M,        H>1 odd,     log H ≪ (log log Q)^C,
    m≡3 (4),          m | s^H+1,  (m,p)=1,
    s | K=(p+m)/4,    (s,K/s)=1.                                 (13)

There is even a prime `t|m`, `t≡3 (4)`, `ord_t Q>Q`, with `Qb≡−1 mod t`, `c≡1 mod t` if present. No assumption `Q<p` or `p≤Q^{O(1)}`. Neither H nor the choice of its synchronizing prime pool needs an estimate on characters whose sole nonprincipal component is at Q. The onset is not evaluated.

**Packet.** Put

    x=K,    y=pK(1+s^H)/m,    z=y/s^H,    r=s^((H−1)/2).

Then `1/x+1/y+1/z=4/p`; x,y are positive integers and z is positive of **reduced** denominator `r²` because at each prime of s the valuation of y is exactly one. Also `(r,2p)=1` and `rad r|y`. Thus `log(1+cap) ≪ (log log Q)^C` at the **same** shift `m≤Q^M`, and even `log log r ≪ (log log Q)^C`. The absolute exponent C is not optimized. At the least nonresidue this improves the simultaneous unconditional window in `notes/z85/CAP.md` B, which has `log m ≪ (log Q)²/log log Q` and needs Dirichlet GRH in that argument for `log m ≪ log Q`. It also bounds the support and keeps the specified prime **in the root**, compare the one-prime polynomial-*cap* bound of `notes/z81/CAP_ZERO.md` P. There is no improvement here of z85 A's single-prime rate in terms of `rad n`.

**Idea.** Use Q as a digit of the *root*, not as a component of the offset to be repaired after factoring K. In the single-carrier method of z81 I and z85 A one would need many auxiliary primes d with `(Q/d)=−1` and a suitable product mod Q. There might be no such d in the supply. Use a second carrier B to change the sign cut, and a prime t to translate the prescribed Q digit. We must choose t **before B**, because we will make `QB≡−1 mod t`. The Q fibre we reserve must therefore survive a cut we do not yet know. This is a genuine projection issue: we do not ask any particular representative to survive, nor do we mix the digit at Q. A short-block argument makes an entire fibre robust and then mixes just the other coordinate. Two possible t's suffice to prevent a wrong sign of B at p. The cost of the final common odd power H remains.

## 11. Reserving a fibre before the quadratic cut

Use the following input exactly as in `notes/z85/CAP.md` §3, Lemma S (including its internal dispersion estimate and the qualifications there on Gallagher). For some `0<γ<.01`, at each sufficiently large X there are at least `X^(.5+3γ)` primes `d∈(X,2X]`, `d≡3 (4)`, whose `(d−1)/2` all divide one odd `H₀` with `log H₀≪(log X)^C`. We decreased γ. Put `H=5·13·17·H₀`. Only this supply, not the correction basis of z85 B, is imported.

Here are the sizes, to fix the order of quantifiers. Write `U=log Q`, `ρ=γ/100`, take fixed `A>10⁴/γ`, `X=⌊U^A⌋`, and fix an **even** `J>1000/ρ`. Let E be a sufficiently large absolute Linnik exponent multiplier as in §12, and `D` a fixed constant sufficiently large in terms of all these choices and (G); take in particular `D>1000(J+E+1)/γ`. Set

    V=Q^D,   j=⌊log V/(30 log(2X))⌋,   P=⌊X^(.5+2γ)⌋,   R=X^(1/8).

Discard p from the supply if present. Take `2J` disjoint blocks of P primes each. All block sizes and implied constants below refer to `Q→∞`, uniformly in p. No donor equals Q.

**Fibre lemma (elementary).** In each block T one can choose an integer `j/2≤k_i≤j`, a unit `a_i mod Q`, and a family `𝓕_i` of `k_i`-subsets, all of product `a_i mod Q`, with

    |𝓕_i| ≥ binom(P,k_i)/Q,
    Pr_{F uniform in 𝓕_i}(W⊆F) ≤ R^(−|W|)   for every W⊆T.          (14)

Indeed start with a largest product class among j-subsets, of density at least `1/Q`. If the probability bound fails at nonempty W, retain the sets containing W and remove W from each of them. The product class changes by the inverse product of W. Measured among subsets of the new size of the **original** block, the density goes up by at least `(P/(jR))^{|W|}`: the ratio of the two binomial coefficients is at least `(P/j)^{|W|}`. Since `P/(jR)≥X^.3` eventually, at most `4U/log X` elements are removed in total. This is less than half of j. Stop when (14) holds. We never require the removed elements to pass a future test. ∎

Choose J blocks whose `k_i` have the same parity, relabel them `T_i`, and put

    k=Σ k_i even,     a=∏ a_i mod Q,     k ≥ JD U/(70 log X).

**Survival estimate.** Suppose `u` varies over the integers in `(V,2V]` in any one progression of modulus `M₀≤Q^{2E+2}` prime to the donors. Assign arbitrary fixed signs `ε_d` to the donors. Retain d if `(u/d)=ε_d`. For each of the chosen blocks, except on a proportion `o(1/log V)` of the progression, at least

    2^(−k_i−1) |𝓕_i|                                               (15)

members of `𝓕_i` survive intact. The bound is uniform in the signs, which may depend on **other**, fixed coordinates.

For a proof let Z be the surviving fraction. Under independent uniform residues at the donors the retention probabilities are `(1−1/d)/2`. Thus `E Z≥2^(−k_i)(1−k_i/X)` and

    E Z² ≤ 2^(−2k_i) E_{F,F′} 2^{|F∩F′|} ≤ 2^(−2k_i) (1+1/R)^{k_i}.

For the last inequality fix F, sum over its subsets W, and use (14) on F′. Each first or second moment term depends on a product of moduli at most `(2X)^{2j}≤V^{1/15}`. Complete periods on the progression give the same moments up to absolute `O(M₀ V^{1/15}/V)` errors, negligible even after multiplication by `2^{2j}`. Chebyshev gives exceptional fraction `O(j/R+j/X)+O(V^{−1/2})=o(1/log V)`. In particular this still works on any subset of the progression of relative size `≫1/log V`, such as the primes used below. It would **not** be justified to take a second moment on the entire product of the J blocks. ∎

## 12. The two translations and the unprescribed characters

Choose two distinct primes `t₁,t₂` with

    Q³<t_i≤Q^E,    t_i≠p,     t_i≡3 (4),     t_i a≡−p mod Q,
    ord_{t_i} Q > Q.

We can avoid all prime factors of a single exceptional conductor `≤Z₀=Q^{2E+2}` specified below. In fact use a tag prime in `(Q⁴,2Q⁴)` and prescribe each of its nonzero digits separately in addition to the reduced class mod `4Q`. Linnik supplies `≫Q⁴` distinct primes below `Q^E` for a fixed sufficiently large E. The product `∏_{1≤l≤Q}(Q^l−1)` has `O(Q² log Q)` prime divisors, so the exclusions are harmless.

For each i take a prime `b_i∈(V,2V]` from the class

    b_i≡1 (4),   b_i≡−1/Q mod t_i,   b_i≡1 mod t_{3−i}.            (16)

These classes are distinct and reduced mod `M₀=4t₁t₂`. There are `≫V/(M₀ log V)` candidates per class even omitting p. To specify the input: use `H4_NOT_POLYLOG.md` (G0),(G1) with its parameter and provenance qualifications, at `V,2V` with common conductor limit `Z₀`. Remove the prime factors of its possible exceptional conductor when choosing the two t's; a conductor dividing 4 alone cannot be exceptional for large Q. Thus no such main term occurs at `M₀`. As in z85 §3, put `w=log V/log Z₀=D/(2E+2)`, fixed large enough for (G)'s range. In units of the endpoint x, the sum of absolute primitive errors is `≪ exp(−w/κ_G)+(w+1)²/Z₀` in (G0), or `≪(w+1)(exp(−w)+(w+1)/Z₀)` in (G1), since `(1−β)log x≤(w+1)/κ_G`. Make both `<.01`. Inducers for characters mod `M₀` are distinct and deleting primes of `M₀` costs `O(log M₀)` per character. Orthogonality therefore gives log mass `≫V/φ(M₀)` in each class. This avoids applying an individual GRH estimate or assuming a positive lower bound for primes in an exceptional class.

**Mixing requirement.** For every block we can require

    |Σ_{d∈T_i} χ(d)| ≤ P X^(−ρ)                                   (17)

for all characters modulo `Q b₁ b₂` with a nonprincipal component on **either** `b_l`. There is no requirement on pure Q characters. Here and below a character supported on a subproduct is extended to units of the full product.

For details, on one block the number of bad primitive characters of conductor in `[Y,2Y]`, `V/2≤Y≤8QV²`, is `≪Y^{1−γ}`. With `l=⌊2 log Y/log(2X)⌋` apply the primitive multiplicative large sieve to ordered l-fold products of block primes. The length is `≤Y²`, and the squared coefficient sum is `≤l!P^l` by unique factorization. Hence the number is `≪Y²(l X^{2ρ}/P)^l`. Since `log l≤(2/A)log X` eventually and `log X=o(log Y)`, the claimed saving follows. This is the short-product moment of z85 §4. Draw the two primes independently from (16). A bad conductor containing exactly one of them determines that prime up to at most two choices of slot, and is `≤2QV`; one containing both is `≤4QV²` and determines both up to permutation. Summing dyadically, the failure probability over the fixed J blocks is

    ≪_J (QV)^{1−γ} M₀ log V/V + (QV²)^{1−γ} (M₀ log V/V)² = o(1).

There are no imprimitive-prime corrections on the blocks, since all donors are smaller than Q. ∎

**Sign and lift requirements.** For **each** `B∈{b₁,b₂,b₁b₂}` put `s=QB`. Require (15) in every block for the cut `(s/d)=−1`. Also require that no block prime divides any

    F_l(s)=(s^l+1)/(s+1),    l=5,13,17.

These extra tests hold with probability `1−o(1)`. For each B fix all but one of its prime factors; the remaining one ranges as u in §11. The fixed factors and Q give the fixed signs there. For each d the three polynomial exclusions remove `O(1)` digits of u mod d; on the integer progression the union costs `O_J(P/X+P M₀/V)=o(1/log V)`. Transfer both estimates to primes by the lower bound above and average over the fixed factors. No independence of a prime's signs at all donors at once is assumed.

Choose a pair passing all tests. If some `(b_i/p)=+1` use `B=b_i`, `t=t_i`. Otherwise use `B=b₁b₂`, `t=t₁`. In either case

    (B/p)=+1,     (s/p)=−1,     s≡−1 mod t.

Call the factor with residue `−1/Q mod t` b, the other if present c. This is why the construction can keep Q in the root without an assumption about the p-sign of a prime selected at a much smaller scale than p.

## 13. Mixing in the fibre, exact lift and payment

Let `η_B` be the Jacobi character at B (including both prime factors if there are two), `η_Q` the Legendre character at Q. By reciprocity on `d≡3 (4)`, the cut `(s/d)=−1` is one fixed sign of `η_Q(d)η_B(d)`. Thus in each retained block `T_i′` we have `|T_i′|≥.4P` by (17), and every character mod `QB` with B component neither `1` nor `η_B` has relative mean at most `3X^(−ρ)` there: both it and its twist by `η_Qη_B` qualify in (17). In particular we did not assume that signs at two different primes of B were fixed separately.

Independently in each retained block take a uniform `k_i`-subset. Write S for the product of all chosen donors, using each at most once. By (14)–(15), since `binom(|T_i′|,k_i)≤binom(P,k_i)`,

    Pr(S≡a mod Q) ≥ 2^(−k−J) Q^(−J).                              (18)

The Fourier coefficient `Eχ(S)` for any of the characters with the preceding mean bound is at most `X^(−ρ k/2)` in modulus. To see the without-replacement detail, for `n=k_i`, `N=|T_i′|`, expand the ordered distinct sum by inclusion-exclusion on set partitions, equivalently over permutations with one power sum per cycle and the permutation sign. After division by `N^n`, a term moving u positions is bounded by `(3X^(−ρ))^{n−u} N^(−u/2)` and there are at most `n^u` such terms. As `n≤j` and `N≥.4P`, summation and the normalization `N^n/(N)_n=1+o(1)` give `≤X^(−ρ n/2)`. Multiply over blocks.

On the event in (18), put `m₀=t S`. It is `3 mod 4` and `−p mod Q`. Also `(s/m₀)=−1` because t and each of the even number k of donors give `−1`. Thus

    −1 = (−m₀/s) = (p/Q) η_B(−m₀),

so `η_B(−m₀)=+1=(p/B)` by `p≡1 (4)`. Equivalently `η_B(S)=η_B(−p/t)`; this is exactly the unsmoothed B character, not a further condition on the Q fibre. Inverting on `Q×B` units, summing the pure Q twists of the two exceptional B components exactly and bounding all remaining terms absolutely, gives

    Pr(S≡a mod Q, S≡−p/t mod B)
      = 2 Pr(S≡a mod Q)/φ(B) + O(X^(−ρ k/2)) > 0.                 (19)

Indeed the error is at most `V^(−7)` by the lower bound on k and choice of J. The main term is `≫V^(−2) Q^(−J−o(1))` since `k≪_{D,J} U/log X`. In particular (19) is **not** a heuristic independence estimate at p. The translation by t was fixed from the surviving digit a, before imposing the remaining congruence.

Take any such S. Then `m₀≡−p mod s`, and `m₀|s^H+1` by `s≡−1 mod t`, Euler's criterion and the odd quotients `H/((d−1)/2)`. All factors of `m₀` are distinct. To lift to valuation exactly one, multiply `m₀` by the first i of `F₅,F₁₃,F₁₇` in that order, `0≤i≤3`, calling the result `m_i`. Each F divides `s^H+1`, equals 1 mod 4 (also for `s≡3 (4)` since `l≡1 (4)`), and is `1−s mod s²`. The F's are pairwise coprime: a common prime would give `s≡−1` there by coprimality of the indices, so would divide both indices. They are coprime to S by construction and to t by `t>17`. None contains p, since `(s/p)=−1` at `p≡1 (8)` precludes order dividing `2l` for odd l. This verifies `m_i|s^H+1` and `(m_i,p)=1`, not just the conditions on their radicals.

At each prime `v|s`, `p+m_i≡p+m₀−i m₀ s mod v²`; since `v∥s`, `v>3`, at most one i fails the exact lift there. There are at most three such primes. Take a surviving i and `m=m_i`. This is a common translation for all valuation constraints, extending the single-factor adjustment of z81 I/P. Finally `log S≤k log(2X)≪U` and all other factors have log `O(U)` since the indices are fixed. This proves (13). ∎

**Finite stress of the lift (CERTIFIED, §4 replay).** `replay_carrier()` uses `p=17828335937, (Q,b,c)=(5,17,173), t=43, S=3·47, H=25415`. At `i=0,1,2` the excess gcd `(K_i/s,s)` is respectively 5, 17, 173; at 3 it is 1. This checks that the joint adjustment can really need the fourth option, and verifies the cleared packet and exact denominator by integer arithmetic. It is not a check of the asymptotic analytic inputs.

**Optional two-prime variant, Q need not participate.** If the requirement `Q|s` is dropped, two prime factors always suffice at the same bounds on H, m and s. Only the case `(b₁/p)=(b₂/p)=−1` needs an alternative. Take `s=b₁` alone and apply z85 A's final step to `T₁`: the pure `b₁` characters satisfy (17). Retain `d` with `(d/b₁)=−1`, delete divisors of `F₅(s)` (only `O(log V)` deletions), and use a uniform **odd** number just above `8 log(2V)/(ρ log X)` of distinct donors. On this pool the same proof with relative mean `≤4X^(−ρ)` gives the product `−p mod b₁` since its quadratic sign is negative; each donor divides `s^H+1`. Use zero or one F factor to get the exact lift. Here there is no assertion about t. The polynomial bound on s is in terms of Q also in this alternative.

## 14. The cost comparison and the literal-budget gap

**Projected gain (PROVED in the finite problem; formal in the §7 label model).** Take just the two or three primes of s as axes. The valuations **actually paid by K** are all one. Write `G=(ℤ/m)^×`. The construction gives two different statements:

1. On the enlarged unsigned box `0,…,H` on those axes there is full gain in (7) for the actual map to G, via `1,s^H`. This enlargement has the exact linked-cap interpretation above, **not** cap zero.
2. On the literal unsigned box `0,1` the same full gain holds for the map to `G/N` where `N={u∈G:u≡1 mod t, u^H=1}`. Indeed `−s∈N`. Thus the t component is retained **at full order**, and the error on the whole group lies on a single cyclic orbit of order dividing H (one may also use `⟨−s⟩` instead of N). The canonical N does not depend on choosing that orbit. This is a quotient of the **target**, unlike hiding a kernel of the digit map; (2) alone gives no integral completion.

In either problem the image of the bounded subset in the sign bit is all, hence its projected cost is zero, strictly below `δW(Z)` in the §7 axioms. Yet a pre-projection proof by (9) needs to forget at least `Q/(2H)` digit elements on these axes, even after reducing each digit separately. To check this, map further to the full t coordinate. A hidden subgroup maps into the homogeneous kernel there with no increase of size. The reduced digit map to the t digits is well defined since each order there divides the corresponding order upstairs. A test passing (9) would still pass with this composed map and the same E, by the allowed subset clause. But at t every hit with signed digits `|e_i|≤H` obeys

    (−1)^{e_b} Q^{e_Q−e_b}=−1 mod t.

As `ord_t Q>Q>4H` eventually, this forces `e_Q=e_b` odd. The reduced digit-group order is at least `ord_t Q/|e_Q|>Q/H`. Now apply (11) at `t≡3 (4)`. For statement 2 the price is even `>Q/2` by the same reasoning with unit budget. This is a comparison on the **specified axes**, not a claim that other factors of K cannot help. In particular there is a real gain over charging lifts first, even though what we can supply uniformly is still a relaxation.

**Relation to REGULATOR.** The inspiration from `58d61f427:notes/z120/REGULATOR.md` §5 is to choose a lift *after* projection and charge representative changes using the same quantity that gave the gain. Here it is fibre density, not a quadratic height: deleting a concentrated core increases density and its product is absorbed into the digit used to choose t. The spread inequality that stops deletion then bounds the second moment of survival. We only pay for the projected event in (18), not for signs on any predetermined long tuple. This is not a use of the elliptic lemma as a theorem about divisors. Neither the sheaf axioms nor any of the manuscript assertions are used to prove (13).

| Screen | R2 check |
|---|---|
| F1 odd squares | The required nonresidue and the sign `−1` at `(p/Q)` cannot occur for a unit square. No assertion about proper factors of a square. |
| F2 numerator 8 | `131` is outside the congruence. At 241 or the large C-even controls a root with unbounded exponent is not an ES witness, still less an even-C witness. The identities use `4K=p+m`; no implication for eight. |
| F3 composite 4545 | Not a prime input. No Type II existence claim for composites; even at primes (13) has a rational last denominator. |
| F4 14 ★ zeros and 3361 | No ★ restriction, no numerical onset. At bounded nonresidue Q use z81 P for a finite Q-dependent cap, not the asymptotic three-axis construction. |

**Self-attack / next step.** The unbounded separation in `notes/z83/CAP_POINTWISE.md` N for bounded sparse cap and the fixed-cap programming of `notes/z116/REMDESC.md` §22 do not contradict (13): H is not bounded or even logarithmic in Q by the proof. Conversely `m≤Q^M` need not place `x≤3p/4`; e.g. Q was allowed to exceed p. When `Q≤p^{1/M}` this height check does hold, in particular eventually at the least nonresidue relative to the Dirichlet GRH bound. The exact formula for z, not a height heuristic, is used throughout. To replace the donor sign cut by `s≡−1 mod d` would shrink its local density from about `1/2` to `1/(d−1)`. In fact in our thin blocks the expected **number** of such donors on the integer progression for the last b prime is `O_J(P/X+P M₀/V)=o(1/log V)`, hence `o(1)` on the prime lists as well. The present typical-lift argument cannot just discard the odd power. The outstanding positive step is to cancel `−s` using spare signed factors of the **same K**, preserving the t digit, or to obtain a different lift with that residual already trivial. No ES proof or disproof follows.

## 15. A literal-budget positive test: a failed fourth-root lift on short relations

Here **do not** quotient the target or enlarge any box. Let `q≡3 (4)` be a prime window, and take any list of distinct prime letters `r_i` in x or px, using just one paid occurrence each. Set `χ(r_i)=(−1)^{b_i}`, `b_i∈{0,1}`, for the quadratic character at q. Collect **positive** relations, namely integer columns v with `Φ(v)=1` and `‖v‖₁≤3`. In particular repetitions in a column are allowed, even if the corresponding prime occurs only once in the budget. The test only needs multiplication and the Legendre symbols. Ask whether there are fourth roots

    ζ_i²=χ(r_i),     ∏ ζ_i^{v_i}=1    on every collected column.    (20)

**Theorem L (PROVED, elementary).** Inconsistency forces `Φ(u)=−1` with **all** `u_i∈{0,±1}`. That is, charging the individual relations before projection is unnecessary. Even the squarefree budget gets full projected sign gain. This sufficient condition uses no opposite product as input: the positive relations may all be enumerated in polynomial time. It is not a necessary condition.

Write `ζ_i=i₀^{b_i+2y_i}`, `i₀=√(−1)`. Equation (20) for v is the binary linear equation `v·y=b·v/2 mod 2` since `b·v` is even. Upon failure take a minimum-support binary dependence of columns with odd right hand sum. Its support is a **circuit** mod 2: any proper dependence in it would either work itself or leave a smaller one on taking the complement. We claim its columns can be signed so

    u = (1/2) Σ_v ε_v v,     ε_v=±1,     ‖u‖∞≤1.                 (21)

The half sum is integral, `Φ(u)²=1`, and `b·u` is odd for **any** signing. Thus `Φ(u)=−1`. Switching the signs of individual columns changes the lift by homogeneous translations and costs nothing on the projected output.

**Circuit rounding.** Regard each column as a vertex. In row i there are `d_i=Σ_v |v_i|` occurrences with signs, an even number. We want `k_i=max(0,d_i/2−1)` disjoint pairs of occurrences of *different* columns in that row, so that their edges over all rows form a forest. Then orient the column signs along the forest to cancel each such pair; at most two terms are left in each row. This also proves (21) for longer columns whenever the forest condition below is met.

For each row with `k_i>0` allow the complete graph on its support and request `k_i` edges from it. First ignore reuse of occurrences. An acyclic choice exists if, for every set I of these rows, the rank of the union of their graphs is at least `Σ_{i∈I} k_i`. Indeed give each request its set of edge vectors `e_v−e_w`; we seek independent representatives. The rank condition holds also for partial requests, since completing a row adds no new options. For completeness, if any proper nonempty subfamily is tight, solve it by induction, then solve the remainder modulo its span, where the inequalities follow by adjoining the tight family. Otherwise choose a nonzero representative for one request and quotient by its span; all proper nonempty subfamilies had slack. This proves sufficiency, with the singleton case immediate. Edge-vector rank is the number of incident vertices minus the number of connected components, by a spanning forest.

To verify the inequalities it suffices to treat connected unions; write `a=|I|`, m the number of incident columns and `d=Σ_{i∈I}d_i`. We need `d≤2m+2a−2`. If the incident columns are a **proper** subset of the circuit, they are independent mod 2, so outside I there must be at least `m−a` further occurrences. Thus `d≤3m−(m−a)=2m+a`, sufficient even at `a=1` by evenness. For **all** columns the rank is `m−1`, and every nonempty outside row has at least two occurrences. Thus `d≤3m−2(m−1−a)=m+2+2a`, sufficient for `m≥3` by evenness. A one-column circuit already has only even entries and norm at most two. At `m=2` we have `d≤6`; the only uncovered case is `a=1,d=6`, two columns supported on the same row with entries of magnitude three, which can be signed to cancel directly.

Finally if the forest reuses an occurrence at vertex v in one row (degree there exceeds its multiplicity), that row has some vertex w of spare multiplicity. There are at least two row edges at v, and at most one points into a branch containing w on removal of v from the forest. Reroute a different such edge by changing its v endpoint to w. This preserves acyclicity and strictly decreases total excess over the multiplicities. Repetition proves the required pairing. ∎

**Small checks by direct multiplication (CERTIFIED, `replay_circuits()` in the §4 replay).** A circuit containing longer columns may also use the proof if the pairs are supplied. Here are positive-relation certificates at **all three** no-hiding exceptions in §8, with columns in order separated by semicolons. The edge indices start at one. Multiply signed powers mod q to check each column has value 1; the listed signs give the last column of the table by (21), and the quadratic sign there verifies the odd right hand sum. Only the first uses exclusively length ≤3. No inference about other windows is required.

| p, q, x | ordered letters | columns | pairs (row:edge), signs | u |
|---|---|---|---|---|
| 193, 7, 50 | p,2,5 | `(3,0,0);(1,0,−2)` | `p:12`, `+−` | `(1,0,1)` |
| 2521, 23, 636 | p,2,3,53 | `(2,1,0,0);(1,−1,0,−1);(0,0,1,−2);(1,0,3,1)` | `p:12,3:34,53:23`, `+−+−` | `(0,1,−1,−1)` |
| 66529, 31, 16640 | p,2,13,5 | `(1,0,−1,−1);(0,0,0,3);(1,2,1,0)` | `5:12`, `+++` | `(1,1,0,1)` |

For nonnecessity use just letters 2 and 29 at `p=2521,q=31` of §8. They are opposite, but since 2 has order five and positive sign, a positive relation of norm ≤3 would need equal and opposite coefficients and the coefficient at 29 even. Only zero works. The local equations in (20) use short **kernel relations**, not linear expectations of local digit tests as in §§2–3.

## 16. Long actual hits certified by triples, far below product coverage

**Theorem (PROVED rel. Linnik, (G) with the §12 qualifications, PNT, divisor bound).** For arbitrarily large prime `p≡1 (840)` there is a forced prime window `q≡3 (4)` with `log q ≍ √log p` at which the following hold simultaneously:

* The short test (20) is inconsistent using just triples of **distinct** primes of x; it certifies a Type II hit.
* Even in the entire px box, the minimum number of nonzero prime axes in a hit is `n≍log q`. There are at least `binom(n,n/2)` different signed words at this minimum. The divisor residues S of px satisfy `|S|²<q−1`, so neither PC nor FC of `notes/z84/SUMPROD_EXPAND.md` applies. The hidden price (11) exceeds `q^.9/2`.

This is one selected successful window with p **varying**, not the first hit or a lower bound for all windows (compare the Dickson separation in `notes/z84/BUDGET_MULTI.md` §4). In particular a kernel-translation criterion can work on a support size tending to infinity even when no pair or short signed relation to `−1` can do so.

**The circuit.** Let Y grow, `q∈(Y,2Y]` prime `3 mod 4` to be chosen, n the largest even integer ≤`.001 log Y`. Arrange n disjoint triangles with vertices `A_i,B_i,C_i` cyclically indexed. Link `B_i` to `A_{i+1}`. Use one letter per edge, plus a single letter z at **all** the C vertices; `l=4n+1` letters. Each vertex requires the product of its three letters to be 1. Put a nonsquare sign on the three edges of triangle one and square signs elsewhere. Each vertex sees either zero or two marks. These columns sum to zero mod 2 (z occurs n times), but the right hand sum in (20) is three. A direct signing takes `+` at A, `−` at B, and any balanced signs at C. Only one internal edge in each triangle is left in (21), with coefficient `±1`; the choices give the claimed different words. The unsigned half sum without translations would charge `n/2` at z.

**Realizing generic labels.** Write residues as signs times squares, possible uniquely since `q≡3 (4)`. Use additive coordinates in the square group of odd order `h=(q−1)/2`. Choose the n link coordinates and z independently uniformly there; solve for each triangle's three internal coordinates by the vertex equations. For example the AB coordinate is `(−link_{i−1}−link_i+z)/2`; the others follow by subtraction. This solves uniquely since the triangle matrix has determinant of magnitude two. Each letter has uniform square component. With probability `1−o(1)` all have order `>q^.9` in the full group: at most `q^.9 τ(q−1)` elements have smaller or equal order.

Call an integral coefficient vector w *dependent* if in the rational span of the vertex columns. Equivalently the linear form w vanishes identically on the rational parametrization just used, by the invertible triangle blocks. In that case its square component vanishes also in the odd cyclic group by clearing the denominator two. For any other w with `‖w‖∞≤2`, some coefficient of twice the substituted form is a nonzero integer of size `O(l)`. Thus any prescribed residue for `Φ(w)` has probability `O(l/h)` by conditioning on the other coordinates. We choose the labels to avoid simultaneously, for `v∈{0,±1}^l`, `c=0,1`, `w=v+c·1` **not dependent**, all

    4^c Φ(w) y ≡ −1 mod q,
    y=a/b (c=0),    y=a b² (c=1),     1≤a,b≤q^.1.                (22)

Indeed `l 3^l q^.2=o(q)`. For dependent w the signed value is `±1`; the only possible equality with these small a,b has `c=0,a=b,Φ(v)=−1` by size. Such a v uses at least one internal edge in **each** triangle. Otherwise represent it by rational vertex weights: on a missed triangle all three pair sums are zero, so its vertex weights vanish. Integral edge sums propagate integral weights along the connected graph. But an integer combination of vertex columns has value 1, contradiction.

**Embedding and keeping the tail honest.** Put `Z₀=Y^{L l+4}`, `P=Z₀^D` with L a fixed sufficiently large Linnik multiplier and D fixed sufficiently large for (G) as in §12. Avoid the prime factors of the possible exceptional conductor at `Z₀` when choosing q and the l planted primes; as there are only `O(log²Y)` such factors, PNT in the fixed class supplies q. For each letter choose a distinct prime in its designated class mod q in `(2Y,Y^L]`, by the same Linnik tag construction as §12 (use a tag prime between `Y⁴` and `2Y⁴`). Write R for their product. Count primes

    P<p≤2P,     p≡1 mod 840,     p≡−q mod 4R,     (p/q)=−1.

The first two congruences agree mod 4. Their joint modulus with q is `840Rq≤Z₀`. For sufficiently large Y a conductor dividing 840 alone cannot be exceptional. The (G) argument of §12 therefore gives `≫P/(R log P)` primes on summing the `(q−1)/2` eligible digits. Here `x=(p+q)/4=RT`, `T≤X=P/R`, `log X=O(log² q)` and `q∤T`. Remove `(R,T)>1` at cost `O(Xl/Y)` even on integers T, and `τ(T)>q^.01` at cost `O(X log(2X)/q^.01)` by the divisor sum. Thus `|S|≤τ(px)≤2^{l+1}q^.01`. We have not assumed the remaining factors of T prime, squarefree or independent.

In any signed hit invert if needed so the p digit c is 0 or 1. Its value has exactly the form on the left of (22) because `p≡4RT`. At `c=0` the tail is a reduced ratio `a/b` with `ab|T`. At `c=1` it is a divisor of `T²`, hence `a b²` with a squarefree and `ab|T` (take the parity and half-floor of each exponent). Large a or b can be excluded even counting integers T. Indeed for each v,c the count with `max(a,b)>q^.1` is at most

    ≪ X log(2X) (q^(−.1)+log(2X)/q).

Sum `X/(ab)` over possible pairs. Fix the smaller variable and use at most two reduced classes mod q for the larger by (22)'s equation, with reciprocal sum beyond `q^.1` bounded as displayed by spacing. Multiplying by `2·3^l` still gives `o(X/log P)`, as do the earlier deletions. The small-pair analysis therefore applies to **every** hit at a surviving prime. Each uses at least n planted primes at unit exponents, hence has digit order `>q^.9`, giving the price via (11). This proves the theorem. ∎

**Scope and remaining question.** The F1–F4 checks of §§4,14 apply: (20) produces genuine opposite divisors at the tested prime offset, no inference at a numerator-eight failure or from a failing restricted line, and §16 uses varying prime inputs, not composites or squares. Nothing requires short kernel relations to be present at any specified prime. The positive selector here is exact when it fires; the uniform arithmetic supply of §§10–13 is for a different, enlarged selector. Bridging those two statements remains open.
