# Hostile cross-lab review (Opus): z91 AMPLIFY R2a, `eea682f57..0144aa2c5`

**Scope.** This review covers the exact commits in that range:
* `6233b80fb`: the R2/S1/S2 fixes.
* `0144aa2c5`: new §§11–12 and the §0 rewrite.

I reviewed them through `git show`/`git diff` only. The range changes no scripts. Dependencies consulted: `notes/z89/OBSTRUCT.md`
§9 and `notes/z90/JOINT.md` §§4–5. Earlier reports: `REVIEW_AMPLIFY_OPUS.md` and `REVIEW_AMPLIFY_R1C_OPUS.md`.

**Bottom line.** I found no mathematical error in §§11–12:
* The canonical factor payment is correct.
* The product identity is exact, and its limit constant checks out.
* The repeated-costs theorem holds as stated.

The R1c fixes (R2 required; S1 and S2 recommended) are all done.

On the purpose of the round (an all-level obstruction or a deletion-stable statement): both §11 and §12 are
**deletion-stable, not all-level obstructions**. The note says so correctly. Triage NULL with no STATUS delta stands, and
ES remains open. There are no required fixes, only one "should" (an attribution).

## 1. R1c fixes (`6233b80fb`)

* **R2:** §0 now says that joint necessity holds only for the search-selected pair under the unreduced-cost one-join
  convention, and that with fully reduced costs 1013 alone suffices. This is accurate. It matches my earlier replay,
  where 953's survivor remains but 1013 handles every answer.
* **S1:** the §8 difference test is credited to the Thm 2.2 same-type transport (4ab|p−q) and to I1 with f fixed
  (4ad|p−q). Correct.
* **S2:** the GRH label now reads "Lean-checked Dirichlet GRH (Alpöge; unrefereed; deduction not formalized)".
* **Not done (optional O5):** §0 still says "one-engine" for §§9–10, although the R1c report gives an independent engine.
  The Review line also correctly marks §§11–12 as unreviewed at that commit.

## 2. §11: canonical prices and the global product

**Canonical factor payment (PROVED; checked).** For p≡1 (24) and d∈N, with m=⌈p/(4d)⌉:
* e=4dm−p lies in (0,4d).
* f′=(4ds−1)/p lies in (0,4d) and satisfies pf′≡−1 (4d), so f′=f and 4ds=pf+1.
* t_d=mf−s and pt_d=es−m. These follow from 4d(mf−s)=(e+p)f−(pf+1)=ef−1.
* gcd(f,t_d)=1, since 4dt_d=ef−1.
* s+t_d=mf, so dt_d≡−ds=−Y_f (mod f).
* t_d | ds² ⟺ t_d | m²d. This uses s≡mf (mod t_d) and (f,t_d)=1.
* Hence t_d | m²d gives δ=dt_d | Y_f² with δ≡−Y_f (f), i.e. an explicit Type I triple (pY_f, (Y_f+δ)/f, (Y_f+Y_f²/δ)/f).
* The correspondence (R,E,k,H,c)=(d,s,e,f,t_d) with OBSTRUCT §9 is correct.

This is one divisor allocation, as the note says. It is necessary for no solution and sufficient for one.

**Replay** (scratch, all negative d):
* p=2521, 3361 and 1000033: every identity asserts.
* 1≤t_d<4d always holds. The lower bound uses e,f≡3 (4), so ef≥9.
* Every paid row (9, 18 and 203 rows respectively) yields an exact triple, checked with `Fraction`.

**Product identity (exact).** The map d↦s=(4d)⁻¹ is an involution on N, so ∏s=∏d (replayed). This gives
∏(t_d+m/p)/d=∏e/p. Because log t_d ≤ log(t_d+m/p), the same contraction holds a fortiori for ∏t_d/d.

**Limit constant (checked).**
* The pieces:
  * ∫_{1/4}^{1}log(4x−1)dx=(3log3−3)/4;
  * for m≥2, u=4mx−1∈[0,1/j) gives −(1+log j)/(4j(j+1)).
* Numerically: the closed form gives −0.373171, and a direct quadrature gives −0.373139.
* The empirical mean of log(e/p) over N is −0.3368 at p=2521, −0.3261 at 3361 and −0.3728 at 1000033.
* Dropping the log j terms already gives 0.0740−0.25<0.
* The upper-bound argument is valid:
  * truncate below at −L;
  * drop x<δ, where e/p<4δ<1 gives non-positive terms;
  * apply Pólya–Vinogradov equidistribution of negative residues on finitely many intervals;
  * use monotone convergence.
* The lower-bound sketch is also valid: #{d: e_d≤yp} ≪ py log(2/y)+√p by splitting at m≈1/y, and e≥1 gives the cut at
  1/p.

## 3. §12: the repeated-costs theorem (PROVED rel. the stated inputs; checked)

**Rows.**
* With E∈[p^.97,p^.98] and m≤p^{δ/4} we have 4d≥p/m>1.1E>e, so m=⌈p/(4d)⌉.
* es≡m (p) ⟺ 4ds≡1, because e≡4md and m is a unit.
* S=pT/E<p, and χ(s)=−1 ⟹ χ(d)=−1.
* t=(es−m)/p∈[T−m/p,1.21T).
* d determines (m,e,s), so the rectangles are disjoint.

**Sieve support.**
* e is odd and (e,m)=(p,m)=1, so (e,t) divides m and is coprime to it, i.e. (e,t)=1. This makes the split j=ab unique,
  with (a,2m)=1.
* Local conditions:
  * at ℓ|m, ℓ|t ⟺ s≡0;
  * at 2, ℓ|t ⟺ s≡m;
  * a|e fixes d mod a;
  * mod pb₁ the condition is the unit hyperbola es≡m.
* The index changes d=d₀+ad′ and s=s₀+b₀s′ have multipliers 4ma and b₀, which are units mod pb₁ (a, b₀ and b₁ are pairwise
  coprime; b₁ is odd and prime to m; a, m<p). The Legendre twist stays a character of an affine image of s′.
* So §7's completion bound O((pb₁)^{1/2+o(1)}) applies.
* Main term: (.1E/4m)(.1S)φ(p)/(2p²)·φ(b₁)/(ab₀b₁²). The local density is 1/ℓ at ℓ|2m and (2ℓ−1)/ℓ² otherwise, so the
  sieve dimension is 2.
* The level is p^{.1}, the sifting range p^δ, and the remainders total p^{.65+o(1)}, against ≫T/(m log²p) per rectangle.
  Summing over O(log p) choices of E and over Σ1/m≍δ log p gives ≫T.

**Counting.**
* There are O_δ(T/log p) rough t.
* Rough e dividing pt+m (≈p^{1.95}) number ≤2^{2/δ}, so there are O_δ(1) rows per (t,m).
* gcd(e₁,e₂) divides m₁−m₂, which is <p^{δ/4}<p^δ. So the e's are pairwise coprime.
* Paid rows number ≤p^{3/5+o(1)}: f is fixed by the slot pY_f, and d|Y_f<p², so ET plus the divisor bound apply.
* Keep one row per m, then discard prices with <c_δ log p rows.
* This leaves ≥p^{.95−δ/4}≥p^{.93} prices.
* Pigeonhole over ω(t)≤1/δ prime powers gives a shared l^a∥t with v_l(m²d)=v_l(d)<a. Here l∤m because l≥p^δ>m.
* The m-window has length ≤p^{δ/4}≤l^{1/4}.

**Small-scale sanity** (p=1000033; not in the asymptotic regime, and the rows are not rough):
* gcd(e,t)=1 and e|pt+m held in every row.
* There were 0 violations of gcd(e₁,e₂)|m₁−m₂.
* Unpaid t values recur up to 48 times. For example t=22628=2²·5657 occurs at 6 distinct m with pairwise coprime e, all
  missing 5657.

The phenomenon is real and unremarkable.

**Attribution (should).** §12 effectively answers the "next question" of `notes/z90/JOINT.md` §5. There, labels at a
fixed cost B and multiplier m are divisors of pB+m, and the missing test is to be studied jointly over them. Here
e | pt+m at a fixed t across many m, and the answer is that repeated deficits occur unconditionally. §12 should cite
JOINT §5 for that setup.

## 4. Purpose: all-level obstruction vs deletion-stable

**Criterion.** Under failure the unpaid set is all of N. At any soluble p it is N minus at most p^{3/5+o(1)} rows, by ET
applied through the canonical payment. Any consequence that the argument derives *row by row* from unpaid-ness, and that
survives deleting a sparse set, therefore holds unconditionally on the actual unpaid set. Such a consequence cannot
contradict anything. A genuine all-level obstruction needs one of two ingredients:
* an exact global constraint over all of N that is violated as soon as **every** row obeys the unpaid restriction; or
* a constraint that is unstable under removing O(p^{3/5+o(1)}) rows.

**§11.** The product identity is exact over N, but it does not involve payment status at all: it holds identically at
every p. The contraction is a size statement, and the unpaid condition t_d∤m²d is a divisibility that does not constrain
size. The replay confirms deletion-stability: at p=1000033 the mean of log((t+m/p)/d) is −0.3728 over all of N and
−0.3707 over the unpaid rows (and −0.3168 against −0.3368 at 2521). The deletion bound O(p^{3/5+o(1)} log p) in the note
is correct, since each term is O(log p) given 1≤t_d<4d. Verdict: **not an all-level obstruction.**

**§12.** This is unconditional by construction. Its objects are unpaid rows, after discarding the p^{3/5+o(1)} paid ones.
Verdict: **deletion-stable, not an obstruction.**

The note's own closing sentence states the residual correctly. A contradiction would need simultaneous misses at **other**
allocations (other divisors δ of Y_f², not just dt_d), or the rare prices lost in the discard. I add one point: an exact
identity coupling the per-row allocation tests, of the kind §11 lacks, is the missing ingredient. No mechanism for it is
proposed here.

## 5. Changes and verdicts

**Changes:**
* S3 (should): cite `notes/z90/JOINT.md` §5 (k | pB+m at fixed cost) as the setup that §12 answers negatively.
* O5 (optional, carried over): update "one-engine" for §§9–10.
* O6 (optional): add to §11 that the contraction holds a fortiori for ∏t_d/d.

**Verdicts:**

| item | verdict |
|---|---|
| R1c fixes (R2, S1, S2) | adequate |
| §11 canonical payment | PROVED, elementary; replayed with exact triples |
| §11 product + limit | PROVED rel. Pólya–Vinogradov; constant −0.37317 confirmed; deletion-stable |
| §12 repeated costs | PROVED rel. Kloosterman/Salié, fundamental lemma, PNT/Mertens, ET Prop 1.7; deletion-stable (S3) |

There is no promotion beyond a WAVES line, and no candidate proof or disproof.

**Not checked:**
* I did not rederive the fundamental-lemma constants.
* I did not test §12 in the actual rough regime, which is infeasible at replayable sizes.
* I did not check the other allocations δ|Y_f².
* I did not re-read ET Prop 1.7 in the source.
