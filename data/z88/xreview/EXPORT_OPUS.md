# z88 export consistency review (Claude Opus, cross-lab, scoped)

**Assigned:** `.pi/side-agents/campaign-z86/z88-export.diff`, sha256 `cc3a72e0666e4ee06d502596c1b555b53fc58b7e7182ebe10ec0bc1558f4e252` (verified). It proposes edits to FRONTIER, OPERATIONS, STATUS and WAVES on top of `834f2954b`.
**Base check:** all four `index` pre-image hashes equal the blobs at `834f2954b`. `git apply -p0` applies cleanly in a scratch copy, and the post-image hashes match the diff (`25e72af97, d5e7ee5c5, 9a228a988, 63c54387f`). The diff has no `a/ b/` prefixes, so it needs `-p0`. I applied nothing in this worktree. The FRONTIER edits are pure additions apart from the header (word-diff). STATUS will be 235 lines (cap 250). The WAVES entry is 7 lines (cap 12).
**Compared against:** `notes/z88/OVERLAP.md` and `notes/z88/EXTRACT.md` at `834f2954b`; the CARRY erratum `ddd9d348d`; WILD §8 (`notes/z86/WILD.md` l.283–286); and all 10 prior reviewer reports in `data/z88/xreview/`. I read the verdict tables and required items of all 10, and read OVERLAP R3 and EXTRACT R3 in full.

## Verdict

**ACCEPT the export with wording fixes.** I found no overclaim of ES, no stale label and no master-file quote of a superseded z88 claim. Every claim in the diff is supported by the cited note section. Before the ff-only merge, one item must change (E1). Items E2–E5 are recommended.

## 1. Exact `p|k` correction (OVERLAP §12, R3-1)

* **Correction text correct.**
  * Integrality of `upX'/(kt)` and `upX'/L` forces `p∤k ⇒ kL|gJ`.
  * When `p|k`, the condition becomes `(k/p)L|gJ`. Here `p∤uC` because `uC≡L (mod p)`, and hence `p∤X'`.
  * Independent replay of the example: `p=193, B=7, L=10, u=1, d=5, b=3, V=29`, with companion `g=1, d'=29, J=50, v=145`. This gives `k=193`, `C=5607`, and `kt+L=uC` ✓. `kL∤gJ` (`gJ mod kL=50`) ✓. `4/193=1/1450+1/50+1/27985` is exact, and it is Type I (`193|27985`) ✓.
* **Nothing else needed changing.**
  * (13) itself automatically has `p∤k`. If `p|k` and `kL|gJ`, then `p|X'`, hence `p|C`, which contradicts `p∤C`. So the §0 scope "(13) only", the iff (14), §13 and the §14 "Type II divisor problem" all stand unchanged. This agrees with R3 §2.
* **Masters consistent.**
  * The FRONTIER addition says "Not a criterion for all exits (p-divisible charge exception in §12)".
  * The WAVES `−` line says "other exits, including the p-divisible charge branch identified in review, are not excluded".
  * No master quotes the withdrawn "exact when k>0" sentence, either before or after the export.
* **(14) list replayed.** I recomputed the §14 instance: `H=47679215`, `e=18226`, `C=15661148551`, with the triple `X', upX'/(kt), upX'/L` integral and exact. The complete `H≡−1 (4uL)` list of `N=pu+L` is `{1729175, 47679215, 1074414158633375}` ✓.

## 2. CARRY F1 erratum (`ddd9d348d`, OVERLAP §3 "F1 caution")

* **Counterexample replayed.** `p=83²`, `x=42²`, `k=4x−p=167`. Here `166=2·83` divides px, `1+166≡0 (mod 167)`, and `(166/167)=(83/167)=−1` ✓.
* **Restricted statement checked.** If p is kept whole, all of `d, pd` (`d|x`) have Jacobi symbol `+1 mod 167` and have no opposites (numerical check; it also follows by hand from `k≡−1 (mod 8)` and reciprocity).
* **Second F1 sentence still valid.** CARRY's second F1 sentence (`D|X² ⇒ (D/a)=+1`) uses p only as a whole. The proof is reciprocity at each `ℓ|X`, where `ℓ∤p` since `(D,a)=1`, plus `a≡7 (8)` when `2|D`. It remains valid at squares, so the erratum correctly leaves it alone. R1 had not checked this sentence; I checked it by hand.
* **Masters.** No master quotes CARRY F1 or §7. FRONTIER and WAVES z86 cite CARRY only for §§1–3 and §§2–3. So AGENTS §2 "Errors" needs no other master edit. The WAVES z88 `→` line records the correction with the right pointer.
* **Optional.** The `→` line could say "(erratum in `notes/z86/CARRY.md` §7)" so a reader finds the actual note text.

## 3. Line-by-line check of the masters

**WAVES z88**
* `+1`
  * §§1–3 PROVED with the inputs in OVERLAP §0 ✓.
  * "threshold 11 instead of 16": consistent with WILD §8, which records 0/156898 at `(80,16)`. The z86 WAVES line stays true, so no erratum is needed. I verified the row `n=52734·52750`, `u,v=3300,211p`, `l=326489` by exact fractions ✓.
  * The "full pools fail" claim is at `(w,L)=(10,6)` and matches §3.
* `+2`
  * The rank ≤4 claim for "11 or 13 negative" matches §9, which covers the six hard classes ✓.
  * The §10 chain claim and its label (Burgess, PNT, Mertens, BG Thm 8) match §0 after R2b ✓.
* `+3`
  * The EXTRACT §4 recovery, the §6 conservation test and the §10 α-range and Θ(H) statement match the note ✓.
  * Minor: "1/(4√e)" collides with the note's variable e; the note writes `exp(1)` (E5).
  * The label lists only the §§9–10 inputs; two squares and Dirichlet (§§2–4) are omitted. This is acceptable, because the sentence-level attachment is to the §10 claim.
* `+4`
  * Matches EXTRACT §§11–15 and R2b/R3. Independently replayed: the 314329 exit triple `(606206,90286,666918440209)`, plus 19609 and 1299601, all exact ✓.
* `−`
  * I replayed §5 independently: `p,w,t,J,K` are all prime, `p≡169 (840)`, q=89 is the least nonresidue, the start row is valid, and the joint escape `(731,431)` is integral ✓.
  * The PROVED §§12–13 clause is scoped correctly.
* `→`
  * Accurate.
* `R`
  * "Ten Opus cross-lab reports, five per lane" is accurate: 10 files, 5 + 5.

**FRONTIER §6**
* Appended to the z85/z86 CARRY line: the OVERLAP §5 trap. This is accurate and CERTIFIED as stated, but see E3.
* Appended to the WILD line: see E1, E2, E4.
* Header updated to "through z88" ✓.

**STATUS**
* "Waves z87–88 changed no headline result or open target" ✓. Both notes give `STATUS delta: none` and NULL/METHOD-CX/BARRIER-SCOPED triage. No §1 or §4 change is owed, because no master previously quoted any z88 claim.

**OPERATIONS**
* "Owed (z88): none owed for promoted math" ✓.

**References**
* All cited files exist: 10 review reports, `notes/z86/{CARRY,WILD}.md`, and the OVERLAP/EXTRACT section numbers.
* EXTRACT §0 hashes (`f7999a0af, d2352dd90, aaad83ff1, c1cbb963c, a08681078`) exist.
* OVERLAP §0 now cites R3.
* FRONTIER §2.1 contains the López b=1 line that OVERLAP §14 invokes.

## 4. Required and recommended changes

* **E1 (required, quantifier/scope wording; FRONTIER WILD-line addition).** The current text reads "Every central label in §2's balanced box occurs at sufficiently large hard primes, not every pair."
  * The "at sufficiently large hard primes" quantifier is ambiguous. The note fixes p first and then proves the claim for every label in that p's box.
  * "not every pair" misstates the note. §2 proves that *any* specified pair X,Y is supplied, but in **two different** words; it does not supply them jointly in one word.
  * Suggested text: "At every sufficiently large hard p, every central label of OVERLAP §2's balanced box occurs in a signed matching word (any two labels in two separate words), not jointly in one word."
  * This also fixes the bare "§2", which a FRONTIER reader would take as FRONTIER §2.
* **E2 (recommended; FRONTIER WILD-line addition).**
  * Label split: §12's criterion is elementary. The listed Burgess/PNT/Mertens/Weil–Estermann inputs belong to §§1–3, while §13 also uses the §10 chain (Bourgain–Garaev). Suggest "(§§1–3 PROVED rel. …; §12 elementary)".
  * Content: add the López reduction that R3 identified as the key output: "at L=1 this is the López b=1 line (§2.1), which fails at 193, 2521, 66529".
  * Pointers: write "OVERLAP (13)" and "OVERLAP §12" rather than the bare "(13)" and "§12".
* **E3 (recommended, root-cause merge).** The OVERLAP §5 local rank trap shares its root cause with the z84–z87 descent/ranked-search trap line (`EGYPT_DESCENT`/`DESCENT`/`ESCAPE`/`SIBLINGS`). It has a weaker link to the CARRY slope-height line, which quotes CARRY §§1–3, not the §5 rank framework. Per AGENTS §3, merge it into the descent line.
* **E4 (recommended).** OVERLAP's triage lists §13 as BARRIER-SCOPED, but the FRONTIER line states only §12's iff. A short clause would carry the actual §13 barrier: "on §10 chains every such H must split V into two factors > p^.0009 (§13)".
* **E5 (optional).**
  * WAVES `+3`: write `1/(4√exp(1))`.
  * Update the WAVES `R` line "Export consistency check pending" to cite this report (`data/z88/xreview/EXPORT_OPUS.md`) once the fixes are in.
* **Process note (optional).** `834f2954b` changes the text of an Opus report (`REVIEW_EXTRACT_R2_OPUS.md`, the context-attribution sentence) without a marker. The change looks like a factual provenance correction, but an edit to a signed review should be marked, e.g. `[attribution corrected by director, 834f2954b]`. I cannot verify which provenance ("user, abstracts" vs "main GPT assistant, landing pages") is true. The PROGRESS file still says "abstracts per user".
* **Coverage nit (optional).** EXTRACT §15 says "R3 review §2 covers the final examples with an independent engine". R3 §2 marks the 314329 triple as checked with the "author script". My exact-fraction replay above now covers that triple independently.

## 5. What I replayed

I wrote a sympy and exact-Fraction script (`/tmp/z88x/chk.py`, not committed). It imports no lane code and runs in about 1 s under `ulimit -v 3000000`. It covers:
* the CARRY F1 counterexample and the restricted positivity;
* the R3-1 example;
* OVERLAP §5 (primality, start row, least nonresidue, escape triple);
* the §3 `11119687681` row;
* the §14 H list, C and triple;
* the EXTRACT §15 triples at 314329, 19609 and 1299601.

All passed.

## 6. Not checked

* The analytic theorems (§1 rectangle lemma, §10 Bourgain–Garaev supply, §11, §13 asymptotics, EXTRACT §§3,10). These rest on the prior Opus reviews R1–R3.
* The census and panel counts (F1–F4 tables).
* The §9 recipes.
* Literature priority and the external context items (2612.00589v2, 2612.00768v1, Hughes).
* The rest of FRONTIER/STATUS outside the diffed passages.
* No new mathematics was attempted. No candidate ES proof or disproof was seen.
