# z102 export consistency audit (Claude Opus)

Assigned: `.pi/side-agents/campaign-z86/z102-export.diff` (main checkout, uncommitted export, 79 lines; touches FRONTIER
header + two §6 lines, OPERATIONS "Owed" line, STATUS header + campaign-state pointer, new WAVES z102 entry) against base
`0133c687873bbd7bf3c2e0cc0130546b7bb38bd5`. Sources: `notes/z102/RECORD.md` (all §§0–21), `notes/z102/ROTATE.md`
(§§0–13, which is the whole file at base) and the 10 reports in `data/z102/xreview/`. Scope: consistency of the
exported claims with the notes and reports only. **No mathematical re-review.**

**Verdict: CONSISTENT. Promote as exported. No required fixes.** Three optional wording fixes are listed in §4.

## 1. Provenance checks
* **ROTATE is only the R1c text.** At base the file ends at §13. Its §0 says "This note ends at the reviewed R1c
  checkpoint". `git diff bd0d1cd19 0133c6878 -- notes/z102/ROTATE.md` changes only §0 (Result, Review, Triage). The body
  is byte-identical to the commit that `REVIEW_ROTATE_R1C_OPUS.md` reviewed. No held or interrupted draft is in the tree
  or cited by the export. ✓
* **RECORD after review.** The only post-review commit is 0133c6878. It changes §0 Review and makes three clarifying
  edits in §§18, 20, 21: a `STATUS.md §1A` pointer, "apply the §18 bridge with UL in place of L" (optional fix 2 of
  QUANTILE_OPUS2 and a remark in R2C), and a sentence saying the prime-cost comparison is for intervals like `[N,2N]`.
  None of them changes a claim. The same commit's change to `REVIEW_RECORD_QUANTILE_OPUS2.md` only removes trailing
  whitespace in a code listing. ✓
* **The ten reports.** There are 7 for RECORD (`_OPUS`, R1B, R1C, R2, R2B, R2C, QUANTILE_OPUS2) and 3 for ROTATE
  (`_OPUS`, R1B, R1C). All verdicts are accept: ROTATE_OPUS had one required fix (R1, an intermediate M-count display),
  which ROTATE_R1B verified; ROTATE_R1B had W1, which ROTATE_R1C verified. Each note's §0 Review hashes match `git log`.
  The one exception is R1B, cited at `6a75e7d89`; a later reviewer-side clarification `43064b710` exists. This is
  harmless. The two quantile audits (R2C at `16b9675a6`, QUANTILE_OPUS2 at `e8a6dba30`) both reviewed `5b5fd874a`. Each
  states that it is independent. ✓ This matches WAVES `R`: "Ten Opus hostile reports … incl. two independent quantile
  audits; ROTATE only through R1c, interrupted draft excluded". The author lane is GPT/Astra, as the reports state, so
  the reviews are cross-lab. ✓

## 2. WAVES z102 lines vs source
| line | source | check |
|---|---|---|
| `+` charge ≤3 pays; lift-one min-determinant rows are strict records; unique terminal record; any finite paid/unpaid word consecutive on one nonminimal shell, q=73, rel. z99 sterile point, Linnik, fixed-AP PNT | RECORD §1 (b≤3), §2 Consequence, §7 Terminal theorem, §8 Theorem (block on `T=2q`, while `T=q` attained) with §3 inputs | ✓ |
| `+` fresh maxima: `≫log p/log log p` unpaid then paid, meeting at first payment; +Weil and linear sieve | §11 Theorem, §12 (elementary fallback noted there) | ✓ |
| EVIDENCE: a fresh payment at all 506923 hard primes through 300M | §10 panel (author + Opus independent predecessor engine over the full range) | ✓ label EVIDENCE matches §0 |
| `+` quantile: fixed `0<α<1/2`, uniform hard p in `[N,2N]`, `R log N` tight and bounded away from 0 in probability; rel. BV, Mertens, BT, fixed-AP PNT | §21 Quantile theorem (rel. §§18–20, which use BV) | ✓ "no pointwise / no exceptional-set improvement" matches §18 and §20. LLL is used only in the §20 non-pointwise comparison, so omitting it from the inputs is correct |
| `−` CERTIFIED 42401209 (first two shells) and 29761 (trigger band + Type II fallback) | §5, §17; §0 CERTIFIED labels | ✓ |
| `+` ℓ pays at `v=1` except `O_δ(X/log^{3/2−δ}X)` hard primes in `[X,2X]`, `0<δ<1/2` | ROTATE §13 "The first value itself" (`D={1}`, `b=1`, `1+b/2−δ`) | ✓ exponent and δ range. The inputs list is over-inclusive (GEOM_LATTICE is needed only for the other two rows), which is harmless |
| `−` square-class lifts miss on density one; CONDITIONAL (H, Dirichlet, QR) §§8–10 bounded pooling fails on specified trials, quantifier order K,n,J,slots then ℓ | ROTATE §3 (`X^{17/20+ε}`), §4 (`X^{215/216}`), §8 Theorem and §10.1 | ✓ quantifiers match the §0 Scope and the R1c-verified W1 |
| `→` no proof or refutation of either z99 test; ES open | RECORD §§17, 21 decisions; ROTATE §0 Scope | ✓ |

The entry is 8 lines, within the cap of 12.

## 3. FRONTIER, STATUS and OPERATIONS
* **FRONTIER §6, z99 line extension (RECORD §§10–13).** Fresh maxima are strict increases of `x/n` and form a subsequence
  of records (§10). The run of `≫log p/log log p` unpaid `n=4` rows comes immediately before the first payment, with
  q=73 (§11). In the §13 variant, Type II has no reduced pair with both endpoints `≤c_ε F^{2−ε}`, where F is the first
  payment budget. ✓ The cited inputs (z99 inputs plus Weil and the upper linear sieve) fit §11. §13 needs only the §3
  inputs, so the combined attribution is over-inclusive but not wrong.
* **FRONTIER §6, new ROTATE line.** The gcd bound `≪ℓ^{1/2}p^{7/8}` is §2 (4). "Whole signed-coordinate square
  classes … small positive-character twists as in §4 … density one" matches §§3–4: `d≤X^{1/216}`, `χ(d)=+1`, both
  roots, exceptional sets `o(X/log X)`. The CONDITIONAL clause and "not a barrier to payments using individual factors or
  other trials" match §8 ("specified trials, not every possible trial") and §4. ✓ The triage BARRIER-SCOPED/METHOD-CX
  matches a §6 placement.
* **STATUS.** Only the header (z102) and the pointer "z86–102" change. Both notes have `STATUS delta: none`, which
  RECORD_R1C, R2C, QUANTILE_OPUS2 and ROTATE_R1C endorse. ✓
* **OPERATIONS.** The "Owed (z102): none owed for promoted math" line is consistent with §1 above. ✓ Leaving "Export
  consistency pending" for the director to update is as instructed.

## 4. Optional fixes (wording only)
1. FRONTIER z99 line: "…before the first payment, **at least nonresidue 73**" reads as a typo. Replace it with "with least
   nonresidue 73".
2. The FRONTIER ROTATE line cites `§§1–4,8–11`, but nothing from §11 is stated there. Either drop §11 or add "(true
   minimum trials can fail at 4, §11, EVIDENCE)".
3. The scoped positives (RECORD §18 progression theorem and §21 quantile; ROTATE §13 `v=1` almost-all) appear only in
   WAVES. That is defensible: they are almost-all statements for one mechanism, and STATUS delta is none. The director
   may still want a one-clause pointer in the FRONTIER §6 lines so readers of FRONTIER alone see that the methods have
   almost-all supply.

## 5. Not checked
* The mathematics of any section, beyond reading the statements against the reports.
* Any replay of scripts or certificates.
* FRONTIER/STATUS passages outside the diff hunks.
* README.md and paper/README.md, which the diff does not touch and whose z102 status is not required.
