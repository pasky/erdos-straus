# REVIEW_EXPORT_OPUS — independent hostile Claude Opus 5.5 audit of the z131 master export

Target: `git show 2f81e1d7f` and `git diff a0563abc2..2f81e1d7f -- STATUS.md WAVES.md FRONTIER.md OPERATIONS.md`, with the source notes read at pin `2f81e1d7f`: `notes/z131/THREE.md`, `INTERSECT.md` §§0,6 (and a diff of §§6–10 from `d08044a7f` to `1b266c1ea`), `SIDESTEP.md` §§0,1,4,6–7, `TWO.md` §§0–1, `DUAL.md` §0/§5, `REACH.md` §0, `WILD.md` §0, and the §0 blocks of `PRIMITIVE, RANK, FREE, UNLOCK, ONE, SMALL, COLLIDE`. Reviews consulted: `REVIEW_INTERSECT_OPUSF/G/H/I.md` and `REVIEW_SIDESTEP_OPUSE.md` (grep level). I used only git show, grep and reading. I ran no computation. The placeholder "Export review pending" is ignored, as instructed.

## Verdict: ACCEPT-WITH-FIXES (minor; no serious problem)

No ES claim, and no overclaim of the analytic stack. Every changed master-file claim matches its source note at the pin. The labels are proportionate, and the third move is correctly labelled CONDITIONAL throughout (FRONTIER §7, WAVES, THREE §0).

**Thresholds (all reproduced from the notes):**
* TWO: ≥`X L^−.2222` distinct b, and `c∈(X L^−.01,2X L^−.01)`; here `Y=X L^(−.01)` (TWO §1).
* DUAL §5: ≥`X L^−.30` b, with drop factors `>4L^.58` and `>L^.35/2`.
* THREE: ≥`X L^−.391` b and ≥`X L^−1.80` c, with `c∈(X/4,X/2)` and `z∈(X L^−.005,2X L^−.005)`.
* THREE's arithmetic, checked by hand: `2log2−1+.004=.390294<.391`; `+1.40` gives `1.790294<1.80`; `.5−(log2−.68)−.07=.416853>.405`. That last margin of `.01185` matches SIDESTEP §0.

**INTERSECT (9) ⇒ SIDESTEP (FR) survived the final pins.**
* INTERSECT is unchanged from `1b266c1ea` to `2f81e1d7f`.
* The corollary in INTERSECT §6 matches SIDESTEP §6's final (FR) on every point checked:
  * the lengths, `p^.049≤x≤p^.051`;
  * the m-range: SIDESTEP §7's `[exp(L/e^{2w^.98}), L·exp(O(wL/e^{w^.98}))]` lies inside (9)'s `[exp(L/e^{3w^.98}), exp(L/e^{.5w^.98})]`;
  * the conditional-on-W versus independent mean, an `O(1/r²)` difference;
  * the 1-bounded `α_m(C)ξ_a(C,W)`, which absorb the m-class mod `4su` and the Perron twists.
* Review G verified the interface explicitly (line 59: "Hence (9) ⇒ (FR)").
* SIDESTEP E's "route blocked" objection (F2a: Lemma 35 against the mask primes at short M) predates §§6–10. Review F addresses it directly: integral shears remove the mask primes from Lemma 35. SIDESTEP §4 now records that its objections concern only the earlier masked transfer. The early SIDESTEP audits therefore do not undercut the current route.

**WILD record.** It correctly replaces both the z93 `165/(4π²)` and z128 `39.954/π²` clauses in STATUS §1B and FRONTIER §3. No stale quote of either remains in the master files (git grep). The no-GRH range for 34.4 narrows from `(log p)^17` to `(log p)^19`, but 36 covers the gap, so nothing is lost. Five Opus reports exist, and they are cross-lab.

**Caps.** STATUS has 250 lines and the WAVES z131 entry has 9; both are within their caps. FRONTIER §7 rewrites the base text instead of stacking, and no reference to the old "Force a second move" item remains.

## Required fixes (minor)

1. **WAVES z131 `R` line, or FRONTIER §7 "Third strict move" parenthesis: state the review coverage.**
   * The THREE synthesis reviews A–C were at `4691c6d4f`. The integration edits `b9602d57a` and `3266c969b` were not re-audited.
   * INTERSECT §§6–10 were reviewed at `d08044a7f`. Review G checked the (9)⇒(FR) corollary at interface level (added at `22980de09`). The roughly 100-line post-review fix-up of §§6–10 through `1b266c1ea` was not independently re-audited.

   This gap is why CONDITIONAL is the right label. Readers of WAVES and FRONTIER should see it, not only readers of the note §0s.

2. **FRONTIER §7, label asymmetry: add a half-sentence reason.**
   * TWO depends on CORREL's adaptation of Hughes and is "PROVED rel." that adaptation.
   * INTERSECT (1),(9) and SIDESTEP (4) carry the same "PROVED rel. Hughes internals as adapted" label in their own notes.
   * Yet THREE is "CONDITIONAL", and WAVES calls these estimates "proposed".

   Being conservative here is fine. Without the reason, though, a reader may infer either that these estimates are unproved hypotheses or that TWO rests on firmer ground of a different kind. Suggested wording: "CONDITIONAL: the three estimates have internal proposed proofs, partly not re-audited after fixes, and the composition was reviewed before the final pins".

3. *(nit)* **WAVES z131 first bullet.** "analytic chains use Dirichlet GRH and Hughes…" also reads as covering the WILD bullet, and `C=36` uses neither. Suggest "the descent chains".

4. *(nit)* **STATUS §1B / FRONTIER §3 WILD clause.** The "incl." list could add z86 WILD §2 (Barkan–Hickerson, two-block transfer) and Z68_SIGN gluing. For 34.4 it should cite z128 WILD §§1–5, not only §2 (see WILD §0 Label). "incl." is not wrong, just thin.

## Spot checks passed (headline level)
* PRIMITIVE: the scale `exp(exp(10²⁰√w log w))` with `w=log₂p`; not polylog.
* RANK: any fixed number of power drops at `p≡1 (8)`, with a power-saving exceptional count, not pointwise.
* FREE: the `.85` and `.90` exponents.
* UNLOCK: the `p+16` divisor statement.
* SMALL, COLLIDE (model only) and ONE: scopes consistent with each §0.
* OPERATIONS: the pause, and both budget readings (63/32) within the authorized 65% and 50%.

## Not checked
No reproof of any input or of Hughes internals. No audit of WIDE, CORREL, MESH, MANY, REACH or COVER beyond their §0 blocks. No literature or priority check, and no verification of the user quotes in OPERATIONS. FRONTIER §§3 and 6 outside the changed lines were not read.
