# Hostile cross-model review: `notes/z123/CROSSING.md` (Opus 5.5)

Reviewed: the lane note and `scripts/z123_crossing.py` at **`76dbd50e1`** (§§0–5), and the supplement diff
**`76dbd50e1..f48381591`** (new §§6–7, §0 edits; note only, no script change). **The verdict is on `f48381591`.**
Author: Astra. Upstream EISEN / MINWIND / SPLICE / LOAN / COST are taken as stated (COST §2 (5) checked at `6267c7cc4`;
the `34d4884b9..6267c7cc4` diff leaves (5) unchanged).

**Verdict: ACCEPT-WITH-FIXES** (all fixes are wording, label or convention; I found no mathematical error).
No CLAIMED proof of ES, no major flaw. Triage: **BARRIER-SCOPED / METHOD-CX**. I agree with STATUS delta: none.
At most one FRONTIER §6 line, merged with the LOAN R2 line (same root cause: the synchronization of opposite loans).

## 1. What I replayed (scratch scripts in /tmp; none committed, as instructed)

All runs were exact integer/`Fraction` code under `uv run --offline --no-project`, with `ulimit -v ≤ 1.5 GB` and one process. Every script took under 35 s.

1. **Author script** `z123_crossing.py` at `76dbd50e1`: it passes (0.7 s) and its output matches the note's hit lists exactly.
2. **Independent geometric realizability (new; the author script does not do this).** The author script checks only the
   matrix identities. I wrote a separate engine that tests whether every visited prefix pair is a **genuine cell**: the
   ideal quadrangle `M(Q)` and `Q` (vertices −1,0,1,∞) have an open overlap iff the four image vertices do not lie in one
   closed arc between consecutive vertices of Q. A DP then searches for a monotone lattice path through genuine cells.
   Both neighbouring cells being genuine excludes a common slit at each step, because a g side cannot pass through the
   interior of a g tile. So a found path is an actual directed path in the cut-surface dual upstairs. I checked that the
   test discriminates: `I` and `H` are genuine; `A`, `B`, `A⁻¹` and `AB` are not; only about 3 % of P's grid cells at 1801
   are genuine. **Result at p = 1801 and 3361:** all of `J`, `L`, `V`, `U_g`, `U_f`, `P = J(A×A)L`, `C = JV`, `D_g` and
   `D_f` are realizable between the stated endpoint cells. The reversed-edge endpoints `N, A⁻¹N, NA` are genuine cells.
   This independently supports the prose claim "the equations … give legal paths".
3. **Independent no-synchronization enumeration.** I redid the search with my own state convention. For each P cell
   whose next letter on the loan tape is A, I compared its state with the target's lower-cell states over all
   other-tape positions of the target, then tested all hit pairs for sequential order. I get the same hit sets:
   g at f∈{45,46}, g=461 and f at (46,461) for 1801; g at {444,445}×{882} and f at (445,882) for 3361. All hits are
   genuine cells. There are **no sequential pairs.** The superset logic of the script is sound: it checks the exact
   matrix, which is the right test because −I ∉ ⟨A,B⟩, and the final assertion `i≤a, j==b` does imply no ordering.
   Tape exchange via `P[::-1]` is consistent, since `H G H⁻¹ = F` by `H² = pI`.
4. **§3 algebra, exhaustively over a box.** I searched all G-loan shapes `A^S B^n A^{−j} B^h A^Z`, with S,n,h,Z ≤ 15 and
   j ≤ 5, at every prime `p ≡ 1 (4)` dividing `g₂₁`, and decoded `H⁻¹GH = A^uB^vA^w` with u,v,w ≥ 1. That gives
   **25 248 targets**.
   * **(3) and (4) hold for every target and every i < v:** all relations, `D ≠ 0`, W > 0, E > 0, the exact matrices
     N and N\*, the expression for m and the expression for m\*.
   * **1–1 cases:** 732 (i, target) instances have 1–1 crossings at both N and N\*. The claim `B* < k−2D` holds in all
     of them. It also holds under the weaker hypotheses actually used in the proof (`0 < B₀`, `0 < B* < A*`).
   * **0–0 cases:** in all 4 560 instances, i = 0.
5. **§4 pair conclusion, by brute force.** I took j = l = 1 targets with S,n,h,Z ≤ 22 and i = 0. For s,t ≤ 5 I
   matched `pC⁻¹A^{−t}` against the f-loan states at the same p, and required a **genuine crossing of 0–0 type** at every
   cell `A^τ N A^σ` of the remaining rectangle. Only **(s,t) = (0,0)**, 45 instances, and **(1,1)**, 10 instances, survive.
   This agrees with the theorem's last bullet. A caution for the reader: an earlier version of my test checked only the
   two "0 inside" conditions. That version also admitted (2,2), (3,3), … at nested, non-crossing exits (example:
   `A³N = [[26,−3],[145,−26]]` at p = 241). The note's "precisely one of the two cases" is correct only *given* a
   crossing, and the note does supply the crossing from the available rectangle.
6. **By hand:**
   * the Type I certificates at 1801 and 3361;
   * the run counts and windings 3/2/2 and 5/3/3;
   * winding one for both signed targets, from the LOAN §3 sign formula;
   * (7) at both primes;
   * the converse "(2) with s=t=0 ⇒ (7)";
   * (6) and both §4 cases;
   * the §3 1–1 case analysis line by line (the `i≥2`, `i=1, D≥0`, `i=1, D<0, j=2` and `j=1` branches);
   * the transport `B* ↔ |first-row sum|` under `C ↦ pC⁻¹ = −adj C`;
   * the forms (9) and (10), the R/S update rules, (11) and the §6 initial-witness inequalities;
   * the §6 run-count conclusion and the whole §7 argument.
7. **Consistency of §§6–7 with §5.** Both §5 examples are conflicts in scope of §6. The theorems therefore predict a
   failure of their hypotheses, and that is what happens:
   * B-runs `(f,g)` are `D_g (2,2)`, `D_f (3,1)` at 1801 and `(1,5)`, `(2,4)` at 3361, so neither pair matches.
   * The final g exponents are equal (474 at 1801) and so are the final f exponents (1146 at 3361), but the
     corresponding tapes are not suffix-nested, so §7's hypothesis fails as required.

## 2. Substance: main deductions

**§2 shifts and descent.** The shifts are sound. Re-interleaving the target across an A of V uses only rectangle cells
and identical states (MINWIND §5). Passing beyond the opposite block gives an ordered pair. The three-piece split is
LOAN §10: the total is r+2, which is odd, so one or three pieces are odd and the cheaper odd piece exists. ✔

**Uniform crossing type in the rectangle.** Consecutive A exits share cusp 0, so the "f-0 inside the g arc" test is the
same for every exit on a tape. ✔ This is the key structural observation and it is correct.

**§3, "tape ended" exclusion.** For `N = B^hA^ZH`, `N(1) = 1/(2Z+p) − 2h < 0` and `N⁻¹(0) < 0`. ✔

**§3, 1–1 exclusion.** The proof is correct. One step is left implicit: positivity of W, E, `W+2D` and `A*` needs
* W, E > 0 from u, w > 0 via `u = nE+D` and `w = hW−D` (each sign assumption contradicts the other);
* when D < 0, `W > −4jD` from E > 0.

The note says only "by (3)" (fix 4).

**§4.** I re-derived C, `pC⁻¹ = −adj C` (det C = −p), the relations (2) and `p ≡ 4ST (R)`. In the case s,t ≥ 1 the
condition "bottom < top at z = 1" is exactly "1-image outside (0,1)", and the t ≥ 2 bound holds with margin
`(6t−9)R ≥ 1`. ✔

**§5.** The examples are genuine (see §1 items 2–3). The scope is honest: these are not minimum paths, both primes have
Type I, and only the supplied targets are concerned.

**§6 (supplement).** I checked each step:
* **Frames.** The B-exit normalization S₀ preserves Q and swaps the letters. The exit and entrance slope intervals are
  right. The R/S forms preserve the case and give the stated "requirements" (positivity of the updated entry is forced
  by the crossing).
* **Witnesses.** The terminal-O witnesses (two distinct common cusps of the omitted diagonal) give (11). The initial
  witnesses give `r < 1` and `a > c` in case 0, and `r > 1/2` (hence ≥ 1) and `d > b/2` in case 1.
* **Transport.** In case 0, "at most one of X, Y has a switch" holds: `d_fin^X < c_init^X` and
  `d_fin^X = a_fin^Y > c_init^Y` contradict each other symmetrically. The endpoint test forces L to begin AA in case 0
  and BB in case 1.
* **Run counts.** Case 0 gives a difference of +2 runs on the switch-free side. Case 1 gives at least +1 run on f. Both
  contradict equal B-run counts, because positive tapes run A…A.
* **Corollary.** The winding-three corollary follows (prefix plus suffix donor cost r+1 = 4).

I found no gap in §6. The only fragile point is presentational: see fix 5 on the matrix convention.

**§7 (supplement).** This part is correct and purely combinatorial:
* free survival makes the letter before `L_g` differ between the two g donors;
* LOAN §3 limits the loan tape to at most 3 runs before the reversal, so five runs on g force `L_g` to have at least
  2 runs, which pins the common final A exponent;
* nestedness then contradicts the differing preceding letters.

For the COST (5) application, the final exponents `6d−2, 1, d, 4` are pairwise distinct for prime `p = 16d−7`, d ≥ 2
(d = 4 gives 57). Powers keep the final run and are suffix-nested. ✔ The scope disclaimer ("does not shorten an arbitrary
odd P from a donor alone") is correct and important.

## 3. Required fixes (by location)

1. **§0 Result, and §1 Theorem last bullet.** "except in one explicit arithmetic family" overstates what is shown. The
   obstruction is the relation set (2), with free s,t,j,l for blocks. For single edges it is s=t ∈ {0,1}, and only
   s=t=0 is made explicit, as (7). The **s=t=1 branch is not shown empty**: my brute force finds matrix-level instances
   in which all remaining-rectangle cells cross 0–0 and both loans have valid one-edge target data. Examples are
   p = 2269 with `(S,n,h,Z,u,v,w) = (1,4,3,22,603,2,26)` on both sides, and p = 3709 with `(1,5,4,11,974,1,85)`.
   Realizability inside an actual P is untested. Reword the Result to "… except when (2) holds (single edges:
   s=t ∈ {0,1}; s=t=0 is the explicit family (7), s=t=1 left open)".
2. **§0 Label and §5.** The phrase "no independent check here" can now cite this review. Also state that
   `z123_crossing.py` verifies matrix identities only. Realizability of J, L, U and V rests on the generic-geodesic
   argument, independently replayed here by the genuine-cell DP. The non-synchronization lists were also replayed
   independently.
3. **§0 Review** reads "none". Update it to point to this file.
4. **§3, "Indeed the other coefficients W+2D, A* are positive by (3)", and "Both W and E are positive".** Add the
   two-line derivation given in §2 of this review.
5. **§6, (9)–(10).** State the convention: matrices act on columns `(1,x)ᵀ` with slope = second/first. Under the
   usual Möbius reading of `x = z/(1−z)`, repetition is `x ↦ x/(2x+1)` and a switch is `x ↦ x+1`, i.e. the transposes
   of the displayed R and S as column-Möbius maps. The text's later slope ranges (`[0,1/2]`, `[1,∞]`) and the update
   rules are correct in the `(1,x)` convention, but a replayer reading R as `x ↦ x+2` would get everything wrong.
6. **§7.** Two wording fixes:
   * Write "simultaneous financing already works" as "no proper conflict exists in this orientation, so the loans are
     directly ordered and §2's descent applies".
   * In the application, replace "excludes opposite one-edge loans from this family" with "excludes opposite single-run
     loans whose two suffix donors are both (powers of tape orderings or reversals of) the COST (5) donor". Optionally
     cite COST at the current main pin `6267c7cc4`; (5) is unchanged there.

## 4. Coverage, and what was not checked

**Covered:**
* §§1–7 line by line;
* §§3–4 by hand and by exhaustive brute force over the stated boxes;
* §5 by an independent matrix replay, a geometric replay and a synchronization replay at both primes;
* §§6–7 by hand, plus consistency with the §5 instances.

**Not checked:**
* the LOAN §2 open-cell / ordered-visit rule and the MINWIND §5 state-to-cell identification (I used them as inputs,
  apart from the upstairs genuine-cell test);
* the EISEN §8 common-slit classification;
* the §6 terminal-witness lemma beyond hand plausibility (that the omitted-diagonal cusps of the O lift lie in the
  closed exit arcs);
* no symbolic or randomized test of §6 on actual P with switched rectangles: no such instances were constructed;
* realizability of the s=t=1 instances as an actual P;
* priority.

No changes were made to the lane's work.
