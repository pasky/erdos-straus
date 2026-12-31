# Hostile cross-lab audit of the z135 master export (Claude Opus 5.5)

Diff reviewed: `git diff f5a0ead89..fe0055107 -- STATUS.md WAVES.md FRONTIER.md OPERATIONS.md`, against the §0 blocks (Result,
Label, Scope, Review, Triage) and the cited statements of the z135 notes **at `fe0055107`**. The rule I applied is that the
source wins (AGENTS §2). The phrase "Export review pending" is ignored as instructed.

## Verdict: ACCEPT-WITH-FIXES

I found no serious problem. No changed claim exceeds its source scope in a way that would mislead a reader of STATUS
about ES. ES is stated as open everywhere, and nothing is CLAIMED. The EVERY/MESHES promotion meets the cross-lab gate:
EVERY has two Opus ACCEPT-WITH-FIXES reviews, and MESHES A has two (A in full, B at its interfaces). The one new device,
pin averaging, was checked in `REVIEW_EVERY_OPUS.md` §1. The fixes below are all about scope wording and gating.

## Required fixes (by location)

1. **STATUS §1D, "Joint strengthening" clause.** It directly follows the sentence "Prescribed endpoints in BYPASS §7's
   range additionally rel. (G), Page–Landau". EVERY chooses the pins f,g by averaging (EVERY §1 Theorem: "We choose the
   pins, not arbitrary preassigned f,g"). Add "pins chosen, not prescribed". EVERY §0 and MESHES §0 also say that the
   post-review fixes were not re-audited. Write "Opus-reviewed, post-review fixes not re-audited", as the BYPASS line
   above already does.
2. **Gate (STATUS §1D / WAVES z135 first `+` line).** For HEADLINE/RECORD, AGENTS §3 requires "priority checked", and
   EVERY/MESHES have none. STATUS correctly says "priority unchecked", and the row has precedent for that. WAVES says
   "Internal RECORD" without the qualifier, so add "priority unchecked" there too. Otherwise run a priority check
   before the director's final close.
3. **`notes/z135/EVERY.md` §0 Triage** still says "RECORD candidate, cross-review owed". This is stale given its own
   Review line and the promotion. Update it to "RECORD (clause in the joint row), two cross-lab reviews".
4. **FRONTIER §4, z135 MESHES §§4–6 sentence.** In the BUDGET_MULTI context "pay in (7)" is ambiguous, so write
   "MESHES (7)". MESHES §0 B also requires `R<p` on X (and S). Add "`R<p`" to the X clause.
5. **FRONTIER §6, z116/LOOP line, QUOTIENT clause.** In the note, "(Q)" labels a display (the exchange configuration of
   QUOTIENT §1, label "PROVED elementary for the drop"). Elsewhere in FRONTIER §7, (Q) names a hypothesis (REFRESH).
   Write "in QUOTIENT's exchange configuration (Q)" so that it does not read as CONDITIONAL.

Optional:
* The new §6 "Pooling budgets" bullet and the §6 bullets for STEEP and MINUS label Dirichlet GRH differently:
  "CONDITIONAL on Dirichlet GRH" for BRACE but "PROVED rel. … Dirichlet GRH" for STEEP and MINUS. Each label follows
  its note, so this is acceptable, but harmonizing would read better.

## Checked and consistent (no change needed)

* **EVERY/MESHES statements.** I checked κ<1/4 and λ<1/3. The bound `y=exp((log 2X)^κ)` is at least
  `exp((log p)^κ)`. I checked "≥2 distinct per triple", the sign range `(log p)^{max(3κ,2λ)}`, the count
  `X exp(−L^{s+ε})` and "selected / constructed inputs" in STATUS, FRONTIER §3 and WAVES. MESHES B on FRONTIER §4 has
  κ<1/5 and EVERY's output screen κ<1/4. The STATUS row stays at 5 lines and STATUS has 250 lines, both within the caps.
* **The other cited §0 scopes match FRONTIER §§6–7 and WAVES.**
  * TANDEM: 2521 and 295201, prime-power R, CERTIFIED by two engines.
  * STEEP: the ℓ range, ℓ|N linkage, the r≠s condition, the window `L^1.03<R<L^2.7`, and the label rel. Dirichlet GRH.
  * RADIAL: the quantiles `L³/w` and `L³`, which are in probability, not pointwise.
  * ALLOY and OFFSET: (4) is the even one-leg branch; the fourth-power repeat test; S pays only by repeats.
  * RANKS, LADDER (`p^{13/9}` unless rs=M; `o(p²)` by Siegel), COSTS (condition (3): n even and `ord_R(−a)=2^n−1`),
    COLLIDE, BRACE §1 (both slots in one triple; GRH-conditional §§2–6), ORBITAL and LOGJAM (HL), ARCADE (weighted
    law, `H_ES=f`), MINUS, FRESH, SPLIT, DELTA, PRUNE, FERRY, TOLL (sketch-level §5 is disclosed) and HELIX.
* **The four unreviewed notes** (CIRCULATE, DEVIATE, RECUR, STAND) appear only in WAVES, marked "? Assessment,
  unreviewed". None is cited in STATUS or FRONTIER.
* **Review counts in the WAVES R line.** There are 29 reports in `data/z135/xreview/` covering 26 notes. With the 4
  unreviewed notes this makes 30 notes, which matches "28 lanes + OFFSET, EVERY".
* **OPERATIONS.** The z135 block is consistent with the pause, the local-only and no-push rules, and the owed reviews.
  I did not verify the quota figures.

## Scope and non-checks

This audit covers wording, scope, labels and gating only. I did no computation, did not re-prove anything, and did no
literature or priority search. I read the notes' §0 blocks and targeted statement extracts only: EVERY §§0–3, MESHES
§§0–2, STEEP §1, BRACE §1, ALLOY (4), COSTS (3) and QUOTIENT (Q). I did not audit the internals of the inherited inputs
(BYPASS, SCARCITY, VEER) or the quota and usage numbers. The unchanged base text of FRONTIER and STATUS is outside
scope.
