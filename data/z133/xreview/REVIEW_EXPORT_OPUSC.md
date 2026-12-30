# REVIEW_EXPORT_OPUSC — hostile Claude Opus audit of the z133 master export

Pin audited: `8ee2b4c5e` (diff `64dabdfcc..8ee2b4c5e` on STATUS, WAVES, FRONTIER, OPERATIONS) against the source
notes' §0 blocks at that pin. Reviewer: Claude Opus (independent of the Astra author). Method: `git show`/reading
only; no computation, no reproofs of inputs, no literature search.

## Verdict: ACCEPT-WITH-MINOR-FIXES

No serious problem. ES is nowhere claimed. Both STATUS promotions (UNIFORM §1A, BYPASS §1D) match their notes' §0
RECORD triage and proposed deltas, carry the right labels and have the reviews the gate requires: four Opus reviews
for UNIFORM, five for BYPASS (B–D on §§6–8). No published record is improved, so one cross-lab review is enough. The
other 57 notes triage as NULL/BARRIER-SCOPED/METHOD-CX with STATUS delta none. None is promoted to STATUS. Caps are
met: STATUS has 250 lines, the new §1 items have 4 and 5 lines, and the WAVES entry has 10 lines plus its heading.
The counts are right: 59 notes = 58 lanes + STAIR, and there are 219 files in `data/z133/xreview/`, two of them
PAPERS reviews. The pause state and "local only, no push beyond z127" are consistent across OPERATIONS and STATUS §0.

## Required fixes (minor)

1. **STATUS §1A (UNIFORM row) and §1D (BYPASS joint record): priority.** AGENTS §3 requires "priority checked" for a
   RECORD. UNIFORM §6 offers only *selected comparisons, not an exhaustive search … or external priority claim*. BYPASS
   says "no priority claim", and its review E did no priority check. Add "priority unchecked (selected comparisons,
   UNIFORM §6)" and "no priority claim" respectively.
2. **Section ranges for UNIFORM are not the same in each file.** STATUS says "§§0–5", WAVES "§§1–5" and FRONTIER
   (line ~1172) "§§1–6". §6 is an Assessment. Use "§§1–5 (PROVED rel. §0)" everywhere.
3. **Post-review fixes.** UNIFORM §0 says "fixes in this revision not separately re-audited". BYPASS §0 says
   "corrections … not independently re-reviewed". Both STATUS rows say just "Opus-reviewed" or "four scoped Opus
   reviews". Append "post-review fixes not re-audited". This fits the six-line cap.
4. **The label legend has drifted.** The new STATUS §1 preamble says "PROVED rel. X" may include internal, unrefereed
   inputs, which is honest and needed for UNIFORM's HN (EFF) chain. FRONTIER line 24 and line ~1150 ("= proved relative
   to the published theorems X") and AGENTS §3 still say "published". FRONTIER line 1172 sits under the line 1150 legend
   but rests on internal inputs. Align the FRONTIER legend (the AGENTS change is for the user or director).
5. **STATUS §1D BYPASS wording.** "PROVED rel. multiscale minorant" names BYPASS §6 itself as an input. Replace it with
   the actual §0 inputs: POINTWISE_OMEGA10/11/13, H4 Lemma 5, z78 mass bounds, BLIND §§2–3, STEER §§2–4, FREE §1.
6. **WAVES z133 "−" bullet (cosmetic).** SIGNATURE §2's removal of the anchor/(H2) qualification is an upgrade, not a
   negative. It could move to a "+" bullet or have its wording changed. Optional.

## Checked and found supported
* **UNIFORM.** `ρ≪L³/m` (4≤m≤L⁵) and `≪m^−.35` beyond agree with §5 (6). The Thm U inputs (internal 3/4 theorem, BV,
  BT, PNT, Shiu; ineffective) and the `c_ε`/`A_ε` two-sided statement for m≥m_ε agree with §5. "Independent of GLN" is
  right, and (SEL_m) is kept separate (SEL §0). The FRONTIER §1 Akaka comparison is consistent. The superseded
  conditional row is replaced in STATUS and FRONTIER §5, with no duplicate row.
* **BYPASS §§6–8.** The joint κ<1/4, λ<1/3 statement holds at soluble p≡1 (840), with no (G). (G) and Page–Landau are
  needed only for prescribed endpoints. Neither exponent is improved. This matches the §0 STATUS delta. Folding the old
  κ<1/8/PNT, GRH and clean-scale clauses into the STEER-based κ<1/4 loses nothing. FREE's fixed-ℓ clause is kept.
* **FRONTIER §§3/5/6/7 spot checks against §0.** I checked SIGNATURE (§2 scope, §§5–7 nonzero Eisenstein vector, cusp
  case open, sign fix with re-review E). I checked the numbers for STABLE (Θ(log w), `exp(L^.93)`), HOP (`p^.0377`,
  `.525`), BACKBANK (`.5005`, §17A/B), BEND (`exp(10^−25(w/log w)²)`, PRIMITIVE/Hughes adaptations), PINCH (115/43,
  λ range, progression union), FREESLOT §5 (`L^(1−ε)`, debt-one b), GRAFT (`ℓ=log L`, so `w^100`), DASH (13/4 adaptive
  g), FALL §8 (no GRH), COLLISION (1.183, .49146), COST (`p^(1/8−ε)` CONDITIONAL on (CM)) and TRANSFER/SEL (no
  adoption). Base text is rewritten in place (W1′, E-b–E-d, §7 descent bullet) per AGENTS §4.
* **OPERATIONS.** The z133 authorization quote, pins, usage line, recovery notes and next-director pointer agree with
  FRONTIER §7's two open joins. The z132 block is preserved, and its literature action is recorded as complete,
  matching `paper/README.md` (6/8 passed, 2 no verdict). For the director: Claude usage is 47/50, so this audit and any
  re-audits are close to the ceiling.

## Not checked
* Proofs and inherited inputs: HN (EFF)/TTL3, the MN4 mass lemmas, BYPASS §3, the Hughes adaptations, the GRH/ERH
  inputs.
* Pinned review contents beyond the §0 summaries.
* Other STATUS/FRONTIER sections, except the spot checks above.
* paper/README.md and the TeX, except grep consistency.
* The unseen local board `.pi/side-agents/campaign-z133/`, and usage figures.
* External priority.
* The 'Export review pending' placeholder, which is ignored as instructed.
