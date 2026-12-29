# REVIEW_TIES_OPUSC — hostile cross-model review of TIES R2 (§§9–11)

Object: `notes/z126/TIES.md` at `e316c57b8` (author: Astra lane). Diff reviewed: `3b16ac35a..e316c57b8`. That diff
touches only the note: §0 Label/Scope/Review/F-screens, and new §§9–11. No script or data changed.
Reviewer: Opus 5.5 (Claude). Focus requested: R2 §§9–10, same-sheet coincidence, and whether the full geometric
hypotheses apply.

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof of ES. No major flaw. Every main deduction of §§9–10 survives a
line-by-line hand check and an exhaustive small-prime replay. The fixes are scope and precision, and one of them is
material: the τ statement needs the hypothesis "physical", which it currently omits, and the claim is false without it
(certificate below). Triage **NULL (structural)** is correct, and so is **STATUS delta: none**.

## 1. What was checked, and how

**By hand, line by line:**

* §9, the bound on entries at a physical cut: the translation algebra for `A₀,B₀,C₀,D₀`, the identity `p=|A₀D₀|+|B₀C₀|`,
  the bounds on `|a|,|c|,|d|`, and the cancellation for b.
* (19): the projection mod p, `N≡[g₂₂;−g₂₁][f₂₁,f₂₂]`, `b≡−g₂₁f₂₂`, `c≡g₂₂f₂₁`, and the parity/size step to exact
  equality.
* τ-invariance of CURL's angle, and the strictly ordered τ argument (outputs `θ₁+2πr−θ₂` and `θ₂+2πr−θ₁`).
* The inverted-rectangle "direct check": four sign combinations ⇒ transverse crossing ⇒ all four neighbouring overlaps.
* The τ inverted case: `N²=pYX⁻¹`, then Cayley–Hamilton, then `p|tr N=b+c`, then `Y=X`; meet and join are τ-fixed; the
  prefix/suffix equivalences.
* The star inverted case: `tr(MM⁻ᵀ)=2−(b−c)²/p` (recomputed), then `X·rev(Y)=I`, which is impossible.
* §10:
  * (20), from ρ: `N↦−RNR`. I re-derived `ρM=RMR` in original charts and `τρ=transpose`.
  * The stripping identity `J CᵀJ=RC⁻¹R`.
  * Rotation conjugates A↔B, and conjugates R to −R.
  * The trace-zero dichotomy, via `tr(XR)=tr(YR)` for det −1.
  * The axis/colour argument: N≡J mod 2 preserves slit versus omitted-edge type.
  * The both-empty case.
  * The sign fixing in (22).
  * The arcs `I′=T((−1,∞))`, `d−c−b+a=((c−a)(b−a)−1)/a`, `I′⊂I`, `α∈I′` and `β<−1`.
  * The circular-order argument for `N((β,α))=(β′,α′)`.
  * Both bullets: the lower-right entry `Ct=A−d−bw/z`, then `0<q<b/d`, then (23) (all four entries recomputed), then
    `1>(d−b)(C−A)`; and `b/(d−A)<q<(b−a)/(d−c)`, then `1>A(b−a)`.
  * The closing ρ argument: `L≠ρL` (including empty L), and the fact that the suffixes LV and ρLρI differ.
* §11: the DIAMOND arithmetic (below).

**Independent exact replay.** I wrote my own code and did not use the lane script. It ran in a mktemp scratch directory
with uv, `ulimit -v 2e6` and runs under 90 s each.

* **Physicality** is decided by `int(Q₀∩M·Q₀)≠∅`, with Q₀ the ideal quadrangle `(−1,0,1,∞)`. M is the original chart
  `(JgJ)⁻¹Df`, and the f/g tiles are `XQ₀` and `D⁻¹YQ₀` (EISEN §8). The test is exact strict interleaving of cusps on
  ℝP¹, using Fractions.
* **Cell graph.** Steps are `M↦MA, MB` (f) and `M↦BM, AM` (normalized g-letters A, B).
* **Returns.** I enumerated every primitive return of winding ≤3 by DFS. The search is pruned by the exact least angle to
  O, and retimings are canonicalised by a diamond-swap rule, so the enumeration is complete in word pairs. Each return was
  checked by matrix (`M=D` at the end) and by the angle total `2πr=π(n+m)`.

| check | coverage | result |
|---|---|---|
| Physical cells in the box `|entries|≤3p` (det p, `a≡1 mod 4`, even off-diagonals) equal the cells reachable from D; every entry ≤p, and `|b|,|c|<p` | p=13, 17, 29 (all cells); p≤73 (reachable cells) | holds (142/214/470 cells, 0 bad, 0 unreachable) |
| D has in/out letters A only on both tapes; diag(1,p) has B only (used in §10, both-empty case) | p=13, 17, 29 | holds |
| (19) ⇔ exact `b=∓c` at every physical cut | 3,488 returns, all cuts | 0 mismatches |
| Formal-grid angle increments > 0 at **every** formal edge (including nonphysical ones); end angle `2πr` | same | holds |
| No **incomparable** physical ρ meeting and no incomparable physical star meeting, at any cost | 3,488 returns (r≤3) at p=13, 17, 29, 37; ≈4.1×10⁵ physical cuts | 0 and 0 (nonvacuous: ≈2.6×10⁵ ρ/star chart coincidences among physical cuts tested) |
| Every incomparable physical τ meeting has X=Y letter for letter, with τ-fixed meet and join | same | ≈68,000 instances (each pair counted in both orders), 0 bad |
| The whole inverted rectangle is physical | same | 0 nonphysical |
| All τ/ρ/star splice outputs close (`M=D`), using the image-chart formulas `τM=[a,−c;−b,d]`, `ρM=RMR` and `*M=Mᵀ` | all coincidences | holds |
| No same-sheet strictly ordered τ meeting on a global odd minimizer | the r=1 minimizers at those p | 0 |
| Same-sheet ordered ρ meetings on minimizers have `L≠ρL` | 186 instances | holds |
| A negative star-fixed physical cut on a minimizer has angle exactly πr | all instances | holds |
| §11: `p=62253361` is prime; `3964−3927=37`; the least `e≡3 (4)` with `37|(p+e)/4` is 27; `M=15563347=37·17·109·227` (all four prime); `p≡1 mod 27`; `37+17≡37+17p≡0 mod 27` | exact | holds |

**Not checked:**
* §§1–8, except their interfaces with R2: I used the §1 rectangle lemma and the §1 splice-to-minimizer step, and did not
  re-review them.
* LOAN §5's existence of a transverse side crossing (my brute force covers its consequence only for p≤29/73).
* ORBIT §3: the negative-midpoint doubling.
* DIAMOND's input words, and the claim "both first B powers one".
* Any prime whose global odd minimum is **≥3**. Every replayed prime has r_min=1, so the minimality-dependent
  statements were tested only in the degenerate winding-one regime. The `r≤3` sweep tests only the cost-free statements
  (ρ/star ordering, τ inverted structure, (19)).
* Priority.

## 2. Substance: the main deductions

1. **Entry bound and (19).** Correct. The proof sketch says "at least two units cancel". Precisely: after taking
   `A₀,D₀>0` WLOG, one of the pairs `(−σA₀,τ₀D₀)` and `(B₀,−στ₀C₀)` has opposite signs, according to `στ₀=±1`. That gives
   `|b|≤p`, and evenness of b in the original chart, which is undone by signed permutations, then gives `|b|<p`. As
   written, the bound "≤p+2 minus cancellation" yields only `≤p`. The strict inequality really comes from parity, which
   the text does mention.
2. **τ, ordered.** Correct. It uses angle monotonicity on **formal** grid edges, because a monotone lattice path between
   two physical cuts need not stay physical. CURL §1 proves this monotonicity for directed edges between cells, but its
   cross-product computation is purely algebraic. The note should say so (F2). I confirmed numerically that every formal
   increment is positive.
3. **τ, inverted.** Correct, with no minimality or same-sheet hypothesis needed. It is also nonvacuous: such meetings
   are common, and X=Y held in every instance. **But it needs both corner cuts physical**, since b=−c at the meet comes
   from the entry bound at the meet, and the meet is physical only via the inverted rectangle of two *physical* corners.
   §9's second bullet omits "physical". It is false without it:
   * **certificate (p=13):** `f=ABABBBAABBBBBBBAA`, `g=AAAAABBBBBBABBBABAA`. Cuts `(1,11)` and `(14,10)` are both
     nonphysical and incomparable, with `M₍₁,₁₁₎=τM₍₁₄,₁₀₎`, but `X≠Y`. There are 8 such cases among 400 returns at
     p=13, and 85 at p=29 (F1).
4. **Star, inverted.** Correct. The physicality enters only through b=c at the meet.
5. **ρ, inverted (§10).** I could not break it.
   * The frame conventions are consistent: N is the f-local → g-normalized coordinate change, since `M=Y⁻¹DX` maps
     f-local to g-local.
   * The circular-order steps are terse but right. In bullet 1 the key unstated point is that `q∉(β,α)`, because
     `N((β,α))` is the finite interval `(β′,α′)`; hence `α<q<b/d<1`. In bullet 2 it is that `N⁻¹(1)` lies on the arc
     `(q,β)`, since N takes values `<β′` on `(α,q)`.
   * The case split "one of `N(0),N(1)` in J′, the other outside closed J₀" is correctly derived from `J′⊂J₀`.
   * Physicality is again essential. Nonphysical incomparable ρ meetings are plentiful (848 among 400 returns at p=13).
     Example: `f=ABABBBABAA`, `g=AAAAABBBBBBBAA`, cuts `(4,8)` and `(6,6)`. The first bullet does say "physical".
6. **ρ, ordered, at the minimum.** Correct, including the degenerate cases.
   * L empty (a ρ-fixed chart, D or diag(1,p)) would give an odd ρ-symmetric output, which is impossible.
   * The endpoint pair `(0,0),(n_f,n_g)` is a same-sheet ρ meeting with `I=V=∅`. It is trivially consistent ("literal
     common exterior").
   * The trivial τ meeting O–O is opposite-sheet, so it needs no exclusion.
7. **Star-fixed with a<0, and an "asymmetric" minimum.** The argument is right if "asymmetric" means `*P≠P`. In the
   abelian Klein group an orbit contains a *-fixed element iff P is *-fixed. If it means "fixed by no symmetry", the
   statement is weaker than needed (F4).
8. **§11.** It is scoped correctly as a reduction plus an isolated numerical hit. The arithmetic was replayed.

The **same-sheet** usage is sound throughout. Same sheet ⇔ the angle difference of the two arrivals is ≡0 mod 4π ⇔ the
splice outputs are odd. It is needed only for the ordered τ and ordered ρ conclusions at the minimum. The inverted
results are unconditional, but require physical corners.

## 3. Required fixes (by location)

* **F1 (material, scope). §9, bullet 2, and the paragraph "For τ the equality says…".** Insert "physical": "every
  same-sheet τ meeting **at two physical cuts**…". Also state that the inverted case uses physicality of both corners,
  through the meet's entry bound. Cite the p=13 certificate above or an equivalent, so the hypothesis is visibly
  necessary. The ordered case needs no physicality, and the note may say so.
* **F2 (precision). §9, "For strictly ordered distinct cuts the lifted angles on P are strictly increasing by CURL §1".**
  Add that the increment computation of CURL §1 is algebraic and applies to every formal grid step, including
  nonphysical ones, so the lift is well defined on the whole formal rectangle.
* **F3 (precision). §9, bullet 3, and §11 "unique asymmetric".** Define "asymmetric" as `*P≠P` (not star-fixed).
* **F4 (clarity). §10, both bullets.** Add the two missing one-line justifications from item 5 above:
  * `q∉(β,α)`, hence `α<q`, before "Therefore `N(1)>α′`";
  * `N⁻¹(1)∈(q,β)`, hence `q<N⁻¹(1)`.
* **F5 (clarity). §9, entry bound.** Replace "at least two units cancel" with the precise sign statement of item 1
  (`|b|≤p`, then parity).
* **F6 (citations/label).**
  * §10's both-empty case uses the facts that only A letters enter or leave O, and only B letters at diag(1,p). These are
    true (replayed), but they should be cited (SPLICE §1 / EISEN §10 forced exterior letters, rotated for E).
  * The colour argument uses EISEN §8 (slits are complete geodesics between 0/∞ and 1; omitted edges join 0 and ∞). Add
    it to the Label's EISEN list.
  * The Label's inherited caveat (LOAN §2 interval monotonicity, reviewed only for plausibility) does **not** apply to
    §§9–10, because the note gives a direct crossing argument. Say so, so the caveat is not read as covering R2.
* **F7 (Review line).** Record this review and its coverage. Not covered:
  * primes with r_min≥3;
  * LOAN §5 and ORBIT §3;
  * §§1–8 beyond interfaces;
  * DIAMOND inputs.

No fix to §0 Result, Triage or STATUS delta is needed. The R2 sentence in Result is accurate once F1 has been applied,
since it already says "physical" for the reversing images, and "same-sheet … reduce to one projected-row coincidence"
should inherit "physical".

## 4. Falsifier screens (R2 rows)

* **F1:** star uses `p|z²⇒p|z` — correct, and (19) itself uses only the parity and size of `b±c`.
* **F2:** no even-multiplier claim — fine.
* **F3:** the R2 proofs use the prime determinant in `p|tr N` and `p|(b−c)²`. A composite n would break both steps. The
  row correctly notes this.
* **F4:** a star hit gives symmetry, not winding one — correct.

## Appendix: replay core (scratch, not committed as a script)

```python
# physical(M): cusps Q0=[-1,0,1,inf]; Q=[M(x) for x in Q0]; overlap iff there exist distinct P-points a,c and
# Q-points b,d strictly interleaved on RP^1 (exact Fractions). Original chart: M=(J g J)^-1 D f,
# with g normalized; f-step M->M·L, g-step letter A: M->B·M, letter B: M->A·M.
# Images: tau M=[a,-c;-b,d], rho M=R M R (R=diag(1,-1)), star M=M^T. Splice outputs, e.g.
# tau: (F[:i]+G[l:], G[:j]+F[k:]);  rho: (F[:i]+rev(F[:k]), G[:j]+rev(G[:l]));
# star: (F[:i]+rev(G[:l]), G[:j]+rev(F[:k])). Each is verified by M=D, and its winding by
# (#B-runs F + #B-runs G)/2.
```
