# REVIEW_EXPORT_OPUS — hostile audit of the z136 master export

Reviewer: Claude Opus 5.5 (cross-lab; export author Astra). Pin audited: `git diff 42766c8a3..0c5751906 -- STATUS.md WAVES.md FRONTIER.md OPERATIONS.md`, notes at `0c5751906`.
Method: changed text compared with the §0 blocks (Result/Label/Scope/Triage) of the cited `notes/z136/*.md` notes, with targeted source greps. Reading only. I did not run computations, browse the web or re-prove anything.

## Verdict: ACCEPT-WITH-FIXES

No serious problem. Nothing claims ES, an ES lower bound or an exceptional-set gain, and "ES open" appears throughout.

**THROAT/SHELTER gate: passes.** The RECORD gate is met: THROAT §§6–8 has three cross-lab Opus reviews (D/E/F) and SHELTER has A–E. The label in STATUS §1B, FRONTIER §B2 and WAVES matches THROAT's Theorem B label: CONDITIONAL on BP Cor. 1.4 plus empty-boundary rational Vojta, unrefereed deduction. The changed text also matches THROAT's scope:
- `4|m`;
- `R/Z>0` is equivalent to `mX>p`;
- `B(w)≤H`, `rad B(w)|Z`, no valuation cap;
- upper bound only.

The SHELTER extension matches its scope (odd n with all prime factors ≡1 mod 4, (S) `≪Y H^ε`). The FRONTIER §5 label-average statement (`T^{1+o(1)}` outside `o(T)` labels, "if finite", and the clause that the label average cannot exclude rare unit splits) follows from SHELTER §5 for fixed η. It is labelled correctly under the BP parenthetical. WAVES calls the sharpness "on selected primes", which is conservative: SHELTER §4 gives every large p≡1 (8) relative to Dirichlet GRH.

Also checked against §0 or source lines, and consistent:
- LENS, PORCH (`p³/B(M)`, `p^{17/6}`), CONE, BILATERAL, CUBE, JUNCTION;
- TWINE (the `3v+2` repeat is attained, §0 and line 60);
- LOOSEN, CLIMB, WEAVE (prime-R rational version, §5.1), COBRA (six-slot example);
- INTERLOCK, FRAME (all eight labels miss, §5), GAUGE, UNBIND, CENTER, HOLLOW A–D, NECK, TURNSTILE, WRAP, LATTICE, LAND, FOLD;
- Yan `10²¹` (PRIORITY §4, external EVIDENCE).

Lane count: 36 + 2 = 38 notes. There are 90 xreview files at the pin, so "90 reports" matches. The WAVES entry is 9 lines and STATUS is 250 lines, within the caps. OPERATIONS: `42766c8a3` is contained in origin/main (local ref only).

## Required fixes
1. **FRONTIER §6 "Overlap", LIFT.** "such overlap at X with p is essential on the specified two labels" overstates the note. LIFT §0 and line 97 say there is no disjoint pair *except two units* (and no ALLOY nonunit dependence). Replace with: "no disjoint pair except two units (no nonunit ALLOY dependence) works on either label".
2. **FRONTIER §6 "Negative continued fractions", SPRING.** The text omits the note's own counterweight: one sign-preserving rescaling by an actual divisor exits on the same primes (§5). It also omits the fact that the dictionary has no negative short exit. Adopt SPRING's proposed line: "…stay in a fixed finite set with no negative short exit, yet one actual divisor rescaling exits; §6 … CONDITIONAL on affine Dickson".
3. **STATUS §1B "Supported words".** Add "ineffective; no priority claim (`notes/z136/PRIORITY.md`)", as THROAT §0 states. Optionally name the reviews (THROAT D–F, SHELTER A–E). The sub-item sits under a header that is conditional on Hu, but it carries its own label (BP), so a separate clause is acceptable.

## Minor (recommended)
- FRONTIER §6, ODD: "one distinguished solution gives no disjoint pair" reverses the direction. Write "one distinguished solution T is not the output of any disjoint pair (root 1 excluded)".
- FRONTIER §6, PINION: add the restriction that the other triples have all reduced denominators `≤p^δ`.
- FRONTIER §6, AGGREGATE §2 and ISOLATE: add "at selected/constructed (soluble) primes", as in their §0.
- WAVES, CARRY and SQUARE §§5–6: write "Dirichlet GRH" rather than bare "GRH".
- STATUS header line: optionally also mention the §1B conditional supported-word count.

## Not checked
- The proofs themselves, inherited inputs, BP/Vojta, and Lean matches.
- Note bodies beyond §0, except the targeted lines cited above.
- LENS's `exp(−L^β)` exponent range, SQUARE "almost all primes" versus "most inputs", and DIAGONAL's HJ-minimum phrasing: §0 is not decisive on these, and I did not trace them.
- CARRY's "unique minima" wording.
- Push state on the remote (local ref only).
- The "Export review pending" line, ignored as instructed.
