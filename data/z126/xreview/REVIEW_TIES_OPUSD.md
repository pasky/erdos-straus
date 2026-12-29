# REVIEW_TIES_OPUSD — hostile cross-model review of TIES R2 (§§9–11)

Reviewer: Claude Opus (side agent z126-rtiesd), reviewing Astra's work. Target: `notes/z126/TIES.md` at `e316c57b8`.
Diff reviewed: `3b16ac35a..e316c57b8` (only `notes/z126/TIES.md` changed: §0 header lines, F-screen table, and new §§9–11).
The R2 commit changed no scripts or data.

**Verdict: ACCEPT-WITH-FIXES.** Triage NULL (structural) is the right call. STATUS delta none is the right call.
I found no mathematical error in §§9–10. The required fixes concern scope wording and the calibration of the §11 example.
No proof of ES is CLAIMED, and none is implied.

## 1. What R2 claims (my restatement)

On one return P at a prime `p≡1 (4)`, with cuts given by letter indices and "physical" meaning that the open tiles overlap:

* (E) At every physical cut, the chart `M=[a,b;c,d]` has `|b|,|c|<p` and `|a|,|d|≤p`. Hence (19) holds: the mod-p
  row coincidence `f₂₁g₂₂∓f₂₂g₂₁≡0` is equivalent to `b=∓c`, i.e. to a τ-fixed (respectively ★-fixed) chart.
* (τ) If a τ meeting between two physical cuts is inverted, then `X=Y` letter for letter, and the meet and join are both
  τ-fixed. This needs no minimality. An ordered same-sheet τ meeting between distinct cuts is impossible on a global odd
  minimum.
* (★) An inverted ★ meeting is impossible at any cost. A negative ★-fixed physical cut is a Fricke midpoint at lifted
  angle πr on a global odd minimum.
* (ρ) An inverted ρ meeting is impossible at any cost (§10). For an ordered same-sheet meeting `P=ILV` we have `L≠ρL`,
  and on a minimum `I≠ρV` gives a new orbit.
* §11: scope paragraph, plus a numerical aside at `p=62253361`.

## 2. Line-by-line checks by hand (all pass)

* **Chart conventions.** `M(f,g)=(JgJ)⁻¹Df`, `N=JM=g⁻¹Hf`, `det N=−p`, and `M=D` at both ends of a return. I derived the
  symmetry actions from scratch: `τM=RMᵀR=[a,−c;−b,d]` (equivalently `τN=pN⁻¹=−adj N`), `ρM=RMR` (equivalently
  `ρN=−RNR`), and `★M=Mᵀ`. I also checked them numerically on every cell of the 2621 grid (0/4264 mismatches). The
  CURL angle `arg(a+d+i(c−b))` is τ-invariant and negated by ρ and ★, as the note uses.
* **Entry bound (E).** Two facts give the bound:
  * opposite signs of `A₀D₀` and `B₀C₀` give `p=|A₀D₀|+|B₀C₀|`;
  * `xy≥x+y−1` gives `Σ|·|≤p+2`.

  The four signed terms of b pair into products `−στ₀A₀D₀` and `−στ₀B₀C₀`, which have opposite signs. So the terms are
  not all of one sign, which gives `|b|≤p`, and then `|b|<p` because b is even and p is odd. The cusp-colour argument
  for a transverse side crossing is sound: every side of either quadrangle has exactly one colour-1 endpoint, and both
  diagonals have zero or two colour-1 endpoints, because H swaps colours 0↔∞ and fixes 1. The existence of a crossing
  itself is LOAN §5, upstream, and I did not re-audit it.
* **(19).** `N≡[g₂₂,−g₂₁]ᵀ[f₂₁,f₂₂] mod p` with normalized g. `tr N=b+c` and `b−c` are even with modulus `<2p`, so they
  vanish when `p` divides them.
* **Direct physicality of the inverted rectangle.** The four cells (start, end and the two corners) lie strictly in all
  four sign quadrants of any f-slit in X and any g-slit in Y, by separation in the two tile trees. So the two geodesics
  cross, and the adjacent tiles overlap near the crossing. This argument is rigorous and genuinely avoids LOAN §2 interval
  monotonicity.
* **τ inverted.** `Y⁻¹N=pX⁻¹N⁻¹` gives `N²=pYX⁻¹`. By Cayley–Hamilton `N²≡(tr N)N mod p`, and N is nonzero mod p
  because its rows are primitive. So `p|tr N`, hence `b=−c` and `N²=pI`, so `Y=X`. The join `X⁻¹NX` is then τ-fixed.
  The prefix and suffix comparisons `(f,gX)/(g,fX)` and `(Xh,Xt)/(Xt,Xh)` are correct.
* **τ ordered on a minimum.** §1's suffix swap forces equal lifted angles at a same-sheet meeting of minimizers. An empty
  output would have winding 0, which is impossible on one sheet. Strict angle increase between ordered distinct physical
  cuts then gives a contradiction.
* **★ inverted.** `MM⁻ᵀ=JYJXᵀ` has trace `2−(b−c)²/p`, so `p|(b−c)` forces `b=c`. Then `X rev(Y)=I`, which is impossible
  for nonempty positive words. Here `rev A=A` and `rev B=B` under `X↦JXᵀJ`.
* **ρ, §10.**
  * Stripping: `R rev(C) R=C⁻¹` letterwise, so the conjugation step is right, and `D⁻¹NC` is the new meet.
  * The traces are equal by (20). Empty words and single letters give trace 0, and words with distinct ends give trace
    `>0`, so the two kinds cannot mix.
  * Trace 0: AR fixes {0,1}, BR fixes {∞,−1} and R fixes {0,∞}. The colour argument and the transversality argument
    are correct.
  * (21) follows from the even continuants (random test below). The identity `d−c−b+a=((c−a)(b−a)−1)/a` is right.
  * `I′=T((−1,∞))=X((−∞,1))`. `T(I)⊂I′` gives an attracting `α∈I′` and `β<−1`.
  * `NTN⁻¹=±S⁻¹` gives `N(α)=β′` and `N(β)=α′`. The sign in (22) is in fact forced: with `+`, the traces would give
    `tr T=−tr S<0`.
  * **Case `t∈J′`:**
    * from (22)₂₂, `q<b/d`;
    * `q∉(β,α)` because N is finite there, so `α<q<1`, which gives `N(1)>α′` and then `N(1)>1`;
    * (23) is correct;
    * the final inequality reduces to `bc−ad>(d−b)(C−A)`, a contradiction. ✓
  * **Case `N(1)∈J′`:**
    * `t<0`, and `q∈(α,1)`;
    * `N⁻¹(0)∈(β,0)`, so `N⁻¹(1)∈I′` and `q<N⁻¹(1)`;
    * from `Cqt<0` we get `q>b/(d−A)`, which reduces to `A(b−a)<1`, a contradiction. ✓
* **ρ ordered.**
  * The splice `Iρ(L)ρ(I)` is legitimate: it takes P to `c₁` and then ρP from the image of `c₂`.
  * If `L=ρL`, the result would be a reversal-invariant odd return. That is impossible for **any** odd return, because
    `α=δ` gives `α²≡1`, hence character +1. Minimality is not needed for this step.
  * Different suffixes plus `I≠ρV` give, by the §1 rectangle lemma, a new orbit **on a minimum**.

## 3. Independent replay (exact Python, `uv`, `ulimit -v ≤3 GB`, one process, each run ≤170 s)

Scratch directory `/tmp/opusd/tiesK2qS` (made with mktemp; not committed). Method:
* **Physicality test.** Exact: the open-overlap test of the ideal quadrangles `Q₀=(−1,0,1,∞)` and `N⁻¹Q₀`, done by convex
  clipping in the Klein model with Fractions, plus a float prefilter. 0/6000 float-versus-exact mismatches.
* **Lifted angle.** Computed on physical cells by BFS.
* **Returns.** Taken from the note's examples, from Dijkstra over the double cover (`(N, angle-wrap parity)`, giving all
  global-odd-minimum word pairs) for small p, and by uniform sampling of paths at winding r≤3.

Results:
* **Examples.** `HF=GH` holds for the 2621, 3529 (winding 9, 21+17 runs), 62253361 and 9627601 pairs. The three 3529
  prefixes all have chart `[−71,118;8,−63]`, which is physical.
* **(E)** has 0 violations among all physical states explored:
  * every state at winding ≤3 for p∈{13,…,61};
  * every state at winding ≤1 for p=389 and 701 (9748 and 18746 physical states);
  * every physical cell of the 2621 and 3529 grids.

  The maximum is exactly p, attained at D.
* **(19)** has 0 mismatches between the residue test and `b=∓c` on every physical cell of the 2621 and 3529 grids.
* **Inverted meetings** were checked on about 280 sampled returns (winding 1–3, p=13…61), the 242 global-minimum pairs for
  p=73…197 (all with r=1), the 2621 return and the 3529 return:
  * **0** physical inverted ρ or ★ meetings;
  * every physical inverted τ meeting has `X=Y` and τ-fixed meet and join (473 at 2621 and 77 at 3529, all pass).

  This is a non-vacuous test: on full grids that include nonphysical cells, inverted ρ meetings are common (425 at p=13
  and 1060 at p=29 over 75 sampled returns). An example at p=13 is the chart `(13,−4,156,−47)`, whose entry `|c|>p`.
  So the physical hypothesis is load-bearing. I found no algebraic inverted ★ meetings.
* **Ordered same-sheet τ meetings:**
  * 0 on all global odd minima tested (r=1, p≤197);
  * present on non-minimal returns (r=2,3 at p=13…61), which confirms that the minimality hypothesis is needed.
* **Angle monotonicity.** The lifted angle is strictly increasing over **all** coordinatewise-ordered pairs of physical
  cells (876395 pairs at 2621 and 325049 over sampled small-p returns). The lift is consistent and every physical cell is
  reachable monotonically.
* **(21)** has 0 violations in 20000 random words that start A and end B.
* **§11.** `e=(−p) mod 148=27`, `M=15563347=37·17·109·227`, `p≡1 mod 27`, and both identities of (16) verify exactly.
* **§5 (R1, not previously reviewed).** At 3529:
  * 47, 71, 63 and 55 miss both types;
  * 119 pays Type I only, and `16+12p≡0 mod 119`;
  * 11 of the 100 offsets below 400 pay, namely 7,23,31,39,51,91,119,…, so 119 is the 7th.

  All of these match the note.

## 4. Required fixes

1. **§9 bullet 3 (scope).** State the hypotheses separately:
   * `L≠ρL` needs only an odd P and a same-sheet meeting;
   * "`I≠ρV` suffices for a new orbit" and "at a unique orbit every such meeting comes from a literal common exterior"
     need P to be a **global odd minimum**.

   At present the bullet sits under "holds in the actual undeleted graph", and minimality appears only in §10's last
   paragraph.
2. **§9 bullet 2 and §0 Result ("single projected-row test").** Add "at a physical cut". The equivalence in (19) uses
   (E), and a mod-p row coincidence at a nonphysical cell carries no information. My grids contain many nonphysical
   algebraic coincidences.
3. **§11 second paragraph (calibration).** Add the base rate at 62253361:
   * offsets 3, 11, 19 and 23 already pay **both** types;
   * 18 of the 50 offsets ≡3 mod 4 below 200 pay;
   * the global odd minimum there is one (DIAMOND §5).

   Without this, the hit at 27 has no evidential weight. Also say what "A check on changing type" is checking, namely
   that a non-(15) difference can still land on a paying window. As written, the sentence is opaque.
4. **§0 Review/Label.**
   * Record this review for §§9–11.
   * Note that §§9–10 use the direct quadrant argument, not LOAN §2 interval monotonicity, so the inherited caveat does
     not apply to R2.
   * Note that R2 does rest on LOAN §5 (transverse sides), CURL §1 (strict angle and closed cochain), §1's rectangle
     lemma and ORBIT §3. None of these was re-audited here.

## 5. Recommended (not required)

* **Notation collisions.** The new sections reuse many names that already carry other meanings in the note:
  * `D₀` (§4: `(Z−1)/2`; §9: a rotated entry);
  * `α,β` (§4 and §10);
  * `q,t,s` (§§2–4, §3's scale t, §10's pole);
  * `R` (the tail in (9)–(10) and `diag(1,−1)`);
  * `A,B,C,D` (letters, `diag(p,1)`, entries of S);
  * `E` (an offset and a cell);
  * `σ,τ₀` (next to `σ_i` and the symmetry τ).

  Rename them locally.
* **§9 entry bound.** Replace "at least two units cancel by the product signs" with the explicit statement: the four
  terms are not all of one sign, so `|b|≤p`, and parity then gives `|b|<p`.
* **§10, both-empty case.** Say explicitly that forced A letters next to a cell with chart D or `diag(1,p)` is a property
  of the cell, independent of where it sits on P. Name the source of this. My numerics found no counterexample, but the
  sentence is terse.
* **§10, sign of (22).** Show the one-line trace computation that fixes it (see §2 above).

## 6. Coverage and what I did not check

**Checked:**
* §§9–10 fully by hand, apart from the upstream lemmas listed in Fix 4;
* §11 arithmetic;
* the R1 3529 example's word equation, charts, physicality, windows and offset counts.

**Not checked:**
* LOAN §5 and CURL §1 themselves;
* §§1–8 beyond what is listed above (already reviewed by Opus A and Opus B);
* the 62253361 and 9627601 grids for (E), τ, ρ and ★: the banded BFS timed out at 170 s, so only `HF=GH` was checked on
  those two;
* any global odd minimum with r≥3, since all minima at p≤197 have r=1. The minimum-dependent τ and ρ clauses are
  therefore tested only at winding one.

No ES or eventual-ES claim is made by R2, and none should be read into it. The remaining gap, stated honestly in §11, is
a forcing step: a nontrivial ordered meeting, a physical projected hit of the indicated sign, or a Type I payment.
