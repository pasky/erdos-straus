# z111 master export — independent cross-lab consistency and scope audit (Claude “Fable” on Astra)

Result: The four-master z111 export diff is consistent with the reviewed mathematics assembly; no MUST item, three optional wording SHOULDs, one confirmed report-only erratum to `REVIEW_GHOST2.md`.
Label: Assessment (consistency/scope audit of master text against sources; **not** a proof audit and not a new research result)
Scope: exactly the diff below of `STATUS.md`, `FRONTIER.md`, `WAVES.md`, `OPERATIONS.md` against the pinned assembly. ES and its IE₁ provability remain OPEN; nothing here is CLAIMED.
Review: this file is the cross-model review (masters drafted by the Astra director; reviewer Claude `anthropic/claude-fable-5-2`, branch `side-agent/z111-rexport` based on `0421c518db074e47580d6bcfcd2d5f2c0c8d274a`).
Triage: DATA (review)
STATUS delta: none

**Verdict: ACCEPT** (first pass, 16 Dec 2026, 03:45–03:54 UTC).

## 1. Pins (all verified by me, not copied)

| object | value |
|---|---|
| reviewed master diff, SHA256 | `9a3591923a18334268b94d287714c987c0e3195e42f60e202a9900def078d25c` |
| how obtained | `sha256sum D/export.diff` **and** `git -C /home/pasky/projects/math/es-z111-masters diff --no-color --no-prefix --full-index 36f75635c11ec5f2074292146217e1d72e41628b -- FRONTIER.md OPERATIONS.md STATUS.md WAVES.md \| sha256sum` agree; `D/export.sha` and `D/export.ready` state the same value |
| diff base | `36f75635c11ec5f2074292146217e1d72e41628b` (reviewed BLIND correction; HEAD of the masters tree, whose only dirty files are the four masters) |
| reviewed mathematics assembly | `dfe2e8cb7c7d96f7eb08c266639a233ece59c282` (HEAD of `campaign/z111`, `/home/pasky/projects/math/es-z111`) |
| assembly vs diff base | `git diff --stat 36f75635c dfe2e8cb7` = 43 files (15 notes besides BLIND, 26 reports, 2 scripts), **no master file**; the export diff therefore applies to the assembly unchanged |

`D` = `/home/pasky/projects/math/erdos-straus-claude/.pi/side-agents/campaign-z111`. Diff stat: FRONTIER +12/−5, OPERATIONS +5/−3, STATUS +11/−11, WAVES +14 (42 insertions, 19 deletions); `git diff --check` clean.

## 2. What was done

* Read the whole diff (159 lines) and, for every changed sentence, the §0 block and the cited theorem statements of the source note at the assembly SHA, plus the verdict/coverage/“promotion” paragraphs of every one of the 26 reports. Sources were read with `git`/files in the assembly only; no held worktree, scratch, session or draft was opened. In `D` I read `EXPORT.md`, `LANE.md`, `export.*`, `assembly`, and for the OPERATIONS incident sentence only the names of the `incident-*` files and the error type string in each `ALERT-*`.
* **Pin integrity.** For all 42 lines of `D/assembly`, the blob of the note/report at the author or reviewer pin equals the blob at `dfe2e8cb7` (`git rev-parse <pin>:<file>` vs `HEAD:<file>`; 42/42 identical).
* **Final-pin coverage.** Every final author pin has a final cross-lab verdict on that exact SHA: FREY `b4520216` (FREY, FREY2 addendum), LANDING `9af810d1`, TOWER `e41eb07d`, BLIND `36f75635` (RBLIND; RBLIND2 on the unchanged theorem at `31f243cc`), STEER `3ed4395c`, SIGN `9cf3d72a`, ORDER `a48f8a20`, PELL `2915cb1c`, PARITY `46b34f7c` (two), AXIS `294bd544` (addendum), CHAB `a13ad882`, MIRROR `17d090cb` (two), GHOST `fb0006bb` (five, different scopes, §3), FIBRE `6e327479`, JETS `47dead0d` (two), SECANT `1d88adbc` (two).
* **Caps and form (AGENTS §§2–4).** STATUS 243 lines (≤250; net 0); the two changed §1 items are 5 lines (§1D seven-chart) and 3 lines (§1E GHOST), both ≤6; rows are replaced, not duplicated (the old “IOpen + Bézout” clause and the old regular-prime FLT sentence are absorbed with their pointers kept). STATUS §2 still has its existing items only. WAVES z111 entry is exactly 12 lines after the heading, newest first. FRONTIER edits are in place in §3 (barrier map), §4 item 18 and one merged §6 line (MIRROR into the GEOM/CONTACT line); no wave block at the top. Every new claim has a label and a file pointer (one incomplete path: S3).
* Not done: no re-verification of any proof, no replay of scripts, no literature/priority check (no network), no Lean. The OPERATIONS statements about authorization, announcement of errors and clean slots are the director's record; I checked only that the nine `incident-*` directories match the sentence (1012: PARITY, GHOST, MIRROR; “Request blocked”: TOWER, BLIND, EXACT, TWIST, FOLD, PARITY second).

## 3. GHOST (special attention): model 3 gate versus sketch-level variants

Master text: STATUS §1E row and FRONTIER §3 “What the lattice tests miss” + §4 item 18 promote **model 3 only** (`GHOST.md` §§1–17): `IOpen` + Bézout + (Sep) + DL⁺ + Gram LLL in every fixed rank, infinite prime `P≡1` at all ordinary moduli, no (G) of any size, no ES; **not `U`**. Models 4–5 occur only in the first WAVES line, marked “sketch level, partial review only”, “Neither reaches `U`”.

* Statement vs source: agrees with GHOST §0 (Result, Scope, STATUS delta), §15 (DL⁺ is a `U`-theorem, retained coprime cofactor) and §§16–17. “Not `U`” is doubly supported at the source: the elliptic window (§14 argument; §0 “Model 3 … misses an elliptic window”) and, as FRONTIER says, a rational mark remains (§16.1 “Keep `e_*` rational”), which `PELL.md` §3 excludes for nonstandard `U`-models. “Unlike `T_Π` … does not retain the full `T_Π` package” and “Do not combine it with the older PA power-cut packages” are correct and are what REVIEW_GHOST2 asked for. The predecessor result `IOpen + Bézout ⊬ ES` is preserved (implied, pointers kept; the collection/PD/TS model stays explicitly separate).
* Review gate (AGENTS §3, RECORD: one independent other-lab hostile review; this is not an improvement of a published record). No single report certifies §§1–17 line by line; the union does, which is what STATUS's “Joint audit: `REVIEW_GHOST{,2,3}.md`” says:

  | part | REVIEW_GHOST (Fable) | REVIEW_GHOST2 (Opus) | REVIEW_GHOST3 (Claude) |
  |---|---|---|---|
  | §§1–6 model-1 lemmas and model | ACCEPT, re-derived (§§3–5 targeted) | ACCEPT, §§1–2,6 re-derived, §§3–5 read in full | assumed (N1) |
  | §§8–12 marked-point bookkeeping | spot checks only, “no error found; not certified in full” | §§8.1,10.3,11.1,12.2–12.3 re-derived, rest spot-checked | **ACCEPT, re-derived step by step** |
  | §13 completion and genus obstruction | spot checks | re-derived | generation statement and local symbols only (N2) |
  | §14 elliptic window fails | addressed (report l. 83) | re-derived | not covered (N5) |
  | §15 DL⁺ ∈ `U`, fails in models 1–2 | ACCEPT, re-derived (originated there) | re-derived | assumed (N2) |
  | §§16–17 model 3 | model-specific arguments re-derived | checked | **ACCEPT, re-derived** |

  REVIEW_GHOST alone supports a STATUS row only for model 1 and §15 (its own words); the model-3 row rests on GHOST2 (ACCEPT of model 3, “the only STATUS candidate”) together with GHOST3 (“safe to promote model 3 … promotion also needs §§1–5, §13 and §15 from the reports that cover them” — they are covered as tabulated). Gate **passed** in this joint sense; the label “PROVED rel. the geometric and arithmetic inputs” with “exact coverage per report” in the §1E header is accurate. Residual limits (not blocking): GHOST3's N3 (that every request class is scheduled in the dovetail was checked as a mechanism, not as a list) and N4 (real-closed transfer taken as standard) have no second derivation-depth check.
* Models 4–5: REVIEW_GHOST gives no acceptance verdict; GHOST2 spot/design level, “not for STATUS”; GHOST4 “ACCEPT at the label stated in the note” (sketch level, partial, under §18's changed invariant, 4a/4b separated); GHOST5 “ACCEPT at sketch level … PARTIAL REVIEW … no STATUS promotion on this report alone”. The WAVES wording matches this exactly and nothing about models 4–5 enters STATUS or FRONTIER. The hybrid phrase “PROVED rel. stated inputs at sketch level, partial review only” is the note's own label; it must not be shortened to PROVED anywhere upstream.

### 3.1 Director-noted report-only erratum to `REVIEW_GHOST2.md` (recorded here; the independent report is not edited)

`data/z111/xreview/REVIEW_GHOST2.md` line 34 says “2–5: elliptic window of `IE1_UNITS` §7”. **This should exclude model 4**: read “2, 3 and 5”. I verified this against the sources:

* the same report's own table row for 4a/4b (line 31): “model 3 plus fixed abelian height windows (4a even a Fermat-cubic point …); both fail moving PW at `d=P²−1`” — i.e. model 4 is not `U` because of PW (and 4a also FLT at 3), not because of the elliptic window;
* `GHOST.md` §18, Theorem 4a: (5) for every fixed ordinary abelian variety “gives in particular the full fixed positive-rank elliptic windows of `IE1_UNITS` §§7,9”; §21 carries out the explicit `Ell_E` of `IE1_UNITS` §7 on `y²=x³−2` (primitive height in `[n,K(n+1)^4]`);
* `GHOST.md` §§18, 21 (4b): one **inserts** only abelian varieties with Zariski-dense ordinary rational points, but **obtains** (5) for every ordinary A with infinitely many ordinary rational points, by applying the construction to the positive-dimensional identity component of the Zariski closure of `A(ℚ)` (“In particular the positive-rank elliptic windows still hold”); abelian varieties with finite `B(ℚ)` gain no field points. (The GHOST2 table's “4b only A with `A(ℚ)` dense” describes the insertion, not the full conclusion.)
* `GHOST.md` §22: with the initial free line both versions miss the moving supplied-unit PW at `d=P²−1` (“This applies in models 2–4 with that choice of initial free line … a specific failure after repairing the fixed elliptic test”).

So model 4 explicitly **supplies** that window and misses moving PW with the initial free line. Models 2, 3 (§14, §0) and 5 (§0 Scope, §23: “the elliptic height test at an input above B fails”) do lack it. This is an error in one summary sentence of a review report only: no change to any author theorem, to the GHOST2 verdicts, or to master scope. The master text is already right (WAVES: “model 4 adds abelian windows (§§18,21) but with the initial free line misses moving Pell windows”; WAVES `R` records this correction). No other report repeats the slip (all five GHOST reports, `REVIEW_AXIS.md` and `REVIEW_PELL.md` searched for “elliptic window/test”).

## 4. Other items, each checked against the source statement

| master passage | source checked | finding |
|---|---|---|
| **STEER** (STATUS §1D sentence; FRONTIER §3 “Prime realization”; WAVES `−` BLIND line) | STEER §0, §1 (statement, “in particular” paragraph), §4; RSTEER | Matches: arbitrary signs on `b<q≤c log p`, squares through an absolute b, `H_ES(p)>exp((log p)^κ)`, any `κ<1/4`, at soluble primes (`H_ES=f` finite), rel. BLIND, z78–79 and log-free density (7) or Gallagher (every f). “Adaptive … shrinking density threshold” = `(log 3q)^{−γ}`. No new exponent claimed (“Not a bound on all searches”); **not height-locked beyond `c log p`**: WAVES keeps “No refutation at `y=(log p)^A`, A>1”. RSTEER's gate (stands or falls with BLIND Thm A) is met by RBLIND/RBLIND2. |
| **BLIND** (WAVES `−` line; pre-existing FRONTIER/STATUS §4 text from `36f75635`) | BLIND §0, consequence 1; both reports | Consistent with the already reviewed correction: z68 `PC(F,η)` refuted for every F, `0<η<1/2`, on profiles, “not z84 PC”, not ES and not the bridge implication; “No assertion for the residues of one size-constrained prime” retained. Nine historical corrections of `36f75635` (4 masters + 5 notes) untouched by this diff. |
| **PARITY** (FRONTIER §3 “Ternary parity”; WAVES; OPERATIONS owed) | PARITY §0, §§2,7,8,9 (12), §10; RPARITY final verdict, RPARITY2 O1 | **Same type and odd position only**, stated in FRONTIER and WAVES (“Neither supplies the other ternary type”, “not the ternary parity switch”). Label “PROVED internally”, with outside dynamics and priority checks owed in all three masters; not in STATUS (the author's delta was “if promoted”). §9 has the second independent audit RPARITY asked for (RPARITY2 ACCEPT). The z110 QUAD §18 sentence is preserved in the new bullet. Mentioning §10's ineffective ordinary corollary with the owed check is within RPARITY2 O1 (no export as number theory or headline). |
| **FREY** (STATUS §2 item 4; FRONTIER §3; WAVES) | FREY §0, §1, §2 (1), §3 Thm, §7; FREY2 addendum | Each **fixed** ordinary `n>2`, explicitly not variable exponent; inputs named (Serre modularity, modular rank-zero finiteness, ordinary FLT or Mazur–Kenku); `π₁(Spec R[1/h])≅π₁(Spec ℤ[1/h])`; rank zero (`D(ℚ)` finite) + finite q-primary Sha for some q ⇒ no new points. “priority unchecked”/“no priority claim” kept. Smith Q5.5 (exponent 3 in IE₁) and Q5.6 (other odd exponents in IE₂) per z110 `UNITS.md` line 11: “Q5.5–6” is a fair pointer. Regular-prime predecessor (UNITS) kept. |
| **CHAB / JETS / SECANT** (FRONTIER §3 bullet; WAVES line 4) | CHAB §1 (assumption L injective; transverse test (1)), §4; JETS §0, §2; SECANT §0, §1 | Hypotheses carried: good p as in CHAB §1, injective localization of the p-power Selmer limit; “criterion, no specific instance claimed”; JETS rank one + finite p-primary Sha, ≤3 per p-adic candidate, external finiteness; SECANT `p>(4g)^g`, image dimension `r<g`, “not equality with the rational points”, “more than the rank inequality alone”. No Faltings-in-`U` inflation. |
| **MIRROR, incl. E vs F** (FRONTIER §6 line; WAVES line 10) | MIRROR §0 A–F, Thm C, Thm D + following paragraph, Thm E, Thm F (§19); RMIRROR final table, RMIRROR2 | C/D: “suffice without (18)” = `E(h,p)` follows under the curve or bounded-S-unit-sum source (C.2; “this use of D needs no prior shape estimate”). D's two-scale statement (rational ⇒ bounded labels; fixed number field ⇔ bounded H) correct. **F** is stated with Theorem F's own hypotheses (bounded-H admissible tuples, `X→∞`, off-S cost `o(X)`), labelled PROVED rel. Subspace, with “does not exclude arbitrary cyclotomic indices”; **E** (§§14–17) is labelled CONDITIONAL on the §16 Dedekind GRH input, “still not full marks and shape”; A PROVED rel. Dirichlet and QR, at `8/241` (241≡1 mod 16). E and F are not conflated. F has the second review RMIRROR required before master quotation. “Neither sufficient supply is known for arbitrary p” retained. |
| **ORDER** (FRONTIER §3 genus bullet; STATUS §2 item 4; WAVES) | ORDER §1 (1–4 and the δ paragraph), §6; RORDER scope sentence | Prime `P≡1 (4)`; uncut (G) ⇔ definite quaternion algebra Azumaya off P ⇔ positive ternary Gram matrix of determinant P isotropic at 2; `d≪P^{4/3}`, `u≪P^{1/3}`; `(G)_b` **only** under the short-vector hypothesis (norm = squared length `≤δP^{1/5}`). Matches RORDER's required scope. |
| **PELL** (FRONTIER §3 bullet, §4 item 18; WAVES) | PELL §2 Thm, §3 Cor. and following paragraph, §4; RPELL §3 | Correct (see S1 for one missing word). BARRIER-BROAD ⇒ FRONTIER §3 entry + §4 checklist line, no STATUS change, as RPELL recommended. |
| **AXIS / FIBRE** (FRONTIER §3 “Horizontal specialization”; WAVES) | AXIS §0, §2, §3; FIBRE §0, §4 | Correct: every nonzero prime with regular residual fraction field; Pell part needs only characteristic zero and no new rational square roots; AXIS §3 is “conditional on the specified geometry”. See S2. |
| **SIGN / TOWER / LANDING** (FRONTIER §3 “Further constraints”; WAVES line 6) | SIGN §0, §4; TOWER §1 Thm, §3 Thm; LANDING §0, §2 (2), §3 | SIGN: squareclass bound at even `c≥2` is in §4 (“even holds at `c=2`”), free pro-2 quotient only for prime modulus and `c≥4` — master has both right. TOWER: `N=2^r≥2`, divisors `±1 mod 2N`; IE₁ part separate. LANDING: `256D` on the §2 twists, quartic exclusions under the finiteness inputs. “These are constraints, not a contradiction” kept; none in STATUS. |
| **OPERATIONS** | `D/incident-*` names and alert types; WAVES `R` | Incident sentence matches the nine incident records; “not mathematical verdicts”; paused, no z112; ES and IE₁ open. Owed list names the PARITY outside check and the Smith-question priority check. |

No contradiction on ES or IE₁ anywhere: STATUS §0 unchanged (“ES is open”), STATUS §2 item 4 keeps IE₁/IE₁⁻/IΔ₀ open, WAVES `→` and OPERATIONS say “ES and its IE₁ provability remain open”. No priority or novelty claim was added; the three RECORD-type promotions into STATUS (GHOST model 3, FREY, STEER's joint prescription) are scoped as repository records, with reviews as above.

## 5. Issues

**MUST:** none.

**SHOULD (wording only, optional; none changes a label or scope):**

* **S1** FRONTIER §3 “Pell and field images”, second sentence (“Already `IOpen` with the fixed window and the §1 filtered halving search precludes any unital ring map to ℚ …”): add “in a nonstandard model”. PELL §2's theorem is “in any nonstandard R”; read alone the sentence is false for ℤ. The preceding sentence carries the word, so this is clarity only.
* **S2** FRONTIER §3 “Horizontal specialization”: R is not introduced in the bullet; write “nonzero prime ideal J of a `U`-model R”.
* **S3** FRONTIER §4 item 18, z111 clause: “(`GHOST.md` model 3)” has no directory and GHOST is not in the brace list `notes/z111/{PELL,AXIS,FIBRE,FREY,ORDER,PARITY,SIGN}.md`; write `notes/z111/GHOST.md` §§1–17.

**Observations (no action required):**

* O1 The BARRIER-SCOPED / METHOD-CX notes (AXIS, FIBRE, CHAB, JETS, SECANT, ORDER, SIGN, TOWER, LANDING) are merged into FRONTIER §3 logic entries rather than §6 one-liners. This follows each note's own “merge with …” delta and the z110 precedent for the all-squares screen; several reviewers suggested §6. Placement is the orchestrator's call; no scope is affected and STATUS is untouched by them (except ORDER's one correctly scoped sentence under the existing countermodel target).
* O2 STATUS “Joint audit” is accurate but compressed; the exact division of coverage is the table in §3 above.
* O3 OPERATIONS says to preserve “STOP” in `D`; no `STOP*` file existed in `D` at 03:49 UTC (expected if the director sets it at the pause).
* O4 `WAVES` `R` cites this file as `EXPORT.md`; its path is `data/z111/xreview/EXPORT.md`.

## 6. Limits of this audit

One reviewer, about nine minutes for the first pass. Consistency of master text with note statements and review verdicts only; a correct transcription of a wrong theorem would not be detected here. Theorem statements were read at the cited sections, proofs were not. For the long GHOST, PARITY and MIRROR notes I read §0, the cited theorem statements and the passages named above, not every section. Available to confirm a revised diff; any revision changes the SHA256 above and needs an addendum.

## 7. Addendum — final revised diff (16 Dec 2026, 03:54–03:55 UTC): **FINAL VERDICT ACCEPT**

| object | value |
|---|---|
| **final reviewed master diff, SHA256** | `263d5683ddb8580e8b88b68438bf46aea288cfad764d79915ab7867640d2eb55` |
| how obtained | `sha256sum D/export.diff`, `D/export.sha`, the 03:54 UTC line of `D/export.ready`, and the live `git -C /home/pasky/projects/math/es-z111-masters diff --no-color --no-prefix --full-index 36f75635c11ec5f2074292146217e1d72e41628b -- FRONTIER.md OPERATIONS.md STATUS.md WAVES.md \| sha256sum` all agree |
| superseded first-pass diff | `9a3591923a18334268b94d287714c987c0e3195e42f60e202a9900def078d25c` (= `sha256sum D/export.pre`, re-verified) |
| mathematics assembly (unchanged) | `dfe2e8cb7c7d96f7eb08c266639a233ece59c282` (HEAD of `campaign/z111` re-read; tree clean) |
| diff base (unchanged) | `36f75635c11ec5f2074292146217e1d72e41628b` (still HEAD of the masters tree; only the four masters dirty) |

**Delta `export.pre` → `export.diff`** (`diff` of the two files, read in full): four lines differ — the FRONTIER blob id in the `index` line (`bdb2a41b…` → `b3c82fd58518728c25ab96ee3513db08bf388083`) and exactly three added FRONTIER lines, one per SHOULD:

* **S1 applied** (§3 “Pell and field images”): “Already in a nonstandard model of `IOpen`, the fixed window and the §1 filtered halving search preclude any unital ring map to ℚ or a finitely generated field of characteristic zero, even a noninjective map.” Agrees with PELL §2 (“Under `IOpen+IW₂+H` in any nonstandard R”) and §3; the literal-ℤ reading is gone.
* **S2 applied** (§3 “Horizontal specialization”): “For every nonzero prime ideal J of a `U`-model R with `Frac(R/J)` regular over ℚ …”. Agrees with AXIS §0 and FIBRE §0.
* **S3 applied** (§4 item 18): “(`notes/z111/GHOST.md` §§1–17, model 3)”. Full pointer; still model 3 only.

No other character of the diff changed: the STATUS, WAVES and OPERATIONS hunks and their blob ids are identical to the first pass, as are all other FRONTIER lines. Diff stat is unchanged (42 insertions, 19 deletions); `git diff --check` clean; STATUS 243 lines; WAVES z111 entry 12 lines.

**Coverage.** Everything in §§2–4 and §6 carries over unchanged to the final digest: the three edits alter no label, scope, hypothesis, pointer target or review gate; the GHOST model-3 gate and the models 4–5 treatment (§3) and the `REVIEW_GHOST2.md` line-34 erratum (§3.1) stand as written. §5 now reads: MUST none; S1–S3 resolved; observations O1–O4 remain informational. No open request from this reviewer. ES and its IE₁ provability remain OPEN; nothing CLAIMED.
