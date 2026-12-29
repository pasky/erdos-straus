# Hostile cross-model review — z127 ORDER (`17595a827:notes/z127/ORDER.md`)

Reviewer: Opus (Claude), side agent z127-rorderc. Author lab: GPT (Astra). Date of review: same session as the pin.
Pin: `17595a827` (diff `446540a69..17595a827` touches only `notes/z127/ORDER.md`; no scripts or data were committed by the lane, so the note carries **no replay** of its own).

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§1–4 and no CLAIMED proof of ES or Type II. The fixes below are about form (§0 is missing the main §4 theorem), and they fill in steps that the note only sketches (mainly §3). **Triage NULL (structural) is right**, and so is **STATUS delta none**. Nothing here forces winding one, Type I or ES.

## 0. Coverage (exactly what was and was not checked)

* **By hand, line by line:** all of §1 (insertion and deletion calculus, recombination, the `T_l` rotation, the TILT chart identification `S^{-v}NS^u ≅ [−x,d;−z,y]`, the intertwining equations, the label contradiction, the CURL/parity step). All of §2 (the distance formula, endpoint and determinant pairing, the Ptolemy/Plücker step, the crossing-perpendicular argument, (3) and its sign lemma, the forest). All of §3's logical skeleton (same-sheet exclusion, middle-segment exchange, order reversal, the δ count, the σ-fixed-point argument, the ρ mirror classification). All of §4 (the reflection normal form (5), mirror endpoints, the separation ⇔ (4) criterion, the fold matrices, angle invariance under τ and U, the black-pair composition, the white chamber tree).
* **Upstream inputs, read but not re-audited:** EISEN §§5,6,8,10,13; SPLICE §1; TILT §1; CURL §1; SWITCH §§1–2 (the portal lemma); DIAMOND §§4,7; TIES §§1,10. I took these as given.
* **Independent bounded replay** (fresh Python, `uv run --offline --no-project`, `ulimit -v ≤1.5 GB`, one process, scratch `mktemp -d` = `/tmp/orderrev.VDZtiq`, each run under 120 s; scripts not committed per instructions):
  * **(A) The §1 continuant lemma.** 18,354 random block duplications on mixed A-to-A words: K strictly up and k never down in every case. 11,153 random block deletions that leave such a word: whenever K did not decrease, X was flanked on both sides by the same letter and was an odd alternating unit block whose ends are opposite to that letter. Zero violations. `T_l=[l,l−1;l+1,l]` (up to sign) holds for odd `l<12`.
  * **The return corpus.** All normalized positive returns whose f-tape has 3 runs with powers ≤30, 5 runs with powers ≤7, or 7 runs with powers ≤3, at `p∈{13,17,29,37,41,53,61}`. G is decoded from `HFH⁻¹` and checked to be positive, A-to-A and mixed. That gives 1,030 returns with windings 1–17. This is **not** a complete enumeration at any winding, and every prime here has minimum odd winding 1.
  * **(B) The §1 theorem on actual letter cuts.** For every return with at most 6,000 cuts I computed all letter-cut charts `N=g⁻¹Hf`. There were 12,679 repeated-chart pairs. All were strictly ordered in both coordinates. None was a projective-only coincidence: projective equality always meant exact equality. In every case the deleted circuit had positive integral winding, even exactly when `χ(f₂f₁⁻¹)=+1`.
  * **(C) §2 on the same corpus.** I took all charts shared, on the same sheet, by returns of equal winding with at least 2 distinct incoming and 2 distinct outgoing words: 12,685 charts and 1,874,319 quadruples.
    * Law (2), both in J and in `1+4pJ`: 1,517,125 non-alternating quadruples, 0 failures.
    * The Ptolemy additivity in the alternating case: 157,886 quadruples, 0 failures.
    * The chords failed to be pairwise non-nested in 199,308 quadruples. **Every one of these** had an incoming word that is a suffix of another, or an outgoing word that is a prefix of another. That is exactly what the §2 suffix lemma excludes at the odd minimum, so the hypothesis does real work.
    * The sign lemma `uw,vz>0, vw<−1`: 1,675,011 tests, 0 failures.
    * The direction test (3): 682 disagreements, all floating-point ties (`lhs−rhs=0.0` in double precision with huge D). The underlying exact identity `Δ(ad)=uw·ab+vz·cd+vw(ad+bc)` was verified by hand.
  * **(D) §4 folds.** I enumerated the hits of (4) exactly in integers, with `m≤min(2cd/√p, 4000)`. The m-range was complete for 72 of the 1,030 returns; for the rest, the hits found are still valid tests.
    * **345 white hits.** Every one gives `Y=g·HXH⁻¹` that decodes to a positive normalized return of the **same winding** with **strictly smaller J**.
    * **130 pairs of black hits.** `Y=g₁(Hg₂H⁻¹)X` was such a return in every case for the order "smaller m first". The smaller m is the larger mirror, which the arc crosses first, as the note prescribes. It was such a return **never** for the reverse order.
    * Among the 72 complete-range returns: 6 with white hits, 8 with two or more black hits, 34 with exactly one black hit, 24 with none.
* **Not checked:**
  * No numerical replay of §3. Computing projected arc crossings in `Θ\ℍ` was out of budget.
  * No test of the §2 forest at a genuine odd minimum `r>1`: my corpus has `r=1`, and I had no complete least-J family.
  * No test of the white-orbit uniqueness claim, or of the closing "τ-fixed-chart exchange" paragraph.
  * No 4545 or composite replay, no priority search, no Lean.

## 1. §1 — no inverted self-meeting: correct

The recombination algebra is right: with `N=g₂⁻¹Hf₁` and `NX=Y⁻¹N`, `(f₁F″, g₂YYG″)` satisfies the two-tape equation. The identities `K(F)=p k(G)` and `K(G)=p k(F)` follow from `G=[d,c/p;pb,a]`.

The insertion step checks out exactly. The gain on inserting a 2 is `(K(L)−K(L⁻))(K(R)−K(R⁺))`. With real endpoints, `K(L+2,2,R)−(L+R)=2(L+1)(R−1)` and `K(L,4,R)−(L+R)=4LR−2(L+R)`.

The intertwining `N′T=T⁻¹N′` with `N′=[−x,d;−z,y]` gives exactly `x=y` and `(l−1)z=(l+1)d`. Together with `x²=p+dz` this forces `x/d>(l+1)/l`, which contradicts the positive label `(l+1)d−lx`.

The parity and CURL step for injectivity is fine. Replay (B) confirms the theorem on 12,679 real coincidences.

Required fixes:
* **F1a.** Say explicitly that both flanks are present, so `i,j≥1` at the meet. This is what gives `x=E_{i−1,j}>0`. The proof uses it silently.
* **F1b.** Cite SPLICE §1 ("precisely the nonempty paired positive words with this equation") for "both are positive returns". Nonemptiness alone does not give the A-to-A normalization; that characterization does.

## 2. §2 — simultaneous order and the forest: correct; the suffix lemma is load-bearing

* `cosh D(α,Xα)=(v+u)/(v−u)=ad+bc=1+8pJ` checks out.
* The endpoint and determinant dictionary (`|b|,|c|` for like ends, `|a|,|d|` for unlike ends) checks out.
* Ptolemy on any one choice of four endpoints gives a strict inequality whose surplus is the same-colour product. Multiplying two such choices gives (2) in both J and `1+4pJ`.
* The convex-region argument for the distance form is fine.
* In (3), `√(abcd)=s·cd` and `(ad+bc)/√(ad·bc)=2coth D` (put `ad=cosh²(D/2)`, `bc=sinh²(D/2)`).
* The sign lemma is right. One small correction: the columns of `L` give `uz<0`, and then `uz−vw=1` yields `vw≤−2`.
* The forest step is fine: noncrossing chords make the graph outerplanar, and a bipartite graph has at most four colour blocks. So cycles are 4-cycles, and DIAMOND §7 excludes those, since all such cycles are genuine (`I≠K`, `V≠W`).

Two points need care:
* **The ordering at infinity depends entirely on the suffix lemma.** Without it the chords nest, and "circular order" then does not give (2) (replay C: 10.6% of quadruples outside the odd-minimum hypothesis). The lemma's terminal case is stated cryptically ("At the end it would have odd character"). It is the case where `f_I` is empty and `g_I` is not; spell that out.
* **The forest claim is scoped correctly:** global minimum J among all r-returns, at one signed chart. Note that by §1 the retained edges are exactly the least-J minimizers through that signed chart, each counted once. This is worth one sentence.

## 3. §3 — crossings in the surface: logically sound, but some steps are sketched

The skeleton holds up:
* A same-sheet crossing gives two r-returns whose total length is strictly below `2D_min`.
* An opposite-sheet pair in the same order allows a middle exchange of odd total `2r`, again with a strict shortening.
* So the order is strictly reversed. Applied to two copies of one arc, the pairs are nested.
* At a crossing, `δ` is odd and lies in `[2−r,r−2]`. It strictly increases because the closed loop `P[t₁,t₂]·Q[u₂,u₁]` is directed and nonempty.
* The σ-equivariant list map `(t,u)↦(D−u,D−t)` is order-preserving, hence the identity. A star fixed point then makes the two tangents equal.
* A ρ fixed point lies on a line that is the omitted diagonal of both tessellations, hence on β.

Required fixes:
* **F3a.** State why arcs never meet **common** slits (they are directed itineraries; EISEN §10). "A fixed point off the common slits" presupposes this.
* **F3b.** Expand the slit and vertex exchange ("the sector just before the point is shared") into the two cases. On an interior slit point, both arcs come from the same side. At an f×g vertex, both arrive in the quadrant that is negative for both slits, since a geodesic through a transverse vertex crosses both lines.
* **F3c.** In the δ count, note that exact charts do not depend on the sheet. Projective equality is exact (§1, and replay B found zero sign mismatches). So the mixed circuit is a closed loop of cells in `Y`, and CURL's increment `2πν` applies to it after basing. As written, "the winding of the directed circuit" glosses over the sheet change at the two jumps.
* **F3d.** Define "symmetric arc" (star-invariant, `P=*P`). Also note that a ρ-invariant odd return cannot occur (TIES §10/§1), so in item 3, "reversed return" always means a different arc.

Label: PROVED rel. the listed inputs is acceptable once F3a–d are in. §3 has **no numerical replay**, by the author or by me.

## 4. §4 — folds across arithmetic mirrors: correct, and the strongest new content

* (5) is right. `gH` with `g=[a₀,l;−pl,m]` has trace 0 and determinant −p, so it is an anti-holomorphic involution. Its mirror has endpoints `(l±1/√p)/m`, because `l²+ma₀/p=1/p`.
* White and black are exactly the cosets Θ and UΘ, from `g mod 2`.
* α meets only T's mirror. Separation is exactly (4).
* The fold `RXT ≃ g·HXH⁻¹` is right.
* Two black reflections compose into Θ (`S·S=1`), and torsion-freeness keeps distinct mirrors disjoint.
* τ and U both preserve `θ=arg(tr M+i(M₂₁−M₁₂))`, so the winding is preserved.
* Replay D confirms the theorem on every hit found: 345 white hits and 130 black pairs, all yielding the same winding with strictly smaller J. It also shows that the **order** of the two black folds matters, exactly as stated.

The white chamber-tree argument (disjoint, locally finite walls, a simply transitive reflection group, at most two minimal edges exchanged by T) is standard and correct.

Required or recommended fixes:
* **F4a.** Add the harmless degenerate case where the arc crosses a mirror perpendicularly. There R preserves the arc's line, and directedness forbids any retraced slit. The strict distance drop `|D−2t|<D` survives anyway. Also note the empty-output case `RXα=α`: it is impossible, because a directed path crossing slits has positive angle increment.
* **F4b.** Say which black mirror is "first": the larger one (smaller m), since the mirrors are nested.
* **F4c.** The fold theorem never uses primality: Θ and Γ₀(n)∩Γ(2) are torsion-free for any odd n, and `W₄` exists there too. Say so in the F3 screen. This is a *pass* of the composite falsifier: §4 is a level-agnostic descent and cannot by itself pay anything at 4545.

## 5. Form: §0, labels, screens

* **F0a (required).** The Result line omits §4 entirely, and §4 is the note's main constructive theorem. Add one sentence: "At any fixed positive winding, a white separating mirror or two black ones give a strictly smaller J at the same winding; hence a J-minimum at fixed winding has no white and at most one black hit; the white-reduced representative is unique up to τ." Scope it to a fixed winding, and say it forces neither a smaller winding nor Type II.
* **F0b (required).** "In particular no asymmetric minimizer crosses its star, and a symmetric one is simple" should read "…no asymmetric **least-J** minimizer's **arc** meets its star image; a star-symmetric least-J arc has no self-crossing".
* **F0c.** Complete the Label list:
  * SPLICE §1 for the "precisely" characterization and (1);
  * TIES §1 for the symmetries (used in §3);
  * DIAMOND §4 for J (restated, so optional);
  * MINWIND §5 (cited in §4 for agreement only);
  * EISEN §13 / U = W₄ (already listed).
* **F0d.** The F3 screen should say which parts use primality: the portal lemma, the character χ and the odd minimum. §1's ordering half and §4 do not (F4c).
* **F0e.** "Review: none" should be updated with this review and its sibling(s) at export.

## 6. Sharpest claims, stress summary

| claim | status |
|---|---|
| §1 coordinatewise order of equal charts, at any cost and at letter cuts | PROVED by hand; 12,679 replayed coincidences, 0 exceptions |
| §1 injectivity of signed charts at the odd minimum | PROVED (CURL + SPLICE parity); parity replayed on 12,679 pairs |
| §2 (2) and the alternating additivity | PROVED (Ptolemy); 1.68M quadruples, 0 failures |
| §2 forest at a signed chart | PROVED rel. DIAMOND §7 and the suffix lemma; **not** replayed at `r>1` |
| §3 opposite-sheet only, strict reversal, `≤r−1`, nesting, star and ρ statements | PROVED in outline; needs F3a–d; **no replay** |
| §4 fold descent (white; black pairs; ordered) | PROVED; 345 + 130 replayed hits, 0 failures |
| §4 white-orbit uniqueness and the τ-exchange pricing | PROVED in outline (standard reflection-tree argument); **not** replayed |

No priority search was done. Ptolemy/uncrossing and reduction by Fricke/Atkin–Lehner reflections are classical tools, and the note makes no priority claim. Recommended triage: NULL (structural); STATUS delta none; WAVES line only.
