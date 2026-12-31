# Hostile cross-lab review: z135 AXLE (Opus, of Astra work)

Target: `notes/z135/AXLE.md` at `b210ea7ef` (diff `f5a0ead89..b210ea7ef`: only AXLE.md and OFFSET.md change, and there are no
AXLE scripts or data). OFFSET was not reviewed. Reviewer: Opus 5.5 (Claude), internal hostile review, not external.

**Verdict: ACCEPT-WITH-FIXES.** No ES claim is made and none is implied. The main deductions are correct, and the §4
example replays. The fixes concern form and scope, plus one unflagged dependency in the §3 proof. Triage NULL is
appropriate. STATUS delta: none.

## Checked by hand
* **Triple activation (1) ⇒ payment.** `16L≡μ (R)` on both faces (`C≡p` on X, `≡1` on Y). Then `w=4μP/L≡64P≡−1`. For
  every prime l we have `|ν_l(P)−ν_l(L)|≤ν_l(L)` iff `ν_l(P)≤2ν_l(L)`, so `B(L/P)|L`. This also holds at l=2 with the
  extra 2²: `ν₂(Z)=2+ν₂(L)`. Since `p∤L` on X (`R<p`), `B(w)|4μL=Z`, so the VEER §6 output rule applies with b=1. The
  reserve framing also checks: `M=L/(μP)≡1/(16P)≡−4`, `r=2`, and `4/M=w`. The claim that (1) is automatic on a fibre with
  `z³≡−1` is correct.
* **Height-three lemma (4).** `R≡7 (8)` holds on both faces. On both faces `(l/p)=(−R/l)=(l/R)` by reciprocity, and both
  symbols at 2 are +. A negative q then has `(−q/R)=1=(−q/3)`, so `3|q+1`. If 3∤g then h=1, so 3|g. Then
  `(−1±g)³≡−1 mod 3g` because `3|g²`. The converse sign statement (taking the cube) is also correct.
* **VEER interface table.** All three faces satisfy `r²≡−M ⇔ q³≡−1` and `B(r)B(M)=Z/2`.
* **§1 dictionary.** The forward maps Y/X-I/X-II → `p=tuv−u−v` and their inverses hold, including `t,u≡3 (4)`, `p>u`, the
  X-II orientation `4|v` with t odd, `D(q)=1` ⇔ an interior word at `q=tu−1`, and the `D=0` boundary via a prime
  `k≡3 (4)` dividing `p+1`.
* **§3 bullets.** Bullet 1 is the contrapositive of (1). On Y the complement map sends z to `1/z`, again a cube root of
  −1, so bullet 2 holds. Its prime is automatically different from the first, because the two inequalities at the same
  prime are incompatible. The fact that X lacks this symmetry is correct (there z goes to `p/z`).
* **The `|F|≤τ(L)/4` bound.** The up- and down-closures avoid their complements (use the triples (D₁,D₁,D₂)). The Harris
  inequality on a product of chains then gives the bound. The proof is a sketch of the standard induction, acceptable but
  uncited.
* **The (5) residue bookkeeping.** `i=ab`, `L≡(ab)⁴`, `ε²=1` and `z=εa/b` all check. At ε=1 the ratio X₀/Z₀ is
  −1 mod R with cost dividing L, which pays by VEER §6.

## Independent replays
All replays ran in a mktemp scratch dir with uv, `ulimit -v 900000` and one process, each under 6 s. The scripts are not
committed and were reconstructed in scratch.
1. **The §1 equivalence at the word level**, for all 86 primes `p≡1 (8)` below 2600. On one side, the hits of (2) over all
   R (X: R<p; Y: R≤2p+10, which covers t≤p+2), mapped to unordered words. On the other, the `D(q)=1` words of (3) over even
   q with `(q/p)=−1`. Result: **341 = 341 interior words, identical sets. The boundary booleans (D=0 against v=1 or t=1)
   agree for every p, with 0 mismatches.** This is independent of DEDEKIND_ES Thm 4.5.
2. **The §3 set systems.** I enumerated all families of subsets of [n] in which every three (repetition allowed) meet and do
   not cover, and that have no element in every member or in none.
   * For n≤6, with all sizes allowed, **none exist**. This confirms the n≤6 rigidity.
   * For n=7, I restricted to sizes 3 and 4 (justified by hand in the note) and fixed a 3-set member, which covers the
     complements too. There are **4 isomorphism classes**: (5); (5)+{X₀}; (5)+{X₀∪{i}}; and (5)+{X₀, X₀∪{i}}.
   * The extra sets force residues. Adding X₀ forces every Z₀ slot to residue 1. Adding X₀∪{i} forces every X₀ slot to
     residue 1, since then a=1 and i≡b.
   * **So "exactly (5)" is false for abstract families.** It holds only because F is the *full* residue fibre. Each of the
     three extra classes forces a residue-1 slot whose toggle-closure is not in the family. The note's sentence "no slot
     has residue one: otherwise it can be toggled freely" does exactly this work, so the proof is correct, but this
     dependency is unflagged (see the fix to §3).
3. **The §2 chain, end to end.** I took 150 random primes `p≡1 (8)` in [10⁵, 3·10⁵), with `R≡7 (8)`, 9|R and `R<1500` on
   both faces, which gives 3000 (p,R) pairs.
   * All **260 negative height-3 labels satisfy (4)**.
   * There were 270 fibre triples, of which **15 pay by (1)**: 9 on X and 6 on Y.
   * For each, I built the VEER §6 / §1 denominators and checked `Σ1/x=4/p` exactly. **15/15 pass.**
4. **The §4 example.** The note's replay passes. Independently, `U=103, V=2²·19·397·953`, `A=17` give denominators
   `(799179163, 160948055238881270116, 223102238076236)` with sum exactly `4/p`. No repeated-pair (D₁,D₁,D₂) of F fits.
   The other cube-root fibre (z=20) is exactly the complement family, consistent with §3.

## Critique and required fixes
1. **§3, the rigidity proof (substance; wording only).** State explicitly that the n=7 conclusion uses the fact that F is
   the full residue fibre, so it is closed under toggling any slot of residue 1. Without that, three further shapes exist:
   (5) plus X₀, (5) plus X₀∪{i}, and (5) plus both. Each one forces a residue-1 slot.
2. **§2 and §4, framing (scope).** (1) is a structured way of producing candidates for the plain VEER §6 / §1
   opposite-divisor test (`UV|N`, `R|U+V`). It is not a test stronger than that test. The §4 payment is the ordinary pair
   (103, 28753916). The phrase "Overlap actually used" describes the certificate representation, not an arithmetic
   necessity. Say this, and keep the note's existing disclaimer.
3. **§3, the (5) case split (form).** ε=−1 is impossible: ε is a square, and R≡3 (4) has a prime ≡3 (4). So that branch
   is vacuous, and the condition is simply ε≠1. Also, "ordinary Y payment" at ε=1 is a two-term VEER §6 payment, not a
   one-leg exit, so rename it.
4. **Form, cryptic or undefined terms.**
   * "The second test spends two copies of L … only one upon payment" in the Exit paragraph is unclear.
   * "unanchored case" is undefined; it means "no always-in/out slot".
   * "negative q" should be defined in §2 as `(q/p)=−1`.
   * The Harris/FKG inequality in §3 should be cited.
5. **§0 metadata.**
   * Update `Review:` to point to this file.
   * Replace "no independent check" for §4 with this replay.
   * ALLOY is cited by pin `9e56ad7c0`, which is not an ancestor of `b210ea7ef`. Give a resolvable path once it is
     merged.

## Not checked
* DEDEKIND_ES Thm 4.5 itself. The §1 equivalence was checked computationally for p<2600 only, not proved independently.
* VEER §6 beyond its output rule, which I re-derived only for the faces used.
* The INDEX §1 and DRIFT §7 identifications, and the CONTRARY and MIRROR pointers beyond their existence.
* OFFSET.md.
* Whether a mixed-ε shape (5) miss actually occurs.
* Any statement at n≥8.
* No priority check.
* The Harris step was checked only as a standard theorem.

## Falsifier screens
F1 is fine: the Jacobi argument rules out (1) at squares. F2, F3 and F4 are correctly scoped as non-assertions. No ES,
almost-all, or forcing claim is made. The Gap paragraph is honest: nothing supplies (1), or a balanced height-three fibre,
at every p.
