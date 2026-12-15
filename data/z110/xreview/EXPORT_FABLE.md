# EXPORT_FABLE — z110 master-export consistency and scope audit

Reviewer: Claude (Fable), other lab than the Astra director who drafted the master diff. 15 Dec 2026, 23:06–23:14 UTC.
**This is a consistency/scope audit of the master diff against the reviewed notes. It is not a proof review of any note.**
ES is OPEN. Nothing in the diff claims ES, ES for large primes, or a decision of IE₁ provability; I found nothing that should be CLAIMED.

## 0. Pins and verdict

* Math assembly: `0454be3051423a8dc30c3a22ed48b39bfd2a6587` (`campaign/z110`, clean tree; 43 files added over base, all under `notes/z110/`, `data/z110/`, `scripts/z110_*`).
* Reviewed master diff: `export.diff`, **SHA256 `94ce10a02018fa0db65760459b5a9c2bd190f1ea04b2e5d04069246c5165e548`**. Recomputed identically from
  `git -C es-z110-masters diff --no-color --no-prefix --full-index 8167c131b -- FRONTIER.md OPERATIONS.md STATUS.md WAVES.md`; only those four files are modified there; `git diff --check` clean.
* Base: `8167c131bedec33dc57edb4fbf51cd66a8fa12a5`.

**Verdict: ACCEPT for export at this digest. No MUST-fix. Six SHOULD-fix wording/label items (§3), none changing a mathematical claim.**
Any edit to the four files changes the digest and needs a recheck of the changed lines.

## 1. What was checked

| check | result |
|---|---|
| 11 notes at assembly HEAD byte-identical to their final author pins (BRAUER `03abc1e43`, HOLZER `5a54c535f`, UNITS `d52e8c9c3`, FIBRES `8ff5c523b`, FREE `6b9377994`, ARTIN `8d5b3730b`, SECTION `6cefd39a1`, RISE `2dcbb2f01`, NOVA `9cc319bf3`, QUAD `ca46fa012`, CONTACT `8d25efda8`) | yes, all 11 (blob comparison) |
| 15 report files identical to the listed reviewer pins; `REVIEW_RISE2.md` (last commit `b60402a0b`) arrives through the RQUAD2 pin | yes |
| Each report's coverage reaches the final author pin | yes for all 11 notes: BRAUER R2 whole file §§0–10; HOLZER and HOLZER2 final `5a54c535f`; UNITS and UNITS2 `d52e8c9c3`; FIBRES addendum `8ff5c523b`; FREE R1/R1b/R2/R2b through `6b9377994`; ARTIN addendum `8d5b3730b`; SECTION and SECTION2 `6cefd39a1`; RISE R32 `2dcbb2f01` (+RISE2 for the three Astra-originated asides); NOVA `9cc319bf3`; QUAD and QUAD2 `ca46fa012` (first report: light review only of §21); CONTACT R6 `8d25efda8` incl. Theorem F |
| Cross-lab direction | 13 Claude reports on 9 Astra notes; Astra reports on the Claude notes RISE and NOVA; RISE2 is a Claude check of Astra-originated remarks inside RISE. Consistent with AGENTS §3 |
| WAVES `R` count "16 cross-lab reports" | exactly 16 `REVIEW_*.md` in `data/z110/xreview/` |
| Caps | STATUS 242 lines (≤250); changed §1 items 5 and 3 lines (≤6); §2 still 6 items, none added; WAVES z110 entry 11 lines (≤12); FRONTIER edits in place with (z110) tags, no top-of-file block; §6 additions merged into two existing lines |
| Triage routing | FREE (RECORD, repo comparison) replaces its §1D clause, one cross-lab review, not a published-record claim; splices (BARRIER-SCOPED) merged into FRONTIER §6 line; CONTACT (METHOD-CX) merged into its FRONTIER §6 line; BRAUER/HOLZER/UNITS/ARTIN/FIBRES (BARRIER-BROAD) get FRONTIER §3 entries plus the §4 checklist line; QUAD §§10–20 and SECTION merged into one §3 all-squares entry as SECTION's §0 proposes; NOVA (NULL/DATA) WAVES only; QUAD §21 (CONDITIONAL) WAVES only |
| ES / IE₁ statements | STATUS §0, WAVES `→`, OPERATIONS all say both remain open; "None constructed", "No contradiction", "No sufficient supply" present where needed |
| OPERATIONS incident paragraph | FREE R2b `6b9377994` committed 21:43:00 UTC and its acceptance `79fbbba66` 21:43:43 UTC (docs-only +6/−6 over R2), both before the 22:13 UTC interruption, as stated. BRIDGE has no note or report in the assembly. I did not open held drafts, alert files or scratch |

Claims compared line by line with the note text (statement sections and §0, not proofs):

* **FREE** (STATUS §1D, WAVES, FRONTIER §6): Theorem of §1 (fixed prime `q≥11`, `0<κ<1/3`, infinitely many `p≡1 (840)` with least nonresidue q and `exp((log p)^κ)<J(p)<∞`, positive rational heights only, length ≤3); §6 round bound `((κ−b) log log p − O(1))/log 3` (the masters' "polylog seeds, Ω(log log p)" is weaker than the note); §7 `(1/11+o(1))p⁴`, Schinzel-conditional prime sharpness. Match. The z79 prescribed-endpoint `A_min` statement rel. (G) is retained by pointer; the dropped z79 subsequence clause is implied by the new one as the note's own reviewed STATUS delta says (`J ≤ A_min`; I did not re-derive this).
* **CONTACT** (STATUS §0, WAVES, FRONTIER §6): C–D supply at every prime `p≥5`, `h=4,8`, both charts, loss `p^{−j/b(M)}` for any `b→∞`; §10 17-order test CONDITIONAL on (V) with `M→0` profinitely and `log k=o(M)`; Theorem E with (18) exactly in orientation `μ=p` (chart I at `M+1`); Theorem F `2^{v₂(M)}≪log k=o(M)`, eventually `μ=p`. Match. Theorem A (Dickson-conditional) is not exported; fine.
* **RISE** (STATUS §2.4, FRONTIER §3/§4, WAVES): Thm 2.1(a)–(c) ("each of (b),(c) gives `IE₁⊬ES`"), cutoff `d≤2P`, Prop. 2.6 (`U⊢M ⇒ U⊢Lag`), Cor. 2.7 (with Γ′, prime QR), (SR) for `(−1,P)`. Match.
* **QUAD / FIBRES / SECTION** (STATUS §1E, §2.4, FRONTIER §3, WAVES): Φ_m statement (§§2–4); both factors infinite (§§4,8, Chang); §17 near powers (rel. FIBRES (F), which STATUS cites); §18 equivalence with the `d²<P` refinement, correctly marked as not needing all-squares; FIBRES Theorem parts 1–2 and the `P^m+1` statement of its §0; SECTION Theorem `Π=s(G)*⟨τ⟩`. Match. §21 appears only as CONDITIONAL.
* **BRAUER / HOLZER / UNITS / ARTIN**: §0 statements and scopes; ARTIN §4 item 2 (embedding of the ring class field suffices, no squareclass assumption), §3 hypothesis for the 2-group statement; UNITS wording on Smith Q5.5/5.6; QUAD on Q5.3; ARTIN "partial Q5.4". Match, with "no priority claim / priority unchecked" carried into all three masters.
* **NOVA** (WAVES only): 42 of 20,513; 27-input panel (22 searched, 5 witness-only), numerators 9/25, 93097 needs 49 outside the panel; labelled CERTIFIED with engine, "Not ES failures". Match with §0 and the report's ACCEPT line.

## 2. Omissions

Nothing found that a reader of STATUS would need and is missing. Not exported, reasonably: CONTACT A; RISE Prop. 2.8 and §4 nulls;
QUAD §9 (nonstandard prime divisor in IE₁, rel. Wilmers); ARTIN §4 item 3 (all-squares ⇒ representation for 2-power class number — a
candidate extra clause for the FRONTIER all-squares entry, optional); BRAUER §§6–10 content (cited by section, not described).

## 3. Issues (all SHOULD, non-blocking)

* **S1 (FRONTIER §3, "All-squares test").** "…has 2-divisible Picard group. *In that group* the decomposition image…" — the antecedent reads as the Picard group. FIBRES part 2 is about `G=π₁(Spec R[1/2P])(2)`. Say "In the pro-2 fundamental group off 2P".
* **S2 (STATUS §1D heading).** "(PROVED, z78–79, z110)" replaces "(z78–z79, Opus-reviewed)". The body has clauses rel. Gallagher, Dirichlet GRH, (G), and the z110 clause rel. a finite check and the unrefereed z79 transfer. A bare heading label is broader than the body; suggest "PROVED rel. the inputs below".
* **S3 (STATUS §1E new row; gate).** AGENTS §3 asks "priority checked" for §1 HEADLINE/RECORD rows; this row is in §1 with "priority unchecked", four of its five notes self-triage BARRIER-BROAD, and BRAUER and ARTIN have one review each (UNITS, HOLZER, QUAD two). The row is honestly titled and disclosed, so I accept it, but the statements that answer Smith 1993 Q5.3/Q5.5 are the ones a reader will quote: OPERATIONS "Owed (z110): none owed for promoted math" should add that the literature/priority check is not done (QUAD §3 also says the original PDF was not checked, OCR only).
* **S4 (STATUS §2 item 4).** The rewritten z109 sentence drops "no priority claim, precedents in §0" and the named inputs (z79 Bézout, z84 Gram LLL, van der Blij, z108 decoder); FRONTIER §3 keeps the inputs. Restore "no priority claim".
* **S5 (WAVES `→` RISE line).** Bare "PROVED (`RISE.md` §§1–3)". The note's labels are all "rel."; in particular the "also prime QR" clause is Cor. 2.7, rel. z110 BRAUER §§3–4, and the Lagrange clause goes through IE₁ with LE₁ and conservation. Suggest "PROVED rel. §0 inputs".
* **S6 (STATUS §0 campaign state).** "at each prime" → "at each prime `p≥5`". Also CONTACT's §0 says "STATUS delta: none" (METHOD-CX); mentioning it in the campaign-state bullet is orchestrator discretion and the wording is accurate (vanishing exponent, fixed rate missing). The closing sentence "The largest advances concern weak arithmetic…" is an unlabelled Assessment.

Assembly-side remark (not a master issue): CONTACT §0 `Review:` still says "A–E accepted through R5"; Theorem F and the final pin are covered by `REVIEW_CONTACT.md` R6, so the WAVES "coverage per report" pointer is right.

## 4. Limits

* No proof was re-derived; "Match" means the master sentence agrees with the note's statement, label and scope, and a report covers that section at the final pin.
* The two new OPERATIONS user-policy bullets (model preference; retry rule) are attributed to the user; I cannot verify them from the repository.
* I am from the same lab as the authors of RISE and NOVA; the master text for those two was drafted by the other lab, and their proof reviews are Astra's.
* Time-boxed (about 8 minutes of reading). Sections of FRONTIER outside the changed hunks were not reread.

## 5. Addendum — revised digest (23:12–23:14 UTC)

* Revised master diff: `export.diff`, **SHA256 `f58113690150942f7f27cb027790baff702d028ac9f660f8795615ff817c644d`**, recomputed identically from the
  `es-z110-masters` working tree against `8167c131b` (same four files, `git diff --check` clean). The first digest `94ce10a0…5e548` is preserved as `export1.diff` (hash rechecked).
* Math assembly unchanged: `0454be3051423a8dc30c3a22ed48b39bfd2a6587`, clean tree. §1's note/report checks therefore stand.

**Verdict at the revised digest: ACCEPT for export. No MUST-fix, no SHOULD-fix open.**

Coverage: line-level comparison of every added/removed line of `export1.diff` against `export.diff`. Exactly seven places differ, all intended:

| item | change found | status |
|---|---|---|
| S1 | FRONTIER §3 all-squares entry: "In that group" → "In the pro-2 fundamental group off 2P" | fixed |
| S2 | STATUS §1D heading: "(PROVED rel. inputs below, z78–79, z110)" | fixed |
| S3 | the three-line U-tools paragraph is removed from STATUS §1E and reappears verbatim in §2 item 4, retitled "Tests any `U`-model must pass (z110, PROVED rel. inputs in the cited notes; priority unchecked)"; OPERATIONS Owed adds "No literature priority check of the results relating to Smith’s 1993 Q5.3–5.6; no external priority claim." | fixed; the §1 gate question no longer arises (item 4 already carries PROVED z84/z109 paragraphs, so the placement has precedent) |
| S4 | STATUS §2 item 4 countermodel-target sentence: "no priority claim, precedents in MODEL §0" restored | fixed |
| S5 | WAVES RISE line: "PROVED rel. §0 inputs incl. BRAUER" | fixed |
| S6 | STATUS §0: "at each prime `p≥5`"; cross-reference "(§1E, §2 item 4)" → "(§2 item 4)", consistent with the move | fixed (the closing Assessment sentence is still unlabelled; cosmetic, not required) |

No collateral change: all other added and removed lines are byte-identical between the two diffs; the three moved lines differ only in indentation and the new title.
STATUS is still 242 lines, §2 still has 6 items, the WAVES z110 entry is still 11 lines, the 16-report count is unchanged, and no remaining pointer sends the z110 tools to §1E.
ES and IE₁ provability are still stated open in all three masters. Limits as in §4.
