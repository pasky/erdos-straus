# REVIEW_EXPORT_OPUS — hostile audit of the z129 master export

Reviewer: Claude Opus 5.5 (cross-lab; export author Astra/director). Pin audited: `ae98c6f8e` (diff `99168bf2a..ae98c6f8e` of
`STATUS.md`, `WAVES.md`, `FRONTIER.md`, `OPERATIONS.md`), with source notes `notes/z129/{RELAY,FILL,PACK,CHARGE,SIGN,BIT,FLAT,PIVOTS}.md` read
at the same pin. Reading and `git show` only; no computation, no reproof of inputs.

## Verdict: ACCEPT-WITH-FIXES (minor; no serious problem)

ES is not claimed proved anywhere; "ES remains open" is stated in STATUS §0, WAVES `→` and OPERATIONS. Every new RECORD row in
STATUS §1D and FRONTIER §5.1 matches its source note's §0 and theorem statements in quantifiers, exponents, exception
rates and scope (almost-all / prime-probability only, ineffective, Type II and all-solutions versions). Labels and inputs
are as in the notes. The cross-lab gate is met by note-level Opus reviews (RELAY A–K, FILL A–D, PACK A–E; 48 reports, count
matches WAVES `R`).

## Checked and found consistent
* **RELAY (STATUS §1D, FRONTIER §5.1, STATUS §0, WAVES).** The modulus scale `(log p)^{3/2+o(1)}` (§§5,7), the valuation height scale
  `(log p)^{3+o(1)}` with the admissibility rule (max at least twice, exactly twice at 2) and the height `∏ℓ^{max(1,e)}` (§4). The
  interval statement (fixed `0<α<3`, `0<η<(3−α)/4`, absolute count `O(H exp(−(log H)^{(3−α)/4−η}))`, `M≤(log H)^{α/2}`,
  height `≤(log H)^α`, different solutions per request) matches §0/§7. The sharpness inputs (ET Thm 1.1, PNT, Markov; SCARCITY §2 for §4) are
  correctly attributed. "Not fixed-p strong approximation" is preserved.
* **FILL.** The ranges `M≤U^{3/2}/V^{2+ε}` and `D_*≤U³/V^{4+ε}`, the rate `O(H/U^A)` (correctly flagged in the note as weaker than RELAY's) and the
  common denominator-disjoint family all match. The upper sides `≪U^{3/2}V` and `≪U³V⁵` follow as stated in §4: the exact count of liftable triples is
  `M²∏(1+1/ℓ²)`, ET's all-solution prime sum carries the extra V, and the (1,1,0) single-prime argument works via SCARCITY's O(V) prime factors.
  STATUS omits the `gcd(a,M)` gain in (1), which only weakens the claim. Fine.
* **PACK.** The count `(log p)^{3−o(1)}`, squarefree slots (p appears once, `j≡2 mod 4` gives one 2), disjointness only *between*
  triples outside {2,p}, other primes `>(log p)^K`, and the §4 blocking number `(log p)^{3+o(1)}` against all solutions all match.
  The credit "count alone weaker than z79 LOWER_TAIL" is correct and present. The ET v6 point (no V in the Type II sum) is consistent with ET Thm 1.1.
* **CHARGE/SIGN/BIT (FRONTIER §7, WAVES).** The fraction `≫1/log₂p` of Ω (not of all b), `s≤S∼L/(4·10⁸ log L)`, equivalence with a negative
  bit for Type II, and the BIT §3 correlation bound stated as open/sufficient (CONDITIONAL in the note), not as proved, all match.
  "Every new minimizer has credit divisible by the entire old price" is CHARGE §4. The GRH-relative label is stated. SIGN §5 / RELAY §§1–3 in WAVES are correctly scoped to p≡1 (4), almost all.
* **FLAT, PIVOTS, BRIDGE, BIT §4 (FRONTIER §6).** These are scoped as in their §0s. The WAVES "(p/37)=−1 ⇒ odd minimum ≤3" and the FRONTIER
  "high price ⇒ nonidentity square mod 37" are the two halves of FLAT §0 and consistent.
* Caps: STATUS is 250 lines (at cap), the WAVES entry has 8 lines, the new STATUS item is 4 lines. The OPERATIONS pause/authorization text is consistent with WAVES.

## Required fixes (all minor)
1. **FRONTIER §7, "Force a second whole-debt move"** bullet: it begins `* * **Force…` (double bullet). Make it `* **Force…`.
2. **STATUS line 3** ("almost-all ES results §1D") and **STATUS §0 Campaign state** ("New almost-all ES result: …"): this reads as a new
   almost-all ES *existence* theorem, which is classical and far stronger; RELAY's own Comparison says its exception
   rate is weaker than the known interval bound. Reword as "almost-all statistics of ES solutions (local data, packing)" and add
   "not an ES exceptional-set improvement".
3. **STATUS §0 duplication (proportionality).** The §0 addition restates the §1D RECORD rows. Per AGENTS §3 it belongs in §1
   unless the "where everything ends" picture changes, and it does not. Prefer a one-clause pointer ("z129: local statistics of
   ES triples, §1D; neither controls any particular p"). This also frees lines under the 250 cap.
4. **FRONTIER §7, "Force a second whole-debt move"**: the rewrite removed FRONTIER's only pointers to `notes/z128/SWAP.md` §§1–4 and
   `notes/z128/REVERSE.md` §6, but still cites "the z128 SWAP credit ceiling". Add the `notes/z128/SWAP.md` pointer, and keep
   the REVERSE §6 residual-test clause (`r|V`) or move it to §6. Otherwise a PROVED z128 statement silently drops out of FRONTIER.
5. **Review coverage wording in STATUS §1D** ("Opus audits in §0", "Opus-reviewed"). Add "final fix deltas not re-audited", as the notes
   themselves say. RELAY changed after its last audit pin (`d08f9eaf3`, HIJK fixes); so did PACK (`69d14a4b4`: support,
   exception rates and ET input) and FILL (`a1c7b26e2`). None of these is re-reviewed.
6. **Priority wording.** AGENTS §3 asks for "priority checked" for RECORD. The notes say external priority is *unchecked*, and STATUS says "no
   (external) priority claim". Write "priority unchecked" explicitly in the three §1D sub-rows (as RELAY's §0 does), so that the gate status is not misread.
7. (Optional) **FRONTIER §7, asymmetric exit**: in "the two corner primes cannot themselves deliver (2)", add "(FLAT §4; the high-price case supplies its
   prime-corner/ratio hypotheses)". As written, it reads unconditional.

## Scope and nonchecks
* I did not reprove BV/BT/ET/GRH inputs, RELAY §§2–3 moment and transfer, CHARGE §4 sampling, BIT's analytics, or SCARCITY. I did
  not replay any script or toy check. I did not re-audit the post-review deltas in item 5 line by line beyond the statements quoted in the master files.
* STATUS §§1A–C, E–F, §2, §4, and FRONTIER §§1–4: spot checks only (unchanged except header and §3 rewording). The WILD, PIVOTS and BRIDGE bodies were not read beyond §0 and the master lines.
* The placeholder "Export review pending" in WAVES `R` is ignored, as instructed.
* No web, no external priority search, no agents, no merge.
