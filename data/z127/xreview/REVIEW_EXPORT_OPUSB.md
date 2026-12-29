# REVIEW_EXPORT_OPUSB — hostile Claude Opus 5.5 audit of the z127 master export

Pin: `178cf178c` (diff `446540a69..178cf178c` on `STATUS.md WAVES.md FRONTIER.md OPERATIONS.md`), source notes `notes/z127/*.md` at that pin.
Reviewer: Claude Opus 5.5 (other lab than the Astra author/director). Placeholder "Export review pending" in the WAVES `R` line ignored as instructed.

## Verdict

**ACCEPT-WITH-MINOR-FIXES.** No serious problem. Nothing claims ES and no row is upgraded beyond its source note. Both RECORD items match their notes in statement, label and scope:
* the effective `K_gen ≤ K_sub ≪_ε p^{1/(4√e)+ε}` with an odd-index subgroup (LEAST §§1–3);
* the simultaneous shift and log-cap result (LEAST §§5–8).

Each has cross-lab Opus review (LEAST A/B for §§1–3, C/D/E for §§5–8), as the AGENTS §3 gate requires for a repository record. No published record is involved. Placing BANK §§1–6 inside the K row follows BANK's own triage and STATUS delta ("qualifier only, no STATUS row"). STATUS is at 250 lines, within its cap, and the WAVES entry has 8 lines. Lane and report counts agree across WAVES, OPERATIONS and the repository: 12 lanes plus director BANK make 13 notes, and there are 42 files in `data/z127/xreview/`. The pause state and quota wording in OPERATIONS are consistent with z126.

## Required fixes (minor)

1. **WAVES z127, 5th `+` line (FRESH).** "(count for p≡1 (8) CONDITIONAL on Dedekind ERH)" suggests that the "almost always" alignment is unconditional. In fact both FRESH §2 and §6 are CONDITIONAL on Dedekind ERH; only §§1–1.1 are PROVED. Write e.g. "almost always (§§2, 6 CONDITIONAL on Dedekind ERH)".
2. **FRONTIER §7, location of the wave's main open question.** The BANK §8 Assessment ("force u | x/G … 4Gu²≡−p mod k") was appended to the dated "z81 update" `g(p)` bullet (~line 2832). This is the WAVES `→` first question and the "remaining divisor test" of the wave title. Move it into the live §7 list, near the top items, and leave only the supersession pointer in the z81 bullet (AGENTS §4: edit live text in place, don't append to historical blocks).
3. **FRONTIER §5, additive-windows paragraph (~line 1159).** The sentence "For sufficiently large p≡1 (8) a possibly different such k supports ≥exp(c_ε log p/log log p) squarefree G … (PROVED, BANK §8 …)" promotes a result that BANK §0 triages "§8 NULL for promotion". Either drop it from §5, since it is restated as context of the §7 Assessment (fix 2), or record a re-triage in BANK §0. The math statement itself matches BANK §8.
4. **Record wording parity, STATUS §1B z120 row and FRONTIER §5 cap paragraph, "(z127 RECORD)" cap sentence.** Unlike the K row, it carries no review or priority marker. Add "Opus-reviewed (LEAST C–E); repository comparison, priority unchecked". Add fixed-AP PNT to the inputs, as in the LEAST §§5–8 label. Optionally say "(G)/exceptional-zero inputs, ineffective" instead of only "no effective onset".
5. **STATUS §0 Campaign state, last sentence of the cap clause.** "Without that support constraint one can attain the p-scale log-cap with shift ≤p^{1/(4√e)+ε}" should say "at sufficiently large p≡1 (8)" and "`(log log p)^C` log-cap" explicitly, so that the sentence stands alone. Optional.

Optional:
* The WILD `+` line could note that the `H≤4` payments are DEDEKIND_ES Cor. 4.6/Thm 4.5 applications (WILD Credit), so that "below five pays" is not read as a new family.
* The FRONTIER title line still says "through z117". This is pre-existing and not changed by this export.

## What was checked

* Every changed hunk in all four master files, compared with the §0 Result, Label, Scope, Triage and STATUS delta of all 13 z127 notes. For LEAST, BANK, MIDDLE and SIGNED I also read the cited sections.
* **WAVES, all 8 lines.**
  * LEAST, BANK: scope, labels, ineffective/effective split; the BANK `2(log p)^100` alphabet is §1's `[Y,2Y]`, `Y=L^100`.
  * ORDER, CONTACT, MIDDLE, WRAP: statements match §0. The WRAP "R≥5" strict drop matches its Scope.
  * TWO, LIFT: match their §0.
  * WILD: "six hard classes" = the six Mordell classes in its Scope.
  * FRESH: see fix 1.
  * CHORD: the CERTIFIED label matches; the `q^{3/4}` bound holds for q≥4200, otherwise `q−2`. The note supports "O(q^{3/4})".
  * PARABOLA and SIGNED: match their §0.
  * The `→` questions are Assessments and properly labelled.
* **FRONTIER §6.** The z127 sentences appended to the z120, z123 and z121 dead-end lines (PARABOLA, CHORD, SIGNED) are each one scoped sentence with labels. The K line in §6 is relabelled correctly, and "Neither is a bound for g" is kept.
* **FRONTIER §7.** The MIDDLE addition to "Choose an asymmetric exit" matches MIDDLE §§3–5 and its Gap, and is labelled Assessment.
* **Spot checks** (small, exact, <1 s):
  * `36·257604601+1 = 95959·96643 = 9273765637`; both factors are ≡7 mod 12.
  * At 2521, k=11, x=633=3·211: `211⁵≡−1 mod 11`, so 211 is a primitive root. The residues of the divisors of px are `{1,2,3,4,6}`, disjoint from their negatives. FRONTIER §6 and WAVES report this correctly.
  * By hand: the sign bookkeeping of LEAST §3 in both branches, the odd-index implication and `K_gen ≤ K_sub` (H′=⟨H,4⟩, 4∈G²).
* **Process.**
  * Cross-lab direction is correct: the author is Astra and all 42 reports are Opus.
  * The superseded z116 p-powers were removed from STATUS and FRONTIER. The z116 ℓ-form bounds and the GRH `log²p` clause are retained, as LEAST's STATUS delta asks.
  * No change in STATUS §2 targets is warranted by the notes.

## Not checked

* No reproof of LEAST §2 (Burgess/smooth-number mass) beyond reading it, LEAST §§5–8, BANK §§2–6 and §8, or any geometric note (ORDER, CONTACT, MIDDLE, TWO, LIFT, WRAP, PARABOLA) beyond §0 and the cited sections.
* No replay of lane scripts or specialist reviews, and no audit of upstream inputs (z85 Lemma S, z120 P, FREEFORM, z126 WILD).
* No check of the Opus strategy screen, which is kept in local `.pi/` records.
* No priority or literature search, no web, no agents.
* Unchanged master sections were spot-read only.
