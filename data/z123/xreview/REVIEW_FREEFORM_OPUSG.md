# Hostile cross-lab review — FREEFORM round two (§§6–11), subpower odd winding

Reviewer: Claude Opus (side agent z123-rfreeformg), independent of the Astra author.
Object: `notes/z123/FREEFORM.md` at `f6bac4fde`, re-read at the correction pin `23be3f5bf` (logistic band fix, plus the R1 §0 and §§1–5 edits from `ead6588c0`, which are outside this review).
Dependencies read: `e30616671:notes/z123/REDUCE.md` §§7–10; `82ff013d9:notes/z123/STRIP.md` §§1–5; `notes/z120/UNWIND.md` §§0–5 including the Dec 28 erratum; `notes/z115/MINWIND.md` §8.

**Verdict: ACCEPT-WITH-FIXES** for §§6–11 as a scoped relaxation result. The claim is that for every fixed ε>0, at primes `p≡1 (4)`, the based paired-positive odd θ-winding is `≪_ε p^ε`, and the symmetric odd winding through any prescribed negative Fricke midpoint with `min(U,K)≤p^(1/2−κ)` is `≪_{ε,κ} p^ε`, with the multiplicity of §11. This is **relative to REDUCE R2 §§7–9 and STRIP §§1–5**. At the pins I reviewed, `e30616671` and `82ff013d9`, both still said `Review: none`. Both have since been reviewed on main (Supplement §6). Promotion to STATUS needs those reviews to be cited (F3). The result is **not** ES, not winding one or Type II, and not eventual ES. It is ineffective and gives no uniformity as ε→0.

I found no genuine gap in §§10–11 or in the §§7–9 interfaces they use. The one real defect in my scope was the ordering of constants in §8 item 3, where R was chosen after σ_i. It was found independently by the author and me, and `23be3f5bf` repairs it correctly (§2 below).

Triage: RECORD (it would supersede the `1/23` in the STATUS odd θ-winding row) once the dependency reviews are cited (Supplement §6). Because the improvement is large, I recommend a second independent review (Astra-authored, so a second Claude audit or a third-lab audit) of §§8–9 together with REDUCE §§7–9 before the STATUS edit.

## 1. Coverage

What I checked line by line, by hand:
* **§10, composition.** I checked:
  * that the STRIP and taper deletions are disjoint;
  * the first line of (6), with the fixed `c_i`;
  * the divergence ledger: tiny cells have zero breaks as well as zero net divergence; bad cells have neither deleted high ends nor tiny-singleton neighbours; taper endpoints are ordinary;
  * (11);
  * the marks count;
  * the piece-length lemma, in every case: no internal event; only bad internal events; intact cycles without marks; cuts made by the taper;
  * the derivation of `V_i(X)≪(N_i(X)+P_i)/H`.
* **§11, the hierarchy and the residual flow.** I checked:
  * the choice of `i` and that `Q_i` is monotone in i;
  * (12)→(13);
  * the residual-graph facts: no used arc enters; exactly k used arcs leave; unused outgoing tails lie exactly at level j; all cuts `0≤j<dist(sink)` are substantial with no omitted levels;
  * the bin and level count across the switch of minority side;
  * augmentation and decomposition;
  * the leg attachment, parity (sheet change in part 1, negative definiteness in part 2) and the global `r`, `r_sym`;
  * the prescription to a cell and a chosen lift;
  * the multiplicity exponents, and prefix-freeness under attachment and Fricke doubling (the g word of `J J*` begins with that of J).
* **§9.**
  * Hyperbolic case: the conjugation scales the off-diagonals by `λ^{±2}`; the `p^{−O(1)}` lower bound from the algebraic-integer norm; the O(log p) length in either direction; the "both off-diagonals zero ⇒ whole cycle" case.
  * Parabolic case: `B_j` is quadratic in j; the extrapolation bound `≥cL` from maximality and stable pairing; the interpolation derivative `O(L/n)`; ≫n eligible visits in band (10) on each side of the first and last bad visits; ordinariness of the eligible visits; the O(H) endpoint charge.
* **§8.**
  * The finiteness of the lists `𝒞₀⊂𝒞`.
  * The partial-permutation and full-periodicity claim: by injectivity, a repeat forces the whole recorded sequence to be periodic.
  * The rule (8) and (9) for how E changes after one period: `E_{j+1}=X⁻¹E_jX`.
  * Freeness, which excludes trivial periods.
  * The sandwich-protection limit argument at its interface with REDUCE §8 and STRIP §2.
  * How the bad, outer and ordinary classes cover every J-compact event.
* **§7.**
  * The finite centre list ℒ, which is rational up to scale.
  * The marked-space bookkeeping: `Γ(2)Z=Γ(2)DX/√p`, so the radius tests are properties of the f label.
  * The at-most-one-pair compactness argument and the order of tolerances in it (`θ`, then `r_i`, then the pair tolerance, then `σ_{i+1}`).
  * The count of ordinary cells (7): convex half-planes, sides within tolerance, and that the cell is not a sandwich.
* **The whole order of constants** (§2).
* **Interfaces with the dependencies.**
  * REDUCE §7's hypothesis on C holds for every representative `γCg` (γ,g∈Γ(2)).
  * The h lower bound REDUCE gives (item 2) is the one used for `h₀` and b.
  * REDUCE's "high" uses the same constant `D=D₁` as STRIP.
  * STRIP's J₀, J and K are slotted as J, J′ and `K_i`.
  * MINWIND §8.1's condition-2 retention uses adjoint growth, so it stays uniform for labels just outside `r_i` (my initial worry, resolved), and it carries over verbatim to marked coordinates.

Replayed (`/tmp/rvF/chk.py`, uv, `ulimit -v 900000`, under 1 s, one process; not committed):
* the positive words `AB` and `BA` are parabolic (trace −2), confirming that long parabolic periods really occur;
* the third finite difference of `X^{−j}B₀X^j` is exactly zero for `X=AB`, checked in rationals;
* the logistic-band remedy: `retained ≥ (F(R)−F(R−1))·μ` with `R=k+1`, on 10⁵ random segments through `|b₀|≤k`. The minimum ratio was 2.69, and the inequality is proved by hand below.

**Not checked:**
* the internal proofs of REDUCE §§7–9 (stability lemma) and STRIP §§1–5 (strip lemma); I checked only their statements and the hypotheses FREEFORM feeds them;
* MINWIND §8.1–3 and UNWIND §1.1 beyond the parts quoted;
* Bourgain–Gamburd and the pressure replay `scripts/z120_unwind_pressure.py`;
* the §4 and REDUCE §§3–4 anchor constructions, beyond the uniformity in `U≤p^{1/2−κ}` and the sign range `−1<ρ<0`;
* §§1–5 (round 1), and §12 (in development);
* measurability, beyond the finiteness argument;
* any numerical minima.

## 2. Order of constants, and the `23be3f5bf` remedy

At `f6bac4fde`, §8 item 3 chose R "so the two logistic tails total less than σ_i/4". But J, J′, `K_{i+1}` and hence ℒ depend on R (§7). `ρ₀` depends on ℒ, and `σ_{i+1}` depends on `r_i`, L and `ρ_i`. As written, the order was therefore circular.

The remedy: take `R=2log K_i+1`. Every `K_i`-compact segment has a joint compact point with `|b₀|≤2log K_i=R−1`. If the segment's b₀-interval runs past +R, the retained part contains `[R−1,R]`. If it runs past −R, it contains `[−R,−R+1]`, of equal F-mass by `F(−x)=1−F(x)`. Since `μ≤1`, the retained part is at least `c_iμ` with `c_i=F(R)−F(R−1)`. Holes of total length `<c_iσ_i/2` cost at most a quarter of that in F-mass, so `w≥c_iμ/2` on the edges tested by `Q_i`. The terminal convention changes F only by `O(1/p)`. The corrected order is consistent:

`K₀ → (R_i(K_i), D₁, J_i, J′_i, K_{i+1})_i → ℒ → σ₀, ρ₀ → [per stage: holes(𝒞, c_iσ_i) → L → θ → r_i → pair tolerance → σ_{i+1}, ρ_{i+1}]`.

Here h₀, b and 𝒞 depend only on ℒ and J′. STRIP's J is fixed before θ, as STRIP requires. **ACCEPT** for the remedy.

## 3. Points stressed and found sound

* **The new ingredient: no error term in (7).**
  * UNWIND's `p^{1+ε}σ³` error came from labels near two pairs within `O(σ)` with `σ→0`. Here the tolerance is fixed, so such labels are within a fixed radius of a finite ℒ. They need not be counted, because they are never charged:
    * (7) counts only ordinary cells;
    * the 1/σ factor is O(1) because `σ_{i+1}` is fixed;
    * the mass at bad cells is covered by pieces of length O(1/H) charged to marks.
  * I looked for a long retained stretch with no mark. None can exist:
    * events are J-compact, and every J-compact event is ordinary, medium, tiny or bad;
    * tiny events carry no retained edges;
    * consecutive bad events are within b steps, because arcs incident with bad cells have `h≥h₀`, and so lie in one outer block;
    * long parabolic blocks lose all their bad visits;
    * hyperbolic blocks have O(log p)≤1/H visits;
    * a mark-free intact cycle is a whole block, and such cycles are deleted.
* **Breaks versus net divergence.** The volume argument needs broken pairs, not net divergence. I checked:
  * at tiny cells, both members of every affected pair are deleted, since internal high traversals are paired among themselves first;
  * every break lies at a mark.
* **Residual cuts.** Distances are measured from the external source, and the anchors are attached at cost 0. So every integer cut `0≤j<dist(sink)` contains all but k of the first list and excludes all but k of the second. No levels need to be omitted, and (12) applies to every level.
* **Q-protection.** Taper-deleted edges join two outer visits, so both incident f labels are within ρ_i and the edge is not in `Q_i`. Edges incident with outer states have h bounded below (so they are not part of the `h<H` arc deletion) and have no sandwich ends.
* **Lifts and prescription.**
  * Part 2 works for either lift.
  * K small is reduced to REDUCE §3 via S, which fixes colour 1 and so preserves the arrows.
  * U small works for `−1<ρ<0` because `2<ρ−y₀<5`.
  * `1≤i<p` holds since U≥3.
  * `r_sym` is supplied at every `p≡1 (4)` by a Pollack prime `q≡3 (4)` with `χ_p(q)=−1`, giving `K≡3 (4)` automatically.

## 4. Required fixes (by location)

* **F1 (§8 item 3 and §10, "Protection") — DONE in `23be3f5bf`.** This was the R/σ_i ordering above; the fix is verified.
* **F2 (§11, "Directed inequality").** "`O_ξ(p^{4ξ}log p)` actual edges on **each** middle" is too strong. Flow decomposition bounds the total cost by `k·max dist`. Only by Markov do at least half the paths, still ≫A of them, have middles of length `≤2·max dist`. Say so, and run the multiplicity pigeonhole on those paths.
* **F3 (§0 and §6, label and review).** Cite the reviews of REDUCE R2 §§7–9 and STRIP §§1–5, which exist on main per Supplement §6 but were absent at the pins I reviewed, and gate the STATUS replacement on them. Replace "CLAIMED pending review" with the canonical form: PROVED rel. …, cross-review owed. AGENTS reserves CLAIMED for ES proofs and disproofs. Name RAMIFY's overlapping strip argument, since §§10–11 rely on STRIP's statement.
* **F4 (§9, parabolic, "initial and final bounded remainders").** Make explicit that a bad visit in the first or last partial period of a long block is impossible: it would give `‖B₀‖=O(r_i)`, yet `‖B_{−1}‖≥cL` with a step of only `O(L/n)`. That is why ≫n eligible visits remain on both sides. The phrase "cost O(1) visits" is unclear.
* **F5 (§7, "Retaining anchors").** The uniform failure probability ≤2/100 for "outside `r_i`" comes from MINWIND §8.1's adjoint-growth step, which is uniform for labels arbitrarily close to the `r_i` sphere, applied in marked coordinates. It does not come from "shrinking `r_i`". State this, and state that the patches are disjoint at the chosen radius.
* **F6 (§0 Result and STATUS delta).** Put the round-two statement, with its exact scope, in the Result line. Note there that it removes the `(p/A)^{1/4}` factor of UNWIND (7), so the bound no longer depends on the anchor exponent. The STATUS row text must keep "not winding one (Type II), not ES", "ineffective, no uniformity as ε→0" and the `p≡1 (4)` scope. The κ-dependence and the `min(U,K)≤p^{1/2−κ}` restriction must appear for part 2.

## 5. Falsifiers and screens

* **F1–F4 (§0 table).** These are adequate. The argument uses the signed χ cover (it fails at odd squares), prime-level private slits and the Γ(2) colours. Nothing in it forces winding one, so numerator 8 at 241, the case 4545, and the 3361 restriction screen all remain untouched.
* **Barrier map.** The claim does not conflict with STATUS or FRONTIER: no growing lower bound on the odd winding is recorded.
* **Sanity check.** The bound is now independent of A, including part 2 with small T. This is consistent with where the A-dependence used to come from: only from the `σ=(A/p)^{1/4}` balance of UNWIND, which round two removes.

## 6. Supplement (2026-12-28): the dependency reviews

My review was done in this worktree at the target pins `e30616671` (REDUCE) and `82ff013d9` (STRIP). At those pins both notes said `Review: none`; that is the only sense in which I called them "unreviewed" above. On main at `dae4842cb` both now have cross-model reviews and author fixes:
* REDUCE R2 §§7–10: Opus C review `60a2d7fa2` (`data/z123/xreview/REVIEW_REDUCE_OPUSC.md`, reviewing `e30616671`), ACCEPT-WITH-FIXES, with fixes in `394e505e6`.
* STRIP §§1–5: Opus review `35e76ab8d` (`data/z123/xreview/REVIEW_STRIP_OPUS.md`, reviewing `82ff013d9`), ACCEPT-WITH-FIXES, with fixes in `c7b12967e`.

I have confirmed only that these commits exist and what their §0 review lines say. I have not re-audited the reviews or the fixed texts, so my interface checks in §1 still refer to the pinned versions. The verdict is unchanged. F3 now asks only that the round-two §0 cite these reviews and check that the fixed statements still match the interfaces used in §§7–10. Additional independent reviews (E/F) were reported to be under way.
