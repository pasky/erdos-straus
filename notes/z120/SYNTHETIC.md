# z120 SYNTHETIC — exact localization and the price of positive support

## §0

Result: In the Kummer transfer below the exact target admits signed lifts mimicking arbitrary legal, sign-compatible marginals up to just under half the generating coordinates; a sharp variation test forces **actual** support.
Label: PROVED (finite results, elementary apart from ordinary Kummer theory, finite-dimensional duality and Markov's polynomial inequality); CERTIFIED (controls §4, one exact engine, no independent replay); Assessment (transfer).
Scope: A specified localization and support test, not a no-go for synthetic arithmetic cohomology. Neither a proof nor a disproof of ordinary ES.
Review: none
Triage: BARRIER-SCOPED
STATUS delta: none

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

In every displayed numerical control take `q=hx−p` and the full `L=px` unless noted. Each q is prime with `(p/q)=−1`. At each indicated row **the box misses**, but at least three coordinates have `r_i²` generating H, so even after freezing the other coordinates and keeping all parity digits the singleton extension in §2B works. This tests the attempted extraction, not any source theorem.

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
