# Hostile review (Opus, cross-lab): z136 LOOSEN at c44db6aeb, focus §§5–6

Reviewed: `git show c44db6aeb:notes/z136/LOOSEN.md` (the only file in fe0055107..c44db6aeb; the commit has no scripts or data).
Focus: §§5–6, the lower construction for Theorem A (second moment, sieve, transfer, sharp powers), with the §§1–3 interface
as far as it matters. Reviewer: Claude Opus (author lab: GPT/Astra). Scratch: `mktemp -d` under /tmp, one process,
<1 GB, each run <1 s.

**Verdict: ACCEPT-WITH-FIXES.** §§5–6 are sound at the level of a careful sketch. I found no gap that changes a
statement. The fixes are about form, scope wording and cosmetic constants. This is not a proof of ES or of any
eventual assertion (the note says so in §0 and §7). Triage BARRIER-SCOPED / METHOD-CX and STATUS delta "none" are
appropriate; the 2521 check is DATA.

## 1. Independent replays (CERTIFIED-level, one engine: Python, divisor-list rewrite of §1's script)
* Constants in (2). Bisection gives `c=6.105342, h=5.940223, u=.929726` (d=2) and `c=4.066189, h=2.637479,
  u=.720848` (d=3). The identity `c−1=h(du−1)` holds to 1e−15 in both cases. This identity is what links (8) and (12).
* Consistency with RADIAL. The same equation for 4 slots (d=2) gives `c≈4.311>4`, so the min-truncation does not bind
  and the raw first moment gives exactly `L³`, which agrees with RADIAL's `L³`. For 7 slots, `c<7`, so the truncation
  binds and the result is strictly below the raw moment (6 or 3). This confirms the "Comparison" paragraph's
  "strictly inside the moment range".
* Coset maxima in (15), found by exhaustive search over all i-dimensional subspaces spanned by point differences:
  * d=2, i=1: the maximum of `Σ m_t log m_t` is `6 log 3=6.5917`, at direction (1,1) with cosets 3,3,1. The bound is
    `3.5 log 7=6.8107`, so the saving is `L^−.191`.
  * d=3, i=1: `3 log 3`, bound `4.5405`, saving `L^−.723`.
  * d=3, i=2: `5 log 5=8.0472`, bound `9.0809`, saving `L^−.600`.

  All three claims in §6 "Intermediate rank" are confirmed, and the margins are genuine powers of L.
* §4 exponents (spot-check only): restriction 2 has margin `−.008` at `Q≤L^5.95`, restriction 3 gives `L^−.0023`, and the
  21-subslot bound gives `L^−.047`. All agree with the stated `o(1)`, `L^−.002` and `L^−.04`. The margins are thin but
  positive.
* 2521 (§1). The row lists reproduce exactly: `X: 23,31,55,87,111,471,1583`, `Y: 15,27,35,83`. Only X at 23, 55 and 471
  have sign-compatible genuine pairs (6, 2 and 2 pairs with `r≥s`), and none of them admits an M. This matches the
  note.
* Controls. All three controls verified (divisibility, sign and square congruences, integrality):
  * 2521: X, R=23, r=4, s=7563, M=53.
  * 409: Y, R=119, r=s=2/3, M=26.
  * 3361: X, R=39, r=2/5, s=5/3361, M=17.
* Hand-check of the §1 Y inverse enumeration: `k=4Hat−p`, `kv=pa+t`, `(a,t)=1` and `0<k<p` all follow. The
  enumeration is complete (a superset is harmless). X needs no inversion because `p∤N`.
* Hand-check of the §0 exit payment: `4/p−1/N=R/Z` on X, `4/p−1/(pN)=R/Z` on Y, and the two-term split with
  `w=a/v`, `R|a+v` is correct.

## 2. Line-by-line on §§5–6

**Structure, and why it works.** For every coloring χ the tag weight is normalized so that `w(χ)·C(χ)=c₁/φ(R)^d`
exactly. Because the tags lie outside I, `E[T_R | exact active set]` is therefore deterministic, `≈J_R≍1`, and no
equidistribution of the small primes is needed in the first moment or in the R≠S moment. The remaining randomness is
"`ω_I(N_R)=n_R`", which is nearly pairwise independent across R. This is a clean design, and I checked it carefully:
* (11): the free/prescribed tag sums via Siegel–Walfisz, uniform for polylog R. The involution loss is
  `2^ω(R)/φ(R)=o(1)` by (9).
* (12): the exact-set probability `A_RΠ1/(l−2)` is correct. Stirling at `n=cW+O(log W)` works because `Δ²/n→0`, and
  `c^{−Δ}` gives `(H_R/Q^d)^u` up to constants. With `Σ_R H_R^u≍Q(log Q)^b`, the formula `μ≍K₀^{du−1}` follows.
  The product cut is Markov with constant `≈5000cδ`, about .03 at `δ=10^−6`; this is fine since δ→0 is taken.
  The I₀ count is `≈2c log W`, so the cut at `√W` is harmless.
* (13)/(14): a shared active prime forces `l|R−S` on both rows (Y: `l|p(R−S)`). Tags cannot be shared since they are
  larger than `P^.001`, which exceeds `|R−S|`. The inequality `1−2/(l−1)≤(1−1/(l−1))²` holds. The divisor expansion
  with Brun–Titchmarsh/Shiu gives an excess of `O(1/B)`: d′/g′ is coprime to R/g′ since d′ is squarefree, and
  `d′/g′≤(Q/g′)^½` holds. Correct.
* §6, same R. Exactness forces a common active set, which is what makes color pairs meaningful.
  * Rank ∈[d,2d], since each projection has rank d via the tags.
  * Full rank: `p_n49^nH_R²/φ^{2d}≍p_nJ_R²`, and the 48/49 saving `L^−.126` absorbs the `W^{O(1)}` losses from
    non-unimodular minors and from `H_R²`.
  * Rank d: the graph of an invertible map with all six tags shared forces the identity. A differing I₀ color gives a
    nonzero H with `log|H|≪W^{5/2}`. Rankin gives `#{R|H}≤Q^{.8}L^{o(1)}`, so the total is `L^{−.2h+o(1)}`. Squaring for
    the ξ-choices at d=3 keeps the nonzero l-exponent.
  * Together these give (16). The second-moment inequality then yields miss `≤O(δ+B^−.25+ε(δ))+O_{B,δ}(K₀^{1−du})`,
    with δ, B and K₀ chosen in that order. Correct.
* Transfer. The positive-test modulus is `8P^{.0604}<P^{.07}`. With sieve level `P^.05` and sifting limit `P^δ`,
  `s=.05/δ≥5·10^4`. The dimension-≤2 condition holds since `B>5`, and the combined moduli are `≤P^{.12}<P^{.2}`.
  The multiplicity `L^C C^{ω(m)}` comes from Q² shifts, `H_R²≤W^{O(1)}`, and bounded statuses per prime, colors
  included. Cauchy with BV plus the trivial bound `E_m≪PL/m` works. Lower sieve weights for the first moment and upper
  for the second are applied correctly (the outer weights are ≥0). Correct.

## 3. Required fixes (by location)
1. **§0 Result/Scope, wording.** "the largest **disjoint** global-sign label" and "Not a result on mixed signs or
   **overlaps**" use undefined terms.
   * (1) as written allows r, s and M to share primes when Z has square factors. The §2–3 upper bound covers that case
     through "repeats of primes" in slots, and the 3361 control is exactly such an overlap (the prime 5 in both r and s).
   * Define "disjoint" and "overlap", or drop them, so that the reader knows whether Theorem A's upper half includes
     shared-prime tuples. My reading is that it does, and that only §4/Theorem B uses `q²∤N` for `q>D`.
   * Also define "full row" and "block" before §1 uses them.
2. **Theorem A statement.** "for each of the choices in (2)" should say explicitly that d=2 counts (1) with `M≢−1 (R)`,
   d=3 counts (1) with `M≡−1 (R)`, and that the unrestricted maximum has the d=2 scale. The note says the last part in
   §1, but the restriction should be part of the theorem.
3. **(13), text.** "each double activation at most `1/(l−2)`" is slightly wrong. The weight relative to `A₀²` is
   `(l−1)/(l−2)²`, which is at most `1/(l−3)` but not at most `1/(l−2)`. It is harmless, since C₂ absorbs it, but it
   should be corrected.
4. **§6 Full rank (clarity, optional).** If no tag interval is shared, the 12 tags alone supply a unimodular full-rank
   pivot set. The "all 49 pairs occur in I₁" dichotomy is needed only when tags are shared. Saying so shortens the
   argument.
5. **§5 (9), composite mass.** The lower bound `≍Q(log Q)^b` for the `2^{uω}` weight is argued elementarily via
   positive divisor terms `(a₀−1)^{ω(d′)}` with `a₀−1>0`. That works, but cite Selberg–Delange in a fixed class mod 4 as
   the cleaner reference, or say that the expansion has nonnegative terms.
6. **§0 Label/Review.** `Review: none` should be updated to list the reviews. Keep "PROVED rel. …", but say that §§2–6
   are proof sketches that rely on standard lemmas in nonstandard packagings: Shiu with weights and slot peeling, and the
   fundamental lemma with prescription-dependent sifting sets. Add Rankin and Stirling to the toolkit list, or leave them
   implicit.

## 4. Challenges considered and dismissed
* Small primes (< R) are not equidistributed mod R. The first moment and the R≠S moment never use their residues,
  thanks to the tag normalization. In the same-R moment, pivots are taken only in I₁ (`l>exp(W²)`) or in the tags.
* The intermediate-rank count needs both colorings balanced. Balance is imposed in T_R, and cosets whose sizes do not
  match the fibres give no balanced colorings, so (15) holds with `o(W)` slack for `n^{2/3}+j`.
* A double count over ξ at d=3: ξ is determined by r's residue.
* Interference between tags and the interval I: the tags lie in `(P^.001,P^.005]`, disjoint from I since `δ<10^−6`.
* Whether the sieve level is compatible with BV: `P^{.2}≪P^{1/2−ε}`.

## 5. Coverage: what was not checked
* §2's proof of (4): the slot-peeling Shiu bounds, the Selberg two-form sieve, and the `1/√W` local saving. I checked
  only the arithmetic of how (4) feeds (7)–(8).
* §3's degeneracy and elimination table, including the ALLOY §4/OFFSET §§2–4 elimination identities, and the
  "above the polylog range" tail. These were not replayed.
* §4 (Theorem B): only the three exponent evaluations above. The digit/affine argument (`l_r+l_s+2l_M=0`) and the
  charging rule (3) were not checked.
* §7's valuation test: not checked.
* No numerical simulation of Theorem A's quantile was attempted. It is asymptotic with `L^{.00022}` margins, so a
  simulation would not be informative.
