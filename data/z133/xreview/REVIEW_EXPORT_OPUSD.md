# REVIEW_EXPORT_OPUSD — independent hostile Opus audit of the z133 master export

Reviewer: Claude Opus (cross-lab relative to the Astra author/director export). Pin audited: `8ee2b4c5e`
(diff `64dabdfcc..8ee2b4c5e` -- STATUS.md WAVES.md FRONTIER.md OPERATIONS.md), checked against the source notes' §0 blocks
and the cited sections at that pin. Method: `git show` and reading only; no computation, no re-proof of inputs, no
web or literature access.

## Verdict: ACCEPT-WITH-MINOR-FIXES

No serious problem. No changed claim says or suggests "ES proved". GLN is never adopted: the only GLN-dependent items are
(SEL_m) (`SEL.md`) and the one-place section criterion (`TRANSFER.md` §9), both labelled CONDITIONAL on pinned clauses,
with "no local Lean replay/adoption". The new §1A RECORD is explicitly independent of GLN and rests on the internal,
unrefereed HN (EFF)/(B1)–(B5)/TTL3 chain. That chain is the same input as the existing STATUS row
`Σ f_I(p) ≪ N log²N` (and its "expert scrutiny" caveat). Labels, scopes and credits match the source §0s in every
checked item. Calibration (8/131, 8/241, false numerator-eight controls in LIFT/TWODIC/THAW) is reported only as
negative METHOD-CX/BARRIER evidence, kept apart from the actual approach (TRANSFER §9 coherent existence; FRONTIER §7
joins). Caps hold: STATUS has 250 lines (at the cap), the new §1 items have ≤6 lines, and the WAVES z133 entry has 9
lines. The counts in the WAVES R line (59 notes, 219 reports) match the tree.

## Checked and supported (spot-level, per source §0)
* **STATUS §1A / FRONTIER §5 m/p sharp order**: matches `UNIFORM.md` §§0,2,5. The direction is right (`ρ` = represented
  fraction; the upper bound `L³/m` is the low-representation side). The Thm U inputs and ineffectivity are as in §5, and
  "no threshold constant or profile" holds. There are four Opus reviews (gate met; not a published record). The Akaka
  remark (FRONTIER §1: implies only the high side) is correct by division by the prime population.
* **SEL/GLN**: SEL §0/§1 (Sutherland snapshot 15:40 UTC: 6 pass, 2 no verdict). This matches OPERATIONS and
  `paper/README.md`. The SEL note itself records that the all-level clause would give Selberg's conjecture, so the
  CONDITIONAL label is proportionate.
* **TRANSFER/finite depth (FRONTIER §6 new line, §7 last bullet)**: §§8,10–11 are PROVED rel. classical inputs (§8.1 rel.
  TWODIC §§6–9, themselves PROVED), "no GLN" is correct, and the scope "single edge, no uniformity in Q,N" is preserved.
  §9 is CONDITIONAL and its converse PROVED; this is stated correctly.
* **Waldspurger (SIGNATURE §2)**: the FRONTIER W1′/W3/W4 rewrite is restricted to the class of 1 (more conservative than
  the note's "any squarefree unit class"). It uses the modulus only (`|B|²=|L|`) and keeps "no sign/non-cancellation;
  validity needed".
* **Harmonic/automorphic (SIGNATURE §§5–7)**: Eisenstein-vector negativity on common positive-density primes, the cusp
  residue with even-order central zeros, and the coset scope "only when realized on that group, not (SWc)" all match.
  The sign-gap fix (E) is recorded in the note.
* **§7 descent/bank/inverse claims**: STABLE (Θ(log w), `>exp(L^.93)`, only launch minimal), HOP §7 (partial,
  `y^.525`), BACKBANK §§14–17, RESTART, CUSP §8, BEND (Hughes adaptations named), ONETAG (pairs, not distinct c), PINCH
  (115/43, sparse union, λ range), SEED, TENSOR/DIRECT (multiplicity ≤`n^(1−δ)`, banks outcome not asserted), COLLISION,
  REFRESH, FALL/DASH (`ℓ^{5}`, `ℓ^{13/4}` adaptive g), FREESLOT/RELABEL, COST (CM-conditional, no GLN upgrade): labels
  and scopes are consistent with the notes.
* **STATUS §1D joint record (BYPASS §§6–8)**: PROVED without (G) for the existence statement, with (G)/Page–Landau
  for prescribed endpoints, and "neither exponent improved" holds. The five Opus reviews (B–D on §§6–8) are recorded
  in the note.

## Required minor fixes (by location)
1. **STATUS §1A, line 63**: it cites `UNIFORM.md` "§§0–5", while FRONTIER §5 cites "§§1–6, PROVED rel. §0", and §6 is an
   Assessment. Use §§1–5 in both. Add the qualifiers from the note's own §0 and §6: "post-review fixes not separately
   re-audited" and "priority: selected comparisons only (UNIFORM §6)". AGENTS §3 asks for priority to be checked, and
   only a non-exhaustive comparison exists.
2. **FRONTIER §7, "Coding and reuse" (GRAFT)**: the long chain also needs `I_b≤K` (GRAFT §0: "if `I_b≤K` also"). As
   written ("multiplicity ≥`w^100`") it drops the upper bound. Add it.
3. **FRONTIER §6, z59 Waldspurger line (≈1492)**: "exclude small-multiplicity one-sided charges on **all** its
   squarefree inputs …, not just on primes" can be read as excluding prime-only decoders too. Per SIGNATURE §0
   ("on squarefree inputs …, not on primes alone"), rephrase: "exclude charges required on all squarefree
   `n≡1 mod M`; prime-only decoders are not excluded."
4. **FRONTIER §3, signed-T1 mixed-ψ paragraph**: "`8·840·N|M`" vs SIGNATURE §5 "any fixed multiple of `840N`". Align
   (the export is stricter, so not an overclaim). "each of one weight `h+1/2`" should read "weight `h+1/2` per member
   (h may vary)".
5. **STATUS §1D, joint record**: "PROVED rel. multiscale minorant" reads like an external hypothesis. Write "rel. BYPASS
   §6's multiscale minorant (POINTWISE_OMEGA10–11, H4_NOT_POLYLOG, OMEGA13 inputs)".
6. **FRONTIER §7, "Independent one-place test"**: TRANSFER §9 needs geometric conjugacy at 2 to the section of **a point**
   `t∈Y(ℚ₂)`. Write "geometric at a ℚ₂-point at 2".
7. *(Optional)* WAVES z133: LEASTDEBT, NONLOCAL and RESONANCE (all NULL) are cited in no master file. This is acceptable
   under AGENTS §3, but a two-word mention in the "Other" bullet would keep the 59-note count traceable.

## Scope and nonchecks
* I checked only the changed master passages, plus spot checks of the neighbouring STATUS rows (Σf_I, the 3/4 row and
  the campaign line). There was no line-by-line audit of the remaining FRONTIER §6 merges (CONTRARY, SKEW, CRUX/LOOP,
  LEVEL, RELEASE…STAIR) beyond their labels.
* I did not re-derive any source proof (UNIFORM, SEL, TRANSFER, SIGNATURE, BYPASS or the §7 descent notes), did not
  audit the reviews' own coverage claims, and did not verify the GLN repository, Sutherland's page, the HN (EFF)
  appendix, the Hughes adaptations or any external priority.
* paper/README.md and the TeX revisions were read only to check that the master files are consistent with them.
* I made no edits to the master files. The placeholder "Export review pending" was ignored as instructed.
