# REVIEW_EXPORT_OPUSB — hostile Opus 5.5 audit of the z131 master export

Pin audited: `2f81e1d7f` (diff `a0563abc2..2f81e1d7f` of STATUS, WAVES, FRONTIER, OPERATIONS), with source notes and reviews read at that pin.
Reviewer: Claude Opus 5.5, independent of the Astra authors. Method: `git show`/`git grep` and reading only, no computation.

## Verdict: ACCEPT-WITH-MINOR-FIXES
I found no serious problem: no overclaim, no ES or eventual-ES claim, no missing label, and no STATUS/FRONTIER desync. ES is stated as open everywhere.

## Checked
* **WILD RECORD (STATUS §1B, FRONTIER ~l.614).** The two passages match word for word. They agree with `notes/z131/WILD.md` §0: C=36 without GRH; C=34.4 for `q≥(log p)^19` without GRH, and for arbitrary growing q relative to Lean-checked Dirichlet GRH; q-form only; no priority claim. §5 has `6·5.7314=34.388<34.4`. Both superseded clauses are fully removed with no stale copy left: z93's `165/(4π²)` and z128's `39.954/π²`, whose `(log p)^17` range is dominated by 36. `165/(4π²)` survives only in WAVES z93 history, which is fine. All five reviews A–E exist at the pin and are ACCEPT-WITH-FIXES with RECORD triage confirmed. §5 (34.4) has two of them (D, E). Gate: this is a repository record, so one cross-lab review suffices (AGENTS §3); "repository comparison only, no priority claim" is stated.
* **FRONTIER §7, descent item.** The numbers match the sources:
  * `TWO.md` §1 (1): `H>4b`, `Y=X L^−.01`, `X L^−.2222`;
  * `DUAL.md` §5 (6): `H>4bL^.58` and `Y=X L^−.35`, giving factors `>4L^.58` and `>L^.35/2` at `X L^−.30`;
  * `THREE.md` (1): the intervals, `X L^−.391` b and `X L^−1.80` c.

  THREE is correctly labelled CONDITIONAL on INTERSECT (1),(9) and SIDESTEP (4). The Hughes reliance is correctly described as "proof internals as adapted, unrefereed". The scope (selected levels, not over levels, different population, not BIT's original Ω) is stated.
* **FRONTIER §6, new z131 line.** It matches the source §0s: FREE (1) `P=c²+4pg`, `K=nk₂`, exponents .85/.90 and §6 projective; HARMONIC §6, THIRD §§6–9; ONE §7 ("all S signs positive", classical `k|p+1`); SMALL; UNLOCK; and COLLIDE §3 as model only. COLLIDE is merged with HARMONIC as its triage asks. The director's credit for the `k₂` idea stays in FREE §0, which is fine.
* **WAVES z131.** 9 lines, under the 12-line cap. All 33 `notes/z131/` notes are mentioned. The labels agree with their §0s (PRIMITIVE scale `exp(exp(10²⁰√w log w))` "not polylogarithmic"; RANK "almost all p≡1 (8)"). `R`: there are exactly 128 `REVIEW_*` files in `data/z131/xreview/`. Placeholder ignored as instructed.
* **STATUS caps.** The file is still 250 lines, since the edits are in place. The §1B item has 4 lines.
* **OPERATIONS.** The pause and the authorization quotes are recorded. Usage of 63% Codex / 32% Claude at export is within the authorized 65/50, and the launch reading of 50/26 matches the z130 export. The local-only and no-push statement is kept.

## Required / recommended fixes (all minor)
1. **STATUS §1B and the FRONTIER WILD passage:** the WILD §0 STATUS delta ends "GLUE (11)–(12) win above the §0 crossovers", and the export dropped this. Add it inline, without adding lines, e.g. "the p-only GLUE bounds win for `q≥p^{.0443}` (36) or, rel. GRH, `q≥(log p)^{.583}`". Otherwise a reader may misread the record as an improvement in λ(p) in general. (Recommended.)
2. **Same passages, input list:** "for 34.4 z128 WILD §2" should be "z128 WILD §§1–5" (§1 list restriction and §§3–5 screening are also used, per WILD §0). Also add z86 WILD §2 (Barkan–Hickerson, two-block transfer), which was dropped together with the z128 clause. Optionally write "five Opus audits (two of §5)".
3. **WAVES heading, "30 Astra lanes + director":** there are 33 notes. Please confirm the count of lanes versus notes; I could not verify it from the repository.
4. **FRONTIER §7 (optional):** the compressed TWIST clause lost "at the weaker drop factor ≍(log p)^.0001", which is a useful scope qualifier.

## Not checked
* No proofs re-derived and no inputs re-proved.
* No Lean audit or numerics.
* No priority or literature check.
* Not checked: OPERATIONS usage meters themselves, the untracked board `.pi/side-agents/campaign-z131/`, and sections outside the diff, beyond grep spot checks for stale `z130` and record strings.
