# REVIEW_BACKBANK_OPUSF — hostile cross-lab review of BACKBANK §§13–17 at `d3012fea6`

Reviewer: Claude Opus (side agent z133-rbackbankf). Author: Astra. Object: `git show d3012fea6:notes/z133/BACKBANK.md`.
The diff `642ebe5f0..d3012fea6` touches only this note: the new §0 "Result/Label (§§13–17)" paragraph, the Triage line, and §§13–17. It adds no scripts or data.
Comparison texts: HOP at `05aa09888` (pinned by the note) and `2e0e6fdf4` (later, with minimizer credits identified), CUT and KIT at `d3012fea6`.

**Verdict: ACCEPT-WITH-FIXES.** The fixes are scope and wording only. I found no mathematical error in §§13–16 or in the parts of §17 I checked. Nothing here is a CLAIMED proof of ES. Triage NULL is appropriate. STATUS delta none: agreed.

## 1. Coverage

Checked line by line:
* §13, at the interfaces with HOP §6 and BACKBANK §9.
* §14, the change of factorization at `m_R` and the new label n with its arc (17).
* §15 in full: the single-m bound, sharing pairs, 2D Erdős–Turán–Koksma, and the D-differencing with Weil and completion.
* §16 in full: the first moment, the 4/3-moment via Hölder, the deletion cost and the rough-y sieve.
* §17A, at the CUT §§2–4 interface: Ω, relative exception masses, the final lift and the reduction.
* §17B: the coverage argument, the collision count and the low-order charging.

Replayed with `uv`, one process, under 45 s, `ulimit -v 2e6`, in a mktemp scratch directory:
* Every exponent inequality in §§14–17. These include .5005·1.878 = .939939 < .94; 1.8945 > 1.878 > 1.7719; and the m_R-step powers −.124375/−.123125 with count exponent .885 > .86565.
* The n-arc powers −.1175/−.1025 against the Erdős–Turán cut .07 and the arc length .062.
* The single-m powers: 1/H = M^−.126, and the completed Kloosterman term M^−.44.
* The pair powers: 1/H and √Q/W both M^−.2733; the bad-j fraction M^−.25; dropping the D-unit restriction M^−1/3. The normalized sum is M^−.125 and ETK gives max(−.126, −.125) < −.124.
* The sharing threshold N ≥ M^.812, against N ≥ M^.87.
* The §16 moment moduli W and W^1.5, both below Y = W^1.885.
* The deletion exponents t^−4.95 (A) and t^−20 (B), against t^−4.
* The arithmetic identities `n x = A(p+A y²)` and `gcd(Ay, x) = A` at a split label n, at a hard prime near 10^60.
* A toy instance of the non-uniqueness in fix 1 below (y=12, s=1, e=1, a=2, n=47): debt 13 both times, credits 12 and 6.

Not checked:
* §§1–12. They are unchanged in this diff.
* The proof of the CHARGE §3 lock and its equality case.
* The HOP §7 internals beyond the stated replacement of b by a two-prime product.
* The CUT/WIDE/Hughes internals. 17A imports these, as its label says.
* KIT §7.2, and the existence of banks.
* The constants in the Weil bounds.
* Effectivity and priority.
* Numerical minimality. At feasible sizes the lock cannot apply.

## 2. Substance

**§15, the pair of inverse arcs: correct, and the key new step.**
* The single-m bound holds. Its frequencies (≤ M^.126) are smaller than every prime of m (≥ M^.25). The completed sums are Kloosterman sums, O(√M log M), against W = M^.94.
* For coprime m,m′, CRT gives `a ≡ h₁ r_m m′ (mod m)` and `a ≡ h₂ r_{m′} m (mod m′)`, which is a unit.
* The differencing by multiples of D = q₂q₂′ kills the D-component exactly. The Q-component `(F+jD)^{-1} − F^{-1} = −jD/(F(F+jD))` has two distinct simple poles at every l | Q with l ∤ j. D is coprime to Q.
* The j with l | j at some l | Q do occur, because H = M^.273 > q₁ ~ M^.25. Their fraction is O(M^−.25), counted trivially.
* That trivial count, not 1/H or √Q/W, sets the bound M^−.125. The margin left over the needed M^−.124 is M^.001, against an ETK (log M)² loss. That is valid asymptotically, since M ≥ L^10000, but thin.
* Sharing pairs: O(N M^.75) by the largest dyad complement.
* The Cauchy step (19) is correct. Unrestricted F is used only in the upper bound, as stated.

**§16 is correct.**
* I ≤ U₁U₂ because distinct n with the same y give distinct (a,b).
* Hölder with exponents (3, 3/2) is right.
* The fourth moment over U₁ and the second over U₂ are fine: at most 2 roots per prime, list moduli O(W) and O(W^1.5) far below Y/B, and bounded harmonic sums.
* The deletion bound δ^{1/4}Y/B covers the choice of path.
* Rough-y sieve: level t^100000 with combined modulus ≪ Y, and no sieving prime divides n. Loss O(log t).

**§14 is correct at the interfaces I checked.**
* The m_R change keeps every HOP §7.2 pole and unit check: a ≤ 2M^.25 < M_{R−1}^.25, and the dyads are disjoint from both primes of m_{R−1}.
* The three-prime m keeps the n-step's "2U < M^.25" pole check at all three primes.
* Nonunits ab+1 are negligible.
* The primes of n (M^.235, M^.705) are disjoint from those of m.
* The levels are distinct and direct. Every lift has h = 1, so the gcds are exact.
* Minor: F actually lies in (W/4, W]. §15's (W/4, 2W] is a harmless superset.

**§13 is correct.**
* j is fixed independently of y, so §9 applies to one reduced class mod kn. kn is rough, so only Dirichlet GRH is needed given the bank.
* c ∈ [p^{.06−o(1)}, p^.06] and A y_j ≤ p^.06/4.
* The levels K_i are unrestricted minima with credit A. The final §9 link is a strict whole link (b < L^3000 < y).

**§17B is plausible.**
* The collision count runs per prime l, at fixed d, as absolute counts: O(t^13 U/J₀) per dyad, O(Y t^−86) in total.
* The low-order charging factorizes per local factor using (13). The constant terms are killed by 2^{−h}, with h = t^12.
* KIT's P primes are at w^36 < Z. The bank size exp(w^1.2) exceeds every power of t.

**§17A.** CUT §3 states its exception bound "relative in the progression, not in the incidences", so its use here is legitimate. L ≤ x^.0011 holds with a large margin at Y ≈ L^17719.

## 3. Required fixes

1. **§14 ending A and §0 (the "whole transfer").** At the CUT terminal level, G = e a² with a | D. Since R | y for y in Ω, also D² | y, so a | y. The squarefree reduction (coefficient e, root a·u, gcd a·d) has the same debt z, so it is also a minimizer. Its credit is e·a·d = ys/a, which y does not divide unless a | s; the toy replay confirms this. CUT itself says "not that every minimizer pays b".
   * Required: state that y | F_end holds for the **exhibited** minimizing lift, not for every minimizer, in version A.
   * Contrast with version B and all intermediate levels (K_i, m_R, n): there h = 1 and (d, V) = 1. So by HOP `2e0e6fdf4` "Credits of the minimizers" the minimizer is unique there, and the divisibility joins hold for every minimizer.
   * Optional: cite that to upgrade those joins.
2. **§13 (the minima are not monotone).** HOP `2e0e6fdf4` §6 states that the minimum at k is ≤ 2k (polylogarithmic), while c = p^{.06−o(1)}.
   * Replace "the displayed c at k is not asserted minimal" with that explicit statement.
   * Say that (15) is a chain of unrestricted minima only from K_j onwards.
3. **§0 inputs and pins for §§13–17.**
   * §16 uses the lower linear sieve and Mertens; add them to the §14–16 input list.
   * §13 relies on §§9–11 and their inputs: the upper and lower linear sieves and the sifted-pool argument. List them, or point to them.
   * Either re-pin HOP to `2e0e6fdf4` or note that the later edits there (the §4 left side corrected to O(p^.28), and §6/§7 minimizer wording) do not affect the use here.
   * Add the numerical-vacuity caveat inherited from HOP §7 (p^.02 ≥ L^10000, i.e. log p ≳ 8·10^6).
4. **§16 (size of B).** "B = Y^{o(1)}" does not by itself give "B is smaller than every prime in the labels" (primes ≥ W^.25). State B < W^.25 explicitly, or B ≤ exp(O(t)). It holds for B = 1 and for CUT's B, where log B = O(log T (log log T)²).

Optional: in §15, note that the two-frequency saving M^−.125 is set by the trivially counted j divisible by primes of Q, with an asymptotic margin of only M^.001.

## 4. Labels, scope and falsifiers

* The labels are correctly split: §§14–16 rel. Dirichlet GRH and its applicable inputs; 17A additionally CONDITIONAL on the CUT/Hughes adaptations; 17B on one KIT bank plus Dedekind ERH.
* Quantifiers are stated: the paths are chosen; there is no continuation from a prescribed debt and no claim about a minimum over levels.
* The F1–F4 screens are inherited and are adequate for a non-ES-predicting chain construction.
* No overclaim of ES. "Admits a final whole transfer" is accurate once fix 1 is applied.

Triage: NULL. Cross-review: this report.
