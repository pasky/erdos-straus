# z90 export consistency audit — independent cross-lab (Claude Opus)

* **Assigned base:** `09d705568` (HEAD of this checkout; verified).
* **Object:** the untracked proposal `.pi/side-agents/campaign-z86/z90-export.diff` (main checkout). It touches the FRONTIER
  header and one §6 line, the OPERATIONS "Owed" line, the STATUS header and the WAVES z90 entry. I compared it with
  `notes/z90/BRIDGE.md`, `notes/z90/JOINT.md` (§0 blocks and §§14–29 / §§18–24) and the 16 Opus reports in
  `data/z90/xreview/REVIEW_*`. `git apply --check -p0` succeeds on `09d705568`. **I did not apply it or edit masters.**
* **Kind of review:** consistency of the export, not a new mathematical review. For the mathematics I rely on the 16
  lane reviews. I replayed only the finite arithmetic that the master lines quote (below).

## Verdict

**ACCEPT WITH REQUIRED FIXES (wording and bookkeeping; no label upgrade, no math error found).**
* **No headline. No STATUS §1/§2 change is warranted.** I agree with all 16 lane reviews and both notes' §0
  (`STATUS delta: none`; triage NULL / NULL pending transfer).
* **Nothing here is a CLAIMED ES proof or disproof, conditional or otherwise.** BRIDGE §28 is CONDITIONAL on Schinzel H.
  The proposal correctly says that relative to H, choosing a winning pair is *equivalent* to ES(p) and is not deduced
  from H.
* **Tian scope** is correctly limited to the stated classes:
  * the prime pair p≡1 (8), q≡7 (8), (q/p)=−1;
  * squarefree D with one prime ≡7 (8), the rest ≡1 (8), and an odd spanning-tree count.

  Tian is used only for rank one and for the existence of points. "No BSD" is correct.
* **Prime B vs GRH:** WAVES `+` line 4 cites only the unconditional prime-B version of JOINT §23 (ET Prop. 1.7 + PNT in
  progressions). That matches the corrected JOINT §0 (R3c T1). The GRH variants (smooth support, digit-keeping) are not
  quoted as unconditional anywhere.
* **Review coverage:** the BRIDGE and JOINT §0 Review lines now list all eight Opus reports per lane, with hashes. After
  the reviewed hashes (`10b2bca1f`, `4da4eaa77`), the notes changed only in the §0 Review/label lines, the R3c T1 label
  split and the O1 word "repairs"→"generalizes". I checked these diffs.

> **Erratum (z90 director):** In E3 the direction of the comparison with an individual `gcd(rs,K)` is reversed. By (22.1), H is the attained maximum **by divisibility**, i.e. `gcd(rs,K) | H | K` within the marked family. “Never a matching pair” should read “not necessarily a matching pair” (see §27). The export uses the corrected scope.

## Required fixes

**E1 (STATUS §0 stale range).** The proposal bumps only the STATUS header. The "Campaign state" bullet still reads "Waves
z87–89 changed no headline result or open target on this page … (`WAVES.md`, z86–89)". Change it to **z87–90** and
**z86–90**. The z89 export made this same bump.

**E2 (WAVES R: export review).** "Export consistency pending" must cite this audit, as z86–z89 did (AGENTS §4). Suggested
text: "Export consistency: Opus ACCEPT WITH FIXES (`data/z90/xreview/EXPORT_OPUS.md`), applied." The OPERATIONS "Owed (z90)"
line points at WAVES z90 R, so it is then consistent.

**E3 (FRONTIER §6 line: state the dead end, not only one twist).**
* **What the proposed line does.** It records a single-twist phenomenon and immediately says it is "not stable across
  twists". A §6 reader learns neither what is dead nor why.
* **What the sources say.** BRIDGE §§25, 28–29 and the R3b/R3c reviews state the root cause. Twist carriers only supply
  the factor set H (≤ gcd(rs,K)). Even a universal carrier (CONDITIONAL on two-quadratic Schinzel H) leaves pair
  selection equivalent to ES(p). BRIDGE §29 retires the carrier route, and R3c recommended exactly such a merged line.
* **Label split.** Tian supplies only rank one and existence of points. The 3049·31 exclusion uses §22.2 (2-descent,
  Mordell–Weil, reduction) and the computed sign (22.2); §24 says "the exclusion itself needs no rank claim".
* **Suggested line:**
  > * (z90, `notes/z90/BRIDGE.md` §§20–29; PROVED rel. Tian Thm 1.3/Lemma 5.1 for rank one and existence of points,
  >   2-descent/reduction and narrow-ray-class PIT; §28 CONDITIONAL on Schinzel H for two quadratics) Congruent-number
  >   twist carriers (D=pq, or Tian composite D with odd spanning-tree count) supply only the factor set H of
  >   `gcd(rs,K)`, never a matching pair. Inheritance can lose a factor globally on one twist (3049·31 keeps no 7, so no
  >   pair on H although K=770 has (1,154)) and regain it on another (append 29569). Even a universal carrier leaves the
  >   pair choice equivalent to ES(p). Route retired.

**E4 (WAVES `+` line 1: attribution of rank one).** As written, "PROVED (…): … the twist pq has rank one" reads as a
campaign theorem. It is a direct instance of Tian's Thm 1.3/Lemma 5.1. For k=1, Tian Rem. 1.2 credits earlier work
(Monsky, Gross); R3a review noted this and did not check priority.
* Rephrase as: "By Tian Thm 1.3/Lemma 5.1 (cited, instantiated) the twist pq has rank one. Internal and PROVED relative to
  that: the marked triangle data have a forced branch …".
* Replace "one 7" with "**one prime ≡7 (8)**". As written it can be read as the prime 7.

**E5 (WAVES `+` line 2: finite parts are not PROVED).** "All eight eligible prime q within the split bound miss even on
the full row (finite checks §29)" is a finite computation. The 7-sign repairs at (3049,31) and (577,79) are partly finite
too.
* The note labels §29 single-engine EVIDENCE. R3c replayed the lane script and independently checked the orientation
  signs. I replayed the eight-q check with separate code (below).
* Label the finite clauses **CERTIFIED (lane script + independent replays in R3c and this file)** and keep PROVED for the
  structural statements: forced branch (26.1), 118|rs at one point, inheritance theorem.

**E6 (WAVES `+` line 4: vacuity).** "Admits switches to every normalized Type II solution" is a lossless representation.
It does not show that any solution exists; the JOINT §0 R3c Result and §23 say so ("not a proof that any exist"). Append
"(lossless representation; does not show that any exist)". Without this the line can be misread as supply.

## Should-fix (precision)

* **S1 (WAVES `+` line 3).** Cite `JOINT` §§20–22 (with §18 inputs), not §§18–24: §23 is quoted separately, and its prime-B
  part is unconditional. Replace "for small e" with "for `e≤exp(.0001m)=p^{o(1)}` (C=1 only, up to p^.01)", per the
  R3b §0 Result.
* **S2 (WAVES `−` line).**
  * The quoted theorem is BRIDGE **§17**. §§14–16 are R2b, rel. Shiu, Mertens and PNT, and do not use GRH.
  * The JOINT §§4–17 statements are PROVED in JOINT §0 (alias collapse, R2a–R2c), not Assessment. Write "PROVED; reading
    Assessment".
* **S3 (WAVES coverage).** BRIDGE's top §0 Result is the §7 GRH supply: actual q with qR|p+4eb², but 4eb|qR+1 is
  imposed only mod 4bW, leaving e/W ≥ p^.49/T²⁴ unpaid; the §8 extension is CONDITIONAL on EPC. It is absent from the
  entry. One clause in the `−` line would suffice; the entry has room (7 of 12 lines).

## Optional

* `→` line: phrase it as closing a route ("closed: elliptic/twist carrier route, BRIDGE §29") rather than as a target.
  The content is correct.
* Harmonize the GRH wording with the rest of WAVES ("rel. Lean-checked Dirichlet GRH (unrefereed)").
* BRIDGE §0 still has "Triage: NULL pending transfer" while a FRONTIER §6 line is added. Either record METHOD-CX in the
  export commit message or leave it. R3c's suggested JOINT line ("support-lift/switch representations are lossless, so
  they cannot force an exit") could be merged into an existing §6 line. It is not required, because JOINT triage is
  NULL.
* §6 placement inside the z81 block (next to the B2_DUALITY rational-point lines) is acceptable; §6 is not strictly
  chronological.

## Independent replay (this audit; sympy, own code, ≤1 s, `ulimit -v 1.5 GB`)

| check | result |
|---|---|
| ε₁₂₉₇ | −1 (split) |
| eligible prime q≡7 (8), (q/1297)=−1, q≤(p+4)/3 | 31, 79, 127, 151, 191, 223, 263, 383, i.e. **8**, each with **no** coprime pair uv\|K, q\|u+v |
| 1297 with composite q=119 | K=354=2·3·59; pair (1,118) only; 4/1297=1/354+1/(1297·354)+1/(1297·3) exact |
| graph signs | (17/7)=−1, (1297/7)=1, (1297/17)=−1, so the path is 7—17—1297 |
| 3049·31 point (215,514,1,119) | A=p·1², B=31·119²; K=770 has pairs (1,154), (7,55), both using 7; K/7=110 has no pair mod 31 |
| sign (22.2) at 7 for that point | t=3: (5/7)=−1; t=4: zero component |
| repair w=29569 | prime, ≡1 (8), ≡1 (77), (w/31)=−1, (w/3049)=+1 (leaf on q₀); new K=229922, 154\|K; ε_w=+1 |
| repair w=18481 | prime, ≡1 (8), ≡1 (77), (w/79)=−1, (w/577)=+1; new K=210604856, 154\|K |
| (577,79) | K=11396, pair (2,77), none on K/7 |
| §29 instances (17,…), (41,…) | A=2r²−1=p·t and B=2s²−1=q₀, both prime; t≡1, q₀≡7 (8); (q₀/t)=−1; (t/p)=−(q₀/p), so (q/p)=−1 |

**Not replayed:** the 7-sign *after* appending w, which needs the orientation system (independently checked in R3c with
its own implementation).

## What I did not check

* Tian's paper. I relied on R3a/R3c's reading of arXiv v1 Thm 1.3/Lemma 5.1; the published version was not checked.
* ET Prop. 1.7's exact statement.
* GRH, sieve and discrepancy constants.
* The asymptotic proofs in BRIDGE §§5–18 and JOINT §§1–23 (covered by the lane reviews).
* External priority, including for the branch lemma and the two-prime rank-one case.
* FRONTIER passages beyond §6 and the header.
